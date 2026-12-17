# Restful Booker API 測試

針對 [Restful Booker](https://restful-booker.herokuapp.com)（練習用的訂房 API）撰寫的自動化測試。

測試涵蓋完整的 CRUD 流程（新增、查詢、修改、刪除）及登入驗證，使用 pytest 和 requests。

## 測試案例

| 測試 | 驗什麼 |
|---|---|
| `test_get_booking` | 新增一筆訂房後查詢，所有欄位正確 |
| `test_get_booking_not_found` | 查詢不存在的訂房，回 404 |
| `test_create_booking` | 新增訂房，回應包含送出的資料和訂房編號 |
| `test_create_wrong_date` | 退房日早於入住日仍可建立 *(xfail：系統應回 400)* |
| `test_auth_success` | 送正確帳密，拿到 token |
| `test_auth_fail` | 送錯誤密碼，系統卻回 200 *(xfail：應回 401)* |
| `test_update_booking` | 新增後修改，回應反映修改後的值 |
| `test_del_booking` | 新增、刪除、再查一次確認 404 |

### 發現的問題

標記 `xfail` 的測試記錄了 API 的問題：

- **退房早於入住仍可建立**：`POST /booking` 送出退房日比入住日早的訂房，系統回 200 並建立成功。預期應回 400。
- **密碼錯誤卻回 200**：`POST /auth` 送錯誤密碼，系統回 200 和 `{"reason":"Bad credentials"}`，而非 401。

## 事前準備

- Python 3.13+
- pip

## 安裝

```bash
git clone https://github.com/AlienYukii/restful-booker-API-test.git
cd restful-booker-API-test
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux
pip install -r requirements.txt
```

## 執行測試

```bash
python -m pytest -v
```

## CI

GitHub Actions 在每次 push 和開 PR 時自動執行 `python -m pytest -v`。

> **注意**：測試會打 Restful Booker 的線上伺服器。如果伺服器慢或掛掉，CI 可能會紅燈，但不是程式的問題。每支測試都自己新增資料，不依賴其他人的訂房。

## 技術棧

- Python 3.13
- pytest 9.2
- requests 2.34
