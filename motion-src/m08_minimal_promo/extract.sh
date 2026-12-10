#!/bin/bash
# Real footage = AIPromptMotion's own published reels. Extract 3 s of each to 15fps JPEG thumbs + a 30fps hero.
set -e; R=../../reels; mkdir -p clips
i=0
for f in sotuv_01 v02_gemini sotuv_05 v04_davinci vau_hech_kim narx_79000 sotuv_03 v07_whisper sotuv_09 v05_upscayl m03_keynote_launch m05_cocktail; do
  mkdir -p clips/c$i; ffmpeg -y -loglevel error -ss 3 -t 3 -i $R/$f.mp4 -vf fps=15,scale=270:480 -q:v 4 clips/c$i/%03d.jpg; i=$((i+1)); done
mkdir -p clips/hero; ffmpeg -y -loglevel error -ss 6 -t 6 -i $R/sotuv_05.mp4 -vf fps=30,scale=540:960 -q:v 3 clips/hero/%03d.jpg
echo "*" > clips/.gitignore
