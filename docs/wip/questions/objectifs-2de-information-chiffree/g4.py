"""Écrit les 9 modèles neufs du groupe « Évolutions successives et réciproque » (objectifs 17 à 21), 2de.

Usage : python3 docs/wip/questions/objectifs-2de-information-chiffree/g4.py scripts/questions/2de-objectifs-information-chiffree-successives
"""
import sys

from commun import G, SUCCESSIVES, arrondi, case, distinctes, err, groupe, qcm, var, variation

modele = groupe(sys.argv[1], SUCCESSIVES, G)
SIGNES = '\n\nTaux d\'évolution global : $?\\,\\%$'

# --- Objectif 17 : taux global --------------------------------------------------------------------------------------------
H17 = 'Écris le coefficient multiplicateur de chaque évolution. Par quel nombre multiplie-t-on en tout ?'
SOMME = 'On n\'additionne pas les taux : la seconde évolution s\'applique à une valeur qui a déjà changé.'
COEF = 'C\'est le coefficient global écrit en pourcentage : il reste à lui retirer cent.'


def globale(texte, taux, variables, conditions=None):
    """taux : [('+', 'a'), ('-', 'b')…]"""
    produit = '*'.join(f'(100{s}{t})' for s, t in taux)
    n = len(taux)
    c = f'{produit}/{100 ** n}'
    coefs = '\\times'.join('{{eval:1%s%s/100;d}}' % x for x in taux)
    somme = ''.join(s + t for s, t in taux).lstrip('+')
    g = f'100*{c}-100'
    return variation(texte + SIGNES, variables,
                     [case('{{eval:%s;d}}' % g, [err('{{eval:%s;d}}' % somme, 'Taux additionnés', SOMME), err('{{eval:100*%s;d}}' % c, 'Coefficient lu comme un taux', COEF), err('{{eval:%s;d}}' % f'100-100*{c}', 'Signe inversé', 'Compare le coefficient global à un : au-dessus c\'est une hausse, en dessous une baisse.')])],
                     ['On multiplie les coefficients : $%s={{eval:%s;d}}$.' % (coefs, c), '${{eval:%s;d}}-1={{eval:%s-1;d}}$, soit un taux global de ${{eval:%s;d}}\\,\\%%$.' % (c, c, g)], H17, [f'{g} != 0'] + (conditions or []))


modele('O17a-hausse-et-baisse', 'Calculer un taux d\'évolution global : cas 1', 'Une hausse et une baisse.', '2-378',
       [globale('Le prix d\'un billet augmente de ${{a}}\\,\\%$, puis baisse de ${{b}}\\,\\%$.', [('+', 'a'), ('-', 'b')], [var('a', '10|20|30|40|50|60'), var('b', '5|10|15|20|30|40')], ['a != b']),
        globale('La fréquentation d\'un cinéma baisse de ${{b}}\\,\\%$, puis augmente de ${{a}}\\,\\%$.', [('-', 'b'), ('+', 'a')], [var('b', '10|20|30|40|50'), var('a', '5|15|20|25|30|50|60')], ['a != b', 'mod(a*b,50) == 0'])],
       [{'a': 20, 'b': 15}, {'b': 20, 'a': 30}], delay=60)
modele('O17b-meme-sens', 'Calculer un taux d\'évolution global : cas 2', 'Deux ou trois évolutions dans le même sens.', '2-378',
       [globale('Le nombre d\'abonnés d\'une chaîne augmente de ${{a}}\\,\\%$, puis de ${{b}}\\,\\%$.', [('+', 'a'), ('+', 'b')], [var('a', '10|20|30|40|50'), var('b', '5|10|15|20|25|30')], ['mod(a*b,50) == 0']),
        globale('Pendant les soldes, un prix baisse de ${{a}}\\,\\%$, puis encore de ${{b}}\\,\\%$.', [('-', 'a'), ('-', 'b')], [var('a', '20|30|40|50'), var('b', '10|20|30')]),
        globale('Une population augmente de ${{a}}\\,\\%$, puis de ${{b}}\\,\\%$, puis de ${{c}}\\,\\%$.', [('+', 'a'), ('+', 'b'), ('+', 'c')], [var('a', '10|20|50'), var('b', '10|20'), var('c', '50|100')])],
       [{'a': 20, 'b': 15}, {'a': 30, 'b': 20}, {'a': 10, 'b': 20, 'c': 50}], delay=75)

