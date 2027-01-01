---
name: in-this-town
description: Makes "In this town..." Roblox-style story shorts (vertical 9:16) from one idea - script, 3D characters, camera, narrator, captions, heavy bass hits and music - rendered locally for free. Use when the user asks for an "in this town" video, a Roblox aura or story short, a Renn video, or wants to turn an idea into a blocky 3D story reel.
license: MIT (characters excluded, see NOTICE.md)
metadata:
  author: Ali Solanki (https://alisolanki.com)
---

# In this town

One idea in, one finished vertical video out. You write a story file (JSON); the engine makes the picture, voice, music and bass.

`SKILL_DIR` below is this skill's base directory. Quote it: the path may contain spaces.

## First use
```bash
bash "$SKILL_DIR/scripts/setup.sh"
```
Needs Node 22+, Python 3.9+ and ffmpeg. Downloads three.js, GSAP, the narrator and numpy into the skill folder. No account or API key.

## Steps
1. **Idea.** Get the idea and the style (`dusk`, `night`, `morning`, `storm`). If the user gave an idea but no style, use `dusk`. Do not ask more than one question.
2. **Script.** Read `references/story.md`, then write 5 to 9 short lines. Show the script to the user in chat and go on unless they asked to approve it first.
3. **Story file.** Write `<name>.json` in the user's folder, never inside the skill. Fields are in `references/story-file.md`; the files in `examples/` are complete ones.
4. **Check.** `python3 "$SKILL_DIR/scripts/build.py" <name>.json --check`. It names every mistake and every line that does not fit its shot. Fix them.
5. **Pictures.** Same command with `--snap`. Look at `<name>.snaps.jpg`. Fix a shot if a face is hidden, someone is cut off, a caption covers a face, or two people overlap.
6. **Build.** Same command with no flag (about 1 minute per 8 seconds of video; run it in the background if it is long). Look at `<name>.sheet.jpg` and read the loudness line: about -14 LUFS, peak below 0 dB.
7. **Hand over** the mp4. Say you checked pictures, timing and levels but cannot hear it, and ask for a listen on headphones.

## What makes it hit
- **Silence, then bass.** The shot before the big moment has `"gap": 0.45` and `"sfx": ["riser"]`; the next has `"drop": true` and `"hit": 1.25`. Use one drop per video.
- **Few hits.** A hit on shot one, the drop, and one or two more. If every shot hits, none do.
- **Few words.** 2 to 5 per shot. The calm one never explains.
- **Cut on the beat.** Shot lengths are in beats of 85 BPM (0.71 s), so cuts, hits and music always line up.

## Limits
- Only the poses, faces, cameras and effects in `references/story-file.md` exist. For anything else, write a custom scene (`"scene": "my-scene.js"`) starting from a copy of `engine/director.js`.
- Renn, the sweeper and the baker belong to their creator: see `NOTICE.md`. For other people, define your own under `characters`.
- Do not copy another creator's story, lines or audio. Use `"audio"` only with a track the user has the rights to.
