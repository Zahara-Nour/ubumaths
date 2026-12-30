"""Écrit les 12 modèles neufs du groupe « Calculer avec des vecteurs » (objectifs 7 à 10).

Usage : python3 docs/wip/questions/objectifs-2de-vecteurs/g2.py scripts/questions/2de-objectifs-vecteurs-calcul
"""
import re
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], SOMME, N)
AB, AC, AD, BC = v('AB'), v('AC'), v('AD'), v('BC')

# --- Objectif 7 : relation de Chasles -----------------------------------------------------------------------
L, V, J = alphabet('ABCD', 'MNPQ', 'EFGH')
NUL = '\\vec{0}'
SENS = ('Sens contraire', 'Regarde où commence le déplacement et où il finit : tu as échangé l\'origine et l\'extrémité.')
OUBLI = ('Un vecteur oublié', 'Tu as oublié un vecteur : la somme en compte trois.')
LUS = ('Lettres lues sans remettre en ordre', 'Remets d\'abord les vecteurs dans l\'ordre : chaque extrémité doit être l\'origine du suivant.')
JAMAIS = ('Pas simplifié', 'On peut simplifier : change l\'ordre des termes, ou remplace « enlever un vecteur » par « ajouter son opposé ».')
PASSIMPLE = 'on ne peut pas simplifier'


def vecteurs(texte):
    """`BC + AB` → les flèches, avec les lettres du tirage."""
    return re.sub(r'[A-D]{2}|0', lambda m: NUL if m[0] == '0' else V(m[0]), texte.replace(' ', '')) if texte != 'zéro' else '0'


def chasles(somme, juste, faux, etapes, hint):
    options = [juste] + [f[0] for f in faux]
    return qcm(f'$${vecteurs(somme)}$$', [o if o == PASSIMPLE else f'${vecteurs(o)}$' for o in options], 0,
               {i + 1: f[1] for i, f in enumerate(faux)}, [J], [f'${vecteurs(e)}$' for e in etapes], hint, melanger=True)


HO = 'Remets les vecteurs dans l\'ordre : l\'extrémité de l\'un doit être l\'origine du suivant.'
HD = 'Enlever un vecteur, c\'est ajouter son opposé : échange ses deux lettres.'
J3 = [{'j': 0}, {'j': 1}, {'j': 2}]
PAREIL = dict(consigne='Simplifie.', delay=45)
modele('O7a-chasles-ordre', 'Simplifier une somme avec la relation de Chasles : cas 1', 'Somme à remettre dans l\'ordre.', '2-297',
       [chasles('BC + AB', 'AC', [('CA', SENS), ('0', LUS), (PASSIMPLE, JAMAIS)], ['BC + AB = AB + BC', 'AB + BC = AC'], HO),
        chasles('BC + CD + AB', 'AD', [('DA', SENS), ('0', LUS), ('BD', OUBLI)], ['BC + CD + AB = AB + BC + CD', 'AB + BC + CD = AD'], HO),
        chasles('CD + AB + BC', 'AD', [('DA', SENS), ('0', LUS), ('AC', OUBLI)], ['CD + AB + BC = AB + BC + CD', 'AB + BC + CD = AD'], HO)],
       J3, **PAREIL)
EGAUX = ('Vecteurs crus égaux', 'La différence n\'est nulle que si les deux vecteurs sont égaux.')
modele('O7b-chasles-difference', 'Simplifier une somme avec la relation de Chasles : cas 2', 'Avec une différence.', '2-297',
       [chasles('AB - CB', 'AC', [('CA', SENS), ('0', EGAUX), (PASSIMPLE, JAMAIS)], ['AB - CB = AB + BC', 'AB + BC = AC'], HD),
        chasles('AB - AC', 'CB', [('BC', SENS), ('0', EGAUX), (PASSIMPLE, JAMAIS)], ['AB - AC = AB + CA', 'CA + AB = CB'], HD + ' Puis change l\'ordre.'),
        chasles('AB - CB + CD', 'AD', [('DA', SENS), ('AC', OUBLI), (PASSIMPLE, JAMAIS)], ['AB - CB + CD = AB + BC + CD', 'AB + BC + CD = AD'], HD)],
       J3, **PAREIL)