# --- Objectif 18 : évolution manquante -----------------------------------------------------------------------------------
H18 = 'Premier coefficient $\\times$ second coefficient $=$ coefficient global. Lequel des trois cherches-tu ?'
DIFF = 'On ne soustrait pas les taux : ce sont les coefficients qui se multiplient.'
RESTE = 'C\'est le coefficient cherché, en pourcentage : il reste à lui retirer cent.'
modele('O18a-evolution-manquante', 'Retrouver une évolution quand on connaît l\'évolution globale', 'La seconde ou la première évolution est à retrouver.', '2-368',
       [variation('Un prix augmente de ${{a}}\\,\\%$, puis change une seconde fois. En tout, il a {{if:g>0|augmenté|baissé}} de ${{eval:abs(g);d}}\\,\\%$.\n\nTaux de la seconde évolution : $?\\,\\%$', [var('a', '20|25|50|60'), var('b', '-40|-30|-20|-12|-10|10|20|30|40'), var('g', 'eval:a+b+a*b/100')],
                  [case('{{b}}', [err('{{eval:g-a;d}}', 'Taux soustraits', DIFF), err('{{eval:100+b}}', 'Coefficient lu comme un taux', RESTE), err('{{eval:-b}}', 'Signe inversé', 'Compare le coefficient trouvé à un : au-dessus c\'est une hausse, en dessous une baisse.')])],
                  ['On cherche $c$ tel que ${{eval:1+a/100;d}}\\times c={{eval:1+g/100;d}}$.', '$c=\\dfrac{ {{eval:1+g/100;d}} }{ {{eval:1+a/100;d}} }={{eval:1+b/100;d}}$, soit un taux de ${{b}}\\,\\%$.'], H18, ['g != 0', 'mod(a*b,100) == 0', 'g-a != -b']),
        variation('Une population change une première fois, puis baisse de ${{b}}\\,\\%$. En tout, elle a {{if:g>0|augmenté|baissé}} de ${{eval:abs(g);d}}\\,\\%$.\n\nTaux de la première évolution : $?\\,\\%$', [var('b', '10|20|40|50'), var('a', '-30|-20|-10|10|20|30|40|50|60'), var('g', 'eval:a-b-a*b/100')],
                  [case('{{a}}', [err('{{eval:g+b;d}}', 'Taux soustraits', DIFF), err('{{eval:100+a}}', 'Coefficient lu comme un taux', RESTE), err('{{eval:-a}}', 'Signe inversé', 'Compare le coefficient trouvé à un : au-dessus c\'est une hausse, en dessous une baisse.')])],
                  ['On cherche $c$ tel que $c\\times{{eval:1-b/100;d}}={{eval:1+g/100;d}}$.', '$c=\\dfrac{ {{eval:1+g/100;d}} }{ {{eval:1-b/100;d}} }={{eval:1+a/100;d}}$, soit un taux de ${{a}}\\,\\%$.'], H18, ['g != 0', 'g+b != -a'])],
       [{'a': 25, 'b': -12}, {'b': 20, 'a': 40}], delay=90)

# --- Objectif 19 : taux réciproque -------------------------------------------------------------------------------------------
H19 = 'L\'évolution réciproque ramène au départ : par quel nombre faut-il multiplier pour annuler le premier coefficient ?'
MEME = 'Le même taux ne ramène pas au départ : il se prend cette fois sur la valeur qui a changé.'


def reciproque(texte, s, variables, chiffres=None):
    c = f'(100{s}t)'
    inverse = '-' if s == '+' else ''
    exact = f'10000/{c}-100'
    if chiffres:
        r = '{{eval:round(10*(%s))/10;d}}' % exact
        oppose = '{{eval:-round(10*(%s))/10;d}}' % exact
        reste = '{{eval:100+round(10*(%s))/10;d}}' % exact
        fin, k, signe = ' (arrondi au dixième)', '{{eval:round(100000/%s)/1000;d}}' % c, '\\approx'
    else:
        r, oppose, reste = '{{eval:%s;d}}' % exact, '{{eval:100-10000/%s;d}}' % c, '{{eval:10000/%s;d}}' % c
        fin, k, signe = '', '{{eval:100/%s;d}}' % c, '='
    erreurs = [err(inverse + '{{t}}', 'Même taux', MEME), err(reste, 'Coefficient lu comme un taux', 'C\'est le coefficient réciproque, en pourcentage : il reste à lui retirer cent.'),
               err(oppose, 'Signe inversé', 'Pour revenir au départ, il faut une évolution dans l\'autre sens.')]
    return variation(texte + f'\n\nTaux d\'évolution réciproque{fin} : $?\\,\\%$', variables, [arrondi(r, 1, erreurs) if chiffres else case(r, erreurs)],
                     ['L\'évolution multiplie par ${{eval:%s/100;d}}$.' % c, 'Au retour, on multiplie par $\\dfrac{1}{ {{eval:%s/100;d}} }%s%s$.' % (c, signe, k), f'On retire $1$, puis on passe en pourcentage. Le taux réciproque est {"environ " if chiffres else ""}${r}\\,\\%$.'], H19)


