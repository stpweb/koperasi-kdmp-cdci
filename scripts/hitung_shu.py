#!/usr/bin/env python3
"""
hitung_shu.py: Menghitung pembagian Sisa Hasil Usaha (SHU) koperasi
secara adil sesuai prinsip koperasi Indonesia (UU 25/1992).

Prinsip: bagian SHU anggota ditentukan oleh dua komponen utama:
  1. Jasa modal  -> proporsional terhadap simpanan (pokok + wajib) anggota
  2. Jasa usaha  -> proporsional terhadap transaksi/partisipasi anggota

Skrip ini bersifat alat bantu. Pola alokasi mengikuti AD/ART masing-masing
koperasi dan keputusan Rapat Anggota, jadi persentase dapat disesuaikan.

Cara pakai (CLI):
  python hitung_shu.py --shu 50000000 \
      --pct-cadangan 25 --pct-jasa-modal 20 --pct-jasa-usaha 25 \
      --pct-pendidikan 10 --pct-pengurus 10 --pct-karyawan 5 --pct-sosial 5 \
      --anggota anggota.csv

Format anggota.csv (header wajib):
  nama,simpanan,transaksi
  Budi,1050000,2400000
  Siti,1050000,500000

Atau panggil fungsi hitung_shu() dari kode lain.
Hak cipta (c) 2026 Coach Dhimas Catalyst Institute (CDCI). Lisensi MIT.
Bagian dari skill koperasi-kdmp-cdci.
"""

import argparse
import csv
import sys


DEFAULT_ALOKASI = {
    "cadangan": 25.0,
    "jasa_modal": 20.0,
    "jasa_usaha": 25.0,
    "pendidikan": 10.0,
    "pengurus": 10.0,
    "karyawan": 5.0,
    "sosial": 5.0,
}


def hitung_shu(shu_total, anggota, alokasi=None):
    """
    shu_total : float, total SHU satu tahun buku.
    anggota   : list of dict {nama, simpanan, transaksi}.
    alokasi   : dict persentase pos alokasi (harus berjumlah 100).
    return    : dict berisi rincian alokasi pos dan pembagian per anggota.
    """
    if alokasi is None:
        alokasi = dict(DEFAULT_ALOKASI)

    total_pct = round(sum(alokasi.values()), 6)
    if abs(total_pct - 100.0) > 1e-6:
        raise ValueError(
            f"Total persentase alokasi harus 100, sekarang {total_pct}."
        )

    pos = {k: shu_total * v / 100.0 for k, v in alokasi.items()}

    total_simpanan = sum(a["simpanan"] for a in anggota)
    total_transaksi = sum(a["transaksi"] for a in anggota)

    rincian = []
    for a in anggota:
        bagian_modal = (
            pos["jasa_modal"] * a["simpanan"] / total_simpanan
            if total_simpanan > 0 else 0.0
        )
        bagian_usaha = (
            pos["jasa_usaha"] * a["transaksi"] / total_transaksi
            if total_transaksi > 0 else 0.0
        )
        rincian.append({
            "nama": a["nama"],
            "simpanan": a["simpanan"],
            "transaksi": a["transaksi"],
            "shu_jasa_modal": round(bagian_modal, 2),
            "shu_jasa_usaha": round(bagian_usaha, 2),
            "shu_total_anggota": round(bagian_modal + bagian_usaha, 2),
        })

    return {
        "shu_total": shu_total,
        "alokasi_pos": {k: round(v, 2) for k, v in pos.items()},
        "total_simpanan": total_simpanan,
        "total_transaksi": total_transaksi,
        "pembagian_anggota": rincian,
    }


def _rupiah(x):
    return "Rp" + f"{x:,.0f}".replace(",", ".")


def _cetak(hasil):
    print("=" * 60)
    print("PERHITUNGAN PEMBAGIAN SISA HASIL USAHA (SHU)")
    print("=" * 60)
    print(f"Total SHU tahun buku : {_rupiah(hasil['shu_total'])}")
    print("\nAlokasi per pos:")
    for k, v in hasil["alokasi_pos"].items():
        print(f"  - {k.replace('_', ' ').title():<18}: {_rupiah(v)}")
    print(f"\nTotal simpanan anggota : {_rupiah(hasil['total_simpanan'])}")
    print(f"Total transaksi anggota: {_rupiah(hasil['total_transaksi'])}")
    print("\nPembagian per anggota (jasa modal + jasa usaha):")
    print(f"{'Nama':<18}{'Jasa Modal':>15}{'Jasa Usaha':>15}{'Total':>15}")
    print("-" * 63)
    for r in hasil["pembagian_anggota"]:
        print(f"{r['nama']:<18}"
              f"{_rupiah(r['shu_jasa_modal']):>15}"
              f"{_rupiah(r['shu_jasa_usaha']):>15}"
              f"{_rupiah(r['shu_total_anggota']):>15}")
    print("=" * 60)
    print("Catatan: pola alokasi mengikuti AD/ART dan keputusan Rapat Anggota.")


def _baca_csv(path):
    anggota = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            anggota.append({
                "nama": row["nama"].strip(),
                "simpanan": float(row["simpanan"]),
                "transaksi": float(row["transaksi"]),
            })
    return anggota


def main():
    p = argparse.ArgumentParser(description="Hitung pembagian SHU koperasi.")
    p.add_argument("--shu", type=float, required=True, help="Total SHU.")
    p.add_argument("--anggota", help="Path CSV anggota (nama,simpanan,transaksi).")
    for k, v in DEFAULT_ALOKASI.items():
        p.add_argument(f"--pct-{k.replace('_', '-')}", type=float, default=v,
                       help=f"Persentase pos {k} (default {v}).")
    args = p.parse_args()

    alokasi = {
        "cadangan": args.pct_cadangan,
        "jasa_modal": args.pct_jasa_modal,
        "jasa_usaha": args.pct_jasa_usaha,
        "pendidikan": args.pct_pendidikan,
        "pengurus": args.pct_pengurus,
        "karyawan": args.pct_karyawan,
        "sosial": args.pct_sosial,
    }

    if args.anggota:
        try:
            anggota = _baca_csv(args.anggota)
        except FileNotFoundError:
            p.error(f"berkas CSV anggota tidak ditemukan: {args.anggota}")
    else:
        # Contoh data bila tidak ada CSV.
        anggota = [
            {"nama": "Budi", "simpanan": 1050000, "transaksi": 2400000},
            {"nama": "Siti", "simpanan": 1050000, "transaksi": 500000},
            {"nama": "Andi", "simpanan": 525000, "transaksi": 1200000},
        ]
        print("(Tidak ada CSV, memakai data contoh.)\n", file=sys.stderr)

    try:
        hasil = hitung_shu(args.shu, anggota, alokasi)
    except ValueError as e:
        p.error(str(e))
    _cetak(hasil)


if __name__ == "__main__":
    main()
