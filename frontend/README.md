# Frontend FOKARA

Frontend FOKARA merupakan antarmuka web untuk pengguna dalam menjalankan simulasi wawancara, mengakses riwayat, dan melihat hasil evaluasi.

## Struktur

```text
frontend/
├── web/
│   ├── assets/
│   │   ├── css/
│   │   ├── img/
│   │   └── js/
│   │       ├── core/
│   │       └── pages/
│   ├── data/
│   ├── pages/
│   ├── index.html
│   └── login.html
├── .gitignore
├── INTEGRASI-BACKEND.md
└── README.md
```

## Teknologi

- HTML untuk struktur halaman.
- CSS untuk tampilan, komponen, token desain, dan styling per halaman.
- JavaScript untuk interaksi, autentikasi, komunikasi API, pengelolaan state, dan visualisasi.

## Pembagian source code

- `assets/css/`: stylesheet dasar, komponen, design tokens, dan stylesheet per halaman.
- `assets/js/core/`: modul inti seperti API client, autentikasi, konfigurasi, data, store, chart, dan utilitas.
- `assets/js/pages/`: logika JavaScript yang terkait dengan halaman tertentu.
- `assets/img/`: logo dan aset visual.
- `pages/`: halaman riwayat, wawancara, laporan, pemilihan role, dan pengaturan.
- `index.html` dan `login.html`: halaman awal dan autentikasi.

## Menjalankan frontend

Frontend berupa web statis. Cara paling sederhana adalah menggunakan local web server dari root repository, misalnya:

```powershell
python -m http.server 5500 --directory frontend/web
```

Kemudian buka `http://127.0.0.1:5500`.

Pastikan backend berjalan dan konfigurasi API pada `assets/js/core/config.js` mengarah ke alamat backend yang sesuai. Jika frontend menggunakan autentikasi Supabase, pastikan konfigurasi publik Supabase telah disiapkan sesuai mekanisme proyek.

## Integrasi backend

Dokumentasi integrasi lebih lanjut tersedia pada [`INTEGRASI-BACKEND.md`](INTEGRASI-BACKEND.md). Modul `assets/js/core/api.js` menangani komunikasi API, sedangkan `assets/js/core/auth.js` mengelola sesi autentikasi dan header otorisasi.

Jangan menaruh secret key atau token permanen di JavaScript frontend. Token sesi pengguna dikelola oleh mekanisme autentikasi aplikasi dan tidak boleh dibagikan.

## Catatan

- Gunakan konfigurasi backend yang sesuai dengan lingkungan lokal atau deployment.
- Pastikan origin frontend diizinkan oleh konfigurasi CORS backend.
- Uji alur login, sesi wawancara, penyimpanan jawaban, dan halaman laporan setelah perubahan integrasi.