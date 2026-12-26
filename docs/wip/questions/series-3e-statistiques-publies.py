"""Ajoute les erreurs prévues (et leurs specs) aux 8 modèles publiés repris dans les séries du
chantier series-3e-statistiques, exportés de la prod dans
scripts/questions/3-series-statistiques-publies/ (`export-question-templates.ts`).

Même démarche que series-3e-fonctions-publies.py : seules les cases listées reçoivent des
erreurs ; ni les variables, ni les conditions, ni les specs d'origine ne changent. Le juge
compare la valeur : chaque erreur retenue est fausse pour TOUS les tirages, vérifié par
énumération exhaustive des variables (ou 200 000 tirages au hasard pour le tableur).

Écartées parce qu'elles peuvent valoir la bonne réponse sur un tirage :
- 6acde723 v0, v1 « cumul décroissant » (n0 + n1 = n3 + n4 + n5 possible, ~5 % des tirages) ;
  v2 « effectif cumulé croissant de 3 » (n0 + n1 + n2 = n4 + n5 possible, ~3,5 %) ;
- 96992ea8 « mode » (~30 %) ; v0 « rang (N + 1)/2 » (~0,3 %) → moitié de l'effectif N/2,
  jamais entière ; v2 « rang N/2 » (~12 %) → (N + 1)/2, jamais entier ;
- acaa7317 « médiane au lieu du quartile » (~3 %) ;
- 5c092e43 v3 « médiane » (~29 %) ;
- b2908d52 « moyenne » (~7 % en v0) ;
- 4604b429 v2 « maximum seul » et « max + min » (minimum 0 possible) ;
- c2497d96 v0, v1 « moyenne des notes sans les effectifs » (~10 %, effectifs égaux) ;
  v2 « moyenne des effectifs » (les effectifs ne sont pas donnés, et 3 peut être la moyenne).
Exception voulue : acaa7317 « rang arrondi au-dessous » vaut souvent la bonne réponse (rang
entier, ou même valeur) ; le juge l'ignore alors (l'élève a juste), elle ne sert que quand
elle change la valeur.

Idempotent : relancé, il réécrit les mêmes erreurs et remplace ses propres specs (description
préfixée « Erreur prévue : »).

Usage : python3 docs/wip/questions/series-3e-statistiques-publies.py scripts/questions/3-series-statistiques-publies
"""
import json
import os
import sys

DOSSIER = sys.argv[1]
PREFIXE = 'Erreur prévue : '

# Messages réécrits à la résolution : la spec les nomme sous leur forme réécrite.
REECRITURES = []


def rw(texte):
    for avant, apres in REECRITURES:
        texte = texte.replace(avant, apres)
    return texte


