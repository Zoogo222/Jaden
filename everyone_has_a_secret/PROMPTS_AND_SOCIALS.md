# Everyone Has A SECRET: prompts, thumbnails and posts for every app

Series: **"In this town, everyone has a secret"** · 3 parts, about 50 seconds each, vertical 1080x1920.

| part | title | script | thumbnail |
|---|---|---|---|
| 1 | Everyone Has A SECRET | `script.txt` (244 words, 50 s) | `thumbnails/thumbnail_vertical.png` (+ `thumbnail_wide.png` for YouTube) |
| 2 | The Whole Town Is FLOATING | `next_parts/part2_script.txt` (210 words, ~48 s) | `thumbnails/thumbnail_part2.png` |
| 3 | The Mayor's SECRET | `next_parts/part3_script.txt` (217 words, ~50 s) | `thumbnails/thumbnail_part3.png` |

---

## 1. The prompts

### A. Make Part 1 (paste into Claude Code, opened in your town-story-engine folder)

Copy everything in `engine_files/` into your town-story-engine folder first. It merges in: the staged video,
the voice, and the 3 new characters. Then paste this:

```
Make the video "everyone_has_a_secret". The script, plan.json, voice (audio/vo_raw.mp3) and timings are
already in bounce/clips/everyone_has_a_secret, and the new characters hana, vex and june are in
assets/avatars_classic. plan.json already passes `python make_video.py check` with 0 problems.
1. Run `python make_video.py voice everyone_has_a_secret --target 50` so the timings match my voice setting
   (keep audio/vo_raw.mp3 if I like it, or delete it first for a fresh voice).
2. Run check and fix anything it lists.
3. Run preview, look at every contact sheet, and fix wrong places, hidden faces or anyone tiny.
4. Run final. Tell me where out.mp4 is.
```

### B. Make Part 2 and Part 3 (same folder, paste one at a time)

```
Use the town-story-scripts and make-town-video skills. Make a video called "town_floating" from this exact
script (word for word): <paste next_parts/part2_script.txt>. Cast: I = kai, hana, vex, mom = june,
mayor = mayor, ben, lunchlady. It is Part 2 of everyone_has_a_secret: same characters, same look.
The lines need a rope, a flagpole, a mailbox, a tree and a chimney. Build any of those that the engine
does not have yet (a prop in render/proplib.py + propinfo.py), or tell me which lines to change.
```

```
Same again for Part 3: video "mayors_secret" from next_parts/part3_script.txt, word for word.
Cast: I = kai, hana, vex, mom = june, mayor = mayor. Needs: a deep hole under the town hall, a podium,
an armchair, flashlights, a clock tower. Build what's missing, or suggest a small line change.
```

### C. Thumbnail prompt for an AI image tool (only if you want a different look)

The finished thumbnails in `thumbnails/` already use the real characters. If you'd still like an AI version:

```
Vertical 9:16 YouTube Shorts thumbnail, bright Roblox style 3D render. A blocky classic Roblox R6 boy with
dark brown skin, curly black hair and a yellow zip hoodie is sunk to his waist in a cracked dirt hole in a
green grass field, both arms thrown up, huge shocked eyes. Behind him on the right, a pale blocky boy in a
black suit and tie with messy black hair grins and points at him. On the left, a mom in a yellow striped
shirt is sunk to her shoulders, crying. Sunset sky, purple at the top fading to orange. Huge bold white
text at the top "EVERYONE HAS", below it giant yellow text "A SECRET", thick black outlines.
Purple sticker "DON'T TELL". High contrast, no logos, no watermarks.
```

---

## 2. Part 1: Everyone Has A SECRET

**On-screen first frame text (optional):** `EVERYONE HAS A SECRET 🤫`
**End card (last 0.5 s, optional):** `PART 2 👀`

### TikTok
**Caption:**
> In this town, secrets make you sink 🤫⬇️ What's YOUR secret? (don't tell Vex) #roblox #robloxstory #inthistown #robloxanimation #storytime #fyp

**Pinned comment:** `Part 2: the whole town is FLOATING 🎈 follow so you don't miss it`
**Cover:** `thumbnail_vertical.png` (in the app, choose "Upload cover").

