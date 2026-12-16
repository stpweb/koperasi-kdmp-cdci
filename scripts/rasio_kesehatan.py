#!/usr/bin/env python3
"""
rasio_kesehatan.py: Menghitung rasio keuangan inti untuk menilai
kesehatan koperasi, dengan interpretasi sederhana.

Rasio mengikuti kerangka umum penilaian kesehatan koperasi/KSP
(permodalan, kualitas aktiva produktif, likuiditas, efisiensi,
rentabilitas, kemandirian). Ambang batas di sini bersifat indikatif
untuk diagnosis cepat; penilaian resmi mengikuti pedoman Kementerian
Koperasi/Dinas yang berlaku.

Cara pakai (CLI), berikan angka yang Anda punya:
  python rasio_kesehatan.py \
      --modal-sendiri 300000000 --total-aset 800000000 \
      --pinjaman-diberikan 500000000 --pinjaman-bermasalah 25000000 \
      --kas-setara 90000000 --kewajiban-lancar 150000000 \
      --beban-operasional 120000000 --pendapatan-operasional 160000000 \
      --shu 40000000

Argumen yang tidak diberikan akan dilewati (rasio terkait tidak dihitung).
Hak cipta (c) 2026 Coach Dhimas Catalyst Institute (CDCI). Lisensi MIT.
Bagian dari skill koperasi-kdmp-cdci.
"""

import argparse


def _safe_div(a, b):
    return a / b if b not in (0, None) else None


def _pct(x):
    return None if x is None else round(x * 100, 2)


def hitung_rasio(d):
    """d: dict angka keuangan. return: list (nama, nilai_persen, interpretasi)."""
    hasil = []

    # 1. Permodalan: modal sendiri / total aset
    if d.get("modal_sendiri") is not None and d.get("total_aset"):
        r = _pct(_safe_div(d["modal_sendiri"], d["total_aset"]))
        interp = ("sehat" if r is not None and r >= 20
                  else "perlu penguatan modal")
        hasil.append(("Rasio modal sendiri thd total aset", r, interp))

    # 2. Kualitas aktiva: pinjaman bermasalah / pinjaman diberikan (NPL)
    if d.get("pinjaman_bermasalah") is not None and d.get("pinjaman_diberikan"):
        r = _pct(_safe_div(d["pinjaman_bermasalah"], d["pinjaman_diberikan"]))
        if r is None:
            interp = "-"
        elif r <= 5:
            interp = "sehat (NPL rendah)"
        elif r <= 10:
            interp = "cukup, awasi tunggakan"
        else:
            interp = "berisiko (NPL tinggi)"
        hasil.append(("Rasio pinjaman bermasalah (NPL)", r, interp))

    # 3. Likuiditas: kas & setara / kewajiban lancar
    if d.get("kas_setara") is not None and d.get("kewajiban_lancar"):
        r = _pct(_safe_div(d["kas_setara"], d["kewajiban_lancar"]))
        if r is None:
            interp = "-"
        elif r < 10:
            interp = "likuiditas ketat"
        elif r <= 60:
            interp = "sehat"
        else:
            interp = "kas berlebih, kurang produktif"
        hasil.append(("Rasio kas thd kewajiban lancar", r, interp))

    # 4. Efisiensi: beban operasional / pendapatan operasional (BOPO)
    if (d.get("beban_operasional") is not None
            and d.get("pendapatan_operasional")):
        r = _pct(_safe_div(d["beban_operasional"], d["pendapatan_operasional"]))
        if r is None:
            interp = "-"
        elif r <= 85:
            interp = "efisien"
        elif r <= 100:
            interp = "cukup efisien"
        else:
            interp = "tidak efisien (beban > pendapatan)"
        hasil.append(("Rasio beban thd pendapatan (BOPO)", r, interp))

    # 5. Rentabilitas aset: SHU / total aset (ROA)
    if d.get("shu") is not None and d.get("total_aset"):
        r = _pct(_safe_div(d["shu"], d["total_aset"]))
        if r is None:
            interp = "-"
        elif r >= 7:
            interp = "rentabilitas baik"
        elif r >= 3:
            interp = "cukup"
        else:
            interp = "rentabilitas rendah"
        hasil.append(("Rentabilitas aset (ROA)", r, interp))

    # 6. Rentabilitas modal sendiri: SHU / modal sendiri (ROE)
    if d.get("shu") is not None and d.get("modal_sendiri"):
        r = _pct(_safe_div(d["shu"], d["modal_sendiri"]))
        if r is None:
            interp = "-"
        elif r >= 10:
            interp = "baik"
        elif r >= 5:
            interp = "cukup"
        else:
            interp = "rendah"
        hasil.append(("Rentabilitas modal sendiri (ROE)", r, interp))

    return hasil


def _cetak(hasil):
    print("=" * 68)
    print("DIAGNOSIS RASIO KESEHATAN KOPERASI (indikatif)")
    print("=" * 68)
    if not hasil:
        print("Tidak ada rasio yang dapat dihitung dari input yang diberikan.")
        return
    print(f"{'Rasio':<40}{'Nilai (%)':>12}  Interpretasi")
    print("-" * 68)
    for nama, nilai, interp in hasil:
        nilai_str = "-" if nilai is None else f"{nilai:.2f}"
        print(f"{nama:<40}{nilai_str:>12}  {interp}")
    print("=" * 68)
    print("Catatan: ambang di sini indikatif untuk diagnosis cepat. Penilaian")
    print("resmi mengikuti pedoman kesehatan koperasi/KSP yang berlaku.")


def main():
    p = argparse.ArgumentParser(description="Hitung rasio kesehatan koperasi.")
    keys = [
        "modal_sendiri", "total_aset", "pinjaman_diberikan",
        "pinjaman_bermasalah", "kas_setara", "kewajiban_lancar",
        "beban_operasional", "pendapatan_operasional", "shu",
    ]
    for k in keys:
        p.add_argument(f"--{k.replace('_', '-')}", type=float, default=None)
    args = p.parse_args()
    d = {k: getattr(args, k) for k in keys}
    _cetak(hitung_rasio(d))


if __name__ == "__main__":
    main()
