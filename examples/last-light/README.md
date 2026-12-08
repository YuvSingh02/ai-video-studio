# Last Light (1-minute short film)

A small rusty robot keeps a lighthouse alight during a storm to guide a lost fisherwoman home.

- **Video:** about 1 minute, 1080p → attached to the [latest release](../../../../releases/latest)
- **Made with:** [`notebooks/AI_Short_Film_Pipeline.ipynb`](../../notebooks/AI_Short_Film_Pipeline.ipynb) (the story is the default in Cell 1)
- **How characters stay consistent:** each character gets a reference image (Qwen-Image), and every keyframe is composed from those references with Qwen-Image-Edit-2509 before Wan 2.2 animates it.

![storyboard](../../assets/last_light_storyboard.jpg)
