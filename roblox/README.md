# The Toothbrush (Roblox version)

`toothbrush-1080.mp4`: a 32-second vertical "In this town..." Short made with
[town-story-engine](https://github.com/CocajolaOffical/town-story-engine).

## Remake or change it with the engine

1. Copy `clip/` into the engine as `bounce/clips/toothbrush/`. It holds the script, the staging (`plan.json`)
   and the word timings.
2. Run `python make_video.py voice toothbrush --target 34`. This makes the narration.
3. Run `python make_video.py check toothbrush`, then `python make_video.py final toothbrush`. On a normal
   computer, `final` gives full 1080x1920 quality directly.

`clip/make_plan.py` is the script that writes `plan.json`: edit the beats there, then run it from inside the clip
folder.

## How it was rendered here (a cloud machine with no GPU and no Blender install)

- Blender 5.3 came from the `bpy` Python package. `engine-patch/blender-standin.py` stands in for the `blender`
  command.
- With software graphics, Blender crashes after about 6 frames. `engine-patch/render-chunks.patch` adds
  `RENDER_CHUNK=5`, which renders 5 frames per Blender run.
- The voice is Kokoro (am_puck), because the Microsoft voice was not reachable.
- The engine rendered at 540x960; the result was scaled to 1080x1920 with ffmpeg.
