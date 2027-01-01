#!/usr/bin/env python3
"""Turn a story file into a finished vertical video.

    build.py story.json                 full video: story.mp4, story.sheet.jpg and a report
    build.py story.json --check         only check the story and its timing (fast)
    build.py story.json --snap          one picture per shot, no render (about 20 seconds)
"""
import hashlib, json, os, re, shutil, subprocess as sp, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; ENGINE = ROOT / 'engine'; PY = ROOT / '.venv/bin/python'
if not (PY.exists() and (ENGINE / 'vendor/gsap.min.js').exists()): sys.exit(f'Run the one-time setup first:  bash "{ROOT}/scripts/setup.sh"')
if Path(sys.prefix).resolve() != (ROOT / '.venv').resolve(): os.execv(str(PY), [str(PY), *sys.argv])
sys.path.insert(0, str(ROOT / 'scripts')); import anim, sound  # noqa: E402
anim.KIT = ENGINE
WHO = ('renn', 'sweeper', 'baker'); STYLES = ('dusk', 'night', 'morning', 'storm'); CAMS = ('group', 'close', 'face', 'low', 'over', 'down', 'wide')
POSES = 'stand run hop leap crouch land cheer yell panic point flail shrug punch guard lie sitdown sip lookup pockets blown'.split()
FACES = dict(renn=('calm', 'shut', 'hurt', 'out'), sweeper=('calm', 'angry'), baker=('calm', 'shut'))
FX = ('glow', 'aura', 'shock', 'debris', 'dark', 'moon', 'whip'); SFX = ('whoosh', 'riser', 'steps', 'rumble', 'sparkle')


def load(path):
    s = json.loads(path.read_text()); bad = []; s.setdefault('style', 'dusk'); s.setdefault('bpm', 85); s.setdefault('accent', '#5000fa'); s.setdefault('voice', 'am_onyx'); B = 60 / s['bpm']
    ok = lambda v, allowed, where: v in allowed or bad.append(f'{where}: "{v}" is not one of {", ".join(allowed)}')
    ok(s['style'], STYLES, 'style'); chars = s.get('characters', {}); t = 0.
    for n, c in chars.items(): ok(c.get('base', n), WHO, f'characters.{n}.base')
    for i, h in enumerate(s['shots'], 1):
        w = f'shot {i}'; h.setdefault('cam', 'group'); ok(h['cam'], CAMS, w + ' cam'); h['t0'] = round(t, 4); h['len'] = h['beats'] * B; t += h['len']
        if not h.get('cast'): bad.append(f'{w}: needs at least one person in "cast"'); continue
        ids = []
        for c in h['cast']:
            c.setdefault('x', 0); c.setdefault('z', 4); ids.append(c.get('id', c['who'])); ok(c['who'], tuple(WHO) + tuple(chars), w + ' who'); base = chars.get(c['who'], {}).get('base', c['who'])
            for k in ('pose', 'then'):
                if k in c: ok(c[k], POSES, f'{w} {k}')
            for k in ('face', 'thenFace'):
                if k in c and base in FACES: ok(c[k], FACES[base], f'{w} {k}')
        if len(set(ids)) < len(ids): bad.append(f'{w}: the same person twice needs different "id" values')
        for k in ('on', 'glowOn'):
            if k in h: ok(h[k], tuple(ids), f'{w} {k}')
        for f in h.get('fx', []): ok(f, FX, w + ' fx')
        for f in h.get('sfx', []): ok(f, SFX, w + ' sfx')
        if h.get('gap', 0) >= h['len']: bad.append(f'{w}: the silence is longer than the shot')
        if 'caption' not in h and h.get('say'): h['caption'] = h['say'].upper()
        cap = h.get('caption', '')
        if len(cap) > 15 and '\n' not in cap and ' ' in cap: k = min((j for j, x in enumerate(cap) if x == ' '), key=lambda j: abs(j - len(cap) / 2)); h['caption'] = cap[:k] + '\n' + cap[k + 1:]
        h['capIn'] = h['t0'] + .06; h['capOut'] = h['t0'] + h['len'] - (h.get('gap', 0) if h.get('gap') else 0)
    s['dur'] = round(t, 4); s['hits'] = [[h['t0'], h['hit']] for h in s['shots'] if h.get('hit')]
    if bad: sys.exit('Fix these in the story:\n  ' + '\n  '.join(bad))
    return s


