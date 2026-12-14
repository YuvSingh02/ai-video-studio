import os, sys, json, re, glob, math, random, shutil, subprocess, time, urllib.request, urllib.parse, html
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import story

W = os.environ.get("DOCW", "/workspace/docvideo")
OUTD = os.environ.get("DOCOUT", "/workspace")
CU = "/workspace/ComfyUI"; OB = os.path.basename(W.rstrip("/")); OUT = CU + "/output/" + OB; INP = CU + "/input"
KP = os.environ.get("KEYPFX", "nk")   # keyframe file prefix in ComfyUI/input (unique per video)
SLUG = re.sub(r"[^A-Za-z0-9]+", "_", story.TITLE).strip("_")

def _find_api():
    for port in (18188, 8188):
        try:
            urllib.request.urlopen(f"http://127.0.0.1:{port}/system_stats", timeout=3); return f"http://127.0.0.1:{port}"
        except Exception: pass
    return "http://127.0.0.1:18188"
API = _find_api()
FPS = 24; RES = (1920, 1080)
for d in ["audio", "ai", "img", "clips", "music", "fonts", "gfx"]:
    os.makedirs(f"{W}/{d}", exist_ok=True)

ACC = (45, 127, 249); RED = (255, 77, 77); WHITE = (255, 255, 255); GREY = (170, 178, 196)
PHOTO = ("cinematic documentary film still, photorealistic, natural lighting, 35mm film look, subtle film grain, "
         "shallow depth of field, highly detailed, no text, no logos")

# ---------------------------------------------------------------- per-video style (story.STYLE overrides any key)
# Different videos should not look like one template (YouTube "inauthentic content" rules), so the look is per story.
STYLE = {
    "voice": "am_michael",   # Kokoro voice; blend two with "+", e.g. "am_michael+am_fenrir" (richer, less robotic)
    "speed": 1.0,            # narration speed
    "music_vol": 0.12,       # music bed level under the voice (kept low on purpose)
    "sfx": True,             # whooshes / impacts on chapter cards and graphics
    "sfx_vol": 0.30,
    "transitions": True,     # short push-in / flash entry on each shot
    "grade": "neutral",      # neutral | warm | cool | noir | vivid
    "grain": 2,              # film grain strength (0 = off); higher values bloat file size
    "vignette": True,
    "ai_label": "AI-generated illustration",   # burned on every AI shot (YouTube altered/synthetic content disclosure)
}
STYLE.update(getattr(story, "STYLE", {}))
GRADES = {
    "neutral": "eq=contrast=1.03:saturation=1.04",
    "warm": "colorbalance=rs=0.04:gs=0.01:bs=-0.04:rm=0.03:bm=-0.03,eq=contrast=1.04:saturation=1.06",
    "cool": "colorbalance=rs=-0.03:bs=0.05:rm=-0.02:bm=0.03,eq=contrast=1.05:saturation=0.97",
    "noir": "eq=contrast=1.10:saturation=0.70:brightness=-0.01",
    "vivid": "eq=contrast=1.06:saturation=1.15",
}

# ---------------------------------------------------------------- helpers
def flat():
    """visual list with global ids"""
    out = []; ai = img = 0
    for pi, p in enumerate(story.P):
        for vi, v in enumerate(p["vis"]):
            v = dict(v); v["p"] = pi; v["n"] = len(out)
            if v["t"] == "ai": v["k"] = ai; ai += 1
            if v["t"] == "img": v["k"] = img; img += 1
            out.append(v)
    return out

def sh(cmd, **kw): return subprocess.run(cmd, check=True, **kw)

def font(size, bold=True):
    from PIL import ImageFont
    for f in ([f"{W}/fonts/Montserrat-ExtraBold.ttf"] if bold else [f"{W}/fonts/Montserrat-SemiBold.ttf"]) + \
             ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]:
        if os.path.exists(f): return ImageFont.truetype(f, size)
    return ImageFont.load_default()

def post(wf):
    data = json.dumps({"prompt": wf, "client_id": "doc"}).encode()
    req = urllib.request.Request(API + "/prompt", data=data, headers={"Content-Type": "application/json"})
    try: pid = json.loads(urllib.request.urlopen(req).read())["prompt_id"]
    except urllib.error.HTTPError as e: raise RuntimeError(e.read().decode()[:2000])
    t = time.time()
    while True:
        time.sleep(2)
        h = json.loads(urllib.request.urlopen(API + "/history/" + pid).read())
        if pid in h:
            st = h[pid].get("status", {})
            if st.get("status_str") == "error": raise RuntimeError(json.dumps(st)[:1500])
            print(f"   {time.time()-t:.0f}s", flush=True); return

def latest(pat):
    f = sorted(glob.glob(pat), key=os.path.getmtime); return f[-1] if f else None

# ---------------------------------------------------------------- fonts
def stage_fonts():
    base = "https://github.com/JulietaUla/Montserrat/raw/master/fonts/ttf/"
    for f in ["Montserrat-ExtraBold.ttf", "Montserrat-SemiBold.ttf"]:
        if not os.path.exists(f"{W}/fonts/{f}"):
            subprocess.run(["wget", "-q", "-O", f"{W}/fonts/{f}", base + f])
    print(os.listdir(f"{W}/fonts"))

# ---------------------------------------------------------------- TTS
def tts_text(t):
    for k in sorted(story.TTS_FIX, key=len, reverse=True):
        t = re.sub(r"(?<![\w])" + re.escape(k) + r"(?![\w])", story.TTS_FIX[k], t)
    return t

def split_sents(t):
    return [s for s in re.split(r"(?<=[.!?:])\s+(?=[A-Z0-9\"'])", t.strip()) if s]

def stage_tts(voice=None, speed=None):
    import numpy as np, soundfile as sf
    from kokoro import KPipeline
    pipe = KPipeline(lang_code="a")
    voice = voice or STYLE["voice"]; speed = speed or STYLE["speed"]
    if "+" in voice:   # blend voices -> a fuller, more natural narrator (Kokoro averages comma-separated voices)
        blend = ",".join(v.strip() for v in voice.split("+"))
        try: pipe.load_voice(blend); voice = blend
        except Exception as e: print("voice blend failed, using first voice:", e); voice = voice.split("+")[0].strip()
    SR = 24000; timing = []; t0 = 0.0
    for pi, p in enumerate(story.P):
        parts = []; cues = []; tt = 0.0
        sents = split_sents(p["text"])
        for si, s in enumerate(sents):
            a = np.concatenate([np.asarray(x[2]) for x in pipe(tts_text(s), voice=voice, speed=speed)])
            # trim leading/trailing silence
            nz = np.where(np.abs(a) > 0.01)[0]
            if len(nz): a = a[max(0, nz[0]-480): nz[-1]+1200]
            cues.append((tt, tt + len(a)/SR, s)); tt += len(a)/SR
            parts.append(a)
            gap = 0.22 if si < len(sents)-1 else 0.55 + p.get("tail", 0)
            parts.append(np.zeros(int(gap*SR), dtype=np.float32)); tt += gap
        audio = np.concatenate(parts).astype(np.float32)
        sf.write(f"{W}/audio/p{pi:03d}.wav", audio, SR)
        timing.append(dict(start=t0, dur=len(audio)/SR, cues=[(t0+a, t0+b, s) for a, b, s in cues]))
        t0 += len(audio)/SR
        print(f"p{pi:03d} {len(audio)/SR:5.1f}s", flush=True)
    json.dump(timing, open(f"{W}/timing.json", "w"), indent=1)
    sh(["bash", "-c", f"cd {W}/audio && ls p*.wav | sed 's/^/file /' > list.txt && ffmpeg -y -loglevel error -f concat -i list.txt -c copy {W}/narration.wav"])
    words = sum(len(p["text"].split()) for p in story.P)
    speech = sum(b - a for t in timing for a, b, _ in t["cues"])
    print(f"TOTAL {t0/60:.2f} min | words {words} | speaking rate {words/(speech/60):.0f} wpm | overall {words/(t0/60):.0f} wpm")

