# Dobové pramene o Chiffrir-Bureau AA, pruských kódoch a G. F. Bellym: analýza podkladov z 13. 11. 2026

Podklady: rešeršné poznámky k Chiffrir-Bureau a k Bellymu, Lacombe 1966 (francúzske prenosy 1870–71), konverzácia s Google AI Mode (pozri varovanie v § 5), Handbuch über den kgl. preuss. Hof und Staat (ročník 1905) a tri obrázky.

## 1. Pruský diplomatický kód 1856–1874 podľa dobových opisov
Štyri nezávislé dobové texty sa navzájom dopĺňajú:

| Prameň | Čo hovorí |
|---|---|
| **Národní listy, 3.5.1869** (podľa Nordd. Allg. Ztg.) | Pruské šifrované depeše sa robia podľa slovníka, v ktorom je **20–30 000 slov** vyjadrených číslami. To isté slovo má viac čísel (homofóny), bez slovníka sa obsah uhádnuť nedá. Rakúska vláda vraj slovník získala „cez známeho obchodného agenta na známom mieste“. |
| **Neues Wiener Tagblatt, 7.5.1869** („Die Chiffrirkunst“) | Depeša z 20.7.1866 Berlín→Paríž išla po viedenskom drôte, mohla byť zachytená a opísaná. Autor uvažuje, či Rakúsko získalo kľúč alebo hotový odpis. Ďalej anekdota o Gaffronovi a Fridrichovi II. a príklad slovníkovej šifry (Mozin 1829: strana, riadok, gramatický kód). |
| **Gartenlaube 1882, č. 14, s. 234–236** („Etwas über Geheimschrift“) | **Od roku 1856** dalo pruské ministerstvo zahraničia vytlačiť zväzky („Chiffres“) so slovami v abecednom poradí a s číslami v stĺpcoch, kde sa celé číslo uvádza len v hlavičke stĺpca. Exempláre boli **vo dvojiciach**. Každá dvojica sa od nasledujúcej líšila **o konštantný posun**; jeden exemplár zostával v AA, druhý dostala misia (A Paríž, B Madrid…). Misie teda mohli šifrovať s centrálou, ale nie medzi sebou. **Po rakúskom zverejnení depeše z 1866 (Österreichs Kämpfe IV, 1869, s. 149)** prešlo AA na jedinú knihu s fiktívnymi číslami: **M. Niethe 1874**, čísla 5001–31519, s **hlavným kľúčom ±x** (aditívom), ktorý sa mení napr. mesačne. |
| **Grenzboten 1884, „Aus der Diplomatenschule“, s. 499–505** | Pruská šifra „spred asi 15 rokov“ (~1869): asi **20 000 slov, mien a krátkych pokynov**. Príklady: 1 = knieža Gorčakov, 5 = Verfahren, 12 = insofern, 3216 = „škrtni prvé písmeno“, 5739 = kráľ, 12823 = obschon, 18005 = Anglicko, 18006 = non valeur. Kniha je dvojdielna, šifrovacia a dešifrovacia. Bismarckov príklad podľa Buscha (II, 158, nie 155): slovo „aber“ = Abeken + „škrtni posledné dve slabiky“. Potom bol zavedený systém s **pripočítaným číslom**. |
| **Der Salon für Literatur, Kunst u. Gesellschaft II (1880), s. 880** | Vedúci Chiffrir-Bureau je **Geh. Hofrat Rothert**. Každá väčšia misia má vlastný „Chiffrirschlüssel“, dvojdielny, s „Corps des chiffres“ (homofóny pre časté slová a písmená). **Depeša má poradie: slepé číslo, číslo kľúča, poradové číslo depeše, text.** Kľúče sa často menia a ukladajú sa v trezore („Arnheim“). |

**Význam pre projekt.** Popisy zodpovedajú pruskému systému z rokov 1866–1871: tlačený dvojdielny kód s homofónmi a kódovými pokynmi typu „škrtni slabiku“, odlíšený pre misie posunom. Dá sa to **testovať na našich číselných textoch**:
- **Tel. 233, ceruzkový koncept** (začiatok `735 436 502 1448 …`): sú prvé tri skupiny „slepé číslo / číslo kľúča / poradové číslo“, ako opisuje Salon 1880?
- **Rozsah hodnôt** v pruských depešiach 1870 porovnať s rozsahom 1–~20 000 podľa Grenzboten.
- **„Chiffrezettel No 265“** a **„Chiffr. m. 381“** na konceptoch v R 901/69803 (sn. 0150, 0152, 0190) môžu označovať číslo kľúča alebo posunu, teda „Nummer des Chiffrirschlüssels“ zo Salonu. **Hypotéza.**

