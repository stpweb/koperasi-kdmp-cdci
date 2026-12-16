# koperasi-kdmp-cdci

**Skill Claude untuk pengelolaan koperasi Indonesia dan Koperasi Desa/Kelurahan
Merah Putih (KDMP/KDKMP), lengkap dengan mesin pembukuan otomatis.**

Hak cipta (c) 2026 Coach Dhimas Catalyst Institute (CDCI). Lisensi MIT.
Versi 2.0.0, status regulasi 16 Desember 2026.

## Apa yang bisa dilakukan

| Bidang | Contoh permintaan |
|---|---|
| Regulasi terkini | "Aturan pembiayaan Kopdes yang berlaku sekarang apa?", "Perpres 82/2026 isinya apa?" |
| Pendirian dan kelembagaan | "Desa kami mau bentuk KDMP, langkahnya?", "Buatkan berita acara Musdesus" |
| AD/ART dan akta | "Buatkan Anggaran Dasar koperasi asosiasi dengan KBLI 2025" |
| Tata kelola dan RAT | "Manajer dan pengurus bentrok, siapa berwenang?", "Susun laporan pertanggungjawaban RAT" |
| Operasional gerai | "Gerai kopdes sepi, omzet 35 juta sebulan, harus bagaimana?" |
| Pembiayaan | "Rp3 miliar itu hibah atau utang?", "Dana bergulir LPDB untuk KDKMP" |
| **Pembukuan otomatis** | "Ini rekap transaksi setahun, buatkan neraca, PHU, arus kas, dan SHU per anggota" |
| SHU dan kesehatan | "Hitung SHU per anggota", "Rasio kesehatan koperasi kami bagaimana?" |
| Pajak | "PPh final 0,5% atau normal, mana lebih hemat?" |
| KBLI dan izin | "KBLI apa untuk jual obat bebas di gerai?" |
| Analisis kebijakan | "Analisis risiko program KDMP secara berimbang" |

## Struktur

```
koperasi-kdmp-cdci/
├── SKILL.md                     instruksi utama dan peta rujukan
├── references/                  19 berkas pengetahuan (00 sampai 18)
│   ├── 00-peta-regulasi.md      status semua aturan, yang dicabut, RUU
│   ├── 09-akuntansi-sak-ep.md   akuntansi dan cara memakai generator
│   └── ...
├── scripts/
│   ├── generate_akuntansi.py    JSON transaksi -> workbook laporan keuangan
│   ├── coa_koperasi.py          bagan akun koperasi/KDKMP
│   ├── contoh_transaksi_kdmp.json
│   ├── hitung_shu.py            SHU per anggota dari CSV
│   └── rasio_kesehatan.py       rasio dari angka manual
├── assets/                      13 templat legal, pelaporan, operasional
└── evals/                       kasus uji
```

## Memasang

1. Unduh rilis atau klon repo ini, lalu kemas folder menjadi berkas `.skill`
   (zip dengan `SKILL.md` di dalam folder `koperasi-kdmp-cdci/`).
2. Di Claude: Pengaturan > Kemampuan/Skills > unggah berkas `.skill`.
3. Bila sebelumnya memakai `koperasi-merah-putih`, nonaktifkan skill lama agar
   tidak bentrok.

## Memakai generator pembukuan tanpa Claude

```bash
pip install openpyxl
python scripts/generate_akuntansi.py --jenis                       # 34 jenis transaksi
python scripts/generate_akuntansi.py --contoh > data.json          # contoh input
python scripts/generate_akuntansi.py data.json -o Laporan_2026.xlsx
```

LibreOffice (opsional) dipakai untuk menghitung ulang rumus. Buka lembar
**Cek_Kontrol**; semua harus "OK".

## Dasar regulasi utama

UU 25/1992 jo. UU 6/2023; PP 7/2021; Perpres 82/2026; Inpres 9/2025 dan 17/2025;
Permenkop 2/2025 dan 9/2025; PMK 7/2026 dan 15/2026; Permendes PDT 10/2025;
PP 55/2022 jo. PP 20/2026; Permenkop UKM 2/2024 dan SAK EP; Peraturan BPS 7/2025
(KBLI 2025); Peraturan BPOM 5/2026. Rincian dan tingkat keyakinan sumber ada di
`references/00-peta-regulasi.md`.

## Penafian

Alat bantu, bukan nasihat hukum, pajak, atau audit yang mengikat. Akta dibuat
oleh Notaris Pembuat Akta Koperasi; audit oleh akuntan publik. Regulasi KDMP
berubah cepat; periksa peraturan.go.id dan JDIH kementerian sebelum mengutip di
dokumen resmi.

## Atribusi

Dikembangkan oleh **Coach Dhimas Sapto**, Pendiri Coach Dhimas Catalyst Institute
(CDCI), Yogyakarta. [coachdhimas.id](https://coachdhimas.id)
