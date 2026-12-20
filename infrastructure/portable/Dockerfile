# Curiosity Explained Studio — portable CPU worker (HF Docker Space compatible)
# CPU-only by design: no mandatory GPU dependencies. Pinned runtimes.
# Builder Brief P1-5 (2026-12-20): reproducible + FAIL-LOUD — `npm ci` only (committed
# package-lock.json required), ALL render kits installed, no `|| true` escapes.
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
# Real installs for every render kit. `npm ci` REQUIRES a committed package-lock.json —
# the build fails loudly if a lock is missing (never silently falls back).
WORKDIR /app/production/kits/antique-book-kit
RUN npm ci --omit=dev
WORKDIR /app/production/kits/airplane-remotion-kit
RUN npm ci --omit=dev
WORKDIR /app/production/kits/mechanism-kit
RUN npm ci --omit=dev
WORKDIR /app/production/kits/valley-kit
RUN npm ci --omit=dev
WORKDIR /app/production/kits/water-cycle-kit
RUN npm ci --omit=dev
WORKDIR /app/production/kits/journal-kit
RUN npm ci --omit=dev
WORKDIR /app/production/kits/component-spikes
RUN npm ci --omit=dev
WORKDIR /app/production/kits/manim-science-kit/fusion/remotion-demo
RUN npm ci --omit=dev
RUN npx remotion browser ensure
ENV STUDIO_DATA=/data STUDIO_TMP=/data/tmp STUDIO_OUT=/data/outputs STUDIO_LOGS=/data/logs
ENV PORT=7860 REMOTION_CONCURRENCY=1
EXPOSE 7860
ENTRYPOINT ["/usr/bin/tini", "--", "/app/infra/entrypoint.sh"]
