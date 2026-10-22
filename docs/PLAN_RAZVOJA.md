# Zajedno smo jači – koncept i plan razvoja platforme

> Verzija 1.2 · oktobar 2026 · ciljni obim: 1.000.000 korisnika

## 1. Vizija u jednoj rečenici

Mjesto gdje ljudi prijave **stvarni problem** (struja, voda, komunalije, auto, zdravlje, ugroženost…), odmah vide **koliko još ljudi i gdje** ima isti problem, i zajedno pokrenu, izglasaju i finansiraju **rješenje**: inicijativu, humanitarnu akciju ili zajednički biznis.

Osnovni tok vrijednosti:

```
Problem  →  Grupa (isti problem + lokacija)  →  Diskusija  →  Prijedlog
   →  Podrška (≥10% grupe)  →  Glasanje  →  Inicijativa  →  Doprinos (novac / volontiranje)  →  Rezultat
```

## 2. Koncept proizvoda – ključni moduli

| Modul | Šta radi |
|---|---|
| **Profil („maska“)** | Javni pseudonim + privatni identitet. Obavezan uvodni upitnik: lokacija (država → entitet/kanton → opština → mjesto, grad/selo), domaćinstvo, zanimanje/sektor, interesi i problemi koje već ima. Nivoi verifikacije: e-mail → telefon → lična karta/banka (za glasanje, prikupljanje novca). |
| **Taksonomija problema** | Hijerarhija: *Oblast* (Troškovi domaćinstva, Komunalije, Saobraćaj i vozila, Zdravlje, Socijalna ugroženost, Rad i zapošljavanje, Obrazovanje, Okoliš…) → *Kategorija* (npr. Struja) → *Podkategorija/tag* (npr. „visok račun“, „česti nestanci“, „model auta X – kvar mjenjača“). Korisnici predlažu nove tagove, moderatori ih odobravaju. **Početna lista: 20 oblasti, 74 kategorije, 308 vrsta problema** – vidi [Taksonomija problema](TAKSONOMIJA_PROBLEMA.md) (izvor za uvoz u bazu: [`data/taksonomija.yaml`](../data/taksonomija.yaml)). |
| **Problem** | Opis, kategorija, lokacija, ozbiljnost (1–5), troškovi (KM/mjesec), slike/dokumenti, vidljivost (javno / samo grupa / anonimno). Dugme **„I ja imam ovaj problem“** – glavni signal za grupisanje. Detekcija duplikata pri unosu. |
| **Grupe** | Automatske (kategorija × geografski nivo, npr. „Struja – visok račun – Tuzla“) i ručne (koje osnivaju korisnici). Svaka grupa ima zid, diskusije, chat, prijedloge, statistiku i mapu. |
| **Inicijative** | Tipovi: *Rješenje problema*, *Humanitarna*, *Razvojna/biznis* (zadruga, zajednička nabavka, firma), *Peticija/zagovaranje*. Imaju ciljeve, budžet, zadatke, volontere, transparentan izvještaj o trošenju. Za biznis inicijative postoji **katalog od 64 zajedničke biznis prilike u 13 sektora**, vezan na probleme koje rješavaju – vidi [Biznis prilike](BIZNIS_PRILIKE.md). |
| **Podrška i glasanje** | „Slažem se“ (like) = podrška. Kada prijedlog dobije podršku **≥10% aktivnih članova grupe**, automatski ide na glasanje (vidi poglavlje 3). |
| **Doprinosi** | Novčana uplata (jednokratna/mjesečna), obećanje (pledge) koje se naplaćuje tek kad se dostigne cilj, prijava za volontiranje (vještine, termini), materijalna pomoć. |
| **Lista ugroženih** | Verifikovani slučajevi (preko partnerske organizacije/centra za socijalni rad), zaštićeni podaci, javno samo ono što je osoba dozvolila. |
| **Organizacije** | Udruženja, firme, mjesne zajednice, NVO. Uloge: vlasnik, admin, moderator, član, pratilac. Organizacija može voditi inicijative, objavljivati, primati donacije (uz verifikaciju). |
| **Feed i personalizacija** | Kao TikTok/X/Instagram: „Za tebe“ (preporuke), „Praćeno“, „Moje grupe“, „Blizu mene“. Korisnik bira teme, lokacije, prati/utišava/blokira osobe, grupe i organizacije, sakriva kategorije. |
| **Komunikacija** | Komentari u nitima, chat grupe/inicijative u realnom vremenu, direktne poruke (uz kontrolu privatnosti), obavještenja (push, e-mail). Detaljno u poglavlju 5. |
| **AI asistent @Zajedno** | Bot kojeg korisnik pozove u komentaru ili chatu (kao bot na X-u) i koji odgovara na pitanja, sažima diskusije, nalazi slične probleme i rješenja. Detaljno u poglavlju 6. |
| **Analitika i mapa** | Toplotna mapa problema, „snaga grupe“, trendovi po opštinama, izvještaji za medije i institucije (agregirano, anonimizirano). |
| **Moderacija i povjerenje** | Prijave sadržaja, reputacija korisnika, AI predfiltriranje, ručni moderatori, žalbeni postupak. |

