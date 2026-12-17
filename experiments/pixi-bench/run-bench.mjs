// run-bench.mjs — headless A1 benchmark. Usage: node run-bench.mjs [--runs 3] [--only canvas,pixi]
import { chromium } from 'playwright-core'; import esbuild from 'esbuild'; import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os'; import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url'; import { execSync, spawn } from 'node:child_process';
const HERE = path.dirname(fileURLToPath(import.meta.url)), OUT = path.join(HERE, 'out'); fs.mkdirSync(path.join(OUT, 'frames'), { recursive: true });
const ASSETS = path.join(HERE, '../../production/kits/antique-book-kit/public/assets');
const args = process.argv.slice(2); const arg = (k, d) => { const i = args.indexOf(k); return i < 0 ? d : args[i + 1]; };
const DUMPONLY = args.includes('--dumponly'); const NOSHADE = args.includes('--noshade') || args.includes('--grad'); const RUNS = (NOSHADE || DUMPONLY) ? 0 : +arg('--runs', 3), ONLY = (arg('--only', 'canvas,canvas-rows,pixi,pixi-noaa,pixi-persp,pixi-persp-rows,ref')).split(',');
const EXE = process.env.CHROME || fs.readdirSync('/opt/pw-browsers').filter(d => d.startsWith('chromium_headless_shell')).map(d => `/opt/pw-browsers/${d}/chrome-headless-shell-linux64/chrome-headless-shell`)[0];
await esbuild.build({ entryPoints: [path.join(HERE, 'src/bench-page.ts')], bundle: true, format: 'iife', outfile: path.join(OUT, 'bundle.js'), target: 'chrome120', logLevel: 'error', define: { 'process.env.NODE_ENV': '"production"' } });
fs.writeFileSync(path.join(OUT, 'index.html'), '<!doctype html><meta charset=utf-8><body style="margin:0"><script src="/bundle.js"></script>');
const srv = http.createServer((req, res) => { const u = req.url.split('?')[0]; const f = u.startsWith('/assets/') ? path.join(ASSETS, u.slice(8)) : path.join(OUT, u === '/' ? 'index.html' : u.slice(1));
  fs.readFile(f, (e, d) => { if (e) { res.writeHead(404); return res.end(); } res.writeHead(200, { 'content-type': f.endsWith('.js') ? 'text/javascript' : f.endsWith('.html') ? 'text/html' : 'image/jpeg' }); res.end(d); }); }).listen(0, '127.0.0.1');
