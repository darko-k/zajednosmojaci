# Taksonomija problema – prijedlog grupisanja

> Generisano iz [`data/taksonomija.yaml`](../data/taksonomija.yaml) skriptom `scripts/generisi_taksonomiju.py` – ne uređivati ručno.

**20 oblasti · 74 kategorija · 308 vrsta problema** – početna lista koja se uvozi u platformu prvog dana. Korisnici predlažu nove probleme, moderatori ih odobravaju i dodaju u YAML. Zajednička biznis rješenja za ove probleme: [Biznis prilike](BIZNIS_PRILIKE.md).

## Kako se problemi grupišu

Svaki prijavljeni problem ima tri osi: **šta** (oblast → kategorija → problem), **gdje** (geografski nivo i tip naselja) i **koga pogađa** (populacija). Iz toga platforma automatski pravi grupe:

- **Osnovna grupa:** problem × općina – npr. *„Struja – visok račun – Tuzla“*.
- **Agregacija naviše:** Kanton / regija → Entitet / distrikt → Država – vidi se koliko je problem raširen i gdje je najjači.
- **Ukrštene grupe:** problem × pogođena populacija × kanton-regija – npr. *„Penzioneri – visok račun za struju – Tuzlanski kanton“*.
- **Privatnost:** grupa s manje od 10 članova nije javno vidljiva.
- **Spajanje sličnih:** AI predlaže spajanje kad je sličnost opisa > 0.85; odobrava moderator.

## Dimenzije

| Dimenzija | Vrijednosti |
|---|---|
| Geografski nivo | Mjesto / naselje / selo · Mjesna zajednica · Općina / opština / grad · Kanton / regija · Entitet / distrikt · Država · Dijaspora (izvan zemlje) |
| Tip naselja | Grad · Prigradsko naselje · Selo · Planinsko / udaljeno naselje |
| Pogođena populacija | Penzioneri i starije osobe · Porodice s djecom · Samohrani roditelji · Mladi (15–30) · Studenti i učenici · Osobe s invaliditetom · Hronični bolesnici · Nezaposleni · Zaposleni radnici · Poljoprivrednici · Mali poduzetnici i obrtnici · Povratnici i raseljena lica · Nacionalne manjine (uključujući Rome) · Žrtve nasilja · Dijaspora · Vlasnici vozila · Stanari zgrada · Pacijenti |
| Ozbiljnost (1–5) | **1** Smetnja – otežava svakodnevicu · **2** Značajan trošak ili gubitak vremena · **3** Ozbiljno pogađa kvalitet života ili prihode · **4** Ugrožava zdravlje, sigurnost ili egzistenciju · **5** Hitno – neposredna opasnost po život ili krov nad glavom |
| Tip rješenja | Zagovaranje i pritisak na instituciju (peticija, zahtjev, sastanak) · Pravna pomoć i kolektivna žalba / tužba · Zajednička nabavka (energenti, materijal, usluge) · Humanitarna akcija (novac, stvari, hrana) · Volonterska akcija (rad, čišćenje, popravke) · Zajednički biznis / zadruga · Informisanje i edukacija · Medijska kampanja · Samoorganizacija zajednice (dežurstva, prevoz, čuvanje) |

## Pregled oblasti