ZERO = ('Nombre 0', 'Une somme de vecteurs est un vecteur : il faut une flèche au-dessus du zéro.')
TOT = ('Un vecteur oublié', 'Tu t\'es arrêté trop tôt : il reste un vecteur à ajouter.')
modele('O7c-chasles-vecteur-nul', 'Simplifier une somme avec la relation de Chasles : cas 3', None, '2-297',
       [chasles('AB + BC + CA', '0', [('zéro', ZERO), ('AC', TOT), ('2AC', ('Vecteurs ajoutés à tort', 'Les deux derniers déplacements se compensent : ils sont de sens contraires.'))],
                ['AB + BC + CA = AC + CA', 'AC + CA = 0'], 'Suis le trajet : d\'où part-il, où arrive-t-il ?'),
        chasles('AB + BA', '0', [('zéro', ZERO), ('2AB', ('Vecteurs crus égaux', 'Ces deux vecteurs sont de sens contraires : ils ne sont pas égaux.')), ('BA', TOT)],
                ['AB + BA = 0'], 'Suis le trajet : d\'où part-il, où arrive-t-il ?'),
        chasles('AB - CB - AC', '0', [('zéro', ZERO), ('AC', TOT), ('2AC', ('Signe oublié', 'Le dernier vecteur est enlevé, pas ajouté.'))],
                ['AB - CB - AC = AB + BC + CA', 'AB + BC + CA = 0'], HD)],
       J3, **PAREIL)

# --- Objectif 8 : écrire un vecteur en fonction de deux autres, par le calcul --------------------------------
TRI = {'A': ('1', '1'), 'B': ('9', '2'), 'C': ('3', '6')}
PAR = {'A': ('1', '1'), 'B': ('7', '1'), 'C': ('9', '5'), 'D': ('3', '5')}
COTE = {'A': 'bas', 'B': 'bas', 'C': 'haut', 'D': 'haut', 'M': 'bas', 'N': 'haut-droite'}


def dessin(sommets, points, segments, desc, cotes=None):
    """`points` : {nom: (origine, extrémité, rapport)}, placés sur les côtés."""
    corps = [f'{n} = point({x}, {y}, etiquette="{COTE[n]}")' for n, (x, y) in sommets.items()]
    for n, (o, e, k) in points.items():
        (x0, y0), (x1, y1) = sommets[o], sommets[e]
        corps.append(f'{n} = point({{{{eval:round(100*({x0}+({k})*({int(x1) - int(x0)})))/100;d}}}}, {{{{eval:round(100*({y0}+({k})*({int(y1) - int(y0)})))/100;d}}}}, etiquette="{(cotes or COTE)[n]}")')
    corps.append(f'polygone({", ".join(sommets)})')
    corps += [f'segment({s[0]}, {s[1]})' for s in segments]
    return figure('0 ; 10 ; 0 ; 7', '\n'.join(corps), desc, grille=False)


def ecris(cible, b, d):
    return f'Écris ${v(cible)}$ en fonction des vecteurs ${b}$ et ${d}$.\n\n$${v(cible)}=?\\,{b}+?\\,{d}$$'


E = lambda x: f'{{{{eval:{x}}}}}'
OUVERT = 'Vecteur mal décomposé', 'Ce vecteur ne part pas du bon point : décompose-le avec la relation de Chasles, il contient aussi le premier vecteur.'
ECH = 'Nombres échangés', 'Tu as échangé les deux nombres.'
SIGNE = 'Signe', 'Regarde le sens : faut-il avancer dans ce sens ou dans le sens contraire ?'
MS = {'M': 'haut-droite'}
PQ = [var('q', '3|4|5'), var('p', '1..4')]
C8 = ['p < q', '2*p != q']


