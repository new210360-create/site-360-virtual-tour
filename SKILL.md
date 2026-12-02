---
name: site-360-virtual-tour
description: >-
  從 360° 全景照片（Google 相簿連結或本機資料夾）與 CAD 平面圖／配置圖，快速建立「含互動 CAD 小地圖、行動版優化、支援離線與 GitHub Pages 永久外網發佈」的 360° 現況實景導覽網頁。
  當使用者提到「執行 360 現況導覽專案」、「做 360 實景導覽」、「全景照片做現況網頁」、「360 虛擬導覽」、「site-360-virtual-tour」，或提供 360° 相簿／照片＋CAD 圖面要求建立現況瀏覽系統時，一律使用此工作流。
---

# 360° 現場現況實景導覽建立工作流（含 CAD 小地圖與外網發佈）

本 Skill 封裝已於「東吳大學雙溪校區宿舍案」驗證完成的標準作業流程與網頁模板，讓後續任何建築／室內／校舍現勘案件，只要提供 **360° 照片來源** 與 **CAD 平面圖（選配）**，即可快速產出電腦與手機皆流暢的 360° 現況導覽網站，並可一鍵發佈至 GitHub Pages。

## 內建資產（位於本 Skill 資料夾）
* `templates/index.html`：已完成電腦版＋手機版全面優化的零外部依賴純 WebGL 360° 導覽主程式。
* `scripts/download_360.py`：從公開 Google Photos 相簿自動篩選 2:1 全景圖並多執行緒下載 4K（`4096×2048`）＋縮圖（`360×180`）的腳本。

---

## 執行前需確認的輸入素材
請確認使用者提供的項目（未提供者主動簡短確認即可）：
1. **專案名稱與輸出目錄**：例如 `D:\codex\<案名>\tour_360\`
2. **360° 全景照片來源**（二擇一）：
   * **公開 Google 相簿連結**（例如 `https://photos.app.goo.gl/...`）
   * **本機資料夾路徑**（內含 2:1 等距柱狀全景 `.jpg`/`.png`）
3. **CAD 平面／配置圖 PNG（選配）**：全區配置圖、各樓層 1F/2F 平面圖、屋頂平面圖等（若專案已有 `preview_*.png` 直接複製進 `maps/`）。
4. **是否同步發佈至 GitHub Pages 外網**：以及想要的英文 repo 名稱（例如 `<project>-360-tour`）。

---

## 標準 6 步驟作業流程

### Step 1：建立目錄與抓取／整理 360° 全景圖
目標結構：
```text
<PROJECT_DIR>/tour_360/
├── index.html          # 由 templates/index.html 複製客製
├── stations.js         # 全站點分區、名稱、時間、CAD 圖面與 (mx, my) 座標
├── images/             # pano_001.jpg ... (4K 4096x2048，相容所有手機與 WebGL)
├── thumbs/             # pano_001.jpg ... (360x180 快速縮圖)
├── maps/               # CAD 平面／配置圖 PNG
├── .nojekyll           # 供 GitHub Pages 跳過 Jekyll
├── .gitignore          # 排除 *.py, *.bat, contact_sheet_*.jpg, manifest_raw.json
└── 開啟360導覽.bat      # Windows 本機一鍵啟動器
```
* **若來源為 Google 相簿**：複製 `scripts/download_360.py` 並修改 `ALBUM_URL` 與 `OUT_DIR`，以本機 Python 3.12（`C:\Users\AR\AppData\Roaming\uv\python\cpython-3.12.9-windows-x86_64-none\python.exe`）執行。
  * 自動依 `w / h ≈ 2.0`（如 `6080×3040`）篩出真正 360° 全景照，依拍攝時間戳記升冪排序，統一 3 位數編號 `pano_001.jpg`～。
* **若來源為本機資料夾**：依 EXIF 拍攝時間（或檔名）排序，批次轉存 4K（寬上限 4096）至 `images/pano_001.jpg` 與縮圖（`360×180`）至 `thumbs/pano_001.jpg`。
* 將所有 CAD 平面／配置圖 PNG 複製到 `maps/`。

### Step 2：產出縮圖總覽表（Contact Sheet）並進行人工視覺判讀
* 使用 Windows PowerShell `.NET System.Drawing`（免裝 Pillow）將 `thumbs/pano_*.jpg` 拼成每張約 25–33 格的 `contact_sheet_*.jpg`（每格標上 `#001`、拍攝時間與距前張秒數 `+Ns`）。
* 用 `read_file` 檢視全部 `contact_sheet_*.jpg` 與 `maps/*.png`：
  1. 依時間斷點與畫面內容切分 **分區（`TOUR_ZONES`）**（例如：外圍、屋頂、各棟／各戶 1F/2F）。
  2. 為每一站撰寫精確且易懂的繁體中文站名（例如 `37號 客廳前段（黃沙發）`、`後側擋土牆巷道（中段）`）。
  3. 對應各站所屬的 `map` ID 並估算初始 CAD 座標 `(mx, my)`（百分比 `0–100`）。

