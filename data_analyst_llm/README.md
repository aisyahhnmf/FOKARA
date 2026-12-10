# FOKARA — Data Analyst LLM

Folder ini berisi komponen untuk pengelolaan question bank, prompt, knowledge base, Retrieval-Augmented Generation (RAG), generasi pertanyaan, dan evaluasi jawaban menggunakan LLM.

## Cakupan

- Pemilihan pertanyaan berdasarkan role dan level.
- Generasi pertanyaan dan follow-up.
- Pengambilan konteks dari knowledge base melalui RAG.
- Evaluasi jawaban menggunakan rubrik.
- Validasi struktur hasil evaluasi.

## Keputusan desain question bank

Rancangan question bank pada paket ini mencakup:
- 7 pertanyaan utama per simulasi: 2 pertanyaan umum dan 5 pertanyaan teknis.
- 3 role: Data Analyst, Data Scientist, dan Data Engineer.
- 3 level: Beginner, Intermediate, dan Advanced.
- Rancangan total 47 pertanyaan: 2 pertanyaan umum dan 3 × 3 × 5 pertanyaan teknis.

Rubrik umum mencakup `relevance`, `communication`, `self_awareness`, dan `persuasiveness`. Rubrik teknis mencakup `relevance`, `technical_accuracy`, `reasoning`, `problem_solving`, dan `communication`. Skor rubrik dirancang pada rentang 0–4.

Follow-up dirancang maksimal dua pertanyaan untuk setiap pertanyaan utama. Hubungan pertanyaan lanjutan perlu disimpan menggunakan `parent_question_id` dan counter yang sesuai.

## Struktur folder

```text
data_analyst_llm/
├── data/
│   ├── question_bank.csv
│   ├── question_bank_backup.csv
│   ├── rubric.json
│   ├── evaluation_schema.json
│   └── *_dummy.csv
├── knowledge_base/
│   ├── data_analyst.md
│   ├── data_engineer.md
│   └── data_scientist.md
├── prompts/
│   ├── 01_question_generation.txt
│   ├── 02_answer_evaluation.txt
│   ├── 03_followup_generation.txt
│   └── 04_rag_answering.txt
├── src/
│   ├── followup_engine.py
│   ├── llm_engine.py
│   ├── question_selector.py
│   ├── rag_engine.py
│   ├── run_evaluation.py
│   ├── run_question_generation.py
│   └── validate_question_bank.py
├── .env.example
├── requirements.txt
└── README.md
```

## Instalasi

Gunakan Python yang kompatibel dengan dependency pada `requirements.txt`.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Salin `.env.example` menjadi `.env` dan isi API key yang dibutuhkan secara lokal. Jangan commit `.env`.

## Modul utama

| File | Fungsi |
|---|---|
| `question_selector.py` | Memilih pertanyaan dari question bank berdasarkan parameter sesi |
| `rag_engine.py` | Menyediakan retrieval konteks dari knowledge base |
| `llm_engine.py` | Menangani interaksi dengan layanan/model LLM |
| `run_question_generation.py` | Runner untuk pengujian generasi pertanyaan |
| `run_evaluation.py` | Runner untuk pengujian evaluasi jawaban |
| `followup_engine.py` | Logika pembentukan pertanyaan lanjutan |
| `validate_question_bank.py` | Validasi data question bank |

## Alur integrasi

1. Backend menerima role dan level pengalaman.
2. Sistem memilih pertanyaan umum dan teknis.
3. RAG mengambil konteks relevan dari knowledge base untuk kebutuhan yang sesuai.
4. LLM menghasilkan pertanyaan atau evaluasi dalam format yang diminta prompt.
5. Backend memvalidasi struktur keluaran dan mengaitkan hasil dengan pertanyaan/jawaban.
6. Jika diperlukan, sistem dapat menghasilkan follow-up dengan memperhatikan batas jumlah dan relasi pertanyaan induk.

Detail integrasi aktual dapat berbeda mengikuti implementasi backend dan konfigurasi deployment.

## Data dummy

File dengan akhiran `_dummy.csv` digunakan untuk pengujian atau demonstrasi pipeline. Data tersebut bukan rekaman hasil wawancara pengguna nyata dan tidak boleh disajikan sebagai data empiris pengguna.

## Batasan

Knowledge base yang tersedia merupakan dokumen ringkas untuk prototipe. Retrieval tidak menjamin kebenaran konteks, dan keluaran LLM dapat mengandung kesalahan. Evaluasi yang lebih kuat memerlukan sumber tepercaya, versi sumber, pengujian terstruktur, dan pembandingan dengan penilai manusia atau answer key yang tervalidasi.

## Keamanan

Jangan memasukkan API key, secret, access token, atau refresh token ke dalam source code, prompt, notebook, atau repository.