### „Snaga grupe“ (indeks 0–100)

Kombinacija normalizovanih faktora: broj članova (log-skala) · rast u posljednjih 30 dana · udio aktivnih · geografska koncentracija (problem gust na jednom mjestu = jači pritisak) · ukupni prijavljeni trošak (KM) · prosječna ozbiljnost · broj usvojenih prijedloga i prikupljena sredstva. Težine su konfigurabilne; indeks se preračunava periodično (noćni job + inkrementalno).

## 3. Pravila upravljanja (governance)

Životni ciklus prijedloga:

1. **Nacrt** – autor piše prijedlog rješenja unutar grupe.
2. **Diskusija** – min. 72 sata, izmjene su verzionisane.
3. **Prikupljanje podrške** – prag: **≥10% aktivnih članova grupe** (aktivan = prijavljen u zadnjih 90 dana; time se izbjegava da „mrtvi“ nalozi blokiraju prag). Rok npr. 30 dana, inače se arhivira.
4. **Glasanje** – traje 7 dana; pravo glasa samo verifikovani članovi (min. nivo telefona); jedna osoba – jedan glas; opcije Za / Protiv / Suzdržan; kvorum konfigurabilan (npr. 20% aktivnih).
5. **Usvojeno → Inicijativa** – otvara se prikupljanje sredstava/volontera, imenuje koordinator.
6. **Realizacija i izvještaj** – javni dnevnik aktivnosti i troškova, ocjena uspjeha.

Pravila su parametri po grupi (prag, kvorum, trajanje), sa sigurnim podrazumijevanim vrijednostima – tako kasnije možemo dodati i drugačije modele (npr. delegirano glasanje) bez promjene koda.

## 4. Jasan prikaz svakog problema i mogućeg rješenja

Cilj: svako za **10 sekundi** razumije šta je problem, koliko je velik, ko je nadležan, šta je do sada urađeno i koja su rješenja na stolu.

**Kartica problema (standardizovana za sve probleme):**

- Naslov i kratak opis (AI predlaže jasnu formulaciju dok korisnik piše) · kategorija · lokacija na mapi · „traje od“.
- Ključni brojevi: **broj pogođenih**, ukupni mjesečni trošak (KM), prosječna ozbiljnost, rast u zadnjih 30 dana, „snaga grupe“.
- **Statusna traka (semafor):** Prijavljen → Potvrđen (≥ N osoba) → U analizi → Ima prijedlog → Na glasanju → U realizaciji → Riješen / Djelimično riješen / Neriješen – uz datum svake promjene.
- **Nadležna institucija** (npr. elektrodistribucija, vodovod, općina, regulatorna agencija) s kontaktom i pratilom: „institucija obaviještena – odgovor čeka X dana“. Institucije dobijaju verifikovane naloge i službene odgovore s posebnom oznakom.
- **Dokazi:** slike, računi, dokumenti, mjerenja – s automatskim skrivanjem ličnih podataka (ime, adresa, broj brojila).
- **Vremenska linija** svih događaja (prijave, sastanci, odgovori, glasanja, uplate).
- **AI sažetak** od 3–5 rečenica: šta je problem, šta ljudi predlažu, koja su otvorena pitanja – osvježava se kako diskusija raste.

**Kartica rješenja / prijedloga:**

