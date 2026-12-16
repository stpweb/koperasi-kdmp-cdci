# 02. Pendirian Koperasi Umum (non-KDMP) Sampai Siap Beroperasi

Untuk koperasi apa pun di luar program KDMP: koperasi karyawan, koperasi
asosiasi (misalnya koperasi KADIN, APINDO), koperasi petani, koperasi pemuda,
koperasi syariah. Untuk KDMP gunakan references/03.

## Daftar isi
1. Syarat dasar
2. Alur pendirian sepuluh langkah
3. Rapat pembentukan: agenda dan keputusan wajib
4. Dokumen yang disiapkan untuk notaris (NPAK)
5. Pengesahan badan hukum dan pasca-pengesahan
6. Pilihan desain yang menentukan masa depan koperasi
7. Kesalahan umum

---

## 1. Syarat dasar [N kecuali disebut lain]

- **Pendiri** koperasi primer paling sedikit **9 orang** (UU 6/2023; PP 7/2021
  Pasal 3). Pendiri adalah WNI cakap hukum. Sekunder minimal 3 koperasi.
- **Akta pendirian memuat AD** (PP 7/2021 Pasal 5), dibuat oleh **Notaris
  Pembuat Akta Koperasi (NPAK)** yang terdaftar di Kementerian Koperasi. [P]
- **Rapat pembentukan** boleh daring dan/atau luring; hasilnya dituangkan
  dalam notulen/berita acara yang ditandatangani pimpinan rapat, boleh paraf
  atau tanda tangan basah atau elektronik (PP 7/2021 Pasal 6).
- **Badan hukum** lahir pada tanggal SK menteri bidang hukum tentang pengesahan
  (PP 7/2021 Pasal 4), lewat sistem AHU yang diakses notaris.
- **Nama** paling sedikit tiga kata (praktik AHU), belum dipakai koperasi lain,
  tidak bertentangan dengan ketertiban umum; koperasi syariah wajib memuat kata
  "Syariah". [P]

## 2. Alur pendirian

1. **Inisiasi dan pendidikan pra-koperasi**: pastikan calon anggota punya
   kebutuhan ekonomi yang sama (kesamaan kepentingan). Tanpa ini, koperasi akan
   mati setelah akta terbit.
2. **Studi kelayakan sederhana**: pasar, modal, SDM, risiko (references/14).
3. **Pemilihan KBLI** dan cek tingkat risiko OSS (references/13; skill
   kbli-2025).
4. **Penyusunan rancangan AD/ART** (references/06; templat di
   assets/templat-legal).
5. **Rapat pembentukan** (lihat bagian 3).
6. **Penyerahan dokumen ke NPAK**: notaris memesan nama dan mengunggah ke AHU.
7. **Penandatanganan akta** oleh kuasa pendiri di hadapan notaris.
8. **SK pengesahan badan hukum** terbit (AHU).
9. **Pasca-pengesahan**: NPWP badan, rekening bank atas nama koperasi, NIB di
   OSS, Nomor Induk Koperasi (NIK) di ODS/Kementerian Koperasi, izin sektoral
   bila KBLI berisiko menengah tinggi/tinggi.
10. **Operasional awal**: setoran simpanan pokok/wajib, buku daftar anggota,
    sistem pembukuan (scripts/generate_akuntansi.py), RA pertama, rencana kerja
    dan RAPB.

## 3. Rapat pembentukan

Agenda minimum yang harus diputuskan dan dicatat dalam berita acara:
1. Kesepakatan mendirikan koperasi dan nama koperasi.
2. Tempat kedudukan dan wilayah keanggotaan.
3. Bentuk (primer/sekunder), pola (tunggal/serba usaha), prinsip
   (konvensional/syariah).
4. Maksud, tujuan, dan bidang usaha beserta KBLI 2025.
5. Besaran simpanan pokok dan simpanan wajib.
6. Pengesahan AD (dan bila siap, ART).
7. Susunan pengurus dan pengawas pertama beserta masa jabatan (paling lama 5
   tahun, UU 25/1992 Pasal 29 ayat (4)).
8. Pemberian kuasa kepada pengurus untuk mengurus akta dan badan hukum.
9. Daftar hadir pendiri dengan NIK, alamat, tanda tangan.

## 4. Dokumen untuk NPAK [P, sesuaikan dengan permintaan notaris]

- Berita acara/notulen rapat pembentukan dan daftar hadir.
- Rancangan AD (dan ART).
- Fotokopi KTP para pendiri, NPWP pengurus.
- Surat kuasa pendiri.
- Bukti setoran modal awal (rekening atau pernyataan bendahara).
- Rencana kegiatan usaha minimal 3 tahun dan rencana anggaran (sering diminta).
- Surat keterangan domisili kantor.
- Pilihan tiga alternatif nama.

## 5. Pengesahan dan pasca-pengesahan

| Langkah | Instansi/sistem | Hasil |
|---|---|---|
| Pemesanan nama dan pengesahan | Notaris melalui AHU (Kementerian Hukum) | SK pengesahan badan hukum |
| Pendaftaran perpajakan | DJP (Coretax) | NPWP badan koperasi (NIK koperasi tidak sama dengan NIK penduduk) |
| Perizinan berusaha | OSS RBA | NIB, sertifikat standar/izin sesuai risiko |
| Pencatatan koperasi | Kementerian Koperasi (ODS/sistem data koperasi) | Nomor Induk Koperasi dan sertifikat NIK [P] |
| Rekening | Bank | Rekening atas nama koperasi, spesimen dua tanda tangan pengurus |

Simpan semua dokumen dalam satu **berkas legalitas** (map fisik dan folder
digital). Dinas dan bank akan selalu memintanya.

## 6. Pilihan desain yang menentukan masa depan

- **Besaran simpanan pokok**: cukup bermakna agar ada rasa memiliki, tidak
  terlalu tinggi sehingga menghalangi warga miskin (pertimbangkan cicilan).
- **Simpanan wajib**: menjadi sumber modal yang stabil; tetapkan nominal
  bulanan yang realistis dan sanksi administratif yang manusiawi.
- **Serba usaha dengan usaha inti**: hindari membuka terlalu banyak unit sejak
  awal.
- **Pemisahan pengurus dan manajer** sejak awal (references/07).
- **Kebijakan non-anggota**: boleh dilayani untuk usaha sektor riil (dicatat
  sebagai transaksi bisnis), dilarang untuk simpan pinjam (PP 7/2021 Pasal 12).
- **KBLI**: pilih yang benar-benar akan dijalankan; KBLI berisiko tinggi
  menambah kewajiban izin. Contoh pertimbangan untuk koperasi asosiasi: pilih
  KBLI risiko rendah dan menengah rendah agar cukup dengan NIB dan sertifikat
  standar pernyataan mandiri.

## 7. Kesalahan umum

- Pendiri tidak benar-benar ingin bertransaksi (koperasi papan nama).
- Nama ditolak AHU karena mirip; siapkan tiga alternatif.
- AD menyalin contoh tanpa menyesuaikan wilayah keanggotaan dan bidang usaha.
- KBLI 2020 dipakai di akta baru setelah KBLI 2025 berlaku.
- Pengurus merangkap pengawas, atau pengurus berasal dari keluarga inti yang
  sama tanpa pengaturan konflik kepentingan.
- Tidak melaporkan hasil RA ke Kementerian/Dinas secara elektronik (wajib
  menurut PP 7/2021 Pasal 8 ayat (2)).
