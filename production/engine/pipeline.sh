#!/bin/bash
# wrinkly-fingers v3 STYLE 2.0 pipeline: render -> grade+sub -> QC -> gate
set -x
export PATH=/home/user/bin:$PATH PYTHONPATH=/home/user/.pydeps
cd "${STUDIO_PRODUCTIONS:-/home/user/productions}/wrinkly-fingers"
FF=/home/user/bin/ffmpeg
KIT="${STUDIO_PRODUCTIONS:-/home/user/productions}/reference/shared-kit"

echo "=== 1. RENDER (reelforge circle mode) ==="
python3 /home/user/hinglish-channel-pack-v2/tools/reelforge.py build-spec.json vo.wav render-base.mp4 --no-loudnorm || exit 1

echo "=== 2. GRADE + SOFT SUB-ANIM + DELIVERY ==="
# grade v4.2 FINAL (user: "its blurred" -> forensics -> this): NO bloom (screen blend hazed the
# high-key paper at any opacity: band sharpness 1184 no-bloom vs 543 at screen .02), NO contrast
# boost (eq contrast=1.03 clipped highlights -> 4554->744), mood kept via saturation 1.07 +
# vignette 0.6545, unsharp 5:5:0.7 micro-contrast, grain 3.5, crf19 medium.
# -> sub overlay (softened §19: scale 800, slice .95-3.11, fades, x40 y1565)
$FF -y -v error -i render-base.mp4 -i "$KIT/assets-ui/sub-anim.mp4" -filter_complex "
[0:v]eq=saturation=1.07,vignette=0.6545,unsharp=5:5:0.7,noise=alls=3.5:allf=t[g];
[1:v]trim=0.95:3.11,setpts=PTS-STARTPTS,scale=800:-1,format=rgba,
fade=t=in:st=0:d=0.25:alpha=1,fade=t=out:st=1.86:d=0.30:alpha=1[btn];
[g][btn]overlay=40:1565:enable='between(t,42.26,44.42)'[vout]" \
-map "[vout]" -map 0:a -c:v libx264 -crf 20 -maxrate 16M -bufsize 32M -preset medium -pix_fmt yuv420p -c:a copy -movflags +faststart wrinkle-short-v4.mp4 || exit 1

echo "=== 3. QC GRABS (frame1 / formula / CTA / closer) ==="
$FF -y -v error -i wrinkle-short-v4.mp4 -ss 0.05 -frames:v 1 qc5-frame1.jpg
$FF -y -v error -i wrinkle-short-v4.mp4 -ss 35.20 -frames:v 1 qc5-formula.jpg
$FF -y -v error -i wrinkle-short-v4.mp4 -ss 43.40 -frames:v 1 qc5-cta.jpg
$FF -y -v error -i wrinkle-short-v4.mp4 -ss 53.70 -frames:v 1 qc5-closer.jpg
$FF -y -v error -i wrinkle-short-v4.mp4 -ss 34.75 -frames:v 1 qc5-count6.jpg
$FF -y -v error -i wrinkle-short-v4.mp4 -ss 30.20 -frames:v 1 qc5-tread.jpg

echo "=== 4. AUDIO PROOF (stream copy = mix untouched) ==="
$FF -y -v error -i render-base.mp4 -vn -c:a copy /tmp/base-aac.m4a
$FF -y -v error -i wrinkle-short-v4.mp4 -vn -c:a copy /tmp/vid-aac.m4a
md5sum /tmp/base-aac.m4a /tmp/vid-aac.m4a

echo "=== 5. GATE (loudness fail = VO waiver by design) ==="
# F7 fix (playbook): gate exit code must propagate — no pipe on the gate
set -o pipefail
python3 /home/user/hinglish-channel-pack-v2/tools/build_check.py wrinkle-short-v4.mp4 > /tmp/gate-out.txt 2>&1
GATE_RC=$?
tail -25 /tmp/gate-out.txt
echo "gate rc=${GATE_RC} (waived loudness must be PRINTED above, never hidden)"

echo "=== PIPELINE DONE ==="
ls -la wrinkle-short-v4.mp4