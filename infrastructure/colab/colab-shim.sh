#!/usr/bin/env bash
# Colab CLI shim — isolated HOME (sandbox has a root-owned ~/.config FILE; also isolates
# OAuth tokens & session metadata from the workspace). Zero-spend policy ADR-0020 in force:
# only free-tier runtimes (T4/CPU). Never use `colab ssh` on free managed runtimes (policy).
export HOME=/home/user/.colab-home
exec /home/user/.colab-tools/bin/colab "$@"
