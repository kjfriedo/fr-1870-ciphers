# Pruská (severonemecká) strana: šifry, kódy a lúštenie 1870–71. Podrobná analýza a zhrnutie výsledkov

Stav k 2026-11-17 (3. verzia; §6 opravený a doplnený o Steenackersovu výpoveď a Blumenthala, podrobnosti v `Pruske_odpocuvanie_a_lustenie_francuzskej_komunikacie_1870-71.md`). Vychádza z dokumentov projektu (Stone 2023/2024, Gempp RW 5/654, R 901/69803, RZ 201/6353, RZ 201/11674, Handbuch/Etat, dobová tlač, Trojan 1888) a z francúzskych a dobových prameňov (Arboit 2008, Kerckhoffs 1883, Steenackers, Blumenthal). Značky: **[P]** primárny prameň videný v origináli/skene alebo v prepise, **[S]** sekundárna literatúra, **[H]** hypotéza/dedukcia, **[D]** dobová tlač/povesť. Konverzácia s Google AI Mode sa nepoužila. Analýzy ChatGPT sú pracovný audit, nie nezávislý primárny prameň.

## 1. Hlavný záver

Pruská strana je zdokumentovaná slabo a **medzera nie je náhodná**: šifrový text sa v AA po dešifrovaní ničil, Brandtov úrad nechal málo akt a Gemppov rukopis o tajnej službe 1870/71 mal sám málo materiálu. Pre tézu o Bellym ako civilnom lúštiteľovi pre Brandtov Nachrichten-Dienst existuje **jediný dobový prameň (Trojan 1888, z druhej ruky)** a žiadna archívna opora; zároveň nie je ani vyvrátený. Existuje však **dobové pruské svedectvo o zachytení a pokuse lúštiť francúzske šifrové depeše** (Blumenthal 25. 9. 1870) a svedectvo Steenackersa o zajatej knihe šifier. Doklad úspešného pruského rozlúštenia chýba. Pre pruskú diplomatickú šifru máme **štyri nezávislé dobové opisy** a **jeden skutočný pár (číselný text A 556 ↔ dešifrát)**, ale ten je v *cisárskom francúzskom* kóde, nie v pruskom.

## 2. Organizácia pruského spravodajstva a šifrovej služby

| Zložka | Fakty | Prameň |
|---|---|---|
| Nachrichtenbüro Generálneho štábu | vzniklo 23.11.1866 (Moltke → Roon), vedie Brandt; v roku 1870 rozpočet pôvodne 2000 toliarov ročne; počas vojny zostalo v Berlíne pri zastupujúcom generálnom štábe | [S] Stone MGZ 2023; [P] Gempp s. 1–8 |
| Zentral-Nachrichtenbüro AA (Stieber) | 4 vyšší + 2 nižší úradníci, spoločné agenty s Brandtom | [S] Stone |
| Chiffrir-Büreau AA | 1870: 8 riadnych úradníkov + 2 Telegraphisten/Chiffreurs; 1872: 9 + 2; vedúci de la Croix I. „compositeur des chiffres“ (300 Thlr remunerácia) | [P] Etat 1870 a 1872; Handbuch 1865/68/73 |
| Šifrovanie v poli (hlavný stan) | kódový slovník vo voze (Werder, 8.1.1871) | [S] Kerckhoffs 1883, Anizan, Rousset 1900 |

**Vzťah Brandt – AA:** AA prispievalo ~36 000 M ročne a dávalo k dispozícii diplomatickú infraštruktúru (Gempp s. 14 podľa Stonea) [S]. Brandtove telegramy do hlavného stanu a z neho išli cez AA telegrafné/šifrové zázemie (R 901/69803 sn. 0190: koncept „Télégramme chiffré“ Keudellovi do hlavného stanu, marginália „Chiffr. m. 381“) [P]. **Dôsledok [H]:** ak Brandt potreboval niečo rozlúštiť, prirodzené kanály boli buď Chiffrir-Büreau AA (profesionáli), alebo ad hoc civilista. Nič z toho sa v spisoch nedokladá.