### YouTube Shorts
**Title:** `Everyone Has A SECRET 🤫 #roblox #shorts`
**Description:**
> In this town, everyone has a secret, and secrets make you sink. Kai has the heaviest one in town. Then the new kid shows up, and he can smell secrets...
>
> Part 2 ➜ (add the link when it's up)
>
> #roblox #robloxstory #inthistown #robloxanimation #shorts

**Tags:** roblox, roblox story, in this town, roblox animation, roblox shorts, everyone has a secret, secrets, funny roblox
**Pinned comment:** `Who should get their secret exposed in Part 2? 👇`
**Thumbnail:** Shorts take their cover from the video; pick the best frame. For a long upload or a compilation, use `thumbnail_wide.png` (1280x720).

### Instagram Reels
**Caption:**
> In this town, everyone has a secret... and secrets make you SINK 🕳️
> Kai's is the heaviest one in town 😳
> Part 2 coming soon 🎈
> .
> #roblox #robloxstory #robloxanimation #inthistown #reels #robloxedit #storytime

**Cover:** upload `thumbnail_vertical.png`, and in "Edit profile grid" pick the middle so the title shows.
**Story repost:** the cover with the poll sticker: `Would you tell your secret? YES / NEVER`

### Facebook Reels
> In this town, keeping a secret makes you sink into the ground 😳 Watch what happens when Kai tells his...
> #roblox #robloxstory #inthistown #reels

### Snapchat Spotlight
> secrets make you sink in this town 🤫⬇️ #roblox #robloxstory #inthistown

### X (Twitter) / Threads
> in this town, everyone has a secret and secrets make you sink 🕳️
>
> part 1 👇 (attach the video)
>
> #roblox #robloxanimation

### Pinterest (Idea / video pin)
**Title:** `Everyone Has A Secret: Roblox Story Short`
**Description:** `A funny Roblox story: in this town, secrets make you sink into the ground. Part 1 of 3.`
**Board:** Roblox Stories

---

## 3. Part 2: The Whole Town Is FLOATING

**Story so far (for the description):** after Kai tells his secret, the whole town tells theirs, and everyone
floats away. Only Hana is still on the ground, because she still has one secret.

### TikTok
> Part 2: everyone told their secret... now NOBODY can come down 🎈😱 #roblox #robloxstory #inthistown #part2 #robloxanimation #fyp

**Pinned comment:** `Part 3: the MAYOR has been sinking for 40 years 🎩🕳️`

### YouTube Shorts
**Title:** `The Whole Town Is FLOATING 🎈 (Part 2) #roblox #shorts`
**Description:**
> Part 2 of Everyone Has A Secret. Telling a secret makes you float, and everyone just told theirs. Only Hana is still on the ground...
> Part 1 ➜ (link) · Part 3 ➜ (link)
> #roblox #robloxstory #inthistown #shorts

**Pinned comment:** `What do YOU think Hana's secret is? 👀`

### Instagram Reels
> Part 2 🎈 The whole town told their secrets... and now they can't come down 😭
> Hana is the only one still on the ground. Why? 👀
> #roblox #robloxstory #robloxanimation #inthistown #part2 #reels

### Facebook Reels
> Part 2: when everybody tells the truth at once... 🎈 #roblox #robloxstory #inthistown

### Snapchat Spotlight
> part 2: the whole town is floating 🎈 #roblox #inthistown

### X / Threads
> part 2: everyone told their secret and now the whole town is stuck in the clouds 🎈
> (reply to your Part 1 post so it becomes a thread)

---

## 4. Part 3: The Mayor's SECRET

**Story:** the mayor has been sinking for forty years. Kai and Hana climb down the hole and find out he's been
keeping everybody else's secrets so they can float.

### TikTok
> Part 3: the mayor has been sinking for 40 YEARS 🎩🕳️ #roblox #robloxstory #inthistown #part3 #robloxanimation #fyp

**Pinned comment:** `Hana covered Kai's ears for ONE secret... Part 4? 👀`

### YouTube Shorts
**Title:** `The Mayor's SECRET 🎩 (Part 3) #roblox #shorts`
**Description:**
> Part 3 of Everyone Has A Secret. Only the mayor's top hat is still showing, and the hole is getting bigger...
> Part 1 ➜ (link) · Part 2 ➜ (link)
> #roblox #robloxstory #inthistown #shorts

**Pinned comment:** `Should Part 4 finally reveal Hana's secret? 🤫`

### Instagram Reels
> Part 3 🎩 The mayor's secret is SO heavy it's pulling the whole town into the ground 😳
> #roblox #robloxstory #robloxanimation #inthistown #part3 #reels

### Facebook Reels
> Part 3: what's under the town hall? 🕳️ #roblox #robloxstory #inthistown

### Snapchat Spotlight
> part 3: the mayor's secret 🎩🕳️ #roblox #inthistown

### X / Threads
> part 3: the mayor has been sinking for forty years and nobody noticed 🎩🕳️ (reply in the same thread)

---

## 5. Posting plan

| day | post |
|---|---|
| day 1 | Part 1 on every app (same video, each app's caption above) |
| day 2-3 | Part 2 once Part 1 has stopped growing. Edit Part 1's pinned comment / description to link it. |
| day 4-6 | Part 3, same again. Then a YouTube **playlist** "Everyone Has A Secret" with all 3, and use `thumbnail_wide.png` if you upload a full compilation. |

- Use the **same sound and first-frame style** across all three, so people recognise the series.
- On TikTok, add all 3 to a **Playlist** (profile → Playlists) and put "Part 1/2/3" in the cover text.
- Write what worked (views, how many watched to the end) in your engine's `my-notes/what-works.md`; Claude
  reads it before writing the next script.
