"""Écrit les 8 modèles neufs des objectifs « Le tableau croisé » (1 à 5), 1re générale.

Paquets validés par David le 2026-12-29 : docs/wip/objectifs-1gen-ajustement-progress.md. Le titre ne dit pas le cas.

Usage : python3 docs/wip/questions/objectifs-1gen-ajustement-tableau.py scripts/questions/1gen-objectifs-ajustement-tableau
"""
import sys

from objectifs_ajustement_commun import DONNEES, EFFECTIFS, bon, choix, croise, gras, ouvrir, poser, rep

modele = ouvrir(sys.argv[1], EFFECTIFS)

LYCEE = dict(intro="Le tableau donne la répartition des élèves d'un lycée selon leur sexe et leur régime.", lignes=['Filles', 'Garçons'],
             colonnes=['Externe', 'Demi-pensionnaire', 'Interne'], coin='Sexe \\ Régime')
CLUB = dict(intro="Le tableau donne la répartition des adhérents d'un club selon leur niveau et leur sport.", lignes=['Débutants', 'Confirmés'],
            colonnes=['Judo', 'Natation', 'Tennis'], coin='Niveau \\ Sport')
PRETS = dict(intro="Le tableau donne la répartition des prêts d'une médiathèque selon l'âge du lecteur et le type de document.", lignes=['Adultes', 'Jeunes'],
             colonnes=['Romans', 'BD', 'Revues'], coin='Âge \\ Document')
SIX = [(n, '8..60') for n in ('a1', 'a2', 'a3', 'b1', 'b2', 'b3')]
CASES = [['{{a1}}', '{{a2}}', '{{a3}}'], ['{{b1}}', '{{b2}}', '{{b3}}']]


def tableau(c, masquer=(), totaux=True):
    return croise(c['lignes'], c['colonnes'], CASES, c['coin'], masquer, totaux)


# --- Objectif 1 : lire un effectif ou un total ------------------------------------------------------------------------
T1 = 'Lire un effectif dans un tableau croisé : cas %d'


def une_case(c, ligne, colonne, phrase):
    """ligne 'a' ou 'b', colonne 1 à 3."""
    j, autre = f'{ligne}{colonne}', f'{"b" if ligne == "a" else "a"}{colonne}'
    nl, nc = c['lignes'][ligne == 'b'], c['colonnes'][colonne - 1]
    return poser(f'{c["intro"]}\n\n{tableau(c)}\n\n{phrase} est $?$.', SIX,
                 [rep(j, (f'a{colonne}+b{colonne}', 'Total de la colonne', 'Tu as lu le total de la colonne : on veut un seul groupe.'),
                      (f'{ligne}1+{ligne}2+{ligne}3', 'Total de la ligne', 'Tu as lu le total de la ligne : on veut une seule de ses cases.'),
                      (autre, 'Autre ligne', 'Tu as lu la bonne colonne, mais pas la bonne ligne.'))],
                 [f'On lit la case qui croise la ligne « {nl} » et la colonne « {nc} ».', f'{phrase} est ${gras(j)}$.'],
                 'Une case croise une ligne et une colonne : repère les deux avant de lire.')


modele('O1a-une-case', T1 % 1, "Lire l'effectif d'une case, totaux affichés.", '1GEN-001', [
    une_case(LYCEE, 'b', 3, 'Le nombre de garçons internes'),
    une_case(CLUB, 'a', 2, 'Le nombre de débutants qui font de la natation'),
    une_case(PRETS, 'b', 1, 'Le nombre de romans empruntés par des jeunes'),
], delay=45)


def total_colonne(c, k, phrase, en_haut, en_bas):
    return poser(f'{c["intro"]}\n\n{tableau(c, totaux=False)}\n\n{phrase} est $?$.', SIX,
                 [rep(f'a{k}+b{k}', (f'a{k}', 'Première ligne seule', f'Tu as compté seulement {en_haut} : ajoute {en_bas}.'),
                      (f'b{k}', 'Seconde ligne seule', f'Tu as compté seulement {en_bas} : ajoute {en_haut}.'),
                      ('a1+a2+a3+b1+b2+b3', 'Effectif total', "Tu as additionné tout le tableau : on veut une seule colonne."))],
                 [f'On additionne les deux cases de la colonne « {c["colonnes"][k - 1]} ».', f'${{{{a{k}}}}}+{{{{b{k}}}}}={gras(f"a{k}+b{k}")}$.'],
                 'Quelles cases du tableau comptent ? Entoure-les, puis additionne-les.')


