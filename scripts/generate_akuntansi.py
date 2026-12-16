#!/usr/bin/env python3
"""
generate_akuntansi.py - Mesin pembukuan koperasi (KDMP dan koperasi umum).

Mengubah satu berkas JSON berisi data koperasi, saldo awal, dan daftar
transaksi harian menjadi satu workbook Excel lengkap:

  1. Info              identitas koperasi dan catatan kebijakan akuntansi
  2. Daftar_Akun       bagan akun (COA) yang dipakai
  3. Jurnal_Umum       semua jurnal, termasuk jurnal penutup pajak otomatis
  4. Buku_Besar        mutasi per akun dengan saldo berjalan
  5. Neraca_Saldo      saldo awal, mutasi, saldo akhir (rumus SUMIFS)
  6. Laporan_PHU       Perhitungan Hasil Usaha (laporan laba rugi koperasi)
  7. Posisi_Keuangan   neraca (aset = liabilitas + ekuitas)
  8. Perubahan_Ekuitas
  9. Arus_Kas          metode langsung, dari lawan akun kas/bank
 10. Pembagian_SHU     alokasi SHU sesuai persentase AD/ART
 11. SHU_Anggota       SHU jasa modal dan jasa usaha per anggota
 12. Simpanan_Anggota  buku simpanan pokok, wajib, sukarela per anggota
 13. Kinerja_Unit      pendapatan dan laba kotor per gerai/unit
 14. Rasio_Kesehatan   rasio permodalan, likuiditas, rentabilitas, efisiensi
 15. Cek_Kontrol       pemeriksaan keseimbangan (harus semua "OK")

Rumus Excel dipakai pada laporan utama sehingga pengguna dapat mengubah
saldo atau jurnal lalu laporan ikut berubah. Bila LibreOffice tersedia,
workbook dihitung ulang agar angka langsung tampil.

Cara pakai:
  python generate_akuntansi.py input.json -o Laporan_Keuangan.xlsx
  python generate_akuntansi.py --contoh > contoh.json   # cetak contoh input
  python generate_akuntansi.py input.json --ringkas      # ringkasan teks saja

Jenis transaksi yang dikenali (kunci "jenis"): lihat JENIS_TRANSAKSI di bawah
atau jalankan dengan --jenis. Transaksi yang tidak cocok dengan jenis mana pun
dapat dicatat sebagai {"jenis":"jurnal","baris":[{"akun":"6199","debit":X},
{"akun":"1101","kredit":X}]}.

Batasan yang perlu diketahui pengguna:
  - Ini alat bantu pembukuan, bukan pengganti akuntan atau audit.
  - Perhitungan pajak otomatis bersifat perkiraan (lihat bagian pajak di
    references/12-perpajakan-koperasi.md dan skill coretax-cdci).
  - Perlakuan hibah mengikuti pilihan pengguna; lihat references/09.

Hak cipta (c) 2026 Coach Dhimas Catalyst Institute (CDCI). Lisensi MIT.
"""

import argparse
import datetime as dt
import json
import os
import shutil
import subprocess
import sys
import tempfile
from collections import OrderedDict, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import coa_koperasi as C  # noqa: E402

try:
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter
except ImportError:  # pragma: no cover
    sys.exit("openpyxl belum terpasang: pip install openpyxl")

NAVY = "1F3864"
GOLD = "C9A227"
ABU = "F2F2F2"
FMT_RP = '#,##0;[Red](#,##0);"-"'
FMT_PCT = "0.00%"

UNIT_PERSEDIAAN = {"sembako": ("4101", "5101", "1108"),
                   "obat": ("4102", "5102", "1109"),
                   "apotek": ("4102", "5102", "1109"),
                   "saprodi": ("4103", "5103", "1110"),
                   "pupuk": ("4103", "5103", "1110"),
                   "lpg": ("4103", "5103", "1110")}
UNIT_JASA = {"klinik": "4104", "gudang": "4105", "cold_storage": "4105",
             "logistik": "4106", "fee": "4109", "komisi": "4109",
             "bersubsidi": "4109", "ppob": "4109", "lain": "4203"}
UNIT_LABEL = {"4101": "Gerai sembako", "4102": "Apotek/obat", "4103": "Sarana produksi",
              "4104": "Klinik desa", "4105": "Pergudangan/cold storage",
              "4106": "Logistik/distribusi", "4107": "Simpan pinjam",
              "4108": "Simpan pinjam", "4109": "Fee penyaluran/komisi"}
HPP_UNTUK = {"4101": "5101", "4102": "5102", "4103": "5103"}

JENIS_TRANSAKSI = {
    "simpanan_pokok": "Setoran simpanan pokok anggota. Kunci: jumlah, anggota_id, via (kas|bank)",
    "simpanan_wajib": "Setoran simpanan wajib. Kunci: jumlah, anggota_id, via",
    "simpanan_sukarela_setor": "Setoran simpanan sukarela. Kunci: jumlah, anggota_id, via",
    "simpanan_sukarela_tarik": "Penarikan simpanan sukarela. Kunci: jumlah, anggota_id, via",
    "simpanan_berjangka_setor": "Setoran simpanan berjangka. Kunci: jumlah, anggota_id, via",
    "keluar_anggota": "Pengembalian simpanan pokok+wajib anggota keluar. Kunci: pokok, wajib, anggota_id, via",
    "modal_penyertaan": "Penerimaan modal penyertaan. Kunci: jumlah, via",
    "hibah_diterima": "Hibah. Kunci: jumlah, perlakuan (ekuitas|pendapatan|ditangguhkan), bentuk (kas|aset), akun_aset",
    "pinjaman_bank_diterima": "Pencairan pinjaman bank. Kunci: jumlah, jangka (panjang|pendek), via",
    "angsuran_pinjaman_bank": "Bayar angsuran bank. Kunci: pokok, bunga, jangka, via",
    "pinjaman_lpdb_diterima": "Pencairan dana bergulir LPDB. Kunci: jumlah, via",
    "angsuran_lpdb": "Bayar angsuran LPDB. Kunci: pokok, jasa, via",
    "pembelian_persediaan": "Beli barang dagang. Kunci: unit (sembako|obat|saprodi), jumlah, cara (tunai|kredit), via",
    "bayar_utang_usaha": "Pelunasan utang pemasok. Kunci: jumlah, via",
    "penjualan": "Penjualan barang. Kunci: unit, jumlah, hpp, cara (tunai|kredit), anggota (true|false), anggota_id, via",
    "pendapatan_jasa": "Pendapatan jasa. Kunci: unit (klinik|gudang|logistik|fee|lain), jumlah, cara, anggota, via",
    "terima_piutang": "Pelunasan piutang usaha. Kunci: jumlah, anggota (true|false), via",
    "pinjaman_anggota_diberikan": "Pencairan pinjaman USP ke anggota. Kunci: jumlah, biaya_admin, anggota_id, via",
    "angsuran_pinjaman_anggota": "Angsuran pinjaman anggota. Kunci: pokok, jasa, anggota_id, via",
    "beban": "Pembayaran beban. Kunci: akun (kode 6xxx), jumlah, cara (tunai|terutang), via",
    "beli_aset_tetap": "Pembelian aset tetap. Kunci: akun (1301-1305), jumlah, cara (tunai|kredit), via",
    "penyusutan": "Penyusutan aset tetap. Kunci: jumlah",
    "penyisihan_pinjaman": "Cadangan kerugian pinjaman/piutang. Kunci: jumlah",
    "hapus_pinjaman": "Penghapusan pinjaman macet dari cadangan. Kunci: jumlah",
    "susut_persediaan": "Persediaan rusak/kedaluwarsa. Kunci: unit, jumlah",
    "bayar_jasa_simpanan": "Jasa simpanan sukarela anggota. Kunci: jumlah, pph (rupiah dipotong), via",
    "bayar_pajak": "Setor utang pajak. Kunci: jumlah, via",
    "beban_pajak": "Catat beban PPh secara manual. Kunci: jumlah, cara (tunai|terutang), via",
    "pendapatan_bunga_bank": "Jasa giro bank. Kunci: jumlah",
    "setor_bank": "Pindah kas ke bank. Kunci: jumlah",
    "tarik_bank": "Pindah bank ke kas. Kunci: jumlah",
    "bagi_shu_tahun_lalu": "Penetapan pembagian SHU tahun lalu sesuai RAT. Kunci: cadangan, anggota, pengurus, karyawan, pendidikan, sosial",
    "bayar_dana_shu": "Pembayaran dana SHU. Kunci: akun (2107-2111), jumlah, via",
    "jurnal": "Jurnal manual. Kunci: baris=[{akun, debit|kredit}]",
}