def e(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def s(vi, variables, answers, message, desc):
    return {'description': PREFIXE + desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': {'status': 'incorrect', 'expectedErrorMessage': rw(message)}}


def premier(test, valeurs):
    """Valeur de la première colonne k (C0..C5) qui vérifie `test` (gabarit avec {C}) ;
    la dernière sinon — même écriture que les variables Q, R, M des modèles."""
    expr = str(valeurs[5])
    for k in range(4, -1, -1):
        expr = '{{if:' + test.format(C='C%d' % k) + '|' + str(valeurs[k]) + '|' + expr + '}}'
    return expr


def ns(*valeurs, debut=0):
    return {'n%d' % (i + debut): v for i, v in enumerate(valeurs)}


# id8 → [(variation, case, [erreurs], [specs])]
LOT = {}

# --- 6acde723 : effectifs cumulés croissants -------------------------------------------------------
M_6A_SEULE = ('Tu as donné l\'effectif de la valeur seule : l\'effectif cumulé croissant ajoute aussi'
              ' les effectifs des valeurs plus petites.')
M_6A_AVANT = ('Tu t\'es arrêté à la valeur d\'avant : l\'effectif cumulé croissant compte aussi'
              ' l\'effectif de la valeur demandée.')
M_6A_PLUS = ('Tu as compté ceux qui ont lu plus de $3$ livres : « au moins $3$ » compte aussi ceux'
             ' qui en ont lu exactement $3$.')
M_6A_TROIS = ('Tu as compté seulement ceux qui ont lu $3$ livres : « au moins $3$ », c\'est $3$ livres'
              ' ou plus.')
V_6A = ns(3, 5, 7, 4, 2, 1)
V_6A2 = ns(3, 5, 7, 4, 2, 3)  # N = 24, au moins 3 : 9
LOT['6acde723'] = [
    (0, 0, [e('{{C1}}', M_6A_AVANT, 'Cumul arrêté à la valeur d\'avant'),
            e('{{n2}}', M_6A_SEULE, 'Effectif de la valeur seule')],
     [s(0, V_6A, '8', M_6A_AVANT, 'v0 cumul de 1'),
      s(0, V_6A, '7', M_6A_SEULE, 'v0 effectif de 2 seul')]),
    (1, 0, [e('{{C2}}', M_6A_AVANT, 'Cumul arrêté à la valeur d\'avant'),
            e('{{n3}}', M_6A_SEULE, 'Effectif de la valeur seule')],
     [s(1, V_6A, '15', M_6A_AVANT, 'v1 cumul de 38'),
      s(1, V_6A, '4', M_6A_SEULE, 'v1 effectif de 39 seul')]),
    (2, 0, [e('{{eval:n4+n5}}', M_6A_PLUS, 'Plus de 3 au lieu d\'au moins 3'),
            e('{{n3}}', M_6A_TROIS, 'Effectif de 3 seul')],
     [s(2, V_6A2, '5', M_6A_PLUS, 'v2 plus de 3'),
      s(2, V_6A2, '4', M_6A_TROIS, 'v2 effectif de 3 seul')]),
]

# --- 96992ea8 : médiane d'une série à effectifs ---------------------------------------------------
M_96_MILIEU = ('Tu as pris le milieu de la ligne des valeurs : la médiane dépend aussi des'
               ' effectifs.')
M_96_MOITIE = ('Tu as calculé la moitié de l\'effectif total : elle situe le milieu de la série, la'
               ' médiane est la valeur qui s\'y trouve.')
M_96_RANG = 'Tu as donné le rang du milieu : la médiane est la valeur qui se trouve à ce rang.'
V_960 = ns(2, 3, 6, 5, 4, 1)  # N = 21
V_962 = ns(1, 4, 3, 6, 5, 1)  # N = 20
LOT['96992ea8'] = [
    (0, 0, [e('6{,}5', M_96_MILIEU, 'Milieu de la ligne des valeurs'),
            e('{{eval:N/2;d}}', M_96_MOITIE, 'Moitié de l\'effectif total')],
     [s(0, V_960, '6,5', M_96_MILIEU, 'v0 milieu des valeurs'),
      s(0, V_960, '10,5', M_96_MOITIE, 'v0 moitié de l\'effectif')]),
    (1, 0, [e('2{,}5', M_96_MILIEU, 'Milieu de la ligne des valeurs'),
            e('{{eval:(N+1)/2}}', M_96_RANG, 'Le rang au lieu de la valeur')],
     [s(1, V_960, '2,5', M_96_MILIEU, 'v1 milieu des valeurs'),
      s(1, V_960, '11', M_96_RANG, 'v1 rang 11')]),
    (2, 0, [e('14{,}5', M_96_MILIEU, 'Milieu de la ligne des valeurs'),
            e('{{eval:(N+1)/2;d}}', M_96_RANG, 'Le rang au lieu de la valeur')],
     [s(2, V_962, '14,5', M_96_MILIEU, 'v2 milieu des valeurs'),
      s(2, V_962, '10,5', M_96_RANG, 'v2 rang du milieu')]),
]

# --- acaa7317 : quartiles d'une série à effectifs -------------------------------------------------
M_AC_Q3 = ('Tu as donné le troisième quartile : le premier correspond à 25 % de l\'effectif'
           ' total.')
M_AC_Q1 = ('Tu as donné le premier quartile : le troisième correspond à 75 % de l\'effectif'
           ' total.')
M_AC_INV = 'Tu as inversé $Q_1$ et $Q_3$ : le premier quartile est le plus petit des deux.'
M_AC_RANG = ('Tu as arrondi le rang au-dessous : quand il n\'est pas entier, on prend l\'entier'
             ' juste au-dessus.')
T_Q1, T_Q3 = '4*{C}>=N', '4*{C}>=3*N'
F_Q1, F_Q3 = '{C}>=floor(N/4)', '{C}>=floor(3*N/4)'
V_AC = ns(3, 2, 2, 5, 4, 5)  # N = 21 : Q1 au rang 6 (valeur 2), rang 5 → 1 ; Q3 valeur 4
V_ACB = ns(2, 3, 4, 6, 3, 3)  # N = 21 : Q3 au rang 16 (valeur 4), rang 15 → 3 ; Q1 valeur 2
LOT['acaa7317'] = [
    (0, 0, [e(premier(T_Q3, range(0, 6)), M_AC_Q3, 'Troisième quartile au lieu du premier'),
            e(premier(F_Q1, range(0, 6)), M_AC_RANG, 'Rang arrondi au-dessous')],
     [s(0, V_AC, '4', M_AC_Q3, 'v0 troisième quartile'),
      s(0, V_AC, '1', M_AC_RANG, 'v0 rang 5 au lieu de 6')]),
    (1, 0, [e(premier(T_Q1, range(10, 16)), M_AC_Q1, 'Premier quartile au lieu du troisième'),
            e(premier(F_Q3, range(10, 16)), M_AC_RANG, 'Rang arrondi au-dessous')],
     [s(1, V_ACB, '12', M_AC_Q1, 'v1 premier quartile'),
      s(1, V_ACB, '13', M_AC_RANG, 'v1 rang 15 au lieu de 16')]),
    (2, 0, [e('{{eval:1+R}}', M_AC_INV, 'Q1 et Q3 inversés'),
            e(premier(F_Q1, range(1, 7)), M_AC_RANG, 'Rang arrondi au-dessous')],
     [s(2, V_AC, ['5', '3'], M_AC_INV, 'v2 Q1 et Q3 inversés'),
      s(2, V_AC, ['2', '5'], M_AC_RANG, 'v2 rang de Q1 arrondi au-dessous')]),
    (2, 1, [e('{{eval:1+Q}}', M_AC_INV, 'Q1 et Q3 inversés'),
            e(premier(F_Q3, range(1, 7)), M_AC_RANG, 'Rang arrondi au-dessous')],
     [s(2, V_ACB, ['3', '4'], M_AC_RANG, 'v2 rang de Q3 arrondi au-dessous')]),
]

# --- 1bd7378d : lire une boîte à moustaches ------------------------------------------------------
M_1B_Q1 = ('Tu as lu le premier quartile, le bord gauche de la boîte : la médiane est le trait à'
           ' l\'intérieur.')
M_1B_Q3 = ('Tu as lu le troisième quartile, le bord droit de la boîte : la médiane est le trait à'
           ' l\'intérieur.')
M_1B_AXE = ('Tu as pris le milieu de l\'axe : la médiane se lit sur la boîte, au trait qui la'
            ' partage.')
M_1B_INV = 'Tu as inversé $Q_1$ et $Q_3$ : $Q_1$ est le bord gauche de la boîte.'
M_1B_MED = ('Tu as lu la médiane, le trait à l\'intérieur de la boîte : les quartiles sont ses'
            ' bords.')
M_1B_EIQ = ('Tu as calculé l\'écart entre les quartiles : l\'étendue va d\'un bout des moustaches à'
            ' l\'autre.')
M_1B_MAX = 'Tu as donné le maximum : l\'étendue est l\'écart entre le maximum et le minimum.'
M_1B_SOMME = 'Tu as additionné le maximum et le minimum : l\'étendue est leur différence.'
V_1B0 = {'u': 3, 'g1': 2, 'g2': 3, 'g3': 3, 'g4': 4}  # 6, 10, 16, 22, 30
V_1B1 = {'u': 2, 'g1': 3, 'g2': 2, 'g3': 4, 'g4': 3}  # 2, 5, 7, 11, 14
V_1B2 = {'u': 3, 'g1': 2, 'g2': 3, 'g3': 3, 'g4': 4}  # 146, 150, 156, 162, 170
LOT['1bd7378d'] = [
    (0, 0, [e('{{qa}}', M_1B_Q1, 'Premier quartile lu'),
            e('{{qb}}', M_1B_Q3, 'Troisième quartile lu'),
            e('25', M_1B_AXE, 'Milieu de l\'axe')],
     [s(0, V_1B0, '10', M_1B_Q1, 'v0 Q1 lu'),
      s(0, V_1B0, '22', M_1B_Q3, 'v0 Q3 lu'),
      s(0, V_1B0, '25', M_1B_AXE, 'v0 milieu de l\'axe')]),
    (1, 0, [e('{{qb}}', M_1B_INV, 'Q1 et Q3 inversés'),
            e('{{me}}', M_1B_MED, 'Médiane lue')],
     [s(1, V_1B1, ['11', '5'], M_1B_INV, 'v1 Q1 et Q3 inversés'),
      s(1, V_1B1, ['7', '11'], M_1B_MED, 'v1 médiane pour Q1')]),
    (1, 1, [e('{{qa}}', M_1B_INV, 'Q1 et Q3 inversés'),
            e('{{me}}', M_1B_MED, 'Médiane lue')],
     [s(1, V_1B1, ['5', '7'], M_1B_MED, 'v1 médiane pour Q3')]),
    (2, 0, [e('{{eval:qb-qa}}', M_1B_EIQ, 'Écart interquartile'),
            e('{{hi}}', M_1B_MAX, 'Maximum seul'),
            e('{{eval:hi+lo}}', M_1B_SOMME, 'Maximum plus minimum')],
     [s(2, V_1B2, '12', M_1B_EIQ, 'v2 écart interquartile'),
      s(2, V_1B2, '170', M_1B_MAX, 'v2 maximum'),
      s(2, V_1B2, '316', M_1B_SOMME, 'v2 maximum plus minimum')]),
]

# --- 5c092e43 : formules du tableur ---------------------------------------------------------------
SOMME_5C = 'n1+n2+n3+n4+n5+n6+n7'
M_5C_SOMME = ('Tu as donné la somme des notes : la moyenne s\'obtient en la divisant par le nombre'
              ' de notes.')
M_5C_SIX = 'Tu as divisé par six : compte bien les cellules de B2 à B8.'
V_5C = {'n1': 12, 'n2': 8, 'n3': 15, 'n4': 11, 'n5': 14, 'n6': 9, 'n7': 15}  # 84
LOT['5c092e43'] = [
    (3, 0, [e('{{eval:' + SOMME_5C + '}}', M_5C_SOMME, 'Somme des notes'),
            e('\\dfrac{ {{eval:' + SOMME_5C + '}} }{6}', M_5C_SIX, 'Somme divisée par 6')],
     [s(3, V_5C, '84', M_5C_SOMME, 'v3 somme'),
      s(3, V_5C, '14', M_5C_SIX, 'v3 somme divisée par 6')]),
]

# --- b2908d52 : déterminer la médiane -------------------------------------------------------------
M_B2_VOISINE = ('Tu as pris une valeur voisine : la médiane laisse autant de valeurs avant elle'
                ' qu\'après elle.')
M_B2_RANG = 'Tu as donné le rang de la médiane : on demande la valeur qui se trouve à ce rang.'
M_B2_RANGEE = ('Les valeurs ne sont pas rangées : il faut d\'abord les mettre dans l\'ordre'
               ' croissant.')
V_B20 = {'v1': 3, 'dv2': 4, 'dv3': 1, 'dv4': 4, 'dv5': 3}  # 3, 7, 8, 12, 15
V_B21 = {'s': 0, 'v1': 1, 'dv2': 1, 'dv3': 2, 'dv4': 1, 'dv5': 3, 'dv6': 1, 'dv7': 2}
V_B21b = dict(V_B21, s=1)  # milieu de la liste non rangée : v1 = 1
LOT['b2908d52'] = [
    (0, 0, [e('{{v2}}', M_B2_VOISINE, 'Valeur voisine (avant)'),
            e('{{v4}}', M_B2_VOISINE, 'Valeur voisine (après)'),
            e('3', M_B2_RANG, 'Le rang au lieu de la valeur')],
     [s(0, V_B20, '7', M_B2_VOISINE, 'v0 valeur d\'avant'),
      s(0, V_B20, '12', M_B2_VOISINE, 'v0 valeur d\'après'),
      s(0, V_B20, '3', M_B2_RANG, 'v0 rang 3')]),
    (1, 0, [e('{{if:s==0|{{v5}}|{{if:s==1|{{v1}}|{{v6}}}}}}', M_B2_RANGEE,
              'Milieu de la liste non rangée'),
            e('{{v3}}', M_B2_VOISINE, 'Valeur voisine (avant)'),
            e('{{v5}}', M_B2_VOISINE, 'Valeur voisine (après)')],
     [s(1, V_B21, '8', M_B2_RANGEE, 'v1 milieu de la liste non rangée'),
      s(1, V_B21, '4', M_B2_VOISINE, 'v1 valeur d\'avant'),
      s(1, V_B21b, '8', M_B2_VOISINE, 'v1 valeur d\'après')]),
]

# --- 4604b429 : calculer une étendue --------------------------------------------------------------
T_46 = 't1,t2,t3,t4,t5,t6,t7'
N_46 = 'n1,n2,n3,n4,n5'
M_46_MAX = ('Tu as donné la plus grande valeur : l\'étendue est l\'écart entre la plus grande et'
            ' la plus petite.')
M_46_SIGNE = ('Attention au signe : soustraire un nombre négatif revient à ajouter son'
              ' opposé.')
M_46_SENS = ('Tu as soustrait dans le mauvais sens : l\'étendue est la plus grande valeur moins la'
             ' plus petite.')
M_46_SOMME = ('Tu as additionné la plus grande et la plus petite valeur : l\'étendue est leur'
              ' différence.')
M_46_EFF1 = ('Tu as calculé l\'écart des effectifs : l\'étendue se calcule sur les valeurs de la'
             ' série, les pointures.')
M_46_EFF2 = ('Tu as calculé l\'écart des effectifs : l\'étendue se calcule sur les valeurs de la'
             ' série, les nombres de livres.')
V_460 = {'t1': 3, 't2': -4, 't3': 0, 't4': 8, 't5': 12, 't6': 5, 't7': 1}  # 16
V_461 = {'n1': 2, 'n2': 5, 'n3': 8, 'n4': 3, 'n5': 1,
         'v1': 36, 'dv2': 1, 'dv3': 2, 'dv4': 1, 'dv5': 2}  # 36 à 42 : 6
V_462 = {'n1': 4, 'n2': 9, 'n3': 6, 'n4': 2, 'n5': 1,
         'v1': 0, 'dv2': 1, 'dv3': 1, 'dv4': 1, 'dv5': 2}  # 0 à 5 : 5
LOT['4604b429'] = [
    (0, 0, [e('{{eval:max(' + T_46 + ')}}', M_46_MAX, 'Plus grande valeur seule'),
            e('{{eval:max(' + T_46 + ')+min(' + T_46 + ')}}', M_46_SIGNE,
              'Signe du minimum oublié'),
            e('{{eval:min(' + T_46 + ')-max(' + T_46 + ')}}', M_46_SENS, 'Minimum moins maximum')],
     [s(0, V_460, '12', M_46_MAX, 'v0 maximum'),
      s(0, V_460, '8', M_46_SIGNE, 'v0 signe oublié'),
      s(0, V_460, '-16', M_46_SENS, 'v0 minimum moins maximum')]),
    (1, 0, [e('{{v5}}', M_46_MAX, 'Plus grande valeur seule'),
            e('{{eval:v5+v1}}', M_46_SOMME, 'Maximum plus minimum'),
            e('{{eval:max(' + N_46 + ')-min(' + N_46 + ')}}', M_46_EFF1, 'Écart des effectifs')],
     [s(1, V_461, '42', M_46_MAX, 'v1 maximum'),
      s(1, V_461, '78', M_46_SOMME, 'v1 maximum plus minimum'),
      s(1, V_461, '7', M_46_EFF1, 'v1 écart des effectifs')]),
    (2, 0, [e('{{eval:max(' + N_46 + ')-min(' + N_46 + ')}}', M_46_EFF2, 'Écart des effectifs')],
     [s(2, V_462, '8', M_46_EFF2, 'v2 écart des effectifs')]),
]

# --- c2497d96 : moyenne pondérée ------------------------------------------------------------------
S_C2 = 'v1*n1+v2*n2+v3*n3+v4*n4'
M_C2_QUATRE = ('Tu as divisé par le nombre de notes différentes : il faut diviser par l\'effectif'
               ' total.')
M_C2_EFF = 'Tu as calculé la moyenne des effectifs : on cherche la note moyenne.'
M_C2_SANS = ('Tu as fait la moyenne des valeurs sans tenir compte du nombre de fois où chacune'
             ' apparaît.')
M_C2_TROIS = ('Tu as divisé par le nombre de valeurs différentes : il faut diviser par le nombre de'
              ' matchs.')
V_C20 = {'n1': 2, 'n2': 3, 'n3': 4, 'n4': 1, 'v1': 8, 'dv2': 2, 'dv3': 2, 'dv4': 3}  # 10,9
V_C22 = {'k': 0, 'a': 0, 'da': 2, 'db': 3}  # 0, 2, 5 (3, 4, 2 fois) : 2
ERR_C2 = [e('{{eval:(' + S_C2 + ')/4;d}}', M_C2_QUATRE, 'Somme des produits divisée par 4'),
          e('{{eval:(n1+n2+n3+n4)/4;d}}', M_C2_EFF, 'Moyenne des effectifs')]
LOT['c2497d96'] = [
    (0, 0, ERR_C2,
     [s(0, V_C20, '27,25', M_C2_QUATRE, 'v0 somme des produits ÷ 4'),
      s(0, V_C20, '2,5', M_C2_EFF, 'v0 moyenne des effectifs')]),
    (1, 0, ERR_C2,
     [s(1, V_C20, '27,25', M_C2_QUATRE, 'v1 somme des produits ÷ 4'),
      s(1, V_C20, '2,5', M_C2_EFF, 'v1 moyenne des effectifs')]),
    (2, 0, [e('\\dfrac{ {{eval:a+b+c}} }{3}', M_C2_SANS, 'Moyenne des valeurs sans répétitions'),
            e('\\dfrac{ {{eval:a*na+b*nb+c*nc}} }{3}', M_C2_TROIS,
              'Somme divisée par le nombre de valeurs')],
     [s(2, V_C22, '\\frac{7}{3}', M_C2_SANS, 'v2 moyenne sans répétitions'),
      s(2, V_C22, '6', M_C2_TROIS, 'v2 somme ÷ 3')]),
]


def appliquer(id8, travaux):
    chemin = os.path.join(DOSSIER, id8 + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    specs = [x for x in m['testSpecs'] if not x['description'].startswith(PREFIXE)]
    for vi, ci, erreurs, nouvelles in travaux:
        m['variations'][vi]['blanks'][ci]['expectedErrors'] = erreurs
        specs += nouvelles
    m['testSpecs'] = specs
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


for id8, travaux in LOT.items():
    appliquer(id8, travaux)
print(len(LOT), 'modèles complétés dans', DOSSIER)
