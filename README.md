# 居家安全大家來找碴

12 張場景、70 個危險點，每張都有「改善前／改善後」兩張圖（Google Gemini 生成）。

- 開啟：直接打開 `index.html`（圖片在 `img/`，要放在同一個資料夾）。
- 玩法：選圖 → 點危險的地方 → 看說明 → 看正確做法（左右拉動比較）→ 聊一聊。
- 修改文字或圈選位置：`work/scenes_a.py`、`work/scenes_b.py`，改完執行 `python3 build.py`。
- 圈選座標單位是 1376×774 預覽圖的像素：`(中心x, 中心y, 半寬, 半高)`；`ring` 是改善前、`OK` 是改善後。
- 檢查圈選：`cd work && python3 ov.py out.jpg s01 s02`。
- 線上版：https://mattsue1003.github.io/home-safety-spot/
- `work/layers.py`：產生立體書的人物紙片（`_p.webp`）與背景（`_bg.webp`）；`work/mask/` 是人物遮罩。
