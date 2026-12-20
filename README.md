# Simulator cache — Direct-mapped vs 2-way set associative (LRU/FIFO)
Project Akhir Organisasi dan Arsitektur Komputer, Informatika, Universitas Bengkulu.
Nikeisha Perlita Salsabila CST. (G1A025010), Ignes Puspa Lestari (G1A025018), Zahwa Farras Azzahra (G1A025026).

Repository awal: https://github.com/zahwafarras/oak-cache-simulator-UAS-ORKOM-B
Revisi berdasarkan main (commit 0e82412), digabungkan ke branch main melalui pull request #1. Baseline 32 byte dipertahankan, dengan tambahan eksperimen 4-way dan 2-way XOR-fold.

## Menjalankan di Windows (atau Linux/macOS)
Buka folder project di VS Code, pilih Terminal > New Terminal.
```sh
python -m pip install -r requirements.txt
python generate_workloads.py
python -m unittest discover -s tests -v
python run_experiments.py
python run_revision.py
python coba.py
```
Jika Windows tidak mengenali python, ganti dengan py. Python 3.9+; audit dilakukan di Python 3.12.16, matplotlib 3.10.8, NumPy 2.3.5. Versi dependency yang terpasang boleh berbeda; catat bila hasil berbeda. Semua skrip dijalankan dari root project.

## Alur program
Alamat byte → tentukan blok dan offset → hitung indeks set → cek tag → hit (LRU memperbarui urutan; FIFO tidak) atau miss → isi baris, jika penuh buang korban → statistik.
Cache kosong untuk setiap desain dan trace. Model tag/status saja, read-only. Tidak ada data aktual, write policy, CPU, hierarki multi-level, prefetch atau pengukuran hardware.

## Konfigurasi dan eksperimen
- config.json: baseline, jumlah blok 8, ukuran blok 4 byte, miss penalty 10, hit time DM/2WAY 1.0, daftar desain DM/2WAY_LRU/2WAY_FIFO. Ubah nilai yang sudah ada, bukan menambah field asing. Grafik baseline khusus tiga desain tersebut.
- revisi_config.json: konfigurasi terpisah dengan struktur num_blocks, block_size, miss_penalty, hit_time (angka tunggal), workloads, designs, random_seeds, sensitivity_hit_times. Empat parameter ukuran/latensi dijaga sama. 4WAY_LRU hanya mengubah ways; 2WAY_XOR hanya mengubah indexing menjadi xor_fold. Jangan mengganti config.json dengan file ini.
- Tambah workload desimal satu alamat per baris di workloads/ dan tambahkan nama tanpa .txt pada workloads di konfigurasi yang sesuai. Pola xor_collision dihasilkan oleh run_revision.py.
- Untuk membandingkan revisi, gunakan konfigurasi bawaan; mengubah ukuran blok/kapasitas bisa mengubah pola konflik sehingga kesimpulan awal perlu diuji ulang. Parameter pangkat dua, ways ≤ num_blocks. Sensitivitas revisi memakai 2WAY_LRU sebagai acuan, lima seed pada random (42–46).
- Hasil awal ada di results/results.csv dan sensitivity.csv. Hasil baru di results/revision/results.csv, random_multiseed.csv, random_summary.csv, sensitivity.csv, hit_rate.png dan amat.png serta trace random per seed. results/test_output.txt adalah log 21 tes sesudah revisi; test_output_awal.txt berisi 23 metode awal (11 duplikat; 12 skenario unik). Model referensi memeriksa 160.000 akses.

