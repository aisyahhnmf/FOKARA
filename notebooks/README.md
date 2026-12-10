# Notebooks

Folder ini disediakan sebagai lokasi notebook eksperimen dan analisis proyek FOKARA.

## Isi saat ini

Pada pemeriksaan struktur repository, belum ditemukan file notebook pada tingkat teratas folder `notebooks/`. Notebook eksperimen Computer Vision yang sudah ada tersimpan di:

`modeling/script modeling/`

## Panduan penambahan notebook

Jika notebook baru ditambahkan ke folder ini:
- Beri nama file yang menjelaskan tujuan eksperimen.
- Tambahkan ringkasan tujuan, sumber data, metode, dan hasil pada sel Markdown awal.
- Catat dependency dan versi library.
- Pastikan path file dapat dijalankan ulang atau dijelaskan.
- Hapus output besar atau data sensitif yang tidak perlu sebelum commit.
- Jangan menyimpan API key, token, atau kredensial di notebook.

Notebook bukan pengganti script produksi. Kode yang akan digunakan backend perlu dipindahkan atau diintegrasikan ke modul aplikasi setelah diuji.
