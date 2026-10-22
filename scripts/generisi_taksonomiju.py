#!/usr/bin/env python3
"""Provjerava podatke u data/ i generiše čitljive dokumente u docs/.

- data/taksonomija.yaml    -> docs/TAKSONOMIJA_PROBLEMA.md
- data/biznis_prilike.yaml -> docs/BIZNIS_PRILIKE.md

Upotreba:
    python3 scripts/generisi_taksonomiju.py           # provjera + generisanje
    python3 scripts/generisi_taksonomiju.py --check   # samo provjera (za CI)
"""
import re
import sys
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
TAKSONOMIJA = ROOT / "data" / "taksonomija.yaml"
BIZNIS = ROOT / "data" / "biznis_prilike.yaml"
TAKSONOMIJA_MD = ROOT / "docs" / "TAKSONOMIJA_PROBLEMA.md"
BIZNIS_MD = ROOT / "docs" / "BIZNIS_PRILIKE.md"
SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


class Provjera:
    def __init__(self):
        self.greske, self.vidjeni = [], {}

    def id_ok(self, id_, gdje):
        if not SLUG.match(str(id_)):
            self.greske.append(f"{gdje}: neispravan ID '{id_}' (dozvoljeno: a-z, 0-9, '-')")
        if id_ in self.vidjeni:
            self.greske.append(f"{gdje}: ID '{id_}' već postoji u {self.vidjeni[id_]}")
        self.vidjeni[id_] = gdje


def problemi_po_id(t):
    return {
        pid: naziv
        for o in t["oblasti"]
        for k in o["kategorije"]
        for pid, naziv in k["problemi"].items()
    }


def provjeri_taksonomiju(t):
    p = Provjera()
    for o in t["oblasti"]:
        p.id_ok(o["id"], "oblast")
        for k in o["kategorije"]:
            p.id_ok(k["id"], f"kategorija ({o['id']})")
            if not k.get("problemi"):
                p.greske.append(f"kategorija '{k['id']}' nema problema")
            for pid in k.get("problemi", {}):
                p.id_ok(pid, f"problem ({o['id']}/{k['id']})")
    return p.greske


def provjeri_biznis(b, problemi):
    p, d = Provjera(), b["dimenzije"]
    obavezna = ["id", "naziv", "opis", "model", "rjesava", "min_ucesnika", "ulog", "povrat", "rizik", "skala"]
    for s in b["sektori"]:
        p.id_ok(s["id"], "sektor")
        for pr in s["prilike"]:
            gdje = f"prilika '{pr.get('id')}' ({s['id']})"
            nedostaje = [polje for polje in obavezna if polje not in pr]
            if nedostaje:
                p.greske.append(f"{gdje}: nedostaju polja {', '.join(nedostaje)}")
                continue
            p.id_ok(pr["id"], gdje)
            for polje, dozvoljeno in [("model", "modeli"), ("ulog", "ulog"), ("rizik", "rizik"), ("skala", "skala")]:
                if pr[polje] not in d[dozvoljeno]:
                    p.greske.append(f"{gdje}: nepoznat {polje} '{pr[polje]}'")
            for v in pr["povrat"]:
                if v not in d["povrat"]:
                    p.greske.append(f"{gdje}: nepoznat povrat '{v}'")
            for pid in pr["rjesava"]:
                if pid not in problemi:
                    p.greske.append(f"{gdje}: problem '{pid}' ne postoji u taksonomiji")
    return p.greske


def generisi_taksonomiju(t):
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
        "probleme, moderatori ih odobravaju i dodaju u YAML. "
        "Zajednička biznis rješenja za ove probleme: [Biznis prilike](BIZNIS_PRILIKE.md).",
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


