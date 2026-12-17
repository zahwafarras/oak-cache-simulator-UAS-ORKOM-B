# Simulator Cache: Direct-Mapped vs 2-Way Set Associative (LRU/FIFO)

Project Akhir Organisasi dan Arsitektur Komputer, Informatika, Universitas Bengkulu.

Tema: **Cache memory**. Pertanyaan: seberapa besar 2-way set associative mengurangi conflict miss dibanding direct-mapped, pada workload sekuensial, acak, dan berbenturan, dan apa harganya?

## Anggota dan peran

| Nama | NPM | Peran |
|---|---|---|
| Nikeisha Perlita Salsabila CST. | G1A025010 | Architecture Designer |
| Ignes Puspa Lestari | G1A025018 | Simulation Engineer |
| Zahwa Farras Azzahra | G1A025026 | Performance Analyst |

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
