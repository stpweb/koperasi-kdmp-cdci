#!/usr/bin/env python3
"""
coa_koperasi.py - Bagan Akun Standar (Chart of Accounts) koperasi Indonesia,
disusun mengikuti kerangka SAK EP dan Permenkop UKM 2/2024 tentang Kebijakan
Akuntansi Koperasi, dengan pos khas koperasi (simpanan pokok, simpanan wajib,
cadangan, dana-dana SHU) dan pos khas Koperasi Desa/Kelurahan Merah Putih
(gerai sembako, apotek, klinik, cold storage, logistik, simpan pinjam).

Struktur kode empat digit:
  1xxx Aset | 2xxx Liabilitas | 3xxx Ekuitas | 4xxx Pendapatan
  5xxx Harga Pokok Penjualan | 6xxx Beban

Setiap akun punya: nama, kelompok, saldo normal (D/K), pos laporan, dan
klasifikasi arus kas untuk lawan akun kas (operasi/investasi/pendanaan).

Koperasi boleh menambah akun sendiri lewat kunci "akun_tambahan" di berkas
input generate_akuntansi.py. Kode baru wajib mengikuti digit pertama di atas.

Hak cipta (c) 2026 Coach Dhimas Catalyst Institute (CDCI). Lisensi MIT.
"""

