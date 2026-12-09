# ⚙️ How it works

The documentary engine ([`src/engine.py`](../src/engine.py)) turns one story file into a finished, upload-ready YouTube video. Every stage is **resumable**: finished pieces are skipped, so you can stop and re-run at any time.

```mermaid
flowchart LR
    S[story.py] --> T[1. Narration<br/>Kokoro TTS]
    S --> C[2. Photos<br/>Wikimedia Commons API]
    T --> M[3. Music per chapter<br/>ACE-Step]
    S --> K[4. Keyframes<br/>Qwen-Image + Lightning]
    K --> V[5. Video clips<br/>Wan 2.2 I2V + 4-step LoRA]
    S --> G[6. Motion graphics<br/>Pillow]
    T --> R[7. Shot timing]
    C --> R
    V --> R
    G --> R
    R --> E[8. Render shots<br/>Ken Burns, 24 fps, overlays]
    E --> A[9. Assemble<br/>FFmpeg mix + ducking + loudnorm]
    M --> A
    A --> O[🎬 MP4 + SRT + thumbnails + description]
```

| Stage | Command | What happens | Time (24 GB GPU) |
|---|---|---|---|
| fonts | `python engine.py fonts` | Downloads Montserrat (OFL) for titles | seconds |
| tts | `python engine.py tts` | Each sentence → Kokoro `am_michael` voice, silence-trimmed, natural pauses; writes `timing.json` with sentence timestamps and prints words per minute | ~1 min |
| commons | `python engine.py commons` | Searches Wikimedia Commons, keeps only CC BY / BY-SA / CC0 / PD bitmaps ≥700 px, retries on rate limits, stores author + license in `credits.json` | ~2 min |
| music | `python engine.py music` | One ACE-Step instrumental per chapter, sized to the chapter length, with its own mood prompt | ~3 min |
| keys | `python engine.py keys [n]` | Qwen-Image (8-step Lightning) renders each AI shot's first frame at 1344×768 | ~15 s each |
| thumb | `python engine.py thumb` | Two thumbnail variants: AI hero image + bold text | ~1 min |
| vids | `python engine.py vids [n]` | Wan 2.2 high-noise / low-noise experts, 4 steps each, 81 frames @ 16 fps (≈5 s), 960×544 | ~2 min each |
| render | `python engine.py render` | Splits each paragraph's narration time across its visuals; renders every shot at 1920×1080/24 fps: motion-interpolated AI clips, sub-pixel Ken Burns photos (blurred backdrop for portrait images), animated graphics, chapter cards, lower thirds, photo credits | ~6 min (CPU) |
| assemble | `python engine.py assemble` | Concatenates shots; places chapter music with crossfades; ducks music under the voice (side-chain compression); loudness-normalises to −14 LUFS; writes captions and the YouTube description with chapter timestamps | ~2 min |
| status / clean | `python engine.py status` / `clean` | Progress overview / wipe work files for a new story (models are kept) | — |

## Design choices

- **Headless ComfyUI.** Workflows are built as API JSON in Python, so no node-graph clicking is needed and runs are reproducible.
- **Narration drives the edit.** Shot lengths come from the real audio timing, so pictures always match what's being said.
- **AI clips are capped at ~7 s.** Longer slots go to photos and graphics, which keeps the AI footage natural.
- **Mixed media.** Alternating AI scenes, real photos and motion graphics avoids the "slideshow" feel and keeps retention high.
- **Licensing built in.** Only reusable licenses are accepted, credits are burned into each photo and listed in the description.
- **Loudness.** The final mix is normalised to −14 LUFS (YouTube's reference level). Music sits very low (×0.12) and ducks further under narration.

## Hardware notes

- 24 GB VRAM is enough (tested on an RTX PRO 4000 Blackwell). 48 GB cards are faster and more comfortable.
- Disk: about 80 GB of models plus about 10 GB of work files. Rent **200 GB** to be safe.
- Avoid crypto-mining "CMP" cards: they lack fp8 support and run very slowly.


## Quality upgrades (Dec 2026)
- **Audio:** narrator chain = high-pass, de-esser, warmth (+1.5 dB at 160 Hz), presence (+2 dB at 3.2 kHz), compressor; music ducks under the voice; synthesized sound effects (impact, whoosh, tick); final loudness −14 LUFS.
- **Motion:** 9 camera moves for photos (zoom in/out, pans, diagonal, tilts, slight rotate-in), gentle handheld drift, focus pulls on 1 in 4 photos, and a short entry transition on every shot (push-in, flash on chapter cards, fade on graphics).
- **Look:** one color grade per video (`STYLE["grade"]`), vignette and light film grain, encoded at ≤12 Mbit/s (YouTube's 1080p recommendation) so files stay small.
- **QC:** `stage_qc` checks loudness, black frames, silences and missing photos after every render.