await new Promise(r => srv.on('listening', r)); const PORT = srv.address().port;
const kids = (pid) => { try { return execSync(`pgrep -P ${pid}`, { encoding: 'utf8' }).split('\n').filter(Boolean).map(Number); } catch { return []; } };
const tree = (pid) => { const all = [pid]; for (let i = 0; i < all.length; i++) all.push(...kids(all[i])); return all; };
const mem = (pid) => { let rss = 0, pss = 0; for (const p of tree(pid)) { try { rss += +fs.readFileSync(`/proc/${p}/status`, 'utf8').match(/VmRSS:\s+(\d+)/)[1]; pss += +fs.readFileSync(`/proc/${p}/smaps_rollup`, 'utf8').match(/Pss:\s+(\d+)/)[1]; } catch {} } return { rss: rss / 1024, pss: pss / 1024 }; };
const FLAGS = ['--no-sandbox', '--disable-gpu-compositing', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--disable-dev-shm-usage'];
let PORTN = 9400;
async function run(r, mode, sample) { const extra = (NOSHADE ? '&noshade=1' : '') + (args.includes('--grad') ? '&tex=grad' : '');
  const port = PORTN++, ud = fs.mkdtempSync(path.join(os.tmpdir(), 'pb-')); const proc = spawn(EXE, [...FLAGS, `--remote-debugging-port=${port}`, `--user-data-dir=${ud}`, 'about:blank'], { stdio: 'ignore' }); const pid = proc.pid;
  let peak = { rss: 0, pss: 0 }, timer, browser;
  try { for (let i = 0; i < 100; i++) { try { browser = await chromium.connectOverCDP(`http://127.0.0.1:${port}`); break; } catch { await new Promise(r => setTimeout(r, 100)); } }
    if (!browser) throw new Error('chrome did not start');
    if (sample) timer = setInterval(() => { const m = mem(pid); peak = { rss: Math.max(peak.rss, m.rss), pss: Math.max(peak.pss, m.pss) }; }, 120);
    const ctx = browser.contexts()[0] || await browser.newContext(); const page = await ctx.newPage(); await page.setViewportSize({ width: 1080, height: 1920 }); page.on('pageerror', e => console.error('pageerror', e.message)); page.on('console', m => { if (m.type() === 'error') console.error('console', m.text()); });
    await page.goto(`http://127.0.0.1:${PORT}/?r=${r}&mode=${mode}${extra}`, { waitUntil: 'commit', timeout: 60000 }); await page.waitForFunction(() => window.__result, null, { timeout: 280000, polling: 250 });
    const res = await page.evaluate(() => window.__result); if (res.error) throw new Error(res.error); res.peak = peak; res.version = browser.version(); return res; }
  finally { clearInterval(timer); try { await browser?.close(); } catch {} proc.kill('SIGKILL'); await new Promise(r => setTimeout(r, 400)); try { fs.rmSync(ud, { recursive: true, force: true, maxRetries: 8, retryDelay: 250 }); } catch {} }
}
const stat = (a) => { const s = [...a].sort((x, y) => x - y); const m = a.reduce((x, y) => x + y, 0) / a.length; return { mean: +m.toFixed(1), median: +s[s.length >> 1].toFixed(1), p95: +s[Math.floor(s.length * .95)].toFixed(1), min: +s[0].toFixed(1), max: +s[s.length - 1].toFixed(1) }; };
const env = { cpus: os.cpus().length, cpuModel: os.cpus()[0].model, memGB: +(os.totalmem() / 2 ** 30).toFixed(2), node: process.version, kernel: os.release(), chrome: EXE.split('/').slice(-3, -2)[0], date: new Date().toISOString() };
const results = { env, runs: RUNS, renderers: {}, sourceHashes: fs.existsSync(path.join(OUT, 'source-hashes.txt')) ? fs.readFileSync(path.join(OUT, 'source-hashes.txt'), 'utf8').trim().split('\n') : [] };
for (const r of ONLY) {
  const e = results.renderers[r] = { timing: [], hash: [] }; console.log('==', r);
  for (let k = 0; k < RUNS; k++) { const t = await run(r, 'time', true); e.timing.push({ totalMs: t.totalMs, fps: 90 / (t.totalMs / 1000), frame: stat(t.frameMs), prep: stat(t.prepMs), render: stat(t.renderMs), peak: t.peak, gl: t.info }); console.log(' time', k, `${(90 / (t.totalMs / 1000)).toFixed(2)} fps  rss ${t.peak.rss.toFixed(0)} pss ${t.peak.pss.toFixed(0)} MB`); }
  for (let k = 0; k < ((NOSHADE || DUMPONLY) ? 0 : 2); k++) { const h = await run(r, 'hash', false); e.hash.push({ allHash: h.allHash, sameProcessIdentical: h.sameProcessIdentical, hashes: h.hashesA }); console.log(' hash', k, h.allHash.slice(0, 16), 'same-process', h.sameProcessIdentical); }
  const d = await run(r, 'dump', false); for (const [i, u] of Object.entries(d.png)) fs.writeFileSync(path.join(OUT, 'frames', `${r}${args.includes('--grad') ? '-grad' : NOSHADE ? '-ns' : ''}_${String(i).padStart(2, '0')}.png`), Buffer.from(u.split(',')[1], 'base64'));
  e.crossProcessIdentical = (NOSHADE || DUMPONLY) ? null : e.hash[0].allHash === e.hash[1].allHash; e.chrome = d.ua;
}
fs.writeFileSync(path.join(OUT, `results-${ONLY.join('+')}${NOSHADE ? '-ns' : ''}${DUMPONLY ? '-do' : ''}.json`), JSON.stringify(results, null, 1)); srv.close(); console.log('done');
