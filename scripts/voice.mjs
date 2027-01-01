// free local narrator (Kokoro). usage: node voice.mjs lines.json outDir
import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module'; import { pathToFileURL } from 'node:url';
const req = createRequire(new URL('../engine/package.json', import.meta.url)), main = req.resolve('kokoro-js'), esm = path.join(path.dirname(main), 'kokoro.js');
const { KokoroTTS } = await import(pathToFileURL(fs.existsSync(esm) ? esm : main));
const [lines, out] = process.argv.slice(2), L = JSON.parse(fs.readFileSync(lines)), t = await KokoroTTS.from_pretrained('onnx-community/Kokoro-82M-v1.0-ONNX', { dtype: 'q8', device: 'cpu' });
for (const l of L) { const a = await t.generate(l.text, { voice: l.voice, speed: l.speed }); await a.save(path.join(out, l.file)); }
