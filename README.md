# site-360-virtual-tour

Antigravity / AI Agent Skill：從 **360° 全景照片**（公開 Google 相簿連結或本機資料夾）與 **CAD 平面／配置圖**，快速建立「含互動 CAD 小地圖、行動版優化、零外部依賴、支援離線與 GitHub Pages 永久外網發佈」的 360° 現況實景導覽網頁。

## 內容架構

```text
site-360-virtual-tour/
├── SKILL.md                  # Agent 完整 6 步驟作業規範與 UI/UX 準則
├── templates/
│   └── index.html            # 定版純 WebGL 360° 導覽模板（電腦版＋手機版優化）
└── scripts/
    └── download_360.py       # 公開 Google Photos 360° 全景圖批次下載腳本（4K + 縮圖）
```

## 主要特色

* **純 WebGL 4K 全景渲染**：免任何外部 CDN，離線與外網都能秒開，支援縮圖預載與前後站背景快取。
* **互動式 CAD 小地圖**：多圖面切換（配置圖／各樓層平面／屋頂）、自由拖動、游標中心滾輪縮放（100%–600%）、放大平移、內建「編輯定位／重設預設／匯出 `stations.js`」。
* **行動裝置友善（`≤ 820px`）**：開啟即享滿版無遮擋全景、底部 4 鍵導覽列、彈出式 CAD 地圖與抽屜式場景縮圖、支援雙指捏合縮放（Pinch-to-Zoom）。
* **一鍵發佈外網**：內建 `.nojekyll` 與 GitHub Pages 發佈流程，電腦關機也能隨時檢視。

## 安裝方式（Workspace Skill）

將本專案 clone 到工作區的 `.agents/skills/` 目錄下即可自動載入：

```bash
git clone https://github.com/new210360-create/site-360-virtual-tour.git .agents/skills/site-360-virtual-tour
```

## 呼叫範例

> 執行 360 現況實景導覽專案（`site-360-virtual-tour`），案名是 `XXX`，相簿連結是 `https://photos.app.goo.gl/...`，CAD 平面圖在 `...`，幫我建立並發佈到 GitHub Pages。
