#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT_DIR="${1:-${SCRIPT_DIR}/build}"
mkdir -p "${OUT_DIR}"

clang++ -std=c++17 -fobjc-arc -framework Foundation -framework ScreenCaptureKit \
  -framework CoreMedia -framework AVFoundation -dynamiclib \
  "${SCRIPT_DIR}/sck_audio_capture.mm" -o "${OUT_DIR}/libod_sck_audio.dylib"

echo "Built ${OUT_DIR}/libod_sck_audio.dylib"
