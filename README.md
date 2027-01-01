<div align="center">

# In this town

**One idea in. A finished 3D story short out.**

A [Claude Code](https://claude.com/claude-code) skill that writes, builds, narrates and scores "In this town..." videos on your own computer.<br>Free. No account. No API key. No video credits.

Made by **[Ali Solanki](https://alisolanki.com)**

[Examples](#examples) · [What it does](#what-it-does) · [Install](#install) · [Use](#use) · [How it works](#how-it-works) · [Make it yours](#make-it-yours)

</div>

## Examples

Every frame, voice line, note and bass hit below was made by this skill. **Click a video to watch it with sound.** Use headphones: the bass is the point.

| Nobody beats Renn | Never wake the baker | Kade is late |
|:---:|:---:|:---:|
| [![Nobody beats Renn](media/nobody-beats-renn.gif)](media/nobody-beats-renn.mp4) | [![Never wake the baker](media/never-wake-the-baker.gif)](media/never-wake-the-baker.mp4) | [![Kade is late](media/kade-is-late.gif)](media/kade-is-late.mp4) |
| Style: `dusk` | Style: `night` | Style: `morning`, with a custom character |
| [Watch with sound](media/nobody-beats-renn.mp4) · [Story file](examples/nobody-beats-renn.json) | [Watch with sound](media/never-wake-the-baker.mp4) · [Story file](examples/never-wake-the-baker.json) | [Watch with sound](media/kade-is-late.mp4) · [Story file](examples/kade-is-late.json) |

## What it does

You type one sentence. Claude and the skill do the rest:

| | |
|---|---|
| **Script** | 5 to 9 deadpan lines, built on a story shape that works for this format |
| **3D scenes** | Blocky characters in knitted clothes, a timbered village, moon, auras, shockwaves, flying bricks |
| **Camera** | Seven camera types, cut on the beat, with shake and punch-in on every hit |
| **Narrator** | A natural voice that runs on your computer |
| **Captions** | Gold serif capitals, placed clear of Instagram's buttons |
| **Music and effects** | An original dark 85 BPM track, generated fresh for your story |
| **Bass** | Hits that dive to about 32 Hz, right after a moment of total silence |
| **Output** | 1080 x 1920, 30 fps MP4 at -14 LUFS, ready for Reels, Shorts and TikTok |

## Install

You need [Node 22+](https://nodejs.org), Python 3.9+, [ffmpeg](https://ffmpeg.org/download.html) and [Claude Code](https://claude.com/claude-code).

**1. Get the skill**
```bash
git clone https://github.com/alisolanki/roblox-ai-video-skill.git ~/.claude/skills/in-this-town
```

**2. Set it up (once, under a minute)**
```bash
bash ~/.claude/skills/in-this-town/scripts/setup.sh
```

Everything stays inside that folder. The narrator voice (about 90 MB) downloads with your first video. Tested on macOS; Linux should work, and Windows needs WSL.

## Use

Open Claude Code and type an idea and a style:

> Use in-this-town. Idea: nobody in town is allowed to wake the baker. Style: night.

Styles: `dusk` · `night` · `morning` · `storm`

Then talk to it like an editor: *"make the punch hit harder"*, *"add a pause before the last line"*, *"give him silver hair"*.

## How it works

```mermaid
flowchart LR
    A[Your idea] --> B[Claude writes<br>the script]
    B --> C[Story file<br>shots, lines, hits]
    C --> D[Check<br>does every line fit?]
    D --> E[Preview<br>one picture per shot]
    E --> F[3D render<br>three.js]
    C --> G[Narrator<br>on your computer]
    C --> H[Music, effects, bass<br>generated from the shots]
    F --> I[Finished MP4]
    G --> I
    H --> I
```

1. **Script.** Claude turns your idea into a rule, a challenger, a held breath, a drop and a dry last line.
2. **Story file.** The script becomes one small JSON file listing each shot: who is in it, the camera, the line, the hit. Picture and sound both read this file, so they stay in time.
3. **Check.** Before anything renders, the skill makes sure every line fits its shot and says exactly what to fix.
4. **Preview.** You get a picture of every shot in about 20 seconds.

   ![One picture per shot](examples/preview.jpg)

5. **Build.** Picture, voice, music and bass are made and mixed into one video. Allow about a minute for every 8 seconds of video on an 8 GB Mac.

### Why the bass hits

Most tools add a thump and turn it up. This does three things instead:

1. **Silence first.** The music cuts out completely for about half a second.
2. **Then very low bass.** The hit dives from 150 Hz to about 32 Hz, with added harmonics so phone speakers can play it too.
3. **Everything else ducks.** The music dips under each hit, so nothing competes with it.

## Make it yours

A shot looks like this:

```json
{ "beats": 2.5, "cam": "group", "drop": true, "hit": 1.25, "fx": ["glow", "shock"],
  "cast": [
    { "who": "sweeper", "x": -2.1, "yaw": 62, "pose": "punch", "face": "angry" },
    { "who": "renn", "x": 1.5, "yaw": -14, "pose": "pockets" }
  ] }
```

Add your own character by changing a few colours:

```json
"characters": {
  "kade": { "base": "sweeper", "knit": "#5000fa", "skin": "#c98d5f", "hairColor": "#d9dbe6" }
}
```

Build it without Claude:

```bash
python3 scripts/build.py examples/nobody-beats-renn.json
```

Add `--snap` for pictures only, or `--check` to test the timing.

- [Every shot, camera, pose and effect](references/story-file.md)
- [How to write the story](references/story.md)

<details>
<summary><b>What is in this repository</b></summary>

| Folder | What it holds |
|---|---|
| `SKILL.md` | The instructions Claude follows |
| `engine/` | Characters, village, camera and effects |
| `scripts/` | Setup, builder, sound engine and narrator |
| `references/` | Story guide and story file fields |
| `examples/` | The three stories above, ready to build |
| `media/` | The finished example videos |
| `licenses/` | Licences of the open-source work it builds on |

</details>

## Credits

Created by **[Ali Solanki](https://alisolanki.com)**.

The character style kit is adapted from [claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) by Artem Novitckii (MIT), and the pacing research from [roblox-reels-skill](https://github.com/playlikemen/roblox-reels-skill) by playlikemen (MIT). Full list in [NOTICE.md](NOTICE.md).

The code is [MIT licensed](LICENSE). **Renn, the sweeper and the baker are not:** they belong to their original creator, so read [NOTICE.md](NOTICE.md) before using them commercially. Not affiliated with or endorsed by Roblox or Anthropic.