def cote(defn, premier, trajet, x, y, xo, k):
    """M sur [BC] d'un triangle."""
    return variation(f'$ABC$ est un triangle. Le point $M$ est défini par ${defn}$.\n\n'
                     + dessin(TRI, {'M': ('B', 'C', k)}, ['AM'], 'Le triangle ABC et le point M sur le côté [BC].', MS) + '\n\n' + ecris('AM', AB, AC),
                     PQ, [nombre(E(x), [err(xo[0], *xo[1]), err(E(y), *ECH)]), nombre(E(y), [err(E(x), *ECH), err(E(f'-({y})'), *SIGNE)] if y == 'p/q' else [err('1', *OUVERT), err(E(x), *ECH)])],
                     trajet + [f'On regroupe : ${v("AM")}={E(x)}\\,{AB}+{E(y)}\\,{AC}$.'], premier, C8)


CHM = 'Relation de Chasles : '
modele('O8a-point-sur-un-cote', 'Écrire un vecteur en fonction de deux autres par le calcul : cas 1', 'Un point sur un côté d\'un triangle ou d\'un parallélogramme.', '2-291',
       [cote(f'{v("BM")}={E("p/q")}\\,{BC}', 'Passe par $B$, puis écris $\\overrightarrow{BC}$ avec $\\overrightarrow{AB}$ et $\\overrightarrow{AC}$.',
             [CHM + f'${v("AM")}={AB}+{v("BM")}={AB}+{E("p/q")}\\,{BC}$.', f'Or ${BC}={v("BA")}+{AC}=-{AB}+{AC}$.'], '1-p/q', 'p/q', ('1', OUVERT), 'p/q'),
        cote(f'{v("CM")}={E("p/q")}\\,{v("CB")}', 'Passe par $C$, puis écris $\\overrightarrow{CB}$ avec $\\overrightarrow{AB}$ et $\\overrightarrow{AC}$.',
             [CHM + f'${v("AM")}={AC}+{v("CM")}={AC}+{E("p/q")}\\,{v("CB")}$.', f'Or ${v("CB")}={v("CA")}+{AB}=-{AC}+{AB}$.'], 'p/q', '1-p/q', (E('-p/q'), SIGNE), '1-p/q')]
       + [variation(f'$ABCD$ est un parallélogramme. $M$ est le milieu du segment $[{seg}]$.\n\n'
                    + dessin(PAR, {'M': (seg[0], seg[1], '1/2')}, ['AM'], f'Le parallélogramme ABCD et M, milieu du côté [{seg}].', {'M': cm}) + '\n\n' + ecris('AM', AB, AD), [],
                    [nombre(x, [err(y, *ECH), err('-' + x, *SIGNE)]), nombre(y, [err(x, *ECH), err('-' + y, *SIGNE)])], etapes, h)
          for seg, x, y, cm, etapes, h in [
              ('DC', '\\frac{1}{2}', '1', 'haut', [CHM + f'${v("AM")}={AD}+{v("DM")}$.', f'Or ${v("DM")}=\\dfrac{{1}}{{2}}\\,{v("DC")}=\\dfrac{{1}}{{2}}\\,{AB}$, car $ABCD$ est un parallélogramme.'], 'Passe par $D$ ; dans un parallélogramme, les côtés opposés donnent des vecteurs égaux.'),
              ('BC', '1', '\\frac{1}{2}', 'droite', [CHM + f'${v("AM")}={AB}+{v("BM")}$.', f'Or ${v("BM")}=\\dfrac{{1}}{{2}}\\,{BC}=\\dfrac{{1}}{{2}}\\,{AD}$, car $ABCD$ est un parallélogramme.'], 'Passe par $B$ ; dans un parallélogramme, les côtés opposés donnent des vecteurs égaux.')]],
       [{'q': 3, 'p': 1}, {'q': 4, 'p': 3}, {}, {}], noeud=COMBI, delay=120)

