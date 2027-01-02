"""Écrit les 7 modèles neufs du groupe « Demi-droite graduée » (objectifs 11 à 14).

Usage : python3 docs/wip/questions/objectifs-6e-nombres-decimaux/g3.py scripts/questions/6-objectifs-nombres-decimaux-droite
"""
import sys

from commun_6dec import DECIMAUX, d, ev, groupe, nombre, selon, spec, var, variation

modele = groupe(sys.argv[1], DECIMAUX + ' > droite graduée')
W = '10^p'  # l'écart entre deux nombres écrits est 1/W


def droite(debut, fin, pas, parts, suite='', ecrits=2):
    """`ecrits` : combien de nombres écrits ; sans `labels`, une droite au centième affiche des fractions (17/5)."""
    labels = ', '.join(d('(n+%d)/%s' % (i, W)) for i in range(ecrits))
    return '\n\n```line\nstart: %s\nend: %s\nstep: %s\nmajor: %s\nlabels: %s\n%s```' % (d(debut), d(fin), d(pas), parts, labels, suite)


# --- Objectif 11 : ce que vaut un petit intervalle -------------------------------------------------------------------
T11 = 'Ce que vaut un petit intervalle : cas %d'
VAUT = 'Sur cette demi-droite graduée, un petit intervalle vaut, en écriture décimale, $?$.'
H11 = 'Calcule l\'écart entre deux nombres écrits, puis compte les petits intervalles entre eux.'
GRAND = 'C\'est l\'écart entre deux nombres écrits : il est partagé en plusieurs petits intervalles.'
PETIT = 'C\'est dix fois trop petit : regarde les deux nombres écrits.'
OFFICE = 'Compte les petits intervalles : il n\'y en a pas dix entre deux nombres écrits.'
PARTS = 'Le nombre de petits intervalles ne s\'écrit pas après la virgule : il faut partager l\'écart.'
ET11 = ['Entre deux nombres écrits qui se suivent, l\'écart est $%s$ et il y a $%s$ petits intervalles.', 'Un petit intervalle vaut $%s\\div%s=%s$.']


def e11(parts):
    return [ET11[0] % (d('1/' + W), parts), ET11[1] % (d('1/' + W), parts, d('1/(%s*(%s))' % (W, parts.strip('{}'))))]


NP = [var('p', '0..2'), var('n', '2..98')]
modele('O11a-partage-en-dix', T11 % 1, 'Partage en dix, entre deux entiers, deux dixièmes ou deux centièmes.', '6-108',
       [nombre(VAUT + droite('n/' + W, '(n+1)/' + W, '1/(10*%s)' % W, 10), '1/(10*%s)' % W, [('1/' + W, 'Grand intervalle', GRAND), ('1/(100*%s)' % W, 'Un rang trop petit', PETIT)], NP, e11('10'), H11, ['mod(n,10) != 0', 'mod(n,10) != 9'])],
       [[{'p': 0, 'n': 7}, {'p': 1, 'n': 34}, {'p': 2, 'n': 52}]], delay=30)


def partage(k, erreurs):
    return nombre(VAUT + droite('n/' + W, '(n+2)/' + W, '1/(k*%s)' % W, '{{k}}', ecrits=3), '1/(k*%s)' % W, erreurs + [('1/(10*%s)' % W, 'Partage en dix supposé', OFFICE), ('k/(10*%s)' % W, 'Nombre de parts écrit après la virgule', PARTS)],
                  [var('k', k), var('p', '0|1'), var('n', '2..48')], e11('{{k}}'), H11, ['mod(n,10) != 0', 'mod(n,10) < 8'])


modele('O11b-autre-partage', T11 % 2, 'Partage en deux, quatre ou cinq.', '6-108',
       [partage('2|5', [('1/' + W, 'Grand intervalle', GRAND)]), partage('4', [('1/(5*%s)' % W, 'Traits comptés', 'Tu as compté les traits : compte les petits intervalles, d\'un trait au suivant.')])],
       [[{'k': 2, 'p': 0, 'n': 3}, {'k': 5, 'p': 1, 'n': 23}], {'k': 4, 'p': 0, 'n': 6}], delay=40)

