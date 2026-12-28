# K-Life Hub v0.3.7 — 통합 UI/UX 개편

2026-12-28 | v0.3.6 기반 업데이트 패치 (v0.3.6a 개선사항 포함)

## 변경 사항
- 홈과 탐색 통합: 홈에 6개 분야와 목적별 바로가기, 설치/공유 버튼 제공.
- 상·하단 메뉴를 홈 / AI 가이드 / 마이페이지로 통일. 실제 AI 연결 전까지 질문 입력창 미제공.
- 대학·문화·한국어·비즈니스의 소규모 목록 키워드 입력창 제거. 주제/지역/유형 필터 유지. 관광 데이터의 실제 이름·주소 검색 유지.
- 비즈니스 탐색과 공식 정보 통합: 17개 정보 카드, 12개 서로 다른 공식 정보원. 5개 분야별 선택 버튼과 건수. 실용 가이드는 실행 절차 및 준비 체크리스트 연결로 변경.
- 각 서비스의 상단 요약, 관련 기능 바로가기, 가이드/도구/공식 정보 정리. 문화·한국어의 중복 범용 가이드는 기존 콘텐츠 및 학습 기능으로 통합.
- 계산기 기존 산식/증감 단위 유지, 입력 및 결과 UI 통일, 유학 비용 초기화 추가.
- 마이페이지의 서비스별 저장 정보를 접고 펼치는 방식으로 정리. 기존 Local Storage 키/ID 유지. 새 비즈니스 카드 ID는 추가만 함.
- 기존 밝은 서울 배경 유지. 밝은 아이보리 바탕, 딥그린 포인트, 통일된 카드·버튼, 모바일 화면 개선.
- CSS 및 JS 파일 분리. core.js에는 기존 기능·호환 렌더러, ui.js에는 통합 화면 로직 유지. 완전한 서비스별 모듈 분리는 후속 작업.
- 서비스워커 캐시 v0.3.7. 기본 정적 파일 캐싱, 데이터는 네트워크 우선 및 성공 후 캐싱. 첫 오프라인 접근 전 데이터 온라인 로딩 필요.

## 적용 방법
1. 기존 프로젝트를 백업하고 `git status`, `git pull --ff-only` 실행. 로컬 변경이 있다면 먼저 검토.
2. ZIP의 파일과 css/, js/ 폴더를 기존 프로젝트 루트에 덮어쓰기. 기존 .git/, .github/, data/, scripts/, travel.js, hero-korea.webp, manifest 및 아이콘은 유지.
3. `python -m http.server 8000` 후 http://localhost:8000 에서 테스트.
4. `git add index.html sw.js README.md css/app.css js/core.js js/ui.js`
5. `git commit -m "v0.3.7 - Unified UI UX and service navigation"` 및 `git push`.
6. https://gochangsu.github.io/k-life-hub/ 하단 v0.3.7 확인. 이전 PWA 화면이면 앱을 종료·재실행하고 새로고침. 사이트 데이터 삭제는 저장 기록도 삭제할 수 있으므로 피할 것.

## 검증 범위
- Node.js 문법 검사: core.js, ui.js, sw.js.
- Chromium 소스 직접 삽입, 모의 localStorage, 빈 목록 반환 fetch 테스트: 390px 화면에서 홈/6개 서비스/AI/마이페이지 진입, 가로 넘침 없음. 관광만 검색 입력 유지. 비즈니스 산업 선택/저장, 여행 비용 +10,000원, 일정 저장/마이페이지 표시, 유학 비용 증감, 생활 계획 저장 실행, 1280px 홈 가로 넘침 없음. 테스트 중 페이지 JS 오류 없음.
- 로컬 HTTP 주소 직접 접근은 환경 정책으로 차단됨. 실제 배포, 서비스워커 설치/오프라인, 전체 외부 링크, TourAPI/RSS 및 실제 저장소 영속성은 검증 필요. AI는 미연결 상태.
- 산업통상부 영문 사이트 https://english.motir.go.kr/ 확인. 나머지 공식 링크 전체의 현행 동작은 미검증.

## 다음 단계
사용자 검증 후 통합 안정화 보완 및 v0.4.0 데이터베이스 설계. 공개 데이터 사용 조건, 개인정보 보호, 서버 인증, 자동수집 및 백업 정책을 검토할 것.


## v0.3.7a hotfix
CSS and core/ui JavaScript are embedded in index.html to avoid missing split assets. Existing travel.js, data, images, workflows and localStorage keys are unchanged. Copy index.html, sw.js and README.md only. Existing css/js directories may remain. Reload after deployment; do not clear site storage.