- Šta se predlaže, ko izvršava, rok, procijenjeni trošak i izvor novca, potrebni volonteri.
- **Mapa argumenata:** argumenti *Za* i *Protiv* u dvije kolone, rangirani po podršci (umjesto beskrajnog niza komentara); rizici i pretpostavke.
- **Poređenje rješenja jedno pored drugog** (trošak, brzina, izvodljivost, podrška) kad za isti problem postoji više prijedloga.
- Traka napretka: podrška prema pragu od 10%, zatim sredstva i volonteri prema cilju.
- **„Riješeno negdje drugo“:** baza znanja uspješnih rješenja iz drugih mjesta – kad neko prijavi problem, platforma odmah pokaže kako je isti problem riješen u drugom gradu i ko je to vodio.
- Nakon realizacije: izvještaj prije/poslije, ocjena uspjeha od strane pogođenih, priča o uspjehu za feed.

**Vizualizacija:** toplotna mapa i mapa po opštinama, grafovi trenda, „top 10 problema u mom mjestu“, poređenje grad/selo, kontrolna tabla za organizacije i institucije.

## 5. Komunikacija na vrhunskom nivou

**Struktura umjesto haosa:**

- **Tipovi komentara:** Pitanje · Iskustvo („i meni se desilo“) · Prijedlog · Dokaz · Protuargument · Ažuriranje. Filtriranje po tipu i jasan vizuelni znak.
- **Pitanja s prihvaćenim odgovorom** (kao Stack Overflow) – najbolji odgovor ostaje na vrhu niti.
- Niti (thread) s ograničenom dubinom, „najkorisnije prvo“ rangiranje, sažimanje dugih niti.
- **Chat sobe po temama** unutar grupe (npr. „Računi“, „Pravna pitanja“, „Akcija subota“), prikačene poruke, ankete u chatu, kalendar događaja i sastanaka, zadaci (ko šta radi do kada).

**Kvalitet i ton:**

- **Podsticaj prije objave:** ako je poruka uvredljiva ili agresivna, platforma ljubazno predloži preformulaciju („Želite li to reći ovako?“) – smanjuje svađe bez cenzure.
- **Bilješke zajednice** (kao Community Notes na X-u): korisnici iz različitih „tabora“ dodaju kontekst netačnim tvrdnjama; prikazuje se tek kad se slože ljudi koji se inače ne slažu.
- **Oznake stručnjaka:** verifikovani pravnik, ljekar, inženjer, ekonomista, socijalni radnik – njihovi odgovori su istaknuti; dobrovoljni „stručni dežurni“ po oblasti.
- Reputacija za korisne doprinose (prihvaćeni odgovori, potvrđeni dokazi, realizovane inicijative), a ne za broj objava.
- Jasna pravila zajednice, prikazana kratko prilikom prvog komentara.

**Pristupačnost za svakoga (i selo i grad):**

- **Glasovne poruke s automatskim prepisom** u tekst i **čitanje naglas** – za starije i one koji teško pišu.
- Rad na slabom internetu (lagana verzija, offline nacrti), **SMS/Viber obavještenja** za korisnike bez pametnog telefona.
- Automatski prijevod (BHS, latinica/ćirilica, engleski i njemački za dijasporu).
- Dijeljenje problema i inicijativa jednim klikom na Viber, WhatsApp, Facebook – s lijepim pregledom (karticom) koji vodi nazad na platformu.

**Obavještenja bez zatrpavanja:** pametni dnevni/sedmični sažetak („u tvojoj grupi: 3 nova prijedloga, 1 glasanje ističe sutra“), tihi sati, korisnik bira šta je hitno. Uživo događaji: video sastanci i „pitaj instituciju“ (AMA) s predstavnicima vlasti ili firmi.

## 6. AI asistent @Zajedno (bot)

Bot koji radi kao bot na X-u: korisnik u bilo kojem komentaru ili chatu napiše **@Zajedno** i pitanje, a bot odgovori javno u istoj niti (ili privatno, ako korisnik izabere). Bot je uvijek jasno označen kao AI.

**Šta bot radi:**

