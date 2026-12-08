# Computer Vision Modeling

Folder `modeling/` menyimpan eksperimen dan artefak yang berkaitan dengan pengembangan model Computer Vision untuk mendukung observasi selama simulasi wawancara FOKARA.

## Struktur

```text
modeling/
├── .gitignore
├── README.md
├── script modeling/
│   ├── Gesture.ipynb
│   ├── modeling-head-motion.ipynb
│   ├── Preprocessing_Modelling.ipynb
│   └── rf-ekspression-fix.ipynb
└── testing model with camera/
    ├── requirements.txt
    ├── testing_head_motion.py
    ├── class/
    └── models/
    ```

## Area pemodelan

Eksperimen yang tersimpan mencakup:
- Gerakan kepala (head motion).
- Pelacakan arah pandangan/mata (eye tracking).
- Ekspresi wajah (facial expression).
- Preprocessing dan pemodelan data visual.

Nama notebook menunjukkan fokus eksperimen; detail arsitektur, dataset, label, hyperparameter, dan metrik harus merujuk pada isi notebook serta catatan eksperimen masing-masing.

## Artefak model

Folder `testing model with camera/models/` memuat file model berikut:

- `efficientnet_b0_best_eyes_tracking.pth`
- `efficientnet_b0_headmotion.pth`
- `tf_efficientnetv2_s_rafdb_expression.pth`

Terdapat pula `class/class_mapping_headmotion.json` sebagai pemetaan kelas untuk pengujian head motion.

Keberadaan artefak di folder ini tidak dengan sendirinya membuktikan bahwa seluruh artefak merupakan versi yang dipakai backend saat ini. Pastikan file yang digunakan saat deployment sesuai dengan konfigurasi `backend/app/services/cv/`.

## Pengujian dengan kamera

Folder `testing model with camera/` berisi script `testing_head_motion.py` dan dependency khusus pada `requirements.txt`. Periksa instruksi dan konfigurasi model di script sebelum menjalankan pengujian. Pengujian memerlukan kamera yang dapat diakses dan dependency yang sesuai.

## Reproducibility

Untuk dokumentasi eksperimen yang dapat direproduksi, catat:
- Sumber dan versi dataset serta izin penggunaannya.
- Pembagian data train, validation, dan test.
- Preprocessing dan augmentasi.
- Arsitektur model dan bobot pretrained.
- Hyperparameter dan jumlah epoch.
- Metrik evaluasi per kelas, confusion matrix, serta keterbatasan model.
- Versi artefak model yang diintegrasikan ke backend.

## Catatan

Jangan mengunggah dataset privat atau data wajah pengguna tanpa izin. Perhatikan ukuran file model dan kebijakan penyimpanan GitHub; gunakan Git LFS atau penyimpanan artefak yang disepakati tim apabila ukuran file melampaui batas repository.