# --- Objectif 12 : lire une abscisse -----------------------------------------------------------------------------------
T12 = 'Lire l\'abscisse d\'un point : cas %d'
ABS = 'L\'abscisse du point $A$, en écriture décimale, est $?$.'
H12 = 'Cherche d\'abord ce que vaut un petit intervalle, puis avance depuis le nombre écrit à gauche du point.'
TRAITS = 'Tu as compté le trait de départ : compte les petits intervalles, d\'un trait au suivant.'
UNPAS = 'Un petit intervalle ne vaut pas l\'écart entre deux nombres écrits : cet écart est partagé.'
V12 = [var('p', '0|1'), var('n', '2..48'), var('j', '1..13')]
C12 = ['mod(n,10) != 0', 'mod(n,10) < 8']


def lire(j, k, x):
    return ['Un petit intervalle vaut $%s$.' % d('1/(%s*%s)' % (k, W)), 'Le point est à $%s$ petit{{if:%s>1|s}} intervalle{{if:%s>1|s}} de $%s$.' % (ev(j), j, j, d('n/' + W)), '$%s+%s=%s$.' % (d('n/' + W), d('(%s)/(%s*%s)' % (j, k, W)), d(x))]


X = 'n/%s+j/(10*%s)' % (W, W)
modele('O12a-partage-en-dix', T12 % 1, 'Partage en dix, lecture au dixième ou au centième.', '6-108',
       [nombre(ABS + droite('n/' + W, '(10*n+14)/(10*%s)' % W, '1/(10*%s)' % W, 10, 'points: A=%s\n' % d(X)), X,
               [('n/%s+j/(100*%s)' % (W, W), 'Un rang trop petit', 'Un petit intervalle vaut dix fois plus : regarde les deux nombres écrits.'), ('n/%s+j/%s' % (W, W), 'Un rang trop grand', UNPAS), ('n/%s+(j+1)/(10*%s)' % (W, W), 'Traits comptés', TRAITS)],
               V12, lire('j', '10', X), H12, C12 + ['j != 10'])],
       [[{'p': 0, 'n': 7, 'j': 4}, {'p': 1, 'n': 34, 'j': 12}]], delay=40)

XK = 'n/%s+j/(k*%s)' % (W, W)
VK = [var('k', '2|4|5'), var('p', '0|1'), var('n', '2..48'), var('j', '1..9')]
CK = C12 + ['mod(j,k) != 0', 'j < 2*k']


def autre(k, erreurs):
    return nombre(ABS + droite('n/' + W, '(n+2)/' + W, '1/(k*%s)' % W, '{{k}}', 'points: A=%s\n' % d(XK), 3), XK,
                  [('n/%s+j/(10*%s)' % (W, W), 'Partage en dix supposé', OFFICE), ('n/%s+j/%s' % (W, W), 'Un rang trop grand', UNPAS)] + erreurs, [var('k', k)] + VK[1:], lire('j', 'k', XK), H12, CK)


modele('O12b-autre-partage', T12 % 2, 'Partage en deux, quatre ou cinq.', '6-108',
       [autre('4|5', [('n/%s+(j+1)/(k*%s)' % (W, W), 'Traits comptés', TRAITS)]), autre('2', [])],  # en deux : « traits comptés » donne la même réponse que « un rang trop grand »
       [[{'k': 5, 'p': 0, 'n': 3, 'j': 3}, {'k': 4, 'p': 0, 'n': 6, 'j': 5}], {'k': 2, 'p': 1, 'n': 23, 'j': 1}], delay=45)

# --- Objectif 13 : agrandissements ----------------------------------------------------------------------------------------
Y = 'n+a/10+b/100+c/1000'
Z1, Z1F, Z2, Z2F = 'n+a/10', 'n+a/10+1/10', 'n+a/10+b/100', 'n+a/10+b/100+1/100'


