#!/bin/bash
# 그림(r.js)과 소리(a.py)를 만들어 영상 하나로 합칩니다.
set -e
cd "$(dirname "$0")"
python3 a.py
node r.js
ffmpeg -y -loglevel error -framerate 24 -i fr/%04d.jpg -i a.wav -vf "hqdn3d=3:3:2:2" -c:v libx264 -preset fast -b:v 9M -maxrate 12M -bufsize 18M -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart "${1:-../01_냉장고편.mp4}"