MN = v('MN')
modele('O8b-deux-points', 'Écrire un vecteur en fonction de deux autres par le calcul : cas 2', 'Un vecteur entre deux points définis par des égalités.', '2-291',
       [variation(f'$ABC$ est un triangle. Les points $M$ et $N$ sont définis par ${v("AM")}={E("p/q")}\\,{AB}$ et ${v("AN")}={E("r/s")}\\,{AC}$.\n\n'
                  + dessin(TRI, {'M': ('A', 'B', 'p/q'), 'N': ('A', 'C', 'r/s')}, ['MN'], 'Le triangle ABC, M sur [AB] et N sur [AC].', {'M': 'bas', 'N': 'gauche'}) + '\n\n' + ecris('MN', AB, AC),
                  [var('q', '2..5'), var('p', '1..4'), var('s', '2..5'), var('r', '1..4')],
                  [nombre(E('-p/q'), [err(E('p/q'), *SIGNE), err(E('r/s'), *ECH)]), nombre(E('r/s'), [err(E('-r/s'), *SIGNE), err(E('-p/q'), *ECH)])],
                  [CHM + f'${MN}={v("MA")}+{v("AN")}=-{v("AM")}+{v("AN")}$.', f'Donc ${MN}={E("-p/q")}\\,{AB}+{E("r/s")}\\,{AC}$.'], 'Va de $M$ à $N$ en passant par $A$.',
                  ['p < q', 'r < s', 'p*s != r*q']),
        variation(f'$ABC$ est un triangle. Les points $M$ et $N$ sont définis par ${v("AM")}={E("p/q")}\\,{AB}$ et ${v("BN")}={E("r/q")}\\,{BC}$.\n\n'
                  + dessin(TRI, {'M': ('A', 'B', 'p/q'), 'N': ('B', 'C', 'r/q')}, ['MN'], 'Le triangle ABC, M sur [AB] et N sur [BC].') + '\n\n' + ecris('MN', AB, AC),
                  [var('q', '3|4|5'), var('p', '1..4'), var('r', '1..4')],
                  [nombre(E('1-p/q-r/q'), [err(E('1-p/q'), *OUVERT), err(E('p/q+r/q-1'), *SIGNE)]), nombre(E('r/q'), [err(E('-r/q'), *SIGNE), err(E('1-p/q-r/q'), *ECH)])],
                  [CHM + f'${MN}={v("MB")}+{v("BN")}={E("1-p/q")}\\,{AB}+{E("r/q")}\\,{BC}$.', f'Or ${BC}=-{AB}+{AC}$.', f'On regroupe : ${MN}={E("1-p/q-r/q")}\\,{AB}+{E("r/q")}\\,{AC}$.'],
                  'Va de $M$ à $N$ en passant par $B$, puis écris $\\overrightarrow{BC}$ avec $\\overrightarrow{AB}$ et $\\overrightarrow{AC}$.',
                  ['p < q', 'r < q', 'p+r != q', 'abs(q-p-r) != r']),
        variation(f'$ABCD$ est un parallélogramme. $M$ est le milieu du segment $[AB]$ et $N$ est défini par ${v("DN")}={E("p/q")}\\,{v("DC")}$.\n\n'
                  + dessin(PAR, {'M': ('A', 'B', '1/2'), 'N': ('D', 'C', 'p/q')}, ['MN'], 'Le parallélogramme ABCD, M milieu de [AB] et N sur [DC].', {'M': 'bas', 'N': 'haut'}) + '\n\n' + ecris('MN', AB, AD),
                  [var('q', '3|4|5'), var('p', '1..4')],
                  [nombre(E('p/q-1/2'), [err(E('p/q'), 'Trajet incomplet', 'Pars de $M$, pas de $A$ : il faut d\'abord aller de $M$ à $A$.'), err(E('1/2-p/q'), *SIGNE)]), nombre('1', [err('-1', *SIGNE), err(E('p/q-1/2'), *ECH)])],
                  [CHM + f'${MN}={v("MA")}+{AD}+{v("DN")}$.', f'Or ${v("MA")}=-\\dfrac{{1}}{{2}}\\,{AB}$ et ${v("DN")}={E("p/q")}\\,{v("DC")}={E("p/q")}\\,{AB}$.', f'On regroupe : ${MN}={E("p/q-1/2")}\\,{AB}+{AD}$.'],
                  'Va de $M$ à $N$ en passant par $A$, puis par $D$.', C8)],
       [{'q': 3, 'p': 1, 's': 4, 'r': 3}, {'q': 4, 'p': 1, 'r': 1}, {'q': 3, 'p': 2}], noeud=COMBI, delay=150)


