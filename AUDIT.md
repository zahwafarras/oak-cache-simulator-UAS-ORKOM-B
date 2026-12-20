# Audit terhadap panduan dosen
Sumber: Panduan Project Akhir Organisasi dan Arsitektur Komputer (5 halaman); proposal; Laporan_OAK_Cache (1).docx; ZIP repository main yang diunduh 20 Des 2026. Commit yang terlihat: 0e824127c253f2207ce7024a8f73d724b47de401 (ZIP tidak menyertakan .git). Revisi teknis dipublikasikan pada branch revisi-project-uas untuk ditinjau sebelum merge.

| Ketentuan | Bukti setelah revisi | Status |
|---|---|---|
| Tiga anggota / satu subsistem / simulator Python | laporan dan proposal / cache_sim.py | sesuai |
| Workload, asumsi, I/O, diagram, biaya | laporan dan diagram | sesuai |
| Alternatif berbeda arsitektur | DM, 2-way; 4-way dan 2-way XOR | sesuai teknis, kelompok wajib memahami |
| Subsistem fungsional | simulator menerima trace; coba.py | terverifikasi |
| Kode/trace/config/README/versi | ZIP awal disimpan sebagai arsip versi; GitHub historis 20 commit | sesuai; perubahan berada di branch revisi |
| ≥6 skenario termasuk batas | 21 metode, 11 awal + 10 baru (satu model pembanding 160k akses) | terverifikasi |
| ≥3 workload sama | 5 awal + 1 kasus batas, semua desain cold start | terverifikasi |
| Dua reviewer | nama dan masukan dari laporan asli | tercatat, tidak menghubungi ulang |
| Revisi berbukti | CSV perbandingan 2-way vs 4-way/XOR, sensitivitas | terverifikasi lokal |
| ≥2 metrik dan trade-off | hit rate, AMAT, komparator, metadata | terverifikasi model |
| Proposal 1 halaman | proposal awal dipertahankan | sesuai |
| Laporan 5–8 halaman | laporan baru, terpisah dari lampiran | sesuai setelah cek halaman |
| Logbook/refleksi/peer assessment | lampiran asli, belum lengkap | WAJIB anggota isi sendiri |
| Maks. 8 slide | slide asli 7, belum sinkron dengan hasil baru | WAJIB perbarui |
| AI dan lisensi | README, laporan; lisensi dependency diperiksa | lisensi repo belum dipilih |
 
## Perubahan nyata
- Hasil awal 15 baris CSV dan sensitivitas awal 25 baris cocok isinya dengan ZIP. Demo coba.py menunjukkan DM semua miss, 2-way M M H H.
- Test awal 23 metode lulus, 11 duplikat antara dua file; test revisi lama tersedia dalam riwayat Git dan arsip lokal. Test akhir 21 metode lulus, 160.000 akses cocok dengan model pembanding berbasis nomor blok, 16 konfigurasi × 10.000 akses.
- Konfigurasi awal tidak diubah. Konfigurasi revisi lama tidak kompatibel dan mencampur beberapa variabel; tersedia dalam riwayat Git dan arsip lokal, diganti dengan file revisi terkontrol. Tambah mode pemetaan XOR-fold opsional (default modulo).
- Koreksi minor direktori output dan DM hit time untuk sensitivitas di skrip awal. Eksperimen baseline tetap identik. Runner baru menulis hasil revisi terpisah.
- 30 kombinasi desain/workload, 25 random seed/design, 72 sensitivitas. Tidak mengarang angka.
- Word ditulis ulang berdasarkan isi laporan awal dan bukti terbaru. Catatan individu tetap berdasarkan sumber, bukan dibuat seolah-olah dikerjakan anggota.
- Tidak melakukan pengujian hardware atau mengukur gate count. Kode tetap model sederhana; validasi cakupan terbatas pada skenario yang diuji. Perlu konfirmasi dosen apakah penerapan XOR-fold yang dibantu AI cukup untuk kontribusi orisinal C6.

## Persiapan demo (5 menit)
1. Tunjukkan cache_sim.py, config.json dan revisi_config.json. Jelaskan kenapa ukuran tetap 32 byte.
2. Jalankan perintah unittest dan python coba.py. Jelaskan M/H.
3. Jalankan python run_revision.py dan buka results/revision/results.csv.
4. Bandingkan loop3 sebelum/sesudah; tunjukkan XOR juga gagal pada xor_collision.
5. Jelaskan biaya komparator, logika XOR dan simulasi bukan hardware.
   Setiap anggota wajib menjalankan ulang dan mencatat hasilnya sendiri di logbook.