def total_ligne(c, m, phrase):
    a, b = (m, 'b' if m == 'a' else 'a')
    return poser(f'{c["intro"]}\n\n{tableau(c, totaux=False)}\n\n{phrase} est $?$.', SIX,
                 [rep(f'{a}1+{a}2+{a}3', (f'{a}1+{a}2', 'Une colonne oubliée', 'Tu as oublié une colonne : la ligne a trois cases.'),
                      (f'{b}1+{b}2+{b}3', 'Autre ligne', "Tu as additionné les cases de l'autre ligne."),
                      ('a1+a2+a3+b1+b2+b3', 'Effectif total', 'Tu as additionné tout le tableau : on veut une seule ligne.'))],
                 [f'On additionne les trois cases de la ligne « {c["lignes"][m == "b"]} ».',
                  f'${{{{{a}1}}}}+{{{{{a}2}}}}+{{{{{a}3}}}}={gras(f"{a}1+{a}2+{a}3")}$.'],
                 'Quelles cases du tableau comptent ? Entoure-les, puis additionne-les.')


modele('O1b-un-total', T1 % 2, "Total d'une catégorie, tableau donné sans ses totaux.", '1GEN-001', [
    total_colonne(LYCEE, 1, "Le nombre d'élèves externes", 'les filles', 'les garçons'),
    total_ligne(CLUB, 'b', 'Le nombre de confirmés'),
    total_colonne(PRETS, 2, 'Le nombre de BD empruntées', 'les prêts des adultes', 'ceux des jeunes'),
    total_ligne(LYCEE, 'a', 'Le nombre de filles'),
], delay=45)

# --- Objectif 2 : compléter à l'aide des totaux ------------------------------------------------------------------------
T2 = "Compléter un tableau croisé à l'aide des totaux : cas %d"
H2 = "Cherche d'abord une ligne ou une colonne où il ne manque qu'une seule valeur."
TA, TB = 'a1+a2+a3', 'b1+b2+b3'


def plein(c):
    return tableau(c)


def direct(c, noms):
    li, co = c['lignes'], c['colonnes']
    masque = [f'{li[0]}/{co[2]}', f'{li[1]}/{co[0]}', f'Total/{co[1]}']
    return poser(f'{c["intro"]} Trois valeurs sont cachées.\n\n{tableau(c, masque)}\n\nComplète.\n\n' + '\n\n'.join(f'{n} : $?$' for n in noms), SIX,
                 [rep('a3', ('a3+b3', 'Total de la colonne', 'Tu as donné le total de la colonne : retire la case de la seconde ligne.'),
                      ('a1+a2', 'Soustraction oubliée', 'Tu as additionné les deux cases connues : retire cette somme du total de la ligne.')),
                  rep('b1', ('a1+b1', 'Total de la colonne', 'Tu as donné le total de la colonne : retire la case de la première ligne.'),
                      ('b2+b3', 'Soustraction oubliée', 'Tu as additionné les deux cases connues : retire cette somme du total de la ligne.')),
                  rep('a2+b2', ('a2', 'Première ligne seule', 'Un total de colonne additionne les deux cases de la colonne.'),
                      ('b2', 'Seconde ligne seule', 'Un total de colonne additionne les deux cases de la colonne.'))],
                 ['Dans chaque ligne et dans chaque colonne, le total est la somme des cases.',
                  f'{noms[0]} : ${{{{eval:{TA}}}}}-{{{{a1}}}}-{{{{a2}}}}={gras("a3")}$.', f'{noms[1]} : ${{{{eval:{TB}}}}}-{{{{b2}}}}-{{{{b3}}}}={gras("b1")}$.',
                  f'{noms[2]} : ${{{{a2}}}}+{{{{b2}}}}={gras("a2+b2")}$.', plein(c)], H2)


modele('O2a-une-case-par-ligne', T2 % 1, 'Une seule valeur manque dans chaque ligne.', '1GEN-001', [
    direct(LYCEE, ['Filles internes', 'Garçons externes', 'Total des demi-pensionnaires']),
    direct(CLUB, ['Débutants en tennis', 'Confirmés en judo', 'Total de la natation']),
    direct(PRETS, ['Revues, adultes', 'Romans, jeunes', 'Total des BD']),
], level=2, delay=90)


