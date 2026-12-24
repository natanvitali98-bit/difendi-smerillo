#!/bin/bash
# Riscarica gli strumenti per i video con voce (tutti gratis)
set -e; mkdir -p /tmp/claude-0/{dl,voce}; cd /tmp/claude-0/dl
pip install --break-system-packages -q kokoro-onnx soundfile sherpa-onnx
for f in kokoro-v1.0.onnx voices-v1.0.bin; do curl -sSL -o $f https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f; done
curl -sSL -o w.tbz https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2; tar xjf w.tbz -C ../voce
# pulizia voce registrata: ffmpeg -i voce.m4a -af "highpass=f=80,afftdn=nr=14:nf=-35,acompressor=threshold=-20dB:ratio=3:attack=8:release=120,loudnorm=I=-15:TP=-1.5:LRA=7" -ar 48000 pulita.wav
# voci che parlano italiano (ita.py)
curl -sSL -o st.tbz https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2; tar xjf st.tbz -C ../voce
