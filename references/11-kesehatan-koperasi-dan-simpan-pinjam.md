# 11. Kesehatan Koperasi dan Pengelolaan Usaha Simpan Pinjam (USP)

## Daftar isi
1. Kerangka regulasi USP
2. Prinsip pengelolaan USP di KDKMP
3. Kebijakan pinjaman: analisis, plafon, jasa, jaminan
4. Kolektibilitas dan cadangan kerugian
5. Likuiditas dan pengelolaan simpanan
6. Penilaian kesehatan: aspek dan rasio
7. Alat hitung
8. Tanda bahaya USP

---

## 1. Kerangka regulasi

- UU 25/1992 Pasal 44: usaha simpan pinjam dari dan untuk anggota, koperasi
  lain dan/atau anggotanya; bisa satu-satunya atau salah satu usaha. [N]
- PP 7/2021 Pasal 9: KSP/USP wajib melapor periodik dan sewaktu-waktu secara
  elektronik. Pasal 12 ayat (2): kelebihan pelayanan untuk non-anggota tidak
  berlaku bagi KSP/USP. [N]
- UU 4/2023 (P2SK): koperasi di sektor jasa keuangan yang melayani di luar
  anggota (open loop) masuk pengawasan OJK; KSP closed loop tetap di Kemenkop.
  [P, cek pasal bila diperlukan]
- Permenkop UKM 8/2023 tentang Usaha Simpan Pinjam oleh Koperasi; Permenkop UKM
  9/2020 tentang Pengawasan Koperasi; pedoman penilaian kesehatan KSP/USP dari
  Deputi Pengawasan. [P, cek versi terbaru]
- Permenkop 2/2025 Pasal 22: USP KDKMP wajib audit internal tahunan. [N]
- Permenkop UKM 2/2024: USP wajib SAK EP. [M]
- RUU Perkoperasian (belum berlaku): LPS Koperasi dan otoritas pengawas USP.

## 2. Prinsip pengelolaan USP di KDKMP

1. **Hanya anggota.** Calon peminjam harus anggota terdaftar (KTP/domisili desa).
2. **Pembukuan terpisah** (sub-buku USP) agar risiko kredit tidak bercampur
   dengan gerai.
3. **Modal USP** dari simpanan, cadangan, dan pinjaman lembaga, bukan dari
   uang hasil penjualan yang dibutuhkan untuk membeli stok.
4. **Komite kredit** minimal dua orang (manajer/petugas + pengurus), konflik
   kepentingan diungkapkan.
5. **Audit internal tahunan** oleh pengawas.

## 3. Kebijakan pinjaman

- **Analisis 5C**: character (rekam bayar, reputasi), capacity (penghasilan dan
  pengeluaran), capital (aset), collateral (jaminan atau tanggung renteng),
  condition (usaha dan musim).
- **Rasio angsuran terhadap penghasilan** maksimal 30% sampai 35%.
- **Plafon per anggota**: misalnya kelipatan simpanan (3 sampai 5 kali simpanan
  pokok+wajib) dan batas absolut; batas eksposur satu anggota maksimal 10% modal
  USP (konsentrasi) [P].
- **Jasa pinjaman**: menurun (efektif) lebih adil daripada flat; ungkapkan
  bunga efektif tahunan kepada anggota. Tetapkan oleh RA atau pengurus sesuai
  ART.
- **Pinjaman produktif** untuk petani/nelayan: jadwal angsuran mengikuti panen.
- **Dokumen**: formulir, perjanjian pinjaman, jadwal angsuran, tanda terima
  jaminan, persetujuan suami/istri bila jaminan harta bersama.

## 4. Kolektibilitas dan cadangan kerugian

Pembagian kolektibilitas yang lazim [P]:

| Kolektibilitas | Tunggakan | Cadangan yang disarankan |
|---|---|---|
| Lancar | 0 hari | 0,5% sampai 1% |
| Dalam perhatian khusus | 1 sampai 90 hari | 5% |
| Kurang lancar | 91 sampai 120 hari | 15% |
| Diragukan | 121 sampai 180 hari | 50% |
| Macet | lebih dari 180 hari | 100% |

Di bawah SAK EP, cadangan mencerminkan estimasi kerugian kredit; tabel di atas
alat praktis. NPL = (kurang lancar + diragukan + macet) / total pinjaman;
sasaran di bawah 5%. Isi `pinjaman_bermasalah` di generator.

Hapus buku pinjaman macet: dari cadangan (`hapus_pinjaman`), dengan persetujuan
sesuai ART; penagihan tetap berjalan; penerimaan kembali dicatat sebagai
pendapatan lain.

## 5. Likuiditas dan simpanan

- Rasio kas (kas+bank / simpanan sukarela dan kewajiban lancar) praktis 10%
  sampai 20%: terlalu rendah berisiko gagal bayar penarikan, terlalu tinggi
  berarti dana menganggur.
- Simpanan berjangka diberi jangka waktu dan aturan pencairan dini.
- Jasa simpanan dibayar sesuai kemampuan; PPh final atas bunga simpanan anggota
  di atas batas tertentu (references/12).
- Jangan menjanjikan jasa simpanan tinggi yang tidak ditopang pendapatan.

## 6. Penilaian kesehatan

Penilaian resmi KSP/USP memakai skor tertimbang beberapa aspek [P, mengikuti
pedoman Deputi Pengawasan; bobot dapat berubah]:
1. Permodalan (rasio modal sendiri terhadap aset; terhadap pinjaman berisiko).
2. Kualitas aktiva produktif (NPL, cadangan).
3. Manajemen (umum, kelembagaan, permodalan, aktiva, likuiditas; berbasis
   kuesioner).
4. Efisiensi (beban operasional terhadap partisipasi bruto; beban usaha
   terhadap SHU kotor).
5. Likuiditas (kas; pinjaman diberikan terhadap dana yang diterima).
6. Kemandirian dan pertumbuhan (rentabilitas aset dan modal sendiri,
   kemandirian operasional).
7. Jatidiri koperasi (partisipasi bruto, promosi ekonomi anggota).

Kategori hasil lazim: sehat, cukup sehat, dalam pengawasan, dalam pengawasan
khusus.

## 7. Alat hitung

- Lembar Rasio_Kesehatan di workbook generator (otomatis).
- scripts/rasio_kesehatan.py untuk angka yang diketik manual:

```bash
python scripts/rasio_kesehatan.py --modal-sendiri 300000000 --total-aset 800000000 \
  --pinjaman-diberikan 500000000 --pinjaman-bermasalah 25000000 \
  --kas-setara 90000000 --kewajiban-lancar 150000000 \
  --beban-operasional 120000000 --pendapatan-operasional 160000000 --shu 40000000
```

## 8. Tanda bahaya USP

- Pinjaman tumbuh jauh lebih cepat dari simpanan dan modal.
- Pinjaman ke pengurus/keluarga lebih besar dari anggota lain.
- Restrukturisasi berulang untuk peminjam yang sama.
- Jasa simpanan dibayar dari dana pinjaman baru (skema Ponzi).
- Menerima simpanan dari non-anggota (pelanggaran PP 7/2021 Pasal 12).
