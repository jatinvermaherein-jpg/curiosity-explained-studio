# Curiosity Explained Studio — portable CPU worker (HF Docker Space compatible)
# CPU-only by design: no mandatory GPU dependencies. Pinned runtimes.
FROM node:20.20.2-bookworm-slim
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
    ffmpeg python3 python3-pip ca-certificates curl tini fonts-liberation fonts-dejavu-core \
    libnss3 libatk1.0-0 libatk-bridge2.0-0 libcups2 libdrm2 libxkbcommon0 \
    libxcomposite1 libxdamage1 libxfixes3 libxrandr2 libgbm1 libasound2 libpango-1.0-0 libcairo2 \
 && rm -rf /var/lib/apt/lists/*
COPY infrastructure/portable/requirements.txt /tmp/requirements.txt
RUN pip3 install --no-cache-dir --break-system-packages -r /tmp/requirements.txt
WORKDIR /app
COPY production/ /app/production/
COPY infrastructure/portable/ /app/infra/
# real installs (P3 defect: no symlinks; lockfiles to be committed before first deploy)
WORKDIR /app/production/kits/antique-book-kit
RUN npm ci --omit=dev 2>/dev/null || npm install --omit=dev --no-audit --no-fund
WORKDIR /app/production/kits/airplane-remotion-kit
RUN npm ci --omit=dev 2>/dev/null || npm install --omit=dev --no-audit --no-fund
RUN npx remotion browser ensure || true
ENV STUDIO_DATA=/data STUDIO_TMP=/data/tmp STUDIO_OUT=/data/outputs STUDIO_LOGS=/data/logs
ENV PORT=7860 REMOTION_CONCURRENCY=2
EXPOSE 7860
ENTRYPOINT ["/usr/bin/tini", "--", "/app/infra/entrypoint.sh"]