## 2. Chiffrir-Bureau: personál a kontinuita
- **Reichstag, Stenogr. Berichte 1871, zv. 3, s. 409:** „Chiffrir- und Depeschen-Bureau“ má **14 úradníkov** v dvoch malých miestnostiach; potreba je 7–8 miestností. Pre porovnanie, Etat 1870 = 8 + 2 Telegraphisten und Chiffreurs.
- **National-Zeitung, 4.2.1875:** Kanzleirat **Rothert** z Chiffrir-Bureau dostal titul Geheimer Hofrat (P 1 12668–12670, nar. 1813).
- **Salon 1880:** Rothert je vedúcim (Vorstand).
- **Handbuch 1905:** Chiffrier-Bureau má asi 25 osôb.
  - **Willisch, Geh. Hofrat, „Vorstd. u. compositeur des chiffres“.** Titul súvisí s položkou Etatu 1872 „Composition des chiffres“ (300 Thlr).
  - Ďalší: Oehlandt (Bur. Insp.), Sergeois, Propp, Jacoby, Taegen, Heyde, Franzelius, Stratmann, Seele, Perdelwitz, **Rosenfeld**, Stenzel, Küster, Mahnkopf, Schirner, Hoepfner, Dr. Susse, Sosath, Keller, **Wollmann (Geh. Sekr.)**, Sauer, Seeband, Walter, Lehmann.
  - Pozor: **Wollmann** je v roku 1905 v Chiffrier-Bureau. V P 1 sme ho zaradili do Central-/Depeschen-Bureau; môže ísť o inú osobu alebo o zmenu zaradenia, treba overiť.
- **Organ der Militärwiss. Vereine 38 (1889):** miesta v Chiffrir-Bureau AA boli **vyňaté z miest vyhradených pre vojenských čakateľov**, teda civilné obsadzovanie.
- **Bartels, Leitfaden … Kriegsschulen (1877), s. 13–14:** „Chiffrirschrift, für welche verschiedene Apparate (mit Gebrauchsanweisungen) benutzt werden.“ To nadväzuje na posuvné pásiky z PH 2/1438 (1870).
- **Kerckhoffs 1883, s. 5:** nemecké vojenské školy učia šifrovanie aj lúštenie; **nariadenie z 19.1.1874, čl. 32**: vojenské depeše šifrovať podľa možnosti.

## 3. Georg F. Belly: stav prameňov
**Primárne a skoré pramene**
1. **Johannes Trojan, „Georg Belly“, National-Zeitung, Sonntagsbeilage 8., 15. a 22.4.1888.** Trojan bol Bellyho priateľ. Uvádza, že Belly sa venoval lúšteniu šifrovaných správ a cvičil sa na šifrovaných inzerátoch v novinách, „weil er den ganzen Kopf voller Schlüssel hatte“. Keď vypukla vojna, boli zachytené šifrované depeše a v kruhoch vedúcich vojnu sa vedelo o jeho talente. *(Úplný text pasáže je v `Belly_Trojan_1888_Bazar_1873_Fleissner_analyza.md`.)*
2. **G. Belly, „Lieb Vaterland, kannst ruhig sein!“, Der Bazar XIX (1873), č. 18 (12.5.), s. 142–143 a č. 32 (25.8.), s. 257–258.** Text vlastnej Bellyho ruky z augusta 1870 („Augusttage des großen Jahres“, slovo „entziffern“). *(Neskoršie čítanie: kryptologický obsah nemá; pozri ten istý dokument.)*
3. **Brümmer, Lexikon der deutschen Dichter, I, s. 174:** biografické údaje (nar. 4.6.1836 Stolp, † 14./15.7.1875 Berlín).
4. Odvodená tlač: **Lidové noviny 12.9.1914**, **Čech 10.9.1914**, **Hlas lidu (New York) 1.12.1914**, **Neues Wiener Journal 6.8.1915 („Ein Bohémeleben“)**. Pridávajú detail, že išlo o **depeše z Paríža (balóny, holuby)** a že úrady Bellyho štedro odmeňovali. Ten detail u Trojana nie je, môže ísť o novinárske prikrášlenie z roku 1914.

**Nepriama opora**
- **P. Valerio, *De la cryptographie* (1893)**: „un déchiffreur habile était, paraît-il, attaché au grand quartier général allemand pendant la campagne de 1870.“ Prevzaté v **Revue de l'armée belge (1899)**. Je to francúzska dobová povesť o nemeckom lúštiteľovi. Valerio ho však umiestňuje do **hlavného stanu**, kým Belly bol podľa Trojana a Brandtov úrad podľa Gemppa v **Berlíne**. Rozpor treba uviesť.
- Valerio cituje aj správu historického oddelenia pruského generálneho štábu: Nemci boli často informovaní **čítaním zachytených nešifrovaných** francúzskych depeší (s. 281–284, 284–287).

