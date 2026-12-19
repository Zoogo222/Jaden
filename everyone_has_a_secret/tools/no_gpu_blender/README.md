# Render with no Blender app and no graphics card (Linux / cloud)

This is how the three videos in `../../videos/` were drawn on a server with no Blender and no GPU.

```
sudo apt-get install -y libegl1 libgl1-mesa-dri libxi6 libxxf86vm1 libxfixes3 libxrender1 libxkbcommon0 libsm6
uv venv -p 3.11 bvenv && VIRTUAL_ENV=bvenv uv pip install "bpy>=5.0" numpy scipy pillow
chmod +x blender render_all.sh
```

Then in the engine's `settings.json` set `"blender": "<full path to this folder>/blender"`.

`ENGINE=<engine folder> ./render_all.sh everyone_has_a_secret` draws the scenes at 540x960 with 8 samples. It resumes if stopped, then joins the scenes, adds sound and captions, and upscales to `out_1080.mp4`.
The drawing runs on the CPU, at about 6 seconds a frame on 4 cores, so one 50-second video takes about 1.5 hours.
On a normal PC with real Blender and a GPU, use `make_video.py final` instead: it is much faster and draws at full 1080p.
