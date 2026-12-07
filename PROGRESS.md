# RH+ Humanoid 문서사이트 — 인수인계

> 최종 수정: 2026-12-07 · 사이트: https://rhpluslab.github.io · 저장소: https://github.com/RHplusLab/RHplusLab.github.io
> 이 파일은 저장소 루트에 있어 사이트에는 빌드되지 않는다 (`docs/` 밖).

---

## 0. 바로 시작하기

### 환경

```bash
git clone https://github.com/RHplusLab/RHplusLab.github.io.git && cd RHplusLab.github.io
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt                         # mkdocs-material, mkdocs-glightbox
mkdocs serve                                            # http://127.0.0.1:8000 미리보기
mkdocs build --strict                                   # 경고 0이어야 배포 통과
```

- `main`에 push하면 GitHub Actions(`.github/workflows/deploy.yml`)가 1~2분 안에 배포한다
- Windows에서 저장소가 OneDrive 안에 있으면 가상환경 설치가 파일 잠금(WinError 32)으로 깨진다 → 가상환경은 OneDrive 밖에 만든다

### 다음 작업 (우선순위 순)

| # | 작업 | 상태 · 메모 |
|---|---|---|
| 1 | **Walking Pattern 재확인** | 문서는 `RHp_humanoid_controller` main `446b706`(2026-10-11) 기준. 2026-10-25에 보행 파라미터가 바뀜 → YAML 현재값으로 `walk/sine.md` 표 갱신, 궤적 그래프는 `tools/gait_plot.py` 상단 파라미터를 고쳐 다시 생성 (6절) |
| 2 | **RL Control** (`rl.md`) | 스텁. **집필 전 팀과 페이지 성격부터 정할 것** — "검토 후 보류" 식 서술은 쓰지 않기로 함. 재료: 2025-06-25 · 06-28 · 07-05 일지, 노션 `휴머노이드 제어 스터디 방향성`, 2026-04-17 면담 |
| 3 | **Learning Path** (`study/`) | 스텁. 커리큘럼만 작성 (Kmooc Humanoid Robot 12주차 + Introduction to Robotics 13장, 오로카 ROS2 강좌 · MoveIt 튜토리얼 · C++ 교재). 트러블슈팅 모음 페이지는 만들지 않음 |
| 4 | 진행 상황 갱신 | 섹션 상태가 바뀌면 **홈(`index.md`) 진행 상태표**와 nav의 "(준비 중)" 표시도 함께 수정 |
| 5 | 미해결 이슈 | 4절 — 팀 확인이 필요한 항목들 |

---

## 1. 목표 · 범위

- 연세대 기계공학 로봇동아리 Roboin 휴머노이드 프로젝트(Part 8, 2025-03~)의 노션 기록을 **재현 가능한 가이드**로 정리해 공개
- 목적: 프로젝트 아카이빙 + 후배 교육자료. 시간순 일지가 아니라 주제별 가이드 (일지는 집필 재료일 뿐, 일지 아카이브 섹션은 만들지 않음)
- 범위: **제어팀 내용만** (하드웨어팀 제외, 비전은 High Level Control에 필요한 만큼만, 교재 수강 노트 제외)
- 휴머노이드가 중심, 7축 로봇팔은 별도 섹션 `7-DoF Manipulator`
- 환경 표기: 로봇(Jetson Orin Nano) · PC 모두 **Ubuntu 22.04 + ROS 2 Humble**
- 경기장 크기: **2 m × 3 m**

### 관련 코드 저장소 (RHplusLab)

| 리포 | 내용 | 사이트 섹션 |
|---|---|---|
| `RHp_humanoid_resources` | description · hardware_interface · bringup · gazebo · 카메라 | Hardware Interface, High Level Control |
| `RHp_humanoid_controller` | 보행(`rhphumanoid_walking`) · 키프레임 시퀀스 · 팔/머리 · GUI | Walking Pattern, Task Generation |
| `RHp_arm_resources` | 로봇팔 description · hardware_interface · moveit_config | 7-DoF Manipulator |
| `RHp_arm_controller` | 로봇팔 MTC 노드. 단계별 브랜치 5개 (`main`, `centor_cylinder`, `diagonal_cylinder`, `arbitary_cylinder`, `vision_cylinder`) | 7-DoF Manipulator |
| `RHp_apriltag_ros2`, `RHp_apriltag_msgs` | AprilTag 검출 (실사용 값은 **`astraplus` 브랜치**) | 7-DoF Manipulator › AprilTag |

