#!/usr/bin/env bash
# Free offline voice (Kokoro), lip sync (Rhubarb) and word timing (zipformer) models. Cached by the workflow.
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p models; cd models
K=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -f kokoro-v1.0.onnx ] || curl -fsSL --retry 4 -O "$K/kokoro-v1.0.onnx"
[ -f voices-v1.0.bin ] || curl -fsSL --retry 4 -O "$K/voices-v1.0.bin"
if [ ! -d Rhubarb-Lip-Sync-1.14.0-Linux ]; then
  curl -fsSL --retry 4 -o r.zip https://github.com/DanielSWolf/rhubarb-lip-sync/releases/download/v1.14.0/Rhubarb-Lip-Sync-1.14.0-Linux.zip
  unzip -q r.zip && rm r.zip
fi
if [ ! -d sherpa-onnx-zipformer-small-en-2023-06-26 ]; then
  curl -fsSL --retry 4 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-zipformer-small-en-2023-06-26.tar.bz2 | tar xj
fi
