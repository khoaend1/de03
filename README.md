# de03 - Flask + users (id, name)

Ứng dụng web nhỏ: xem và thêm user (bảng `users(id, name)`).

## Chạy local

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows  (Mac/Linux: source .venv/bin/activate)
pip install -r requirements.txt
python app.py                   # mở http://127.0.0.1:5000
```

(Local dùng SQLite, không cần cài database.)

## Chạy bằng Docker

```bash
docker compose up --build       # mở http://localhost:8000  (web + MySQL)
```

Dữ liệu MySQL lưu ở volume có tên `dbdata`.

## Deploy

https://de03-w4kq.onrender.com

- Render.com: New Web Service -> chọn repo `de03`
  - Build: `pip install -r requirements.txt`
  - Start: `gunicorn app:app`
  - Lấy **Deploy Hook URL** -> GitHub repo -> Settings -> Secrets -> `RENDER_DEPLOY_HOOK`
- Mỗi lần push vào `main`, GitHub Actions (`.github/workflows/ci-cd.yml`) sẽ test,
  gọi deploy lên Render và build/push image lên `ghcr.io/khoaend1/de03:latest`.