---

## 2. 페이지별 현황

| 섹션 | 파일 | 상태 | 기준 자료 · 메모 |
|---|---|---|---|
| Home | `index.md` | ✅ | 진행 상태표 포함 |
| Installation | `install/index.md`, `ros2.md`, `workspace.md` | ✅ | 2026-02-04 · 01-05 · 04-08 · 09-27 일지, 노션 `Ubuntu 22.04 + ROS2 Install`. 의존성은 GitHub `package.xml` 기준 |
| Hardware Interface | `hw/index.md`, `description.md`, `interface.md`, `op3.md` | ✅ | 노션 `humanoid description 패키지 만들기` · `rhpHumanoid Hardware Interface` · `Robotis-OP3 Code 분석`, 일지 2026-01-14 ~ 02-26 |
| Arena Setup | `arena.md` | ✅ | **대회 규정집 PDF** 기준(12-29 일지 초안보다 최신). 경기 규칙은 여기에만 두고 Task Generation은 링크 |
| High Level Control | `vision/index.md`, `camera.md`, `detection.md` | ✅ | 노션 `Vision Process & Action Scheduling`, 2025-12-23 · 2026-04-08 · 04-29 일지, `RHp_humanoid_resources` `8fdf8f5`(10-26). 인식 코드가 공개 리포에 없어 Detection은 "설계 단계". 6D Pose(비전팀 연구)는 제외 |
| Walking Pattern | `walk/index.md`, `sine.md`, `refs.md` | ✅ (재확인 필요) | `RHp_humanoid_controller` `446b706`. 구현은 사인파 open-loop(OP3 `op3_walking_module` 이식) — ZMP는 Overview "향후 과제"에만 |
| RL Control | `rl.md` | ⬜ 스텁 | 0절 2번 |
| Task Generation | `task/index.md` | ✅ | 휴머노이드 미션 · 상태 기계(설계) · 키프레임 시퀀스 |
| 7-DoF Manipulator | `arm/index.md`, `moveit2.md`, `mtc.md`, `pick-place.md`, `apriltag.md` | ✅ | 일지 2025-04 ~ 07, ROS2·MoveIt2 학습 메모, 브랜치 5개 코드 대조. AprilTag는 `astraplus` 브랜치 기준 |
| Learning Path | `study/index.md`, `curriculum.md` | ⬜ 스텁 | 0절 3번 |

---

## 3. 작성 규칙

### 문체 · 내용

- **개조식 + 평서(~한다 / ~이다)**. "~했다" 경험담, 팀 진행 서술(담당자, 회의, 문의 메일) 금지
- 사이트가 자기 목적을 설명하는 문장, 메타 · 경위 서술("기록상 ~", "보고서를 분석해 정한") 금지
- "검토하고 보류한 이유" 같은 기술 선택 경위 문구 금지
- **사실 기준**: 일지와 GitHub 코드가 다르면 **현재 코드 기준**. 출처에 없는 이유 · 원리 · 권장 절차는 덧붙이지 않는다 → "원인 미확인", "기록 없음", 설계안은 `!!! note "설계 단계"`
- 일지 ↔ 코드 불일치는 문서에 쓰지 않고 이 파일 4절에 기록
- **중복 금지**: 같은 내용은 한 곳에만, 나머지는 링크
- **공개 금지**: 비밀번호 · 계정 · 내부 IP · 회의 링크, 팀원 얼굴, 개인 이름, 외부 캡처(제품 사진 · 타 문서 그림)

### 페이지 형식

| 항목 | 규칙 |
|---|---|
| 페이지 상단 | `!!! abstract "요약"` 박스 |
| 본문 | 표 · bullet 위주. 긴 코드는 `??? example`, 구조는 `text` 코드블록 다이어그램 또는 mermaid (긴 순서도는 `=== "…"` 탭) |
| 제목 | 소제목 · 박스 제목 · 트러블슈팅 증상은 **명사형** ("영상 끊김"). 문장형 금지 |
| 에러 메시지 | 페이지 끝 `## 트러블슈팅` 표(증상 · 원인 · 해결)에 한 줄로 |
| 메뉴 | nav 이름은 Title Case 영어, 본문은 한국어. 페이지 H1 = nav 이름 (섹션 Overview의 H1은 섹션명) |
| 앵커 | 한글 제목은 앵커가 깨지므로 `{ #영문-id }`로 고정 |
| 사진 | 최대 1400px, EXIF 제거, `docs/images/<섹션>/`. 화면 캡처는 필요한 영역만 크롭 |
| 사진 배치 | 한 줄 3장은 `<div class="photo-row" markdown>`, 마지막이 세로면 `photo-row--portrait-last` + `{ .portrait }`, 구조도+사진은 `hw-hero` (`docs/css/extra.css`) |
| 동영상 | 유튜브 임베드 `<div class="video-wrap"><iframe …></div>` (원본 업로드 안 함) |

