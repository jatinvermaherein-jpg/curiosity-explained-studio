import {createHash} from 'node:crypto';
import * as S from '../out/diallever.mjs';
let bad = 0;
for (const f of S.selfCheck()) { console.log((f.ok ? 'PASS ' : 'FAIL ') + f.check + ' — ' + f.detail); if (!f.ok) bad++; }
const snap1 = S.poseSnapshot(), snap2 = S.poseSnapshot();
const h = (s) => createHash('sha256').update(s).digest('hex');
console.log('snapshot sha256 run1', h(snap1)); console.log('snapshot sha256 run2', h(snap2), h(snap1) === h(snap2) ? 'IDENTICAL' : 'DIFFERENT');
console.log('registry parts:', S.PARTS_REGISTER.length);
console.log(snap1.split('\n')[0]);
if (bad) process.exit(1);
