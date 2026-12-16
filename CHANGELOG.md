# Catatan Perubahan

## 2.0.0 (16 Desember 2026)
Ditulis ulang total dari `koperasi-merah-putih` 1.1.1 dengan nama baru
`koperasi-kdmp-cdci`, lisensi MIT, dan rilis publik.

Regulasi diperbarui ke posisi 16 Desember 2026:
- Perpres 82/2026 (ditetapkan 14 September 2026) termasuk Pasal 51 gaji manajer setara UMK.
- PMK 15/2026 menggantikan PMK 49/2025 dan PMK 63/2025; PMK 7/2026 (58,03% Dana Desa untuk KDMP).
- Inpres 17/2025 (Agrinas membangun gerai), Permenkop 2/2025 (tujuh jenis usaha, SIMKOPDES, laporan triwulanan), Permenkop 9/2025 (LPDB), Permendes 10/2025, Permendagri 13/2025.
- PP 20/2026 (PPh final 0,5% untuk koperasi maksimal 4 tahun).
- KBLI 2025 (Peraturan BPS 7/2025): USP kini 64191/64192.
- Permenkop UKM 2/2024 dan SAK EP sebagai dasar akuntansi.
- Status RUU Perubahan Keempat UU 25/1992 (dijadwalkan disahkan 7 Januari 2027).
- Obat bebas dan bebas terbatas boleh dijual di gerai (Oktober 2026), Peraturan BPOM 5/2026.

Koreksi kekeliruan versi lama:
- Pengesahan badan hukum oleh menteri bidang hukum melalui AHU (PP 7/2021 Pasal 4), bukan Kementerian Koperasi.
- Pendiri koperasi primer 9 orang; USP hanya untuk anggota (PP 7/2021 Pasal 12).
- Kode KBLI 2020 diganti KBLI 2025.

Fitur baru:
- `scripts/generate_akuntansi.py`: mesin pembukuan 34 jenis transaksi menjadi workbook 15 lembar (jurnal, buku besar, neraca saldo, PHU, posisi keuangan, perubahan ekuitas, arus kas, pembagian SHU, SHU per anggota, buku simpanan, kinerja unit, rasio, cek kontrol), rumus hidup, pajak otomatis (final 0,5% atau normal Pasal 31E), peringatan saldo negatif.
- `scripts/coa_koperasi.py`: bagan akun koperasi/KDKMP.
- 19 berkas referensi dengan label tingkat keyakinan sumber.
- 13 templat baru karya CDCI (legal, pelaporan, operasional), menggantikan templat Word lama yang berasal dari dokumen pihak ketiga.
- 3 kasus uji di `evals/`.