### 사이트 설정 (변경 시 주의)

- MkDocs Material. 왼쪽 메뉴는 ROS 2 문서 스타일 — 상단 탭 없음, `toc.integrate`, 소제목 접기 `docs/js/nav-toggle.js`
- `navigation.indexes`는 `toc.integrate`와 비호환이라 쓰지 않음 → 섹션 index는 "Overview" 항목
- `nav-toggle.js`: class가 이미 있으면 다시 add하지 않는다 (MutationObserver 무한 루프)
- 라이트 모드 단일, 본문 글꼴 Pretendard(jsDelivr) · 코드 Roboto Mono
- 홈은 왼쪽 메뉴 표시, 홈 목차는 CSS로 숨김, 제목 가운데 정렬은 `img.hero` 있는 페이지에만
- 수식 `docs/js/mathjax.js`, 사진 확대 `mkdocs-glightbox`, 순서도 mermaid(`pymdownx.superfences`)
- GitHub Settings › Pages › Source = **GitHub Actions** (Jekyll 자동 빌드 방지)

---

## 4. 미해결 이슈 (팀 확인 필요)

| # | 항목 | 현재 문서 처리 |
|---|---|---|
| 1 | `RHp_apriltag_ros2` 실사용 값이 `astraplus` 브랜치에만 있음 (`main`은 2025-03 예시값: 태그 0.04 m, fx 1000) | `git clone -b astraplus`로 안내. 팀에 `main` 병합 제안 |
| 2 | AprilTag 보정값: 07-28 일지는 실린더 기준 `CALIB_TGT` z = 0.03, 저장소는 큐브 기준 z = 0.04 | 코드 기준 |
| 3 | AprilTag 내부 파라미터 `cam_params_rgb`(1920×1080, fx 1422) 산출 기록 없음 (06-30 캘리브레이션은 640×480, fx 583) | 코드 기준 |
| 4 | `rhphumanoid_vision` 패키지 미공개 — bringup이 `image_flipper`를 실행하지만 어느 리포에도 없음. 인식 코드 없음 | Detection "설계 단계" |
| 5 | 카메라 토픽: 실물 `/image_raw`, Gazebo `/usb_cam/image_raw` | 문서에 명시. 통일 제안 가능 |
| 6 | 카메라 라이브러리: 04-29 일지는 "usb_cam → v4l2", 코드는 `usb_cam`(30 fps, `mjpeg2rgb`) | 코드 기준 |
| 7 | 경기장 실물 제작 여부 — 실물 사진 · 3D 프린팅 파일 · 로고 스티커 치수 · 두 번째 공 지지대 위치 미확인 | 규정집 기준 |
| 8 | 규정집 내부 불일치 — X배너 PET 인쇄 vs 규칙 ⑨ "특수 제작 타일", 규칙 ⑥ 흰 테이프 유도선 vs 인쇄 도안(검은 경로) | 인쇄 바닥 기준, ⑥ · ⑨⑩ 제외 |
| 9 | 같은 색 소품 (초록: 허들 2 · 공 지지대 · 축구 골대 / 파랑: 허들 1 · 농구 골대) 구분 방법 기록 없음 | 언급 안 함 |
| 10 | 문서 기준 커밋 표기 없음 — GitHub 링크가 `main`을 가리켜 코드 변경 시 어긋남 | 페이지별 기준 커밋 표기 검토 |
| 11 | 모바일(360~390px) 실기기 화면, 한국어 검색 품질 미확인 | — |

---

## 5. 원본 자료 (노션 추출본)

- **저장소에 포함하지 않는다** — 일지에 계정 비밀번호 · 회의 링크 · 개인 정보가 평문으로 있다. 필요하면 팀에서 따로 받는다
- 형태: 노션 공식 Export (Markdown & CSV) — 402 페이지 / 약 164만 자, 이미지 2,057장 · 동영상 40개 포함 zip(약 5 GB)
- zip 안 파일명이 cp437로 깨져 있다 → `name.encode('cp437').decode('utf-8')`로 복원