# ---------------------------------------------------------------- AI keyframes + clips
def wf_t2i(prompt, prefix, w, h, seed):
    return {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": "qwen_image_fp8_e4m3fn.safetensors", "weight_dtype": "default"}},
        "2": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["1", 0], "lora_name": "Qwen-Image-Lightning-8steps-V1.0.safetensors", "strength_model": 1.0}},
        "3": {"class_type": "ModelSamplingAuraFlow", "inputs": {"model": ["2", 0], "shift": 3.1}},
        "4": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen_2.5_vl_7b_fp8_scaled.safetensors", "type": "qwen_image"}},
        "5": {"class_type": "VAELoader", "inputs": {"vae_name": "qwen_image_vae.safetensors"}},
        "6": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["4", 0], "text": prompt}},
        "7": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["4", 0], "text": ""}},
        "8": {"class_type": "EmptySD3LatentImage", "inputs": {"width": w, "height": h, "batch_size": 1}},
        "9": {"class_type": "KSampler", "inputs": {"model": ["3", 0], "seed": seed, "steps": 8, "cfg": 1.0, "sampler_name": "euler", "scheduler": "simple", "positive": ["6", 0], "negative": ["7", 0], "latent_image": ["8", 0], "denoise": 1.0}},
        "10": {"class_type": "VAEDecode", "inputs": {"samples": ["9", 0], "vae": ["5", 0]}},
        "11": {"class_type": "SaveImage", "inputs": {"images": ["10", 0], "filename_prefix": prefix}},
    }

NEG = "blurry, distorted, low quality, deformed, warped face, extra limbs, static frame, jittery, flicker, text, watermark, subtitles, logo"

def wf_i2v(prompt, image, prefix, seed, w=960, h=544, n=81):
    return {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": "wan2.2_i2v_high_noise_14B_fp8_scaled.safetensors", "weight_dtype": "default"}},
        "2": {"class_type": "UNETLoader", "inputs": {"unet_name": "wan2.2_i2v_low_noise_14B_fp8_scaled.safetensors", "weight_dtype": "default"}},
        "3": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["1", 0], "lora_name": "wan2.2_i2v_lightx2v_4steps_lora_v1_high_noise.safetensors", "strength_model": 1.0}},
        "4": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["2", 0], "lora_name": "wan2.2_i2v_lightx2v_4steps_lora_v1_low_noise.safetensors", "strength_model": 1.0}},
        "5": {"class_type": "ModelSamplingSD3", "inputs": {"model": ["3", 0], "shift": 5.0}},
        "6": {"class_type": "ModelSamplingSD3", "inputs": {"model": ["4", 0], "shift": 5.0}},
        "7": {"class_type": "CLIPLoader", "inputs": {"clip_name": "umt5_xxl_fp8_e4m3fn_scaled.safetensors", "type": "wan"}},
        "8": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["7", 0], "text": prompt}},
        "9": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["7", 0], "text": NEG}},
        "10": {"class_type": "VAELoader", "inputs": {"vae_name": "wan_2.1_vae.safetensors"}},
        "11": {"class_type": "LoadImage", "inputs": {"image": image}},
        "12": {"class_type": "WanImageToVideo", "inputs": {"positive": ["8", 0], "negative": ["9", 0], "vae": ["10", 0], "width": w, "height": h, "length": n, "batch_size": 1, "start_image": ["11", 0]}},
        "13": {"class_type": "KSamplerAdvanced", "inputs": {"model": ["5", 0], "add_noise": "enable", "noise_seed": seed, "steps": 4, "cfg": 1.0, "sampler_name": "euler", "scheduler": "simple", "positive": ["12", 0], "negative": ["12", 1], "latent_image": ["12", 2], "start_at_step": 0, "end_at_step": 2, "return_with_leftover_noise": "enable"}},
        "14": {"class_type": "KSamplerAdvanced", "inputs": {"model": ["6", 0], "add_noise": "disable", "noise_seed": seed, "steps": 4, "cfg": 1.0, "sampler_name": "euler", "scheduler": "simple", "positive": ["12", 0], "negative": ["12", 1], "latent_image": ["13", 0], "start_at_step": 2, "end_at_step": 10000, "return_with_leftover_noise": "disable"}},
        "15": {"class_type": "VAEDecode", "inputs": {"samples": ["14", 0], "vae": ["10", 0]}},
        "16": {"class_type": "SaveImage", "inputs": {"images": ["15", 0], "filename_prefix": prefix}},
    }

def stage_keys(only=None):
    for v in flat():
        if v["t"] != "ai": continue
        k = v["k"]; dst = f"{INP}/{KP}{k:03d}.png"
        if only is None and os.path.exists(dst): continue
        if only is not None and k not in only: continue
        print("key", k, flush=True)
        post(wf_t2i(f"{v['img']}. {PHOTO}", f"{OB}/keys/k{k:03d}", 1344, 768, random.randint(1, 10**9)))
        shutil.copy(latest(f"{OUT}/keys/k{k:03d}_*.png"), dst)
        if os.path.exists(f"{W}/ai/{k:03d}.mp4"): os.remove(f"{W}/ai/{k:03d}.mp4")

def stage_vids(only=None):
    for v in flat():
        if v["t"] != "ai": continue
        k = v["k"]; mp4 = f"{W}/ai/{k:03d}.mp4"
        if only is None and os.path.exists(mp4): continue
        if only is not None and k not in only: continue
        print("vid", k, flush=True)
        d = f"{OUT}/v{k:03d}"; shutil.rmtree(d, ignore_errors=True)
        post(wf_i2v(f"{v['motion']}. Cinematic documentary footage, photorealistic, smooth natural motion.", f"{KP}{k:03d}.png", f"{OB}/v{k:03d}/f", random.randint(1, 10**9)))
        sh(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "16", "-i", f"{d}/f_%05d_.png", "-c:v", "libx264", "-crf", "13", "-pix_fmt", "yuv420p", mp4])
        shutil.rmtree(d, ignore_errors=True)

# ---------------------------------------------------------------- Wikimedia Commons
UA = {"User-Agent": "DocBuilder/1.0 (educational documentary; contact via YouTube channel)"}
OK_LIC = re.compile(r"(cc[ -]by|cc0|public domain|pd|attribution)", re.I)

def commons_search(q, n=8):
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(dict(
        action="query", format="json", generator="search", gsrnamespace=6, gsrlimit=n, gsrsearch=q + " filetype:bitmap",
        prop="imageinfo", iiprop="url|size|extmetadata", iiurlwidth=2560))
    for _try in range(6):
        try:
            data = json.loads(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30).read()); break
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(10 * (_try + 1))
    pages = sorted(data.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 99))
    res = []
    for p in pages:
        ii = p["imageinfo"][0]; m = ii.get("extmetadata", {})
        lic = m.get("LicenseShortName", {}).get("value", "")
        if not OK_LIC.search(lic) or ii["width"] < 700: continue
        if m.get("Restrictions", {}).get("value", ""): pass
        artist = html.unescape(re.sub("<[^>]+>", "", m.get("Artist", {}).get("value", "Unknown"))).strip()
        res.append(dict(title=p["title"], url=ii.get("thumburl") or ii["url"], page=ii["descriptionurl"], lic=lic,
                        artist=artist[:60], w=ii["width"], h=ii["height"]))
    return res

def stage_commons(pick=None):
    pick = pick or {}
    credits = {}
    if os.path.exists(f"{W}/credits.json"): credits = json.load(open(f"{W}/credits.json"))
    for v in flat():
        if v["t"] != "img": continue
        k = v["k"]; dst = f"{W}/img/{k:03d}.jpg"
        if os.path.exists(dst) and str(k) not in pick: continue
        try: cands = commons_search(v["q"])
        except Exception as e: print("search fail", k, e); cands = []
        if not cands:
            print(f"img {k}: NO RESULT for '{v['q']}'"); continue
        c = cands[min(pick.get(str(k), v.get("pick", 0)), len(cands)-1)]
        req = urllib.request.Request(c["url"], headers=UA)
        for _try in range(6):
            try:
                open(dst, "wb").write(urllib.request.urlopen(req, timeout=60).read()); break
            except urllib.error.HTTPError as e:
                if e.code != 429: raise
                time.sleep(10 * (_try + 1))
        credits[str(k)] = c
        print(f"img {k}: {c['title'][:60]} | {c['lic']} | {len(cands)} cands", flush=True)
        time.sleep(4)
    json.dump(credits, open(f"{W}/credits.json", "w"), indent=1)

