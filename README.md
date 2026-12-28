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
- `.claude/skills/hypit`: 영상 분석과 조립을 돕는 스킬입니다.
  [hypit-ai/hypit](https://github.com/hypit-ai/hypit) 0.3.8 (커밋 `11ddf34`)에서 가져왔습니다. 사용 조건은 폴더 안의 `LICENSE`를 보세요. hypit 자체를 돈 받고 파는 것은 안 됩니다.
- hypit을 새 작업 공간에서 처음 쓸 때: `npm install -g --ignore-scripts @hypit/hypit@0.3.8`
- hypit의 AI 영상 생성은 외부 유료 서비스입니다. 로그인, 결제, 유료 생성은 반드시 먼저 허락을 받습니다.
- `몽실이와리나`: 짧은 만화 1~4화와 원본
- `판례영상`: 판례 쇼츠 2편, 채널 아이콘, 다음 편 후보와 원본