| Mogućnost | Primjer |
|---|---|
| Odgovara na pitanja o problemu | „@Zajedno koliko ljudi u Tuzli ima problem s visokim računom za struju?“ → broj, trend, mapa |
| Sažima diskusiju | „@Zajedno sažmi ovu nit“ → glavne tačke, prijedlozi, otvorena pitanja |
| Nalazi slične probleme i rješenja | „Ovaj problem je riješen u Zenici 2025. – evo inicijative i koordinatora“ |
| Prava i procedure | „Kako da se žalim na račun?“ → koraci, nadležna institucija, rok, obrazac (iz provjerene baze znanja, sa izvorom) |
| Pomaže u pisanju | Formulisanje problema, prijedloga, žalbe instituciji ili peticije |
| Računa | Procjena troška, uštede, koliko po osobi treba za cilj inicijative |
| Provjera činjenica | Daje kontekst uz tvrdnje, s linkovima na izvore; predlaže bilješku zajednice |
| Pomoć oko platforme | „Kako da pokrenem glasanje?“, „Zašto moj prijedlog nije na glasanju?“ |
| Prevodi i pojednostavljuje | Službeni dopis prevodi na jednostavan jezik |

**Kako je napravljen:**

- **LLM (Claude) s alatima:** bot ne „izmišlja“, nego poziva interne alate – pretraga problema, statistika grupe, status prijedloga, baza rješenja, baza znanja. Odgovor uvijek navodi **izvore** (linkove na probleme, dokumente, zakone).
- **RAG nad provjerenom bazom znanja:** zakoni i propisi, procedure žalbi, kontakti institucija, prava pacijenata i socijalna prava, uspješna rješenja s platforme. Bazu održava urednički tim + stručnjaci.
- **Usmjeravanje modela radi troška:** brz i jeftin model (npr. Claude Haiku) za jednostavna pitanja, klasifikaciju i moderaciju; jači model (npr. Claude Sonnet) za sažetke, pravna pitanja i pisanje. Keširanje čestih odgovora („kako se žalim na račun za struju“), dnevna kvota po korisniku.
- **Asinhrona obrada:** spominjanje bota ide u red (queue), odgovor stiže za par sekundi i kao realtime poruka – vršno opterećenje ne ruši chat.
- Zaseban servis `assistant` s vlastitim skaliranjem, mjerenjem troška po zahtjevu i mogućnošću isključivanja jednim prekidačem (feature flag).

**Pravila i zaštita (obavezno):**

- **Neutralnost:** bot nikad ne glasa, ne agituje za ili protiv prijedloga i ne utiče na rangiranje; kod spornih pitanja prikazuje obje strane.
- **Privatnost:** bot vidi samo ono što vidi i korisnik koji ga je pozvao; nikad ne otkriva lične, zdravstvene ili socijalne podatke drugih; ništa ne pamti izvan niti.
- **Zdravlje i pravo:** daje opšte informacije i upućuje na stručnjaka/instituciju – ne postavlja dijagnoze i ne zamjenjuje advokata; u hitnim slučajevima odmah daje brojeve hitnih službi.
- **Kontrola kvaliteta:** ocjena odgovora 👍/👎, prijava pogrešnog odgovora, redovna ručna provjera uzorka, automatski testovi na skupu tipičnih pitanja prije svake nove verzije.
- **Korisnik ima kontrolu:** može utišati bota u svojim nitima; admini grupe mogu podesiti da li bot smije sam ponuditi sažetak (npr. kad nit pređe 50 komentara).
- Zaštita od zloupotrebe: filtriranje pokušaja manipulacije botom (prompt injection) iz sadržaja koji korisnici objavljuju, ograničenja broja poziva.

## 7. Softverska arhitektura

**Princip: modularni monolit za jezgro + izdvojeni servisi samo tamo gdje opterećenje to traži.** Za 1.000.000 korisnika računamo realno **100–200k dnevno aktivnih**, do **20–30k istovremenih** u vršnim satima (npr. kad stigne račun za struju ili tokom glasanja) i desetine miliona redova u tabelama podrške, komentara i glasova. Jezgro (profili, problemi, grupe, prijedlozi, organizacije) ostaje jedna dobro podijeljena aplikacija – brža za razvoj i pouzdanija. **Od početka kao zasebni, nezavisno skalabilni servisi:** chat/realtime, feed, notifikacije, plaćanja i AI asistent. Moduli komuniciraju preko događaja (event bus), pa se svaki dio može skalirati bez diranja ostatka.

