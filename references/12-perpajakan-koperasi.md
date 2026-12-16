# 12. Perpajakan Koperasi (posisi Desember 2026)

Ringkasan praktis. Untuk perhitungan rinci, SPT, Coretax, rekonsiliasi fiskal,
dan kasus khusus, gunakan skill **coretax-cdci**. Pajak berubah cepat; selalu
cek pajak.go.id atau JDIH Kemenkeu sebelum menyimpulkan.

## Daftar isi
1. Kewajiban dasar
2. PPh atas penghasilan koperasi: final 0,5% atau normal
3. Pemotongan dan pemungutan (withholding)
4. PPN
5. PPh atas SHU dan jasa simpanan anggota
6. Kalender kepatuhan
7. Contoh perhitungan

---

## 1. Kewajiban dasar

- NPWP badan atas nama koperasi; akun Coretax; pengurus sebagai penanggung
  jawab (PIC).
- Pembukuan (koperasi badan wajib pembukuan; skema final 0,5% tetap membutuhkan
  catatan peredaran bruto bulanan).
- SPT Tahunan PPh Badan setiap tahun, paling lambat akhir bulan keempat setelah
  tahun pajak berakhir (30 April untuk tahun kalender). [P]

## 2. PPh atas penghasilan

**Skema final 0,5% (PP 55/2022 s.t.d.d. PP 20/2026)** [M, dikonfirmasi beberapa
sumber]:
- PP 20/2026 berlaku 22 April 2026; fasilitas hanya untuk WP orang pribadi,
  PT perorangan yang didirikan satu orang, dan **koperasi**.
- Syarat peredaran bruto tidak melebihi Rp4,8 miliar setahun.
- Koperasi hanya boleh memakai paling lama **4 tahun pajak sejak terdaftar**
  (Pasal 57 ayat (2)).
- Peralihan: koperasi yang terdaftar sebelum PP 20/2026 dan masa fasilitasnya
  berakhir antara 2024 sampai 2029 diberitakan masih dapat memanfaatkan sampai
  tahun pajak 2029 [M, cek Pasal II PP 20/2026].
- Tarif 0,5% dari peredaran bruto, disetor bulanan (paling lambat tanggal 15
  bulan berikutnya) [P].
- Untuk KDKMP yang baru terdaftar 2025: fasilitas sampai tahun pajak 2028.

**Skema normal (Pasal 17 ayat (1) huruf b dan Pasal 31E UU PPh)**:
- Tarif 22% atas penghasilan kena pajak (SHU fiskal).
- Fasilitas Pasal 31E: peredaran bruto sampai Rp50 miliar mendapat pengurangan
  tarif 50% atas bagian penghasilan dari peredaran bruto sampai Rp4,8 miliar;
  peredaran bruto sampai Rp4,8 miliar praktis seluruh PKP mendapat tarif efektif
  11%.
- Kredit pajak: PPh 22, 23 yang dipotong pihak lain, angsuran PPh 25.
- Rekonsiliasi fiskal: beban yang tidak dapat dikurangkan (misalnya
  pembentukan cadangan di luar ketentuan, sumbangan tertentu, natura tertentu),
  penghasilan yang sudah final (bunga deposito, jasa giro) dikeluarkan.

**Memilih**: skema final sederhana dan murah bila margin cukup; bila koperasi
merugi, skema final tetap memungut 0,5% omzet sedangkan skema normal nihil.
Koperasi dapat memilih skema normal dengan menyampaikan pemberitahuan sesuai
ketentuan. Hitung keduanya dengan generator (`pajak.skema`).

**Pengecualian objek yang sering ditanyakan**:
- Simpanan pokok/wajib bukan penghasilan koperasi (setoran modal).
- Hibah dari pemerintah: perlakuan pajak bergantung jenis dan pemberi; cek
  ketentuan objek pajak (Pasal 4 ayat (3) UU PPh) sebelum memutuskan.

## 3. Pemotongan dan pemungutan

| Pajak | Kapan koperasi memotong/menyetor | Catatan |
|---|---|---|
| PPh 21 | Membayar gaji karyawan, honor pengurus/pengawas, narasumber | Skema TER bulanan (PMK 168/2023); gaji manajer yang dibayar pemerintah dipotong oleh pembayarnya |
| PPh 23 | Membayar jasa (sewa kendaraan, jasa teknik, konsultan) kepada badan | Tarif 2% jasa, 15% bunga/royalti |
| PPh 4 ayat (2) | Sewa tanah/bangunan (10%), jasa konstruksi | Final |
| PPh 22 | Dipungut pihak lain atas pembelian tertentu, termasuk marketplace (PMK 37/2025) | Kredit pajak bila skema normal |

## 4. PPN

- Wajib dikukuhkan PKP bila peredaran bruto penyerahan kena pajak melebihi
  Rp4,8 miliar setahun; di bawahnya boleh memilih menjadi PKP. [P]
- Banyak barang kebutuhan pokok (beras, gabah, jagung, sagu, kedelai, garam,
  daging, telur, susu segar, buah, sayur, gula konsumsi) mendapat fasilitas
  PPN dibebaskan. Pupuk bersubsidi dan LPG 3 kg punya ketentuan PPN tersendiri.
  Obat dan jasa kesehatan medis: jasa pelayanan kesehatan medis bebas PPN.
  Cek PP 49/2022 dan aturan terkait sebelum menetapkan.
- Tarif umum PPN 12% dengan DPP nilai lain 11/12 untuk barang non-mewah (sejak
  2025). [P]

## 5. SHU dan jasa simpanan anggota

- **SHU dibagikan kepada anggota orang pribadi** diperlakukan seperti dividen.
  Sejak UU HPP, dividen dalam negeri untuk WP OP dikecualikan dari objek PPh bila
  diinvestasikan di Indonesia dalam jangka waktu tertentu; bila tidak, PPh final
  10% (PP 9/2021 dan aturan pelaksana). Dalam praktik koperasi kecil, cek skema
  pelaporan anggota di Coretax. [P, cek coretax-cdci]
- **Bunga/jasa simpanan anggota** dikenai PPh final 10% bila melebihi Rp240.000
  per bulan per anggota (PP 15/2009). [P]
- Dana pengurus, pengawas, karyawan dari SHU adalah imbalan yang dapat menjadi
  objek PPh 21.

## 6. Kalender kepatuhan

| Tenggat | Kewajiban |
|---|---|
| Tanggal 15 bulan berikutnya | Setor PPh final 0,5%, PPh 21, 23, 4(2) |
| Tanggal 20 bulan berikutnya | Lapor SPT Masa PPh unifikasi/PPh 21 [P, cek ketentuan Coretax] |
| Akhir bulan berikutnya | SPT Masa PPN (bila PKP) |
| 30 April | SPT Tahunan PPh Badan |
| Saat RAT | Pastikan pajak atas SHU/dana-dana telah diperhitungkan |

## 7. Contoh perhitungan

Peredaran bruto usaha 2026 Rp292,16 juta (contoh generator).
- Skema final: 0,5% × Rp292,16 juta = **Rp1,46 juta**.
- Skema normal: SHU sebelum pajak Rp6,5 juta (anggap koreksi fiskal nol) →
  PKP Rp6,5 juta × 22% × 50% = **Rp715 ribu**.
Kesimpulan untuk contoh ini: skema normal lebih murah karena margin tipis, tetapi
membutuhkan pembukuan rapi dan rekonsiliasi fiskal. Sampaikan perbandingan ini
kepada pengurus, keputusan tetap pada mereka setelah konsultasi pajak.
