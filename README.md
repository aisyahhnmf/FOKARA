# FOKARA

**FOKARA** adalah platform simulasi wawancara kerja berbasis web yang mengintegrasikan Large Language Model (LLM), Retrieval-Augmented Generation (RAG), Speech-to-Text (STT), Computer Vision, dan analitika data. Sistem dirancang untuk membantu pengguna berlatih wawancara sekaligus memperoleh ringkasan evaluasi jawaban dan observasi perilaku visual selama simulasi.

> **Status proyek:** prototipe akademik. Ketersediaan fitur bergantung pada konfigurasi backend, layanan eksternal, model, dan data yang tersedia.

## Fitur utama

- **Simulasi wawancara:** pemilihan role dan level, penyajian pertanyaan, serta pencatatan jawaban.
- **Generasi dan evaluasi jawaban:** LLM digunakan untuk membantu menghasilkan pertanyaan dan mengevaluasi jawaban berdasarkan rubrik.
- **RAG:** menyediakan konteks pengetahuan sesuai role untuk mendukung proses generasi/evaluasi.
- **Speech-to-Text:** transkripsi jawaban suara menggunakan layanan/model STT yang dikonfigurasi.
- **Computer Vision:** modul observasi arah pandangan, gerakan kepala, dan ekspresi wajah.
- **Riwayat dan laporan:** penyimpanan sesi serta penyajian hasil evaluasi.
- **Advanced Analytics:** analisis hubungan fitur CV dengan skor menggunakan Spearman Rank Correlation dan pengelompokan sesi menggunakan HDBSCAN.

## Arsitektur tingkat tinggi

```text
Pengguna
   |
   v
Frontend Web (HTML, CSS, JavaScript)
   |
   v
Backend API (FastAPI)
   |             |                 |
   v             v                 v
Supabase     LLM / RAG / STT    Computer Vision
   |                               |
   +---------------+---------------+
                   |
                   v
          Data dan hasil sesi
                   |
                   v
       Spearman Correlation / HDBSCAN
```

Komponen utama berada di folder `frontend/`, `backend/`, `data_analyst_llm/`, dan `modeling/`. Penjelasan lebih rinci tersedia pada README masing-masing folder dan dokumentasi di `docs/`.

## Struktur repository

```text
FOKARA/
├── backend/           # FastAPI, autentikasi, database, CV services, analytics
├── data_analyst_llm/  # Question bank, prompt, RAG, LLM, dan evaluasi
├── docs/              # Dokumentasi API, arsitektur, dan database
├── frontend/          # Antarmuka web
├── modeling/          # Notebook eksperimen dan artefak model CV
├── notebooks/         # Ruang notebook/eksperimen proyek
├── scripts/           # Script pendukung
├── .gitignore
└── README.md
```

## Teknologi

| Bagian | Teknologi |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, FastAPI, Uvicorn |
| Database dan autentikasi | Supabase |
| LLM | Groq API/model yang ditentukan konfigurasi |
| RAG | Modul retrieval dan knowledge base |
| Speech-to-Text | Whisper melalui layanan yang dikonfigurasi |
| Computer Vision | Python, OpenCV, PyTorch dan model terkait |
| Analitika | SciPy, scikit-learn, Spearman, HDBSCAN |

Versi dependency yang digunakan dapat dilihat pada `backend/requirements.txt`, `data_analyst_llm/requirements.txt`, dan file requirements pada folder pengujian model.

## Persyaratan

- Git
- Python sesuai versi yang kompatibel dengan dependency proyek (disarankan memeriksa versi Python pada lingkungan pengembangan tim)
- Browser modern
- Akun/proyek Supabase dan kredensial layanan yang diperlukan
- API key layanan LLM apabila fitur LLM diaktifkan
- Kamera dan izin akses kamera untuk pengujian fitur Computer Vision melalui kamera

## Menjalankan proyek

### 1. Clone repository

```bash
git clone https://github.com/aisyahhnmf/FOKARA.git
cd FOKARA
```

### 2. Siapkan backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Salin `.env.example` menjadi `.env`, kemudian isi variabel konfigurasi sesuai lingkungan masing-masing. **Jangan mengunggah `.env` atau membagikan token/API key.**

Jalankan API dari direktori `backend/`:

```powershell
uvicorn app.main:app --reload
```

Secara default, server lokal dapat diakses melalui `http://127.0.0.1:8000`. Dokumentasi interaktif FastAPI tersedia di `http://127.0.0.1:8000/docs` apabila diaktifkan oleh aplikasi.

### 3. Jalankan frontend