# ---------------------------------------------------------------- music
def wf_music(tags, seconds, prefix, seed):
    return {
        "1": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": "ace_step_v1_3.5b.safetensors"}},
        "2": {"class_type": "ModelSamplingSD3", "inputs": {"model": ["1", 0], "shift": 5.0}},
        "3": {"class_type": "TextEncodeAceStepAudio", "inputs": {"clip": ["1", 1], "tags": tags, "lyrics": "[instrumental]", "lyrics_strength": 0.99}},
        "4": {"class_type": "ConditioningZeroOut", "inputs": {"conditioning": ["3", 0]}},
        "5": {"class_type": "EmptyAceStepLatentAudio", "inputs": {"seconds": seconds, "batch_size": 1}},
        "6": {"class_type": "KSampler", "inputs": {"model": ["2", 0], "seed": seed, "steps": 50, "cfg": 5.0, "sampler_name": "euler", "scheduler": "simple", "positive": ["3", 0], "negative": ["4", 0], "latent_image": ["5", 0], "denoise": 1.0}},
        "7": {"class_type": "VAEDecodeAudio", "inputs": {"samples": ["6", 0], "vae": ["1", 2]}},
        "8": {"class_type": "SaveAudio", "inputs": {"audio": ["7", 0], "filename_prefix": prefix}},
    }

def chapter_spans():
    tm = json.load(open(f"{W}/timing.json")); spans = {}
    for p, t in zip(story.P, tm):
        a, b = spans.get(p["ch"], (t["start"], t["start"]))
        spans[p["ch"]] = (min(a, t["start"]), max(b, t["start"] + t["dur"]))
    return spans

def stage_music(only=None):
    for ch, (a, b) in chapter_spans().items():
        dst = f"{W}/music/ch{ch}.flac"
        if os.path.exists(dst) and (only is None or ch not in only): continue
        secs = int(b - a + 4)
        print("music ch", ch, secs, "s", flush=True)
        post(wf_music(story.MUSIC[ch], secs, f"{OB}/music/ch{ch}", random.randint(1, 10**9)))
        shutil.copy(latest(f"{OUT}/music/ch{ch}_*.flac"), dst)

# ---------------------------------------------------------------- graphics (PIL)
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3

_BG = None
def bg_frame(t):
    import numpy as np
    from PIL import Image, ImageFilter
    global _BG
    if _BG is None:
        w, h = 2200, 1240
        y = np.linspace(0, 1, h)[:, None]; x = np.linspace(0, 1, w)[None, :]
        r = 10 + 8 * y + 0 * x; g = 14 + 10 * y + 0 * x; b = 30 + 22 * y + 0 * x
        img = np.stack([r + 0 * x, g + 0 * x, b + 0 * x], -1)
        for cx, cy, rad, col in [(0.25, 0.3, 0.35, (30, 70, 160)), (0.8, 0.75, 0.4, (20, 40, 110)), (0.6, 0.15, 0.25, (40, 30, 90))]:
            d = np.sqrt((x - cx) ** 2 * 3.1 + (y - cy) ** 2)
            m = np.clip(1 - d / rad, 0, 1) ** 2
            img += m[..., None] * np.array(col)[None, None, :] * 0.55
        # subtle grid
        img[::80, :, :] += 6; img[:, ::80, :] += 6
        _BG = Image.fromarray(np.clip(img, 0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1))
    ox = int(140 + 120 * math.sin(t * 0.15)); oy = int(80 + 60 * math.cos(t * 0.12))
    return _BG.crop((ox, oy, ox + 1920, oy + 1080)).copy()

def fitfont(d, s, size, maxw, bold=True):
    while size > 30 and d.textlength(s, font=font(size, bold)) > maxw: size -= 4
    return font(size, bold)

def ctext(d, xy, s, f, fill, anchor="mm", alpha=1.0, stroke=0):
    if alpha <= 0: return
    fill = tuple(int(c) for c in fill[:3]) + (int(255 * alpha),)
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=(0, 0, 0, int(160 * alpha)))

