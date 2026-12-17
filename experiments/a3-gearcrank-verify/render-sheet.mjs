// render-sheet.mjs — draws the scene at 6 crank angles in headless Chrome → out/gearcrank-sheet.png (visual QA only)
import esbuild from 'esbuild'; import { chromium } from 'playwright-core'; import { spawn } from 'node:child_process'; import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os'; import { fileURLToPath } from 'node:url';
const HERE = path.dirname(fileURLToPath(import.meta.url)), OUT = path.join(HERE, 'out'); fs.mkdirSync(OUT, { recursive: true });
const SCENE = path.join(HERE, '../../production/kits/mechanism-kit/src/tests/scene-gearcrank.ts');
fs.writeFileSync(path.join(OUT, 'sheet-entry.ts'), `import {drawGearCrank} from ${JSON.stringify(SCENE)};
const TH=[0,Math.PI/3,Math.PI/2,Math.PI,4.2,5.4];const root=document.body;root.style.margin='0';
for(const t of TH){const c=document.createElement('canvas');c.width=960;c.height=540;root.appendChild(c);const g=c.getContext('2d')!;g.scale(0.5,0.5);drawGearCrank(g,t,1920,1080);g.setTransform(1,0,0,1,0,0);g.fillStyle='#000';g.font='20px sans-serif';g.fillText('θ = '+t.toFixed(2)+' rad',14,28);}
(window as any).__done=true;`);
esbuild.buildSync({ entryPoints: [path.join(OUT, 'sheet-entry.ts')], bundle: true, format: 'iife', outfile: path.join(OUT, 'sheet.js'), logLevel: 'error' });
fs.writeFileSync(path.join(OUT, 'sheet.html'), '<!doctype html><body><script src="sheet.js"></script>');
const EXE = fs.readdirSync('/opt/pw-browsers').filter(d => d.startsWith('chromium_headless_shell')).map(d => `/opt/pw-browsers/${d}/chrome-headless-shell-linux64/chrome-headless-shell`)[0];
const ud = fs.mkdtempSync(path.join(os.tmpdir(), 'gc-')), port = 9555; const proc = spawn(EXE, ['--no-sandbox', `--remote-debugging-port=${port}`, `--user-data-dir=${ud}`, 'about:blank'], { stdio: 'ignore' });
let br; for (let i = 0; i < 100 && !br; i++) { try { br = await chromium.connectOverCDP(`http://127.0.0.1:${port}`); } catch { await new Promise(r => setTimeout(r, 100)); } }
try { const page = await (br.contexts()[0] || await br.newContext()).newPage(); await page.setViewportSize({ width: 1920, height: 1620 }); await page.goto('file://' + path.join(OUT, 'sheet.html')); await page.waitForFunction(() => window.__done, null, { timeout: 60000 });
  await page.screenshot({ path: path.join(OUT, 'gearcrank-sheet.png') }); console.log('wrote out/gearcrank-sheet.png'); } finally { await br.close().catch(() => {}); proc.kill('SIGKILL'); }
