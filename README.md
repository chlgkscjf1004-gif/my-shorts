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
- `판례영상`: 판례 쇼츠 3편, 채널 아이콘, 다음 편 후보와 원본
- `.claude/skills/humanizer`: AI가 쓴 티가 나는 글을 자연스럽게 고치는 스킬입니다. 영어 글 기준입니다.
  [blader/humanizer](https://github.com/blader/humanizer) 5.0.2 (커밋 `772ddef`, MIT 라이선스)
- `.claude/skills/grill-me`, `.claude/skills/grilling`: 질문을 주고받으며 계획의 빈틈을 찾는 스킬입니다. grill-me는 grilling이 있어야 움직이니 둘을 같이 둡니다.
  [mattpocock/skills](https://github.com/mattpocock/skills) (커밋 `a4351dd`, MIT 라이선스)
- `.claude/skills/yt-*` (11개): 유튜브 대본, 제목, 시청 이탈, 채널 진단, 업로드 계획 등을 돕는 스킬입니다. 서로 파일을 나눠 쓰니 같이 둡니다. 첫마디와 제목 점수는 영어 기준이라 한국어에는 쓰지 않습니다.
  [Jakeschincariol/youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill) (커밋 `a2feb21`, MIT 라이선스)
- `.claude/skills/ffmpeg-skill`: 영상 자르기, 자막, 소리 크기를 맞추는 스킬입니다. 새 대화에서는 `npm install -g --ignore-scripts ffmpeg-skill@5.6.2`를 먼저 실행합니다.
  [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) (5.6.2, MIT 라이선스)
