"""Écrit les 5 modèles neufs du groupe « Avec le tableur » (objectifs 10 et 11), 3e.

Usage : python3 docs/wip/questions/objectifs-3e-statistiques/g3.py scripts/questions/3e-objectifs-statistiques-tableur
"""
import sys

from commun import G, INDICATEURS, case, coller, distinctes, err, ev, groupe, qcm, tableau, var, variation

modele = groupe(sys.argv[1], INDICATEURS, G)
PRENOMS = ['Ana', 'Bilal', 'Chloé', 'Dylan', 'Emma', 'Farid', 'Gaëlle']
JOURS = ['Lundi', 'Mardi', 'Mercredi', 'Jeudi', 'Vendredi', 'Samedi', 'Dimanche']


def feuille(entete, noms, dernier, cellule='…'):
    """Feuille de calcul : valeurs v1, v2, … dans B2, B3, … ; `dernier` : (étiquette, contenu de la cellule du résultat)."""
    lignes = [['1', *entete]] + [[str(i + 2), nom, '{{v%d}}' % (i + 1)] for i, nom in enumerate(noms)] + [[str(len(noms) + 2), dernier, cellule]]
    return tableau([' ', 'A', 'B'], lignes)


def vs(n, bornes):
    return [var(f'v{i}', bornes) for i in range(1, n + 1)]


# --- Objectif 10 : choisir la formule -------------------------------------------------------------------------------
H10 = 'Dans une formule, deux-points veut dire « de telle cellule jusqu\'à telle cellule ». Quelles cellules contiennent les valeurs ?'
PLAGE = 'Avec un point-virgule, le tableur ne prend que ces deux cellules : pour toutes les cellules de l\'une à l\'autre, on écrit deux-points.'
COLONNE = 'La colonne A contient les noms, pas les valeurs.'


def formule(texte, entete, noms, etiquette, article, options, erreurs, etapes, bornes):
    n = len(noms)
    fin = n + 1
    remplir = lambda t: t.replace('FIN', str(fin)).replace('RES', str(fin + 1))  # noqa: E731
    return qcm(f'{texte}\n\n{feuille(entete, noms, etiquette)}\n\nQuelle formule faut-il écrire dans la cellule B{fin + 1} pour calculer {article} ?', [remplir(o) for o in options], 0,
               {i + 1: e for i, e in enumerate(erreurs)}, vs(n, bornes), [remplir(e) for e in etapes], H10)


def jeu(*valeurs):
    return {f'v{i + 1}': v for i, v in enumerate(valeurs)}


NOTES7 = ('Voici les notes de sept élèves dans une feuille de calcul.', ['Élève', 'Note'], PRENOMS)
DUREES = ('Voici, dans une feuille de calcul, le temps de lecture de Lina chaque jour de la semaine, en minutes.', ['Jour', 'Durée'], JOURS)
BUTS5 = ('Voici, dans une feuille de calcul, le nombre de buts marqués par cinq joueurs.', ['Joueur', 'Buts'], PRENOMS[:5])
ETAPE = 'Les valeurs sont dans les cellules B2 à BFIN : la plage s\'écrit B2:BFIN.'
modele('O10a-moyenne-ou-mediane', 'Choisir la formule de tableur d\'un indicateur : cas 1', 'Moyenne ou médiane.', '3-032',
       [formule(*NOTES7, 'Moyenne', 'la moyenne des notes', ['=MOYENNE(B2:BFIN)', '=MEDIANE(B2:BFIN)', '=MOYENNE(B2;BFIN)', '=SOMME(B2:BFIN)'],
                [('Médiane', 'Cette formule calcule la médiane : on demande la moyenne.'), ('Point-virgule', PLAGE), ('Somme', 'Cette formule additionne les notes sans diviser par leur nombre.')],
                [ETAPE, 'La fonction qui calcule une moyenne est MOYENNE.'], '5..19'),
        formule(*DUREES, 'Médiane', 'la durée médiane', ['=MEDIANE(B2:BFIN)', '=MOYENNE(B2:BFIN)', '=MEDIANE(B2;BFIN)', '=B5'],
                [('Moyenne', 'Cette formule calcule la moyenne : on demande la médiane.'), ('Point-virgule', PLAGE), ('Cellule du milieu', 'La cellule du milieu ne donne pas la médiane : les valeurs ne sont pas rangées.')],
                [ETAPE, 'La fonction qui calcule une médiane est MEDIANE.'], '10..55'),
        formule(*BUTS5, 'Moyenne', 'le nombre moyen de buts', ['=MOYENNE(B2:BFIN)', '=MOYENNE(A2:AFIN)', '=MOYENNE(B2;BFIN)', '=MEDIANE(B2:BFIN)'],
                [('Mauvaise colonne', COLONNE), ('Point-virgule', PLAGE), ('Médiane', 'Cette formule calcule la médiane : on demande la moyenne.')], [ETAPE, 'La fonction qui calcule une moyenne est MOYENNE.'], '0..14')],
       [jeu(12, 8, 15, 9, 17, 11, 14), jeu(20, 35, 15, 40, 25, 50, 30), jeu(4, 9, 2, 7, 5)], delay=45)