### Step 3：客製化 `stations.js` 與 `index.html`
1. 產生 `stations.js`，定義 `window.TOUR_ZONES`、`window.TOUR_MAPS`、`window.TOUR_STATIONS`。
2. 複製 `templates/index.html` 到目標資料夾，並修改以下 **3 處專案專屬設定**：
   * `<title>` 與 `.brand` 改為本案專案名稱。
   * `STORAGE_KEY` 改為本案專屬鍵名（例如 `"<project_slug>_360_pins_v1"`），避免與其他案件快取互相干擾。
   * **預設首頁測站（`defaultIdx`）**：預設選擇**最具代表性的建築入口／外圍遠景站點**（優先於屋頂或暗處），讓開啟第一眼就能理解基地位置。

### Step 4：必須嚴格保留的 UI/UX 設計規範（不可退化）
`templates/index.html` 已內建以下經實戰打磨的規範，客製修改時**不可破壞**：
* **直覺拖曳方向**：左右與上下皆採一致的「抓住畫面拉動」邏輯（`targetYaw -= dx * sens`、`targetPitch -= dy * sens`），桌面滑鼠與手機觸控共用同一套 Pointer Events。
* **正透視校正與無 WebGL 降級保護**：預設視角採 **62°（縮放範圍 30°–90°）** 避免超廣角邊緣拉扯；當環境未啟用 WebGL（例如內建預覽視窗或舊裝置）時自動降級為 **2D Canvas 正透視（Rectilinear）投影**，確保零崩潰且無魚眼彎曲變形。
* **畫面純淨度**：**不在環景畫面內疊加浮動超連結箭頭**，保持無遮擋的高清實景檢視體驗。
* **電腦版體驗**：
  * CAD 小地圖支援**按住標題列／底列自由拖動**、**游標中心滾輪縮放（100%–600%）**、放大後平移、編號圓點等比例保持清晰，並支援 **`編輯定位` → `重設預設` / `匯出定位`**。
  * 小地圖籤頁列、分區標籤列、底部縮圖列皆支援**滑鼠中鍵滾輪直接左右橫移**；左上站號列或 `Shift`/`Ctrl`＋滾輪可快速切換上一站／下一站。
* **手機／行動版體驗（`max-width: 820px`）**：
  * 開啟預設**收合 CAD 小地圖與場景縮圖抽屜**，只留單行頂部標題與底部 4 鍵列（`‹` ｜ `☰ 場景選單` ｜ `🗺 CAD地圖` ｜ `›`），留出最大全景面積。
  * CAD 地圖改為全寬彈出覆蓋層，點站點圓點後**自動換站並關閉地圖**；全景與 CAD 地圖均支援**雙指捏合縮放（Pinch-to-Zoom）**與 `touch-action: none`。
* **快取保護鐵則**：一旦使用者開始用「編輯定位」調整點位，**切勿隨意更改 `STORAGE_KEY`**，以免覆蓋或隱藏使用者的瀏覽器調整紀錄。

### Step 5：本機驗證（電腦版＋手機版）
1. 建立 `開啟360導覽.bat`（自動開本機 HTTP 伺服器與瀏覽器）。
2. 背景啟動本機伺服器（`python -m http.server 8765 --bind 127.0.0.1`），用瀏覽器驗證：
   * 桌面視窗：0 console/network 錯誤、預設站點正常載入、分區切換與 CAD 圖面連動正常。
   * 手機視窗（`390×844`）：全景滿版無遮擋、底部 4 鍵正常、地圖與選單抽屜開關順暢。

### Step 6：發佈至 GitHub Pages 外網與後續定位同步
* 若使用者要求發佈外網：
  1. 確認 `gh auth status` 已登入（目前帳號 `new210360-create`）。
  2. 建立 `.gitignore`（排除 `*.py`、`*.bat`、`contact_sheet_*.jpg`、`manifest_raw.json`）與 `.nojekyll`。
  3. `git init -b main` → `git add` → `git commit` → `gh repo create <repo-name> --public --source=. --remote=origin --push`。
  4. 啟用 Pages：`gh api --method POST repos/<owner>/<repo-name>/pages -f "source[branch]=main" -f "source[path]=/"`。
  5. 回報永久 HTTPS 網址：`https://<owner>.github.io/<repo-name>/`。
* **若使用者後續用「編輯定位 → 匯出定位」提供新版 `stations.js`**：
  * 直接覆蓋 `<PROJECT_DIR>/tour_360/stations.js` → `git add stations.js && git commit -m "Update calibrated CAD pin positions" && git push origin main`，約 30–60 秒外網即同步更新。
