# 09. Akuntansi Koperasi (SAK EP dan Permenkop UKM 2/2024) dan Mesin Pembukuan

## Daftar isi
1. Dasar standar dan regulasi
2. Siklus akuntansi koperasi
3. Bagan akun (COA) dan logika kodenya
4. Jurnal khas koperasi (contoh lengkap)
5. Perlakuan khusus KDMP: gerai Agrinas, pinjaman program, hibah
6. Gaji manajer, insentif pengurus, dan dana-dana SHU
7. Menggunakan scripts/generate_akuntansi.py
8. Penutupan buku dan pembagian SHU
9. Kesalahan pencatatan yang paling sering

---

## 1. Dasar standar

- **SAK EP** (SAK Indonesia untuk Entitas Privat) berlaku efektif 1 Januari
  2025, menggantikan SAK ETAP. [M]
- **Permenkop UKM 2/2024** tentang Kebijakan Akuntansi Koperasi (berlaku 16
  Januari 2024) [M]:
  - Pasal 2: pedoman koperasi menyusun laporan keuangan; Menteri menetapkan
    kebijakan berdasarkan SAK yang berlaku.
  - Pasal 3: ruang lingkup kebijakan KSP/USP, KSPPS/USPPS, dan sektor riil
    (penyajian, aset, liabilitas, ekuitas).
  - Pasal 4: koperasi simpan pinjam wajib SAK EP (atau SAK Indonesia bila sudah
    memakai, tidak boleh turun level); sektor riil memakai SAK Indonesia, SAK EP,
    atau SAK EMKM bila instansi pembina sektor belum mengatur.
  - Wajib diterapkan paling lambat tahun buku 2025; mencabut Permenkop UKM 12,
    13, 14/Per/M.KUKM/IX/2015.
- Rekomendasi skill: **gunakan SAK EP untuk seluruh KDKMP**, karena KDKMP
  menjalankan USP, menerima dana publik, dan akan diaudit. SAK EMKM terlalu
  sederhana untuk koperasi serba usaha berskala desa.
- Unsur laporan keuangan (lihat references/10): laporan posisi keuangan,
  laporan hasil usaha (PHU), laporan perubahan ekuitas, laporan arus kas,
  catatan atas laporan keuangan.

## 2. Siklus akuntansi

1. Bukti transaksi (nota, kuitansi, slip setoran, struk kasir, BAST).
2. Pencatatan ke jurnal (harian; di gerai bisa rekap harian dari aplikasi kasir).
3. Posting ke buku besar dan buku pembantu (piutang anggota, pinjaman anggota,
   simpanan anggota, persediaan per barang, utang per pemasok, aset tetap).
4. Neraca saldo bulanan.
5. Jurnal penyesuaian (penyusutan, cadangan kerugian, beban terutang, selisih
   stock opname, pajak).
6. Laporan keuangan bulanan (internal) dan tahunan.
7. Penutupan buku; SHU tahun berjalan menunggu keputusan RAT.

## 3. Bagan akun

Lihat scripts/coa_koperasi.py (sumber tunggal) dan lembar Daftar_Akun pada
workbook. Logika:
- 11xx aset lancar, 12xx investasi, 13xx aset tetap (1309 akumulasi
  penyusutan, kontra), 14xx aset lain.
- 21xx liabilitas jangka pendek, termasuk **simpanan sukarela/berjangka
  (liabilitas)** dan **dana-dana SHU** (2107 sampai 2111).
- 22xx liabilitas jangka panjang: utang bank, LPDB.
- 31xx **simpanan pokok dan wajib (ekuitas)**, modal penyertaan, hibah; 3201
  cadangan; 3301 SHU belum dibagi; 3302 SHU tahun berjalan (dihitung).
- 41xx pendapatan usaha per gerai; 42xx pendapatan lain.
- 51xx HPP per gerai; 61xx beban usaha dan keuangan; 6199 beban lain; 6201
  beban pajak.
Akun baru ditambahkan lewat `akun_tambahan` di input JSON.

**Mengapa simpanan pokok/wajib ekuitas?** UU 25/1992 Pasal 41 menggolongkannya
modal sendiri; tidak dapat ditarik selama menjadi anggota. Simpanan sukarela
bisa ditarik kapan saja sehingga liabilitas. Bila AD membolehkan penarikan
simpanan wajib sewaktu-waktu, pertimbangkan reklasifikasi ke liabilitas dan
ungkapkan di catatan.

## 4. Jurnal khas koperasi

