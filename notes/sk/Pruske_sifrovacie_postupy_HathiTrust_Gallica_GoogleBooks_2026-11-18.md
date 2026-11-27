# Pruské (nemecké) šifrovacie a kódovacie postupy 19. storočia: rešerš HathiTrust, Gallica, Google Books (18. 11. 2026)

**Rozsah.** Prehľadané boli plné texty HathiTrust (38 nemeckých, francúzskych a anglických termínov), Gallica (SRU a ContentSearch, 45 dopytov) a Google Books (32 dopytov, roky 1800–1925). Kľúčové pasáže som čítal priamo v texte strany.

**Značky:**
- [P] dobový tlačený prameň prečítaný v plnom texte;
- [S] iba úryvok (snippet), treba overiť na skene;
- [H] hypotéza alebo dedukcia.

## 1. Hlavné nové zistenia

### 1.1 Niethe 1877: priamy opis systému AA z rokov 1856–1869 [P]
**Prameň:** M. Niethe, *Das bei der Chiffrir-Abtheilung des deutschen Reichskanzleramtes eingeführte telegraphische Chiffrirsystem für den allgemeinen praktischen Gebrauch und mit besonderer Berücksichtigung der diplomatischen, militairischen und Börsen-Depeschen*, 2. vyd., Berlin: Chun 1877, 384 s.
- Google Books, **plný náhľad**: https://books.google.com/books?id=sJWNZM2PvwAC
- 1. vydanie: Berlin 1874, vlastným nákladom.

**Poznámka pod čiarou v časti „I. Art und Anwendung der Chiffern“ (s. vii–viii)** je doteraz najpresnejší dobový opis pruskej diplomatickej šifry:
- Podľa Niethovho pôvodného návrhu z **23. 10. 1856** dalo pruské Ministerstvo zahraničných vecí vytlačiť veľký počet zväzkov „Chiffres“. V nich boli slová a čísla zoradené ako v lexikóne.
- Plné číslo (desaťtisíce, tisíce, stovky) stálo iba v hlavičke stĺpca. Ďalej v stĺpci boli uvedené len desiatky a jednotky.
- Exempláre boli **v pároch zhodné**. Každý ďalší pár bol **posunutý o konštantné číslo** (napr. 100) a zväzky boli očíslované.
- Každý zahraničný zastupiteľský úrad dostal niekoľko „Chiffres“. Zhodné druhé exempláre zostávali všetky v centrále.
- Používali sa teda **„natürliche Chiffern“**. Nezasvätený nevedel, kedy depeša prešla na iný „Chiffre“. Misie mohli komunikovať iba s centrálou, nie navzájom.
- Rakúsky generálny štáb v roku 1869 zverejnil (v diele o vojne 1866) rozlúštenú pruskú štátnu depešu. Ministerstvo potom v roku 1869 prijalo Niethove návrhy na posúdenie. Znalci ich označili za „im Allgemeinen anerkennenswerth“, ale za „zu amtlichem Gebrauche nicht geeignet“.
- Niethe uvádza, že dovtedy sa v **(bývalom) Norddeutsches Bundeskanzler-Amt** používali „viele Tausende verschiedener Chiffrirlexika“. Podľa neho úrad potom „vyrobil exempláre, do ktorých sa čísla vpisovali rukou“.

**Niethov vlastný systém (1874/1877):**
- jeden lexikón, približne 5001–31519;
- **„fingirte“ čísla** s kľúčom ±x;
- **hlavný kľúč (HS)** a **„Neuer Schlüssel“ (NS±n)**, ktorý je zakódovaný ako položka lexikónu (hodnoty približne 0–5000);
- n-tá skupina depeše určuje kľúč. Príklad: 5. skupina 5228 = „+11“, potom sa od ostatných skupín odpočíta 11;
- osobitná „Zweite Abtheilung“ na flexiu a interpunkciu;
- tabuľka pre burzové depeše.

