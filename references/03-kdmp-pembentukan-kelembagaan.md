# 03. KDMP: Pembentukan dan Kelembagaan

## Daftar isi
1. Status program per Desember 2026
2. Tiga jalur pembentukan
3. Musdesus/Muskelsus langkah demi langkah
4. Keanggotaan KDKMP
5. Penamaan dan identitas
6. Dari akta sampai siap operasional
7. Koperasi yang sudah berbadan hukum tetapi "tidur"
8. Perubahan anggaran dasar KDKMP
9. Daftar periksa kelembagaan

---

## 1. Status program per Desember 2026

- Badan hukum: 83.381 koperasi per 19 Juli 2026, 80.977 sudah punya akun
  SIMKOPDES [N siaran pers Kemenko Pangan No.264/2026]. Per 1 November 2026:
  83.363 berbadan hukum, 2,52 juta anggota terverifikasi, 29.521 gerai rampung
  [M].
- Gerai: 28.645 gerai selesai 100% per 20 Oktober 2026 (Dashboard SIMKOPDES);
  Kemenkop menyebut lebih dari 30.000 gerai selesai per 7 Desember 2026 [M].
- Operasional: Dashboard penjualan SIMKOPDES per 7 Desember 2026 mencatat
  8.077 KDKMP beroperasi dengan transaksi tercatat [M]. Angka "beroperasi"
  berbeda-beda menurut definisi; sebut sumber dan tanggalnya.
- Fase program sudah bergeser dari **pembentukan** (2025) ke **pembangunan fisik**
  (akhir 2025 sampai 2026) lalu **operasionalisasi** (sejak Perpres 82/2026 dan
  penempatan manajer, Oktober 2026).

Artinya, pertanyaan pengguna kini lebih banyak soal: menjalankan gerai,
pembukuan, serah terima gerai, hubungan dengan manajer, pasokan Agrinas,
angsuran, dan RAT pertama. Pembentukan baru masih relevan untuk desa yang
belum punya, pemekaran desa, atau revitalisasi.

## 2. Tiga jalur pembentukan (Juklak Menkop 1/2025) [M]

| Jalur | Kapan dipakai | Inti prosedur |
|---|---|---|
| **Pendirian baru** | Desa belum punya koperasi layak | Musdesus pendirian, akta pendirian baru |
| **Pengembangan** | Ada koperasi sehat berbadan hukum di desa | RA koperasi lama memutuskan menjadi KDMP, akta perubahan AD (nama, wilayah, usaha, modal) |
| **Revitalisasi/penggabungan** | Ada koperasi tidak aktif atau beberapa koperasi kecil | Identifikasi dan verifikasi oleh Dinas, RA/RALB, penggabungan atau penghidupan kembali, akta perubahan |

Prinsip memilih: modal sosial yang sudah ada lebih berharga daripada akta baru.
Namun koperasi lama yang bermasalah (gagal bayar simpanan, sengketa) jangan
dijadikan KDMP sebelum masalahnya tuntas, karena kewajiban lama ikut terbawa.

## 3. Musdesus/Muskelsus langkah demi langkah

1. **Sosialisasi** oleh pemerintah desa/kelurahan, pendamping, Dinas.
2. **SK Kepala Desa tentang Panitia Musdesus** (templat:
   assets/templat-legal/01-SK-Panitia-Musdesus.md). Untuk kelurahan, keputusan
   lurah/camat sesuai arahan pemda.
3. **Pra-Musdesus**: pemetaan masalah dan potensi desa (templat:
   assets/templat-operasional/Pemetaan-Potensi-Desa.md), daftar calon anggota,
   rancangan AD, usulan calon pengurus/pengawas.
4. **Pelaksanaan Musdesus**: dihadiri BPD, pemerintah desa, tokoh masyarakat,
   perwakilan kelompok (tani, nelayan, perempuan, pemuda), calon anggota.
5. **Keputusan minimum** yang dicatat:
   1. Kesepakatan membentuk KDMP dan jalur (baru/pengembangan/revitalisasi).
   2. Nama koperasi.
   3. Alamat kedudukan.
   4. Bentuk (primer) dan wilayah keanggotaan.
   5. Jangka waktu berdiri.
   6. Bidang usaha (gerai sesuai Permenkop 2/2025 Pasal 4 dan potensi lokal).
   7. Simpanan pokok dan simpanan wajib.
   8. Susunan pengurus dan pengawas serta masa jabatan.
   9. Pengesahan AD.
   10. Kuasa kepada pengurus untuk mengurus akta.
6. **Berita acara Musdesus** ditandatangani pimpinan rapat, notulis, perwakilan
   peserta, kepala desa, ketua BPD (templat 02).
7. **Penyerahan berkas ke NPAK** dan unggah ke AHU.

Catatan tata kelola: Musdesus adalah forum musyawarah desa, tetapi **keputusan
yang mengikat koperasi** (AD, pengurus) adalah keputusan para pendiri/anggota.
Kepala desa memfasilitasi dan menjadi penasihat/pembina, bukan pemilik.
Perangkat desa aktif sebaiknya tidak menjadi pengurus untuk menghindari konflik
kepentingan, kecuali AD/aturan teknis yang berlaku mengatur lain. [P]