Frontend berupa aplikasi web statis. Buka `frontend/web/index.html` melalui local web server atau mekanisme hosting yang digunakan proyek. Pastikan konfigurasi API pada frontend mengarah ke backend yang sedang digunakan. Detail integrasi terdapat pada `frontend/INTEGRASI-BACKEND.md`.

### 4. Konfigurasi layanan

Pastikan konfigurasi Supabase, layanan LLM/STT, dan endpoint backend sesuai lingkungan. Jangan menaruh kredensial langsung di source code.

## Advanced Analytics

Backend menyediakan dua endpoint analitika yang memerlukan autentikasi:

- `GET /api/analytics/spearman` — menghitung korelasi peringkat Spearman antara skor rubrik dan fitur observasi CV yang tersedia.
- `GET /api/analytics/clusters` — melakukan clustering sesi menggunakan HDBSCAN.

Keduanya menggunakan data sesi pengguna yang terautentikasi. Hasil analisis bersifat eksploratif. Korelasi tidak menunjukkan sebab-akibat, sedangkan label noise HDBSCAN (`-1`) tidak berarti performa pengguna buruk. Hasil juga dipengaruhi jumlah, kelengkapan, dan kualitas data.

## Pengujian

Backend memiliki pengujian untuk modul eye tracking, facial expression, dan head motion di `backend/tests/`. Jalankan pengujian sesuai dependency dan instruksi yang tersedia pada folder tersebut. Notebook eksperimen model berada di `modeling/`.

## Keamanan dan privasi

- Jangan commit `.env`, API key, access token, refresh token, atau kredensial database.
- Gunakan `.env.example` hanya untuk mendokumentasikan nama variabel tanpa nilai rahasia.
- Data wawancara dan observasi visual dapat bersifat sensitif. Gunakan data uji yang sesuai izin dan batasi akses database.
- Jangan menggunakan data dummy sebagai hasil pengguna nyata.
- Pastikan izin kamera dan persetujuan pengguna diperoleh sebelum pengambilan data visual.

## Keterbatasan

- Kualitas hasil LLM dipengaruhi model, prompt, konteks RAG, dan kualitas jawaban.
- Observasi CV dipengaruhi pencahayaan, posisi kamera, kualitas video, dan kondisi pengguna.
- Kelengkapan data antarsesi belum tentu seragam. Sebagian sesi dapat tidak memenuhi kebutuhan analisis tertentu.
- Spearman menunjukkan hubungan monotonik, bukan kausalitas. Jika menguji banyak fitur sekaligus, interpretasi perlu mempertimbangkan pengujian berganda.
- HDBSCAN dapat menghasilkan noise dan jumlah cluster yang berubah mengikuti karakteristik data serta parameter.
- Hasil analitika pada prototipe belum dapat digeneralisasikan tanpa evaluasi pada data yang lebih luas.

## Pengembangan selanjutnya

- Menambah dan memvalidasi data observasi CV serta evaluasi wawancara.
- Menguji performa model pada variasi kondisi pengguna dan perangkat.
- Memperkuat evaluasi LLM dengan penilaian manusia atau answer key yang tervalidasi.
- Melakukan evaluasi stabilitas clustering dan koreksi pengujian berganda.
- Meningkatkan dokumentasi, pengujian otomatis, dan deployment.

## 👥 Tim Pengembang & Pembagian Tugas

FOKARA dikembangkan secara kolaboratif oleh tim dengan pembagian tanggung jawab pada pengembangan antarmuka, sistem simulasi wawancara, Computer Vision, serta integrasi aplikasi.

| Nama Anggota | Jobdesk dan Tanggung Jawab |
|---|---|
| **Aisyah Nailah Mufidah** | Bertanggung jawab pada perancangan dan pengembangan UI/UX, termasuk tampilan antarmuka, tata letak, dan alur interaksi pengguna pada aplikasi FOKARA. |
| **Alifia Anissa Rahma** | Bertanggung jawab pada pengembangan sistem simulasi wawancara, pengelolaan alur pertanyaan dan evaluasi jawaban berbasis LLM, serta pengembangan fitur analitika data menggunakan Spearman Rank Correlation dan HDBSCAN Clustering. |
| **Dea Aulia Rifda Yuniar** | Bertanggung jawab pada pengembangan model Computer Vision untuk menganalisis ekspresi wajah, arah pandangan mata (*eye gaze*), dan pergerakan kepala (*head movement*) selama simulasi wawancara. |
| **Sheila Kamila Zahra** | Bertanggung jawab pada pengembangan aplikasi dan integrasi antarkomponen sistem untuk mendukung fungsionalitas platform FOKARA. |

## Lisensi

Tambahkan informasi lisensi sesuai keputusan tim/pemilik repository. Jangan mengasumsikan lisensi terbuka apabila belum ditetapkan.