# fr-1870-ciphers

Working notes on the codes and ciphers of the Franco-Prussian War (1870–71) and their cryptanalysis by both sides.

Maintainer: Jozef Krajčovič (blog: *katkryptolog*). Last updated: 27 November 2026 (late evening).

## Status of results

Evidence labels: **[P]** primary source, **[S]** secondary literature, **[H]** hypothesis / own inference, **[D]** contemporary press.

### French systems

#### INS (chiffre des inspecteurs) and the August 1870 army code
- Alphabetical book code; a 4-digit group = page (00–99) × line (01–30), about 3,000 entries. Words, syllables and single letters are mixed, so names are spelled in pieces.
- **[P/H] The army telegrams of August 1870 use the same book with the page key shifted by +6.** The alphabetical part has 99 pages (01–99) and the army key rotates them by +6 *modulo 99*: INS pages 01–93 → army 07–99 (group + 0600), INS pages 94–99 (t–z) → army 01–06 (group + 0700). Page 00 (endings and signs) is not rotated. The source is AN 400AP/68, dossier 3: Bazaine, Mac-Mahon, Failly, and the Emperor to Mac-Mahon. Only the hand-written pagination differs, which is the method Kerckhoffs (1883) describes for the *dictionnaire chiffré*.
- **Documented ciphertext / open-text pairs** (army key):

  | Telegram | Open text published in |
  |---|---|
  | Bazaine → Mac-Mahon, Metz, 17/18 Aug 1870 | Séré de Rivières, *Procès du maréchal Bazaine, rapport* (Garnier 1873) |
  | Mac-Mahon → Bazaine, Camp de Châlons, 18 Aug 1870 | same |
  | Failly → major général, Lützelbourg, 7 Aug 1870, 22 h | *Revue d'histoire* (Section historique), année 4, no. 21 (1902), pp. 683–684 |
  | Bazaine → major général, Saint-Avold, 6 Aug 1870 | *Revue d'histoire*, année 4 (1902), p. 1131 |
  | Mac-Mahon → Emperor, Reichshoffen, 4 Aug 1870, 22 h (partial) | *Revue d'histoire*, année 3, no. 7 (1901), pp. 167–168 |

  Example (Failly, 7 Aug): Phalsbourg = ph-al-s-bourg, Lützelbourg = lü-ze-l-bourg, "3,000" = trois mille, "30" = trente.
- Comparisons:
  - With A. Pillon's corrected INS transcription: of 124 reconstructed army entries, 50 have a counterpart; 46 are consistent, 2 correct my readings, 2 are open.
  - With D. Bourdeau's public anchors (`anchors_inspecteurs.json`, 241 values) and the mod-99 key: 191 of 450 army groups receive a value directly; 18 exact matches with independently read army values (trois 0128 = INS 9428, une 0226 = 9526, vous 0604 = 9904, y 0615 = 9915, besides the earlier 14). Script: `code/army_code_aug1870.py`.
- Points for the 2 Nov 1870 telegram:
  - **pour = 7111** in INS (army 7711, about ten times in open-text context). Earlier notes treated 7111 as a possible slip for 7119.
  - **Resolved (mod-99 key):** army 0501 = *-ville* (Luné-ville) = INS 9801, just before Bourdeau's *vin* 9802. Bourdeau's 9901 = VOTRE stands; in the army code *votre* would be 0601. The only remaining conflict on pages 01–06 is "trente" 0219 (Failly), possibly a clerk's slip for 0119.
- [P/S] The German high command did not know the content of these enciphered passages in August 1870. Moltke's own history shows the error about the French right wing at St-Privat on 18 Aug, and that MacMahon's march became known through the press and a London telegram, 24–25 Aug.

#### Other prefectural codes
- Two telegrams in 400AP/68 (Verdun "chiffre spécial … chiffres de la sous-préfecture"; prefect of Meurthe) use a different code: the line number exceeds 30. 1165 = *compagnie* [H].

#### Imperial code (Emperor ↔ Empress)
- About 2,300 entries, partly frequency-ordered, with syllables and names at the end.
- **[P] First secure pair:** Napoleon III's autograph draft of 2 Aug 1870 (AN 400AP/68) reads "Je saurai **1255 658 30 1352 785 781 1265 708 705 549 552** qu'il convient". The clear copy in the same fonds reads "Je saurai **tenir à Vimercati le langage** qu'il convient". Groups 658 and 705 also occur in AE/II/1958 (7 Aug 1870).
- Palikao (Minister of War) → Emperor, 27 Aug 1870 (400AP/68), has an interlinear decipherment and a published open text (*Papiers et correspondance de la famille impériale* I, pp. 429–430). It is a similar system: 2245 Bazaine, 2314 Prince royal, 860 avec, à = 16. Whether it is the same edition as the Emperor–Empress code is open.
- *Papiers et correspondance* I prints several imperial telegrams with groups "qui n'ont pu être traduits". The commission evidently did not have the key, which is consistent with Filon's account of removing the cipher from the Tuileries on 4 Sept 1870.