def pas_a_pas(o, f, x, y):
    """M défini par OM = p/q OF, où [OF] est le côté [BC] ; A est l'origine commune."""
    ao, af, of, om = v('A' + o), v('A' + f), v(o + f), v(o + 'M')
    db = '-1' if o == 'B' else '1'
    dc = '1' if o == 'B' else '-1'
    m = 'Relation de Chasles : on revient de $%s$ à $A$, puis on va de $A$ à $%s$.' % (o, f)
    return variation(f'$ABC$ est un triangle. Le point $M$ est défini par ${om}={E("p/q")}\\,{of}$.\n\n'
                     + dessin(TRI, {'M': ('B', 'C', 'p/q' if o == 'B' else '1-p/q')}, ['AM'], 'Le triangle ABC et le point M sur le côté [BC].', MS)
                     + f'\n\nÉcris ${v("AM")}$ en passant par ${o}$.\n\n$${v("AM")}={ao}+?\\,{of}$$\n\nDécompose ${of}$.\n\n$${of}=?\\,{AB}+?\\,{AC}$$\n\nRemplace et regroupe.\n\n$${v("AM")}=?\\,{AB}+?\\,{AC}$$', PQ,
                     [nombre(E('p/q'), [err(E('1-p/q'), 'Mauvais nombre', 'Relis la définition du point $M$.')]), nombre(db, [err(dc, 'Signe', m)]), nombre(dc, [err(db, 'Signe', m)]),
                      nombre(E(x), [err(E(y), *ECH), err('1' if o == 'B' else E('-p/q'), *(OUVERT if o == 'B' else SIGNE))]), nombre(E(y), [err(E(x), *ECH), err(E('-p/q') if o == 'B' else '1', *(SIGNE if o == 'B' else OUVERT))])],
                     [CHM + f'${v("AM")}={ao}+{om}={ao}+{E("p/q")}\\,{of}$.', f'${of}={v(o + "A")}+{af}=-{ao}+{af}$.', f'On remplace et on regroupe : ${v("AM")}={E(x)}\\,{AB}+{E(y)}\\,{AC}$.'],
                     'À la dernière étape, remplace $\\overrightarrow{%s}$ par ce que tu viens de trouver, puis compte les $\\overrightarrow{A%s}$.' % (o + f, o), C8)


modele('O8e-pas-a-pas', 'Écrire un vecteur en fonction de deux autres par le calcul, pas à pas', None, '2-291',
       [pas_a_pas('B', 'C', '1-p/q', 'p/q'), pas_a_pas('C', 'B', 'p/q', '1-p/q')], [{'q': 3, 'p': 1}, {'q': 4, 'p': 3}], noeud=COMBI, delay=180)

# --- Objectif 9 : I est le milieu de [AB] -------------------------------------------------------------------
LM, VM, JM = alphabet('ABI', 'MNK', 'EFJ')


def math9(t):
    """`AI = IB` → flèches ; `|AI| = |IB|` → longueurs."""
    t = re.sub(r'\|([ABI]{2})\|', lambda m: '⟦' + m[1] + '⟧', t)
    t = re.sub(r'(?<!⟦)\b(-?(?:\d|½)?)([ABI]{2})\b', lambda m: m[1].replace('½', '\\dfrac{1}{2}\\,') + VM(m[2]), t)
    return re.sub(r'⟦(\w+)⟧', lambda m: LM(m[1]), t).replace('= 0', '=' + NUL).replace(' ', '')


INTRO = '${}$ est le milieu du segment $[{}]$'.format(LM('I'), LM('AB'))
LONGUEUR = 'Longueurs', 'Une égalité de longueurs ne suffit pas : le point peut être ailleurs que sur le segment.'
OPPOSE = 'Sens oublié', 'Regarde le sens des deux flèches : elles sont de sens contraires.'
RAPPORT = 'Rapport renversé', 'Regarde les longueurs : le segment entier est deux fois plus long que sa moitié.'