| Sloj | Izbor | Zašto |
|---|---|---|
| Web | **Next.js (React, TypeScript)**, PWA | SEO za javne probleme/inicijative, brz start, radi na mobitelu od prvog dana |
| Mobilno | **React Native (Expo)** – Faza 3 | Dijeli tipove i logiku s webom |
| Backend | **NestJS (TypeScript)**, REST + OpenAPI, WebSocket | Jedan jezik u cijelom timu, modularnost ugrađena |
| Baza | **PostgreSQL + PostGIS** | Relacioni model, geografski upiti (problemi u radijusu, po opštini) |
| Keš / redovi | **Redis** + BullMQ | Feed keš, rate limiting, pozadinski poslovi (notifikacije, indeksi) |
| Događaji | **Kafka** (ili managed ekvivalent) | Asinhrona komunikacija modula, feed, analitika, audit |
| Pretraga | **OpenSearch** | Pretraga problema, duplikati, tagovi – skalira na milione dokumenata |
| Analitika | **ClickHouse** | „Snaga grupe“, mape i izvještaji bez opterećenja glavne baze |
| Fajlovi | S3-kompatibilan storage + CDN | Slike, dokumenti, s antivirus skeniranjem |
| Autentikacija | Keycloak ili gotov servis (OIDC), 2FA | Ne pišemo sami sigurnosno kritičan kod |
| Plaćanja | Lokalni procesor (npr. Monri/WSPay) + Stripe za inostranstvo | Kartice u BiH/regionu, dijaspora |
| AI | Claude API (asistent @Zajedno, kategorizacija, sažeci, moderacija); embeddinzi u **pgvector**; govor-u-tekst za glasovne poruke | Bot, duplikati, preporuke, „slični problemi“, pristupačnost |
| Infrastruktura | Docker, Kubernetes (ili managed PaaS na početku), Terraform, hosting u EU | Skaliranje, GDPR |
| Observability | OpenTelemetry, Grafana/Prometheus, Sentry | Greške i performanse vidimo prije korisnika |

**Feed:** hibridni model – za obične korisnike i grupe *fan-out on write* (objava se unaprijed upisuje u Redis feedove pratilaca), a za vrlo velike grupe i organizacije (desetine hiljada članova) *fan-out on read* uz keš. Rangiranje: svježina, angažman, blizina, interesi; u Fazi 4 ML model.

**Skaliranje na 1.000.000 korisnika:**

- **Baza:** PostgreSQL primarna + 2–3 read replike, PgBouncer za konekcije; particionisanje velikih tabela (`Support`, `Vote`, `Comment`, `Notification`, `AuditLog`) po vremenu/grupi; arhiviranje starih podataka.
- **Brojači** (podrška, članovi, glasovi) se vode u Redisu i periodično upisuju u bazu – provjera praga od 10% je O(1), ne broji se cijela tabela.
- **Glasanje:** glasovi idu u red (queue) i obrađuju se idempotentno – vršno opterećenje ne može izgubiti ni duplirati glas.
- **Realtime:** WebSocket gateway horizontalno skaliran (Redis pub/sub ili NATS), cilj 30k+ istovremenih konekcija.
- **Aplikacija:** stateless kontejneri iza load balancera, autoskaliranje u Kubernetesu; CDN za sav statički sadržaj i slike (automatsko smanjivanje slika).
- **Otpornost:** rate limiting po korisniku i IP-u, zaštita od DDoS-a (WAF/CDN), backup s point-in-time oporavkom, cilj dostupnosti 99,9%.
- **Troškovi:** procjena infrastrukture u punom obimu ~3.000–8.000 EUR mjesečno (zavisno od provajdera i obima medija).

**Osnovni podaci (entiteti):** `User`, `Profile`, `Location` (hijerarhija + PostGIS geometrija), `Category` (stablo), `Problem`, `ProblemAffected` („i ja“), `Group`, `Membership`, `Post`, `Comment`, `Proposal`, `ProposalVersion`, `Support`, `Vote`, `Initiative`, `Contribution`, `VolunteerSignup`, `Organization`, `OrgMember`, `VulnerableCase`, `Follow`/`Mute`/`Block`, `Notification`, `Report`, `AuditLog`.

### Sigurnost, privatnost i pravni okvir (kritično!)