## 4. Keanggotaan KDKMP

- **Syarat dasar**: warga yang bertempat tinggal di desa/kelurahan yang sama,
  dibuktikan KTP atau keterangan domisili (Perpres 82/2026 Pasal 1) [N].
- Anggota orang seorang, cakap hukum, bersedia membayar simpanan pokok dan
  wajib, menyetujui AD/ART.
- **Verifikasi anggota** di SIMKOPDES/KDMP Mobile (Permenkop 2/2025 Pasal 32:
  pengurus, pengawas, dan anggota memperbarui data keanggotaan secara berkala)
  [N].
- **Kelompok** (poktan, gapoktan, nelayan) dapat dirangkul: anggotanya masuk
  sebagai anggota perorangan, kelompoknya menjadi mitra usaha.
- **Calon anggota** boleh diatur di AD untuk masa percobaan.
- **Anggota keluar**: simpanan pokok dan wajib dikembalikan sesuai AD/ART,
  dengan memperhitungkan kewajiban dan bagian kerugian bila ada (jurnal jenis
  `keluar_anggota` di generator).

## 5. Penamaan dan identitas

Format yang dipakai: "Koperasi Desa Merah Putih [Nama Desa]" atau "Koperasi
Kelurahan Merah Putih [Nama Kelurahan]". Bila nama desa sama di kabupaten lain,
AHU dapat meminta tambahan (misalnya nama kecamatan). Logo dan atribut mengikuti
panduan identitas program dari Kementerian Koperasi; jangan membuat logo
tiruan lembaga negara.

## 6. Dari akta sampai siap operasional

Urutan kerja yang disarankan setelah SK badan hukum:
1. NPWP badan dan aktivasi Coretax.
2. Rekening bank (umumnya Himbara karena skema pembiayaan dan penyaluran).
3. NIB di OSS dengan KBLI 2025 sesuai gerai (references/13).
4. Akun SIMKOPDES: profil, legalitas, pengurus, anggota, rencana usaha.
   Tanpa profil lengkap, fasilitasi kemitraan dan pembiayaan tidak bisa
   diproses (Permenkop 2/2025 Pasal 9 dan 25) [N].
5. Data lahan gerai (status tanah desa/BMD/hibah) untuk pembangunan Agrinas
   (references/04 bagian lahan).
6. Rapat pengurus: SOP awal, pembagian tugas, pembukuan.
7. Rencana pengembangan usaha per unit, disetujui pengurus dan pengawas lalu
   disahkan RA, diunggah ke SIMKOPDES (Permenkop 2/2025 Pasal 7) [N].
8. Serah terima gerai dan kelengkapan dari Agrinas (berita acara; catat
   aset sesuai references/09).
9. Penempatan manajer (SK/SPK dari program) dan pegawai gerai.
10. Pembukaan gerai, pencatatan transaksi harian, laporan triwulanan.

## 7. Koperasi berbadan hukum tetapi "tidur"

Gejala: akta ada, anggota tidak membayar simpanan, pengurus tidak rapat, gerai
belum ada atau tidak buka. Langkah pemulihan:
1. Audit legalitas dan keanggotaan (siapa yang benar-benar anggota).
2. RA atau RALB untuk mengukuhkan/mengganti pengurus dan menyusun rencana kerja.
3. Mulai dari satu unit dengan perputaran cepat dan kebutuhan nyata (sembako,
   LPG, pupuk), bukan semua gerai sekaligus.
4. Pembukuan sejak hari pertama, laporan bulanan ditempel di gerai.
5. Pendidikan anggota singkat: hak, kewajiban, SHU, cara menjadi pelanggan
   koperasi sendiri.

## 8. Perubahan AD KDKMP

Diperlukan saat: menambah unit usaha dan KBLI, penyesuaian dengan Perpres
82/2026, perubahan nama/wilayah setelah pemekaran, perubahan simpanan, menjadi
syariah. Prosedur: RA/RALB sesuai kuorum AD, berita acara, akta perubahan oleh
NPAK, persetujuan atau pemberitahuan melalui AHU (perubahan tertentu butuh
persetujuan, lainnya cukup pemberitahuan), perbarui NIB dan SIMKOPDES. Templat
berita acara perubahan: assets/templat-legal/05-Berita-Acara-RALB-Perubahan-AD.md.

## 9. Daftar periksa kelembagaan

- [ ] SK pengesahan badan hukum dan akta tersimpan
- [ ] AD dan ART tersedia dan dipahami pengurus
- [ ] Buku daftar anggota dan buku daftar pengurus/pengawas (UU 25/1992 Pasal 30)
- [ ] NPWP, NIB dengan KBLI 2025, rekening bank
- [ ] Akun SIMKOPDES lengkap, anggota terverifikasi
- [ ] Rencana pengembangan usaha disahkan RA
- [ ] SOP gerai dan pembukuan berjalan
- [ ] Jadwal RA tahunan (paling lambat 30 Juni untuk tahun buku kalender)
- [ ] Laporan triwulanan ke bupati/wali kota via SIMKOPDES