### Personál Chiffrir-Büreau (Handbuch + P 1)
- 1865: de la Croix I. (vedúci), Remy, de la Croix II., Leiß, Heberer, Prevot, St. Blanquart.
- 1868: + Willisch a Wiehr (obaja Geh. Secr.); Willisch ešte 1865 kancelista v Londýne pod Bernstorffom.
- 1873: de la Croix, Leiß, Rothert, St. Blanquart, Willisch, Wiehr, Zezulka, Finger, Riese.
- Rothert Geh. Hofrat 1875, vedúci 1880 (Salon). Willisch „Vorstd. u. compositeur des chiffres“ v Handbuchu 1905.
- Wollmann nie je chiffreur v 1868/1873 (Central-/Depeschen-Bureau); v 1905 v Chiffrier-Bureau, preto možná zmena zaradenia alebo iná osoba [H].
- Žiadny civilný externý lúštiteľ v týchto zoznamoch nefiguruje, čo je očakávané: ad hoc spolupracovník by sa v štátnom kalendári neobjavil.

## 3. Technika pruskej diplomatickej šifry

### 3.1 Dobové opisy (štyri nezávislé + Salon)
1. **Národní listy 3.5.1869** (podľa Nordd. Allg. Ztg.): slovník 20–30 000 slov, **homofóny**, bez slovníka nezrozumiteľné [D].
2. **Gartenlaube 1882**: od 1856 tlačené dvojice zväzkov, každá dvojica s **konštantným posunom** čísel; centrála + misia mali spárovaný exemplár; po rakúskom zverejnení depeše z 1866 (1869) prešlo AA na jednu knihu s fiktívnymi číslami **Niethe 1874** (5001–31519) s **aditívnym kľúčom ±x** [D/S].
3. **Grenzboten 1884**: ~20 000 položiek, príklady (1 = Gorčakov, 3216 = „škrtni prvé písmeno“, 5739 = kráľ, 18005 = Anglicko), dvojdielna kniha; Bismarckov príklad „aber = Abeken + škrtni…“ [D].
4. **Salon 1880**: pre každú misiu osobitný dvojdielny Chiffrirschlüssel s „Corps des chiffres“ (homofóny); poradie v depeši: slepé číslo, číslo kľúča, poradové číslo, text [D].

### 3.2 Čo vieme overiť na pôvodných textoch
- **Emská depeša 13.7.1870 (RZ 201/11674, fol. 209–211)** [P]: odoslaná z Emsu 15:50 (koncept odovzdaný 15:10), prijatá v Berlíne 18:09, „Ziffertelegramm von ungefähr 200 Gruppen“ (Bismarck). Šifrový text v spise **nie je**, len koncept a dešifrát. Originály z roku 1892 vybrané pre publikáciu (RZ 201/6371 prázdne obálky). Zašifrovanie ~200 skupín trvalo ~40 min [H, z časov].
- **Dvojité šifrovanie február 1871 (RZ 201/6353)** [P]: A 556 (Bernstorff, Londýn → AA, „Entzifferung“, No 54) obsahuje **94 skupín cisárskeho kódu**, ktoré AA 7.2.1871 poslalo do Casselu „en clair“ (číselný text sa už nešifroval); opačný smer Tel. 233 (Versailles → Londýn, 4.2.1871) mal vložený číselný text v cisárskom kóde (fol. 24, ~84 skupín) a označenie „Ziff.“ pre prešifrovanie pruskou šifrou. **Pár otvorený text – pruská šifra stále chýba**; pruské šifrové tvary Tel. 233 a No 54 by mali byť v PA AA RAV 152/86 a 152/97 (nedigitalizované).
- **Hodnotové rozsahy** (typologické porovnanie, nie dôkaz): cisárske depeše 1870–71 väčšinou <2700 (max ~4889), A 556 max 2312; Fleissnerova ukážka (1881) má 4 pásma 1–99/100–999/1000–2500/2500–4000 a Nieten 4000–9999 [H].
- **„Chiffrezettel No 265“, „Chiffr. m. 381“** (R 901/69803 sn. 0150, 0152, 0190) [P]: čísla kľúčových tabuliek AA [H]; pozri aj `RZ201_6347_6348_sifranti_kluce_Studemund_2026-11-27.md` a `RZ201_6349_Chiffre1193_Brandt_Rohlfs_2026-11-27.md`.
- **Gempp**: Brandt poslal Moltkemu 25.8.1870 telegramom len „Auszug mit Zahlenangaben“ (Schlugova správa); či bol šifrovaný, Gempp neuvádza [P].

