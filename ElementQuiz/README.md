# ElementQuiz

元素週期表終端機複習遊戲，使用 Python 標準功能，不需要安裝額外套件。

## 執行方式

從 `ElementQuiz` 的上一層資料夾執行：

```powershell
py -m ElementQuiz.main
```

也可以進入 `ElementQuiz` 資料夾後執行：

```powershell
py main.py
```

## 功能

- 收錄 118 個元素的原子序、符號、中英文名稱。
- 開始遊戲前可選擇全部元素、前 20 個元素，或自訂原子序範圍。
- 四種指定出題模式與一種隨機混合模式。
- 英文答案不區分大小寫，並忽略前後空格。
- 即時回饋、分數、正確率及連續答對統計。
- 每 10 題顯示一次統計。
- 記錄錯題並提供重新練習。
- 輸入 `q` 結束答題或離開錯題複習。

## 專案結構

- `main.py`：主選單與程式進入點
- `elements.py`：118 個元素資料
- `game/question.py`：隨機出題
- `game/quiz.py`：答題與答案判斷
- `game/statistics.py`：成績統計
- `game/review.py`：錯題紀錄與複習
