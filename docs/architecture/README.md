# Arsitektur Sistem FOKARA

FOKARA menggunakan arsitektur web client–server. Frontend menyediakan antarmuka, backend mengelola proses aplikasi dan API, sedangkan layanan data, LLM, STT, serta Computer Vision mendukung fungsi simulasi dan analisis.

## Komponen utama

1. **Frontend Web** — halaman login, pemilihan role, simulasi wawancara, riwayat, laporan, dan pengaturan.
2. **Backend API** — FastAPI sebagai penghubung frontend dengan database dan layanan pemrosesan.
3. **Supabase** — penyimpanan data aplikasi dan dukungan autentikasi.
4. **Data Analyst LLM** — question bank, prompt, RAG, generasi pertanyaan, dan evaluasi jawaban.
5. **Computer Vision** — modul eye tracking, facial expression, dan head motion.
6. **Advanced Analytics** — Spearman Rank Correlation dan HDBSCAN untuk analisis data sesi.

## Gambaran alur

```text
Pengguna
   |
   v
Frontend Web
   |
   v
FastAPI Backend
   |             |                 |
   v             v                 v
Supabase     LLM / RAG / STT    CV Services
   |                               |
   +---------------+---------------+
                   |
                   v
           Data hasil sesi
                   |
                   v
         Analitika lanjutan
       (Spearman dan HDBSCAN)
```

Diagram ini merupakan gambaran konseptual. Detail urutan pemanggilan fungsi dan pertukaran data mengikuti implementasi pada source code.

## Referensi source code

- Backend entry point: `backend/app/main.py`
- API routes: `backend/app/routes/`
- CV services: `backend/app/services/cv/`
- Frontend: `frontend/web/`
- LLM/RAG: `data_analyst_llm/src/`
- Model experiments: `modeling/`

## Catatan

Perbarui dokumentasi ini apabila ada perubahan arsitektur, layanan eksternal, atau alur data. Hindari memasukkan diagram yang menyatakan integrasi telah aktif jika implementasi/deployment-nya belum diverifikasi.