# --------------------------------------------------------------------------
# Pemrosesan transaksi menjadi jurnal
# --------------------------------------------------------------------------
class Pembukuan:
    def __init__(self, data):
        self.d = data
        self.koperasi = data.get("koperasi", {})
        C.tambah_akun(data.get("akun_tambahan"))
        self.jurnal = []          # list of dict baris jurnal
        self.peringatan = []
        self.simpanan = defaultdict(lambda: defaultdict(float))
        self.partisipasi = defaultdict(float)
        self.pend_anggota = 0.0
        self.pend_non_anggota = 0.0
        self._nomor = 0
        for a in data.get("anggota", []):
            aid = str(a.get("id", a.get("nama")))
            for k in ("simpanan_pokok", "simpanan_wajib", "simpanan_sukarela"):
                if a.get(k + "_awal"):
                    self.simpanan[aid][k] += float(a[k + "_awal"])
        self.saldo_awal = {str(k): float(v) for k, v in data.get("saldo_awal", {}).items()}
        for k in self.saldo_awal:
            if k not in C.COA:
                raise ValueError(f"Akun saldo awal {k} tidak ada di COA")

    # ---- util ----
    def _kas(self, t):
        return "1102" if str(t.get("via", "kas")).lower() == "bank" else "1101"

    def _tambah(self, t, baris, uraian_default):
        self._nomor += 1
        tgl = t.get("tanggal") or f"{self.tahun()}-12-31"
        nob = t.get("no_bukti") or f"JU-{self._nomor:04d}"
        ur = t.get("uraian") or uraian_default
        tot_d = round(sum(b.get("debit", 0) for b in baris), 2)
        tot_k = round(sum(b.get("kredit", 0) for b in baris), 2)
        if abs(tot_d - tot_k) > 0.5:
            raise ValueError(f"Jurnal tidak seimbang ({nob} {ur}): D {tot_d} K {tot_k}")
        for b in baris:
            akun = str(b["akun"])
            if akun not in C.COA:
                raise ValueError(f"Akun {akun} pada {nob} tidak ada di COA")
            if not b.get("debit") and not b.get("kredit"):
                continue
            self.jurnal.append({
                "tanggal": tgl, "no_bukti": nob, "uraian": ur, "akun": akun,
                "debit": round(float(b.get("debit", 0)), 2),
                "kredit": round(float(b.get("kredit", 0)), 2),
                "unit": t.get("unit", ""), "anggota_id": str(t.get("anggota_id", "") or ""),
            })

    def tahun(self):
        return int(self.koperasi.get("tahun_buku", dt.date.today().year))

    def _n(self, t, k, wajib=True):
        if k not in t:
            if wajib:
                raise ValueError(f"Transaksi {t.get('jenis')} butuh kunci '{k}': {t}")
            return 0.0
        return float(t[k])

    def _catat_partisipasi(self, t, nilai):
        """Pendapatan dari anggota menjadi dasar jasa usaha SHU."""
        if t.get("anggota") or t.get("anggota_id"):
            self.pend_anggota += nilai
            if t.get("anggota_id"):
                self.partisipasi[str(t["anggota_id"])] += nilai
        else:
            self.pend_non_anggota += nilai

    # ---- proses ----
    def proses(self):
        for t in sorted(self.d.get("transaksi", []), key=lambda x: x.get("tanggal", "")):
            j = t.get("jenis")
            fn = getattr(self, "_t_" + str(j), None)
            if fn is None:
                raise ValueError(f"Jenis transaksi tidak dikenal: {j}. Jalankan --jenis")
            fn(t)
        self._pajak_otomatis()
        s = self.saldo()
        for k in ("1101", "1102", "1108", "1109", "1110", "3101", "3102"):
            if s.get(k, 0) < -0.5:
                self.peringatan.append(
                    f"Saldo akhir {k} {C.COA[k][0]} negatif ({s[k]:,.0f}). Periksa kunci 'via' "
                    "(kas/bank), setor_bank/tarik_bank, atau HPP yang melebihi persediaan.")
        return self

    def _simpanan(self, t, akun, kunci, label, tarik=False):
        n = self._n(t, "jumlah")
        kas = self._kas(t)
        if tarik:
            self._tambah(t, [{"akun": akun, "debit": n}, {"akun": kas, "kredit": n}], label)
            n = -n
        else:
            self._tambah(t, [{"akun": kas, "debit": n}, {"akun": akun, "kredit": n}], label)
        if t.get("anggota_id"):
            self.simpanan[str(t["anggota_id"])][kunci] += n

    def _t_simpanan_pokok(self, t):
        self._simpanan(t, "3101", "simpanan_pokok", "Setoran simpanan pokok")

    def _t_simpanan_wajib(self, t):
        self._simpanan(t, "3102", "simpanan_wajib", "Setoran simpanan wajib")

    def _t_simpanan_sukarela_setor(self, t):
        self._simpanan(t, "2102", "simpanan_sukarela", "Setoran simpanan sukarela")

    def _t_simpanan_sukarela_tarik(self, t):
        self._simpanan(t, "2102", "simpanan_sukarela", "Penarikan simpanan sukarela", tarik=True)

    def _t_simpanan_berjangka_setor(self, t):
        self._simpanan(t, "2103", "simpanan_berjangka", "Setoran simpanan berjangka")

    def _t_keluar_anggota(self, t):
        p, w = self._n(t, "pokok", False), self._n(t, "wajib", False)
        kas = self._kas(t)
        self._tambah(t, [{"akun": "3101", "debit": p}, {"akun": "3102", "debit": w},
                         {"akun": kas, "kredit": p + w}], "Pengembalian simpanan anggota keluar")
        if t.get("anggota_id"):
            self.simpanan[str(t["anggota_id"])]["simpanan_pokok"] -= p
            self.simpanan[str(t["anggota_id"])]["simpanan_wajib"] -= w

    def _t_modal_penyertaan(self, t):
        n = self._n(t, "jumlah")
        self._tambah(t, [{"akun": self._kas(t), "debit": n}, {"akun": "3103", "kredit": n}],
                     "Penerimaan modal penyertaan")

    def _t_hibah_diterima(self, t):
        n = self._n(t, "jumlah")
        per = t.get("perlakuan", "ekuitas")
        kred = {"ekuitas": "3104", "pendapatan": "4202", "ditangguhkan": "2113"}.get(per)
        if not kred:
            raise ValueError("perlakuan hibah: ekuitas|pendapatan|ditangguhkan")
        deb = t.get("akun_aset") if t.get("bentuk") == "aset" else self._kas(t)
        self._tambah(t, [{"akun": str(deb), "debit": n}, {"akun": kred, "kredit": n}],
                     f"Penerimaan hibah ({per})")

    def _t_pinjaman_bank_diterima(self, t):
        n = self._n(t, "jumlah")
        akun = "2104" if t.get("jangka") == "pendek" else "2201"
        self._tambah(t, [{"akun": "1102", "debit": n}, {"akun": akun, "kredit": n}],
                     "Pencairan pinjaman bank")

    def _t_angsuran_pinjaman_bank(self, t):
        p, b = self._n(t, "pokok", False), self._n(t, "bunga", False)
        akun = "2104" if t.get("jangka") == "pendek" else "2201"
        self._tambah(t, [{"akun": akun, "debit": p}, {"akun": "6112", "debit": b},
                         {"akun": "1102" if t.get("via", "bank") == "bank" else "1101", "kredit": p + b}],
                     "Angsuran pinjaman bank")

    def _t_pinjaman_lpdb_diterima(self, t):
        n = self._n(t, "jumlah")
        self._tambah(t, [{"akun": "1102", "debit": n}, {"akun": "2202", "kredit": n}],
                     "Pencairan dana bergulir LPDB")

    def _t_angsuran_lpdb(self, t):
        p, b = self._n(t, "pokok", False), self._n(t, "jasa", False)
        self._tambah(t, [{"akun": "2202", "debit": p}, {"akun": "6112", "debit": b},
                         {"akun": "1102", "kredit": p + b}], "Angsuran dana bergulir LPDB")

    def _unit_persediaan(self, t):
        u = str(t.get("unit", "sembako")).lower()
        if u not in UNIT_PERSEDIAAN:
            raise ValueError(f"unit persediaan tidak dikenal: {u} (sembako|obat|saprodi)")
        return UNIT_PERSEDIAAN[u]

    def _t_pembelian_persediaan(self, t):
        _, _, sed = self._unit_persediaan(t)
        n = self._n(t, "jumlah")
        kred = "2101" if t.get("cara") == "kredit" else self._kas(t)
        self._tambah(t, [{"akun": sed, "debit": n}, {"akun": kred, "kredit": n}],
                     f"Pembelian persediaan {t.get('unit', 'sembako')}")

    def _t_bayar_utang_usaha(self, t):
        n = self._n(t, "jumlah")
        self._tambah(t, [{"akun": "2101", "debit": n}, {"akun": self._kas(t), "kredit": n}],
                     "Pembayaran utang usaha")

    def _t_penjualan(self, t):
        pend, hpp, sed = self._unit_persediaan(t)
        n, h = self._n(t, "jumlah"), self._n(t, "hpp", False)
        if h == 0:
            self.peringatan.append(f"Penjualan {t.get('no_bukti', '')} tanpa HPP: laba kotor akan terlalu tinggi.")
        if t.get("cara") == "kredit":
            deb = "1103" if (t.get("anggota") or t.get("anggota_id")) else "1104"
        else:
            deb = self._kas(t)
        baris = [{"akun": deb, "debit": n}, {"akun": pend, "kredit": n}]
        if h:
            baris += [{"akun": hpp, "debit": h}, {"akun": sed, "kredit": h}]
        self._tambah(t, baris, f"Penjualan {t.get('unit', 'sembako')}")
        self._catat_partisipasi(t, n)

    def _t_pendapatan_jasa(self, t):
        u = str(t.get("unit", "lain")).lower()
        akun = UNIT_JASA.get(u)
        if not akun:
            raise ValueError(f"unit jasa tidak dikenal: {u}")
        n = self._n(t, "jumlah")
        if t.get("cara") == "kredit":
            deb = "1103" if (t.get("anggota") or t.get("anggota_id")) else "1104"
        else:
            deb = self._kas(t)
        self._tambah(t, [{"akun": deb, "debit": n}, {"akun": akun, "kredit": n}],
                     f"Pendapatan jasa {u}")
        if akun != "4203":
            self._catat_partisipasi(t, n)

    def _t_terima_piutang(self, t):
        n = self._n(t, "jumlah")
        kred = "1103" if (t.get("anggota") or t.get("anggota_id")) else "1104"
        self._tambah(t, [{"akun": self._kas(t), "debit": n}, {"akun": kred, "kredit": n}],
                     "Penerimaan piutang usaha")

    def _t_pinjaman_anggota_diberikan(self, t):
        n, adm = self._n(t, "jumlah"), self._n(t, "biaya_admin", False)
        kas = self._kas(t)
        baris = [{"akun": "1105", "debit": n}, {"akun": kas, "kredit": n}]
        if adm:
            baris += [{"akun": kas, "debit": adm}, {"akun": "4108", "kredit": adm}]
        self._tambah(t, baris, "Pencairan pinjaman anggota (USP)")
        if adm:
            self._catat_partisipasi(t, adm)

    def _t_angsuran_pinjaman_anggota(self, t):
        p, j = self._n(t, "pokok", False), self._n(t, "jasa", False)
        self._tambah(t, [{"akun": self._kas(t), "debit": p + j}, {"akun": "1105", "kredit": p},
                         {"akun": "4107", "kredit": j}], "Angsuran pinjaman anggota")
        self._catat_partisipasi(dict(t, anggota=True), j)

    def _t_beban(self, t):
        akun, n = str(t["akun"]), self._n(t, "jumlah")
        if not akun.startswith("6") or akun == "6201":
            raise ValueError(f"akun beban harus 6xxx selain 6201: {akun}")
        kred = "2112" if t.get("cara") == "terutang" else self._kas(t)
        self._tambah(t, [{"akun": akun, "debit": n}, {"akun": kred, "kredit": n}],
                     C.COA[akun][0])

    def _t_beli_aset_tetap(self, t):
        akun, n = str(t["akun"]), self._n(t, "jumlah")
        if not akun.startswith("13") or akun == "1309":
            raise ValueError("akun aset tetap 1301-1305")
        kred = "2203" if t.get("cara") == "kredit" else self._kas(t)
        self._tambah(t, [{"akun": akun, "debit": n}, {"akun": kred, "kredit": n}],
                     f"Pembelian {C.COA[akun][0].lower()}")

    def _t_penyusutan(self, t):
        n = self._n(t, "jumlah")
        self._tambah(t, [{"akun": "6106", "debit": n}, {"akun": "1309", "kredit": n}],
                     "Penyusutan aset tetap")

    def _t_penyisihan_pinjaman(self, t):
        n = self._n(t, "jumlah")
        self._tambah(t, [{"akun": "6111", "debit": n}, {"akun": "1106", "kredit": n}],
                     "Penyisihan kerugian pinjaman")

    def _t_hapus_pinjaman(self, t):
        n = self._n(t, "jumlah")
        self._tambah(t, [{"akun": "1106", "debit": n}, {"akun": "1105", "kredit": n}],
                     "Penghapusan pinjaman macet")

    def _t_susut_persediaan(self, t):
        _, _, sed = self._unit_persediaan(t)
        n = self._n(t, "jumlah")
        self._tambah(t, [{"akun": "6116", "debit": n}, {"akun": sed, "kredit": n}],
                     "Persediaan rusak/kedaluwarsa")

    def _t_bayar_jasa_simpanan(self, t):
        n, pph = self._n(t, "jumlah"), self._n(t, "pph", False)
        baris = [{"akun": "6113", "debit": n}, {"akun": self._kas(t), "kredit": n - pph}]
        if pph:
            baris.append({"akun": "2106", "kredit": pph})
        self._tambah(t, baris, "Jasa simpanan anggota")

    def _t_bayar_pajak(self, t):
        n = self._n(t, "jumlah")
        self._tambah(t, [{"akun": "2106", "debit": n}, {"akun": self._kas(t), "kredit": n}],
                     "Penyetoran pajak")

    def _t_beban_pajak(self, t):
        n = self._n(t, "jumlah")
        kred = "2106" if t.get("cara", "terutang") == "terutang" else self._kas(t)
        self._tambah(t, [{"akun": "6201", "debit": n}, {"akun": kred, "kredit": n}],
                     "Beban pajak penghasilan")
        self._pajak_manual = True

    def _t_pendapatan_bunga_bank(self, t):
        n = self._n(t, "jumlah")
        self._tambah(t, [{"akun": "1102", "debit": n}, {"akun": "4201", "kredit": n}],
                     "Jasa giro bank")

    def _t_setor_bank(self, t):
        n = self._n(t, "jumlah")
        self._tambah(t, [{"akun": "1102", "debit": n}, {"akun": "1101", "kredit": n}], "Setor kas ke bank")

    def _t_tarik_bank(self, t):
        n = self._n(t, "jumlah")
        self._tambah(t, [{"akun": "1101", "debit": n}, {"akun": "1102", "kredit": n}], "Tarik bank ke kas")

    def _t_bagi_shu_tahun_lalu(self, t):
        pos = [("cadangan", "3201"), ("anggota", "2107"), ("pengurus", "2108"),
               ("karyawan", "2109"), ("pendidikan", "2110"), ("sosial", "2111")]
        baris, tot = [], 0.0
        for k, akun in pos:
            v = float(t.get(k, 0))
            if v:
                baris.append({"akun": akun, "kredit": v})
                tot += v
        baris.insert(0, {"akun": "3301", "debit": tot})
        self._tambah(t, baris, "Pembagian SHU tahun lalu sesuai keputusan RAT")

    def _t_bayar_dana_shu(self, t):
        akun, n = str(t["akun"]), self._n(t, "jumlah")
        self._tambah(t, [{"akun": akun, "debit": n}, {"akun": self._kas(t), "kredit": n}],
                     f"Pembayaran {C.COA[akun][0].lower()}")

    def _t_jurnal(self, t):
        self._tambah(t, t["baris"], "Jurnal umum")

    # ---- saldo dan pajak ----
    def saldo(self):
        """Saldo akhir per akun, positif = sisi saldo normal."""
        s = defaultdict(float)
        for k, v in self.saldo_awal.items():
            s[k] += v
        for b in self.jurnal:
            normal = C.COA[b["akun"]][2]
            s[b["akun"]] += (b["debit"] - b["kredit"]) if normal == "D" else (b["kredit"] - b["debit"])
        return s

    def _pajak_otomatis(self):
        pj = self.d.get("pajak", {"skema": "tidak_dihitung"})
        skema = pj.get("skema", "tidak_dihitung")
        if getattr(self, "_pajak_manual", False) or skema == "tidak_dihitung":
            self.info_pajak = {"skema": skema, "beban": 0, "catatan": "Pajak tidak dihitung otomatis."}
            return
        s = self.saldo()
        bruto = sum(v for k, v in s.items() if k.startswith("41"))
        if skema == "final_0_5":
            if bruto > 4_800_000_000:
                self.peringatan.append("Peredaran bruto melebihi Rp4,8 miliar: skema PPh final 0,5% tidak dapat dipakai (PP 55/2022 jo. PP 20/2026).")
            beban = round(0.005 * bruto)
            cat = ("PPh final 0,5% x peredaran bruto usaha (PP 55/2022 s.t.d.d. PP 20/2026). "
                   "Koperasi hanya boleh memakai skema ini 4 tahun pajak sejak terdaftar; "
                   "dalam praktik disetor bulanan, angka ini rekap setahun.")
        elif skema == "normal":
            shu_kotor = (sum(v for k, v in s.items() if k[0] == "4")
                         - sum(v for k, v in s.items() if k[0] in "56" and k != "6201"))
            pkp = max(0.0, shu_kotor + float(pj.get("koreksi_fiskal", 0)))
            if bruto <= 4_800_000_000:
                beban = 0.5 * 0.22 * pkp
            elif bruto <= 50_000_000_000:
                bagian = 4_800_000_000 / bruto
                beban = 0.22 * pkp * (bagian * 0.5 + (1 - bagian))
            else:
                beban = 0.22 * pkp
            beban = round(beban)
            cat = ("PPh Badan 22% dengan fasilitas Pasal 31E UU PPh (perkiraan). PKP = SHU sebelum pajak "
                   "+ koreksi_fiskal yang diinput. Rekonsiliasi fiskal lengkap: gunakan skill coretax-cdci.")
        else:
            raise ValueError("pajak.skema: tidak_dihitung|final_0_5|normal")
        if beban:
            self._tambah({"tanggal": f"{self.tahun()}-12-31", "no_bukti": "PJK-AKHIR"},
                         [{"akun": "6201", "debit": beban}, {"akun": "2106", "kredit": beban}],
                         "Beban PPh tahun berjalan (perhitungan otomatis)")
        self.info_pajak = {"skema": skema, "beban": beban, "bruto": bruto, "catatan": cat}


