# Dokumentasi API FOKARA

API FOKARA disediakan oleh backend FastAPI pada folder `backend/`.

## Membuka dokumentasi interaktif

Jalankan backend dari folder `backend/`:

```powershell
uvicorn app.main:app --reload
```

Kemudian buka:

- Swagger UI: `http://127.0.0.1:8000/docs`
- OpenAPI JSON: `http://127.0.0.1:8000/openapi.json`

Path di atas merupakan alamat default untuk server lokal. Sesuaikan jika port atau konfigurasi server diubah.

## Kelompok router

| Router | Modul |
|---|---|
| Master data | `app/routes/master_data.py` |
| Sessions | `app/routes/sessions.py` |
| Evaluation | `app/routes/evaluation.py` |
| History | `app/routes/history.py` |
| Jobs | `app/routes/jobs.py` |
| Advanced Analytics | `app/routes/analytics.py` |

## Advanced Analytics

| Method | Path | Deskripsi |
|---|---|---|
| GET | `/api/analytics/spearman` | Menghitung korelasi Spearman antara skor performa dan fitur observasi CV |
| GET | `/api/analytics/clusters` | Mengelompokkan sesi menggunakan HDBSCAN |

Kedua endpoint analitika menggunakan autentikasi Bearer. Gunakan sesi akun sendiri melalui aplikasi atau mekanisme autentikasi yang disediakan. Jangan menyalin token ke dokumentasi, issue publik, atau chat.

Untuk request/response dan daftar path terbaru, OpenAPI yang dihasilkan aplikasi merupakan referensi utama.