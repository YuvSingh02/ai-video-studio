# Epstein Files set: status (Dec 14, 2026)

All 5 videos are finished and passed QC.

| Video | Length | QC |
|---|---|---|
| 3: main doc (16:9, 1080p plus 4K upscale) | 5.95 min | PASS, -14.3 LUFS |
| 1: Short | about 50 s | PASS |
| 2: Short | about 45 s | PASS |
| 4: Short | about 45 s | PASS |
| 5: Short | about 43 s | PASS |

## Where things are
- Local copy: `Downloads\content creation\Epstein Files videos 2026-12-13\Video{1..5}_*`
- Private HF `yuvraj1205/mira-lora`, folder `videos/epstein_2026-12/`:
  - `shorts/`: all Short outputs
  - `checks/`: still sheets used for review
  - `logs/`: run logs
- Code: this branch (PR #2). Rebuild the shorts with `shorts_run.sh A`, check keyframes, then run `shorts_run.sh B`.

## Fixes made on this run
- AI keyframes were checked by eye.
  - short2 k0 showed a person in a courtroom. It was made again.
  - short4 k4 and short5 k0 had a seal-like mark on the paper. The marks were painted out.
- Shorts captions now keep spelled-out numbers whole, such as "3.5 million" and "419".
- `shorts_run.sh` now creates the output folder.