| Peristiwa | Debit | Kredit | Jenis di generator |
|---|---|---|---|
| Anggota setor simpanan pokok Rp100.000 | 1101 Kas | 3101 Simpanan pokok | `simpanan_pokok` |
| Simpanan wajib bulanan | 1101 Kas | 3102 Simpanan wajib | `simpanan_wajib` |
| Setor simpanan sukarela | 1101 Kas | 2102 Simpanan sukarela | `simpanan_sukarela_setor` |
| Anggota keluar, simpanan dikembalikan | 3101, 3102 | 1101 Kas | `keluar_anggota` |
| Beli sembako kredit dari Agrinas | 1108 Persediaan | 2101 Utang usaha | `pembelian_persediaan` (cara kredit) |
| Jual sembako tunai ke anggota Rp1.000.000, HPP Rp850.000 | 1101 Kas 1.000.000; 5101 HPP 850.000 | 4101 Penjualan 1.000.000; 1108 Persediaan 850.000 | `penjualan` (anggota_id diisi) |
| Fee penyaluran barang bersubsidi | 1101 Kas | 4109 Fee | `pendapatan_jasa` unit fee |
| Cairkan pinjaman anggota Rp5 juta, admin Rp50 ribu | 1105 Pinjaman; 1101 Kas (admin) | 1101 Kas; 4108 Pend. administrasi | `pinjaman_anggota_diberikan` |
| Angsuran pokok Rp1,25 juta + jasa Rp150 ribu | 1101 Kas | 1105 Pinjaman; 4107 Jasa pinjaman | `angsuran_pinjaman_anggota` |
| Cadangan kerugian pinjaman | 6111 Beban penyisihan | 1106 Cadangan kerugian | `penyisihan_pinjaman` |
| Penyusutan bulanan | 6106 Beban penyusutan | 1309 Akumulasi | `penyusutan` |
| Barang rusak hasil opname | 6116 Susut persediaan | 1108 Persediaan | `susut_persediaan` |
| Terima dana bergulir LPDB | 1102 Bank | 2202 Pinjaman LPDB | `pinjaman_lpdb_diterima` |
| Bayar angsuran LPDB | 2202; 6112 | 1102 Bank | `angsuran_lpdb` |
| Jasa simpanan sukarela, PPh final dipotong | 6113 | 1101 Kas; 2106 Utang pajak | `bayar_jasa_simpanan` |
| Pembagian SHU tahun lalu setelah RAT | 3301 SHU belum dibagi | 3201 Cadangan; 2107 sampai 2111 | `bagi_shu_tahun_lalu` |
| Bayar SHU ke anggota | 2107 Utang SHU anggota | 1101 Kas | `bayar_dana_shu` |

**Penjualan kepada non-anggota** tetap pendapatan (dicatat sebagai transaksi
bisnis, PP 7/2021 Pasal 12 ayat (4)); generator memisahkannya untuk informasi
partisipasi anggota.

## 5. Perlakuan khusus KDMP (butuh pertimbangan profesional)

**a. Gerai, gudang, dan kelengkapan yang dibangun Agrinas.**
Prinsip SAK EP: aset diakui bila entitas mengendalikan sumber daya dan manfaat
ekonominya mengalir ke entitas, serta biayanya dapat diukur andal.
- Ada BAST yang menyerahkan aset kepada koperasi dan koperasi menanggung
  kewajiban pembayaran (debitur) → akui aset tetap (1302/1304/1303) dan utang
  bank (2201/2104) sebesar nilai perolehan.
- Aset diserahkan kepada koperasi tanpa kewajiban koperasi (dibayar pemerintah
  dari dana transfer) → akui aset tetap dan **hibah** (ekuitas 3104 sesuai Pasal
  41 UU 25/1992, atau pendapatan hibah ditangguhkan 2113 yang diamortisasi
  sejalan penyusutan bila mengikuti pendekatan hibah pemerintah SAK EP).
  Pilih satu kebijakan, terapkan konsisten, ungkapkan di catatan.
- Aset tetap milik pemerintah/desa yang hanya dipinjampakaikan → **tidak
  diakui** sebagai aset; ungkapkan di catatan (komitmen pemeliharaan, hak pakai).
- Belum ada dokumen → jangan dicatat; ungkapkan sebagai kontinjensi/informasi.

**b. Pinjaman program yang dibayar dari Dana Desa/DAU/DBH.**
- Bila koperasi debitur dan pemerintah membayar angsuran atas nama koperasi:
  catat pelunasan utang (D 2201) dan sumbernya sebagai hibah/subsidi (K 3104,
  2113, atau 4202 sesuai kebijakan). Bunga yang ditanggung APBN: tidak menjadi
  beban koperasi bila dibayar langsung pemerintah; ungkapkan.
- Bila koperasi bukan debitur: tidak ada utang di buku koperasi.

**c. Hibah lain** (peralatan dari pemda, CSR): pilih perlakuan di transaksi
`hibah_diterima` dengan kunci `perlakuan`: `ekuitas` (praktik koperasi dan
Pasal 41), `pendapatan` (hibah tanpa syarat untuk operasional), atau
`ditangguhkan` (hibah terkait aset dengan syarat). Hibah yang dicatat sebagai
pendapatan menaikkan SHU dan berpotensi dibagi; ini sering tidak diinginkan RA.

**d. Barang titipan/konsinyasi**: bukan persediaan koperasi; akui komisi saja.