def milieu(justes, faux, preuve):
    options = justes + [f[0] for f in faux]
    return cocher(f'Coche **toutes** les égalités qui veulent dire que {INTRO}.', [f'${math9(o)}$' for o in options], [0, 1], {i + 2: f[1] for i, f in enumerate(faux)}, [JM], preuve,
                  'Fais un dessin du segment et de son milieu, et mets les flèches : compare le sens, puis la longueur.')


FIN = 'Une égalité de longueurs ne dit rien de la direction : elle ne suffit pas.'
modele('O9a-milieu-egalites', 'Traduire un milieu par une égalité de vecteurs : cas 1', 'Reconnaître les bonnes égalités.', '2-287',
       [milieu(['AI = IB', 'IA+IB = 0'], [('IA = IB', OPPOSE), ('|AI| = |IB|', LONGUEUR), ('AB = ½AI', RAPPORT)],
               [f'Au milieu, on fait deux fois le même déplacement : ${math9("AI = IB")}$, ce qui s\'écrit aussi ${math9("IA+IB = 0")}$.', FIN]),
        milieu(['AB = 2AI', 'IA = -IB'], [('AI = BI', OPPOSE), ('|IA| = |IB|', LONGUEUR), ('BA = 2AI', OPPOSE)],
               [f'Au milieu, le déplacement entier est le double du premier : ${math9("AB = 2AI")}$ ; et ${math9("IA = -IB")}$, car ces vecteurs sont opposés.', FIN]),
        milieu(['AI = ½AB', 'BI = IA'], [('AI+IB = 0', ('Vecteurs crus opposés', 'Ces deux vecteurs ont le même sens : leur somme n\'est pas nulle.')), ('|AB| = 2|AI|', LONGUEUR), ('IA = ½AB', OPPOSE)],
               [f'Le milieu est à la moitié du déplacement : ${math9("AI = ½AB")}$ ; et, dans l\'autre sens, ${math9("BI = IA")}$.', FIN])],
       J3, delay=75)


def complete(g, d, x, faux):
    return variation(f'{INTRO}.\n\n$${VM(g)}=?\\,{VM(d)}$$', [JM], [nombre(x, [err(*f) for f in faux])],
                     [{'2': 'Même sens, longueur double', '-2': 'Sens contraires, longueur double', '-1': 'Sens contraires, même longueur', '\\frac{1}{2}': 'Même sens, longueur deux fois plus petite',
                       '-\\frac{1}{2}': 'Sens contraires, longueur deux fois plus petite'}[x] + f' : ${VM(g)}={x if x != "-1" else "-"}{VM(d)}$.'],
                     'Fais un dessin, avec les deux flèches : compare leur sens, puis leur longueur.')


H, MH = '\\frac{1}{2}', '-\\frac{1}{2}'
MEME = 'Signe en trop', 'Les deux flèches ont le même sens : le nombre est positif.'
modele('O9b-milieu-nombre', 'Traduire un milieu par une égalité de vecteurs : cas 2', 'Compléter le nombre.', '2-289',
       [complete('AB', 'IB', '2', [('-2', *MEME), (H, *RAPPORT)]), complete('BA', 'AI', '-2', [('2', *OPPOSE), (MH, *RAPPORT)]),
        complete('IA', 'AB', MH, [(H, *OPPOSE), ('-2', *RAPPORT)]), complete('BI', 'BA', H, [(MH, *MEME), ('2', *RAPPORT)]),
        complete('AI', 'BI', '-1', [('1', *OPPOSE), (MH, 'Un demi', 'Au milieu, ces deux vecteurs ont la même longueur.')])],
       J3 + J3[:2], noeud=PRODUIT, delay=45, consigne='Complète.')

# --- Objectif 10 : alignement ou parallélisme ---------------------------------------------------------------
OPT = ['les points $A$, $B$ et $C$ sont alignés', 'les droites $(AB)$ et $(CD)$ sont parallèles', 'on ne peut rien dire']
CD = v('CD')
NOMS = ['Alignement', 'Parallélisme', 'Rien']
COL = 'L\'égalité dit que deux vecteurs sont colinéaires : on peut conclure.'


