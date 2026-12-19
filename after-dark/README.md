# In This Village, No One Leaves After Dark (Part 1)

A vertical (9:16) Roblox-style "In this town..." story Short, set in a **log-cabin village in a forest**. Made with
the [Town Story Engine](https://github.com/CocajolaOffical/town-story-engine).

| file | what |
|---|---|
| `out_1080x1920.mp4` | **the video to post**: 1080x1920 (upscaled), about 51 s, narration, one-word captions, sound effects, background music |
| `out.mp4` | the same video at the size it was drawn (540x960) |
| `thumbnail.png` | cover for Shorts / TikTok / Reels (1080x1920) |
| `thumbnail_16x9.png` | thumbnail for YouTube / Facebook (1280x720) |
| `SOCIALS.md` | titles, captions and hashtags for every app, AI thumbnail prompts, **Part 2 and Part 3 scripts**, and prompts to make them |
| `clip/` | the video project: `script.txt`, `plan.json` (staging), `timings.json`, the narration (`audio/vo_raw.mp3`) |
| `engine-additions/` | the new **forest_village** set, plus `engine.patch` (adds the tree-bark Night Keeper) |
| `thumbnail-scene/plan.json` | the one-shot scene the thumbnail was rendered from |

## The script (214 words, about 51 s)

> In this village, if you're outside after dark, the ground swallows you. So when the sunset bell rings, everybody
> runs home. The mailman was late once. Now he lives underground. I'm Leo, the slowest kid in the whole village.
> Every single night, I barely make it inside. My grandma told me one secret. The Night Keeper can't touch anyone
> glowing with fireflies. Then one evening, my little sister Mia chased her ball into the forest. The bell rang.
> Everyone slammed their doors. Mia didn't come back. So I ran out after her. The sun went down, and the ground
> cracked open. Mia was already sinking up to her waist. Then the Night Keeper climbed out of the trees. Its eyes
> glowed red. Dad screamed from the window, but nobody would open their door. I started sinking too. That's when I
> remembered why I'm always last home. I stop every night to watch the fireflies. And I know exactly where they
> sleep. I yelled as loud as I could. Hundreds of fireflies flew out of the trees and covered us. We glowed like
> lanterns. The Night Keeper screamed and sank back into the forest. The ground spat us right back out. Now
> everybody waits for me after the bell. Except the mailman. He's still underground.

- **Rule:** outside after dark, the ground swallows you.
- **Loophole:** the Night Keeper can't touch anyone glowing with fireflies.
- **Twist:** Leo is always last home because he stops to watch the fireflies, so he knows where they sleep.
- **Ending:** callback to the mailman, who is still underground.
- **Cast:** Leo (`red`), Mia (`mia`), Dad (`dad`), Grandma (`grandma`), the mailman (`fogg`), Jax, Ben, Nora, Kai.
  The Night Keeper is the engine's stone giant re-coloured as a tree-bark giant with red eyes.

## Make the full 1080x1920 version on your own computer

This video was drawn on a cloud machine with no graphics card, so it is in preview size (540x960). On a normal PC
the full-size version takes about 5 to 30 minutes:

1. Put `engine-additions/bounce/render/setlib/forest_village.py` and `.json` into the engine's
   `bounce/render/setlib/` folder, and apply `engine-additions/engine.patch` (or ask Claude: *"apply this patch"*).
2. Copy the `clip/` folder to `bounce/clips/after_dark/` in the engine.
3. Run `python make_video.py final after_dark` (or tell Claude *"render after_dark in final quality"*).

Want real music? Save an instrumental track as `bounce/clips/after_dark/audio/music.mp3` and run
`python make_video.py post after_dark`.

## Notes

- Narration: the free offline **Kokoro** voice (`am_puck`), because the free Microsoft voice could not be reached
  from the cloud machine. You can record your own voice as `clip/audio/vo_raw.mp3` and run the `voice` step again.
- I checked the pictures, but I can't hear the audio: please listen to the voice and sound before posting.
- Places the checker let through on purpose (shown on screen a different way): "home" (the village cabins are the
  homes), "inside" (Leo dives through his cabin door), "window" (Dad stands at his cabin's glowing window),
  "trees" (the pine forest is the background), "sleep" (the fireflies rest in a glowing pile), "sank" (the Night
  Keeper sinks behind the trees).