E10B = [('Maximum seul', 'Cette formule donne la plus grande valeur : l\'étendue est un écart, il faut en retirer la plus petite.'),
        ('Dernière moins première', 'La dernière cellule et la première ne contiennent pas forcément la plus grande et la plus petite valeur.'),
        ('Ordre inversé', 'Le résultat serait négatif : on part de la plus grande valeur.')]
O10B = ['=MAX(B2:BFIN)-MIN(B2:BFIN)', '=MAX(B2:BFIN)', '=BFIN-B2', '=MIN(B2:BFIN)-MAX(B2:BFIN)']
S10B = [ETAPE, 'L\'étendue est l\'écart entre la plus grande valeur, donnée par MAX, et la plus petite, donnée par MIN.']
modele('O10b-etendue', 'Choisir la formule de tableur d\'un indicateur : cas 2', 'L\'étendue.', '3-032',
       [formule(*NOTES7, 'Étendue', 'l\'étendue des notes', O10B, E10B, S10B, '5..19'), formule(*DUREES, 'Étendue', 'l\'étendue des durées', O10B, E10B, S10B, '10..55')],
       [jeu(12, 8, 15, 9, 17, 11, 14), jeu(20, 35, 15, 40, 25, 50, 30)], delay=45)

# --- Objectif 11 : trouver le nombre affiché ------------------------------------------------------------------------


def affiche(contexte, etiquette, formule_, variables, reponse, erreurs, etapes, hint, conditions):
    texte, entete, noms = contexte
    res = len(noms) + 2
    return variation(f'{texte}\n\n{feuille(entete, noms, etiquette)}\n\nOn écrit « {formule_ % (res - 1)} » dans la cellule B{res}. Le nombre affiché est $?$.', variables, [case(reponse, erreurs)], etapes, hint, conditions)