modele('O19a-apres-une-hausse', 'Calculer un taux d\'évolution réciproque : cas 1', 'Revenir au départ après une hausse.', '2-379',
       [reciproque('Le prix de l\'essence a augmenté de ${{t}}\\,\\%$. On cherche l\'évolution qui le ramène à sa valeur de départ.', '+', [var('t', '25|60|100|150|300|400')]),
        reciproque('Une population a augmenté de ${{t}}\\,\\%$. On cherche l\'évolution qui la ramène à sa valeur de départ.', '+', [var('t', '10|15|20|30|35|40|45|50|70|80')], 1)],
       [{'t': 60}, {'t': 30}], delay=60)
modele('O19b-apres-une-baisse', 'Calculer un taux d\'évolution réciproque : cas 2', 'Revenir au départ après une baisse.', '2-379',
       [reciproque('Les ventes d\'un magasin ont baissé de ${{t}}\\,\\%$. On cherche l\'évolution qui les ramène à leur valeur de départ.', '-', [var('t', '20|50|60|75|80|90')]),
        reciproque('Le débit d\'une rivière a baissé de ${{t}}\\,\\%$. On cherche l\'évolution qui le ramène à sa valeur de départ.', '-', [var('t', '10|15|25|30|35|40|45|55|70')], 1)],
       [{'t': 60}, {'t': 30}], delay=60)

# --- Objectif 20 : sens global ----------------------------------------------------------------------------------------------
H20 = 'Pars d\'une valeur de $100$ et applique les deux évolutions, l\'une après l\'autre.'
OPT = ['plus grande qu\'au départ', 'plus petite qu\'au départ', 'égale à celle du départ']
COMPARE = 'Tu as comparé les deux taux : ils ne s\'appliquent pas à la même valeur.'
CALCUL = 'Calcule le coefficient global, puis compare-le à un.'


def sens(texte, taux, variables, juste, erreurs, conditions=None):
    c = '*'.join(f'(100{s}{t})' for s, t in taux) + '/10000'
    fin = ['plus grand que $1$ : la valeur est plus grande qu\'au départ.', 'plus petit que $1$ : la valeur est plus petite qu\'au départ.', 'égal à $1$ : on retrouve la valeur de départ.'][juste]
    return qcm(texte + '\n\nÀ la fin, la valeur est :', OPT, juste, erreurs, variables,
               ['Coefficient global : $%s={{eval:%s;d}}$.' % ('\\times'.join('{{eval:1%s%s/100;d}}' % x for x in taux), c), 'Il est ' + fin], H20, conditions)


PAREIL = 'Les deux taux se compensent en apparence seulement : le second s\'applique à une valeur qui a déjà changé.'
T = [var('t', '5|10|20|30|40|50|60')]
modele('O20a-meme-taux', 'Dire si une valeur a augmenté ou baissé : cas 1', 'Une hausse et une baisse de même taux.', '2-378',
       [sens('Un prix augmente de ${{t}}\\,\\%$, puis baisse de ${{t}}\\,\\%$.', [('+', 't'), ('-', 't')], T, 1, {2: ('Taux compensés', PAREIL), 0: ('Sens faux', CALCUL)}),
        sens('Une population baisse de ${{t}}\\,\\%$, puis augmente de ${{t}}\\,\\%$.', [('-', 't'), ('+', 't')], T, 1, {2: ('Taux compensés', PAREIL), 0: ('Dernière évolution seule', CALCUL)})],
       [{'t': 20}] * 2, delay=45)