def zooms(etiquettes):
    def un(g, f, pas):
        return 'zoom: %s ; %s ; step %s%s\n' % (d(g), d(f), pas, ' ; labels %s, %s' % (d(g), d(f)) if etiquettes else '')
    return 'labels: {{n}}, {{eval:n+1}}\npoints: A=%s\n' % d(Y) + un(Z1, Z1F, '0.01') + un(Z2, Z2F, '0.001')


def agrandie(etiquettes):
    return nombre(ABS + '\n\n```line\nstart: {{n}}\nend: {{eval:n+1}}\nstep: 0.1\n' + zooms(etiquettes) + '```', Y,
                  [(Z2, 'Arrêt au premier agrandissement', 'Tu t\'es arrêté au premier agrandissement : continue la lecture sur la dernière droite.'), ('n+a/10+c/100', 'Agrandissement du milieu oublié', 'Tu as sauté la droite du milieu : elle donne les centièmes.'), ('n+a/10+b/100+(c+1)/1000', 'Traits comptés', TRAITS)],
                  [var('n', '1..9'), var('a', '1..8'), var('b', '1..8'), var('c', '2..8')],
                  ['Première droite, en dixièmes : le point est entre $%s$ et $%s$.' % (d(Z1), d(Z1F)), 'Deuxième droite, en centièmes : il est entre $%s$ et $%s$.' % (d(Z2), d(Z2F)), 'Dernière droite, en millièmes : il est à ${{c}}$ petits intervalles de $%s$, son abscisse est $%s$.' % (d(Z2), d(Y))],
                  'Chaque droite agrandit un petit intervalle de celle du dessus. Cherche les nombres de ses deux bouts.', ['b != c'])


modele('O13a-deux-agrandissements', 'Lire une abscisse sur une demi-droite agrandie deux fois', 'Lecture jusqu\'au millième.', '6-108', [agrandie(True), agrandie(False)], [{'n': 2, 'a': 4, 'b': 7, 'c': 3}] * 2, delay=90)

# --- Objectif 14 : placer un point -------------------------------------------------------------------------------------------
T14 = 'Placer un point sur une demi-droite graduée : cas %d'
H14 = 'Cherche d\'abord ce que vaut un petit intervalle, puis avance depuis le nombre écrit juste avant.'


def placer(x, fin, k, variables, conditions):
    return variation('Place le nombre $%s$ sur la demi-droite graduée.' % d(x) + droite('n/' + W, fin, '1/(%s*%s)' % (k, W), k if k == '10' else '{{k}}', 'placer: %s\n' % d(x), 2 if k == '10' else 3), variables, [], lire('j', k, x), H14, conditions)


modele('O14a-partage-en-dix', T14 % 1, 'Partage en dix, au dixième ou au centième.', '6-107',
       [placer(X, '(10*n+12)/(10*%s)' % W, '10', [var('p', '0|1'), var('n', '2..48'), var('j', '1..12')], C12 + ['j != 10'])], [{'p': 0, 'n': 7, 'j': 4}],
       [spec('juste, au dixième', 0, ['7.4'], 'correct', {'p': '0', 'n': '7', 'j': '4'}), spec('juste, au centième', 0, ['3.52'], 'correct', {'p': '1', 'n': '34', 'j': '12'}),
        spec('trait de départ compté', 0, ['7.3'], 'incorrect', {'p': '0', 'n': '7', 'j': '4'})], delay=45)
modele('O14b-autre-partage', T14 % 2, 'Partage en deux, quatre ou cinq.', '6-107',
       [placer(XK, '(n+2)/' + W, 'k', VK, CK)], [{'k': 5, 'p': 0, 'n': 3, 'j': 3}],
       [spec('juste, partage en cinq', 0, ['3.6'], 'correct', {'k': '5', 'p': '0', 'n': '3', 'j': '3'}), spec('juste, partage en quatre', 0, ['7.25'], 'correct', {'k': '4', 'p': '0', 'n': '6', 'j': '5'}),
        spec('juste, partage en deux, au centième', 0, ['2.35'], 'correct', {'k': '2', 'p': '1', 'n': '23', 'j': '1'}), spec('six petits intervalles au lieu de trois', 0, ['4.2'], 'incorrect', {'k': '5', 'p': '0', 'n': '3', 'j': '3'})], delay=45)
