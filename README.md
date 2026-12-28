# my-shorts

쇼츠 영상과 원본 파일을 보관하는 창고입니다.

| 폴더 | 내용 |
|---|---|
| `냉장고CCTV` | 새벽 3시 냉장고 CCTV 1편 완성 영상과 원본 |
| `나무늘보` | 나무늘보 캐릭터 "나중이" 그림과 원본 |
| `글꼴` | 자막 글꼴 Black Han Sans (사용 조건은 `OFL.txt`) |

## 다시 만들 때

- 냉장고 영상: `냉장고CCTV/원본/만들기.sh` 실행 (대사와 장면은 `scene.js`, 소리는 `a.py`)
- 나무늘보 그림: `나무늘보/원본` 폴더에서 `node d.js` 실행

Node.js, Playwright, Python, numpy, ffmpeg가 필요합니다.

## 스킬

- `.claude/skills/watch`: 영상 파일의 장면을 뽑아서 보는 스킬입니다.
  [bradautomates/claude-video](https://github.com/bradautomates/claude-video) 0.3.2 (커밋 `03ceb42`, MIT 라이선스)에서 가져왔고, 자동 실행 훅은 뺐습니다.
- 새 작업 공간에서 처음 쓸 때: `pip install "yt-dlp[default]"` 다음에
  `python3 .claude/skills/watch/scripts/setup.py --engine local --backend none --detail efficient`
- API 키는 이 창고에 저장하지 않습니다.