AB = [var('a', '10|20|30|40|50|60'), var('d', '1..15')]
modele('O20b-taux-differents', 'Dire si une valeur a augmenté ou baissé : cas 2', 'Deux taux différents et trompeurs.', '2-378',
       [sens('Un prix baisse de ${{a}}\\,\\%$, puis augmente de ${{b}}\\,\\%$.', [('-', 'a'), ('+', 'b')], AB + [var('b', 'eval:a+d')], 1, {0: ('Taux comparés', COMPARE), 2: ('Égalité supposée', CALCUL)}, ['(100-a)*(100+b) < 9950']),
        sens('Une population augmente de ${{b}}\\,\\%$, puis baisse de ${{a}}\\,\\%$.', [('+', 'b'), ('-', 'a')], AB + [var('b', 'eval:a+d')], 1, {0: ('Taux comparés', COMPARE), 2: ('Égalité supposée', CALCUL)}, ['(100-a)*(100+b) < 9950']),
        sens('Un prix baisse de ${{a}}\\,\\%$, puis augmente de ${{b}}\\,\\%$.', [('-', 'a'), ('+', 'b')], [var('a', '20|50|60'), var('b', 'eval:100*a/(100-a)')], 2, {0: ('Taux comparés', COMPARE), 1: ('Sens faux', CALCUL)})],
       [{'a': 20, 'd': 4}, {'a': 20, 'd': 4}, {'a': 20}], delay=45)

# --- Objectif 21 : évolution répétée --------------------------------------------------------------------------------------------
H21 = 'Répéter une évolution, c\'est multiplier plusieurs fois par le même coefficient : quelle puissance apparaît ?'
FOIS = 'Tu as multiplié le taux par le nombre d\'années : chaque année, le taux s\'applique à une valeur qui a déjà changé.'
modele('O21a-valeur-finale', 'Calculer l\'effet d\'une évolution répétée : cas 1', 'Valeur après plusieurs hausses de même taux.', '2-378',
       [variation(texte, [var('m', '10..40'), var('V', 'eval:100*m'), var('t', '3|4|5|6|8|10'), var('n', '4..9')],
                  [arrondi('{{eval:round(V*(1+t/100)^n)}}', 0, [err('{{eval:V*(1+n*t/100);d}}', 'Taux multiplié', FOIS), err('{{eval:V*(1+t/100);d}}', 'Une seule évolution', 'Tu n\'as appliqué la hausse qu\'une seule fois.'), err('{{eval:round(V*(1+t/100)^(n-1))}}', 'Une évolution oubliée', 'Compte les années : il manque une hausse.')])],
                  ['Chaque année, on multiplie par ${{eval:1+t/100;d}}$.', 'Au bout de ${{n}}$ ans : ${{V}}\\times{{eval:1+t/100;d}}^{ {{n}} }\\approx{{eval:round(V*(1+t/100)^n)}}$.'], H21)
        for texte in ('Un village de ${{V}}$ habitants voit sa population augmenter de ${{t}}\\,\\%$ par an.\n\nAu bout de ${{n}}$ ans, il compte environ $?$ habitants (arrondis à l\'unité).',
                      'On place ${{V}}~\\unit{€}$ sur un compte qui rapporte ${{t}}\\,\\%$ par an.\n\nAu bout de ${{n}}$ ans, le compte contient environ $?~\\unit{€}$ (arrondis à l\'unité).')],
       [{'m': 20, 't': 5, 'n': 6}] * 2, delay=75)
modele('O21b-taux-global', 'Calculer l\'effet d\'une évolution répétée : cas 2', 'Taux global de plusieurs baisses de même taux.', '2-378',
       [variation(texte + '\n\nTaux d\'évolution global (arrondi à l\'unité) : $?\\,\\%$', [var('t', '5|8|10|12|15|20'), var('n', plage), var('G', 'eval:round(100*(1-t/100)^n)')],
                  [arrondi('{{eval:G-100}}', 0, [err('-{{eval:n*t}}', 'Taux multiplié', FOIS), err('{{G}}', 'Coefficient lu comme un taux', 'C\'est ce qu\'il reste, en pourcentage : le taux compare à la valeur de départ.'), err('{{eval:100-G}}', 'Signe oublié', 'C\'est une baisse : le taux d\'évolution est négatif.')])],
                  [f'À chaque fois, on multiplie par ${{{{eval:1-t/100;d}}}}$. En tout : ${{{{eval:1-t/100;d}}}}^{{ {{{{n}}}} }}\\approx{{{{eval:round(10000*(1-t/100)^n)/10000;d}}}}$.', '${{eval:round(10000*(1-t/100)^n)/10000;d}}-1={{eval:round(10000*(1-t/100)^n)/10000-1;d}}$, soit environ ${{eval:G-100}}\\,\\%$.'], H21, ['n*t-(100-G) > 2', 'abs(2*G-100) > 1'])
        for texte, plage in (('La valeur d\'une voiture baisse de ${{t}}\\,\\%$ par an pendant ${{n}}$ ans.', '4..8'), ('À chaque lavage, un tissu perd ${{t}}\\,\\%$ de sa couleur. On le lave ${{n}}$ fois.', '3..7'))],
       [{'t': 10, 'n': 5}] * 2, delay=75)