#### "Chiffre nouveau"
- [P] The label already appears on a Bazaine telegram of August 1870 (400AP/68). The underlying tables are not reproduced here.

#### R1 / R2
- Terminology and values are those of A. Pillon and D. Bourdeau. **Tables are deliberately not reproduced in this repository.**

### Prussian side
- Key numbers 381 / 1086 / 265 on Auswärtiges Amt drafts are code-book identifiers [H].
- Wilhelmshöhe: copying of Napoleon III's telegrams ordered by Bismarck, 7 Sept 1870 [P].
- Georg F. Belly as a civilian decipherer for Brandt's Nachrichten-Dienst, 1870–71: under investigation.
- Interception of the Seine cable (Max Hering): under investigation.

## Open items
- Final groups "7708 5825 9511 D" of the 2 Nov telegram.
- Open texts for the Emperor → Mac-Mahon telegram (~2 Aug) and the Mac-Mahon → major général telegram (~8 Aug), 400AP/68.
- The army edition of the *dictionnaire chiffré* itself. Candidate: "Code chiffré série 69" (Ministère de la guerre, n.d., 109 pp.), Bibliothèques numériques de la Défense; an inquiry has been sent to the SHD library (Vincennes).
- [S] Pre-war background: É. Costa de Serda, *Essai d'un règlement sur le service télégraphique en campagne* (Paris 1866), note 10 (Gallica bpt6k11568969), proposes an alphabetical army "Dictionnaire" whose numbers are simply shifted "d'un ou plusieurs rangs" when the key may be compromised.
- Comparison of Pillon's "unknown" nomenclator with the imperial code.
- Archive requests (Archives nationales, Politisches Archiv des AA) pending.

## Files in this repository