## Kontribusi desain yang diusulkan
Masalah loop3: alamat 0/32/64 semua ke set 0 pada 2-way modulo; hanya dua tempat.
4-way menampung tiga blok tetapi memakai empat pembanding tag. Alternatif 2-way XOR-fold menyebarkan blok menjadi set 0,2,1 tanpa menambah kapasitas atau jumlah pembanding.
Rumus: block=addr//block_size; (tag,raw_index)=divmod(block,num_sets); index=raw_index XOR fold(tag). Fold melakukan XOR semua kelompok bit tag yang selebar bit indeks. Tag tetap sama; indeks awal dapat dipulihkan dengan XOR yang sama. Bukan penemuan XOR baru: kontribusi tingkat project adalah penerapan dan evaluasi pemetaan ini dengan batas dua komparator, usulan dibantu AI dan harus dipahami serta disetujui kelompok.
Kelemahan: xor_collision (0/20/40 berulang) semua ke set 0 pada XOR, sehingga 0% hit. Ini sengaja diuji sebagai kasus batas.
AMAT = hit time + miss rate × miss penalty (siklus model, bukan nanodetik). Angka hit time sama bersifat optimistis. XOR perlu logika tambahan dan mungkin menaikkan hit time; 4-way juga menambah tag bits dan metadata. Jumlah pembanding adalah proksi biaya, bukan luas/energi fisik.

## Hasil utama (aktual)
loop3: 2-way LRU 0% / 11 siklus; 4-way LRU dan 2-way XOR 99,5% / 1,05 siklus. Pada XOR collision, 2-way LRU 99,5% / 1,05 dan XOR 0% / 11. Random lima seed: tidak ada pemenang universal; baca rata-rata dan SD sampel di CSV. Rekomendasi XOR hanya bagi workload konflik seperti loop3 ketika komparator terbatas dan distribusi indeks sudah diprofilkan.
 
## Audit, AI dan lisensi
Kode awal, catatan kontribusi, dan proposal berasal dari kelompok; README awal menyebut Claude. ChatGPT membantu audit, rancangan alternatif, implementasi pengujian, eksperimen dan revisi laporan 20 Desember 2026. Angka dihasilkan dari kode nyata; kelompok belum diklaim menjalankan ulang revisi. Catat verifikasi mandiri dan kontribusi aktual sebelum mengumpulkan. Refleksi yang dibantu AI harus diperiksa dan disesuaikan masing-masing anggota; skor sejawat berasal dari isian kelompok dan perlu konfirmasi penilai.
Dependensi NumPy berlisensi BSD-3-Clause (distribusi dapat menyertakan komponen dengan lisensi lain); Matplotlib memakai lisensi Matplotlib berbasis PSF. Tidak ada kode paket yang dibundel. Lihat metadata lisensi paket pada instalasi; repositori awal tidak memiliki LICENSE, sehingga kelompok harus menyepakati lisensi bila akan menerbitkan penggunaan ulang. Tidak menetapkan lisensi atas nama kelompok.
Laporan terbaru: [Laporan Projek Akhir OAK.docx](docs/Laporan%20Projek%20Akhir%20OAK.docx), menggunakan file Word terbaru yang diberikan kelompok, termasuk lampiran logbook, refleksi dan peer assessment. Versi sebelumnya tetap tersedia di riwayat Git. [Proposal Projek Akhir OAK.docx](docs/Proposal%20Projek%20Akhir%20OAK.docx) adalah proposal awal satu halaman. [Presentasi_Project_OAK.pptx](docs/Presentasi_Project_OAK.pptx) memuat 7 slide sesuai revisi. [Diagram revisi](results/block_diagram_revision.png) menjelaskan alur pemetaan modulo dan XOR-fold. Logbook, refleksi dan penilaian sejawat berada pada lampiran laporan; isian individu serta bukti reviewer perlu dikonfirmasi sendiri.

## Demo dan verifikasi mandiri
- 5 menit paparan (7 slide), 5 menit demo, 5 menit tanya jawab individu.
- Jalankan unit test, coba.py, dan run_revision.py. Buka results/revision/results.csv, bandingkan loop3 serta xor_collision.
- Jelaskan mengapa XOR menempatkan blok 0, 8, dan 16 di set 0, 2, dan 1, serta biaya tambahan logika.
- Cek hasil setiap anggota secara mandiri, simpan bukti kegiatan dan konfirmasi catatan dua reviewer.
