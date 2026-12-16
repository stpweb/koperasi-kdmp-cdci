# 10. Laporan Keuangan Koperasi dan Pembagian SHU

## Daftar isi
1. Paket laporan keuangan tahunan
2. Format dan isi tiap laporan
3. Catatan atas Laporan Keuangan (CaLK): kerangka
4. Konsep SHU menurut UU 25/1992 Pasal 45
5. Pola alokasi SHU dan cara menetapkannya
6. Menghitung SHU per anggota (jasa modal dan jasa usaha)
7. Membaca laporan keuangan untuk anggota awam
8. Analisis laporan untuk pengurus

---

## 1. Paket laporan

1. Laporan Posisi Keuangan (neraca) per 31 Desember.
2. Laporan Perhitungan Hasil Usaha (PHU) untuk satu tahun.
3. Laporan Perubahan Ekuitas.
4. Laporan Arus Kas.
5. Catatan atas Laporan Keuangan.
Tambahan khas koperasi: rincian simpanan anggota, rincian pinjaman anggota
dan kolektibilitas (USP), rencana pembagian SHU, kinerja per unit, dan informasi
partisipasi anggota.

Semuanya dihasilkan otomatis oleh scripts/generate_akuntansi.py.

## 2. Format tiap laporan

**Posisi keuangan**: aset lancar (kas, bank, piutang, pinjaman diberikan neto,
persediaan) → investasi → aset tetap neto → aset lain; liabilitas jangka pendek
(utang usaha, simpanan sukarela/berjangka, utang pajak, dana-dana SHU) →
jangka panjang (bank, LPDB); ekuitas (simpanan pokok, simpanan wajib, modal
penyertaan, hibah, cadangan, SHU belum dibagi, SHU tahun berjalan).

**PHU**: pendapatan usaha per gerai → HPP → hasil usaha kotor → beban usaha dan
keuangan → hasil usaha operasional → pendapatan dan beban lain → SHU sebelum
pajak → beban pajak → SHU tahun berjalan. Ungkapkan pendapatan dari anggota dan
non-anggota.

**Perubahan ekuitas**: saldo awal, penambahan, pengurangan, saldo akhir per
komponen.

**Arus kas** (metode langsung disarankan karena mudah dipahami anggota):
operasi, investasi, pendanaan; kas awal dan akhir.

## 3. Kerangka CaLK

1. Gambaran umum koperasi (pendirian, badan hukum, NIB, alamat, usaha, jumlah
   anggota, pengurus, pengawas, manajer, karyawan).
2. Ikhtisar kebijakan akuntansi: dasar penyusunan (SAK EP, Permenkop UKM
   2/2024), basis pengukuran, persediaan, aset tetap dan penyusutan, pinjaman
   dan cadangan kerugian, pengakuan pendapatan, hibah, pajak.
3. Penjelasan pos-pos (kas dan bank, piutang, pinjaman per kolektibilitas,
   persediaan per unit, aset tetap dan mutasinya, utang, simpanan, ekuitas,
   pendapatan per unit, beban).
4. Transaksi pihak berelasi (pengurus, pengawas, keluarga, BUMDes, pemerintah
   desa).
5. Komitmen dan kontinjensi (perjanjian Agrinas, pinjaman program, aset pinjam
   pakai, perkara).
6. Peristiwa setelah tanggal pelaporan.
7. Informasi dukungan program (gaji manajer dibayar pemerintah, subsidi bunga).

## 4. Konsep SHU (Pasal 45) [N]

- SHU = pendapatan koperasi satu tahun buku dikurangi biaya, penyusutan, dan
  kewajiban lain termasuk pajak (ayat (1)).
- SHU setelah dikurangi dana cadangan dibagikan kepada anggota sebanding jasa
  usaha masing-masing, serta untuk pendidikan perkoperasian dan keperluan lain,
  sesuai keputusan RA (ayat (2)).
- Besarnya pemupukan dana cadangan ditetapkan RA (ayat (3)).

Pelajaran: undang-undang menempatkan **jasa usaha** sebagai dasar pembagian;
jasa modal adalah balas jasa terbatas (prinsip keempat). Pola yang memberi
porsi jasa modal lebih besar dari jasa usaha patut dipertanyakan.

## 5. Pola alokasi SHU

Ditetapkan di AD/ART dan diputuskan RAT. Contoh pola yang lazim [P]:

| Pos | Contoh A (KDKMP baru, membangun modal) | Contoh B (koperasi mapan) |
|---|---|---|
| Dana cadangan | 40% | 25% |
| Jasa usaha anggota | 20% | 30% |
| Jasa modal anggota | 20% | 15% |
| Dana pengurus dan pengawas | 5% | 10% |
| Dana karyawan | 5% | 5% |
| Dana pendidikan | 5% | 10% |
| Dana sosial/pembangunan daerah kerja | 5% | 5% |

Pertimbangan untuk KDKMP: cadangan tinggi di tahun awal memperkuat modal
sendiri dan kesiapan menghadapi berakhirnya dukungan program. SHU yang berasal
dari pendapatan hibah sebaiknya tidak dibagi ke anggota (alokasikan ke
cadangan) agar tidak membagikan dana publik.

## 6. SHU per anggota

Rumus:
- Pool jasa modal (JM) = SHU × %JM. Bagian anggota i = JM × (simpanan pokok +
  wajib anggota i / total simpanan pokok + wajib).
- Pool jasa usaha (JU) = SHU × %JU. Bagian anggota i = JU × (transaksi anggota i
  / total transaksi anggota).
- Transaksi = belanja di gerai, jasa pinjaman yang dibayar, penjualan hasil ke
  koperasi (bila off-taker), jasa gudang. Pilih definisi di ART dan konsisten.

Contoh: SHU Rp50 juta, JM 20% = Rp10 juta, JU 20% = Rp10 juta. Bu Sumarni:
simpanan Rp1,3 juta dari total Rp130 juta (1%) → JM Rp100.000; belanja Rp9,6
juta dari total transaksi anggota Rp480 juta (2%) → JU Rp200.000. Total
Rp300.000.

Alat: lembar SHU_Anggota di workbook (otomatis dari transaksi bertanda
`anggota_id`), atau scripts/hitung_shu.py untuk data CSV terpisah.

## 7. Membaca laporan untuk anggota awam

Sampaikan dalam RAT dengan bahasa sederhana:
- "Koperasi kita punya kekayaan Rp152 juta. Rp96 juta milik kita bersama
  (simpanan, hibah, cadangan, SHU); Rp56 juta utang kepada pemasok, bank, dan
  simpanan sukarela anggota."
- "Tahun ini penjualan Rp292 juta. Setelah dikurangi harga beli barang dan biaya
  operasional, tersisa Rp5 juta setelah pajak."
- "Semakin sering Bapak/Ibu belanja di koperasi, semakin besar bagian SHU."
Gunakan grafik batang sederhana (pendapatan per gerai, SHU lima tahun).

## 8. Analisis untuk pengurus

1. **Margin per gerai** (lembar Kinerja_Unit): gerai bermargin di bawah biaya
   operasional proporsional perlu ditinjau harga atau biayanya.
2. **Struktur biaya**: beban usaha / pendapatan; gaji dan listrik biasanya
   terbesar.
3. **Likuiditas**: kas cukup untuk 1 sampai 2 bulan biaya operasional dan
   penarikan simpanan sukarela.
4. **Tren**: bandingkan dengan tahun lalu dan bulan yang sama.
5. **Partisipasi**: target di atas 50% pendapatan dari anggota.
6. Hubungkan temuan ke rencana kerja dan RAPB tahun depan.