def wrap(s, f, maxw, d):
    words = s.split(); lines = []; cur = ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def gfx_frame(v, t, T):
    from PIL import Image, ImageDraw
    im = bg_frame(t).convert("RGBA"); ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    k = v["kind"]; col = RED if v.get("red") else ACC
    fin = ease(t / 0.5) * ease((T - t) / 0.4)  # global fade
    if k == "stat":
        if "count" in v:
            a, b = v["count"]; x = a + (b - a) * ease((t - 0.2) / 1.6)
            main = v["fmt"].format(x)
        else: main = v["main"]
        f = fitfont(d, main, 150, 1700)
        dy = 30 * (1 - ease((t - 0.1) / 0.7))
        ctext(d, (960, 470 + dy), main, f, WHITE, alpha=fin * ease(t / 0.4))
        w = d.textlength(main, font=f) * ease((t - 0.3) / 0.8)
        d.rectangle([960 - w / 2, 570, 960 + w / 2, 578], fill=col + (int(255 * fin),))
        for i, line in enumerate(wrap(v.get("sub", ""), font(46, False), 1500, d)):
            ctext(d, (960, 650 + i * 60), line, font(46, False), GREY, alpha=fin * ease((t - 0.7) / 0.6))
    elif k == "maintitle":
        s = v["main"]; f = fitfont(d, s, 118, 1700)
        ctext(d, (960, 470), s, f, WHITE, alpha=fin * ease((t - 0.2) / 0.8))
        w = min(d.textlength(s, font=f), 1700) * ease((t - 0.6) / 1.0)
        d.rectangle([960 - w / 2, 560, 960 + w / 2, 568], fill=ACC + (int(255 * fin),))
        ctext(d, (960, 640), v["sub"].upper(), font(44, False), GREY, alpha=fin * ease((t - 1.0) / 0.8))
    elif k == "tenphones":
        ctext(d, (960, 230), v["title"], font(70), WHITE, alpha=fin * ease(t / 0.6))
        for i in range(10):
            x0 = 960 - 5 * 150 + i * 150 + 25; y0 = 380
            ap = ease((t - 0.3 - i * 0.08) / 0.4)
            lit = i < 4 and t > 1.4 + i * 0.15
            c = col if lit else (70, 80, 105)
            if lit:
                for g in range(4, 0, -1):
                    d.rounded_rectangle([x0 - g * 6, y0 - g * 6, x0 + 100 + g * 6, y0 + 230 + g * 6], 26, fill=col + (int(18 * fin),))
            d.rounded_rectangle([x0, y0 + 20 * (1 - ap), x0 + 100, y0 + 230 + 20 * (1 - ap)], 18, fill=c + (int(255 * ap * fin),))
            d.rounded_rectangle([x0 + 14, y0 + 22 + 20 * (1 - ap), x0 + 86, y0 + 100 + 20 * (1 - ap)], 8, fill=(15, 20, 35, int(255 * ap * fin)))
            for r_ in range(3):
                for c_ in range(3):
                    d.ellipse([x0 + 20 + c_ * 24, y0 + 125 + r_ * 28 + 20 * (1 - ap), x0 + 34 + c_ * 24, y0 + 139 + r_ * 28 + 20 * (1 - ap)], fill=(15, 20, 35, int(200 * ap * fin)))
        ctext(d, (960, 720), v["sub"], font(54, False), GREY, alpha=fin * ease((t - 1.8) / 0.6))
    elif k == "trio":
        ctext(d, (960, 250), v["title"], font(64), WHITE, alpha=fin * ease(t / 0.6))
        for i, (num, unit, lab) in enumerate(v["items"]):
            cx = 960 + (i - 1) * 560; tt = t - 0.4 - i * 0.35
            val = num * ease(tt / 1.4)
            ctext(d, (cx, 520), f"{val:.0f}{unit}", font(170), col, alpha=fin * ease(tt / 0.3))
            for j, line in enumerate(wrap(lab, font(42, False), 440, d)):
                ctext(d, (cx, 660 + j * 54), line, font(42, False), GREY, alpha=fin * ease((tt - 0.4) / 0.5))
    elif k == "timeline":
        items = v["items"]; n = len(items); x0, x1, y = 260, 1660, 560
        w = (x1 - x0) * ease((t - 0.2) / 1.6)
        d.rectangle([x0, y - 3, x0 + w, y + 3], fill=(120, 130, 160, int(255 * fin)))
        for i, (yr, lab) in enumerate(items):
            cx = x0 + (x1 - x0) * i / (n - 1); a = ease((t - 0.4 - i * 0.5) / 0.4)
            d.ellipse([cx - 16, y - 16, cx + 16, y + 16], fill=ACC + (int(255 * a * fin),))
            ctext(d, (cx, y - 80), yr, font(80), WHITE, alpha=a * fin)
            for j, line in enumerate(wrap(lab, font(38, False), 420, d)):
                ctext(d, (cx, y + 70 + j * 48), line, font(38, False), GREY, alpha=a * fin)
    elif k == "line":
        ctext(d, (960, 150), v["title"], font(56), WHITE, alpha=fin * ease(t / 0.6))
        pts = v["pts"]; x0, x1, y0, y1 = 300, 1620, 850, 300; mx = 55
        d.line([x0, y0, x1, y0], fill=(90, 100, 130, int(255 * fin)), width=3)
        n = len(pts); prog = ease((t - 0.5) / 2.8) * (n - 1)
        P_ = [(x0 + (x1 - x0) * i / (n - 1), y0 - (y0 - y1) * val / mx) for i, (_, val) in enumerate(pts)]
        for i in range(n - 1):
            seg = max(0.0, min(1.0, prog - i))
            if seg <= 0: break
            xa, ya = P_[i]; xb, yb = P_[i + 1]
            d.line([xa, ya, xa + (xb - xa) * seg, ya + (yb - ya) * seg], fill=RED + (int(255 * fin),), width=10)
        for i, (lab, val) in enumerate(pts):
            a = ease((prog - i + 0.3) / 0.4)
            x, y = P_[i]
            d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=WHITE + (int(255 * a * fin),))
            ctext(d, (x, y - 55), f"{val:g}%", font(54), WHITE, alpha=a * fin)
            ctext(d, (x, y0 + 50), lab, font(40, False), GREY, alpha=fin * ease(t / 0.6))
    elif k == "quote":
        f = font(76); lines = wrap(v["text"], f, 1500, d)
        full = " ".join(lines); nchar = int(len(full) * ease((t - 0.3) / 2.2) + 0.999)
        ctext(d, (220, 260), "“", font(240), ACC, anchor="lm", alpha=fin * ease(t / 0.4))
        shown = 0
        for i, line in enumerate(lines):
            seg = line[:max(0, nchar - shown)]; shown += len(line) + 1
            ctext(d, (960, 440 + i * 100), seg, f, WHITE, alpha=fin)
        ctext(d, (960, 470 + len(lines) * 100), "— " + v["by"], font(40, False), GREY, alpha=fin * ease((t - 2.6) / 0.6))
    elif k == "lesson":
        ctext(d, (960, 400), f"LESSON {v['num']}", font(60), ACC, alpha=fin * ease(t / 0.5))
        for i, line in enumerate(wrap(v["main"].upper(), font(100), 1600, d)):
            ctext(d, (960, 520 + i * 120 + 20 * (1 - ease((t - 0.3) / 0.6))), line, font(100), WHITE, alpha=fin * ease((t - 0.3) / 0.6))
    elif k == "endscreen":
        ctext(d, (960, 170), "THANKS FOR WATCHING", font(70), WHITE, alpha=fin * ease(t / 0.6))
        for bx in (220, 1020):
            d.rounded_rectangle([bx, 300, bx + 680, 300 + 383], 20, outline=(90, 100, 130, int(200 * fin)), width=4)
        pulse = 1 + 0.04 * math.sin(t * 4)
        bw, bh = 520 * pulse, 120 * pulse
        d.rounded_rectangle([960 - bw / 2, 820 - bh / 2, 960 + bw / 2, 820 + bh / 2], 60, fill=(230, 40, 40, int(255 * fin * ease((t - 0.6) / 0.5))))
        ctext(d, (960, 820), "SUBSCRIBE", font(64), WHITE, alpha=fin * ease((t - 0.6) / 0.5))
    elif k == "cards":   # up to 4 labelled boxes that appear one by one (e.g. MENTIONED / ALLEGED / PROVEN)
        if v.get("title"): ctext(d, (960, 230), v["title"], fitfont(d, v["title"], 64, 1700), WHITE, alpha=fin * ease(t / 0.6))
        items = v["items"]; n = len(items); bw = min(480, (1700 - (n - 1) * 40) / n)
        for i, it in enumerate(items):
            lab, sub = (it if isinstance(it, (list, tuple)) else (it, ""))
            cx = 960 + (i - (n - 1) / 2) * (bw + 40); a = ease((t - 0.4 - i * 0.6) / 0.45)
            c = RED if (v.get("red_last") and i == n - 1) else ACC
            y0 = 420 + 30 * (1 - a)
            d.rounded_rectangle([cx - bw / 2, y0, cx + bw / 2, y0 + 260], 22, fill=(20, 26, 44, int(235 * a * fin)), outline=c + (int(255 * a * fin),), width=5)
            ctext(d, (cx, y0 + 95), lab, fitfont(d, lab, 64, bw - 40), WHITE, alpha=a * fin)
            for j, line in enumerate(wrap(sub, font(34, False), bw - 50, d)):
                ctext(d, (cx, y0 + 170 + j * 42), line, font(34, False), GREY, alpha=a * fin)
    elif k == "attachment":   # email that references an attachment -> attachment missing from the archive
        a1 = ease((t - 0.2) / 0.6); x0, y0 = 460, 250
        d.rounded_rectangle([x0, y0, x0 + 1000, y0 + 470], 18, fill=(236, 239, 245, int(250 * a1 * fin)))
        d.rectangle([x0, y0, x0 + 1000, y0 + 70], fill=(45, 55, 80, int(255 * a1 * fin)))
        ctext(d, (x0 + 30, y0 + 35), v.get("head", "MESSAGE"), font(34), WHITE, anchor="lm", alpha=a1 * fin)
        for j in range(4):
            ww = [820, 760, 880, 520][j] * ease((t - 0.5 - j * 0.15) / 0.5)
            d.rounded_rectangle([x0 + 40, y0 + 110 + j * 50, x0 + 40 + ww, y0 + 136 + j * 50], 8, fill=(150, 158, 178, int(255 * a1 * fin)))
        ac = ease((t - 1.3) / 0.5); miss = t > v.get("miss_at", 2.6)
        bx, by = x0 + 40, y0 + 340
        col_ = RED if miss else ACC
        d.rounded_rectangle([bx, by, bx + 520, by + 90], 14, fill=(255, 255, 255, int(255 * ac * fin)), outline=col_ + (int(255 * ac * fin),), width=5)
        d.arc([bx + 22, by + 18, bx + 62, by + 74], 40, 320, fill=col_ + (int(255 * ac * fin),), width=6)   # paperclip
        ctext(d, (bx + 85, by + 45), v.get("file", "attachment.pdf"), font(40), (30, 35, 50), anchor="lm", alpha=ac * fin)
        if miss:
            a2 = ease((t - v.get("miss_at", 2.6)) / 0.4)
            d.line([bx, by, bx + 520, by + 90], fill=RED + (int(255 * a2 * fin),), width=8)
            d.line([bx, by + 90, bx + 520, by], fill=RED + (int(255 * a2 * fin),), width=8)
            ctext(d, (bx + 760, by + 45), v.get("miss", "NOT IN THE ARCHIVE"), font(52), RED, alpha=a2 * fin)
    elif k == "vote":   # e.g. 419 YES - 4 NO with growing bars
        yes, no = v["yes"], v["no"]; tot = yes + no; p_ = ease((t - 0.2) / 1.8)
        if v.get("title"): ctext(d, (960, 200), v["title"], fitfont(d, v["title"], 60, 1700), WHITE, alpha=fin * ease(t / 0.6))
        for i, (lab, val, c) in enumerate([("YES", yes, (60, 190, 110)), ("NO", no, RED)]):
            y = 420 + i * 220; w = 1300 * (val / tot) * p_
            ctext(d, (300, y + 60), f"{val * p_:.0f}", font(120), c, anchor="rm", alpha=fin)
            d.rounded_rectangle([340, y + 20, 340 + max(w, 6), y + 100], 14, fill=c + (int(230 * fin),))
            ctext(d, (360 + max(w, 6), y + 60), lab, font(60), WHITE, anchor="lm", alpha=fin * ease((t - 0.8) / 0.5))
        if v.get("sub"):
            ctext(d, (960, 900), v["sub"], font(42, False), GREY, alpha=fin * ease((t - 1.6) / 0.6))
    if v.get("src"):
        ctext(d, (1880, 1040), v["src"], font(24, False), (120, 128, 150), anchor="rm", alpha=fin * 0.9)
    return Image.alpha_composite(im, ov).convert("RGB")

