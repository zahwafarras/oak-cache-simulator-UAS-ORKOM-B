# Simulator Cache: Direct-Mapped vs 2-Way Set Associative (LRU/FIFO)

Project Akhir Organisasi dan Arsitektur Komputer, Informatika, Universitas Bengkulu.
Tema: **Cache memory**. Pertanyaan: seberapa besar 2-way set associative mengurangi conflict miss
dibanding direct-mapped, pada workload sekuensial, acak, dan berbenturan, dan apa harganya?

## Isi

|Berkas|Fungsi|
|-|-|
|`cache\_sim.py`|Model cache (tag/status saja, read-only): Direct-Mapped (`ways=1`) dan N-way (LRU/FIFO), statistik, log eviction|
|`generate\_workloads.py`|Membuat 5 workload deterministik (seed 42) ke `workloads/`|
|`config.json`|Parameter: 8 blok, blok 4 byte, miss penalty 10 siklus, hit time, daftar desain|
|`run\_experiments.py`|Menjalankan semua desain x workload, menulis `results/\*.csv` dan grafik|
|`tests/test\_cache.py`|11 skenario uji fungsional (termasuk kasus batas)|
|`results/`|`results.csv`, `sensitivity.csv`, `hit\_rate.png`, `amat.png`, `block\_diagram.png`|

## Cara menjalankan (Python 3.9+, grafik butuh `matplotlib` dan `numpy`)

```bash
python generate\_workloads.py     # membuat workloads/\*.txt
python -m unittest discover -s tests -v
python run\_experiments.py        # menghasilkan results/
```

## Asumsi dan batas model

* Alamat byte; kapasitas 8 blok x 4 byte = 32 byte, sama untuk semua desain.
* Hanya akses baca; tidak ada write policy dan tidak ada data, hanya tag.
* **AMAT** = hit time + miss rate x miss penalty. Satuannya *siklus model*, bukan waktu fisik,
dan tidak divalidasi pada perangkat keras nyata.
* Biaya relatif desain = jumlah pembanding tag per akses (1 untuk DM, 2 untuk 2-way).
* Hit time 2-way yang sama dengan DM (1,0) adalah asumsi optimistis; `sensitivity.csv` menguji hit time 1,1 sampai 1,5.

## Format trace

Satu alamat desimal per baris. Tambah workload dengan menaruh berkas `.txt` di `workloads/` dan menambah namanya di `config.json`.

## Dokumentasi penggunaan AI generatif

Kerangka kode, workload, dan draf dokumen dibuat dengan bantuan Claude (Anthropic). Semua angka pada laporan
berasal dari menjalankan `run\_experiments.py`. Kelompok wajib menjalankan ulang, memverifikasi, dan memahami kode.



\## Anggota dan peran

| Nama | NPM | Peran |

|---|---|---|

| \[Nama] | \[NPM] | Architecture Designer |

| \[Nama] | \[NPM] | Simulation Engineer |

| \[Nama] | \[NPM] | Performance Analyst |



\## Dokumen

Laporan, slide, dan lampiran (proposal, logbook, refleksi) ada di folder `docs/`.

Output uji fungsional ada di `results/test\_output.txt`.

