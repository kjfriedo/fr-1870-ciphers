#!/usr/bin/env python3
"""
French army 4-digit code, August 1870 (AN 400AP/68, dossier 3)
==============================================================
Army group = INS (chiffre des inspecteurs) group with the alphabetical pages
01-99 rotated by +6 (mod 99); page 00 (endings/signs) is not rotated.
  INS pages 01-93 -> army 07-99  (+0600)
  INS pages 94-99 -> army 01-06  (+0700)

Usage:
  python3 army_code_aug1870.py anchors_inspecteurs.json
The INS anchor file is D. Bourdeau's public file:
  https://github.com/dbourdeau/cyphersolver  (targets/pigeongrammes1870/anchors_inspecteurs.json)
Output: each group as  code[INS reading]  or  code<prev|next>  (alphabetical neighbours).
Transcriptions: J. Krajcovic from the Archives nationales SIV images (400AP/68).
"""
import json, re, sys
# --- ciphertext-only transcriptions ---
T={
'2956 N→MacMahon ~2.8 (Strasbourg)':"8207 3226 0211 1517 8115 9112 0713 6026 0226 2719 9219 3222 0713 0604 7627 7602 7814 2719 5514 4510 9830 3329 6602",
'3433-35 Bazaine→MacMahon 18.8 4h05':"5815 5924 9627 0414 3320 6424 0713 4017 1315 6624 0911 2719 9128 2716 5514 7101 6602 2719 6013 9713 0622 7711 6013 8304 0420 9721 3713 6408 9702 4012 3713 0512 8223 6709 3329 9009 7913 0701 1403 5514 6304 9714 4614 3329 9112 8402 5502 0912 7002 8929 4529 0701 3329 7611 2712 0711 1303 2719 5514 3319 0701 3329 3320 8125 3626 2604 2719 6610 9627 5514 2815 0701 9225 0330 5503 0713 1902 8207 5411 8930 4801 5514 0410 3127 3005 0203 8223 3107 6609 4012 9702 1910 2719 5513 0711 1312 2719 8730 0713 6913 6424 4601 9424 5619 6817 3320 8918 3304 5606 8203 4908 4021 0905 1414 1929 1403 3401 2712 0711 1414 1606 4614 9615 2621 7711 5514 0517 4316 8402 0710 3005 1306 2914 0701 6501",
'3436 MacMahon→Bazaine 18.8 9h30':"8402 6821 0911 4007 0713 0509 8912 5606 4501 6724 1508 0226 3222 2719 1901 0713 9009 6026 4820 2712 1317 3713 4416 9627 6228 7629 3819 3826 3917 6425 0615 4012 8402 4920 8928 0713 6013 8314 0713 0604 9627 7002 5316 6013 4416 0713 5606 4226",
}

T['3337 MacMahon->Bazaine 14.8'] = "6512 1930 9804 5606 1806 2719 2002 6729 3224 4822 0713 2002 6729 0002 5514 0517 2719 4316 6512 1930 9804 9418 0501"
T['3294 Guerre 13.8'] = "0228 5326 1109 4907 6901 4501 0802 1104"