def par_colonne(c, noms):
    li, co = c['lignes'], c['colonnes']
    masque = [f'{li[0]}/{co[0]}', f'{li[0]}/{co[2]}', f'{li[1]}/{co[2]}', f'{li[1]}/Total']
    n = f'{TA}+{TB}'
    return poser(f'{c["intro"]} Quatre valeurs sont cachées.\n\n{tableau(c, masque)}\n\nComplète.\n\n' + '\n\n'.join(f'{x} : $?$' for x in noms), SIX,
                 [rep('a1', ('a1+b1', 'Total de la colonne', 'Tu as donné le total de la colonne : retire la case de la seconde ligne.'),
                      ('a1+a3', 'Deux cases ensemble', 'Il manque deux cases dans cette ligne : commence par la colonne.')),
                  rep('a3', ('a3+b3', 'Total de la colonne', 'Tu as donné le total de la colonne : il faut une seule de ses cases.'),
                      ('a1+a3', 'Deux cases ensemble', "Tu n'as pas retiré la première case, celle que tu viens de trouver.")),
                  rep('b3', ('a3+b3', 'Total de la colonne', 'Tu as donné le total de la colonne : retire la case de la première ligne.')),
                  rep(TB, (n, 'Effectif total', "Tu as donné l'effectif total : retire le total de la première ligne."),
                      ('b1+b2', 'Une colonne oubliée', 'Tu as oublié la case que tu viens de trouver dans cette ligne.'))],
                 ["Dans la première ligne, il manque deux valeurs : on commence par la première colonne, où il n'en manque qu'une.",
                  f'{noms[0]} : ${{{{eval:a1+b1}}}}-{{{{b1}}}}={gras("a1")}$.', f'{noms[1]} : ${{{{eval:{TA}}}}}-{{{{a1}}}}-{{{{a2}}}}={gras("a3")}$.',
                  f'{noms[2]} : ${{{{eval:a3+b3}}}}-{{{{a3}}}}={gras("b3")}$.', f'{noms[3]} : ${{{{eval:{n}}}}}-{{{{eval:{TA}}}}}={gras(TB)}$.', plein(c)], H2)


modele('O2b-commencer-par-une-colonne', T2 % 2, 'Deux valeurs manquent dans une ligne : il faut commencer par une colonne.', '1GEN-001', [
    par_colonne(LYCEE, ['Filles externes', 'Filles internes', 'Garçons internes', 'Total des garçons']),
    par_colonne(CLUB, ['Débutants en judo', 'Débutants en tennis', 'Confirmés en tennis', 'Total des confirmés']),
    par_colonne(PRETS, ['Romans, adultes', 'Revues, adultes', 'Revues, jeunes', 'Total des jeunes']),
], level=2, delay=120)

# --- Objectif 3 : compléter à l'aide d'un pourcentage ------------------------------------------------------------------
T3 = "Compléter un tableau croisé à l'aide d'un pourcentage : cas %d"
H3 = 'Lis bien de quoi on prend le pourcentage : un seul groupe, ou tout le monde ? Commence par cette case.'
CTX3 = [
    dict(intro='On a relevé le sexe et le régime des élèves d\'un lycée.', li=['Filles', 'Garçons'], co=['Interne', 'Externe'], coin='Sexe \\ Régime',
         groupe='des filles sont internes', tout='des élèves sont des filles internes', qui='les filles', tous='tous les élèves',
         noms=['Filles internes', 'Garçons internes', 'Garçons externes']),
    dict(intro="On a relevé l'âge des adhérents d'un club et s'ils font de la compétition.", li=['Majeurs', 'Mineurs'], co=['Compétition', 'Loisir'], coin='Âge \\ Pratique',
         groupe='des majeurs font de la compétition', tout='des adhérents sont des majeurs qui font de la compétition', qui='les majeurs', tous='tous les adhérents',
         noms=['Majeurs en compétition', 'Mineurs en compétition', 'Mineurs en loisir']),
    dict(intro="On a relevé, pour les clients d'un magasin, le moyen de paiement et le montant.", li=['Carte', 'Espèces'], co=['Plus de 20 €', 'Moins de 20 €'], coin='Paiement \\ Montant',
         groupe='des clients qui paient par carte dépensent plus de 20 €', tout='des clients paient par carte et dépensent plus de 20 €', qui='ceux qui paient par carte', tous='tous les clients',
         noms=['Carte, plus de 20 €', 'Espèces, plus de 20 €', 'Espèces, moins de 20 €']),
]