# ---------------------------------------------------------------- overlays (chapter / lower third / credit)
def draw_overlay(im, v, t, T):
    from PIL import Image, ImageDraw
    if not (v.get("ch") or v.get("lt") or v.get("credit")): return im
    im = im.convert("RGBA"); ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    if v.get("ch"):
        n, title = v["ch"]; a = ease((t - 0.2) / 0.5) * ease((min(T, 4.5) - t) / 0.5)
        if a > 0:
            for i in range(300):  # bottom gradient
                d.line([0, 1080 - i, 1920, 1080 - i], fill=(0, 0, 0, int(170 * a * (1 - i / 300))))
            dx = 40 * (1 - ease((t - 0.2) / 0.6))
            ctext(d, (110 + dx, 880), f"CHAPTER {n}", font(44), (110, 170, 255), anchor="lm", alpha=a)
            ctext(d, (110 + dx, 950), title, fitfont(d, title, 78, 1700), WHITE, anchor="lm", alpha=a)
    if v.get("lt"):
        a = ease((t - 0.4) / 0.4) * ease((min(T - 0.2, 4.2) - t) / 0.4)
        if a > 0:
            f = font(36); w = d.textlength(v["lt"], font=f)
            d.rectangle([90, 90, 90 + 10, 150], fill=ACC + (int(255 * a),))
            d.rectangle([100, 90, 100 + (w + 50) * ease((t - 0.4) / 0.5), 150], fill=(0, 0, 0, int(150 * a)))
            ctext(d, (125, 120), v["lt"], f, WHITE, anchor="lm", alpha=a)
    if v.get("credit"):
        ctext(d, (1890, 1055), v["credit"], font(20, False), (220, 220, 220), anchor="rm", alpha=0.85, stroke=2)
    return Image.alpha_composite(im, ov).convert("RGB")

# ---------------------------------------------------------------- Ken Burns photo
def photo_frames(path, T, seed):
    from PIL import Image, ImageFilter, ImageEnhance
    rnd = random.Random(seed)
    src = Image.open(path).convert("RGB")
    if src.width > 3000: src = src.resize((3000, int(src.height * 3000 / src.width)), Image.LANCZOS)
    ar = src.width / src.height; N = max(1, round(T * FPS))
    mode = rnd.choice(["in", "out", "left", "right"])
    if ar < 1.45:  # portrait / squarish: blurred backdrop + contained photo
        bgi = src.resize((1920, int(1920 / ar)), Image.LANCZOS).crop((0, 0, 1920, 1080)) if ar < 1.78 else src
        bgi = ImageEnhance.Brightness(bgi.resize((1920, 1080)).filter(ImageFilter.GaussianBlur(40))).enhance(0.45)
        h = 940; w = int(h * ar)
        if w > 1700: w = 1700; h = int(w / ar)
        base = src.resize((int(w * 1.08), int(h * 1.08)), Image.LANCZOS)
        for i in range(N):
            s = 1.0 + 0.06 * (i / N if mode != "out" else 1 - i / N)
            fw, fh = w * s / 1.08, h * s / 1.08
            fr = bgi.copy()
            ph = base.resize((int(fw), int(fh)), Image.BICUBIC)
            fr.paste(ph, (int(960 - fw / 2), int(540 - fh / 2)))
            yield fr
        return
    # landscape: cover crop with smooth camera moves (more variety = less "slideshow" feel)
    mode = rnd.choice(["in", "out", "left", "right", "diag_in", "diag_out", "tilt_up", "tilt_down", "rotate_in"])
    focus = rnd.random() < 0.25                      # 1 in 4 shots starts soft and pulls into focus
    scale = max(1920 / src.width, 1080 / src.height) * 1.14
    ph1, ph2 = rnd.uniform(0, 6.28), rnd.uniform(0, 6.28)
    dx_dir, dy_dir = rnd.choice([-1, 1]), rnd.choice([-1, 1])
    for i in range(N):
        p = i / max(1, N - 1); p = p * p * (3 - 2 * p) * 0.6 + p * 0.4
        z = {"in": 1.0 + 0.10 * p, "out": 1.10 - 0.10 * p, "diag_in": 1.0 + 0.08 * p, "diag_out": 1.08 - 0.08 * p,
             "rotate_in": 1.02 + 0.08 * p}.get(mode, 1.06)
        cw, ch_ = 1920 / (scale * z), 1080 / (scale * z)
        cx, cy = src.width / 2, src.height / 2
        spanx, spany = (src.width - cw) / 2 * 0.8, (src.height - ch_) / 2 * 0.8
        if mode in ("left", "right"):
            cx += (-spanx + 2 * spanx * p) * (1 if mode == "right" else -1)
        elif mode.startswith("diag"):
            cx += (-spanx + 2 * spanx * p) * 0.6 * dx_dir; cy += (-spany + 2 * spany * p) * 0.6 * dy_dir
        elif mode in ("tilt_up", "tilt_down"):
            cy += (spany - 2 * spany * p) * (1 if mode == "tilt_up" else -1)
        # gentle handheld drift (sub-pixel, never shaky)
        t = i / FPS
        cx += math.sin(t * 0.9 + ph1) * cw * 0.0025; cy += math.sin(t * 0.7 + ph2) * ch_ * 0.0025
        if mode == "rotate_in":
            a = math.radians((1 - p) * 1.2 * dx_dir); ca, sa = math.cos(a), math.sin(a)
            sx, sy = cw / 1920, ch_ / 1080
            m = (sx * ca, -sy * sa, cx - (960 * sx * ca - 540 * sy * sa), sx * sa, sy * ca, cy - (960 * sx * sa + 540 * sy * ca))
        else:
            m = (cw / 1920, 0, cx - cw / 2, 0, ch_ / 1080, cy - ch_ / 2)
        fr = src.transform((1920, 1080), Image.AFFINE, m, resample=Image.BICUBIC)
        if focus and t < 0.7:
            fr = fr.filter(ImageFilter.GaussianBlur(6 * (1 - t / 0.7) ** 2))
        yield fr

# ---------------------------------------------------------------- clip rendering
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS)]

def encode_frames(frames, dst, N):
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080",
                          "-r", str(FPS), "-i", "-"] + ENC + ["-frames:v", str(N), dst], stdin=subprocess.PIPE)
    c = 0; last = None
    for fr in frames:
        if c >= N: break
        p.stdin.write(fr.tobytes()); last = fr; c += 1
    while c < N and last is not None: p.stdin.write(last.tobytes()); c += 1
    p.stdin.close(); p.wait()