### 주요 원본 → 사용처

| 노션 원본 | 사용처 |
|---|---|
| 프로젝트 일지 (제어팀 회의 88회) | 전 섹션 집필 재료. 흐름: 로봇팔(2025 상반기~여름) → 휴머노이드 기반 구축(2025 하반기~2026 겨울) → 보행(2026 상반기~) |
| `Robotis-OP3 Code 분석` | Hardware Interface › OP3 Reference, Walking |
| `rhpHumanoid Hardware Interface` | Hardware Interface |
| `humanoid description 패키지 만들기` | Robot Description |
| `휴머노이드 제어 스터디 방향성` | Walking, RL Control |
| `휴머노이드 제어 공부` (스터디 운영 규칙) | Learning Path |
| `Vision Process & Action Scheduling` | High Level Control, Task Generation (Export 이후 생성 → 노션에서 직접 읽어야 함) |
| ROS2 · MoveIt2 학습 메모 2종, `Part 8 제어팀 회의 진행` | 7-DoF Manipulator |
| `Ubuntu 22.04 + ROS2 Install` | Installation |

- 참고: `2025 01 21(제어팀 회의)` 일지는 내용상 2026-01-21의 날짜 오기
- `Github 관리하기`의 Git 강의 노트는 일지에도 중복되어 있음 (사이트 범위 밖)

---

## 6. 작업 방법

### 코드 대조

```bash
curl -s "https://api.github.com/repos/RHplusLab/<repo>/git/trees/<branch>?recursive=1"   # 파일 목록
curl -s "https://raw.githubusercontent.com/RHplusLab/<repo>/<branch>/<path>"             # 원문
```

- 값은 패키지 README가 아니라 **YAML · 코드 현재값** 기준 (README 표는 옛 값인 경우가 있음, 예: 보행 주기 800 ms)

### 사진 추가

1. 노션 zip에서 해당 일지 폴더(예: `2025 07 31(제어팀 회의)`)만 골라 임시 폴더에 추출
2. PIL: `ImageOps.exif_transpose` → 크롭 → `thumbnail((1400, 1400))` → JPEG quality 82 저장 (EXIF 제거됨)
3. `docs/images/<섹션>/`에 저장. 팀원 얼굴 · 계정명 · 외부 이미지 제외

### 보행 궤적 그래프

```bash
pip install numpy matplotlib
python tools/gait_plot.py docs/images/walk/gait-trajectory.png
```

- `rhphumanoid_walking_module.cpp`의 `computeLegAngle()` 식을 Python으로 옮긴 것. 파라미터(주기 · DSP 비율 · 보폭 · 발 높이 등)는 스크립트 상단에 직접 적혀 있음
- 그래프 축 라벨의 `period_time 600 ms, dsp_ratio 0.3` 문구도 함께 수정

### 검증

- `mkdocs build --strict`는 **페이지 간 `#앵커` 오류를 잡지 않는다** → `site/…/index.html`에서 `id="…"` 직접 확인
- MathJax · mermaid 렌더링은 `mkdocs serve` 화면 또는 `site/`를 `python -m http.server`로 띄워 확인

### 배포

```bash
grep -rniE "password|비밀번호|pwd=|zoom\.us" docs/ mkdocs.yml   # 결과 없어야 함 (원문의 계정 · 개인 이름도 확인)
git add -A && git commit -m "..." && git push origin main
curl -s "https://api.github.com/repos/RHplusLab/RHplusLab.github.io/actions/runs?per_page=1"   # conclusion: success
```

- 커밋 메시지는 한국어

---

## 저장소 구조

```
RHplusLab.github.io/
├── PROGRESS.md                  이 파일 (사이트에 빌드되지 않음)
├── mkdocs.yml                   nav · 기능 · 플러그인 (메뉴 구성의 기준)
├── requirements.txt
├── .github/workflows/deploy.yml
├── tools/gait_plot.py           보행 궤적 그래프 생성 (사이트에 빌드되지 않음)
└── docs/
    ├── index.md                 홈 (진행 상태표)
    ├── install/ hw/ vision/ walk/ task/ arm/ study/    (vision = High Level Control)
    ├── arena.md  rl.md
    ├── images/                  arena/ arm/ hw/ walk/ + 홈 사진
    ├── css/extra.css            메뉴 · 사진 배치 · 영상 · 글꼴
    └── js/                      nav-toggle.js, mathjax.js
```