- Podaci o **zdravlju i socijalnoj ugroženosti su posebna kategorija** (GDPR / zakon o zaštiti ličnih podataka u BiH i regionu): šifrovanje, odvojena tabela, minimalan pristup, izričita saglasnost, pravo na brisanje.
- Javno se prikazuje **samo nivo opštine/mjesne zajednice**, nikad tačna adresa. Analitika ne prikazuje grupe manje od 10 osoba (k-anonimnost).
- **Prikupljanje novca** za humanitarne svrhe je zakonski regulisano (dozvole, namjenski računi): u startu raditi preko verifikovanih partnerskih organizacija; platforma ne drži novac na svom računu bez pravnog savjeta. Obavezna pravna konsultacija prije Faze 3.
- Zaštita od manipulacije glasanjem: verifikacija telefona/identiteta, detekcija botova i višestrukih naloga, rate limiting, revizorski trag svakog glasa.

## 8. Faze razvoja

| Faza | Trajanje | Isporuka |
|---|---|---|
| **0 – Otkrivanje** | 4 sedmice | Intervjui s 30–50 budućih korisnika, provjera i dorada početne taksonomije problema s korisnicima, wireframe/prototip u Figmi, pravna analiza (podaci, donacije), dizajn sistem, arhitektura i CI/CD postavljeni. |
| **1 – MVP** | 3 mjeseca | Registracija + upitnik („maska“), unos problema, „i ja imam ovaj problem“, automatske grupe po kategoriji i lokaciji, diskusije/komentari, osnovni feed s filterima, praćenje/utišavanje/blokiranje, mapa problema, **kartica problema sa statusnom trakom i nadležnom institucijom**, tipovi komentara, osnovna moderacija, admin panel, **prva verzija bota @Zajedno** (pomoć oko platforme, slični problemi, sažetak niti). **Pilot: 2–3 grada + okolna sela, 1.000–5.000 korisnika.** |
| **2 – Zajedničko odlučivanje** | 2–3 mjeseca | Prijedlozi, podrška, prag 10%, glasanje, inicijative s zadacima i volonterima, organizacije (uloge, članstvo), chat u realnom vremenu s tematskim sobama, notifikacije i pametni sažeci, indeks „snage grupe“, kartica rješenja s mapom argumenata i poređenjem, oznake stručnjaka, podsticaj prije objave, bot: prava i procedure (baza znanja), pomoć u pisanju prijedloga. Biznis prilike iz kataloga na kartici problema i iskazivanje interesa („učestvovao bih“, bez novca). |
| **3 – Doprinosi i mobilne aplikacije** | 3 mjeseca | Uplate i obećanja, transparentni izvještaji, lista ugroženih uz partnerske organizacije, verifikacija identiteta, iOS/Android aplikacije, glasovne poruke s prepisom, SMS/Viber obavještenja, verifikovani nalozi institucija, baza „riješeno negdje drugo“, prve zajedničke nabavke i kolektivna pregovaranja (prilike niskog rizika iz kataloga) s obećanjem uloga po principu sve-ili-ništa. Javno lansiranje → prvih 100.000 korisnika. |
| **4 – Skaliranje i inteligencija** | 6–12 mjeseci, kontinuirano | Rast prema **1.000.000 korisnika** u talasima (po regijama), proširenje infrastrukture (replike, particionisanje, više regiona), AI kategorizacija i detekcija duplikata, personalizovani feed (ML), bilješke zajednice, napredni bot (provjera činjenica, proračuni, proaktivni sažeci), prijevodi, uživo događaji s institucijama, izvještaji za institucije i medije, javni API, biznis prilike visokog rizika (stambene zadruge, investicioni fond dijaspore, radničko preuzimanje firmi) uz licencirane partnere. |

Ukupno do javnog lansiranja: **~10–12 mjeseci**; do 1.000.000 korisnika: **~18–24 mjeseca**. Arhitektura je od prvog dana dizajnirana za puni obim, ali se infrastruktura plaća i širi postepeno, kako korisnici rastu. Svaka faza završava produkcijskim izdanjem – ništa se ne gradi „u ladicu“.

## 9. Tim i način rada