# --------------------------------------------------------------------------
# Penulisan workbook
# --------------------------------------------------------------------------
class Penulis:
    def __init__(self, pb):
        self.pb = pb
        self.wb = Workbook()
        self.wb.remove(self.wb.active)
        self.ns_row = {}           # kode akun -> baris di Neraca_Saldo
        self.ref = {}              # nama -> alamat sel penting
        thin = Side(style="thin", color="BFBFBF")
        self.border = Border(left=thin, right=thin, top=thin, bottom=thin)

    # ---- gaya ----
    def judul(self, ws, teks, sub=None, kol=6):
        k = self.pb.koperasi
        ws["A1"] = (k.get("nama") or "KOPERASI").upper()
        ws["A1"].font = Font(name="Cambria", bold=True, size=13, color=NAVY)
        ws["A2"] = teks
        ws["A2"].font = Font(name="Cambria", bold=True, size=12)
        ws["A3"] = sub or f"Untuk tahun buku yang berakhir 31 Desember {self.pb.tahun()} (dalam Rupiah)"
        ws["A3"].font = Font(name="Calibri", italic=True, size=10)
        ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=kol)
        ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=kol)
        ws.merge_cells(start_row=3, start_column=1, end_row=3, end_column=kol)
        return 5

    def header(self, ws, r, kolom):
        for i, h in enumerate(kolom, 1):
            c = ws.cell(row=r, column=i, value=h)
            c.font = Font(bold=True, color="FFFFFF", name="Calibri")
            c.fill = PatternFill("solid", fgColor=NAVY)
            c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            c.border = self.border

    def lebar(self, ws, lebar):
        for i, w in enumerate(lebar, 1):
            ws.column_dimensions[get_column_letter(i)].width = w

    def rp(self, c, bold=False):
        c.number_format = FMT_RP
        if bold:
            c.font = Font(bold=True)
        return c

    # ---- lembar ----
    def info(self):
        ws = self.wb.create_sheet("Info")
        k = self.pb.koperasi
        r = self.judul(ws, "INFORMASI KOPERASI DAN KEBIJAKAN AKUNTANSI", "Dihasilkan oleh skill koperasi-kdmp-cdci", 2)
        baris = [("Nama koperasi", k.get("nama", "")), ("Nomor badan hukum", k.get("badan_hukum", "")),
                 ("NIB / NPWP", f"{k.get('nib', '')} / {k.get('npwp', '')}"),
                 ("Alamat", k.get("alamat", "")),
                 ("Desa/Kelurahan", k.get("desa", "")), ("Kecamatan", k.get("kecamatan", "")),
                 ("Kabupaten/Kota", k.get("kabupaten", "")), ("Provinsi", k.get("provinsi", "")),
                 ("Jenis", k.get("jenis", "Koperasi Desa/Kelurahan Merah Putih (primer)")),
                 ("Tahun buku", self.pb.tahun()),
                 ("Jumlah anggota", len(self.pb.d.get("anggota", [])) or k.get("jumlah_anggota", "")),
                 ("Dihasilkan", dt.datetime.now().strftime("%d-%m-%Y %H:%M"))]
        for a, b in baris:
            ws.cell(row=r, column=1, value=a).font = Font(bold=True)
            ws.cell(row=r, column=2, value=b)
            r += 1
        r += 1
        ws.cell(row=r, column=1, value="Kebijakan akuntansi pokok").font = Font(bold=True, color=NAVY, size=12)
        r += 1
        kebijakan = [
            "Dasar penyusunan: SAK EP (berlaku 1 Januari 2025) dan Permenkop UKM 2/2024 tentang Kebijakan Akuntansi Koperasi; basis akrual, kecuali arus kas.",
            "Simpanan pokok dan simpanan wajib disajikan sebagai ekuitas; simpanan sukarela dan berjangka sebagai liabilitas.",
            "Persediaan dicatat dengan metode perpetual; HPP diakui saat penjualan sesuai nilai HPP yang diinput.",
            "Pinjaman yang diberikan disajikan bersih setelah cadangan kerugian penurunan nilai.",
            "Aset tetap disusutkan; jurnal penyusutan dimasukkan pengguna (garis lurus disarankan).",
            "Hibah dicatat sesuai pilihan perlakuan pada tiap transaksi (ekuitas, penghasilan, atau ditangguhkan). Lihat catatan risiko di references/09-akuntansi-sak-ep.md.",
            "SHU tahun berjalan = total pendapatan - HPP - beban - beban pajak. Pembagian SHU baru dijurnal setelah disahkan RAT tahun berikutnya.",
            f"Pajak: {self.pb.info_pajak.get('catatan', '')}",
            "Laporan ini alat bantu manajemen, bukan laporan auditan. Koperasi dengan kewajiban audit wajib menggunakan Akuntan Publik.",
        ]
        for t in kebijakan:
            ws.cell(row=r, column=1, value="•")
            c = ws.cell(row=r, column=2, value=t)
            c.alignment = Alignment(wrap_text=True, vertical="top")
            ws.row_dimensions[r].height = 30
            r += 1
        if self.pb.peringatan:
            r += 1
            ws.cell(row=r, column=1, value="Peringatan").font = Font(bold=True, color="C00000")
            r += 1
            for p in self.pb.peringatan:
                ws.cell(row=r, column=2, value=p).alignment = Alignment(wrap_text=True)
                r += 1
        self.lebar(ws, [24, 110])

    def daftar_akun(self):
        ws = self.wb.create_sheet("Daftar_Akun")
        r = self.judul(ws, "DAFTAR AKUN (CHART OF ACCOUNTS)", "Kerangka SAK EP dan Permenkop UKM 2/2024", 6)
        self.header(ws, r, ["Kode", "Nama akun", "Kelompok", "Saldo normal", "Pos laporan", "Arus kas"])
        for kode, v in sorted(C.COA.items()):
            r += 1
            for i, x in enumerate([kode, v[0], v[1], "Debit" if v[2] == "D" else "Kredit", v[3], v[4]], 1):
                ws.cell(row=r, column=i, value=x).border = self.border
        self.lebar(ws, [8, 55, 26, 12, 30, 12])

    def jurnal(self):
        ws = self.wb.create_sheet("Jurnal_Umum")
        r = self.judul(ws, "JURNAL UMUM", kol=9)
        self.header(ws, r, ["Tanggal", "No. bukti", "Uraian", "Kode akun", "Nama akun",
                            "Debit", "Kredit", "Unit", "ID anggota"])
        self.j_awal = r + 1
        for b in self.pb.jurnal:
            r += 1
            vals = [b["tanggal"], b["no_bukti"], b["uraian"], b["akun"], C.COA[b["akun"]][0],
                    b["debit"] or None, b["kredit"] or None, b["unit"], b["anggota_id"]]
            for i, x in enumerate(vals, 1):
                c = ws.cell(row=r, column=i, value=x)
                if i in (6, 7):
                    self.rp(c)
        self.j_akhir = max(r, self.j_awal)
        r += 1
        ws.cell(row=r, column=5, value="JUMLAH").font = Font(bold=True)
        self.rp(ws.cell(row=r, column=6, value=f"=SUM(F{self.j_awal}:F{self.j_akhir})"), True)
        self.rp(ws.cell(row=r, column=7, value=f"=SUM(G{self.j_awal}:G{self.j_akhir})"), True)
        self.ref["jurnal_total"] = (f"Jurnal_Umum!F{r}", f"Jurnal_Umum!G{r}")
        ws.freeze_panes = ws.cell(row=self.j_awal, column=1)
        self.lebar(ws, [11, 11, 44, 9, 40, 16, 16, 12, 11])

    def buku_besar(self):
        ws = self.wb.create_sheet("Buku_Besar")
        r = self.judul(ws, "BUKU BESAR", kol=7)
        per_akun = defaultdict(list)
        for b in self.pb.jurnal:
            per_akun[b["akun"]].append(b)
        akun_dipakai = sorted(set(per_akun) | {k for k, v in self.pb.saldo_awal.items() if v})
        for kode in akun_dipakai:
            nama, _, normal, _, _ = C.COA[kode]
            ws.cell(row=r, column=1, value=f"{kode}  {nama}").font = Font(bold=True, color=NAVY)
            ws.cell(row=r, column=6, value=f"Saldo normal: {'Debit' if normal == 'D' else 'Kredit'}")
            r += 1
            self.header(ws, r, ["Tanggal", "No. bukti", "Uraian", "Debit", "Kredit", "Saldo", ""])
            r += 1
            saldo = self.pb.saldo_awal.get(kode, 0.0)
            ws.cell(row=r, column=3, value="Saldo awal")
            self.rp(ws.cell(row=r, column=6, value=saldo))
            for b in per_akun.get(kode, []):
                r += 1
                saldo += (b["debit"] - b["kredit"]) if normal == "D" else (b["kredit"] - b["debit"])
                ws.cell(row=r, column=1, value=b["tanggal"])
                ws.cell(row=r, column=2, value=b["no_bukti"])
                ws.cell(row=r, column=3, value=b["uraian"])
                self.rp(ws.cell(row=r, column=4, value=b["debit"] or None))
                self.rp(ws.cell(row=r, column=5, value=b["kredit"] or None))
                self.rp(ws.cell(row=r, column=6, value=saldo))
            r += 2
        self.lebar(ws, [11, 11, 46, 16, 16, 18, 4])

    def neraca_saldo(self):
        ws = self.wb.create_sheet("Neraca_Saldo")
        r = self.judul(ws, "NERACA SALDO", kol=8)
        self.header(ws, r, ["Kode", "Nama akun", "Saldo normal", "Saldo awal",
                            "Mutasi debit", "Mutasi kredit", "Saldo akhir", "Sisi"])
        ja, jb = self.j_awal, self.j_akhir
        awal = r + 1
        for kode, v in sorted(C.COA.items()):
            r += 1
            self.ns_row[kode] = r
            ws.cell(row=r, column=1, value=kode)
            ws.cell(row=r, column=2, value=v[0])
            ws.cell(row=r, column=3, value=v[2])
            self.rp(ws.cell(row=r, column=4, value=self.pb.saldo_awal.get(kode, 0.0)))
            self.rp(ws.cell(row=r, column=5, value=f'=SUMIFS(Jurnal_Umum!$F${ja}:$F${jb},Jurnal_Umum!$D${ja}:$D${jb},A{r})'))
            self.rp(ws.cell(row=r, column=6, value=f'=SUMIFS(Jurnal_Umum!$G${ja}:$G${jb},Jurnal_Umum!$D${ja}:$D${jb},A{r})'))
            if v[2] == "D":
                f = f"=D{r}+E{r}-F{r}"
            else:
                f = f"=D{r}+F{r}-E{r}"
            self.rp(ws.cell(row=r, column=7, value=f))
            ws.cell(row=r, column=8, value=f'=IF(G{r}=0,"",IF(C{r}="D",IF(G{r}>0,"Debit","Kredit"),IF(G{r}>0,"Kredit","Debit")))')
        akhir = r
        r += 2
        ws.cell(row=r, column=2, value="Total saldo debit").font = Font(bold=True)
        self.rp(ws.cell(row=r, column=7, value=f'=SUMIFS(G{awal}:G{akhir},C{awal}:C{akhir},"D")+0'), True)
        r += 1
        ws.cell(row=r, column=2, value="Total saldo kredit").font = Font(bold=True)
        self.rp(ws.cell(row=r, column=7, value=f'=SUMIFS(G{awal}:G{akhir},C{awal}:C{akhir},"K")+0'), True)
        self.ref["ns_debit"] = f"Neraca_Saldo!G{r - 1}"
        self.ref["ns_kredit"] = f"Neraca_Saldo!G{r}"
        ws.freeze_panes = ws.cell(row=awal, column=3)
        self.lebar(ws, [8, 52, 8, 16, 16, 16, 18, 9])

    def s(self, kode):
        return f"Neraca_Saldo!$G${self.ns_row[kode]}"

    def _baris_akun(self, ws, r, kode, kol_nilai=3, minus=False):
        ws.cell(row=r, column=1, value=f"   {C.COA[kode][0]}")
        ws.cell(row=r, column=2, value=kode).font = Font(color="808080", size=9)
        self.rp(ws.cell(row=r, column=kol_nilai, value=f"={'-' if minus else ''}{self.s(kode)}"))

    def phu(self):
        ws = self.wb.create_sheet("Laporan_PHU")
        r = self.judul(ws, "LAPORAN PERHITUNGAN HASIL USAHA (PHU)", kol=4)
        kodes = sorted(C.COA)

        def blok(judul, prefix_pred, label_total):
            nonlocal r
            ws.cell(row=r, column=1, value=judul).font = Font(bold=True, color=NAVY)
            r += 1
            a = r
            for k in kodes:
                if prefix_pred(k):
                    self._baris_akun(ws, r, k)
                    r += 1
            b = r - 1
            ws.cell(row=r, column=1, value=label_total).font = Font(bold=True)
            c = ws.cell(row=r, column=4, value=f"=SUM(C{a}:C{b})" if b >= a else 0)
            self.rp(c, True)
            r += 2
            return f"D{r - 2}"

        pu = blok("PENDAPATAN USAHA", lambda k: k.startswith("41"), "Jumlah pendapatan usaha")
        hpp = blok("HARGA POKOK PENJUALAN", lambda k: k.startswith("5"), "Jumlah harga pokok penjualan")
        ws.cell(row=r, column=1, value="HASIL USAHA KOTOR").font = Font(bold=True)
        self.rp(ws.cell(row=r, column=4, value=f"={pu}-{hpp}"), True)
        kotor = f"D{r}"
        r += 2
        bu = blok("BEBAN USAHA DAN BEBAN KEUANGAN",
                  lambda k: k.startswith("6") and k not in ("6201",) and C.COA[k][1] != "Beban Lain",
                  "Jumlah beban usaha dan keuangan")
        ws.cell(row=r, column=1, value="HASIL USAHA BERSIH OPERASIONAL").font = Font(bold=True)
        self.rp(ws.cell(row=r, column=4, value=f"={kotor}-{bu}"), True)
        ops = f"D{r}"
        r += 2
        pl = blok("PENDAPATAN LAIN", lambda k: k.startswith("42"), "Jumlah pendapatan lain")
        bl = blok("BEBAN LAIN", lambda k: k.startswith("6") and C.COA[k][1] == "Beban Lain", "Jumlah beban lain")
        ws.cell(row=r, column=1, value="SHU SEBELUM PAJAK").font = Font(bold=True)
        self.rp(ws.cell(row=r, column=4, value=f"={ops}+{pl}-{bl}"), True)
        sbp = f"D{r}"
        r += 1
        ws.cell(row=r, column=1, value="   Beban pajak penghasilan")
        self.rp(ws.cell(row=r, column=4, value=f"={self.s('6201')}"))
        r += 1
        c1 = ws.cell(row=r, column=1, value="SISA HASIL USAHA (SHU) TAHUN BERJALAN")
        c1.font = Font(bold=True, color="FFFFFF")
        c1.fill = PatternFill("solid", fgColor=NAVY)
        c = ws.cell(row=r, column=4, value=f"={sbp}-D{r - 1}")
        self.rp(c, True)
        c.fill = PatternFill("solid", fgColor=GOLD)
        self.ref["shu"] = f"Laporan_PHU!$D${r}"
        self.ref["shu_sbp"] = f"Laporan_PHU!${sbp[0]}${sbp[1:]}"
        self.ref["pend_usaha"] = f"Laporan_PHU!${pu[0]}${pu[1:]}"
        self.ref["beban_usaha"] = f"Laporan_PHU!${bu[0]}${bu[1:]}"
        self.ref["hpp"] = f"Laporan_PHU!${hpp[0]}${hpp[1:]}"
        r += 2
        ws.cell(row=r, column=1, value="Informasi partisipasi anggota (jatidiri koperasi)").font = Font(bold=True, color=NAVY)
        r += 1
        ws.cell(row=r, column=1, value="   Pendapatan dari transaksi dengan anggota")
        self.rp(ws.cell(row=r, column=3, value=round(self.pb.pend_anggota)))
        self.ref["pend_anggota"] = f"Laporan_PHU!$C${r}"
        r += 1
        ws.cell(row=r, column=1, value="   Pendapatan dari non-anggota")
        self.rp(ws.cell(row=r, column=3, value=round(self.pb.pend_non_anggota)))
        self.lebar(ws, [52, 8, 18, 20])

    def posisi(self):
        ws = self.wb.create_sheet("Posisi_Keuangan")
        r = self.judul(ws, "LAPORAN POSISI KEUANGAN (NERACA)",
                       f"Per 31 Desember {self.pb.tahun()} (dalam Rupiah)", 4)
        kodes = sorted(C.COA)

        def blok(judul, pred, label, minus_pred=lambda k: C.COA[k][2] != C.COA[k][2]):
            nonlocal r
            ws.cell(row=r, column=1, value=judul).font = Font(bold=True, color=NAVY)
            r += 1
            a = r
            for k in kodes:
                if pred(k):
                    self._baris_akun(ws, r, k, minus=minus_pred(k))
                    r += 1
            b = r - 1
            ws.cell(row=r, column=1, value=label).font = Font(bold=True)
            self.rp(ws.cell(row=r, column=4, value=f"=SUM(C{a}:C{b})" if b >= a else 0), True)
            r += 2
            return f"D{r - 2}"

        aset_minus = lambda k: C.COA[k][2] == "K"  # akun kontra aset dikurangkan
        al = blok("ASET LANCAR", lambda k: C.COA[k][1] == "Aset Lancar", "Jumlah aset lancar", aset_minus)
        inv = blok("INVESTASI", lambda k: C.COA[k][1] == "Investasi", "Jumlah investasi", aset_minus)
        at = blok("ASET TETAP", lambda k: C.COA[k][1] == "Aset Tetap", "Jumlah aset tetap (neto)", aset_minus)
        ala = blok("ASET LAIN", lambda k: C.COA[k][1] == "Aset Lain", "Jumlah aset lain", aset_minus)
        c = ws.cell(row=r, column=1, value="JUMLAH ASET")
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor=NAVY)
        self.rp(ws.cell(row=r, column=4, value=f"={al}+{inv}+{at}+{ala}"), True)
        self.ref["aset"] = f"Posisi_Keuangan!$D${r}"
        self.ref["aset_lancar"] = f"Posisi_Keuangan!${al[0]}${al[1:]}"
        r += 2
        kl = blok("LIABILITAS JANGKA PENDEK", lambda k: C.COA[k][1] == "Liabilitas Jangka Pendek",
                  "Jumlah liabilitas jangka pendek", lambda k: C.COA[k][2] == "D")
        kp = blok("LIABILITAS JANGKA PANJANG", lambda k: C.COA[k][1] == "Liabilitas Jangka Panjang",
                  "Jumlah liabilitas jangka panjang", lambda k: C.COA[k][2] == "D")
        self.ref["kl"] = f"Posisi_Keuangan!${kl[0]}${kl[1:]}"
        ws.cell(row=r, column=1, value="EKUITAS").font = Font(bold=True, color=NAVY)
        r += 1
        a = r
        for k in kodes:
            if C.COA[k][1] == "Ekuitas":
                self._baris_akun(ws, r, k)
                r += 1
        ws.cell(row=r, column=1, value="   SHU tahun berjalan")
        ws.cell(row=r, column=2, value="3302").font = Font(color="808080", size=9)
        self.rp(ws.cell(row=r, column=3, value=f"={self.ref['shu']}"))
        b = r
        r += 1
        ws.cell(row=r, column=1, value="Jumlah ekuitas").font = Font(bold=True)
        self.rp(ws.cell(row=r, column=4, value=f"=SUM(C{a}:C{b})"), True)
        ek = f"D{r}"
        self.ref["ekuitas"] = f"Posisi_Keuangan!$D${r}"
        r += 2
        c = ws.cell(row=r, column=1, value="JUMLAH LIABILITAS DAN EKUITAS")
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor=NAVY)
        self.rp(ws.cell(row=r, column=4, value=f"={kl}+{kp}+{ek}"), True)
        self.ref["pasiva"] = f"Posisi_Keuangan!$D${r}"
        self.lebar(ws, [52, 8, 18, 20])

    def ekuitas(self):
        ws = self.wb.create_sheet("Perubahan_Ekuitas")
        r = self.judul(ws, "LAPORAN PERUBAHAN EKUITAS", kol=5)
        self.header(ws, r, ["Komponen", "Saldo awal", "Penambahan", "Pengurangan", "Saldo akhir"])
        ja, jb = self.j_awal, self.j_akhir
        a = r + 1
        for k in [k for k in sorted(C.COA) if C.COA[k][1] == "Ekuitas"]:
            r += 1
            ws.cell(row=r, column=1, value=C.COA[k][0])
            self.rp(ws.cell(row=r, column=2, value=self.pb.saldo_awal.get(k, 0.0)))
            self.rp(ws.cell(row=r, column=3, value=f'=SUMIFS(Jurnal_Umum!$G${ja}:$G${jb},Jurnal_Umum!$D${ja}:$D${jb},"{k}")'))
            self.rp(ws.cell(row=r, column=4, value=f'=SUMIFS(Jurnal_Umum!$F${ja}:$F${jb},Jurnal_Umum!$D${ja}:$D${jb},"{k}")'))
            self.rp(ws.cell(row=r, column=5, value=f"=B{r}+C{r}-D{r}"))
        r += 1
        ws.cell(row=r, column=1, value="SHU tahun berjalan")
        self.rp(ws.cell(row=r, column=3, value=f"={self.ref['shu']}"))
        self.rp(ws.cell(row=r, column=5, value=f"=B{r}+C{r}-D{r}"))
        r += 1
        ws.cell(row=r, column=1, value="JUMLAH EKUITAS").font = Font(bold=True)
        for col in "BCDE":
            self.rp(ws[f"{col}{r}"], True).value = f"=SUM({col}{a}:{col}{r - 1})"
        self.ref["ekuitas_lpe"] = f"Perubahan_Ekuitas!$E${r}"
        self.lebar(ws, [46, 16, 16, 16, 18])

    def arus_kas(self):
        """Metode langsung: setiap baris jurnal non-kas dalam bukti yang
        menyentuh kas diklasifikasi menurut lawan akunnya."""
        ws = self.wb.create_sheet("Arus_Kas")
        r = self.judul(ws, "LAPORAN ARUS KAS (METODE LANGSUNG)", kol=3)
        per_bukti = defaultdict(list)
        for b in self.pb.jurnal:
            per_bukti[b["no_bukti"]].append(b)
        kat = {"operasi": defaultdict(float), "investasi": defaultdict(float), "pendanaan": defaultdict(float)}
        for nob, baris in per_bukti.items():
            kas = sum(b["debit"] - b["kredit"] for b in baris if b["akun"] in C.KAS_AKUN)
            if abs(kas) < 0.5:
                continue
            lawan = [b for b in baris if b["akun"] not in C.KAS_AKUN]
            # Pasangan HPP-persediaan dalam bukti penjualan saling meniadakan
            # dan bukan arus kas, jadi keduanya dikeluarkan.
            if any(b["akun"].startswith("5") for b in lawan):
                lawan = [b for b in lawan if not (b["akun"].startswith("5")
                                                  or b["akun"] in ("1108", "1109", "1110"))]
            for b in lawan:
                porsi = b["kredit"] - b["debit"]   # positif = sumber kas
                kategori = C.COA[b["akun"]][4]
                if kategori == "kas":
                    continue
                label = self._label_arus(b["akun"], porsi)
                kat[kategori][label] += porsi
        judul = {"operasi": "ARUS KAS DARI AKTIVITAS OPERASI",
                 "investasi": "ARUS KAS DARI AKTIVITAS INVESTASI",
                 "pendanaan": "ARUS KAS DARI AKTIVITAS PENDANAAN"}
        total_sel = []
        for k in ("operasi", "investasi", "pendanaan"):
            ws.cell(row=r, column=1, value=judul[k]).font = Font(bold=True, color=NAVY)
            r += 1
            a = r
            for label, v in sorted(kat[k].items(), key=lambda x: -x[1]):
                ws.cell(row=r, column=1, value=f"   {label}")
                self.rp(ws.cell(row=r, column=2, value=round(v)))
                r += 1
            ws.cell(row=r, column=1, value=f"Arus kas neto dari aktivitas {k}").font = Font(bold=True)
            self.rp(ws.cell(row=r, column=3, value=f"=SUM(B{a}:B{r - 1})" if r > a else 0), True)
            total_sel.append(f"C{r}")
            r += 2
        ws.cell(row=r, column=1, value="KENAIKAN (PENURUNAN) KAS DAN SETARA KAS").font = Font(bold=True)
        self.rp(ws.cell(row=r, column=3, value="=" + "+".join(total_sel)), True)
        naik = r
        r += 1
        ws.cell(row=r, column=1, value="Kas dan setara kas awal tahun")
        awal = sum(self.pb.saldo_awal.get(k, 0) for k in C.KAS_AKUN)
        self.rp(ws.cell(row=r, column=3, value=awal))
        r += 1
        ws.cell(row=r, column=1, value="KAS DAN SETARA KAS AKHIR TAHUN").font = Font(bold=True)
        self.rp(ws.cell(row=r, column=3, value=f"=C{naik}+C{naik + 1}"), True)
        self.ref["kas_akhir_ak"] = f"Arus_Kas!$C${r}"
        r += 2
        ws.cell(row=r, column=1, value="Catatan: simpanan sukarela/berjangka dan pinjaman kepada anggota diklasifikasi sebagai aktivitas operasi karena merupakan kegiatan usaha pokok unit simpan pinjam.").alignment = Alignment(wrap_text=True)
        ws.row_dimensions[r].height = 30
        self.lebar(ws, [70, 18, 20])

    @staticmethod
    def _label_arus(akun, porsi):
        nama = C.COA[akun][0]
        g = akun[:2]
        if akun[0] == "4":
            return "Penerimaan dari pendapatan usaha dan lain-lain"
        if akun[0] in "56":
            if akun == "6201":
                return "Pembayaran pajak penghasilan"
            if akun in ("6112", "6113"):
                return "Pembayaran bunga/jasa pinjaman dan simpanan"
            if akun in ("6101", "6102"):
                return "Pembayaran kepada karyawan, pengelola, dan pengurus"
            return "Pembayaran beban operasional"
        if akun in ("1103", "1104", "1107"):
            return "Penerimaan (pemberian) piutang usaha"
        if akun in ("1105", "1106"):
            return "Penyaluran dan pengembalian pinjaman anggota (neto)"
        if akun in ("1108", "1109", "1110"):
            return "Pembayaran kepada pemasok (pembelian persediaan)"
        if akun == "2101":
            return "Pembayaran kepada pemasok (utang usaha)"
        if akun in ("2102", "2103"):
            return "Penerimaan (penarikan) simpanan sukarela/berjangka anggota"
        if akun == "2106":
            return "Pembayaran pajak"
        if g == "13" or g == "14":
            return "Perolehan aset tetap dan aset lain"
        if g == "12":
            return "Penempatan investasi"
        if akun in ("3101", "3102"):
            return "Penerimaan (pengembalian) simpanan pokok dan wajib"
        if akun in ("3103",):
            return "Penerimaan modal penyertaan"
        if akun in ("3104", "2113"):
            return "Penerimaan hibah"
        if akun in ("2104", "2201", "2202", "2203"):
            return "Penerimaan (pembayaran) pinjaman bank/LPDB"
        if akun.startswith("21") and akun in ("2107", "2108", "2109", "2110", "2111"):
            return "Pembayaran SHU dan dana-dana SHU"
        return nama

    def pembagian_shu(self):
        ws = self.wb.create_sheet("Pembagian_SHU")
        r = self.judul(ws, "RENCANA PEMBAGIAN SHU", "Persentase sesuai AD/ART; final setelah disahkan RAT", 4)
        alok = self.pb.d.get("pembagian_shu") or {
            "cadangan": 40, "jasa_modal": 20, "jasa_usaha": 20, "pengurus_pengawas": 5,
            "karyawan": 5, "pendidikan": 5, "sosial": 5}
        tot = sum(alok.values())
        if abs(tot - 100) > 0.001:
            raise ValueError(f"Persentase pembagian_shu harus 100, sekarang {tot}")
        ws.cell(row=r, column=1, value="SHU tahun berjalan").font = Font(bold=True)
        self.rp(ws.cell(row=r, column=3, value=f"={self.ref['shu']}"), True)
        shu_cell = f"C{r}"
        r += 2
        self.header(ws, r, ["Pos alokasi", "Persentase", "Jumlah (Rp)", "Akun tujuan"])
        label = {"cadangan": ("Dana cadangan", "3201"), "jasa_modal": ("Jasa modal anggota", "2107"),
                 "jasa_usaha": ("Jasa usaha anggota", "2107"),
                 "pengurus_pengawas": ("Dana pengurus dan pengawas", "2108"),
                 "karyawan": ("Dana karyawan", "2109"), "pendidikan": ("Dana pendidikan", "2110"),
                 "sosial": ("Dana sosial/pembangunan daerah kerja", "2111")}
        a = r + 1
        for k, v in alok.items():
            r += 1
            nm, akun = label.get(k, (k.replace("_", " ").title(), ""))
            ws.cell(row=r, column=1, value=nm)
            c = ws.cell(row=r, column=2, value=v / 100)
            c.number_format = FMT_PCT
            self.rp(ws.cell(row=r, column=3, value=f"=MAX(0,${shu_cell[0]}${shu_cell[1:]})*B{r}"))
            ws.cell(row=r, column=4, value=akun)
            if k == "jasa_modal":
                self.ref["pool_modal"] = f"Pembagian_SHU!$C${r}"
            if k == "jasa_usaha":
                self.ref["pool_usaha"] = f"Pembagian_SHU!$C${r}"
        r += 1
        ws.cell(row=r, column=1, value="JUMLAH").font = Font(bold=True)
        ws.cell(row=r, column=2, value=f"=SUM(B{a}:B{r - 1})").number_format = FMT_PCT
        self.rp(ws.cell(row=r, column=3, value=f"=SUM(C{a}:C{r - 1})"), True)
        r += 2
        cat = ("Catatan: bila SHU negatif (rugi), tidak ada pembagian; kerugian ditutup dengan cadangan "
               "sesuai AD/ART dan keputusan RAT. Jurnal pembagian dibuat tahun berikutnya dengan jenis "
               "'bagi_shu_tahun_lalu' setelah RAT mengesahkan.")
        ws.cell(row=r, column=1, value=cat).alignment = Alignment(wrap_text=True)
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4)
        ws.row_dimensions[r].height = 45
        self.lebar(ws, [42, 12, 20, 12])

    def _anggota(self):
        """Gabungkan data anggota dari input dan akumulasi transaksi."""
        out = OrderedDict()
        for a in self.pb.d.get("anggota", []):
            aid = str(a.get("id", a.get("nama")))
            out[aid] = {"id": aid, "nama": a.get("nama", aid)}
        for aid in list(self.pb.simpanan) + list(self.pb.partisipasi):
            out.setdefault(aid, {"id": aid, "nama": aid})
        for aid, x in out.items():
            src = next((a for a in self.pb.d.get("anggota", []) if str(a.get("id", a.get("nama"))) == aid), {})
            sp = self.pb.simpanan[aid]
            x["pokok"] = sp.get("simpanan_pokok", 0.0)
            x["wajib"] = sp.get("simpanan_wajib", 0.0)
            x["sukarela"] = sp.get("simpanan_sukarela", 0.0)
            x["transaksi"] = float(src.get("transaksi", 0)) + self.pb.partisipasi.get(aid, 0.0)
        return list(out.values())

    def simpanan_anggota(self):
        ws = self.wb.create_sheet("Simpanan_Anggota")
        r = self.judul(ws, "BUKU SIMPANAN ANGGOTA", f"Saldo per 31 Desember {self.pb.tahun()}", 6)
        self.header(ws, r, ["ID", "Nama anggota", "Simpanan pokok", "Simpanan wajib", "Simpanan sukarela", "Jumlah"])
        a = r + 1
        for x in self._anggota():
            r += 1
            ws.cell(row=r, column=1, value=x["id"])
            ws.cell(row=r, column=2, value=x["nama"])
            self.rp(ws.cell(row=r, column=3, value=x["pokok"]))
            self.rp(ws.cell(row=r, column=4, value=x["wajib"]))
            self.rp(ws.cell(row=r, column=5, value=x["sukarela"]))
            self.rp(ws.cell(row=r, column=6, value=f"=SUM(C{r}:E{r})"))
        r += 1
        ws.cell(row=r, column=2, value="JUMLAH").font = Font(bold=True)
        for col in "CDEF":
            self.rp(ws[f"{col}{r}"], True).value = f"=SUM({col}{a}:{col}{r - 1})"
        self.ref["simp_pokok_buku"] = f"Simpanan_Anggota!$C${r}"
        self.ref["simp_wajib_buku"] = f"Simpanan_Anggota!$D${r}"
        r += 2
        ws.cell(row=r, column=1, value="Bandingkan jumlah kolom dengan saldo akun 3101 dan 3102 pada Neraca_Saldo (lihat Cek_Kontrol). Selisih berarti ada setoran tanpa ID anggota.").alignment = Alignment(wrap_text=True)
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
        self.lebar(ws, [10, 34, 17, 17, 17, 18])

    def shu_anggota(self):
        ws = self.wb.create_sheet("SHU_Anggota")
        r = self.judul(ws, "PEMBAGIAN SHU PER ANGGOTA",
                       "Jasa modal sebanding simpanan pokok+wajib; jasa usaha sebanding transaksi dengan koperasi", 7)
        self.header(ws, r, ["ID", "Nama anggota", "Simpanan pokok+wajib", "Transaksi dengan koperasi",
                            "SHU jasa modal", "SHU jasa usaha", "Jumlah SHU"])
        ang = self._anggota()
        a = r + 1
        b = a + len(ang) - 1
        for x in ang:
            r += 1
            ws.cell(row=r, column=1, value=x["id"])
            ws.cell(row=r, column=2, value=x["nama"])
            self.rp(ws.cell(row=r, column=3, value=x["pokok"] + x["wajib"]))
            self.rp(ws.cell(row=r, column=4, value=round(x["transaksi"])))
            pm, pu = self.ref.get("pool_modal", "0"), self.ref.get("pool_usaha", "0")
            self.rp(ws.cell(row=r, column=5, value=f"=IF(SUM($C${a}:$C${b})=0,0,{pm}*C{r}/SUM($C${a}:$C${b}))"))
            self.rp(ws.cell(row=r, column=6, value=f"=IF(SUM($D${a}:$D${b})=0,0,{pu}*D{r}/SUM($D${a}:$D${b}))"))
            self.rp(ws.cell(row=r, column=7, value=f"=E{r}+F{r}"))
        r += 1
        ws.cell(row=r, column=2, value="JUMLAH").font = Font(bold=True)
        for col in "CDEFG":
            self.rp(ws[f"{col}{r}"], True).value = f"=SUM({col}{a}:{col}{r - 1})" if ang else 0
        r += 2
        ws.cell(row=r, column=1, value=("Transaksi anggota diakumulasi otomatis dari transaksi bertanda anggota_id "
                                        "(penjualan, jasa, administrasi dan jasa pinjaman) ditambah kunci 'transaksi' "
                                        "pada data anggota. PPh atas SHU yang dibagikan ke anggota: lihat references/12.")
                ).alignment = Alignment(wrap_text=True)
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=7)
        ws.row_dimensions[r].height = 45
        self.lebar(ws, [10, 30, 18, 20, 16, 16, 16])

    def kinerja_unit(self):
        ws = self.wb.create_sheet("Kinerja_Unit")
        r = self.judul(ws, "KINERJA PER GERAI/UNIT USAHA", kol=5)
        self.header(ws, r, ["Unit usaha", "Pendapatan", "HPP", "Laba kotor", "Margin kotor"])
        unit = OrderedDict()
        for kode in sorted(C.COA):
            if kode.startswith("41"):
                unit.setdefault(UNIT_LABEL.get(kode, C.COA[kode][0]), []).append(kode)
        a = r + 1
        for label, kodes in unit.items():
            r += 1
            ws.cell(row=r, column=1, value=label)
            self.rp(ws.cell(row=r, column=2, value="=" + "+".join(self.s(k) for k in kodes)))
            hpps = [HPP_UNTUK[k] for k in kodes if k in HPP_UNTUK]
            self.rp(ws.cell(row=r, column=3, value="=" + "+".join(self.s(k) for k in hpps) if hpps else 0))
            self.rp(ws.cell(row=r, column=4, value=f"=B{r}-C{r}"))
            ws.cell(row=r, column=5, value=f"=IF(B{r}=0,0,D{r}/B{r})").number_format = FMT_PCT
        r += 1
        ws.cell(row=r, column=1, value="JUMLAH").font = Font(bold=True)
        for col in "BCD":
            self.rp(ws[f"{col}{r}"], True).value = f"=SUM({col}{a}:{col}{r - 1})"
        ws.cell(row=r, column=5, value=f"=IF(B{r}=0,0,D{r}/B{r})").number_format = FMT_PCT
        r += 2
        ws.cell(row=r, column=1, value="Beban usaha belum dialokasikan per unit. Untuk laba bersih per gerai, gunakan akun tambahan per unit atau kolom 'unit' di jurnal lalu saring di Jurnal_Umum.").alignment = Alignment(wrap_text=True)
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5)
        ws.row_dimensions[r].height = 30
        self.lebar(ws, [32, 18, 18, 18, 14])

    def rasio(self):
        ws = self.wb.create_sheet("Rasio_Kesehatan")
        r = self.judul(ws, "RASIO KEUANGAN DAN INDIKASI KESEHATAN",
                       "Acuan umum untuk manajemen; penilaian kesehatan resmi mengikuti ketentuan Kementerian Koperasi", 5)
        self.header(ws, r, ["Aspek", "Rasio", "Nilai", "Acuan sehat (umum)", "Status"])
        pk = self.pb.d.get("pinjaman_bermasalah", 0)
        R = self.ref
        ek = R["ekuitas"]
        rows = [
            ("Permodalan", "Modal sendiri / total aset", f"=IF({R['aset']}=0,0,{ek}/{R['aset']})", ">= 20%", 0.20, ">="),
            ("Permodalan", "Modal sendiri / pinjaman diberikan berisiko",
             f"=IF({self.s('1105')}=0,\"n/a\",{ek}/{self.s('1105')})", ">= 8% (USP)", 0.08, ">="),
            ("Likuiditas", "Aset lancar / liabilitas jangka pendek", f"=IF({R['kl']}=0,\"n/a\",{R['aset_lancar']}/{R['kl']})", "125% - 200%", 1.25, ">="),
            ("Likuiditas", "Kas dan bank / liabilitas jangka pendek",
             f"=IF({R['kl']}=0,\"n/a\",({self.s('1101')}+{self.s('1102')})/{R['kl']})", "10% - 20%", 0.10, ">="),
            ("Kualitas aset", "Pinjaman bermasalah / pinjaman diberikan (NPL)",
             f"=IF({self.s('1105')}=0,\"n/a\",{pk}/{self.s('1105')})", "<= 5%", 0.05, "<="),
            ("Rentabilitas", "SHU sebelum pajak / total aset (ROA)", f"=IF({R['aset']}=0,0,{R['shu_sbp']}/{R['aset']})", ">= 5%", 0.05, ">="),
            ("Rentabilitas", "SHU bersih / modal sendiri (ROE)", f"=IF({ek}=0,0,{R['shu']}/{ek})", ">= 10%", 0.10, ">="),
            ("Efisiensi", "Beban usaha dan keuangan / pendapatan usaha",
             f"=IF({R['pend_usaha']}=0,0,{R['beban_usaha']}/{R['pend_usaha']})", "<= 85%", 0.85, "<="),
            ("Efisiensi", "Margin laba kotor", f"=IF({R['pend_usaha']}=0,0,({R['pend_usaha']}-{R['hpp']})/{R['pend_usaha']})", ">= 10% (dagang)", 0.10, ">="),
            ("Jatidiri", "Partisipasi bruto anggota / total pendapatan usaha",
             f"=IF({R['pend_usaha']}=0,0,{R['pend_anggota']}/{R['pend_usaha']})", ">= 50%", 0.50, ">="),
        ]
        for asp, nm, f, acuan, batas, op in rows:
            r += 1
            ws.cell(row=r, column=1, value=asp)
            ws.cell(row=r, column=2, value=nm)
            c = ws.cell(row=r, column=3, value=f)
            c.number_format = FMT_PCT
            ws.cell(row=r, column=4, value=acuan)
            ws.cell(row=r, column=5, value=f'=IF(ISNUMBER(C{r}),IF(C{r}{op}{batas},"Baik","Perlu perhatian"),"-")')
        r += 2
        ws.cell(row=r, column=1, value=("Acuan di atas adalah batas praktis yang lazim dipakai pendamping koperasi. "
                                        "Penilaian kesehatan KSP/USP resmi memakai pedoman Kementerian Koperasi "
                                        "(lihat references/11-kesehatan-koperasi.md) dan skor tertimbang, bukan rasio tunggal. "
                                        "Isi kunci 'pinjaman_bermasalah' di input untuk menghitung NPL.")).alignment = Alignment(wrap_text=True)
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5)
        ws.row_dimensions[r].height = 48
        self.lebar(ws, [16, 48, 14, 18, 16])

    def kontrol(self):
        ws = self.wb.create_sheet("Cek_Kontrol")
        r = self.judul(ws, "CEK KONTROL", "Semua baris harus berstatus OK sebelum laporan dipakai", 4)
        self.header(ws, r, ["Pemeriksaan", "Nilai A", "Nilai B", "Status"])
        R = self.ref
        cek = [
            ("Total debit = total kredit jurnal", f"={R['jurnal_total'][0]}", f"={R['jurnal_total'][1]}"),
            ("Neraca saldo seimbang (saldo D vs K, termasuk saldo awal)", f"={R['ns_debit']}", f"={R['ns_kredit']}"),
            ("Jumlah aset = liabilitas + ekuitas", f"={R['aset']}", f"={R['pasiva']}"),
            ("Ekuitas neraca = ekuitas laporan perubahan ekuitas", f"={R['ekuitas']}", f"={R['ekuitas_lpe']}"),
            ("Kas akhir arus kas = saldo kas+bank", f"={R['kas_akhir_ak']}", f"={self.s('1101')}+{self.s('1102')}"),
            ("Simpanan pokok buku anggota = akun 3101", f"={R['simp_pokok_buku']}", f"={self.s('3101')}"),
            ("Simpanan wajib buku anggota = akun 3102", f"={R['simp_wajib_buku']}", f"={self.s('3102')}"),
        ]
        for nm, a, b in cek:
            r += 1
            ws.cell(row=r, column=1, value=nm)
            self.rp(ws.cell(row=r, column=2, value=a))
            self.rp(ws.cell(row=r, column=3, value=b))
            ws.cell(row=r, column=4, value=f'=IF(ABS(B{r}-C{r})<1,"OK","PERIKSA")')
        self.lebar(ws, [58, 20, 20, 12])

    def tulis(self, path):
        self.info()
        self.daftar_akun()
        self.jurnal()
        self.buku_besar()
        self.neraca_saldo()
        self.phu()
        self.posisi()
        self.ekuitas()
        self.arus_kas()
        self.pembagian_shu()
        self.simpanan_anggota()
        self.shu_anggota()
        self.kinerja_unit()
        self.rasio()
        self.kontrol()
        for ws in self.wb.worksheets:
            ws.sheet_view.showGridLines = False
            ws.page_setup.paperSize = ws.PAPERSIZE_A4
            ws.page_setup.fitToWidth = 1
        self.wb.save(path)
        return path