def moyenne(contexte, bornes):
    n = len(contexte[2])
    s = '+'.join(f'v{i}' for i in range(1, n + 1))
    # La dernière valeur rend la moyenne entière
    v = vs(n - 1, bornes) + [var('m', bornes)] + [var(f'v{n}', f'eval:{n}*m-(' + '+'.join(f'v{i}' for i in range(1, n)) + ')')]
    bas, haut = bornes.split('..')
    return affiche(contexte, 'Moyenne', '=MOYENNE(B2:B%d)', v, '{{m}}',
                   [err(ev(s), 'Somme', 'C\'est la somme des valeurs : il reste à la diviser par leur nombre.'), err('{{eval:(v1+v%d)/2;d}}' % n, 'Première et dernière', 'Tu as pris seulement la première et la dernière cellule : deux-points veut dire toutes les cellules de l\'une à l\'autre.'),
                    err('{{v%d}}' % ((n + 1) // 2), 'Cellule du milieu', 'C\'est la cellule du milieu de la colonne : la formule calcule la moyenne.')],
                   ['La formule calcule la moyenne des $%d$ valeurs des cellules B2 à B%d.' % (n, n + 1), '$\\dfrac{ {{eval:%s}} }{%d}={{m}}$' % (s, n)], 'Que calcule la fonction MOYENNE ? Sur quelles cellules ?',
                   [f'v{n} >= {bas}', f'v{n} <= {haut}'] + distinctes('m', s, f'(v1+v{n})/2', f'v{(n + 1) // 2}'))


BUTS = '1..14'
modele('O11a-moyenne', 'Trouver le nombre affiché par une formule de tableur : cas 1', 'Une formule MOYENNE.', '3-032',
       [moyenne(BUTS5, BUTS), moyenne(('Voici, dans une feuille de calcul, les notes de quatre élèves.', ['Élève', 'Note'], PRENOMS[:4]), '6..18')],
       [{'v1': 4, 'v2': 9, 'v3': 2, 'v4': 10, 'm': 6}, {'v1': 12, 'v2': 8, 'v3': 15, 'm': 11}], delay=60)

DESORDRE = {7: [5, 2, 7, 6, 1, 4, 3], 5: [4, 1, 5, 2, 3]}


def desordre(n, depart, pas):
    """Valeurs croissantes x1 < … < xn, placées en désordre dans la colonne : v_i = x_{DESORDRE[i]}."""
    v = [var('x1', depart)]
    for i in range(2, n + 1):
        v += [var(f'd{i}', pas), var(f'x{i}', f'eval:x{i - 1}+d{i}')]
    return v + [var(f'v{i + 1}', f'eval:x{r}') for i, r in enumerate(DESORDRE[n])]


def mediane(contexte, depart, pas):
    n = len(contexte[2])
    c = (n + 1) // 2
    s = '+'.join(f'x{i}' for i in range(1, n + 1))
    return affiche(contexte, 'Médiane', '=MEDIANE(B2:B%d)', desordre(n, depart, pas), '{{x%d}}' % c,
                   [err('{{v%d}}' % c, 'Cellule du milieu', 'C\'est la cellule du milieu de la colonne : range d\'abord les valeurs dans l\'ordre croissant.'),
                    err(ev(f'x{n}-x1'), 'Étendue', 'C\'est l\'étendue : la formule calcule la médiane.'),
                    err(ev(f'round(({s})/{n})'), 'Moyenne', 'C\'est proche de la moyenne : la formule calcule la médiane.')],
                   ['La formule calcule la médiane des valeurs des cellules B2 à B%d.' % (n + 1), 'Dans l\'ordre croissant : ' + coller(' ; '.join('${{x%d}}$' % i for i in range(1, n + 1))) + '.', 'La valeur du milieu est ${{x%d}}$.' % c],
                   'Que calcule la fonction MEDIANE ? Les valeurs de la colonne sont-elles rangées ?', distinctes(f'x{c}', f'v{c}', f'x{n}-x1', f'round(({s})/{n})'))


modele('O11b-mediane', 'Trouver le nombre affiché par une formule de tableur : cas 2', 'Une formule MEDIANE, colonne non rangée.', '3-032',
       [mediane(DUREES, '10..20', '2|3|5|8|10'), mediane(BUTS5, '1..4', '1..5')],
       [{'x1': 10, 'd2': 5, 'd3': 8, 'd4': 2, 'd5': 10, 'd6': 10, 'd7': 5}, {'x1': 2, 'd2': 1, 'd3': 2, 'd4': 5, 'd5': 3}], delay=60)


def etendue(contexte, depart, pas):
    n = len(contexte[2])
    o = DESORDRE[n]
    res = n + 2
    e = f'x{n}-x1'
    fin = f'max(v{n}-v1,v1-v{n})'
    return affiche(contexte, 'Étendue', '=MAX(B2:B%d)-MIN(B2:B{0})'.format(res - 1), desordre(n, depart, pas), ev(e),
                   [err('{{x%d}}' % n, 'Maximum', 'C\'est la plus grande valeur : la formule en retire la plus petite.'), err(ev(fin), 'Première et dernière', 'Tu as pris la première et la dernière cellule : MAX et MIN cherchent dans toute la colonne.'),
                    err(ev(f'x{n}+x1'), 'Somme', 'Tu as additionné : la formule soustrait la plus petite valeur à la plus grande.')],
                   ['MAX donne la plus grande valeur, ${{x%d}}$. MIN donne la plus petite, ${{x1}}$.' % n, '${{x%d}}-{{x1}}=%s$' % (n, ev(e))], 'Que donne MAX ? Que donne MIN ? La formule soustrait ces deux nombres.',
                   distinctes(e, f'x{n}', fin, f'x{n}+x1'))


modele('O11c-etendue', 'Trouver le nombre affiché par une formule de tableur : cas 3', 'Une formule MAX − MIN.', '3-032',
       [etendue(DUREES, '10..20', '2|3|5|8|10'), etendue(BUTS5, '1..4', '1..5')],
       [{'x1': 10, 'd2': 5, 'd3': 8, 'd4': 2, 'd5': 10, 'd6': 10, 'd7': 5}, {'x1': 2, 'd2': 1, 'd3': 2, 'd4': 5, 'd5': 3}], delay=60)