# --- mixed clear/code transcriptions (codes in [ ]) ---
# Prepisy dos. 3 (AN 400AP/68), 4-ciferný abecedný kód; slová v [] = otvorený text v depeši
C = {
'2934-35 MacMahon→major gen. Metz (~7.8.)': "Des renseignements assez précis font penser que les éclaireurs ennemis ont paru aux environs de Dieuze et à Château-Salins [6501 0912 7714 7105 2225 1601 1505 1929 1109 6729] je me dirige directement [2719 5808 6501 0501 9627 1519 8303 5606 3321] je coucherai [5606 6803] à [4714 8921 4012 5606 3314] à [0713 2217 6729 1602 0615 0117] aux environs de [2719 4616 6423 2712 8402 2612 8303] d'où je prendrai selon les circonstances la route [2719 1519 8303 5606 3321] ou [2719 0420 0121 5606 4501 6724] par [9006 3114 0626 3717] je préviens de ce mouvement le général [2719 0912 4225] qui arrivera dans la journée à [5808 6561? 0501] je vous prie de faire donner à tous les maires l'ordre de [2613 5619 7622] sur les derrières de l'armée à l'approche de l'ennemi",
'3019-21 MacMahon (Reichshoffen ~5.8.)': "Les troupes de [3803] sont [2424] elles doivent [9112 2224 7629] au moins de [3105 2604 2719 1312] les prisonniers prétendent que c'était [5712? 1312 3320 7906 8922] composé [2719 0224? 2604] prussien et [2719 3105 2604 2719 1312 3320 9615 5514 1323] était considérable une de nos [7418] dont les [2025] ont tous été [0208] et le [1003 2412?] prises et [8809] ou [7719 2719] le [3803] d'après les dispositions prises par le [3803] pour [1408 6604 7629] je n'ai pas cru devoir tenir [9627] le [9820 1101] que nous [7609] étant exposés à être facilement abordés. A [7615 9920] j'ai fait faire tous les [1719 2420 2601] en arrière de [4412 1022 2016 0502 3917] et demain avant le jour les 1er et 2e [3222] se mettront en [5924] pour occuper [7629] … elle est déjà occupée en partie par la [3222 8304 6901] qui est établie sur la [7912 0330 3319] de la Sauerbach où je [0906 5530 4128] s'il le faut pour reprendre [6710 5401] avec avantage il faudrait au moins trois [3222] de renfort j'ai appelé de Colmar la [3222 2421] je n'ose encore [2321] sur elle",
'3035-36 Bazaine→major gen. Metz (~5.8.)': "… Le Sous-Préfet [2719 9022 8402 4706 3615 5022] a télégraphié que l'on ignore encore sur [8208 0808 5802 5606 8022 2719 4316 4007 2613 0911 5830 4914 5513 0711 4007 7629 0701 5326 5330 0701 3627 7814 2719 5514 4525 2719 4617 3920 1714 1721 5506]",
'3145 Failly→major gen. Metz (~6.8.)': "Je suis à la Petite-Pierre avec [3222 4617 0622] complète une [1713 2719 5514 3222] Labadie [6803 1601] et [6803 3921 6729] de cavalerie on annonce l'ennemi en force à Ingwiller ses avant-postes à 6 K. de moi à [5411 7101 0006 2903] à [8206 4808 7711 7402 1109 8928 1705] pas de nouvelles du …",
'3146 Failly (pokr.)': "maréchal Mac Mahon [0128 6202] soldats environ se sont ralliés à la Petite-Pierre [2903] je [7809 7629 3819 7402 1109 8928 1705] et [5811 0622 5523 1705] 60 le général chef d'état-major général besoin dois-je laisser à [5514 7425 7419] le commandant du [4416] avec ses [0219] hommes",
}

def ins_to_army(k):
    p = int(k[:2])
    q = 0 if p == 0 else ((p - 1 + 6) % 99) + 1
    return '%02d%s' % (q, k[2:])

def main(path):
    A = {k: v for k, v in json.load(open(path, encoding='utf-8')).items() if not k.startswith('_')}
    S = {ins_to_army(k): v for k, v in A.items()}
    keys = sorted(int(x) for x in S)
    for k, v in C.items():
        T[k] = ' '.join(re.findall(r'\b\d{4}\b', v))
    known = tot = 0
    for k, v in T.items():
        out = []
        for g in v.split():
            tot += 1
            if g in S:
                known += 1; out.append(f'{g}[{S[g]}]')
            else:
                n = int(g)
                lo = max([x for x in keys if x < n], default=None)
                hi = min([x for x in keys if x > n], default=None)
                out.append(f"{g}<{S['%04d' % lo] if lo is not None else ''}|{S['%04d' % hi] if hi is not None else ''}>")
        print('##', k); print(' '.join(out)); print()
    print(f'{known} of {tot} groups read directly')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'anchors_inspecteurs.json')