- `code/army_code_aug1870.py` – transcriptions of the numeric and mixed telegrams of AN 400AP/68 (August 1870) and a decoder with the mod-99 key. Needs Bourdeau's public `anchors_inspecteurs.json`.
- `notes/sk/` – working notes in Slovak (dated snapshots; evidence labels as above). They are research notes, not finished texts; hypotheses are marked [H].
  - `Sifry_a_kody_1870-71_synteza_2026-11-17.md` – overall synthesis (start here).
  - `AN_400AP68_cribs_Papiers_Tuileries_2026-11-27.md` – the August 1870 army code, cribs, alignments, dictionary of ~124 entries, imperial-code crib.
  - `INS_armada_posun_mod99_2026-11-27.md` – the mod-99 refinement of the key.
  - `Costa_de_Serda_1866_dictionnaire_chiffre_Gallica_2026-11-27.md` – the 1866 proposal for an army code dictionary.
  - `RZ201_6346_…` to `RZ201_6354_…`, `PAAA_BArch_priebezne_vysledky_2026-11-12.md` – Politisches Archiv des Auswärtigen Amts (RZ 201) and Bundesarchiv: Prussian/AA ciphers, cipher clerks, Wilhelmshöhe interceptions.
  - `RZ201_Wilhelmshoehe_register_ChatGPT.md` – an earlier ChatGPT-made register of the Wilhelmshöhe intercepts (PA AA RZ 201/6354–6356), later revised; kept for its machine-readable transcription of 12 numeric telegrams in the imperial code (TSV appendix).
  - `Depesa_Bismarck_Goltz_20jul1866_rakusky_desifrat_vs_original.md` – the Austrian decipherment of a Prussian telegram of 1866 compared with the original.
  - `Willisch_Wacker_1896_overenie_podla_skenu.md` and `Davout_1813_nomenklator_zarovnanie.md` – Geh. Hofrat Willisch, head of the AA Chiffrierbüro (in 1870–71 cipher clerk in Bismarck's field chancery), solved Davout's enciphered letters of 1813 by a known-plaintext attack (Wacker, *Historisches Jahrbuch* XVI, 1895, and XVII, 1896). The notes give a verified transcription and a partial reconstruction of the nomenclator (~130 groups).
  - Georg F. Belly: `Belly_Trojan_1888_Bazar_1873_Fleissner_analyza.md` (Trojan 1888, the earliest account), `Belly_Grillparzer_telegram_1871_a_Trojan_Goerdten.md` (telegram of 15 Jan 1871 placing Belly in Berlin; Berlin directory 1872), `Belly_sifrovane_telegramy_1860-1875_hladanie_2026-11-23.md` (negative searches; *Berliner Neueste Nachrichten* 4 Sept 1914), `Dobove_pramene_Chiffrir-Bureau_a_Belly_analyza_2026-11-13.md` (contemporary descriptions of the Prussian code and the Chiffrir-Bureau). Status: Belly's work on intercepted ciphers rests on Trojan (1888, second-hand) and later press; no contemporary document has been found yet [H].
  - Max Hering and the Seine cable: `Max_Hering_vyskum_dossier_2026-11-01.md`, `Max_Hering_Seinekabel_vyskumny_balicek_2026-11-17.md`, `Hering_Seinekabel_reserse_nove_nalezy_2026-11-17.md`, `Seinekabel_dokazy_skeny_HathiTrust_2026-11-18.md`, `Hering_invenio_PAAA_vyhladavanie_2026-11-17.md`, `Hering_invenio_BArch_vysledky_2026-11-18.md`, `Hering_PAAA_invenio_vysledky_2026-11-18.md`. The tapping of the Seine cable on 25 Sept 1870 is documented (Crown Prince, Blumenthal, Steenackers); most intercepted telegrams were enciphered and no decipherment is documented. Hering's role rests on the obituaries of 1879 (Kerckhoffs 1883) and on his gift of a piece of the cable to the Reichspostmuseum (2 Oct 1878).
  - Seine cable, German diaries: `Blumenthal_DE_nemecky_original_s113_s114_2026-11-18.md`, `Kronprinz_Kriegstagebuch_DE_s138_Seinekabel_2026-11-18.md`, `Kronprinz_Tagebuch_DE_vydania_prehlad_2026-11-18.md`, `Blumenthal_DE_AQ21_KronprinzDE_overenie_2026-11-18.md`, `Grenzboten_1908_Blumenthal_Tagebuch_recenzia_2026-11-18.md`; Prussian interception overall: `Pruske_odpocuvanie_a_lustenie_francuzskej_komunikacie_1870-71.md`, `Pruske_odpocuvanie_doplnok_2026-11-17.md`.
  - Prussian side and cipher clerks: `Pruska_strana_sifry_1870-71_analyza_2026-11-17.md` (overall analysis), `Pruska_diplomaticka_sifra_1870-71_online_resers.md`, `Pruske_sifrovacie_postupy_HathiTrust_Gallica_GoogleBooks_2026-11-18.md` (Niethe 1877, Poten 1880, Busch, Valerio), `Chiffrir-Bureau_fotografia_Feldkanzlei_Versailles_1871_2026-11-25.md` (the Versailles 1871 group photograph with four cipher clerks), `Pamati_dostojnikov_a_sifrantov_1870-71_resers_2026-11-25.md` (about 70 memoirs; no German cryptanalyst of French ciphers is named).
  - Brandt's Nachrichtenbüro and AA ciphers: `Stone_Brandt_Nachrichtenbuero_2023_2024.md` (summary of J. Stone's articles), `Gempp_RW5_654_1870-71_overenie.md` (Gempp's manuscript: nothing on ciphers or Belly for 1870–71), `R901_69803_agenti_a_sifry_1863-1872.md` (Brandt's Amsterdam postal channel, enciphered drafts), `Emser_Depesche_RAV_London_Chiffren_2026-11-13.md` (the Ems telegram survives only as draft and decipherment), `Zdroje_o_lustenie_francuzskych_a_rakuskych_depesi_2026-11-24.md` (contemporary press 1866–1871).
  - French codes, earlier stages: `Bourdeau_INS_lustenie_2026-11-14.md` (D. Bourdeau's reading of the INS telegram of 2 Nov 1870; Pierret), `Brunswick_INS_nalez.md` (the rejected hypothesis INS = Brunswick 1867, kept as a record of the work), `Tant_kod_napoleon_III_vs_AE-II-1958.md` (D. Tant's "Code Napoléon III" tables vs. the imperial telegram of 7 Aug 1870).
  - `Archivne_zdroje_sifry_1870_Chiffrierbuero.md` – archival sources (Bundesarchiv, GStA PK, PA AA) on the Prussian cipher bureau around 1870.
- `images/HJ_XVII_1896_s65_Willisch.png` – *Historisches Jahrbuch* XVII (1896), p. 65 (public domain scan, Internet Archive `historischesjah17gruoft`), naming Willisch as head of the Chiffrierbüro.
- Not included: A. Pillon's private tables (R1/R2/R3) and transcription values, private correspondence, and notes that depend on them (the R1/R2 pair studies, the Gambetta R1 decoding, the working audit log), and an unrelated note on Polish archive I.301.8.631 (Soviet ciphers 1919–1921).

## Sources and attribution
- Transcriptions, codebook reconstructions and the R1/R2 systems: A. Pillon (philatelist and collector of historical enciphered documents) and D. Bourdeau (cyphersolver.com); use and citation follow the terms they have set.
- Archives nationales, 400AP/68 (Fonds Napoléon), images via the SIV online viewer; AE/II/1958.
- Image: Lafollye pellicule, Object No. 2016.1188 (Flickr 31773776791), Patrick Montgomery Collection; headed "A Mr Jules Favre, Tours le 21 octobre".
- Analysis was assisted by AI tools; all AI-derived readings are treated as hypotheses until checked against primary sources.

## Contact
Issues and corrections are welcome.
