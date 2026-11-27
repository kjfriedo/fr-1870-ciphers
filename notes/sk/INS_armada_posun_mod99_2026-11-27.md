# Spresnenie kľúča armádneho kódu z augusta 1870: rotácia strán mod 99, nie mod 100 (27. 11. 2026)

Nadväzuje na `AN_400AP68_cribs_Papiers_Tuileries_2026-11-27.md` (§13–14) a na syntézu, bod D.16.

## Problém
Pôvodný kľúč znel: armádna skupina = INS + 0600 (mod 10 000), čiže strana +6 mod 100. Kľúč sedel na 14 presných zhodách v úseku a–s. Na stranách 00–06 (písmená t–z) však vznikali rozpory s Bourdeauovými kotvami INS:
- army 0501 sme čítali „-ville“ (Lunéville), ale pod týmto kľúčom by to bolo INS 9901 = VOTRE;
- naše čítania na týchto stranách nedodržiavali abecedné poradie voči kotvám Bourdeaua.

## Riešenie
Abecedná časť knihy má **99 strán (01–99)** a armádny kľúč ich cyklicky posúva o +6 **mod 99**:
- INS strany 01–93 → armáda 07–99, čiže +0600 ako doteraz;
- INS strany 94–99 → armáda 01–06, čiže +0700 v štvorcifernom zápise;
- strana 00 stojí mimo rotácie. Pravdepodobne je to strana koncoviek a znakov: armádne 0006 = -irai, 0002 = -ées alebo transport-, 0911 má podobnú úlohu.

## Overenie (armádna skupina ↔ INS ↔ Bourdeauova kotva)
| armáda | otvorený text (prameň) | INS (mod 99) | Bourdeau INS | výsledok |
|---|---|---|---|---|
| 0128 | trois (Failly 3 000 = 0128 6202) | 9428 | 9428 trois | **presná zhoda** |
| 0226 | une | 9526 | 9526 une | **presná zhoda** |
| 0604 | vous (cisár 2956, „à vous“) | 9904 | 9904 vous | **presná zhoda** |
| 0615 | y (Épernay = 3826 3917 6425 0615) | 9915 | 9915 y | **presná zhoda** |
| 0501 | -ville (Lunéville 2×, Neufchâteau/…-ville) | 9801 | 9802 vin | tesne pred „vin“, abecedne správne |
| 0420 / 0414 / 0410 | vi- / Ver- / véritable | 9720 / 9714 / 9710 | v 9612 < … < vin 9802 | abecedne správne |
| 0512 / 0517 / 0509 | vivres / voie / Vi(try) | 9812 / 9817 / 9809 | vin 9802 < … < vos 9829 | abecedne správne |
| 0203 | troupes | 9503 | trois 9428 < … < tu 9507 | abecedne správne |
| 0622 / 0626 | ze / zi | 9922 / 9926 | y 9915 < … | abecedne správne |
| 0219 | „trente“ (Failly, „30 hommes“) | 9519 | tu 9507 < … < une 9526 | **rozpor**; pravdepodobne pisárska chyba 0219 namiesto 0119 (INS 9419, medzi transport 9412 a trois 9428) [H] |

Pod pôvodným kľúčom mod 100 boli všetky tieto čítania v rozpore s Bourdeauovou abecedou. Pod kľúčom mod 99 sú v súlade všetky okrem jedného. Pribudli 4 nové presné zhody (trois, une, vous, y), takže je ich spolu **18**. Pokrytie korpusu automatickým čítaním stúplo zo 186 na 191 zo 450 skupín.

## Dôsledky
1. **Rozpor 0501/9901 je vyriešený.** Bourdeauova kotva 9901 = votre platí. V armádnom kóde sa „votre“ píše **0601**, nie 0501. Armádne 0501 je „-ville“ (INS 9801). Označenie „0501[votre]“ v starších dekódovaných výpisoch je chybné.
2. **Opravy spätných kotiev INS** (v AN 400AP/68, §13, bod 3):
   - trois = INS **9428**, nie 9528 (zhoduje sa s Bourdeauom);
   - trente = INS 9519 (ak sa číta doslova), resp. 9419 (ak ide o pisársku chybu), nie 9619.
3. **Súvis s Costa de Serda (1866):** „faire monter ou descendre les nombres d'un ou plusieurs rangs“. Rotácia číslovania strán o 6 v rámci 99 abecedných strán je presne takýto posun.
4. **Rozsah knihy:** 99 strán × 30 riadkov = 2 970 abecedných hesiel, plus strana 00. To súhlasí s doterajším odhadom „asi 3 000 hesiel“.

## Otvorené
- Overiť stranu 00 (koncovky) na ďalších textoch.
- 0502 = vin pod novým kľúčom (Bazaine 3035–36, „2016 0502 3917“) nemá zatiaľ otvorený text.
- Nájsť ďalšie depeše so slovami na t–z, aby sa hranica INS 93/94 overila aj priamo (INS 93xx → armáda 99xx: tous 9930, toujours 9925).
- Skript: `code/army_code_aug1870.py`.
