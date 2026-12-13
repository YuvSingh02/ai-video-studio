# Epstein Files set: where we stopped (Dec 13, 2026)

## Done
- Video 3 (main doc) is finished and passed QC: 5.95 min, -14.3 LUFS, 0 black, 0 silent gaps.
  - Saved locally: `Downloads\content creation\Epstein Files videos 2026-12-13\Video3_Main_Doc`
    (mp4, 4K upscaled, srt, description, 2 thumbnails, qc.json).
- Code and story files are on branch `feat/epstein-explainer` (PR #2).

## Not done
- Shorts 1, 2, 4 and 5 were in Phase B (Wan clips). short1 had 2 of 3 clips when the tunnel dropped.
- Not done yet: render, assemble and the vertical 1080x1920 stage for each short.
- If `epstein_save/` exists in HF `yuvraj1205/mira-lora`, it holds the box's partial work.

## Resume on a new 24 GB GPU box
1. Run `/workspace/setup_doc.sh`: Wan 2.2, Qwen-Image, ACE-Step and Kokoro.
2. Copy `src/engine.py` and `src/story_short{1,2,4,5}.py` from this branch.
   - Get `vs_run.sh` and `vs_fix.sh` from `epstein_save/` if it exists. If not, write them again:
     - Each video runs from `/workspace/vs/$V/`.
     - Env vars:
       - `DOCW=/workspace/vs_work/$V`
       - `DOCOUT=/workspace/vs_out/$V`
       - `KEYPFX=${V}_k`
     - Phase A stages: fonts, tts, commons, music, keys.
     - Phase B stages: vids, render, assemble, vertical.
3. If `epstein_save/vs_work` exists, restore it to `/workspace/vs_work` and run only Phase B for the shorts.
4. Otherwise run Phase A, then `vs_fix`, then Phase B, for short1, short2, short4 and short5 only.
   - Photo picks:
     - short1 `{0:2,1:3,2:5,3:2}`
     - short2 `{0:0,1:1,2:6,3:1}`
     - short5 `{0:1}`
   - Regenerate keys:
     - short1: 2
     - short4: 4
     - short5: 0 and 2
5. Review stills, then save to `Downloads\content creation\Epstein Files videos 2026-12-13`.
6. Estimated time: about 2.7 min per Wan clip, 12 clips, then about 10 min of render work.