**e. Penyaluran barang bersubsidi**: bila koperasi hanya agen dengan fee, catat
fee (4109). Bila membeli dan menjual, catat persediaan dan penjualan.

## 6. Gaji manajer, insentif pengurus, dana-dana SHU

- **Manajer** digaji setara UMK (Perpres 82/2026 Pasal 51). Bila dibayar
  langsung oleh pemerintah, koperasi tidak mencatat beban; ungkapkan di catatan
  sebagai dukungan program. Bila dana disalurkan ke rekening koperasi lalu
  dibayarkan, catat penerimaan sebagai hibah/subsidi (4202 atau 3104 sesuai
  kebijakan) dan beban gaji 6101. Bila koperasi menanggung sendiri, beban 6101.
- **Insentif pengurus/pengawas** bulanan yang disetujui RA: beban 6102.
- **Dana pengurus/pengawas dari SHU** (2108): bukan beban, melainkan pembagian
  SHU setelah RAT; dibayar dengan mendebit 2108.
- Dana pendidikan (2110) dipakai untuk pelatihan: D 2110, K Kas (bukan beban),
  atau bila sudah dibebankan, lakukan reklasifikasi. Pilih satu cara dan
  konsisten.

## 7. Menggunakan generator

```bash
python scripts/generate_akuntansi.py --jenis            # daftar jenis transaksi
python scripts/generate_akuntansi.py --contoh > data.json
python scripts/generate_akuntansi.py data.json -o "Laporan Keuangan KDMP 2026.xlsx"
```

Struktur input JSON:
- `koperasi`: nama, badan_hukum, nib, npwp, alamat, desa, kecamatan, kabupaten,
  provinsi, jenis, tahun_buku.
- `saldo_awal`: kode akun → saldo pada sisi normalnya. Aset neto harus sama
  dengan liabilitas + ekuitas (generator memberi peringatan bila tidak).
- `anggota`: daftar {id, nama, simpanan_pokok_awal, simpanan_wajib_awal,
  simpanan_sukarela_awal, transaksi (opsional, tambahan dari luar sistem)}.
- `transaksi`: daftar {tanggal, jenis, ...kunci per jenis..., uraian, no_bukti,
  via, anggota_id}.
- `pembagian_shu`: persentase menurut AD/ART (harus 100).
- `pajak`: {"skema": "tidak_dihitung" | "final_0_5" | "normal",
  "koreksi_fiskal": angka}.
- `pinjaman_bermasalah`: saldo pinjaman kolektibilitas kurang lancar sampai macet
  untuk rasio NPL.
- `akun_tambahan`: akun baru.

Keluaran: workbook 15 lembar (daftar di docstring skrip) dengan rumus Excel yang
hidup, dihitung ulang LibreOffice, dan ringkasan JSON di terminal. **Selalu buka
lembar Cek_Kontrol**; semua harus "OK". Bila ada "PERIKSA", telusuri: saldo awal
tidak seimbang, setoran simpanan tanpa anggota_id, atau jurnal manual salah.

Cara mengubah data mentah pengguna menjadi JSON:
1. Buku kas/rekap Excel pengguna → baca dengan pandas, petakan tiap baris ke
   `jenis`. Bila ragu memetakan, pakai `jurnal` manual dan tanyakan.
2. Rekap penjualan harian dari aplikasi kasir → satu transaksi `penjualan` per
   hari per unit (HPP dari laporan kasir atau persentase HPP rata-rata yang
   disepakati, catat asumsinya di Info).
3. Saldo awal dari neraca tahun lalu.

## 8. Penutupan buku dan pembagian SHU

- Di akhir tahun, generator **tidak menutup** pendapatan dan beban ke SHU secara
  jurnal; SHU tahun berjalan dihitung dan tampil di neraca sebagai 3302.
- Tahun berikutnya: saldo awal 3301 = SHU tahun lalu (gabungan 3301+3302 lama),
  akun pendapatan/beban mulai dari nol. Setelah RAT, catat
  `bagi_shu_tahun_lalu` sesuai keputusan, lalu `bayar_dana_shu` saat dibayar.
- Rugi: tidak dibagi; tutup dengan cadangan sesuai keputusan RAT (jurnal manual
  D 3201, K 3301).

## 9. Kesalahan yang paling sering

1. Simpanan wajib dicatat sebagai pendapatan (salah: itu ekuitas).
2. Penjualan dicatat tanpa HPP sehingga laba palsu tinggi.
3. Setoran dana program dicatat sebagai pendapatan usaha.
4. Uang pribadi pengurus bercampur kas koperasi.
5. Pinjaman anggota tanpa buku pembantu per anggota.
6. Tidak ada penyusutan dan cadangan kerugian.
7. SHU dibagi sebelum RAT.
8. Gerai Agrinas dicatat tanpa BAST atau dicatat dua kali (sebagai aset dan
   beban).
9. Memakai KBLI dan akun dari templat desa lain tanpa penyesuaian.