| # | Oblast | Kategorije | Problema |
|---|---|---|---|
| 1 | 🛒 [Troškovi života i domaćinstva](#1-troskovi-zivota) | Hrana i osnovne namirnice, Dugovi, krediti i banke, Telekomunikacije i pretplate, Osiguranje, Porezi, takse i nameti | 20 |
| 2 | ⚡ [Energija](#2-energija) | Struja, Grijanje, Gorivo, Energetska efikasnost | 18 |
| 3 | 💧 [Voda i kanalizacija](#3-voda-kanalizacija) | Vodosnabdijevanje, Računi za vodu, Kanalizacija i otpadne vode | 12 |
| 4 | 🏘️ [Komunalne usluge i lokalna infrastruktura](#4-komunalije) | Otpad, Lokalni putevi i ulice, Javni prostor, Životinje lutalice | 17 |
| 5 | 🏠 [Stanovanje](#5-stanovanje) | Dostupnost stanovanja, Stambene zgrade, Imovinsko-pravni odnosi, Zakupci i stanodavci | 17 |
| 6 | 🚗 [Saobraćaj i vozila](#6-saobracaj-vozila) | Kvarovi specifičnih modela vozila, Servisi i trgovina vozilima, Troškovi vozila, Javni prevoz, Sigurnost i organizacija saobraćaja | 25 |
| 7 | 🩺 [Zdravlje](#7-zdravlje) | Pristup zdravstvenoj zaštiti, Lijekovi i pomagala, Bolesti i stanja, Mentalno zdravlje, Liječenje u inostranstvu i skupi tretmani, Stomatologija, Njega starijih i nemoćnih | 33 |
| 8 | 🤝 [Socijalna zaštita i ugroženost](#8-socijalna-zastita) | Siromaštvo, Penzije i penzioneri, Porodica i djeca, Osobe s invaliditetom, Nasilje i zaštita, Posebno ugrožene grupe | 27 |
| 9 | 💼 [Rad i zapošljavanje](#9-rad-zaposljavanje) | Zapošljavanje, Prava radnika, Odlazak radne snage | 17 |
| 10 | 🎓 [Obrazovanje i djeca](#10-obrazovanje) | Predškolsko, Osnovne i srednje škole, Visoko obrazovanje, Djeca i mladi – slobodno vrijeme | 18 |
| 11 | 🌾 [Poljoprivreda i selo](#11-poljoprivreda-selo) | Proizvodnja, Štete, Zemljište, Život na selu | 17 |
| 12 | 🏭 [Poduzetništvo i lokalna ekonomija](#12-poduzetnistvo) | Poslovno okruženje, Lokalni razvoj, Digitalna ekonomija | 14 |
| 13 | 🌳 [Okoliš i klima](#13-okolis) | Zrak, Vode i priroda, Buka i svjetlosno zagađenje, Urbanizam i zelene površine | 12 |
| 14 | 🚨 [Prirodne nepogode i krizne situacije](#14-nepogode-sigurnost) | Nepogode, Zaštita i spašavanje | 10 |
| 15 | 🛡️ [Javna sigurnost](#15-javna-sigurnost) | Kriminal, Online sigurnost, Rad policije i pravosuđa | 10 |
| 16 | 🧾 [Prava potrošača](#16-prava-potrosaca) | Kupovina i usluge, Javna preduzeća | 7 |
| 17 | ⚖️ [Uprava, pravosuđe i dokumenti](#17-uprava-pravosudje) | Administracija, Pravosuđe, Korupcija | 11 |
| 18 | 📶 [Internet i digitalna infrastruktura](#18-digitalna-infrastruktura) | Povezanost, Digitalna uključenost | 6 |
| 19 | ✈️ [Iseljavanje, dijaspora i povratak](#19-migracije-dijaspora) | Dijaspora, Povratak, Iseljavanje | 8 |
| 20 | 🎭 [Zajednica, kultura i sport](#20-zajednica-kultura) | Mjesna zajednica, Kultura i sport, Suživot i ljudska prava | 9 |

## Kompletna lista problema

<a id="1-troskovi-zivota"></a>

### 1. 🛒 Troškovi života i domaćinstva

**Hrana i osnovne namirnice**

- Visoke i rastuće cijene osnovnih namirnica `visoke-cijene-namirnica`
- Velike razlike u cijenama istih proizvoda među trgovinama `razlike-cijena-trgovine`
- Loš kvalitet ili neispravna hrana `kvalitet-hrane`
- Nema trgovine ili je predaleko (selo) `nedostupna-trgovina-selo`
- Skupa posebna ishrana (dijabetes, celijakija, alergije) `posebna-ishrana`

**Dugovi, krediti i banke**

- Prezaduženost i nemogućnost otplate `prezaduzenost`
- Visoke ili promjenjive kamate (CHF, EURIBOR) `visoke-kamate`
- Visoke bankarske naknade `bankarske-naknade`
- Izvršenja / ovrhe na plaću, penziju ili račun `izvrsenja-ovrhe`
- Brzi krediti i lihvarenje `brzi-krediti-prevare`
- Problemi žiranata `zirant`

**Telekomunikacije i pretplate**

- Visok ili netačan račun (mobitel, internet, TV) `visok-racun-telekom`
- Nepoštene ugovorne obaveze i penali za raskid `ugovorna-obaveza`
- Naplata neovlaštenih usluga (SMS, pretplate) `neovlastene-usluge`

**Osiguranje**

- Odbijena ili umanjena isplata štete `odbijena-steta`
- Spora isplata osiguranja `spora-isplata`
- Skupe police osiguranja `skupe-police`

**Porezi, takse i nameti**

- RTV taksa i slični obavezni nameti `rtv-taksa`
- Porez na imovinu `porez-na-imovinu`
- Komunalne i administrativne takse `komunalne-takse`

<a id="2-energija"></a>

### 2. ⚡ Energija

**Struja**

- Visok ili nejasan račun za struju `visok-racun-struja`
- Česti nestanci struje `nestanci-struje`
- Nizak ili nestabilan napon (kvarovi uređaja) `nizak-napon`
- Skup ili spor novi priključak `prikljucak-struja`
- Sporno brojilo, procjena potrošnje, korekcije unazad `brojilo-obracun`
- Isključenje zbog duga `iskljucenje-struja`
- Prepreke za solarne panele i status kupca-proizvođača `solarni-prosumer`
- Dotrajala mreža, stubovi i kablovi `stara-mreza`

**Grijanje**

- Visoka cijena daljinskog grijanja `daljinsko-grijanje-cijena`
- Slabo grijanje ili prekidi `daljinsko-grijanje-kvalitet`
- Naplata grijanja isključenim stanovima `naplata-iskljucenih`
- Skupa drva, pelet i ugalj `ogrjev-cijena`
- Nestašica ili loš kvalitet ogrjeva `ogrjev-dostupnost`
- Cijena i dostupnost plina `plin`

**Gorivo**

- Visoka cijena goriva `cijena-goriva`
- Sumnja u kvalitet goriva `kvalitet-goriva`

**Energetska efikasnost**

- Loša izolacija kuće ili zgrade `losa-izolacija`
- Nedostupne subvencije za izolaciju, stolariju, toplotne pumpe `subvencije-ee`

<a id="3-voda-kanalizacija"></a>

### 3. 💧 Voda i kanalizacija

**Vodosnabdijevanje**

- Redukcije i nestašice vode `redukcije-vode`
- Nema javnog vodovoda (seoski / lokalni vodovod) `nema-vodovoda`
- Nepitka ili zamućena voda `kvalitet-vode`
- Nizak pritisak vode `nizak-pritisak`
- Dotrajala mreža i česti kvarovi `gubici-mreza`

**Računi za vodu**

- Visok ili netačan račun za vodu `visok-racun-voda`
- Zajedničko brojilo u zgradi – nepravedna raspodjela `zajednicko-brojilo`
- Skup priključak na vodovod `prikljucak-voda`

**Kanalizacija i otpadne vode**

- Nema kanalizacije `nema-kanalizacije`
- Septičke jame i izlivanje `septicke-jame`
- Plavljenje ulica i podruma pri kiši `atmosferska-kanalizacija`
- Otpadne vode u rijekama i potocima `izlivanje-u-rijeke`

<a id="4-komunalije"></a>

### 4. 🏘️ Komunalne usluge i lokalna infrastruktura

**Otpad**

- Neredovan odvoz smeća `neredovan-odvoz`
- Divlje deponije `divlje-deponije`
- Nema reciklaže i odvojenog prikupljanja `nema-reciklaze`
- Nema odvoza kabastog otpada `kabasti-otpad`
- Visoka cijena odvoza smeća `cijena-odvoza`

**Lokalni putevi i ulice**

- Rupe i oštećen asfalt `rupe-asfalt`
- Neasfaltiran put do naselja `neasfaltiran-put`
- Loše zimsko održavanje (snijeg, led) `zimsko-odrzavanje`
- Nema trotoara ili su neprohodni `trotoari`
- Nepristupačnost za osobe s invaliditetom i kolica `prilaz-invalidi`

**Javni prostor**

- Ne radi ili nema javne rasvjete `javna-rasvjeta`
- Zapušteni parkovi i dječija igrališta `parkovi-igralista`
- Održavanje groblja `groblja`
- Nema javnih toaleta `javni-wc`

**Životinje lutalice**

- Psi lutalice i napadi `psi-lutalice`
- Nema azila ili su prenapučeni `azili`
- Naknada štete za ugriz `naknada-ugriz`

<a id="5-stanovanje"></a>

### 5. 🏠 Stanovanje

**Dostupnost stanovanja**

- Visoke kirije `visoke-kirije`
- Nedostupne cijene stanova `cijene-stanova`
- Mladi ne mogu riješiti stambeno pitanje `mladi-stan`
- Nedostatak socijalnih i neprofitnih stanova `socijalni-stanovi`
- Beskućništvo ili prijetnja deložacijom `beskucnistvo`

**Stambene zgrade**

- Loš rad upravitelja zgrade `upravitelj-zgrade`
- Neispravan lift `lift`
- Oštećena fasada, krov ili instalacije `fasada-krov`
- Sporovi oko zajedničkih troškova `zajednicki-troskovi`
- Komšijski sporovi (buka, prostor) `komsijski-sporovi`

**Imovinsko-pravni odnosi**

- Legalizacija objekata `legalizacija`
- Neusklađen katastar i zemljišne knjige `katastar-gruntovnica`
- Nasljeđivanje i ostavinski postupci `nasljedjivanje`
- Napušteni i opasni objekti u susjedstvu `ruiniranje-objekti`

**Zakupci i stanodavci**

- Zakup bez ugovora `neprijavljen-zakup`
- Nevraćen depozit `povrat-depozita`
- Nezakonito iseljenje `nezakonito-iseljenje`

<a id="6-saobracaj-vozila"></a>

### 6. 🚗 Saobraćaj i vozila

**Kvarovi specifičnih modela vozila**
<br>_Korisnik bira marku, model, godište i motor – grupa se pravi po modelu (npr. "Mjenjač DSG – VW Golf 7")._

- Ponavljajući kvar / fabrička greška modela `fabricka-greska`
- Opoziv (recall) koji se ne provodi kod nas `opoziv-vozila`
- Skupi ili nedostupni rezervni dijelovi `rezervni-dijelovi`
- Problemi sa softverom i elektronikom vozila `softver-vozila`
- Punjači i servis električnih vozila `elektricna-vozila`

**Servisi i trgovina vozilima**

- Prevara ili loš rad servisa `prevara-servis`
- Vraćena kilometraža i skriveni kvarovi kod kupovine `vracena-kilometraza`
- Odbijena garancija `garancija-vozila`

**Troškovi vozila**

- Visoki troškovi registracije `registracija`
- Problemi na tehničkom pregledu `tehnicki-pregled`
- Skupo obavezno osiguranje `ao-osiguranje`
- Carina i uvoz vozila `carina-uvoz`
- Ekološke takse i ograničenja za starija vozila `ekoloske-takse`

**Javni prevoz**

- Nema autobuske linije (selo) `nema-linije`
- Rijetki polasci i kašnjenja `rijetki-polasci`
- Skupe karte `cijena-karte`
- Prevoz učenika `prevoz-djaka`
- Nema povlaštenog prevoza za penzionere i osobe s invaliditetom `prevoz-penzionera`
- Dotrajali autobusi, tramvaji, vozovi `dotrajala-vozila`

**Sigurnost i organizacija saobraćaja**

- Opasna dionica ili raskrsnica `opasna-dionica`
- Nema pješačkog prelaza ili semafora kod škole `nema-pjesackog`
- Nedostatak parkinga `parking`
- Saobraćajne gužve `guzve`
- Sporne kazne i radari `kazne-radari`
- Nema biciklističkih staza `biciklisticke-staze`

<a id="7-zdravlje"></a>

### 7. 🩺 Zdravlje

**Pristup zdravstvenoj zaštiti**

- Duge liste čekanja (pregledi, operacije, dijagnostika) `liste-cekanja`
- Nedostatak ljekara i specijalista `nedostatak-ljekara`
- Nema ambulante na selu `ambulanta-selo`
- Spora ili nedostupna hitna pomoć `hitna-pomoc`
- Nema zdravstvenog osiguranja `nema-zdravstvenog`
- Traženje mita i "veze" `mito-zdravstvo`
- Loš odnos prema pacijentima `los-tretman`

**Lijekovi i pomagala**

- Lijek nije na listi esencijalnih lijekova `lijek-nije-na-listi`
- Nestašica lijeka `nestasica-lijeka`
- Visoka participacija i skupi lijekovi `skupi-lijekovi`
- Nedostupna pomagala (kolica, slušni aparati, pumpe, senzori) `ortopedska-pomagala`

**Bolesti i stanja**
<br>_Korisnik bira dijagnozu iz šifrarnika (MKB-10) ili slobodno; podaci su posebno zaštićeni i javno se prikazuju samo agregirano._

- Onkološke bolesti (dijagnostika, terapija, putovanja na terapiju) `onkoloske`
- Dijabetes `dijabetes`
- Kardiovaskularne bolesti `kardiovaskularne`
- Bubrežne bolesti i dijaliza `bubrezne-dijaliza`
- Rijetke bolesti `rijetke-bolesti`
- Autoimune bolesti `autoimune`
- Neurološke bolesti (MS, Parkinson, epilepsija, demencija) `neuroloske`
- Bolesti djece i razvojne poteškoće (autizam, kašnjenje u razvoju) `djecje-bolesti`
- Posljedice infekcija i dugi COVID `dugi-covid`

**Mentalno zdravlje**

- Nedostupna ili skupa psihoterapija `nedostupna-psihoterapija`
- Depresija i anksioznost `depresija-anksioznost`
- Ovisnosti (alkohol, droga, kockanje) `ovisnosti`
- PTSP i posljedice rata `ptsp`
- Mentalno zdravlje djece i mladih `mentalno-mladi`

**Liječenje u inostranstvu i skupi tretmani**

- Troškovi liječenja u inostranstvu `troskovi-inostranstvo`
- Odbijen zahtjev fonda zdravstvenog osiguranja `odbijen-zahtjev-fond`
- Potrebna humanitarna pomoć za liječenje `humanitarno-lijecenje`

**Stomatologija**

- Skupe stomatološke usluge `skupa-stomatologija`
- Nedostupna dječija stomatologija `djecja-stomatologija`

**Njega starijih i nemoćnih**

- Nema mjesta u domovima za starije `nema-doma-starih`
- Skupa kućna njega `skupa-njega`
- Nedostupna palijativna njega `palijativa`

<a id="8-socijalna-zastita"></a>

### 8. 🤝 Socijalna zaštita i ugroženost

**Siromaštvo**

- Nema novca za hranu, lijekove ili račune `nema-za-osnovno`
- Energetsko siromaštvo (ne može platiti grijanje / struju) `energetsko-siromastvo`
- Odbijena ili premala socijalna pomoć `socijalna-pomoc`
- Potrebna odjeća, obuća, školski pribor `odjeca-obuca`

**Penzije i penzioneri**

- Niske penzije `niske-penzije`
- Ostvarivanje penzije iz inostranstva `penzija-inostranstvo`
- Neuplaćeni doprinosi – nedostaje radni staž `nedostaje-staz`
- Usamljenost i izolacija starijih `usamljenost-starih`

**Porodica i djeca**

- Nizak ili neisplaćen dječiji dodatak `djecji-dodatak`
- Nejednake porodiljske naknade `porodiljsko`
- Neplaćena alimentacija `alimentacija`
- Samohrani roditelji bez podrške `samohrani`
- Hraniteljstvo i djeca bez roditeljskog staranja `hraniteljstvo`

**Osobe s invaliditetom**

- Neostvarena prava i naknade `prava-invalidi`
- Nema ličnog asistenta `licni-asistent`
- Nemogućnost zaposlenja `zaposljavanje-invalidi`
- Nepristupačni objekti i usluge `pristupacnost-objekata`
- Status roditelja-njegovatelja `roditelj-njegovatelj`

**Nasilje i zaštita**

- Nasilje u porodici `nasilje-u-porodici`
- Nedostatak sigurnih kuća `sigurne-kuce`
- Zlostavljanje i iskorištavanje starijih `zlostavljanje-starih`
- Trgovina ljudima i prisilni rad `trgovina-ljudima`

**Posebno ugrožene grupe**

- Položaj Roma (dokumenti, stanovanje, škola) `romi`
- Beskućnici `beskucnici`
- Raseljena lica i povratnici `raseljeni-povratnici`
- Migranti i izbjeglice `migranti`
- Civilne žrtve rata i porodice nestalih `zrtve-rata`

<a id="9-rad-zaposljavanje"></a>

### 9. 💼 Rad i zapošljavanje

**Zapošljavanje**

- Ne mogu naći posao `nezaposlenost`
- Zapošljavanje preko "veze" i stranke `zaposljavanje-veze`
- Mladi bez prvog posla i pripravništva `mladi-bez-iskustva`
- Teško zapošljavanje osoba 50+ `50-plus`
- Nedostupna prekvalifikacija `prekvalifikacija`

**Prava radnika**

- Niske plate `niske-plate`
- Neisplaćene plate `neisplacene-plate`
- Neuplaćeni doprinosi `neuplaceni-doprinosi`
- Rad na crno `rad-na-crno`
- Neplaćen prekovremeni rad `prekovremeni`
- Mobing i uznemiravanje `mobing`
- Nesigurni uslovi rada `sigurnost-na-radu`
- Diskriminacija (trudnice, godine, porijeklo) `diskriminacija-rad`
- Onemogućavanje sindikalnog organizovanja `sindikat`

**Odlazak radne snage**

- Odlazak mladih i stručnjaka `odliv-mozgova`
- Prava stranih radnika `strani-radnici`
- Sezonski rad u inostranstvu i prevare agencija `sezonski-rad`

<a id="10-obrazovanje"></a>

### 10. 🎓 Obrazovanje i djeca

**Predškolsko**

- Nema mjesta u vrtiću `nema-mjesta-vrtic`
- Skup vrtić `cijena-vrtica`
- Nema vrtića u naselju `nema-vrtica-selo`

**Osnovne i srednje škole**

- Loši uslovi u školi (grijanje, toaleti, oprema) `uslovi-skola`
- Skupi udžbenici i česte promjene `udzbenici`
- Vršnjačko nasilje `vrsnjacko-nasilje`
- Sigurnost oko škole `sigurnost-skole`
- Zatvaranje područnih škola `zatvaranje-skola`
- Zastarjeli programi i kvalitet nastave `kvalitet-nastave`
- Nema podrške za djecu s posebnim potrebama (asistenti) `djeca-posebne-potrebe`
- Segregacija i podijeljene škole `dvije-skole-pod-krovom`

**Visoko obrazovanje**

- Visoke školarine `skolarine`
- Nedostatak studentskog smještaja `studentski-smjestaj`
- Nedostupne stipendije `stipendije`
- Priznavanje diploma `priznavanje-diploma`

**Djeca i mladi – slobodno vrijeme**

- Nema sadržaja za djecu i mlade `nema-sadrzaja-mladi`
- Nema sportskih terena i dvorana `sportski-tereni`
- Ovisnost o ekranima i online rizici `ekrani-ovisnost`

<a id="11-poljoprivreda-selo"></a>

### 11. 🌾 Poljoprivreda i selo

**Proizvodnja**

- Niska otkupna cijena i neisplaćen otkup `otkup-cijena`
- Nema gdje prodati proizvode `plasman`
- Kasni ili nedostupni poticaji `poticaji`
- Skupi đubrivo, sjeme, stočna hrana, gorivo `inputi-cijena`
- Zastarjela ili nedostupna mehanizacija `mehanizacija`
- Nema sistema navodnjavanja `navodnjavanje`
- Nelojalna konkurencija uvoza `nelojalan-uvoz`

**Štete**

- Štete od grada, mraza, suše, poplava `steta-nepogode`
- Štete od divljači `steta-divljac`
- Bolesti životinja i veterinarska služba `bolesti-stoke`
- Nedostupno osiguranje usjeva i stoke `osiguranje-usjeva`

**Zemljište**

- Neuređeno vlasništvo nad zemljištem `neuredjeno-vlasnistvo`
- Zakup državnog zemljišta `zakup-drzavnog`
- Minirano zemljište `minirano-zemljiste`

**Život na selu**

- Odumiranje sela i odlazak mladih `odumiranje-sela`
- Udaljenost od pošte, banke, ambulante, škole `udaljenost-usluga`
- Stari ljudi sami na selu `stari-sami`

<a id="12-poduzetnistvo"></a>

### 12. 🏭 Poduzetništvo i lokalna ekonomija

**Poslovno okruženje**

- Spora i skupa registracija i dozvole `birokratija-firma`
- Parafiskalni nameti `parafiskalni-nameti`
- Visoko opterećenje rada `porezno-opterecenje`
- Kasna plaćanja i nenaplaćena potraživanja `kasna-placanja`
- Nedostupni krediti i garancije `pristup-kreditima`
- Neujednačene i selektivne inspekcije `inspekcije`
- Nelojalna konkurencija sive ekonomije `siva-ekonomija`
- Netransparentne javne nabavke `javne-nabavke`

**Lokalni razvoj**

- Nema investicija i radnih mjesta `nema-investicija`
- Zatvorene fabrike i neriješena privatizacija `zatvorene-fabrike`
- Neiskorišten turistički potencijal `turizam`
- Prepreke za osnivanje zadruga i udruženja `zadruge`

**Digitalna ekonomija**

- Ograničena online plaćanja i primanja iz inostranstva `online-placanja`
- Status freelancera i rada na daljinu `rad-od-kuce`

<a id="13-okolis"></a>

### 13. 🌳 Okoliš i klima

**Zrak**

- Zagađen zrak (smog) `zagadjen-zrak`
- Zagađenje iz fabrika i termoelektrana `industrijsko-zagadjenje`
- Paljenje otpada i guma `paljenje-otpada`

**Vode i priroda**

- Male hidroelektrane i uništavanje rijeka `male-hidroelektrane`
- Zagađene rijeke i jezera `zagadjene-rijeke`
- Nekontrolisana sječa šuma `sjeca-suma`
- Nelegalna eksploatacija šljunka i kamena `sljunak-pijesak`
- Novi rudnici i štete po okoliš `rudnici`

**Buka i svjetlosno zagađenje**

- Buka (ugostiteljski objekti, saobraćaj, industrija) `buka`

**Urbanizam i zelene površine**

- Prekomjerna gradnja i gubitak zelenih površina `prekomjerna-gradnja`
- Nelegalna gradnja `nelegalna-gradnja`
- Sječa drveća u gradu `drvece`

<a id="14-nepogode-sigurnost"></a>

### 14. 🚨 Prirodne nepogode i krizne situacije

**Nepogode**

- Poplave i nezaštićena korita rijeka `poplave`
- Klizišta `klizista`
- Požari `pozari`
- Zemljotres i nesigurni objekti `zemljotres`
- Suša i toplotni talasi `susa-toplotni-talas`
- Odsječenost naselja zbog snijega `snijeg-izolacija`

**Zaštita i spašavanje**

- Minska polja i neeksplodirana sredstva `mine`
- Nedostatak vatrogasne opreme i jedinica `vatrogasci`
- Nema sistema ranog upozorenja `sistem-uzbunjivanja`
- Spora naknada štete nakon nepogode `naknada-steta`

<a id="15-javna-sigurnost"></a>

### 15. 🛡️ Javna sigurnost

**Kriminal**

- Krađe i provale `kradje-provale`
- Prodaja droge `droga`
- Nasilje na ulici `nasilje-ulica`
- Maloljetnička delinkvencija `maloljetnicka-delinkvencija`

**Online sigurnost**

- Online prevare i krađa podataka `online-prevare`
- Lažne investicije i kripto prevare `lazne-investicije`
- Zloupotreba fotografija i ucjene `zloupotreba-fotografija`
- Govor mržnje i prijetnje na internetu `govor-mrznje-online`

**Rad policije i pravosuđa**

- Spora reakcija policije `spora-reakcija`
- Nekažnjivost i neprocesuirani slučajevi `nekaznjivost`

<a id="16-prava-potrosaca"></a>

### 16. 🧾 Prava potrošača

**Kupovina i usluge**

- Odbijena reklamacija ili garancija `reklamacija-odbijena`
- Problemi s online kupovinom i dostavom `online-kupovina`
- Prevara trgovca ili zanatlije `prevara-trgovac`
- Netačna vaga ili cijena na kasi `vaga-cijena`
- Turističke agencije i otkazana putovanja `agencije-putovanja`

**Javna preduzeća**

- Monopolski položaj i nemogućnost izbora dobavljača `monopol`
- Loš odnos prema korisnicima i spori odgovori na žalbe `los-odnos-korisnici`

<a id="17-uprava-pravosudje"></a>

### 17. ⚖️ Uprava, pravosuđe i dokumenti

**Administracija**

- Spori lični dokumenti, pasoši, izvodi `spori-dokumenti`
- Redovi i šalteri – nema e-usluga `salteri`
- Različita pravila između entiteta / kantona / općina `razlicita-pravila`
- Uskraćen pristup informacijama `pristup-informacijama`

**Pravosuđe**

- Spori sudski postupci `spori-sudovi`
- Nedostupna besplatna pravna pomoć `besplatna-pravna-pomoc`
- Neizvršene presude (posebno protiv države) `neizvrsene-presude`

**Korupcija**

- Traženje mita `mito`
- Nepotizam i stranačko zapošljavanje `nepotizam`
- Zloupotreba javnih sredstava `zloupotreba-sredstava`
- Nezaštićeni uzbunjivači `zastita-uzbunjivaca`

<a id="18-digitalna-infrastruktura"></a>

### 18. 📶 Internet i digitalna infrastruktura

**Povezanost**

- Nema brzog interneta (selo) `nema-interneta`
- Slab mobilni signal `slab-signal`
- Internet sporiji od ugovorenog `spor-internet`

**Digitalna uključenost**

- Starije osobe ne znaju koristiti digitalne usluge `digitalna-pismenost`
- Djeca nemaju računar za školu `nema-uredjaja`
- Nema digitalnog potpisa i e-uprave `e-uprava`

<a id="19-migracije-dijaspora"></a>

### 19. ✈️ Iseljavanje, dijaspora i povratak

**Dijaspora**

- Dokumenti i usluge za dijasporu `dokumenti-dijaspora`
- Glasanje iz inostranstva `glasanje-dijaspora`
- Prepreke za ulaganje dijaspore `investiranje-dijaspora`
- Dvojno zdravstveno i penzijsko osiguranje `dvojno-osiguranje`

**Povratak**

- Uslovi za povratak (posao, stan, škola za djecu) `povratak-uslovi`
- Priznavanje stečenih kvalifikacija `nostrifikacija`

**Iseljavanje**

- Prazna naselja i zgrade `prazna-naselja`
- Razdvojene porodice i djeca bez roditelja kod kuće `porodice-razdvojene`

<a id="20-zajednica-kultura"></a>

### 20. 🎭 Zajednica, kultura i sport

**Mjesna zajednica**

- Neaktivna mjesna zajednica `neaktivna-mz`
- Nema doma kulture ili prostora za okupljanje `nema-doma-kulture`
- Građani ne učestvuju u odlukama (budžet, planovi) `ucesce-gradjana`

**Kultura i sport**

- Nema kulturnih sadržaja `nema-kulturnih-sadrzaja`
- Zatvorene biblioteke `biblioteke`
- Klubovi bez podrške `sportski-klubovi`

**Suživot i ljudska prava**

- Diskriminacija (nacionalna, vjerska, spolna, invaliditet) `diskriminacija`
- Govor mržnje u zajednici `govor-mrznje`
- Neravnopravnost spolova `ravnopravnost-spolova`
