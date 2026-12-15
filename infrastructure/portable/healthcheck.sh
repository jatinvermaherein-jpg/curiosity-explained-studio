#!/usr/bin/env bash
curl -fsS "http://127.0.0.1:${PORT:-7860}/health"
