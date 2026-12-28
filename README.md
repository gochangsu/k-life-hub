# K-Life Hub v0.3.0

Bright Seoul-inspired hero, PWA, six existing service sections, and K-Travel tourism explorer.

## Local test (Windows CMD)

```cmd
python -m http.server 8000
```

Open http://localhost:8000. Use HTTP, not double-clicking index.html (JSON fetch requires a server). Travel initially shows 20 manually curated attraction names across 17 regions, **not** a TourAPI response. The hero is an AI-generated illustration, not a documentary photo.

## Real KTO data

1. Apply for both services at data.go.kr: [English](https://www.data.go.kr/data/15101753/openapi.do), [Korean](https://www.data.go.kr/data/15101578/openapi.do). Verify approvals for the same account/key.
2. Copy the general authentication key (Decoding). Never paste it into HTML, JS, commits, screenshots or chat.
3. In GitHub repository Settings → Secrets and variables → Actions → New repository secret, set `TOUR_API_KEY` to the key.
4. Copy this release's files into the existing repository root, including `.github` and `.gitignore`, preserving `.git`. Review `git status`, then `git add .`, commit and push. Default branch assumed `main`.
5. In Settings → Pages → Build and deployment → Source choose **GitHub Actions** (not Deploy from a branch). This avoids the limitation that pushes made with GITHUB_TOKEN do not trigger branch-based Pages builds. In Actions, run Deploy K-Life Hub manually once if needed. Check that the github-pages environment permits main. 
6. Actions → Refresh tourism data → Run workflow → main. The workflow runs the Python collector with the secret, commits only the two JSON snapshots, and the separate Pages deployment workflow runs after a successful refresh. Scheduled refresh at 04:15 KST daily (GitHub schedules may be delayed or disabled). Repository write permissions must allow the workflow to commit. If the workflow fails, inspect its logs without sharing the secret.
7. Open the deployed site → Travel. Successful official data shows KTO snapshot timestamp and result count. Failure leaves prior data unchanged. This is a daily snapshot, not real-time search.

Optional local collection (Windows CMD; replace placeholder privately, do not commit):

```cmd
set "TOUR_API_KEY=YOUR_PRIVATE_KEY"
python scripts\update_tour.py
set "TOUR_API_KEY="
```

Then commit only the JSON snapshots if desired. If another scheduled refresh has updated remote main, synchronize before pushing (`git pull --rebase` after committing your local changes).

## Data scope and rights
- Korean and English datasets collected separately. Each of 17 regions × 5 categories × 2 languages requests up to 30 records: at most 5,100 before deduplication; 170 calls per refresh. Not exhaustive. Festival entries are listings, not a guarantee of upcoming events; no date filtering in this version.
- Address, coordinates, phone, name and content ID are mapped from TourAPI. Only photos explicitly labeled `Type1` are included, with provider attribution; other images are omitted. Review provider terms and per-image rights before commercial use. Official sources: https://api.visitkorea.or.kr/ and https://www.data.go.kr/.
- Maps open Google Maps search links. There is no embedded map, no booking and no live AI in this release.
- No API secret is stored in public files. GitHub Pages is for development/demo, not commercial operation.

## Files
- `index.html`, `travel.js`, `hero-korea.webp` — frontend
- `data/tour-en.json`, `data/tour-ko.json` — initial lists or official snapshots
- `scripts/update_tour.py` — collector (Python standard library)
- `.github/workflows/tour-data.yml`, `.github/workflows/pages.yml` — refresh/deployment
- `manifest.webmanifest`, `sw.js`, `icon-*.png` — PWA

## Validation
JavaScript syntax and Python compile checks performed. Live KTO API calls and GitHub deployment require user's approved key/repository configuration. 

## v0.3.1 (2026-12-27)
- Travel details dialog, validated map coordinates, directions link, local saved destinations and My Page.
- Preserve deployed data and existing API secrets. Update only index.html, travel.js, sw.js and optionally README.md; do not overwrite data/ with starter snapshots.
- Existing TourAPI workflows remain unchanged. Details use fields already present in snapshots, not detailCommon2 or live hours.
- Test via python -m http.server 8000. Check Travel filters, details, save/remove, reload, language switch and mobile.

## v0.3.2
Includes 0.3.1a plus 12-school curated directory, search/filter, official links, saved schools, study guides, cost calculator, application checklist. Not a live admissions database. No tuition, deadlines or major availability asserted. Sources: https://www.studyinkorea.go.kr/ and university websites.
Copy index.html and sw.js over the existing files; README optional. Preserve data/, scripts/, .github/, manifest, images and travel.js. Test locally before pushing.

## v0.3.2a — UI stabilization
- Mobile top navigation now wraps into a four-button row; bottom navigation retained.
- Travel templates can be appended to the editable itinerary; explicit save and autosave status; existing localStorage key retained.
- My Page displays saved itinerary and travel/study checklist progress. A missing savedPlacesPanel function no longer prevents the rest of My Page from loading.
- AI Guide remains a preview, without an AI backend.
- Update only index.html, sw.js, README.md. Preserve data/, travel.js, .github/ and credentials. If travel.js is missing or outdated, restore it from v0.3.1.
- Tested using Chromium with inlined scripts and simulated localStorage at a 390px viewport; actual deployed network/PWA and physical devices not tested.

## v0.3.3 — K-Language (2026-12-27)

Based on v0.3.2a. Replace only `index.html`, `sw.js`, and `README.md`.

- Hangul: 14 basic consonants + 10 basic vowels, with example syllables and approximate romanization.
- Vocabulary: 26 beginner words/expressions; topic filter and Korean/English/romanization search.
- Conversation: 12 phrases across daily life, food, travel and study.
- Listening: reveal the phrase after listening; normal and slow Korean device TTS. Requires a browser with a Korean voice; not recorded native-speaker audio or pronunciation assessment.
- Quiz: five randomized four-choice questions from the vocabulary bank, with feedback and score. Records cumulative answers, correct answers and best completed score.
- My Learning / My Page: 62 markable learning items; local browser storage key `klife-language-v1`. No account sync. Existing storage keys are untouched.
- English/Korean interface and links to official Korean learning resources. Starter content is authored locally, not a live dictionary API. AI Guide remains a preview.
- Service worker cache version updated to v0.3.3.

### Update / test

1. `git status` and `git pull --ff-only` (only after checking local changes).
2. Extract this ZIP into the existing project root. Keep `travel.js`, `data/`, `scripts/`, `.github/`, icons and the hero image.
3. `python -m http.server 8000`; visit http://localhost:8000. Verify all six learning tabs, topic/search, mark/unmark, quiz, My Page, language switching, audio and existing services.
4. Stop server and run `git add index.html sw.js README.md`, `git commit -m "v0.3.3 - K-Language beginner learning"`, `git push`.
5. Verify deployment and mobile PWA. Reload if an old cached version appears; do not clear site data unless willing to lose local learning and saved information.

Validation: Node syntax checks passed; Chromium 390px viewport with inline scripts, mocked storage and mocked network tested lesson counts, filter/search, marking, listening reveal, perfect quiz, My Page, Korean UI, Study navigation and Home. No JS page errors in those tests. Local HTTP navigation was blocked by the environment, so actual deployed storage persistence, PWA updates, Korean audio playback and live tourism data were not verified.

## v0.3.4 — K-Culture
- 14 curated bilingual culture topics, topic/search filters, saved-only view, My Page saved topics and checklist progress.
- Official Korea.net English culture RSS headlines: no article body or photos. Initial JSON intentionally empty. Run `python scripts/update_culture.py` or Actions → Refresh culture data → Run workflow. Last valid snapshot survives collection failure. Daily schedule 04:35 KST (not guaranteed exact execution).
- `pages.yml` adds Refresh culture data as deployment trigger; compare with your existing custom workflow before replacing. Existing tourism data files and workflow remain untouched. Verify Pages source is GitHub Actions, Actions write permissions and main branch rules permit bot commits.
- RSS availability and republication terms must be checked before public automated collection / commercialization; if permission is unclear, keep only the official link and disable scheduled workflow. No live RSS fetch or device browser test performed here. English headlines remain English even in Korean mode.
- Test category/search, bookmark persistence, My Page, checklist, RSS empty state, manual refresh and successful Pages deployment. Confirm previous Travel, Study and Language features.


## v0.3.4a
문화 탐색 패널을 상단으로 이동, 버전 표시, 실용 가이드 펼치기 및 주제 필터 연결, 문화 소식/체험 체크리스트 바로가기 추가. 기존 데이터 및 워크플로는 덮어쓰지 않음.


## v0.3.5 — K-Living (2026-12-28)
- Based on v0.3.4a. Replace only index.html, sw.js, README.md; retain travel.js, assets, data, workflows and .git.
- Six curated regions, three housing types, seven expandable guides with official links and working tool navigation; four additional official resource links.
- Budget: 1–365 days, 30-day prorated housing and utilities, daily food and transport, one-off expenses and separate refundable deposit. Default example: KRW 2,140,000 expenses; KRW 2,440,000 cash including deposit. No live pricing or listings. Region and housing selection do not change prices automatically.
- Explicit save for selected region, housing type, budget and eight checklist entries. My Page reads saved plan. Local storage key klife-living-v1; existing keys unchanged. Changes are not synced across devices.
- Official references: https://www.gks.go.kr/ko/life/livingAndHousing.do ; https://global.seoul.go.kr/hmpg/main/main.do?lang=en ; https://www.moj.go.kr/immigration_eng/index.do . Verify immigration, banking, housing and insurance requirements for individual circumstances.
- Tests: JS syntax and ZIP integrity; Chromium 390px with directly inserted source and mocked storage/network, region selection, budget calculations, invalid inputs, reset, save/read, Korean language, navigation across all categories. Actual deployed site, device storage persistence, PWA, live external links not end-to-end tested.
- Apply after v0.3.4a; git pull --ff-only when worktree clean, copy files, local test via python -m http.server 8000, then git add index.html sw.js README.md; git commit -m "v0.3.5 - K-Living service"; git push.


## v0.3.6 K-Business
13 curated resources, 5 topic filters, bilingual keyword search, saved resources and 3 goal-specific checklists (4 items each). Notes and progress use klife-business-v1 in localStorage. No live jobs or investment advice. Existing data and workflows unchanged. Copy index.html, sw.js, README.md over v0.3.5 after git pull --ff-only; test locally and push.
