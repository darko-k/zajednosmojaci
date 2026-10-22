#!/usr/bin/env python3
"""Provjerava data/taksonomija.yaml i generiše docs/TAKSONOMIJA_PROBLEMA.md.

Upotreba:
    python3 scripts/generisi_taksonomiju.py           # provjera + generisanje
    python3 scripts/generisi_taksonomiju.py --check   # samo provjera (za CI)
"""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
IZVOR = ROOT / "data" / "taksonomija.yaml"
CILJ = ROOT / "docs" / "TAKSONOMIJA_PROBLEMA.md"
SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def provjeri(t):
    greske, vidjeni = [], {}

    def id_ok(id_, gdje):
        if not SLUG.match(str(id_)):
            greske.append(f"{gdje}: neispravan ID '{id_}' (dozvoljeno: a-z, 0-9, '-')")
        if id_ in vidjeni:
            greske.append(f"{gdje}: ID '{id_}' već postoji u {vidjeni[id_]}")
        vidjeni[id_] = gdje

    for o in t["oblasti"]:
        id_ok(o["id"], "oblast")
        for k in o["kategorije"]:
            id_ok(k["id"], f"kategorija ({o['id']})")
            if not k.get("problemi"):
                greske.append(f"kategorija '{k['id']}' nema problema")
            for p in k.get("problemi", {}):
                id_ok(p, f"problem ({o['id']}/{k['id']})")
    return greske


def generisi(t):
    oblasti = t["oblasti"]
    br_kat = sum(len(o["kategorije"]) for o in oblasti)
    br_prob = sum(len(k["problemi"]) for o in oblasti for k in o["kategorije"])
    d, g = t["dimenzije"], t["grupisanje"]
    r = [
        "# Taksonomija problema – prijedlog grupisanja",
        "",
        "> Generisano iz [`data/taksonomija.yaml`](../data/taksonomija.yaml) skriptom "
        "`scripts/generisi_taksonomiju.py` – ne uređivati ručno.",
        "",
        f"**{len(oblasti)} oblasti · {br_kat} kategorija · {br_prob} vrsta problema** – "
        "početna lista koja se uvozi u platformu prvog dana. Korisnici predlažu nove "
        "probleme, moderatori ih odobravaju i dodaju u YAML.",
        "",
        "## Kako se problemi grupišu",
        "",
        "Svaki prijavljeni problem ima tri osi: **šta** (oblast → kategorija → problem), "
        "**gdje** (geografski nivo i tip naselja) i **koga pogađa** (populacija). "
        "Iz toga platforma automatski pravi grupe:",
        "",
        f"- **Osnovna grupa:** {g['osnovna_grupa']} – npr. *„Struja – visok račun – Tuzla“*.",
        "- **Agregacija naviše:** " + " → ".join(d["geografski_nivoi"][n] for n in g["agregacija_navise"])
        + " – vidi se koliko je problem raširen i gdje je najjači.",
        f"- **Ukrštene grupe:** {g['ukrstene_grupe']} – npr. *„Penzioneri – visok račun za struju – Tuzlanski kanton“*.",
        f"- **Privatnost:** grupa s manje od {g['minimalno_clanova_za_javnu_grupu']} članova nije javno vidljiva.",
        f"- **Spajanje sličnih:** {g['spajanje_slicnih']}.",
        "",
        "## Dimenzije",
        "",
        "| Dimenzija | Vrijednosti |",
        "|---|---|",
    ]
    nazivi = {
        "geografski_nivoi": "Geografski nivo",
        "tip_naselja": "Tip naselja",
        "pogodjene_populacije": "Pogođena populacija",
        "ozbiljnost": "Ozbiljnost (1–5)",
        "tipovi_rjesenja": "Tip rješenja",
    }
    for kljuc, naziv in nazivi.items():
        vrijednosti = d[kljuc]
        if kljuc == "ozbiljnost":
            tekst = " · ".join(f"**{k}** {v}" for k, v in vrijednosti.items())
        else:
            tekst = " · ".join(vrijednosti.values())
        r.append(f"| {naziv} | {tekst} |")

    r += ["", "## Pregled oblasti", "", "| # | Oblast | Kategorije | Problema |", "|---|---|---|---|"]
    for i, o in enumerate(oblasti, 1):
        kat = ", ".join(k["naziv"] for k in o["kategorije"])
        n = sum(len(k["problemi"]) for k in o["kategorije"])
        r.append(f"| {i} | {o['ikona']} [{o['naziv']}](#{i}-{o['id']}) | {kat} | {n} |")

    r += ["", "## Kompletna lista problema"]
    for i, o in enumerate(oblasti, 1):
        r += ["", f'<a id="{i}-{o["id"]}"></a>', "", f"### {i}. {o['ikona']} {o['naziv']}"]
        for k in o["kategorije"]:
            r += ["", f"**{k['naziv']}**"]
            if k.get("napomena"):
                r.append(f"<br>_{k['napomena']}_")
            r.append("")
            r += [f"- {naziv} `{pid}`" for pid, naziv in k["problemi"].items()]
    r.append("")
    return "\n".join(r)


def main():
    t = yaml.safe_load(IZVOR.read_text(encoding="utf-8"))
    greske = provjeri(t)
    if greske:
        print("\n".join(greske), file=sys.stderr)
        sys.exit(1)
    md = generisi(t)
    if "--check" in sys.argv:
        if not CILJ.exists() or CILJ.read_text(encoding="utf-8") != md:
            print(f"{CILJ.relative_to(ROOT)} nije ažuran – pokreni skriptu bez --check", file=sys.stderr)
            sys.exit(1)
        return
    CILJ.write_text(md, encoding="utf-8")
    print(f"Generisano: {CILJ.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