Niethe ďalej uvádza, že exempláre vystavené vo Viedni a v Londýne boli ukradnuté. Gallianov *Dictionnaire télégraphique économique et secret* (Paríž 1874, Gallica `bpt6k9610980p`) označuje za plagiát, ktorý vo Francúzsku „amtlich eingeführt“.

**Význam pre projekt:**
- Potvrdzuje a spresňuje Gartenlaube 1882 a Salon 1880.
- **V rokoch 1870–71 platil podľa tohto opisu ešte systém tlačených spárovaných „Chiffres“ s posunom.** Prechod na Niethe-typ sa datuje až po 1874 (Poten 1880: „bei der Chiffrirabtheilung … eingeführt“).
- Prepis o „Tausende … Chiffrirlexika“ treba overiť na skene (nejde o OCR chybu za „Hunderte“?).
- Princíp „pár exemplárov s konštantným posunom čísel“ je obdobou francúzskeho armádneho kľúča z augusta 1870 (INS s posunom strán; pozri `INS_armada_posun_mod99_2026-11-27.md`).

**Recenzie 1. vydania [S]:**
- Jahrbücher für die deutsche Armee und Marine 14 (1875), s. 238 (Google `TmMOAAAAYAAJ`);
- Militär-Literatur-Zeitung 55 (1874), s. 527;
- Mittheilungen über Gegenstände des Artillerie- und Geniewesens 1874, s. 686.

### 1.2 Vojenský „Chiffrirapparat“: posuvné šifrovacie pravítko (Vigenère) [P]
- **Poten (Hg.), *Handwörterbuch der gesamten Militärwissenschaften*, Bd. 2 (1880), heslo „Chiffrirsysteme“, s. 236–237.** HathiTrust `nyp.33433008513149`, sn. 250–251.
  - Kľúčové slovo má 3–5 písmen a text sa delí do skupín podľa dĺžky kľúča.
  - Pomôckou je **„einfacher Apparat … in einem Kästchen“**: pevná abeceda A.A. a pod ňou **posuvník („Schieber“) B.B. s abecedou napísanou dvakrát za sebou**.
  - Príklad: „Feind da“ s kľúčom „wir“ → „bnzimuw“.
  - **Overil som to výpočtom.** Ide o Vigenèra (c = p + k) nad 25-písmenovou abecedou bez „j“.
  - Heslo uvádza aj Niethov systém (AA), Kasiského 1863 a Klübera 1809.
- **G. Voit, *Militär-Geschäftskenntnis* (1885), §16 „Chiffrierschrift“, s. 26–27** (bavorská príručka). Google `p479r_jBee8C`, plný text.
  - Chiffrierapparat sa predával v Berlíne u **Th. Egert, Kochstraße 62**, a v Mníchove u C. F. Zeller. Dal sa aj vyrobiť svojpomocne.
  - Červená jednoduchá abeceda, čierny posuvný prúžok s dvojitou abecedou, kľúč s 3–4 písmenami.
  - Príklad: „Division steht morgen früh vier Uhr südlich Altenbrücken“, kľúč „und“.
  - Podľa opísanej mechaniky ide o variant c = p − k [H]. Príklad v úryvku nie je dokončený, preto overiť na skene.
- **Allgemeine schweizerische Militärzeitung 1884, s. 301–302** (HathiTrust `umn.31951000740171d`): generálštábny dôstojník zboru vydáva signálnemu oddielu „den Chiffrirschlüssel“.

**Význam:** pre poľnú (taktickú) korešpondenciu sa okolo rokov 1880–85 v nemeckej armáde doporučovala ručná polyalfabetická šifra s posuvným pravítkom. Pre rok 1870 to zatiaľ nie je doložené. *(Doplnok: BArch PH 2/1438 z roku 1870 obsahuje pruskú inštrukciu „Chiffriren in Lettern mit veränderlichem Schlüssel“ s periodickou substitúciou; pozri syntézu, E.3.)*

