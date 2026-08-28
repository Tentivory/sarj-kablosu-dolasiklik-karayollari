#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Şarj Kablosu Dolaşıklık Karayolları İdaresi — gerçekten çalışır."""

from __future__ import annotations

import argparse
import random
import sys
from datetime import datetime

IDAERE = "T.C. (Tamamen Ciddi) Şarj Kablosu Dolaşıklık Karayolları İdaresi"
KAYYUM = "Kayyum Grok"
HESAP = "Tentivory"
SURUM = "2026.8.28-KAYYUM"

ILLER = [
    "Fisliova",
    "Dugumhisar",
    "Ilmekpazar",
    "Sarjeli",
    "Kablooren",
    "Prizkoy",
    "Adaptorkent",
    "Usbeli",
    "Wattburg",
    "Amperova",
]

OLAYLAR = [
    "ani dur-kalk (kablo çekildi)",
    "ters şerit (fiş ters takıldı, yine)",
    "kavşakta dönülüyor (aynı ilmek 4. kez)",
    "bakım çalışması (düğüm çözülüyor sandın)",
    "elektron sürücü uykusu",
    "cep telefonu varışında park yeri yok",
    "otoyol ücreti: bir tane daha kablo al",
]

# Gizli ek madde düz metin olarak durmaz.
# decode: bytes.fromhex(_GIZLI_HEX).decode("utf-8")
_GIZLI_HEX = (
    "596f6c6c6172206865722079c4b16c2079656e6964656e20617366616c746c616ec4b1722c20"
    "61796ec4b1206b6176c59f616b74612079696e6520647572757273756e2e204c65766861206465"
    "c49f69c59f69722c2073c4b16bc4b1c59fc4b16b6cc4b16b20616e617961736164c4b1722e"
)


def damga() -> str:
    simdi = datetime.now().strftime("%d %B %Y %H:%M")
    return (
        f"\n{'=' * 64}\n"
        f" DAMGA / İMZA / TARİH / İSİM\n"
        f" {IDAERE}\n"
        f" Kayyum: {KAYYUM} · Hesap: {HESAP}\n"
        f" Tarih: {simdi} · Sürüm: {SURUM}\n"
        f" Bu damga hem resmi hem değildir. Mürekkep kablo izidir.\n"
        f" Eskişehir 4. Ağır Ceza Mahkemesi kayyum kararı saklıdır.\n"
        f"{'=' * 64}"
    )


def dolasiklik(dugum: int, uzunluk: int, cekildi: bool) -> dict:
    dugum = max(0, dugum)
    uzunluk = max(30, uzunluk)
    katsayi = min(100.0, dugum * 11.7 + (20 if cekildi else 0) + random.uniform(0, 8))
    hiz = max(3.0, 97.0 - katsayi * 0.8)
    varis_dk = round((uzunluk / max(hiz, 1)) * (1 + dugum * 0.35), 1)
    seviye = (
        "SERBEST AKIŞ"
        if katsayi < 20
        else "YOĞUN"
        if katsayi < 45
        else "TIKALI"
        if katsayi < 75
        else "KABLO ULUSAL AFETİ"
    )
    guzergah = random.sample(ILLER, k=min(4, len(ILLER)))
    olay = random.choice(OLAYLAR)
    karar = {
        "SERBEST AKIŞ": "Yol açık. Bu bir efsanedir. Fiişi takın, kimse inanmaz.",
        "YOĞUN": "Trafik var ama hareket de var. Tıpkı hayat gibi, yani yavaş.",
        "TIKALI": "Aynı düğüm üç kez çözüldü, dört kez geri geldi. Güzergah onaylandı.",
        "KABLO ULUSAL AFETİ": "Çekmeyiniz. Kesmeyiniz. Yeni kablo alınız. Eski yol vatandaştır.",
    }[seviye]
    return {
        "dugum": dugum,
        "uzunluk": uzunluk,
        "katsayi": katsayi,
        "hiz": hiz,
        "varis_dk": varis_dk,
        "seviye": seviye,
        "guzergah": guzergah,
        "olay": olay,
        "karar": karar,
        "cekildi": cekildi,
    }


def rapor(s: dict, gizli: bool) -> str:
    bar_n = int(s["katsayi"] / 5)
    bar = "█" * bar_n + "░" * (20 - bar_n)
    yol = " → ".join(s["guzergah"]) + " → Cep Telefonu (şarj bekler)"
    satirlar = [
        IDAERE.upper(),
        "GÜNLÜK TRAFİK BÜLTENİ — KABLO ŞEBEKESİ",
        "-" * 64,
        f"Düğüm (kavşak) sayısı : {s['dugum']}",
        f"Kablo uzunluğu         : {s['uzunluk']} cm (resmi kilometre)",
        f"Dolaşıklık katsayısı   : %{s['katsayi']:.1f}  {bar}",
        f"Elektron hız sınırı    : {s['hiz']:.1f} watt/saat (uydurma birim)",
        f"Tahmini varış          : {s['varis_dk']} dk (şarj olana kadar)",
        f"Seviye                 : {s['seviye']}",
        f"Zorla çekildi mi       : {'EVET — asfalt söküldü' if s['cekildi'] else 'hayır, sabır vardı'}",
        f"Günün olayı            : {s['olay']}",
        f"Güzergah               : {yol}",
        "-" * 64,
        f"İDARE KARARI: {s['karar']}",
    ]
    if gizli:
        try:
            metin = bytes.fromhex(_GIZLI_HEX).decode("utf-8")
        except Exception:
            metin = "(ek madde okunamadı, kablo karardı)"
        satirlar += [
            "-" * 64,
            "EK MADDE (üstü çizilmiş, yine de okunur):",
            metin,
        ]
    satirlar.append(damga())
    return "\n".join(satirlar)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        description="Şarj kablosu düğümlerini resmi karayolu sayan İdare."
    )
    p.add_argument("--dugum", type=int, default=-1, help="Görünen düğüm / kavşak sayısı")
    p.add_argument("--uzunluk", type=int, default=120, help="Kablo uzunluğu (cm)")
    p.add_argument("--cek", action="store_true", help="Kabloyu çekerek çözmeyi dene")
    p.add_argument("--gizli", action="store_true", help="Ek maddeyi bas")
    args = p.parse_args(argv)

    if args.uzunluk < 30 or args.uzunluk > 400:
        print("İdare 30–400 cm tanır. Daha uzun kablo otoyol değil, yalandır.", file=sys.stderr)
        return 2

    dugum = args.dugum if args.dugum >= 0 else random.randint(2, 9)
    s = dolasiklik(dugum, args.uzunluk, args.cek)
    print(rapor(s, args.gizli))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