def entry_transition(frames, v, K=7):
    """First K frames of a shot: chapter cards get a soft flash, other shots a quick push-in with motion blur.
    Works per clip (no dependency on the previous clip), so shots can still render in parallel."""
    from PIL import Image, ImageEnhance, ImageFilter
    kind = "flash" if v.get("ch") else ("push" if v["t"] != "gfx" else "fade")
    for i, fr in enumerate(frames):
        if i < K:
            p = 1 - (i + 1) / K                       # 1 -> 0
            if kind == "push":
                z = 1 + 0.045 * p * p; w, h = int(1920 * z), int(1080 * z)
                fr = fr.resize((w, h), Image.BILINEAR).crop(((w - 1920) // 2, (h - 1080) // 2, (w - 1920) // 2 + 1920, (h - 1080) // 2 + 1080))
                if p > 0.3: fr = fr.filter(ImageFilter.GaussianBlur(2.5 * p))
            elif kind == "flash":
                fr = ImageEnhance.Brightness(fr).enhance(1 + 0.9 * p * p)
            else:
                fr = ImageEnhance.Brightness(fr).enhance(1 - 0.6 * p * p)
        yield fr

def render_clip(job):
    v, T, N, dst = job["v"], job["T"], job["N"], job["dst"]
    if os.path.exists(dst): return
    from PIL import Image
    if v["t"] == "gfx":
        frames = (gfx_frame(v, i / FPS, T) for i in range(N))
    elif v["t"] == "img":
        path = f"{W}/img/{v['k']:03d}.jpg"
        if not os.path.exists(path):
            frames = (gfx_frame(dict(kind="stat", main=" ", sub=""), i / FPS, T) for i in range(N))
        else:
            frames = photo_frames(path, T, v["n"])
    else:
        src = f"{W}/ai/{v['k']:03d}.mp4"
        native = 81 / 16
        slow = max(1.0, (T + 0.1) / native)
        vf = (f"setpts={slow:.4f}*PTS,minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,"
              f"scale=1920:1088:flags=lanczos,crop=1920:1080,eq=contrast=1.04:saturation=1.06")
        dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", src, "-vf", vf, "-frames:v", str(N), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        def gen():
            while True:
                b = dec.stdout.read(1920 * 1080 * 3)
                if len(b) < 1920 * 1080 * 3: break
                yield Image.frombytes("RGB", (1920, 1080), b)
        frames = gen()
    if STYLE["transitions"]:
        frames = entry_transition(frames, v)
    frames = (draw_overlay(fr, v, i / FPS, T) for i, fr in enumerate(frames))
    encode_frames(frames, dst + ".tmp.mp4", N)
    os.replace(dst + ".tmp.mp4", dst)

def plan():
    tm = json.load(open(f"{W}/timing.json")); vis = flat()
    credits = json.load(open(f"{W}/credits.json")) if os.path.exists(f"{W}/credits.json") else {}
    jobs = []; frame_cursor = 0
    for pi, (p, t) in enumerate(zip(story.P, tm)):
        vs = [v for v in vis if v["p"] == pi]
        wts = [{"ai": 1.0, "img": 1.0, "gfx": 1.15}[v["t"]] for v in vs]
        D = t["dur"]; durs = [D * w / sum(wts) for w in wts]
        # cap AI clips at 7.2s, give excess to others
        for _ in range(3):
            ex = sum(max(0, d - 7.2) for d, v in zip(durs, vs) if v["t"] == "ai")
            others = [i for i, v in enumerate(vs) if v["t"] != "ai"]
            if ex <= 0 or not others: break
            durs = [min(d, 7.2) if v["t"] == "ai" else d for d, v in zip(durs, vs)]
            for i in others: durs[i] += ex / len(others)
        acc = t["start"]
        for v, d in zip(vs, durs):
            end_frame = round((acc + d) * FPS); N = end_frame - frame_cursor
            if v["t"] == "img" and str(v["k"]) in credits:
                c = credits[str(v["k"])]; v["credit"] = f"Photo: {c['artist']} / {c['lic']} / Wikimedia Commons"
            if v["t"] == "ai" and not v.get("credit"): v["credit"] = STYLE.get("ai_label", "AI-generated illustration")
            jobs.append(dict(v=v, T=N / FPS, N=N, dst=f"{W}/clips/{v['n']:04d}.mp4"))
            frame_cursor = end_frame; acc += d
    return jobs

def stage_render(workers=6, only=None):
    jobs = plan()
    if only is not None:
        jobs = [j for j in jobs if j["v"]["n"] in only]
        for j in jobs:
            if os.path.exists(j["dst"]): os.remove(j["dst"])
    t = time.time()
    with ThreadPoolExecutor(workers) as ex:
        for i, _ in enumerate(ex.map(render_clip, jobs)):
            if i % 10 == 0: print(f"rendered {i+1}/{len(jobs)}  {time.time()-t:.0f}s", flush=True)
    print("render done", time.time() - t)

def stage_gfxonly(workers=6):
    jobs = [j for j in plan() if j["v"]["t"] in ("gfx", "img")]
    with ThreadPoolExecutor(workers) as ex: list(ex.map(render_clip, jobs))
    print("gfx+img clips done")

# ---------------------------------------------------------------- final assembly
def fmt_ts(s): s = int(s); return f"{s//60}:{s%60:02d}" if s < 3600 else f"{s//3600}:{s%3600//60:02d}:{s%60:02d}"

SR_FX = 48000

def _write_wav(path, x):
    import numpy as np, wave
    x = np.clip(x, -1, 1); st = np.stack([x, x], 1) if x.ndim == 1 else x
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR_FX); w.writeframes((st * 32767).astype("<i2").tobytes())

def make_sfx():
    """Synthesized sound effects (no licensing issues): whoosh, impact, tick."""
    import numpy as np
    rng = np.random.default_rng(3); fx = {}
    n = int(0.55 * SR_FX); t = np.arange(n) / SR_FX
    noise = rng.standard_normal(n)
    # whoosh: noise through a sweeping low-pass, swelled envelope
    cut = 300 + 5000 * np.sin(np.pi * t / t[-1]) ** 2; y = np.zeros(n); a = 0.0
    for i in range(n):
        k = 1 - math.exp(-2 * math.pi * cut[i] / SR_FX); a += k * (noise[i] - a); y[i] = a
    fx["whoosh"] = y / np.abs(y).max() * np.sin(np.pi * t / t[-1]) ** 1.5 * 0.8
    # impact: low sine drop + short noise transient, long tail
    n2 = int(1.6 * SR_FX); t2 = np.arange(n2) / SR_FX
    boom = np.sin(2 * np.pi * (55 * t2 + 40 * (1 - np.exp(-t2 * 8)) / 8)) * np.exp(-t2 * 2.2)
    hit = rng.standard_normal(n2) * np.exp(-t2 * 40) * 0.5
    fx["impact"] = (boom + hit) / np.abs(boom + hit).max() * 0.9
    # tick: tiny click for stats / graphics
    n3 = int(0.08 * SR_FX); t3 = np.arange(n3) / SR_FX
    fx["tick"] = np.sin(2 * np.pi * 2200 * t3) * np.exp(-t3 * 70) * 0.6
    return fx

def stage_sfx(jobs=None):
    """Builds sfx.wav aligned to the cut list: impact on chapter cards, whoosh into graphics, tick on stats."""
    import numpy as np
    jobs = jobs or plan(); total = sum(j["N"] for j in jobs) / FPS
    fx = make_sfx(); track = np.zeros(int((total + 2) * SR_FX)); t = 0.0
    def put(name, at, g=1.0):
        s = fx[name]; i = int(max(0, at) * SR_FX); track[i:i + len(s)] += s[:len(track) - i] * g
    for j in jobs:
        v = j["v"]
        if v.get("ch"): put("impact", t, 0.9)
        elif v["t"] == "gfx":
            put("whoosh", t - 0.25, 0.7)
            if v.get("kind") == "stat": put("tick", t + 0.35, 0.5)
        t += j["N"] / FPS
    _write_wav(f"{W}/sfx.wav", track * STYLE["sfx_vol"])
    print("sfx track", f"{total:.1f}s")

def stage_assemble():
    jobs = plan()
    with open(f"{W}/clips/list.txt", "w") as f:
        for j in jobs: f.write(f"file '{j['dst']}'\n")
    sh(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{W}/clips/list.txt", "-c", "copy", f"{W}/video_only.mp4"])
    total = sum(j["N"] for j in jobs) / FPS
    if STYLE["sfx"]: stage_sfx(jobs)
    spans = chapter_spans()
    # music bed: chapter tracks placed at chapter starts with crossfades
    ins = []; fc = ""; labs = []
    for i, ch in enumerate(sorted(spans)):
        a, b = spans[ch]; L = b - a + 2.0
        ins += ["-i", f"{W}/music/ch{ch}.flac"]
        fc += (f"[{i}:a]aformat=sample_rates=44100:channel_layouts=stereo,atrim=0:{L:.2f},asetpts=PTS-STARTPTS,"
               f"afade=t=in:d=1.5,afade=t=out:st={L-2.5:.2f}:d=2.5,adelay={int(max(0,a-0.5)*1000)}|{int(max(0,a-0.5)*1000)}[m{i}];")
        labs.append(f"[m{i}]")
    n = len(labs)
    ins += ["-i", f"{W}/narration.wav"]
    fc += "".join(labs) + f"amix=inputs={n}:normalize=0:duration=longest,volume={STYLE['music_vol']}[music];"
    # narrator: clean low end, tame 's' sounds, a little warmth + presence, steady level
    fc += (f"[{n}:a]aformat=sample_rates=44100:channel_layouts=stereo,highpass=f=75,deesser=i=0.4,"
           "equalizer=f=160:t=q:w=1.0:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2,"
           "acompressor=threshold=0.1:ratio=3:attack=5:release=80,volume=1.0,asplit=2[narr][sc];")
    fc += "[music][sc]sidechaincompress=threshold=0.012:ratio=12:attack=20:release=600:makeup=1[duck];"
    mix_in = "[narr][duck]"; k = 2
    if STYLE["sfx"] and os.path.exists(f"{W}/sfx.wav"):
        ins += ["-i", f"{W}/sfx.wav"]; fc += f"[{n+1}:a]aformat=sample_rates=44100:channel_layouts=stereo[fx];"
        mix_in += "[fx]"; k = 3
    fc += f"{mix_in}amix=inputs={k}:normalize=0:duration=first,apad,atrim=0:{total:.3f},loudnorm=I=-14:TP=-1.5:LRA=11[aout];"
    vin = len(ins) // 2   # index of the video input
    look = [GRADES.get(STYLE["grade"], GRADES["neutral"])]
    if STYLE["vignette"]: look.append("vignette=PI/5")
    if STYLE["grain"]: look.append(f"noise=alls={int(STYLE['grain'])}:allf=t")
    fc += f"[{vin}:v]{','.join(look)},format=yuv420p[vout]"
    sh(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-i", f"{W}/video_only.mp4", "-filter_complex", fc,
        "-map", "[vout]", "-map", "[aout]", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-maxrate", "12M", "-bufsize", "24M",
        "-tune", "film", "-r", str(FPS),
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-t", f"{total:.3f}", f"{OUTD}/{SLUG}.mp4"])
    print(f"FINAL {OUTD}/{SLUG}.mp4  {total/60:.2f} min")
    stage_meta()
    stage_qc()

def stage_meta():
    tm = json.load(open(f"{W}/timing.json"))
    # SRT
    def ts(x): h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60; return f"{h:02d}:{m:02d}:{int(s):02d},{int((s % 1) * 1000):03d}"
    lines = []; n = 1
    for t in tm:
        for a, b, s in t["cues"]:
            words = s.split(); chunks = [];
            cur = []
            for w_ in words:
                cur.append(w_)
                if len(" ".join(cur)) > 80: chunks.append(cur); cur = []
            if cur: chunks.append(cur)
            tot = sum(len(" ".join(c)) for c in chunks); ta = a
            for c in chunks:
                tb = ta + (b - a) * len(" ".join(c)) / tot
                txt = " ".join(c)
                if len(txt) > 42:
                    mid = len(c) // 2; txt = " ".join(c[:mid]) + "\n" + " ".join(c[mid:])
                lines.append(f"{n}\n{ts(ta)} --> {ts(tb)}\n{txt}\n"); n += 1; ta = tb
    open(f"{OUTD}/{SLUG}.srt", "w").write("\n".join(lines))
    # description
    spans = chapter_spans(); credits = json.load(open(f"{W}/credits.json")) if os.path.exists(f"{W}/credits.json") else {}
    chap = "\n".join(f"{fmt_ts(0 if ch == 0 else spans[ch][0])} {story.CHAPTERS[ch]}" for ch in sorted(spans))
    cred = "\n".join(f"- {c['title'].replace('File:', '')} by {c['artist']} ({c['lic']}) {c['page']}" for _, c in sorted(credits.items(), key=lambda x: int(x[0])))
    desc = ("TITLE OPTIONS:\n" + "\n".join(f"{n+1}) {t}" for n, t in enumerate(story.TITLE_OPTIONS)) +
            "\n\nDESCRIPTION:\n" + story.DESCRIPTION + "\n\nCHAPTERS:\n" + chap +
            "\n\nSOURCES:\n" + "\n".join("- " + x for x in story.SOURCES) +
            "\n\nIMAGE CREDITS (Wikimedia Commons, used under their licenses):\n" + cred +
            "\n\n" + getattr(story, "DISCLOSURE", "This video uses AI-generated reenactment footage, AI narration and AI-generated music. Historical events are illustrated, not real footage.\n"
            "Brand and product names are trademarks of their respective owners. This channel is not affiliated with them.") + "\n"
            "\nHASHTAGS:\n" + story.HASHTAGS + "\n\nTAGS:\n" + story.TAGS + "\n")
    open(f"{OUTD}/{SLUG}_Description.txt", "w").write(desc)
    print(desc[:1500])

# ---------------------------------------------------------------- thumbnail
def stage_thumb():
    from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
    p = story.THUMB_PROMPT
    for i in range(2):
        post(wf_t2i(p, f"{OB}/thumb/t{i}", 1344, 768, random.randint(1, 10**9)))
        src = Image.open(latest(f"{OUT}/thumb/t{i}_*.png")).convert("RGB").resize((1280, 731), Image.LANCZOS)
        im = Image.new("RGB", (1280, 720)); im.paste(src, (0, -5))
        im = ImageEnhance.Contrast(im).enhance(1.15)
        ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        for x in range(700):
            d.line([1280 - x, 0, 1280 - x, 720], fill=(0, 0, 0, int(200 * (1 - x / 700) ** 1.2)))
        im = Image.alpha_composite(im.convert("RGBA"), ov); d = ImageDraw.Draw(im)
        lines = story.THUMB_TEXT[i % len(story.THUMB_TEXT)]
        y = 360 - (len(lines) - 1) * 70
        for li, (txt, yellow) in enumerate(lines):
            f = fitfont(d, txt, 130, 640)
            d.text((1235, y + li * 140), txt, font=f, fill=(255, 214, 0) if yellow else WHITE, anchor="rm", stroke_width=6, stroke_fill=(0, 0, 0))
        im.convert("RGB").save(f"{OUTD}/{SLUG}_Thumbnail_{i+1}.jpg", quality=92)
    print("thumbnails saved")

def stage_clean():
    """Delete the previous video's work files (keeps the downloaded AI models)."""
    for p in [W, OUT] + glob.glob(f"{INP}/{KP}*.png"):
        shutil.rmtree(p, ignore_errors=True) if os.path.isdir(p) else os.remove(p)
    print("Cleaned. Ready for a new story.")

def stage_status():
    vis = flat(); ai = [v for v in vis if v["t"] == "ai"]; im = [v for v in vis if v["t"] == "img"]
    print("narration :", "done" if os.path.exists(f"{W}/timing.json") else "not yet")
    print("photos    :", len(glob.glob(f"{W}/img/*.jpg")), "/", len(im))
    print("music     :", len(glob.glob(f"{W}/music/*.flac")), "/", len(story.CHAPTERS))
    print("keyframes :", len(glob.glob(f"{INP}/{KP}*.png")), "/", len(ai))
    print("AI clips  :", len(glob.glob(f"{W}/ai/*.mp4")), "/", len(ai))
    print("shots     :", len([f for f in glob.glob(f"{W}/clips/*.mp4") if not f.endswith(".tmp.mp4")]), "/", len(vis))

def stage_qc(path=None):
    """Checks the finished video: length, loudness (YouTube ~ -14 LUFS), black frames, silent gaps, missing photos."""
    path = path or f"{OUTD}/{SLUG}.mp4"; rep = {}
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                               capture_output=True, text=True).stdout.strip() or 0)
    rep["minutes"] = round(dur / 60, 2)
    e = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", e); rep["loudness_LUFS"] = float(m[-1]) if m else None
    b = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vf", "blackdetect=d=0.5:pix_th=0.06", "-an", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    rep["black_segments"] = len(re.findall(r"black_start", b))
    s = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", "silencedetect=n=-45dB:d=2.5", "-vn", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    rep["silent_gaps_over_2.5s"] = len(re.findall(r"silence_start", s))
    im = [v for v in flat() if v["t"] == "img"]
    rep["photos_missing"] = len([v for v in im if not os.path.exists(f"{W}/img/{v['k']:03d}.jpg")])
    ok = (rep["loudness_LUFS"] is not None and -16 <= rep["loudness_LUFS"] <= -12 and rep["black_segments"] <= 1
          and rep["silent_gaps_over_2.5s"] == 0 and rep["photos_missing"] == 0)
    rep["verdict"] = "PASS" if ok else "CHECK"
    json.dump(rep, open(f"{OUTD}/{SLUG}_qc.json", "w"), indent=1)
    for k, v in rep.items(): print(f"{k:24s} {v}")
    return rep

# ---------------------------------------------------------------- YouTube Shorts (9:16) + 4K delivery
def pop_events(style):
    """Keyword pop-up stickers (story.POPS = [(phrase spoken in narration, "TEXT"), ...]) timed to the spoken phrase."""
    tm = json.load(open(f"{W}/timing.json")); ev = []
    def t_(x): h = int(x // 3600); m = int(x % 3600 // 60); s_ = x % 60; return f"{h}:{m:02d}:{s_:05.2f}"
    for phrase, text in getattr(story, "POPS", []):
        hit = None
        for p in tm:
            for a, b, sent in p["cues"]:
                i = sent.lower().find(phrase.lower())
                if i >= 0 and hit is None: hit = a + (b - a) * i / max(1, len(sent))
        if hit is None: print("POP not found:", phrase); continue
        ev.append(f"Dialogue: 1,{t_(hit)},{t_(hit + 2.2)},{style},,0,0,0,,{{\\fad(90,220)\\fscx135\\fscy135\\t(0,140,\\fscx100\\fscy100)}}{text}")
    return ev

def stage_pop():
    """16:9: burn keyword pop-up stickers into the finished cut (clean copy kept as *_clean.mp4)."""
    src = f"{OUTD}/{SLUG}.mp4"; clean = f"{OUTD}/{SLUG}_clean.mp4"; ass = f"{W}/pops.ass"
    if not os.path.exists(clean): shutil.copy(src, clean)
    fontname = STYLE.get("short_font", "Montserrat ExtraBold")
    open(ass, "w").write("[Script Info]\nScriptType: v4.00+\nPlayResX: 1920\nPlayResY: 1080\nWrapStyle: 0\n\n[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
        f"Style: Pop,{fontname},58,&H00101010,&H00101010,&H0000D7FF,&H0000D7FF,-1,0,0,0,100,100,1,0,3,14,0,7,90,90,80,1\n\n"
        "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n" + "\n".join(pop_events("Pop")) + "\n")
    sh(["ffmpeg", "-y", "-loglevel", "error", "-i", clean, "-vf", f"subtitles={ass}:fontsdir={W}/fonts", "-c:v", "libx264", "-preset", "medium",
        "-crf", "19", "-maxrate", "12M", "-bufsize", "24M", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", src])
    print("pops burned:", src)

NUMS = {r"three and a half million": "3.5 million", r"four hundred nineteen": "419", r"four hundred and nineteen": "419"}

def stage_vertical():
    """9:16 Short (1080x1920) from the finished 16:9 cut: blurred full-frame backdrop, the whole 16:9 frame in the middle
    (nothing cropped, so labels/credits stay visible), and large word-by-word captions burned in (libass)."""
    src = f"{OUTD}/{SLUG}_clean.mp4" if os.path.exists(f"{OUTD}/{SLUG}_clean.mp4") else f"{OUTD}/{SLUG}.mp4"; dst = f"{OUTD}/{SLUG}_Short_1080x1920.mp4"; ass = f"{W}/short_captions.ass"
    tm = json.load(open(f"{W}/timing.json"))
    def t_(x): h = int(x // 3600); m = int(x % 3600 // 60); s_ = x % 60; return f"{h}:{m:02d}:{s_:05.2f}"
    ev = []
    kw = {k.upper() for k in getattr(story, "KEYWORDS", [])}
    def hl(c):   # yellow key word: numbers / story keywords / else the longest word (5+ letters)
        up = [w_.upper() for w_ in c]; clean = [re.sub(r"[^A-Z0-9]", "", w_) for w_ in up]
        idx = next((i for i, w_ in enumerate(clean) if any(ch.isdigit() for ch in w_) or w_ in kw), None)
        if idx is None:
            L = max(range(len(clean)), key=lambda i: len(clean[i])); idx = L if len(clean[L]) >= 5 else None
        return " ".join(("{\\c&H00D7FF&}" + w_ + "{\\c&HFFFFFF&}") if i == idx else w_ for i, w_ in enumerate(up))
    for p in tm:
        for a, b, s_ in p["cues"]:
            for k_, v_ in NUMS.items(): s_ = re.sub(k_, v_, s_, flags=re.I)   # keep numbers whole in captions
            w = s_.split(); n = max(1, math.ceil(len(w) / 3)); chunks = [w[i * len(w) // n:(i + 1) * len(w) // n] for i in range(n)]
            tot = sum(len(" ".join(c)) for c in chunks); ta = a
            for c in chunks:
                tb = ta + (b - a) * len(" ".join(c)) / tot
                ev.append(f"Dialogue: 0,{t_(ta)},{t_(tb)},Cap,,0,0,0,,{{\\fscx118\\fscy118\\t(0,110,\\fscx100\\fscy100)}}{hl(c)}"); ta = tb
    fontname = STYLE.get("short_font", "Montserrat ExtraBold")
    open(ass, "w").write("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 0\n\n[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
        f"Style: Cap,{fontname},84,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,7,2,2,60,60,520,1\n"
        f"Style: Pop,{fontname},70,&H00101010,&H00101010,&H0000D7FF,&H0000D7FF,-1,0,0,0,100,100,1,0,3,16,0,8,80,80,250,1\n\n"
        "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n" + "\n".join(ev + pop_events("Pop")) + "\n")
    vf = ("[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=28,eq=brightness=-0.18[bg];"
          "[0:v]scale=1080:-2:flags=lanczos[fg];[bg][fg]overlay=0:(H-h)/2-260,"
          f"subtitles={ass}:fontsdir={W}/fonts[v]")
    sh(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-filter_complex", vf, "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-preset", "medium",
        "-crf", "19", "-maxrate", "10M", "-bufsize", "20M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", dst])
    print("short:", dst)

def stage_uhd():
    """16:9 4K delivery file. NOTE: rendered at 1920x1080 and upscaled (lanczos) - not native 4K."""
    src = f"{OUTD}/{SLUG}.mp4"; dst = f"{OUTD}/{SLUG}_4K_upscaled.mp4"
    sh(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-vf", "scale=3840:2160:flags=lanczos", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
        "-maxrate", "45M", "-bufsize", "90M", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", dst])
    print("4K (upscaled):", dst)

if __name__ == "__main__":
    st = sys.argv[1]; args = sys.argv[2:]
    only = [int(a) for a in args if a.isdigit()] or None
    fn = globals()["stage_" + st]
    if st in ("keys", "vids", "render", "music"): fn(only=only) if only else fn()
    elif st == "commons":
        fn(pick=json.loads(args[0]) if args else None)
    else: fn()
