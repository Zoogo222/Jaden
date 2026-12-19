# In This Town, Everyone Has A SECRET

A 3-part "In this town..." Roblox story Short, made with
[town-story-engine](https://github.com/CocajolaOffical/town-story-engine).

![The cast](cast_new_characters.png)

| file | what |
|---|---|
| `videos/` | **the finished videos**: Part 1, Part 2 and Part 3 (1080x1920, about 50 s each, with captions, sound and music), ready to post |
| `script.txt` | Part 1 narration (244 words, 50 s) |
| `narration_preview.mp3` | Part 1 read by the free offline Kokoro voice, so you can hear the pacing |
| `engine_files/` | copy this into your town-story-engine folder to edit or re-make the videos: all 3 staged parts, voices and timings, the 3 new characters, and 10 new props (rope, flashlight, flagpole, mailbox, tree, chimney, cloud, podium, armchair, clock tower; also as `new_props.patch`) |
| `cast_new_characters.png` | Kai plus the new characters: Hana, Vex and Mom (June) |
| `thumbnails/` | covers for Part 1 (vertical + YouTube wide), Part 2 and Part 3 |
| `PROMPTS_AND_SOCIALS.md` | prompts to make each part, an AI thumbnail prompt, and captions, titles, hashtags and pinned comments for TikTok, YouTube Shorts, Instagram, Facebook, Snapchat, X/Threads and Pinterest |
| `next_parts/` | Part 2 and Part 3 scripts + what each needs |
| `tools/no_gpu_blender/` | how these videos were rendered on a server with no Blender app and no graphics card |
| `tools/` | `mix_character.py` (make new characters with no Roblox install), `draw_avatar.py` (draw a character to a PNG with no Blender), `make_thumbnail.py` |

## Make the video

1. Copy everything inside `engine_files/` into your town-story-engine folder (say yes to merging folders).
2. Open that folder in Claude Code and paste prompt **A** from `PROMPTS_AND_SOCIALS.md`.
3. The finished video lands in `bounce/clips/everyone_has_a_secret/out.mp4`. Parts 2 and 3 are the clips `town_floating` and `mayors_secret`.

The videos in `videos/` were drawn at 540x960 and upscaled to 1080x1920. Re-make them with `make_video.py final` on a PC with Blender for sharper full-HD frames.

## Make more characters

```
python tools/mix_character.py <engine folder> coach --like dad --shirt-from principal --hair-from gary --skin "#A0704B" --height 1.15 --role "the gym coach"
python tools/make_thumbnail.py <engine folder> thumbnails
```
