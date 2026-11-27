# INS („Chiffre des inspecteurs“) vs. Brunswick, Dictionnaire pour la correspondance télégraphique secrète (1867/68)
> **PREKONANÉ (14. 11. 2026):** Hypotéza „INS = Brunswick“ je zamietnutá. Bourdeauovo čítanie telegramu z 2. 11. 1870 (13.–14. 11. 2026) nezávisle potvrdzuje abecednú knihu strana×riadok (len 5 zo 754 skupín má riadok > 30), čiže našu štruktúru suffix 01–30; Brunswick je vylúčený. Čítania „6819 = proposition / 3412 = entour“ sú nahradené PIERR-ET. Aktuálny stav: `Bourdeau_INS_lustenie_2026-11-14.md` a `INS_armada_posun_mod99_2026-11-27.md`. Text nižšie je ponechaný ako história práce (vrátane slepých uličiek).

Stav 2026-11-11. Zdroj: Brunswick 1867 (parsované 9 488 hesiel), korpus INS 754 skupín / 349 rôznych.

- 348 z 349 rôznych kódov INS existuje ako kľúč v Brunswicku; jediný chýbajúci je 9550 (v paleografii Q07 čítaný ako pravdepodobne 9330).
- Nulový model (349 náhodných kódov 1000–9999, 2000 simulácií, seed 1870): priemer 331 zásahov, max 342. Pozorovaných 348 → p < 1/2000 (pokrytie slovníka ~95 %, preto samotný zásah nie je dôkaz).
- Majáky INS 0101, 0102, 0109, 0201, 0203, 0211, 0212, 0213, 0218 padajú do bloku konjugačných koncoviek Brunswicku.
- Dôsledok (neskôr odvolaný): INS je takmer určite Brunswick alebo jeho derivát.

## Oprava 2026-11-11 (po kontextovom teste)
- Po vyradení 18 najčastejších hesiel text NIE JE čitateľný. Tvrdenie „INS = Brunswick“ je preto len hypotéza: zásahy 348/349 sú nad nulovým modelom, ale rozdiel je malý, lebo slovník pokrýva ~95 % čísel.

## Oprava 2 (2026-11-11): nulové testy po kategóriách a offset — hypotéza INS = Brunswick NEPODPORENÁ
- Heslá s veľkým písmenom (mená, štáty, ministri) tvoria v Brunswicku 6,66 %. Medzi 289 rôznymi kódmi INS ≥1000 je ich 20 (očak. 19,2; permutačné p=0,46). Žiadne obohatenie.
- Zhluk mien vzniká len tým, že INS kódy sú rovnomerne rozložené aj v oblasti 9000–9700, kde Brunswick má prílohu mien.
- Offset scan d=−600..+600: d=0 dáva 20, najlepšie posuny 29–31 (šum; nulové maximum 36). Žiadny posun nie je zvýraznený.
- Záver: zhoda 348/349 je len dôsledok pokrytia. Brunswick ako zdroj INS nie je preukázaný.

## Štrukturálny test INS bez slovníka (2026-11-11) — rozhodujúci
- Posledné dve číslice (suffix) kódov ≥0400 používajú len 01–30. Rozdelenie je v rámci 01–30 ploché; suffix 00 a 31 sa nepoužíva, 32–99 sa nepoužíva okrem troch jednorazových kódov: 2534, 6180, 9550.
- Tie tri sú práve kódy, ktoré paleografia označila za nespoľahlivé čítania (2534 → 2514, 9550 → 9330, 6180 → pravdepodobne 61x0 s x≤3). Po oprave je pravidlo suffix 01–30 bez výnimky.
- Prefix (prvé dve číslice) pokrýva 01–99 (92 rôznych; chýba 18, 35, 46, 66, 79, 87, 88).
- Interpretácia: INS je mriežka „strana 01–99 × riadok 01–30“ (≤ 2970 pozícií), nie slovník s celým rozsahom 0000–9999. Brunswick (všetky suffixy) je tým vylúčený ako zdroj INS. *(Neskôr potvrdené: armádny kód z augusta 1870 je ten istý slovník s rotáciou strán 01–99, pozri `INS_armada_posun_mod99_2026-11-27.md`.)*
- Beacony <0400 majú vlastný blok (0101–0131, 0201–0218, 0301–0317).

## Oprava 3 + audit Q03–Q05 (2026-11-11)
- ODVOLANIE: test „susedné kódy v texte |diff|≤100“ NEMERIA abecednosť (poradie v texte nie je poradie hodnôt). Záver „INS nie je abecedné“ sa ruší. Abecedný model INS sa zhoduje na kotvách (ca 1122 < di 2514 < er 3316 < mer 5504 < pi 6816).
- Q03 (5504 1122 2514 3316 = MERCADIER): poradie je abecedne konzistentné so slabikami mer-ca-di-er.
- Q04/Q05: C = 0301 9802 6124 0301 a D = 0301 1114 5911 0131 sú v rovnakom rámci „Faites dire au 4007 [meno] que 5218 [meno]“. Konkrétne priezviská ani adresy som v adresároch neoveril.
