# In this town

A Claude Code skill that turns one idea into an "In this town..." story short: script, 3D block characters, narrator, captions, music and very heavy bass. It runs on your own computer, free, with no account or API key.

![Shots from the example](examples/preview.jpg)

## Install
```bash
git clone https://github.com/alisolanki/roblox-ai-video-skill.git ~/.claude/skills/in-this-town
```
```bash
bash ~/.claude/skills/in-this-town/scripts/setup.sh
```
You need [Node 22+](https://nodejs.org), Python 3.9+ and ffmpeg. Tested on macOS; Linux should work, Windows needs WSL.

## Use
Open Claude Code and ask:

> Use in-this-town. Idea: nobody in town is allowed to wake the baker. Style: night.

Claude writes the script, builds the shots, shows you pictures, then renders the video. Styles: `dusk`, `night`, `morning`, `storm`.

Without Claude: `python3 scripts/build.py examples/nobody-beats-renn.json`

## Good to know
- About 1 minute of rendering per 8 seconds of video on an 8 GB Mac.
- You can add your own people and colours: see `references/story-file.md`.
- Code is MIT. The characters are not: read `NOTICE.md` before you use them.