def conclure(egalite, juste, messages, variables, etapes, hint, conditions=None):
    return qcm(f'$A$, $B$, $C$ et $D$ sont quatre points distincts tels que ${egalite}$. Que peut-on dire ?', OPT, juste,
               {i: (NOMS[i], m) for i, m in messages.items()}, variables, etapes, hint, conditions, melanger=True)


KS = [var('k', '-4|-3|-2|2|3|4')]
MA = {1: 'L\'égalité ne parle pas du point $D$ : elle ne dit rien de la droite $(CD)$.', 2: COL}
MP = {0: 'Les deux vecteurs n\'ont pas de point commun : l\'égalité donne la même direction, pas un alignement.', 2: COL}
ML = {0: 'C\'est une égalité de longueurs, sans flèches : elle ne donne pas la direction.', 1: 'C\'est une égalité de longueurs, sans flèches : elle ne donne pas la direction.'}
AL = f'${AB}$ et ${AC}$ sont colinéaires et ont le point $A$ en commun : $A$, $B$ et $C$ sont alignés.'
PL = f'${AB}$ et ${CD}$ sont colinéaires : les droites $(AB)$ et $(CD)$ sont parallèles.'
H10 = 'Y a-t-il des flèches ? Si oui, les deux vecteurs sont colinéaires : ont-ils un point commun ?'
modele('O10a-alignement', 'Reconnaître un alignement ou des droites parallèles : cas 1', None, '2-303',
       [conclure(f'{AB}={{{{k}}}}\\,{AC}', 0, MA, KS, [AL], H10),
        conclure(f'{v("CA")}={{{{k}}}}\\,{v("CB")}', 0, MA, KS, [f'${v("CA")}$ et ${v("CB")}$ sont colinéaires et ont le point $C$ en commun : $A$, $B$ et $C$ sont alignés.'], H10)],
       [{'k': 3}, {'k': -2}], noeud=COLIN, delay=45)
modele('O10b-parallelisme', 'Reconnaître un alignement ou des droites parallèles : cas 2', None, '2-437',
       [conclure(f'{AB}={{{{k}}}}\\,{CD}', 1, MP, KS, [PL], H10)], [[{'k': -2}, {'k': 3}]], noeud=COLIN, delay=45)
RIEN = 'Il n\'y a pas de flèches : c\'est une égalité de longueurs. Elle ne dit rien des directions, on ne peut pas conclure.'
modele('O10c-longueurs', 'Reconnaître un alignement ou des droites parallèles : cas 3', None, '2-303',
       [conclure('AB={{k}}\\,AC', 2, ML, [var('k', '2..5')], [RIEN], H10), conclure('AB={{k}}\\,CD', 2, ML, [var('k', '2..5')], [RIEN], H10)],
       [{'k': 3}, {'k': 2}], noeud=COLIN, delay=45)
modele('O10d-egalite-a-transformer', 'Reconnaître un alignement ou des droites parallèles, avec une égalité à transformer', None, '2-303',
       [conclure(f'{{{{p}}}}\\,{AB}{{{{q;+}}}}\\,{AC}={NUL}', 0, MA, [var('p', '2..5'), var('q', '2..5;±')], [f'On isole ${AB}$ : ${AB}={E("-q/p")}\\,{AC}$.', AL], 'Isole l\'un des deux vecteurs.', ['abs(p) != abs(q)']),
        conclure(f'{AB}+{{{{k}}}}\\,{CD}={NUL}', 1, MP, [var('k', '2..5')], [f'On isole ${AB}$ : ${AB}={E("-k")}\\,{CD}$.', PL], 'Isole l\'un des deux vecteurs.'),
        conclure(f'{AB}={{{{k}}}}\\left({CD}+{v("DA")}\\right)', 0, {1: 'Simplifie d\'abord la somme : le point $D$ disparaît.', 2: COL}, [var('k', '2..5')],
                 [CHM + f'${CD}+{v("DA")}={v("CA")}$.', f'Donc ${AB}={{{{k}}}}\\,{v("CA")}={E("-k")}\\,{AC}$.', AL], 'Simplifie d\'abord la somme avec la relation de Chasles.')],
       [{'p': 2, 'q': -3}, {'k': 3}, {'k': 2}], noeud=COLIN, delay=75)