def pourcentage(c, ensemble):
    li, co = c['li'], c['co']
    base, autre = ('na+nb', 'na') if ensemble else ('na', 'na+nb')
    masque = [f'{x}/{y}' for x in li for y in co]
    val = [['{{x1}}', '{{eval:na-x1}}'], ['{{y1}}', '{{eval:nb-y1}}']]
    dit, faux = (c['tous'], c['qui']) if ensemble else (c['qui'], c['tous'])
    v = [('u', '3..8'), ('w', '3..8'), ('r', '2..6' if ensemble else '2..12'), ('p', 'eval:5*r'), ('na', 'eval:20*u'), ('nb', 'eval:20*w'),
         ('x1', f'eval:p*({base})/100'), ('y1', '4..70')]
    return poser(f'{c["intro"]} On sait que ${{{{p}}}}\\,\\%$ {c["tout" if ensemble else "groupe"]}.\n\n{croise(li, co, val, c["coin"], masque)}\n\nComplète.\n\n'
                 + '\n\n'.join(f'{n} : $?$' for n in c['noms']), v,
                 [rep('x1', (f'p*({autre})/100', 'Mauvais ensemble', f'Le pourcentage porte sur {dit}, pas sur {faux}.'),
                      ('p', 'Pourcentage recopié', "Tu as recopié le pourcentage : on veut un effectif.")),
                  rep('y1', ('x1+y1', 'Total de la colonne', 'Tu as donné le total de la colonne : retire la case de la première ligne.')),
                  rep('nb-y1', ('nb', 'Total de la ligne', 'Tu as donné le total de la ligne : retire la case que tu viens de trouver.'),
                      ('na+nb-x1-y1', 'Total de la colonne', 'Tu as donné le total de la colonne : retire la case de la première ligne.'))],
                 [f'Le pourcentage porte sur {dit} : ${{{{eval:{base}}}}}$ personnes.',
                  f'{c["noms"][0]} : $\\dfrac{{ {{{{p}}}} }}{{100}}\\times{{{{eval:{base}}}}}={gras("x1")}$.',
                  f'{c["noms"][1]} : ${{{{eval:x1+y1}}}}-{{{{x1}}}}={gras("y1")}$.', f'{c["noms"][2]} : ${{{{nb}}}}-{{{{y1}}}}={gras("nb-y1")}$.',
                  croise(li, co, val, c['coin'])], H3, ['x1 < na-3', 'y1 < nb-3'])


modele('O3a-pourcentage-d-un-groupe', T3 % 1, "Le pourcentage porte sur un seul groupe.", '1GEN-001', [pourcentage(c, False) for c in CTX3], level=2, delay=120)
modele('O3b-pourcentage-de-l-ensemble', T3 % 2, "Le pourcentage porte sur toute la population.", '1GEN-001', [pourcentage(c, True) for c in CTX3], level=2, delay=120)

# --- Objectif 5 : formules de tableur ----------------------------------------------------------------------------------
T5 = 'Choisir la formule de tableur : cas %d'
FEUILLE = "Une feuille de calcul contient le tableau croisé des élèves d'un lycée selon leur sexe et leur façon de venir."
QUATRE = [(n, '5..40') for n in ('a1', 'a2', 'b1', 'b2')]


def feuille(totaux, suite=()):
    t = (lambda x: '{{eval:%s}}' % x) if totaux else (lambda x: ' ')
    r = ['|   | A | B | C | D |', '|---|---|---|---|---|', '| 1 |   | Vélo | Bus | Total |',
         f'| 2 | Filles | {{{{a1}}}} | {{{{a2}}}} | {t("a1+a2")} |', f'| 3 | Garçons | {{{{b1}}}} | {{{{b2}}}} | {t("b1+b2")} |',
         f'| 4 | Total | {t("a1+b1")} | {t("a2+b2")} | {t("a1+a2+b1+b2")} |', *suite]
    return '\n'.join(r)


def formule(question, options, erreurs, etapes, hint, totaux=False, suite=()):
    return poser(f'{FEUILLE}\n\n{feuille(totaux, suite)}\n\n{question}\n\n{choix(options)}', QUATRE, [bon(0, erreurs)], etapes, hint)