- **Jezgro (Faze 0–2):** product owner, UX/UI dizajner, tech lead (arhitekta), 3 full-stack TypeScript developera, 1 QA/automatizacija, DevOps (pola radnog vremena), community manager/moderator.
- **Faza 3+:** +2 mobilna developera, +2 backend, +1 DevOps/SRE (dežurstvo 24/7), pravnik, data analitičar/ML inženjer, AI inženjer (bot i baza znanja), urednik baze znanja, sigurnosni inženjer.
- **Moderacija na 1M korisnika:** tim od 10–20 moderatora (dio volontera iz zajednice s ovlaštenjima), uz AI predfiltriranje koje rješava većinu jasnih slučajeva.
- **Proces:** dvosedmični sprintovi, demo za pilot-zajednicu na kraju svakog sprinta, feature flagovi, trunk-based razvoj.
- **Kvalitet:** code review za svaku izmjenu; automatski testovi (unit, integracioni, E2E s Playwrightom) u CI; staging okruženje; migracije baze verzionisane; load test na 1M korisnika i 30k istovremenih prije Faze 4 (i na 100k/5k prije javnog lansiranja); chaos testovi otpornosti; sigurnosni pentest prije Faze 3; WCAG pristupačnost (i za starije osobe na selu – veliki tekst, jednostavan tok, rad na slabom internetu).

## 10. Mjere uspjeha (KPI)

Vrijeme od prijave problema do prvog prijedloga rješenja · % problema s odgovorom nadležne institucije · % riješenih problema · udio komentara označenih kao korisni · % pozitivnih ocjena odgovora bota i trošak bota po aktivnom korisniku · broj registrovanih i aktivnih korisnika (DAU/MAU) · % korisnika koji su prijavili ili potvrdili problem · broj grupa sa ≥50 članova · prijedlozi koji su prešli prag od 10% · održana glasanja i izlaznost · pokrenute i **završene** inicijative · prikupljena sredstva i volonterski sati · vrijeme odgovora moderacije · zadržavanje korisnika nakon 30/90 dana.

## 11. Glavni rizici i odgovor

| Rizik | Odgovor |
|---|---|
| Prazna platforma na početku („hladan start“) | Pilot u ograničenom broju mjesta, saradnja s mjesnim zajednicama i udruženjima, unaprijed popunjena taksonomija |
| Spam, lažni nalozi, manipulacija glasanjem | Nivoi verifikacije, reputacija, AI + ljudska moderacija |
| Zloupotreba donacija | Novac samo preko verifikovanih organizacija, javni izvještaji, pledge model |
| Curenje osjetljivih podataka | Privatnost po dizajnu, šifrovanje, minimalni podaci, redovni audit |
| Politizacija i govor mržnje | Jasna pravila zajednice, brza moderacija, transparentan žalbeni postupak |
| Bot daje pogrešan ili pristrasan odgovor | Odgovori samo uz izvore iz provjerene baze, neutralnost po pravilima, ocjene i ručna provjera, testni skup pitanja prije svake verzije |
| Troškovi AI-ja rastu s korisnicima | Usmjeravanje na jeftiniji model, keš čestih odgovora, kvote, mjesečni budžet s automatskim upozorenjem |
| Preširok obim | Strogo poštovanje faza; svaka nova ideja ide u backlog i prioritizuje se po KPI-jevima |

## 12. Prvi koraci (naredne 2 sedmice)

1. Potvrditi viziju, ciljnu regiju pilota i budžet.
2. Pregledati početnu taksonomiju problema ([TAKSONOMIJA_PROBLEMA.md](TAKSONOMIJA_PROBLEMA.md)) s pilot-zajednicom i stručnjacima, dopuniti nadležne institucije po kategorijama. Iz [kataloga biznis prilika](BIZNIS_PRILIKE.md) odabrati 2–3 prilike za brzi start u pilot mjestima.
3. Odabrati 2–3 pilot lokacije i partnerske organizacije.
4. Angažovati UX dizajnera i tech leada; napraviti klikabilni prototip osnovnog toka (upitnik → problem → grupa → prijedlog).
5. Postaviti repozitorij (monorepo: `apps/web`, `apps/api`, `packages/shared`), CI/CD i staging okruženje.
6. Pravna konsultacija: zaštita ličnih podataka i pravila humanitarnog prikupljanja sredstava.
7. Popisati 50 najčešćih pitanja korisnika i nadležne institucije po kategorijama – osnova baze znanja za bota @Zajedno.