def generisi_biznis(b, problemi):
    d, g, sektori = b["dimenzije"], b["grupisanje"], b["sektori"]
    sve = [pr for s in sektori for pr in s["prilike"]]
    pokriveni = {pid for pr in sve for pid in pr["rjesava"]}
    r = [
        "# Zajedničke biznis prilike – prijedlog grupisanja",
        "",
        "> Generisano iz [`data/biznis_prilike.yaml`](../data/biznis_prilike.yaml) skriptom "
        "`scripts/generisi_taksonomiju.py` – ne uređivati ručno.",
        "",
        f"**{len(sektori)} sektora · {len(sve)} biznis prilika · {len(d['modeli'])} modela udruživanja** – "
        "poslovi koji postaju mogući ili isplativi tek kad se udruži veliki broj ljudi. "
        f"Svaka prilika je vezana na probleme iz [taksonomije](TAKSONOMIJA_PROBLEMA.md) koje rješava "
        f"(pokriveno {len(pokriveni)} od {len(problemi)} vrsta problema), pa je platforma automatski "
        "predlaže ljudima koji te probleme imaju.",
        "",
        "> ⚠️ Prikupljanje uloga od javnosti, štednja, krediti i osiguranje su regulisane djelatnosti. "
        "Prilike označene visokim rizikom i modeli *fond uzajamne pomoći* i *zajednička firma* "
        "pokreću se samo uz pravnu provjeru i licenciranog partnera.",
        "",
        "## Kako se biznis prilike grupišu",
        "",
        f"- **Osnovna grupa:** {g['osnovna_grupa']} – npr. *„Solarna energetska zajednica – Tuzlanski kanton“*.",
        f"- **Preporuka po problemu:** {g['preporuka_po_problemu']}",
        f"- **Ukrštene grupe:** {g['ukrstene_grupe']}.",
        f"- **Dijaspora:** {g['dijaspora']}",
        "",
        "## Put biznis inicijative na platformi",
        "",
    ]
    r += [f"{i}. **{k['naziv']}** – {k['opis']}" for i, k in enumerate(b["zivotni_ciklus"], 1)]

    r += ["", "## Modeli udruživanja", "", "| Model | Kako radi | Pravni oblik | Prilika |", "|---|---|---|---|"]
    po_modelu = Counter(pr["model"] for pr in sve)
    for mid, m in d["modeli"].items():
        r.append(f"| **{m['naziv']}** | {m['opis']} | {m['pravni_oblik']} | {po_modelu[mid]} |")

    r += ["", "## Dimenzije", "", "| Dimenzija | Vrijednosti |", "|---|---|"]
    for kljuc, naziv in [("ulog", "Ulog po osobi"), ("povrat", "Vrsta povrata"), ("rizik", "Rizik"), ("skala", "Skala")]:
        r.append(f"| {naziv} | " + " · ".join(d[kljuc].values()) + " |")

    r += ["", "## Pregled sektora", "", "| # | Sektor | Prilika | Nizak rizik |", "|---|---|---|---|"]
    for i, s in enumerate(sektori, 1):
        nizak = sum(pr["rizik"] == "nizak" for pr in s["prilike"])
        r.append(f"| {i} | {s['ikona']} [{s['naziv']}](#{i}-{s['id']}) | {len(s['prilike'])} | {nizak} |")

    brzi = [pr for pr in sve if pr["rizik"] == "nizak" and pr["ulog"] in ("bez-uloga", "mali")]
    r += [
        "",
        "## Brzi start – prilike za pilot",
        "",
        "Nizak rizik i ulog do 100 KM: idealne za prve mjesece platforme, jer brzo pokazuju korist od udruživanja.",
        "",
    ]
    r += [f"- **{pr['naziv']}** – od {pr['min_ucesnika']} učesnika ({d['skala'][pr['skala']].split(' (')[0].lower()})" for pr in brzi]

    r += ["", "## Kompletan katalog"]
    for i, s in enumerate(sektori, 1):
        r += ["", f'<a id="{i}-{s["id"]}"></a>', "", f"### {i}. {s['ikona']} {s['naziv']}"]
        for pr in s["prilike"]:
            rjesava = ", ".join(f"{problemi[pid]} `{pid}`" for pid in pr["rjesava"])
            povrat = ", ".join(d["povrat"][v].lower() for v in pr["povrat"])
            r += [
                "",
                f"#### {pr['naziv']} `{pr['id']}`",
                "",
                pr["opis"],
                "",
                f"- **Model:** {d['modeli'][pr['model']]['naziv']} · **Min. učesnika:** {pr['min_ucesnika']} · "
                f"**Ulog:** {d['ulog'][pr['ulog']]} · **Rizik:** {pr['rizik']} · "
                f"**Skala:** {d['skala'][pr['skala']]}",
                f"- **Povrat:** {povrat}",
                f"- **Rješava:** {rjesava}",
            ]
    r.append("")
    return "\n".join(r)


def main():
    t = yaml.safe_load(TAKSONOMIJA.read_text(encoding="utf-8"))
    b = yaml.safe_load(BIZNIS.read_text(encoding="utf-8"))
    greske = provjeri_taksonomiju(t)
    problemi = problemi_po_id(t)
    greske += provjeri_biznis(b, problemi)
    if greske:
        print("\n".join(greske), file=sys.stderr)
        sys.exit(1)
    izlazi = {
        TAKSONOMIJA_MD: generisi_taksonomiju(t),
        BIZNIS_MD: generisi_biznis(b, problemi),
    }
    if "--check" in sys.argv:
        zastarjeli = [c for c, md in izlazi.items() if not c.exists() or c.read_text(encoding="utf-8") != md]
        for c in zastarjeli:
            print(f"{c.relative_to(ROOT)} nije ažuran – pokreni skriptu bez --check", file=sys.stderr)
        sys.exit(1 if zastarjeli else 0)
    for cilj, md in izlazi.items():
        cilj.write_text(md, encoding="utf-8")
        print(f"Generisano: {cilj.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
