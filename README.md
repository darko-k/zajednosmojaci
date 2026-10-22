# zajednosmojaci
Platforma za komunikaciju ljudi koji imaju problem i rješenje. 

## Šta je ovaj projekat

1. Zajedno smo jači je platforma na kojoj ljudi prijavljuju stvarne probleme iz svakodnevnog života: visoke račune za struju i vodu, kvarove na autu, zdravstvene teškoće, nezaposlenost ili ugroženost.
2. Kad neko prijavi problem, odmah vidi koliko još ljudi i u kojim mjestima ima isti problem, jer platforma probleme automatski grupiše po vrsti i lokaciji, od sela i grada do cijele države.
3. Svaki član pri registraciji popuni kratak upitnik o sebi i svojim problemima, a novi problem može dodati u svakom trenutku jednim klikom na „I ja imam ovaj problem“.
4. Uz svaki problem postoji pregledna kartica: koliko je ljudi pogođeno, koliko ih to košta, ko je nadležan i dokle se stiglo s rješavanjem.
5. Unutar grupa članovi razgovaraju, razmjenjuju iskustva i predlažu rješenja, a pomaže im AI asistent @Zajedno koji odgovara na pitanja, sažima diskusije i nalazi kako je isti problem riješen negdje drugo.
6. Prijedlog rješenja koji podrži najmanje 10% aktivnih članova grupe ide na glasanje, gdje svaka verifikovana osoba ima jedan glas.
7. Izglasani prijedlozi postaju inicijative koje članovi podržavaju novcem, volontiranjem ili znanjem, uz javni izvještaj o svakoj potrošenoj marki.
8. Platforma nudi i katalog zajedničkih biznis prilika, poput zajedničke nabavke ogrjeva, solarnih zadruga ili zadruga za otkup, koje postaju isplative tek kad se udruži veliki broj ljudi.
9. Na platformi mogu djelovati i organizacije (udruženja, firme, mjesne zajednice), a svaki član sam bira šta želi da vidi, koga prati, a koga utišava ili blokira.
10. Cilj je okupiti milion ljudi koji umjesto da probleme rješavaju sami, zajedno dolaze do rješenja, jer zajedno smo jači.

## Dokumentacija

- [Koncept i plan razvoja platforme](docs/PLAN_RAZVOJA.md)
- [Taksonomija problema – prijedlog grupisanja](docs/TAKSONOMIJA_PROBLEMA.md) (izvor: `data/taksonomija.yaml`)
- [Zajedničke biznis prilike – prijedlog grupisanja](docs/BIZNIS_PRILIKE.md) (izvor: `data/biznis_prilike.yaml`)

Dokumenti u `docs/` iz `data/` se generišu i provjeravaju sa `python3 scripts/generisi_taksonomiju.py` (dodaj `--check` za provjeru bez pisanja).