def speak(s, work):
    """narrate each line once (cached), place it, and check that it fits"""
    jobs, todo = [], []; vd = work / 'voice'; vd.mkdir(parents=True, exist_ok=True)
    for h in s['shots']:
        if h.get('say'):
            j = dict(text=h['say'], voice=h.get('voice', s['voice']), speed=h.get('speed', s.get('speed', 1.05))); j['file'] = hashlib.sha1(json.dumps(j, sort_keys=True).encode()).hexdigest()[:12] + '.wav'; jobs.append((h, j))
            if not (vd / j['file']).exists(): todo.append(j)
    if todo:
        print(f'narrating {len(todo)} line(s) ...', flush=True); (vd / 'lines.json').write_text(json.dumps(todo)); r = sp.run(['node', str(ROOT / 'scripts/voice.mjs'), str(vd / 'lines.json'), str(vd)], capture_output=True, text=True)
        if r.returncode: sys.exit('narrator failed:\n' + r.stderr[-1500:])
    out, bad = [], []
    for n, (h, j) in enumerate(jobs):
        a = sound.read(vd / j['file']); st = h['t0'] + h.get('say_at', .12); e = st + len(a) / sound.SR; lim = h['t0'] + h['len'] - h.get('gap', 0); nxt = jobs[n + 1][0]['t0'] + jobs[n + 1][0].get('say_at', .12) if n + 1 < len(jobs) else s['dur']
        lim = lim if h.get('gap') else min(nxt, lim + .25, s['dur'])
        if e > lim + .02: bad.append(f'"{h["say"]}" runs {e - lim:.2f}s too long: give the shot {int(-(-(e - lim) * s["bpm"] / 60 // .5)) * .5:g} more beat(s), or fewer words')
        out.append((st, a, e))
    if bad: sys.exit('The narration does not fit:\n  ' + '\n  '.join(bad))
    return out


def loud(p):
    e = sp.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(p), '-af', 'ebur128=peak=true:framelog=quiet', '-f', 'null', '-'], capture_output=True, text=True, stdin=sp.DEVNULL).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+)', e)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+)', e)[-1])


def page(s, story, work):
    scene = (story.parent / s['scene']) if s.get('scene') else ENGINE / 'director.js'
    f = work / 'page.html'; f.write_text((ENGINE / 'kit.html').read_text() + ''.join(p.read_text() for p in (ENGINE / 'cast.js', ENGINE / 'world.js', scene)))
    anim.prepare(f, s, s['dur'], work / 'page', True)


def main():
    a = sys.argv[1:]
    if not a or a[0].startswith('-'): sys.exit(__doc__)
    story = Path(a[0]).resolve(); s = load(story); work = story.parent / '.work' / story.stem; work.mkdir(parents=True, exist_ok=True); out = story.with_suffix('.mp4')
    print(f'{len(s["shots"])} shots, {s["dur"]:.1f}s, style {s["style"]}')
    vox = [] if s.get('audio') else speak(s, work)
    for h in s['shots']: print(f'  {h["t0"]:5.2f}s  {h["len"]:.2f}s  {h["cam"]:6} {"HIT " if h.get("hit") else "    "}{h.get("say") or h.get("caption", "")}'.replace('\n', ' '))
    if '--check' in a: return
    page(s, story, work)
    if '--snap' in a:
        d = work / 'snaps'; shutil.rmtree(d, ignore_errors=True); anim.snapshots(work / 'page', [h['t0'] + h['len'] * .6 for h in s['shots']], d); fs = sorted(d.glob('*.png'))[:len(s['shots'])]
        for i, f in enumerate(fs): f.rename(d / f's{i:03d}.png')
        sh = story.with_suffix('.snaps.jpg'); sp.run(['ffmpeg', '-v', 'error', '-y', '-i', str(d / 's%03d.png'), '-vf', f'scale=300:-1,tile={min(8, len(fs))}x{-(-len(fs) // 8)}', '-frames:v', '1', str(sh)], check=True, stdin=sp.DEVNULL); print('pictures:', sh); return
    final = work / 'sound.wav'
    if s.get('audio') and not (story.parent / s['audio']).exists(): sys.exit(f'audio file not found: {s["audio"]}')
    if s.get('audio'): sp.run(['ffmpeg', '-v', 'error', '-y', '-t', str(s['dur']), '-i', str(story.parent / s['audio']), '-vn', '-af', f'afade=t=out:st={s["dur"] - .1}:d=.1', '-ar', '48000', str(final)], check=True, stdin=sp.DEVNULL)
    else:
        raw = work / 'raw.wav'; sound.make(s, [(x, y) for x, y, _ in vox], raw); g = -14 - loud(raw)[0]
        sp.run(['ffmpeg', '-v', 'error', '-y', '-i', str(raw), '-af', f'volume={g:.2f}dB,alimiter=limit=0.76:attack=2:release=60:level=disabled', '-ar', '48000', str(final)], check=True, stdin=sp.DEVNULL)
    silent = work / 'silent.mp4'; anim.render(work / 'page', silent)
    sp.run(['ffmpeg', '-v', 'error', '-y', '-i', str(silent), '-i', str(final), '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', str(out)], check=True, stdin=sp.DEVNULL)
    anim.sheet(out, out.with_suffix('.sheet.jpg'), min(8, len(s['shots']))); i, p = loud(out); d = anim.duration(out)
    print(f'loudness {i:.1f} LUFS, peak {p:.1f} dB, length {d:.2f}s (planned {s["dur"]:.2f}s)'); 
    if abs(d - s['dur']) > .1: print('WARNING: the length is off')
    print(f'done: {out}')


main()