def hitung_ulang(path):
    """Hitung ulang rumus dengan LibreOffice agar nilai tersimpan di berkas."""
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        return False
    out = tempfile.mkdtemp()
    try:
        subprocess.run([soffice, "--headless", "--calc", "--convert-to", "xlsx", "--outdir", out, path],
                       check=True, capture_output=True, timeout=180)
        hasil = os.path.join(out, os.path.basename(path))
        if os.path.exists(hasil):
            shutil.move(hasil, path)
            return True
    except Exception:
        return False
    finally:
        shutil.rmtree(out, ignore_errors=True)
    return False


def ringkasan(pb):
    s = pb.saldo()
    g = lambda pred: sum(v for k, v in s.items() if pred(k))
    pend = g(lambda k: k[0] == "4")
    hpp = g(lambda k: k[0] == "5")
    beban = g(lambda k: k[0] == "6" and k != "6201")
    pajak = s.get("6201", 0)
    shu = pend - hpp - beban - pajak
    aset = g(lambda k: k[0] == "1" and C.COA[k][2] == "D") - g(lambda k: k[0] == "1" and C.COA[k][2] == "K")
    liab = g(lambda k: k[0] == "2")
    ek = g(lambda k: k[0] == "3") + shu
    return {"pendapatan": pend, "hpp": hpp, "beban": beban, "pajak": pajak, "shu": shu,
            "aset": aset, "liabilitas": liab, "ekuitas": ek, "selisih_neraca": round(aset - liab - ek, 2),
            "jumlah_baris_jurnal": len(pb.jurnal), "peringatan": pb.peringatan, "pajak_info": pb.info_pajak}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input", nargs="?", help="berkas JSON input")
    ap.add_argument("-o", "--output", default="Laporan_Keuangan_Koperasi.xlsx")
    ap.add_argument("--contoh", action="store_true", help="cetak contoh input JSON")
    ap.add_argument("--jenis", action="store_true", help="daftar jenis transaksi")
    ap.add_argument("--ringkas", action="store_true", help="hanya cetak ringkasan")
    ap.add_argument("--tanpa-hitung-ulang", action="store_true")
    a = ap.parse_args()
    here = os.path.dirname(os.path.abspath(__file__))
    if a.contoh:
        print(open(os.path.join(here, "contoh_transaksi_kdmp.json"), encoding="utf-8").read())
        return
    if a.jenis:
        for k, v in JENIS_TRANSAKSI.items():
            print(f"{k:28s} {v}")
        return
    if not a.input:
        ap.error("butuh berkas input (atau --contoh / --jenis)")
    with open(a.input, encoding="utf-8") as f:
        data = json.load(f)
    pb = Pembukuan(data).proses()
    rs = ringkasan(pb)
    if abs(rs["selisih_neraca"]) > 1:
        print(f"PERINGATAN: neraca tidak seimbang, selisih {rs['selisih_neraca']:,.0f}. "
              "Periksa saldo awal (aset harus = liabilitas + ekuitas).", file=sys.stderr)
    if not a.ringkas:
        Penulis(pb).tulis(a.output)
        ok = False if a.tanpa_hitung_ulang else hitung_ulang(a.output)
        rs["berkas"] = os.path.abspath(a.output)
        rs["dihitung_ulang_libreoffice"] = ok
    print(json.dumps(rs, indent=2, ensure_ascii=False, default=str))


if __name__ == "__main__":
    main()