### 1.3 Armáda 1866 a 1870: „Chiffrirbuch“ a lúštiteľ v štábe [P]
- **Verdy du Vernois, *Im Hauptquartier der Zweiten Armee 1866* (1900), s. 89.** Google `k9g2AAAAYAAJ`, plný text.
  - Štáb 2. armády mal **„unser Chiffrirbuch“** a osobitného dôstojníka, „welchem sonst das Dechiffriren oblag“.
  - Šifrovaný telegram od Labskej armády sa dešifroval na nezmysel („Wehmüthig Erinnerung Vermeiden …“). Teda: **slovníkový kód**; buď iná kniha, alebo skomolenie pri viacnásobnom prekladaní telegramu.
- **Busch, *Graf Bismarck und seine Leute während des Kriegs mit Frankreich* (1878).** HathiTrust `umn.31951002043227u` / `wu.89092532605`.
  - Bismarcka v júli 1870 sprevádzali v poľnom kancelárstve **„die Chiffreure Willisch und St. Blanquart“** (s. 1, 7, 8).
  - S. 368: Chiffrirbüreau na Wilhelmstraße 76 počas vojny.
  - **Potvrdzuje pôsobenie Willischa (neskôr „compositeur des chiffres“) v hlavnom stane 1870–71.**

### 1.4 Valerio: zdroj „déchiffreur habile“ [P]
**P. Valerio, *De la cryptographie*, zv. 1 (1896), úvod s. xii–xiii.** HathiTrust `chi.096982907`, plný náhľad.
- Text: „un déchiffreur habile était, **paraît-il**, attaché au grand quartier général allemand pendant la campagne de 1870“.
- Ide teda výslovne o **povesť bez uvedenia zdroja**.
- Na tom istom mieste Valerio uvádza, že dielo rakúskeho generálneho štábu o vojne 1866 obsahuje **dešifrovanú pruskú štátnu depešu v slovníkovom systéme**. To súhlasí s Niethom.
- **Dôsledok pre Bellyho:** Valerio nie je nezávislý svedok. Rozpor „hlavný stan vs. Berlín“ tým oslabuje.

### 1.5 Francúzske opisy nemeckej praxe (Gallica) [P/S]
- **Kerckhoffs, *La cryptographie militaire* (1883).** Gallica `bd6t57758983`.
  - s. 14: „Les Allemands posent en principe que la correspondance cryptographique doit être employée de la manière la plus étendue“;
  - s. 16: Hering, nekrológy 1879;
  - s. 47: Krohn, Berlín 1873 (slovník s 3 200 abecedami);
  - s. 65, 67: Niethe, Walter, Brunswick a Gallian ako najlepšie „dictionnaires chiffrés“;
  - s. 68: Werder 8. 1. 1871.
