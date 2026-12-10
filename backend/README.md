# Backend FOKARA

Backend FOKARA dibangun menggunakan **FastAPI** dan berfungsi sebagai lapisan API yang menghubungkan frontend, Supabase, modul LLM, Computer Vision, serta analitika data.

## Struktur

```text
backend/
├── app/
│   ├── routes/
│   │   ├── analytics.py
│   │   ├── evaluation.py
│   │   ├── history.py
│   │   ├── jobs.py
│   │   ├── master_data.py
│   │   └── sessions.py
│   ├── services/
│   │   └── cv/
│   │       ├── eye_tracking.py
│   │       ├── facial_expression.py
│   │       ├── head_motion.py
│   │       └── model_loader.py
│   ├── auth.py
│   ├── config.py
│   ├── database.py
│   └── main.py
├── sql/
│   └── 001_supabase_auth_participants.sql
├── tests/
├── .env.example
├── requirements.txt
└── README.md
```

## Tanggung jawab komponen

- `app/main.py`: inisialisasi aplikasi FastAPI, middleware, dan registrasi router.
- `app/auth.py`: autentikasi pengguna dan pengambilan profil participant.
- `app/config.py`: pembacaan konfigurasi aplikasi.
- `app/database.py`: koneksi/client database Supabase.
- `app/routes/`: endpoint untuk master data, sesi, evaluasi, riwayat, jobs, dan advanced analytics.
- `app/services/cv/`: layanan pemrosesan observasi Computer Vision.
- `sql/`: skrip SQL pendukung skema/integrasi Supabase.
- `tests/`: pengujian modul Computer Vision.

## Instalasi lokal

Jalankan dari folder `backend/`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Buat file `.env` berdasarkan `.env.example`, lalu isi konfigurasi lokal yang diperlukan. Jangan commit file `.env`.

## Menjalankan API

```powershell
uvicorn app.main:app --reload
```

Alamat lokal default: `http://127.0.0.1:8000`.

Dokumentasi API FastAPI: `http://127.0.0.1:8000/docs`.

## Endpoint

Router yang diregistrasikan di aplikasi mencakup:

| Router | Area fungsi |
|---|---|
| `master_data` | Data referensi aplikasi |
| `sessions` | Pengelolaan sesi wawancara |
| `evaluation` | Evaluasi jawaban |
| `history` | Riwayat dan ringkasan sesi |
| `jobs` | Proses terkait pekerjaan/background task |
| `analytics` | Analitika lanjutan |

Endpoint analitika yang telah diuji:

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/api/analytics/spearman` | Korelasi Spearman antara skor performa dan fitur CV |
| GET | `/api/analytics/clusters` | Clustering sesi menggunakan HDBSCAN |

Endpoint analitika memerlukan Bearer token pengguna yang valid. Jangan menaruh token asli pada dokumentasi, screenshot, contoh request publik, atau repository.

Untuk daftar path dan skema request/response terkini, jalankan backend lalu periksa `/docs` atau `/openapi.json`.

## Advanced Analytics

### Spearman Rank Correlation

Analisis mengukur hubungan monotonik antara skor rubrik dan proporsi label observasi CV. Nilai korelasi (`rho`) berada pada rentang -1 hingga +1. Nilai p perlu ditafsirkan dengan memperhatikan jumlah pengujian, ukuran sampel, dan kualitas data. Korelasi tidak membuktikan sebab-akibat.

### HDBSCAN

Clustering menggunakan fitur skor performa dan fitur CV yang memenuhi kriteria ketersediaan. Data dengan fitur yang tidak lengkap tidak dimasukkan ke complete-case clustering. Fitur distandardisasi sebelum proses clustering. Label `-1` merupakan noise menurut algoritma, bukan kategori performa rendah.

Kelengkapan observasi dan evaluasi antarsesi dapat berbeda. Karena itu, jumlah sesi yang dianalisis dapat lebih kecil daripada total sesi yang tersimpan.

## Pengujian

Pengujian model CV tersedia di `tests/`. Jalankan dari folder `backend/` sesuai dependency yang terpasang, misalnya:

```powershell
python -m pytest tests
```

Perintah tersebut mengasumsikan `pytest` tersedia di lingkungan. Jika belum, pasang dependency pengujian yang diperlukan atau gunakan cara eksekusi yang ditentukan pada file test.

## Keamanan

- Jangan commit `.env`.
- Jangan membagikan `SUPABASE_URL` privat, secret key, access token, refresh token, maupun API key.
- Batasi CORS ke origin frontend yang benar-benar digunakan.
- Gunakan kredensial dan data uji terpisah untuk pengembangan.