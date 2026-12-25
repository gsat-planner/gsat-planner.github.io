# 學測進度排程

讓準備學測的學生自己排讀書進度的靜態網站，部署在 https://gsat-planner.github.io/ ，沒有建置步驟，`index.html` 就是完成品。

- `index.html`：整個網頁。進度存在使用者瀏覽器的 localStorage（`gsat-planner-v1`），沒有伺服器。不要改這個 key 或網址，否則大家的進度會消失。
- 資料格式：`off` 是休息日（from／to／n），`cap` 是平日／假日每天上限（分鐘），項目的 `min` 是每單元（七千單為每 10 個、固定項目為每次）的估計分鐘。舊進度沒有這些欄位時視為未設定；新增欄位一律要在 `clean()` 補預設值。
- `words.csv`：七千單 Level 1–6 共 6,371 詞條，由 `tools/build_words.py` 從英霸 Wordloom 的 `L1.txt`–`L6.txt` 產生。進度記的是「第幾個字」，所以不可增刪或重排。
- `sw.js`：離線快取。**改了任何網站檔案都要把 `VERSION` 加 1。**
- 本機測試：`python3 -m http.server`，再開 http://localhost:8000 。
- 不要放到 gsat-english-review.github.io 底下：那個網站的 `sw.js` 會把同網域其他頁面存成它自己的離線首頁。