# kode: (nama, kelompok, saldo_normal, pos_laporan, arus_kas)
# pos_laporan dipakai untuk menyusun Laporan Posisi Keuangan dan PHU.
# arus_kas: "kas" untuk akun kas/bank, selain itu operasi/investasi/pendanaan.
COA = {
    # ---------------- ASET LANCAR ----------------
    "1101": ("Kas", "Aset Lancar", "D", "Kas dan setara kas", "kas"),
    "1102": ("Bank", "Aset Lancar", "D", "Kas dan setara kas", "kas"),
    "1103": ("Piutang usaha - anggota", "Aset Lancar", "D", "Piutang usaha", "operasi"),
    "1104": ("Piutang usaha - non-anggota", "Aset Lancar", "D", "Piutang usaha", "operasi"),
    "1105": ("Pinjaman yang diberikan kepada anggota (USP)", "Aset Lancar", "D", "Pinjaman yang diberikan", "operasi"),
    "1106": ("Cadangan kerugian penurunan nilai pinjaman", "Aset Lancar", "K", "Pinjaman yang diberikan", "operasi"),
    "1107": ("Piutang jasa pinjaman", "Aset Lancar", "D", "Piutang usaha", "operasi"),
    "1108": ("Persediaan sembako", "Aset Lancar", "D", "Persediaan", "operasi"),
    "1109": ("Persediaan obat dan alat kesehatan", "Aset Lancar", "D", "Persediaan", "operasi"),
    "1110": ("Persediaan sarana produksi (pupuk, LPG, dll)", "Aset Lancar", "D", "Persediaan", "operasi"),
    "1111": ("Uang muka dan beban dibayar dimuka", "Aset Lancar", "D", "Aset lancar lain", "operasi"),
    "1112": ("Pajak dibayar dimuka", "Aset Lancar", "D", "Aset lancar lain", "operasi"),
    # ---------------- INVESTASI ----------------
    "1201": ("Penyertaan dan simpanan pada koperasi sekunder", "Investasi", "D", "Investasi", "investasi"),
    "1202": ("Deposito berjangka lebih dari 3 bulan", "Investasi", "D", "Investasi", "investasi"),
    # ---------------- ASET TETAP ----------------
    "1301": ("Tanah", "Aset Tetap", "D", "Aset tetap", "investasi"),
    "1302": ("Bangunan gerai, kantor, dan gudang", "Aset Tetap", "D", "Aset tetap", "investasi"),
    "1303": ("Kendaraan", "Aset Tetap", "D", "Aset tetap", "investasi"),
    "1304": ("Mesin dan peralatan (cold storage, timbangan)", "Aset Tetap", "D", "Aset tetap", "investasi"),
    "1305": ("Inventaris dan peralatan kantor", "Aset Tetap", "D", "Aset tetap", "investasi"),
    "1309": ("Akumulasi penyusutan aset tetap", "Aset Tetap", "K", "Aset tetap", "investasi"),
    # ---------------- ASET LAIN ----------------
    "1401": ("Aset tidak berwujud (perangkat lunak)", "Aset Lain", "D", "Aset lain", "investasi"),
    "1402": ("Aset lain-lain", "Aset Lain", "D", "Aset lain", "investasi"),
    # ---------------- LIABILITAS JANGKA PENDEK ----------------
    "2101": ("Utang usaha (pemasok, Agrinas, distributor)", "Liabilitas Jangka Pendek", "K", "Utang usaha", "operasi"),
    "2102": ("Simpanan sukarela anggota", "Liabilitas Jangka Pendek", "K", "Simpanan anggota (liabilitas)", "operasi"),
    "2103": ("Simpanan berjangka anggota", "Liabilitas Jangka Pendek", "K", "Simpanan anggota (liabilitas)", "operasi"),
    "2104": ("Utang bank - bagian jatuh tempo satu tahun", "Liabilitas Jangka Pendek", "K", "Utang bank jangka pendek", "pendanaan"),
    "2105": ("Utang bunga/jasa pinjaman", "Liabilitas Jangka Pendek", "K", "Beban masih harus dibayar", "operasi"),
    "2106": ("Utang pajak", "Liabilitas Jangka Pendek", "K", "Utang pajak", "operasi"),
    "2107": ("Utang SHU bagian anggota (belum diambil)", "Liabilitas Jangka Pendek", "K", "Dana-dana SHU", "pendanaan"),
    "2108": ("Dana pengurus dan pengawas", "Liabilitas Jangka Pendek", "K", "Dana-dana SHU", "pendanaan"),
    "2109": ("Dana karyawan", "Liabilitas Jangka Pendek", "K", "Dana-dana SHU", "pendanaan"),
    "2110": ("Dana pendidikan perkoperasian", "Liabilitas Jangka Pendek", "K", "Dana-dana SHU", "pendanaan"),
    "2111": ("Dana sosial dan pembangunan daerah kerja", "Liabilitas Jangka Pendek", "K", "Dana-dana SHU", "pendanaan"),
    "2112": ("Beban masih harus dibayar (gaji, listrik)", "Liabilitas Jangka Pendek", "K", "Beban masih harus dibayar", "operasi"),
    "2113": ("Pendapatan hibah ditangguhkan", "Liabilitas Jangka Pendek", "K", "Liabilitas lain", "pendanaan"),
    "2114": ("Uang muka pelanggan", "Liabilitas Jangka Pendek", "K", "Liabilitas lain", "operasi"),
    # ---------------- LIABILITAS JANGKA PANJANG ----------------
    "2201": ("Utang bank jangka panjang (Himbara/BPD)", "Liabilitas Jangka Panjang", "K", "Utang jangka panjang", "pendanaan"),
    "2202": ("Pinjaman dana bergulir LPDB Koperasi", "Liabilitas Jangka Panjang", "K", "Utang jangka panjang", "pendanaan"),
    "2203": ("Utang jangka panjang lainnya", "Liabilitas Jangka Panjang", "K", "Utang jangka panjang", "pendanaan"),
    # ---------------- EKUITAS ----------------
    "3101": ("Simpanan pokok", "Ekuitas", "K", "Simpanan pokok", "pendanaan"),
    "3102": ("Simpanan wajib", "Ekuitas", "K", "Simpanan wajib", "pendanaan"),
    "3103": ("Modal penyertaan", "Ekuitas", "K", "Modal penyertaan", "pendanaan"),
    "3104": ("Hibah (modal sendiri, Pasal 41 UU 25/1992)", "Ekuitas", "K", "Hibah", "pendanaan"),
    "3201": ("Cadangan", "Ekuitas", "K", "Cadangan", "pendanaan"),
    "3301": ("SHU belum dibagi tahun lalu", "Ekuitas", "K", "SHU belum dibagi", "pendanaan"),
    # 3302 SHU tahun berjalan dihitung otomatis, bukan diinput.
    # ---------------- PENDAPATAN ----------------
    "4101": ("Penjualan gerai sembako", "Pendapatan Usaha", "K", "Penjualan", "operasi"),
    "4102": ("Penjualan apotek/obat", "Pendapatan Usaha", "K", "Penjualan", "operasi"),
    "4103": ("Penjualan sarana produksi (pupuk, LPG, dll)", "Pendapatan Usaha", "K", "Penjualan", "operasi"),
    "4104": ("Pendapatan jasa klinik", "Pendapatan Usaha", "K", "Pendapatan jasa", "operasi"),
    "4105": ("Pendapatan jasa pergudangan dan cold storage", "Pendapatan Usaha", "K", "Pendapatan jasa", "operasi"),
    "4106": ("Pendapatan jasa logistik dan distribusi", "Pendapatan Usaha", "K", "Pendapatan jasa", "operasi"),
    "4107": ("Pendapatan jasa pinjaman (USP)", "Pendapatan Usaha", "K", "Pendapatan jasa", "operasi"),
    "4108": ("Pendapatan administrasi dan provisi pinjaman", "Pendapatan Usaha", "K", "Pendapatan jasa", "operasi"),
    "4109": ("Pendapatan fee/komisi (penyaluran barang bersubsidi, PPOB, agen)", "Pendapatan Usaha", "K", "Pendapatan jasa", "operasi"),
    "4201": ("Pendapatan bunga/jasa giro bank", "Pendapatan Lain", "K", "Pendapatan lain", "operasi"),
    "4202": ("Pendapatan hibah (diakui sebagai penghasilan)", "Pendapatan Lain", "K", "Pendapatan lain", "operasi"),
    "4203": ("Pendapatan lain-lain", "Pendapatan Lain", "K", "Pendapatan lain", "operasi"),
    # ---------------- HPP ----------------
    "5101": ("HPP sembako", "Harga Pokok Penjualan", "D", "Harga pokok penjualan", "operasi"),
    "5102": ("HPP obat dan alat kesehatan", "Harga Pokok Penjualan", "D", "Harga pokok penjualan", "operasi"),
    "5103": ("HPP sarana produksi", "Harga Pokok Penjualan", "D", "Harga pokok penjualan", "operasi"),
    # ---------------- BEBAN ----------------
    "6101": ("Beban gaji dan tunjangan karyawan/manajer", "Beban Usaha", "D", "Beban usaha", "operasi"),
    "6102": ("Beban honor/insentif pengurus dan pengawas", "Beban Usaha", "D", "Beban usaha", "operasi"),
    "6103": ("Beban listrik, air, telepon, internet", "Beban Usaha", "D", "Beban usaha", "operasi"),
    "6104": ("Beban sewa", "Beban Usaha", "D", "Beban usaha", "operasi"),
    "6105": ("Beban transportasi dan distribusi", "Beban Usaha", "D", "Beban usaha", "operasi"),
    "6106": ("Beban penyusutan aset tetap", "Beban Usaha", "D", "Beban usaha", "operasi"),
    "6107": ("Beban pemeliharaan dan perbaikan", "Beban Usaha", "D", "Beban usaha", "operasi"),
    "6108": ("Beban ATK dan administrasi", "Beban Usaha", "D", "Beban usaha", "operasi"),
    "6109": ("Beban rapat anggota dan RAT", "Beban Usaha", "D", "Beban usaha", "operasi"),
    "6110": ("Beban pendidikan dan pelatihan", "Beban Usaha", "D", "Beban usaha", "operasi"),
    "6111": ("Beban penyisihan kerugian pinjaman/piutang", "Beban Usaha", "D", "Beban usaha", "operasi"),
    "6112": ("Beban bunga/jasa pinjaman bank dan LPDB", "Beban Keuangan", "D", "Beban keuangan", "operasi"),
    "6113": ("Beban jasa simpanan sukarela/berjangka anggota", "Beban Keuangan", "D", "Beban keuangan", "operasi"),
    "6114": ("Beban audit dan jasa profesional", "Beban Usaha", "D", "Beban usaha", "operasi"),
    "6115": ("Beban asuransi", "Beban Usaha", "D", "Beban usaha", "operasi"),
    "6116": ("Beban penyusutan/susut persediaan", "Beban Usaha", "D", "Beban usaha", "operasi"),
    "6117": ("Beban perizinan dan retribusi", "Beban Usaha", "D", "Beban usaha", "operasi"),
    "6199": ("Beban lain-lain", "Beban Lain", "D", "Beban lain", "operasi"),
    "6201": ("Beban pajak penghasilan", "Beban Pajak", "D", "Beban pajak", "operasi"),
}

SHU_BERJALAN = "3302"
KAS_AKUN = ("1101", "1102")


def tambah_akun(akun_tambahan):
    """Gabungkan akun tambahan pengguna ke COA. Format tiap item:
    {"kode":"4110","nama":"...","kelompok":"Pendapatan Usaha",
     "saldo_normal":"K","pos":"Pendapatan jasa","arus_kas":"operasi"}"""
    for a in akun_tambahan or []:
        kode = str(a["kode"])
        if kode[0] not in "123456" or len(kode) != 4:
            raise ValueError(f"Kode akun tambahan tidak valid: {kode}")
        if kode in COA:
            raise ValueError(f"Kode akun {kode} sudah dipakai: {COA[kode][0]}")
        COA[kode] = (
            a["nama"], a.get("kelompok", "Lain"), a.get("saldo_normal", "D"),
            a.get("pos", a["nama"]), a.get("arus_kas", "operasi"),
        )
    return COA


def jenis_akun(kode):
    return {"1": "Aset", "2": "Liabilitas", "3": "Ekuitas",
            "4": "Pendapatan", "5": "HPP", "6": "Beban"}[kode[0]]


if __name__ == "__main__":
    for k, v in COA.items():
        print(k, v[2], v[0])