### 3.3 Čo o pruských šifrách NEVIEME
- Žiadny publikovaný opis, tabuľka ani kódová kniha AA 1870–71 online (rešerš 13.11.) [S].
- Presný typ systému v roku 1870 (spárované knihy s posunom vs. Niethe-typ): Gartenlaube hovorí o prechode po 1869, Niethe je datovaný 1874 [H: v 1870–71 platil pravdepodobne systém spárovaných zväzkov].
- Spôsob šifrovania v poli (slovník vo voze) a Brandtove vlastné telegramy.
- Veľkosť a štruktúra kľúčov misií 1870–71 (možný zdroj: GStA PK I. HA Rep. 81 München Nr. 18 „Behandlung der Chiffren und Codes“ 1867–1915; PA AA RAV 85/9 Janov 1867–1908).

## 4. Brandtov úrad: kanály materiálu a ich kryptologický význam

- **Amsterdamský kanál (R 901/69803 sn. 0142–0146, 16.–17.7.1870)** [P]: vrátnik Gustav Schneider (Hôtel des Pays-Bas) preposiela „Briefe, Zeitungen, **Telegramme**, Packete“ z Francúzska manželke Berthe (Berlín, Unter den Linden 61); odmena 25 toliarov mesačne; Brandt (Königgrätzer Str. 124) kanál 17.7. potvrdil. Spresnenie voči Stoneovi: v Amsterdame bol manžel, v Berlíne manželka.
- **Agenti**: Schluga („17“), Rahn, Roerdansz (Londýn), Lohsé (inžinier z Aachenu, 14.9.1870, správca parížskych stôk) [P/S].
- **Gempp s. 7** [P]: materiál o tajnej službe 1870/71 chýba; Gemppov rukopis **nepotvrdzuje ani nevyvracia** Bellyho: register mien Belly neobsahuje, heslá „Chiffrierdienst 252, 355“ a „Codes 108, 114“ patria do 1883 a po 1905.
- **Brandtova správa 16.11.1870** (Gempp príloha 3, s. 245–247) [P]: prehľad agentov a stanovísk; **žiadna zmienka o šifrách, dešifrovaní ani Bellym**.
- **Stone (MGZ 2023, GH 2024)** [S]: žiadne výskyty cipher/decipher/Belly/intercept. Medzera v literatúre, nie protiargument.
- **Pozn. k Valeriovi 1893** [D]: „un déchiffreur habile … attaché au grand quartier général allemand“ (cez Revue de l'armée belge 24, 1899, s. 69). Valerio ho kladie do hlavného stanu, kým Brandtov úrad a Belly sú v Berlíne; **rozpor nutno uviesť** a zdroj Valerio s. 281–287 overiť.

## 5. Georg F. Belly: dôkazný stav

| Fakt | Stav | Prameň |
|---|---|---|
| Belly (1836 Stolp – 14.7.1875), literát, Berlín | potvrdené | Brümmer, Trojan [S] |
| Roky sa cvičil v lúštení šifrových inzerátov, „Kopf voller Schlüssel“ | Trojan (priateľ), 13 rokov po smrti | [D] |
| Počas vojny „wurden chiffrirte Depeschen aufgefangen und man zog ihn – wenn ich recht unterrichtet bin – zur Lösung derselben heran“ | **druhá ruka, hedgované**; bez inštitúcie, mena Brandta a miesta | [D] Trojan III, 22.4.1888 |
| Belly v Berlíne 15.1.1871 | telegram Grillparzerovi (Wienbibliothek) | [P] |
| Adresa Belly F., Literat, Mittelstr. 49 | iba Adressbuch 1872 (stav jeseň 1871); v 1871 chýba | [P] |
| Úmrtný záznam 1875 | nenájdený v Standesamt I (LAB P Rep. 800 Nr. 54); zomrel v Augusta-Hospital (Coburger Zeitung 19.7.1875) | [P/D] |
| Bazar 1873, „Lieb Vaterland“ | humoreska o Wörthe; **nie je autobiografia o lúštení** | [P] |
| Detaily o Paríži, balónoch, holuboch, odmenách | až tlač 1914–15 (najskôr Berliner Neueste Nachrichten 4.9.1914) | [D, pravdepodobne prikrášlenie] |
| Zaradenie k Brandtovi / AA, výplata, zmienka v aktoch | **nedoložené** | Gempp, Stone, R 901 (zatiaľ 0142–0152) |

**Hodnotenie [H]:** téza „Belly lúštil pre Brandt Nachrichten-Dienst“ je **možná, ale nepotvrdená**. Podporuje ju: (i) prítomnosť v Berlíne, kde sedel Brandtov úrad; (ii) existencia kanálu Amsterdam–Berlín privádzajúceho aj „Telegramme“; (iii) charakter Trojanovej výpovede (konkrétny, osobne mu známy kruh); (iv) doložené korpusy zachytených francúzskych šifrových depeší (§6). Oslabuje ju: (i) mlčanie Gemppa a Stonea; (ii) Trojanova hedgovaná formulácia; (iii) Bellyho povesť mystifikátora (Trojan II); (iv) rozpor s Valeriom a Blumenthalom v mieste (hlavný stan Versailles vs. Berlín); (v) rozdiel typov šifry: Belly lúštil substitučné/transpozičné systémy zo tlače, kým diplomatické a vojenské kódy 1870 boli slovníkové s homofónmi a tie by amatér bez knihy nerozlúštil. Preto je prirodzenejší scenár **[H]**: Belly mohol riešiť **zachytené jednoduchšie šifrové texty** (privátne, agentské, amatérske systémy), alebo texty so zajatou knihou šifier, nie francúzsky cisársky nomenklátor. *(Doplnok 27. 11.: francúzsky armádny kód z augusta 1870 bol jednoduchý abecedný slovník s posunom strán, ktorý by šikovný amatér mohol prelomiť aj bez knihy; pozri `AN_400AP68_cribs_Papiers_Tuileries_2026-11-27.md` a `INS_armada_posun_mod99_2026-11-27.md`.)*

## 6. Odpočúvanie a lúštenie francúzskej komunikácie (overené 17. 11. 2026)

**Kábel v Seine, september 1870**
- **Blumenthal, denník, Versailles 25. 9. 1870, s. 138** [P] (náčelník štábu 3. armády): kábel vytiahnutý a napojený, „we are receiving all communications that pass from Paris to Tours“, „the greater part are in cipher, so we are not much the wiser“, kábel nenechal zničiť, „we may be able to hit upon the key. We are all at work on it now.“ 27. 9. kábel prerušený podľa rozkazu Moltkeho (s. 139).
- **Steenackers 1883, s. 46 a výpoveď pred komisiou** [P]: 27. 9. spojenie prerušené; Prusi kábel vytiahli na breh a izolovali; vedeli o ňom z novín. Pri Mantes bol kábel 22./23. 9. opravený a prišlo cez neho len ~8–10 depeší.
- Rozpory v spôsobe objavu (cielené prehľadávanie vs. náhoda pri Bougivale pri stavbe pontónového mosta) sú v nadväznom dokumente.

**Hering**
- **Kerckhoffs 1883** (s. 4 v anglickom preklade, s. 10 v Bibnum/Guillot 2013) [S]: „le capitaine Max Hering, le chef du service télégraphique … qui découvrit en 1870 le câble de la Seine“. Kerckhoffs sa pri tom **výslovne opiera o nemecké nekrológy z roku 1879** o Heringovej smrti.
- **Arboit 2008** [S]: s. 3 „dérivation du câble de Seine … par les Prussiens“ (pozn. Lacombe 1966); s. 2 Hauptmann Max Hering (pozn. Army Quarterly 21, 1930); nemecké kontingenty mali tiež problémy s poľnými šiframi.
- Blumenthal Heringa nespomína; spojenie je nepriame (Kerckhoffs ← nekrológy 1879). Hering ako Feld-Telegraphen-Inspektor pri 3. armáde je s Blumenthalovým štábom konzistentný [H].

**Kniha šifier v nepriateľských rukách** [P Steenackers, výpoveď]: v obsadených departementoch padli do rúk nepriateľa depeše aj „le livre des chiffres“; Steenackers preto pred odchodom z Paríža dal prefektom nový chiffre. Identifikácia knihy (telegrafný slovník? chiffre des inspecteurs?) chýba.

**Kontrola oficiálnych depeší Bordeaux–Paríž, jan.–feb. 1871** [P Steenackers]: depeše šli cez Basel a Frankfurt do hlavného stanu Versailles, kde sa rozhodovalo o doručení; potom priama linka Bordeaux–Versailles cez Vierzon. Pruská vojenská telegrafia teda mala oficiálnu francúzsku korešpondenciu k dispozícii.

**Slabšie tvrdenia:** Fletcher Pratt (1939, s. 188–190): Nemci vraj rozlúštili Bazaineho starý diplomatický kód za menej ako šesť depeší; bez citácií, pravdepodobne legenda a v rozpore s Gemppom [S slabé]. Valerio 1893: nemecký „déchiffreur habile“ v hlavnom stane [D]. Kahn, *The Codebreakers*, s. 263: Nemci kryptoanalýzu pred 1914 podceňovali [S].

**Holuby a balóny** [S Hayhurst]: zajaté balóny (Montgolfier 25. 10., Ville de Paris 19. 12.), holub z Niepce, falošné depeše (6 holubov, odhalené podľa nite). Je to deception a zachytenie, nie lúštenie.

**Čo pre francúzske pramene stále platí:** dokladajú odpočúvanie a pokus o lúštenie, nie úspešné rozlúštenie; Brandt a Belly sa v nich nevyskytujú. Dátum 27. 9. 1870 je potvrdený Steenackersom (1883) a Blumenthalom nezávisle.

## 7. Prečo je dokumentácia slabá (príčiny)
1. **Zničenie šifrového textu v AA** (v spisoch len Entzifferung; Neue Freie Presse 16.10.1874; Lasry 2021 pre 1914).
2. **Zhorenie/zničenie vojenských akt**: Müllerove poznámky zhoreli 1918; vyše 1000 Schlugových správ; Kriegsarchiv G.X. Sekt. IV / G II Cap. 1 pravdepodobne zničené 1945 v Postupime [P: Gempp s. 232–234].
3. **Neformálnosť Brandtovho úradu** (dvaja dôstojníci, Nebenetat, v Berlíne; osobné kontakty).
4. Literatúra (Stone, Kahn, Baumgart) kryptologickú stránku nerieši.

## 8. Otvorené otázky a testy (prioritne)
1. **PA AA RAV 152/86 a 152/97** (február 1871): pruský šifrový tvar Tel. 233 / No 54 → prvý pár otvorený text – pruská šifra.
2. **GStA PK I. HA Rep. 81 München Nr. 18** a PA AA **RAV 85/9**: pokyny o šifrách 1867+.
3. **R 901/69803 sn. 0130–0219** systematicky: ďalšie šifrované koncepty, zmienky o Brandtových pomocníkoch.
4. **Trojan III**: hľadať ďalších súčasníkov (Zobeltitz) s detailom o Bellyho úlohe.
5. **Nekrológ Belly 15.–20.7.1875** a cirkevný pohrebný register Dorotheenstadt.
6. **Valerio 1893, s. 281–287**: zdroj „déchiffreur habile“.
7. **Test štruktúry „slepé číslo / kľúč / poradie“** na Tel. 233 (fol. 24) – dá sa len na originále.
8. **Brandtove výdavky** (Reptilienfonds, Guelfenfonds, Bleichröder Papers Box XXVIII): výplata civilistovi 1870–71.
9. **Dopyty do archívov**: BArch-MA RW 5/654 pozn. o G.X. signatúrach (zachovanie po 1945).
10. **Nemecké nekrológy Heringa 1879** (Düsseldorf, Telegraphen-Direktor).
11. **Steenackersova výpoveď**: presná citácia (Enquête, Dépositions zv. 2) pre „livre des chiffres“ a trasu Basel–Frankfurt–Versailles.

## 9. Zhrnutie výsledkov
- **Potvrdené [P]:** organizácia Chiffrir-Büreau (8+2, 1870), dvojité šifrovanie 1871 (cisársky kód v pruskej šifre), Emská depeša ako ~200-skupinový šifrový telegram, Amsterdamský kanál Brandta, absencia šifier v Gemppovi 1870/71 a v registri mien Belly.
- **Odpočúvanie [P]:** kábel v Seine 25.–27. 9. 1870 (Blumenthal, Steenackers): depeše väčšinou šifrované, pokus o nájdenie kľúča; zajatá kniha šifier telegrafnej správy; pruská kontrola oficiálnych depeší cez Versailles jan.–feb. 1871. Úspešné rozlúštenie nedoložené.
- **Hering [S]:** Kerckhoffs 1883 ← nemecké nekrológy 1879; Arboit 2008.
- **Dobové opisy [D]:** pruský diplomatický kód = tlačený dvojdielny kód 20–30 000 položiek s homofónmi a posunom medzi misiami; Niethe 1874 po rakúskom prelomení 1866.
- **Belly [D/H]:** jediný prameň Trojan 1888 (hedgované, druhá ruka); možný, nepotvrdený; archívna opora žiadna.
- **Hlavné medzery:** žiadny pruský šifrový text 1870–71 (len dešifráty), žiadne akty Brandtovho úradu o lúštení, Hering bez primárnych aktov.
- **Najlepšia ďalšia stopa:** PA AA RAV 152/86 a 152/97; nekrológy Heringa 1879; Steenackers (presná citácia).
