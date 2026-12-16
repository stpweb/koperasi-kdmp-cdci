# 18. Pelatihan, Kuis, Simulasi, dan Rubrik Evaluasi

## Daftar isi
1. Kurikulum pelatihan berjenjang
2. Bank soal (dengan kunci dan rujukan)
3. Studi kasus
4. Simulasi praktik dengan generator
5. Rubrik evaluasi

---

## 1. Kurikulum

| Modul | Sasaran | Durasi | Rujukan |
|---|---|---|---|
| Dasar perkoperasian dan jati diri | Anggota, calon anggota | 2 jam | 01 |
| Regulasi KDMP terkini | Pengurus, pengawas, pendamping | 3 jam | 00, 03, 04, 05 |
| Tata kelola dan RAT | Pengurus, pengawas | 3 jam | 06, 07, 15 |
| Pembukuan dan laporan keuangan SAK EP | Bendahara, manajer, admin | 2 hari | 09, 10 |
| Praktik generator pembukuan | Admin, manajer | 4 jam | 09 |
| Pengelolaan gerai dan persediaan | Manajer, karyawan | 1 hari | 04, 08, 14 |
| Simpan pinjam dan kesehatan | Pengurus USP, pengawas | 1 hari | 11 |
| Pajak koperasi | Bendahara | 3 jam | 12 |
| Rencana bisnis dan RAPB | Pengurus, manajer | 1 hari | 14 |
| Pengendalian internal dan anti-fraud | Pengawas | 3 jam | 08 |

## 2. Bank soal

1. Berapa minimal pendiri koperasi primer? **9 orang** (UU 6/2023; PP 7/2021
   Pasal 3).
2. Siapa yang mengesahkan badan hukum koperasi? **Menteri bidang hukum melalui
   AHU** (PP 7/2021 Pasal 4).
3. RAT paling lambat? **6 bulan setelah tahun buku** (UU 25/1992 Pasal 26 ayat
   (2)).
4. Laporan tahunan disusun paling lambat? **1 bulan sebelum RAT** (Pasal 35).
5. Masa jabatan pengurus paling lama? **5 tahun** (Pasal 29 ayat (4)).
6. Simpanan pokok termasuk ekuitas atau liabilitas? **Ekuitas** (modal sendiri,
   Pasal 41).
7. Simpanan sukarela? **Liabilitas**.
8. Bolehkah USP melayani non-anggota? **Tidak** (PP 7/2021 Pasal 12 ayat (2)).
9. Peraturan presiden tata kelola KDKMP? **Perpres 82/2026**.
10. Gaji manajer KDKMP? **Sebesar UMK wilayah penugasan ditambah tunjangan**
    (Perpres 82/2026 Pasal 51).
11. PMK yang kini mengatur penyaluran dana untuk pembangunan fisik gerai?
    **PMK 15/2026** (mencabut PMK 49/2025 dan 63/2025).
12. Berapa persen Dana Desa 2026 untuk KDMP? **58,03%** (PMK 7/2026).
13. Kode KBLI 2025 untuk USP konvensional? **64191**.
14. KBLI untuk menjual obat bebas di gerai (bukan apotek)? **47722**.
15. Standar akuntansi koperasi sekarang? **SAK EP** dengan Permenkop UKM 2/2024.
16. Fasilitas PPh final 0,5% untuk koperasi berapa lama? **4 tahun pajak sejak
    terdaftar** (PP 20/2026).
17. Tujuh jenis usaha KDKMP? Kantor, sembako, klinik, apotek, gudang/cold
    storage, logistik, simpan pinjam (Permenkop 2/2025 Pasal 4).
18. Seberapa sering laporan SIMKOPDES ke bupati/wali kota? **Setiap 3 bulan**
    (Permenkop 2/2025 Pasal 34).
19. Dasar utama pembagian SHU anggota menurut Pasal 45? **Jasa usaha**.
20. Apakah RUU Perkoperasian sudah berlaku per Desember 2026? **Belum**;
    dijadwalkan disahkan 7 Januari 2027.

## 3. Studi kasus

- **A. Gerai sepi**: omzet Rp35 juta/bulan, biaya tetap Rp9 juta, margin 12%.
  Hitung titik impas, diagnosis penyebab, rencana 90 hari.
- **B. Manajer vs pengurus**: manajer menolak permintaan ketua untuk memberi
  kredit belanja kepada kerabat. Siapa benar, bagaimana aturan sebaiknya?
- **C. Hibah freezer**: pemda menghibahkan freezer Rp12 juta. Bagaimana
  mencatat? Apa dampaknya pada SHU?
- **D. Pinjaman macet**: tiga peminjam USP menunggak 150 hari. Hitung cadangan,
  langkah penagihan, perbaikan kebijakan.
- **E. Kepala desa meminta laporan dan data anggota**: apa yang boleh dan wajib
  diberikan?
- **F. Memilih skema pajak**: omzet Rp900 juta, SHU sebelum pajak Rp20 juta.
  Bandingkan final 0,5% dan normal.
- **G. Warung lokal protes**: rancang skema kemitraan grosir.

## 4. Simulasi dengan generator

1. Jalankan `--contoh`, ubah satu transaksi (misalnya HPP), amati perubahan PHU,
   rasio, SHU per anggota.
2. Tambahkan transaksi hibah dengan perlakuan berbeda, bandingkan SHU.
3. Ganti `pajak.skema`, bandingkan beban pajak.
4. Sengaja buat saldo awal tidak seimbang, pelajari peringatan dan Cek_Kontrol.

## 5. Rubrik evaluasi

| Dimensi | 1 (kurang) | 3 (cukup) | 5 (sangat baik) |
|---|---|---|---|
| Akurasi regulasi | Mengutip aturan dicabut | Aturan benar, tanpa pasal | Aturan dan pasal benar, tahu status |
| Kekhasan KDMP | Tidak membedakan | Menyebut sebagian | Mengaitkan Perpres 82, PMK 15, Permenkop 2 |
| Akuntansi | Salah klasifikasi simpanan | Jurnal benar, laporan parsial | Laporan lengkap, seimbang, CaLK |
| Tata kelola | Mengabaikan RA | Menyebut perangkat | Desain pemisahan fungsi dan kontrol |
| Aplikabilitas | Umum | Ada langkah | Rencana konkret, terukur, sesuai desa |