**Kanál materiálu:** R 901/69803, sn. 0142–0146 (16.–17.7.1870). Brandt zriadil cez amsterdamského vrátnika G. Schneidera a jeho manželku Berthu v Berlíne kanál pre „Briefe, Zeitungen, **Telegramme**, Packete“ z Francúzska. Táto cesta mohla privádzať do Berlína aj šifrovaný materiál.

## 4. Ďalšie relevantné nálezy
- **Werder, 8.1.1871:** telegram z hlavného stanu nemohol hneď dešifrovať, lebo slovník bol v kufri na vzdialenom voze (Kerckhoffs 1883 podľa J. Anizana, *La Lumière électrique*, s. 493; Revue de l'armée belge 1899; Rousset 1900, s. 273). **Doklad, že nemecké armády používali kódové slovníky.**
- **Francúzska strana 1870** (Revue de l'armée belge 1899, podľa denníka 5. zboru):
  - 20.7. nový chiffre pre zbory;
  - 21.7. 5. zbor sa sťažuje, že chiffre nemá vojenské výrazy;
  - 23.8. Châlons: chiffre omylom odoslaný s archívom do Château-Thierry;
  - po Wörthe obava, že chiffre 1. zboru padol do rúk nepriateľa.
- **Arboit 2008 (CF2R, Note historique 15):** Bazaine 9.8.1870 dostal len starý diplomatický kód. Depeša z Metzu z 21.10. bola v „chiffre impérial“ a v Tours ju nevedeli prečítať. Pozn. [7]: **„German Signal-Communications in 1870“, Army Quarterly 21 (okt. 1930)**, kde sa spomína Hauptmann **Max Hering**.
- **Lacombe 1966** (Revue historique des Armées 22/4, s. 113–134): francúzske prenosy počas obliehania Paríža (poslovia, pozorovacie stanice, kábel v Seine do 27.9., balóny, holuby, Dagronove mikrofotografie). Na konci odkazuje na **zbierku 61 úradných depeší (zašifrovaných i otvorených) prenesených holubmi**, carnet Steenackers → Gambetta, ktorý je v archíve vyšetrovacej komisie z roku 1872. **Potenciálny korpus francúzskych šifrových textov.** Balón Ville-d'Orléans (Nórsko): zašifrovaná depeša o výpade 1.–2.12.
- **Neue Freie Presse 16.10.1874** („Ein alter Diplomat“, aféra Arnim): šifrované depeše sa na misiách po dešifrovaní ničia. To je v súlade s praxou AA, kde sa zakladá len „Entzifferung“.

## 5. Varovanie: konverzácia s Google AI Mode
**Nepoužívať ako prameň.** Obsahuje vymyslené alebo neoverené tvrdenia:
- Belly „osobne vybraný Stieberom“, „viedol tím na balónovú poštu“;
- citáty zo Staats-Anzeiger, Daheim a Vossische Zeitung bez vročenia;
- Bellyho „denníky“;
- stránky u Kahna a Wawra;
- „Kasiski s. 34 ‚Allgemeine Regeln‘“;
- údajne dešifrovaná Mac-Mahonova depeša, ktorá rozhodla o Sedane.

Posledné tvrdenie priamo vyvracia Gempp (RW 5/654, s. 232–234). Rozhodnutie o pochode doprava 25.8. sa opieralo o agentské a novinové správy (Schluga „17“, Roerdansz Londýn), nie o lúštenie. *The Chancellor's Spy* (1980) sa pokladá za nespoľahlivý, pravdepodobne apokryfný text. Z konverzácie je použiteľný nanajvýš všeobecný kontext (Kasiski 1863, Kerckhoffs 1883).

## 6. Obrázky
- Výrez **Handbuch 1905/1906, Chiffrier-Bureau**: potvrdené vyššie.
- **Salon 1880, s. 880**: prepísané v § 1.
- Rytina „Prussians listening to French telegraph traffic“ (Alamy 131278242): ikonografia odpočúvania; pôvodné periodikum a dátum treba overiť pred citovaním.

## 7. Úlohy (stav 13. 11. 2026)
1. Prepísať celý **Trojanov text** a **Bellyho článok v Bazar 1873** (neskôr hotové).
2. Overiť štruktúru „slepé číslo / kľúč / poradové číslo“ na Tel. 233 a ďalších pruských číselných depešiach 1870–71.
3. Dohľadať, čo znamená „Chiffrezettel“ (napr. v PA AA RZ 201/6353 alebo v inštrukciách pre misie).
4. Systematicky prejsť R 901/69803, sn. 0130–0219.
5. Valerio 1893, s. 281–287: overiť zdroj zmienky o „déchiffreur habile“.
6. Carnet 61 depeší (Archives nationales, komisia 1872): porovnať s F 90 11676.
