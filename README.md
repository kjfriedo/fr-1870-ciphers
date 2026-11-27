# fr-1870-ciphers

Working notes on the codes and ciphers of the Franco-Prussian War (1870–71) and their cryptanalysis by both sides.

Maintainer: Jozef Krajčovič (blog: *katkryptolog*). Last updated: 27 November 2026 (evening).

## Status of results

Evidence labels: **[P]** primary source, **[S]** secondary literature, **[H]** hypothesis / own inference, **[D]** contemporary press.

### French systems

#### INS (chiffre des inspecteurs) and the August 1870 army code
- Alphabetical book code; a 4-digit group = page (00–99) × line (01–30), about 3,000 entries. Words, syllables and single letters are mixed, so names are spelled in pieces.
- **[P/H] The army telegrams of August 1870 use the same book with the page key shifted by +6** (army code = INS code + 600, mod 10000). The source is AN 400AP/68, dossier 3: Bazaine, Mac-Mahon, Failly, and the Emperor to Mac-Mahon. Only the hand-written pagination differs, which is the method Kerckhoffs (1883) describes for the *dictionnaire chiffré*.
- **Documented ciphertext / open-text pairs** (army key, +600):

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
  - With D. Bourdeau's public anchors (`anchors_inspecteurs.json`, 241 values) + 600: 186 of 450 army groups receive a value directly.
- Points for the 2 Nov 1870 telegram:
  - **pour = 7111** in INS (army 7711, about ten times in open-text context). Earlier notes treated 7111 as a possible slip for 7119.
  - **Open:** INS 9901 = VOTRE gives army 0501 = votre, whereas the army telegrams suggest 0501 is the last element of *Lunéville* (5808 6501 0501). One of the two readings is wrong.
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
- 0501 / 9901 (VOTRE vs. *-ville*).
- Final groups "7708 5825 9511 D" of the 2 Nov telegram.
- Open texts for the Emperor → Mac-Mahon telegram (~2 Aug) and the Mac-Mahon → major général telegram (~8 Aug), 400AP/68.
- The army edition of the *dictionnaire chiffré* itself. Candidate: "Code chiffré série 69" (Ministère de la guerre, n.d., 109 pp.), Bibliothèques numériques de la Défense; not yet consulted.
- Comparison of Pillon's "unknown" nomenclator with the imperial code.
- Archive requests (Archives nationales, Politisches Archiv des AA) pending.

## Sources and attribution
- Transcriptions, codebook reconstructions and the R1/R2 systems: A. Pillon (philatelist and collector of historical enciphered documents) and D. Bourdeau (cyphersolver.com); use and citation follow the terms they have set.
- Archives nationales, 400AP/68 (Fonds Napoléon), images via the SIV online viewer; AE/II/1958.
- Image: Lafollye pellicule, Object No. 2016.1188 (Flickr 31773776791), Patrick Montgomery Collection; headed "A Mr Jules Favre, Tours le 21 octobre".
- Analysis was assisted by AI tools; all AI-derived readings are treated as hypotheses until checked against primary sources.

## Contact
Issues and corrections are welcome.