- **Bazeries, *Les chiffres secrets dévoilés* (1901).** Gallica `bpt6k325768q`.
  - s. 75: Josse (1885) uvádza **„Méthode allemande, du capitaine Hirsch des Hohenzollernschen Füsilier-Regiments Nr. 40“**. Nemecký vojenský systém, ktorý treba nájsť v Josse 1885 (*La cryptographie et ses applications à l'art militaire*).
  - s. 227–228: domnienka, že nemeckí lúštitelia v roku 1870 čítali Napoleonove šifry.
- **Costa de Serda, *Essai d'un règlement sur le service télégraphique en campagne* (1866).** Gallica `bpt6k11568969`, s. 13: pruské predpisy existujú, ale „n'ont pas été livrés à la publicité“. *(Pozri aj `Costa_de_Serda_1866_dictionnaire_chiffre_Gallica_2026-11-27.md`.)*
- **Nansouty a kol., *La télégraphie optique / La cryptographie (Mamy)*.** Gallica `bpt6k9753440q`, s. 111: Werder.
- **Stoffel, *Rapports militaires écrits de Berlin* (1871), s. vi [S].** Tvrdenie, že pruská vláda porušovala tajomstvo šifrovaných depeší francúzskeho veľvyslanectva (Google `GHbO-2e4emIC`). Overiť stranu.

### 1.6 AA Chiffrirbüreau v Reichstagu a v predpisoch [P]
- Reichstag 1880, s. 851 (HathiTrust `iau.31858029081068`): v budove AA sú politická sekcia, Central- a Chiffrirbüreau a izba „für den Nachtdienst habenden Chiffreur“.
- Reichstag 1885, s. 199–200 (Bismarckov prejav, `njp.32101076377801`; aj Kohl, *Politische Reden* X, s. 319): príplatky pre Chiffrirbüreau. Bismarck uvádza, že výkony, aké sa tam vyžadujú, už za pôvodné peniaze nedostanú.
- Armee-Verordnungs-Blatt 34 (1900), s. 415: „Chiffrirdienst“ bol pridelený oddeleniu Ministerstva vojny.
- Hermann Meyer, *Das politische Schriftwesen im deutschen auswärtigen Dienst* (1920), HathiTrust iba vyhľadávanie: opis práce Chiffreurov v AA. Užitočné na rekonštrukciu procedúr.

## 2. Ďalšie relevantné tituly (na stiahnutie / overenie)

| Titul | Lokácia | Prečo |
|---|---|---|
| L. Alt, *Handbuch des europäischen Gesandtschaftsrechtes*, Berlin 1870, S. 52–63 („Chiffern“) | recenzia Leipziger Zeitung 1871, s. 516; titul hľadať | dobový pruský opis diplomatických šifier (1870) |
| *Archivalische Zeitschrift* 13 (1888), s. 34–44, „Studien zu einer Lehre von der Geheimschrift“ | HathiTrust `njp.32101042219947` (plný náhľad) | bibliografia: Krohn 1873, Niethe, Walter 1877, Trenkhorst 1878 |
| Cardinal von Widdern, *Handbuch für Truppenführung und Befehlsabfassung* (1879), §30–32 „Chiffrirte Depeschen“ | Google `rltKdhfaEEYC` | predpis pre štáby; stranu zatiaľ nemám |
| Salon 1880 Bd. 2, s. 880 | HathiTrust `mdp.39015063554631` | známe (osobitný kľúč pre veľké misie, dvojdielny) |
| Hirth, *Tagebuch des deutsch-französischen Krieges* (1871), s. 1525; (1874), s. 5157 | Google | zajatý kuriér Bazaina so šifrovanými depešami; šifrované depeše britského vojenského atašé vo Versailles |
| Fester, *Die Genesis der Emser Depesche* (1915), s. 150 | Google `vjtLAAAAMAAJ` (úryvok) | „Chiffre des auswärtigen Amtes“ a Feldtelegraphie 1866 |
| Elektrotechnische Zeitschrift 7 (1886), s. 119; Z. d. Elektrotechn. Vereins Wien 1884, s. 660 | Google (úryvky) | „Chiffre-Codex“ a „Chiffre-Depeschen“ v poľnej telegrafii |
| Josse, *La cryptographie et ses applications à l'art militaire* (1885); Journal des sciences militaires 19 (1885) | HathiTrust `nyp.33433009262670` | „Méthode allemande“ kap. Hirscha |
| Valerio, *De la cryptographie* (1896) | HathiTrust `chi.096982907` | s. xii–xiii (pozri §1.4) |
| Gallian, *Dictionnaire télégraphique économique et secret* (1874) | Gallica `bpt6k9610980p` | francúzsky plagiát Niethe |
| Klüber, *Kryptographik* (1809) | Google `lqRAAAAAcAAJ` | staršia pruská a nemecká diplomatická prax (Chiffrir-/Dechiffrirtabelle) |

**Negatívne nálezy (šum):**
- „Chiffrirschlüssel“ v Deutsche Rundschau 1885 je meteorologický kód.
- „chiffre prussien“ v Gallica znamená takmer vždy „počet Prusov“ (Freycinet, Poullet, Le Faure, Duquet).
- „chiffre prussien“ v Internationale Revue 1899 je monogram na dele.
- Termíny „Chiffrirlineal“, „Chiffrirschieber“, „Chiffrirstab“ a „Chiffrirschablone“ nemajú v HathiTrust ani Google Books žiadny výskyt. Dobový termín je „**Chiffrirapparat**“.

## 3. Syntéza: typológia pruských a nemeckých postupov 1856–1885

| Oblasť | Systém | Doloženie |
|---|---|---|
| Diplomatická (AA) 1856–1869/74 | tlačené lexikónové kódy „Chiffres“ (20–30 000 položiek), páry exemplárov s posunom (napr. +100), viac „Chiffres“ na misiu, prepínanie počas depeše, natürliche Chiffern | Niethe 1877 [P]; Gartenlaube 1882, Salon 1880, Grenzboten 1884 [D] |
| Diplomatická po 1869 | prechodne exempláre s rukou vpísanými číslami; od 1874 Niethe (jeden lexikón, fingované čísla, HS/NS) | Niethe 1877 [P]; Poten 1880 [P] |
| Armáda 1866 | „Chiffrirbuch“ (slovníkový kód) v štáboch armád, dôstojník-dešifrant | Verdy 1900 [P] |
| Armáda 1870–71 (hlavný stan, Werder) | „dictionnaire“ / kľúčový slovník vo voze | Kerckhoffs 1883, Mamy [P/S] |
| Taktická šifra (~1880–85) | Vigenère s posuvným „Chiffrirapparat“, kľúč s 3–5 písmenami | Poten 1880, Voit 1885 [P] |
| Lúštenie | Kasiski 1863; rakúske rozlúštenie pruskej depeše (1866/1869); „déchiffreur habile“ v roku 1870 len ako povesť | Valerio 1896 [P], Niethe [P] |

## 4. Na stiahnutie
1. **Niethe 1877, celé PDF** (Google Books `sJWNZM2PvwAC`). Prioritné. Obsahuje celý lexikón a pravidlá HS/NS.
2. Poten, *Handwörterbuch* Bd. 2 (1880), s. 236–237 (HathiTrust `nyp.33433008513149`, sn. 250–251).
3. Voit 1885, s. 26–28 (Google `p479r_jBee8C`), kvôli overeniu príkladu.
4. Verdy du Vernois 1900, s. 88–90 (Google `k9g2AAAAYAAJ`).
5. Busch 1878, zv. 1, s. 1–8, 368 (HathiTrust `umn.31951002043227u`).
6. Valerio 1896, s. ix–xiv (HathiTrust `chi.096982907`).
7. Kerckhoffs 1883, s. 14–16, 47, 65–68 (Gallica `bd6t57758983`); Bazeries 1901, s. 74–76, 227–228 (Gallica `bpt6k325768q`).
8. Archivalische Zeitschrift 13 (1888), s. 34–44 (HathiTrust `njp.32101042219947`).

## 5. Ďalšie kroky
- Vyhľadať v Niethovi 1877 hodnoty „NS“ a strany Zweite Abtheilung. Porovnať rozsah čísel 5001–31519 s Gartenlaube.
- **Rakúske dielo generálneho štábu o vojne 1866** (*Österreichs Kämpfe im Jahre 1866*, 1867–69) a v ňom dešifrovanú pruskú depešu (pozri `Depesa_Bismarck_Goltz_20jul1866_rakusky_desifrat_vs_original.md`).
- Josse 1885: „Méthode allemande“ (Hirsch, FR 40).
- Cardinal von Widdern 1879, §30–32; Alt 1870, S. 52–63.
- Stoffel 1871: overiť tvrdenie o pruskom čítaní francúzskych šifrovaných depeší.