H5 = "Une plage « de… à… » s'écrit avec deux-points. Repère les cellules à additionner : sont-elles sur la même ligne ou dans la même colonne ?"
SOI = 'Cette plage contient la cellule où tu écris la formule : le tableur ne peut pas calculer.'
modele('O5a-un-total', T5 % 1, "Formule d'un total de ligne, de colonne, ou de tout le tableau.", '1GEN-006', [
    formule('Quelle formule écrire en D3 pour obtenir le nombre total de garçons ?', ['=SOMME(B3:C3)', '=SOMME(B2:B3)', '=SOMME(B3:D3)', '=B3*C3'],
            {1: 'Cette plage additionne la colonne Vélo, filles et garçons.', 2: SOI, 3: 'Un total est une somme, pas un produit.'},
            ['Les garçons sont sur la ligne 3, dans les colonnes B et C.', 'La formule est **=SOMME(B3:C3)**.'], H5),
    formule("Quelle formule écrire en C4 pour obtenir le nombre total d'élèves qui viennent en bus ?", ['=SOMME(C2:C3)', '=SOMME(B2:C2)', '=SOMME(C2:C4)', '=SOMME(B4:C4)'],
            {1: 'Cette plage additionne la ligne des filles.', 2: SOI, 3: SOI},
            ['Les élèves qui viennent en bus sont dans la colonne C, lignes 2 et 3.', 'La formule est **=SOMME(C2:C3)**.'], H5),
    formule("Les cellules B4 et C4 contiennent déjà les totaux des colonnes. Quelle formule écrire en D4 pour obtenir le nombre total d'élèves ?",
            ['=SOMME(B4:C4)', '=SOMME(B2:C2)', '=SOMME(B4:D4)', '=SOMME(B2:C4)'],
            {1: 'Cette plage additionne seulement les filles.', 2: SOI, 3: 'Cette plage compte chaque élève deux fois : dans sa case, puis dans le total de sa colonne.'},
            ["L'effectif total est la somme des totaux des deux colonnes, en B4 et C4.", 'La formule est **=SOMME(B4:C4)**.'], H5),
], delay=60, noeud=DONNEES)

H5B = 'En recopiant, le tableur décale les lignes ou les colonnes. Le symbole dollar bloque ce qui est écrit juste après lui : que faut-il bloquer ?'
B7 = ['| 5 |   |   |   |   |', '| 6 | Part des filles |   |   |   |', '| 7 | Part des garçons |   |   |   |']
modele('O5b-une-frequence-a-recopier', T5 % 2, "Fréquence à recopier : bloquer la ligne, la colonne ou les deux.", '1GEN-006', [
    formule("En B6, on veut la part des filles parmi les élèves qui viennent à vélo. On recopie ensuite la formule vers le bas, en B7, pour les garçons. Quelle formule écrire en B6 ?",
            ['=B2/B\\$4', '=B2/B4', '=B\\$2/B\\$4', '=B2/\\$B4'],
            {1: 'Recopiée en B7, cette formule divise par B5, une cellule vide.', 2: 'Recopiée en B7, cette formule donne encore la part des filles.', 3: "Ici le symbole dollar bloque la colonne : vers le bas, c'est la ligne qui se décale."},
            ['La part des filles est B2 divisé par B4. En B7, il faut B3 divisé par B4 : la ligne 4 ne doit pas bouger.', 'On bloque la ligne 4. La formule est **=B2/B\\$4**.'], H5B, True, B7),
    formule("En B6, on veut la part du vélo parmi les filles. On recopie ensuite la formule vers la droite, en C6, pour la part du bus parmi les filles. Quelle formule écrire en B6 ?",
            ['=B2/\\$D2', '=B2/D2', '=\\$B2/\\$D2', '=B2/D\\$2'],
            {1: 'Recopiée en C6, cette formule divise par E2, une cellule vide.', 2: 'Recopiée en C6, cette formule donne encore la part du vélo.', 3: "Ici le symbole dollar bloque la ligne : vers la droite, c'est la colonne qui se décale."},
            ['La part du vélo est B2 divisé par D2. En C6, il faut C2 divisé par D2 : la colonne D ne doit pas bouger.', 'On bloque la colonne D. La formule est **=B2/\\$D2**.'], H5B, True, ['| 5 |   | Vélo | Bus |   |', '| 6 | Filles |   |   |   |']),
    formule("En B6, on veut la part des filles à vélo parmi tous les élèves. On recopie ensuite la formule vers la droite et vers le bas, jusqu'en C7. Quelle formule écrire en B6 ?",
            ['=B2/\\$D\\$4', '=B2/D4', '=B2/D\\$4', '=\\$B\\$2/\\$D\\$4'],
            {1: "En la recopiant, la cellule de l'effectif total se décale : il faut la bloquer.", 2: 'La ligne est bloquée, mais vers la droite la colonne D devient E.', 3: 'La cellule B2 est bloquée aussi : tu obtiens quatre fois la même part.'},
            ["On divise toujours par l'effectif total, en D4 : ni la colonne D ni la ligne 4 ne doivent bouger.", 'La formule est **=B2/\\$D\\$4**.'], H5B, True, ['| 5 |   | Vélo | Bus |   |', '| 6 | Filles |   |   |   |', '| 7 | Garçons |   |   |   |']),
], level=2, delay=90, noeud=DONNEES)
