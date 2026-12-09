# Changelog

All notable changes to this project are documented here.
Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) · Versioning: [SemVer](https://semver.org/).

## [Unreleased]

## [1.1.0] - 2026-12-09
### Added
- Per-video `STYLE` (voice blend, color grade, music level, SFX, transitions, grain) so videos don't share one template look.
- Narrator audio chain: high-pass, de-esser, warmth and presence EQ, compressor.
- Synthesized sound effects track (impact on chapter cards, whoosh into graphics, tick on stats).
- 9 camera moves for photos, handheld drift, focus pulls, and a short entry transition on every shot.
- Final color grade, vignette and light film grain.
- Automatic quality check (`stage_qc`): length, loudness, black frames, silent gaps, missing photos.
### Changed
- Final video is re-encoded with a 12 Mbit/s cap (YouTube 1080p recommendation) instead of a stream copy.
- Repository now focuses on YouTube documentaries.
### Removed
- AI influencer pipeline and short-film notebook, moved to [ai-influencer-studio](https://github.com/YuvSingh02/ai-influencer-studio).

## [1.0.0] - 2026-12-07
### Added
- Documentary engine (`src/engine.py`) and notebook: narration (Kokoro), AI scenes (Qwen-Image + Wan 2.2), licensed Wikimedia Commons photos, animated graphics, music (ACE-Step), captions, thumbnails, YouTube description.
- Example: *How Nokia Lost Everything* (11:44).
- Beginner guide, how-it-works and story-format docs.

[Unreleased]: https://github.com/YuvSingh02/ai-video-studio/compare/v1.1.0...HEAD
[1.1.0]: https://github.com/YuvSingh02/ai-video-studio/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/YuvSingh02/ai-video-studio/releases/tag/v1.0.0
