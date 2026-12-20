# Simulator Cache: Direct-Mapped vs 2-Way Set Associative (LRU/FIFO)

Project Akhir Organisasi dan Arsitektur Komputer, Informatika, Universitas Bengkulu.

Tema: **Cache memory**. Pertanyaan: seberapa besar 2-way set associative mengurangi conflict miss dibanding direct-mapped, pada workload sekuensial, acak, dan berbenturan, dan apa harganya?

## Anggota

| Nama | NPM |
|---|---|
| Nikeisha Perlita Salsabila CST. | G1A025010 |
| Ignes Puspa Lestari | G1A025018 |
| Zahwa Farras Azzahra | G1A025026 |

## Isi

| Berkas | Fungsi |
|---|---|
| `cache_sim.py` | Model cache (tag/status saja, read-only): Direct-Mapped (`ways=1`) dan N-way (LRU/FIFO), statistik, log eviction |
| `generate_workloads.py` | Membuat 5 workload deterministik (seed 42) ke `workloads/` |
| `config.json` | Parameter: 8 blok, blok 4 byte, miss penalty 10 siklus, hit time, daftar desain |
| `run_experiments.py` | Menjalankan semua desain x workload, menulis `results/*.csv` dan grafik |
| `tests/test_cache.py` | 11 skenario uji fungsional (termasuk kasus batas) |
| `results/` | `results.csv`, `sensitivity.csv`, `hit_rate.png`, `amat.png`, `block_diagram.png`, `test_output.txt` |
| `docs/` | Laporan, slide presentasi, lampiran proposal/logbook/refleksi |

## Cara menjalankan

Butuh Python 3.9+. Grafik membutuhkan `matplotlib` dan `numpy`.

```bash
pip install -r requirements.txt
python generate_workloads.py                # membuat workloads/*.txt
python -m unittest discover -s tests -v     # 11 uji fungsional
python run_experiments.py                   # menghasilkan results/
```

Di Windows, jika `python` tidak dikenali, gunakan `py` sebagai gantinya (misalnya `py run_experiments.py`).

## Asumsi dan batas model

- Alamat byte; kapasitas 8 blok x 4 byte = 32 byte, sama untuk semua desain.
- Hanya akses baca; tidak ada write policy dan tidak ada data, hanya tag.
- **AMAT** = hit time + miss rate x miss penalty. Satuannya *siklus model*, bukan waktu fisik, dan tidak divalidasi pada perangkat keras nyata.
- Biaya relatif desain = jumlah pembanding tag per akses (1 untuk DM, 2 untuk 2-way).
- Hit time 2-way yang sama dengan DM (1,0) adalah asumsi optimistis; `sensitivity.csv` menguji hit time 1,1 sampai 1,5.

## Format trace

Satu alamat desimal per baris. Tambah workload dengan menaruh berkas `.txt` di `workloads/` dan menambah namanya di `config.json`.

## Dokumentasi penggunaan AI generatif

Kerangka kode, workload, dan draf dokumen dibuat dengan bantuan Claude (Anthropic). Semua angka pada laporan berasal dari menjalankan `run_experiments.py`. Kelompok wajib menjalankan ulang, memverifikasi, dan memahami kode.

## REVISI
## Repositori & Version Control
Riwayat pengembangan, perubahan desain dari *baseline* ke konfigurasi usulan, serta log *commit* proyek ini dapat ditelusuri melalui repositori Git berikut:
* **GitHub Repository:** [https://github.com/zahwafarras/oak-cache-simulator-UAS-ORKOM-B](https://github.com/zahwafarras/oak-cache-simulator-UAS-ORKOM-B)

---
## Struktur Proyek
```text
cache_project/
├── config.json              # Parameter arsitektur cache dan konfigurasi eksperimen
├── generate_workloads.py    # Generator 5 pola akses memori (sequential, random, loop3, hotcold, thrash)
├── cache_sim.py             # Modul utama simulasi pemetaan cache dan kebijakan replacement
├── run_experiments.py       # Skrip otomatisasi eksperimen lintas konfigurasi dan workload
├── tests/
│   └── test_cache.py        # Unit test fungsional dan edge cases
└── README.md                # Dokumentasi proyek, panduan reproduksi, dan batasan model
```
## Cara Menjalankan & Mengulang Eksperimen via config.json
Untuk mereproduksi eksperimen atau menguji skenario desain cache baru, ikuti langkah berikut:Langkah 
- Langkah 1: Ubah Parameter pada config.jsonBuka file config.json dan sesuaikan nilai parameter arsitektur yang diinginkan. Contoh struktur konfigurasi:
```
{
  "cache_size_bytes": 1024,
  "block_size_bytes": 32,
  "associativity": 4,
  "replacement_policy": "LRU",
  "hit_latency_cycles": 1,
  "miss_penalty_cycles": 50
} 
```
- Langkah 2: Bangkitkan Beban Kerja (Workloads)
Jalankan generator untuk membuat ulang berkas jejak alamat memori (memory trace):
Bash
python generate_workloads.py
- Langkah 3: Jalankan Simulasi Utama / Eksperimen
Eksekusi skrip eksperimen untuk memproses seluruh workload berdasarkan config.json terbaru:
Bash
python run_experiments.py
- Langkah 4: Verifikasi dengan Unit Test
Pastikan seluruh skenario fungsional dan kasus batas (edge cases) berjalan tanpa galat:
Bash
python -m unittest discover -s tests -v

## Asumsi Model & Batasan Simulator
Agar interpretasi hasil eksperimen tetap akurat, simulator ini dibangun dengan batasan berikut:

Bukan Pengukuran Waktu Fisik Nyata (Non-Wall-Clock Timing): Simulator memodelkan perilaku arsitektur secara fungsional dan berbasis siklus logis (logical cycles / jumlah hit dan miss). Angka AMAT atau latensi merupakan estimasi matematis berdasarkan parameter konfigurasi, bukan pengukuran waktu eksekusi fisik (nanodetik/milidetik) pada silikon prosesor nyata.

Abstraksi Hierarki Memori: Simulasi berfokus pada satu tingkat cache (L1) dan mengasumsikan miss penalty bersifat konstan tanpa memodelkan antrean bus, DRAM refresh, maupun prefetcher perangkat keras.
