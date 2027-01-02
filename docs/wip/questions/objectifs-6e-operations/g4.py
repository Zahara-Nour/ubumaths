"""Écrit les 7 modèles neufs du groupe « Programmes de calcul » (objectifs 19 à 21).

Usage : python3 docs/wip/questions/objectifs-6e-operations/g4.py scripts/questions/6e-objectifs-operations-programmes
"""
import json
import os
import sys

from operations6e import ALGO, d, ev, groupe, pb, qcm, spec, vs
from operations6e import d6

dossier = sys.argv[1]
DRAPEAU = 'quand le drapeau vert pressé\n'


def scratch(*lignes):
    return '```scratch\n' + DRAPEAU + '\n'.join(lignes) + '\n```'


# --- Objectif 19 : rôle d'une instruction ---------------------------------------------------------------------------------------------
m19 = groupe(dossier, ALGO, '6-194')
T19 = 'Reconnaître le rôle d\'une instruction : cas %d'
E19 = 'Voici un programme.\n\n%s\n\nDans ce programme, l\'instruction « %s » :'
DEMANDE = 'demander [Choisis un nombre.] et attendre'
PROG = scratch(DEMANDE, 'mettre [nombre v] à ((réponse) * ({{a}}))', 'dire (nombre)')
ROLES = ['demande un nombre à l\'utilisateur', 'fait un calcul et garde le résultat', 'affiche le résultat', 'lance le programme']
NOMS = ['Entrée', 'Calcul', 'Affichage', 'Lancement']
LIGNES = ['demander Choisis un nombre. et attendre', 'mettre nombre à réponse $\\times$ ${{a}}$', 'dire nombre']
MESSAGES = {0: 'Pour demander un nombre, le programme utilise « demander … et attendre ».', 1: 'Le calcul est fait par l\'instruction « mettre nombre à … ».', 2: 'Le résultat est affiché par l\'instruction « dire nombre ».', 3: 'Le programme est lancé quand on clique sur le drapeau vert.'}
ETAPE = ['« demander … et attendre » pose la question, puis attend qu\'on tape un nombre.', '« mettre nombre à … » fait le calcul et garde le résultat, sans rien afficher.', '« dire nombre » affiche le résultat dans une bulle.']
m19('O19a-cas-1', T19 % 1, 'Demander, calculer ou afficher.',
    [qcm(E19 % (PROG, LIGNES[i]), ROLES, i, {j: (NOMS[j], MESSAGES[j]) for j in range(4) if j != i}, vs(a='2..9'), [ETAPE[i], 'Dans ce programme, cette instruction ' + ROLES[i] + '.'], 'Imagine que tu lances le programme : que se passe-t-il à l\'écran quand vient cette instruction ?', melanger=True) for i in range(3)], delay=45)
BOUCLE = scratch('mettre [nombre v] à ({{b}})', 'répéter ({{n}}) fois', 'ajouter ({{a}}) à [nombre v]', 'fin', 'dire (nombre)')
FOIS = ['est exécutée une seule fois, avant les répétitions', 'est exécutée ${{n}}$ fois', 'est exécutée une seule fois, après les répétitions', 'n\'est jamais exécutée']
N19 = ['Une fois, avant', 'À chaque tour', 'Une fois, après', 'Jamais']
L19 = ['mettre nombre à ${{b}}$', 'ajouter ${{a}}$ à nombre', 'dire nombre']
OU = ['au-dessus du bloc « répéter » : elle est exécutée une seule fois, avant les répétitions.', 'à l\'intérieur du bloc « répéter » : elle est exécutée à chaque tour, donc ${{n}}$ fois.', 'au-dessous du bloc « répéter » : elle est exécutée une seule fois, après les répétitions.']
m19('O19b-cas-2', T19 % 2, 'Avant, dans ou après une répétition.',
    [qcm(E19 % (BOUCLE, L19[i]), FOIS, i, {j: (N19[j], 'Toutes les instructions sous le drapeau vert sont exécutées.' if j == 3 else 'Regarde la place de l\'instruction : est-elle à l\'intérieur du bloc « répéter » ?') for j in range(4) if j != i}, vs(b='1..9', n='3..8', a='2..9'),
         ['L\'instruction est placée ' + OU[i]], 'L\'instruction est-elle à l\'intérieur du bloc « répéter » ?', melanger=False) for i in range(3)], delay=45)

# --- Objectif 20 : exécuter ---------------------------------------------------------------------------------------------------------------
m20 = groupe(dossier, ALGO, '6-195')
T20 = 'Trouver le résultat d\'un programme de calcul : cas %d'
E20 = 'Voici un programme de calcul.\n\n%s\n\nOn choisit le nombre $%s$. Le résultat est $?$.'
H20 = 'Suis les étapes dans l\'ordre et écris chaque résultat.'
X = d('x/10')


def phrases(*etapes):
    return '\n'.join('- ' + x for x in ('Choisir un nombre.',) + etapes)


R20 = '(a*x+10*b)*k'
m20('O20a-cas-1', T20 % 1, 'Un programme en phrases, un nombre de départ décimal.',
    [pb(E20 % (phrases('Le multiplier par ${{a}}$', 'Ajouter ${{b}}$ au résultat', 'Multiplier le résultat par ${{k}}$'), X), [(d('(%s)/10' % R20), [(d('(a*x+10*b)/10'), 'Dernière étape oubliée', 'Tu as oublié la dernière étape : multiplie encore le résultat.'), (d('(a*x*k+10*b)/10'), 'Étapes dans le désordre', 'La dernière multiplication porte sur tout le résultat, pas seulement sur le premier produit.'),
                                                                                                                                         (d('(x+10*b)*a*k/10'), 'Étapes dans le désordre', 'Tu as ajouté avant de multiplier : suis les étapes dans l\'ordre.')])],
        vs(x='12..49!m(10)', a='2..5', b='2..9', k='2..4'), ['$%s\\times{{a}}=%s$' % (X, d('a*x/10')), '$%s+{{b}}=%s$' % (d('a*x/10'), d('(a*x+10*b)/10')), '$%s\\times{{k}}=%s$' % (d('(a*x+10*b)/10'), d('(%s)/10' % R20))], H20, ['mod(a*x,10) != 0', 'mod(%s,10) != 0' % R20])], delay=90)


def depart(s, mot, fin):
    y = '(a*x+10*b%sx)/10' % s
    return pb(E20 % (phrases('Le multiplier par ${{a}}$', 'Ajouter ${{b}}$ au résultat', fin), X), [(d(y), [(d('(a*x+10*b)/10'), 'Dernière étape oubliée', 'Tu as oublié la dernière étape : %s le nombre de départ, $%s$.' % (mot, X)), (d('(a*x+10*b%sa*x)/10' % s), 'Mauvais nombre repris', 'Le nombre de départ est celui qu\'on a choisi, $%s$, pas le résultat de la première étape.' % X)])],
              vs(x='12..49!m(10)', a='3..6', b='2..9'), ['$%s\\times{{a}}=%s$' % (X, d('a*x/10')), '$%s+{{b}}=%s$' % (d('a*x/10'), d('(a*x+10*b)/10')), 'Le nombre de départ est $%s$.' % X, '$%s%s%s=%s$' % (d('(a*x+10*b)/10'), s, X, d(y))], 'Quel est le nombre de départ ? Il sert deux fois.', ['mod(a*x,10) != 0', 'mod(a*x%sx,10) != 0' % s])


m20('O20b-cas-2', T20 % 2, 'Le nombre de départ sert une deuxième fois.', [depart('+', 'ajoute', 'Ajouter le nombre de départ'), depart('-', 'soustrais', 'Soustraire le nombre de départ')], delay=90)
R = '(x+10*a)*b-10*k'
m20('O20c-cas-3', T20 % 3, 'Un programme en blocs.',
    [pb(E20 % (scratch(DEMANDE, 'mettre [nombre v] à ((réponse) + ({{a}}))', 'mettre [nombre v] à ((nombre) * ({{b}}))', 'mettre [nombre v] à ((nombre) - ({{k}}))', 'dire (nombre)'), X),
        [(d('(%s)/10' % R), [(d('((x+10*a)*b)/10'), 'Dernière instruction oubliée', 'Tu as oublié la dernière soustraction.'), (d('(x+10*a*b-10*k)/10'), 'Seul le nombre ajouté multiplié', 'Le bloc multiplie tout le nombre obtenu, pas seulement le nombre ajouté.'), (d('(x*b+10*a-10*k)/10'), 'Étapes dans le désordre', 'Le programme ajoute d\'abord, puis il multiplie.')])],
        vs(x='12..49!m(10)', a='1..9', b='2..5', k='1..9'), ['« nombre » garde à chaque fois le dernier résultat.', '$%s+{{a}}=%s$' % (X, d('(x+10*a)/10')), '$%s\\times{{b}}=%s$' % (d('(x+10*a)/10'), d('(x+10*a)*b/10')), '$%s-{{k}}=%s$' % (d('(x+10*a)*b/10'), d('(%s)/10' % R))], H20, ['mod(x*b,10) != 0'])], delay=90)

# --- Objectif 21 : écrire un programme -----------------------------------------------------------------------------------------------------
m21 = groupe(dossier, ALGO, '6-210')
T21 = 'Écrire un programme qui donne un résultat demandé : cas %d'


def programme(demande, attendu, essais, variables, etapes, hint, conditions=()):
    return d6.variation('Écris un programme qui %s\n\n```calcul\nattendu: %s\nessais: %s\n```' % (demande, attendu, essais), variables, [], etapes, hint, list(conditions))


def specs(nom, liste):
    """`liste` : (description, variation, réponse, statut, variables)."""
    f = os.path.join(dossier, nom + '.json')
    m = json.load(open(f, encoding='utf-8'))
    m['testSpecs'] = [spec(x, vi, r, s, v) for x, vi, r, s, v in liste]
    with open(f, 'w', encoding='utf-8') as s:
        json.dump(m, s, ensure_ascii=False, indent='\t')
        s.write('\n')


AUTRES = 'D\'autres programmes sont justes, s\'ils utilisent le nombre choisi et affichent ce qui est demandé.'
UN = 'affiche $%s$ quand on choisit le nombre ${{n}}$.'
m21('O21a-cas-1', T21 % 1, 'Un seul nombre et son résultat.',
    [programme(UN % ev('n*a'), 'afficher nombre × {{a}}', '{{n}}', vs(n='3..9', a='3..9'), ['On cherche une opération qui transforme ${{n}}$ en $%s$.' % ev('n*a'), 'Par exemple, ${{n}}\\times{{a}}=%s$. Le programme affiche « nombre $\\times$ ${{a}}$ ».' % ev('n*a'), AUTRES], 'Quelle opération transforme ${{n}}$ en $%s$ ?' % ev('n*a'), ['n != a']),
     programme(UN % '{{r}}', 'afficher nombre - {{a}}', '{{n}}', vs(n='12..30', a='3..9', r='eval:n-a'), ['On cherche une opération qui transforme ${{n}}$ en ${{r}}$.', 'Par exemple, ${{n}}-{{a}}={{r}}$. Le programme affiche « nombre $-$ ${{a}}$ ».', AUTRES], 'Le résultat est-il plus grand ou plus petit que ${{n}}$ ?')], delay=240)
V1, V2 = dict(n=4, a=3), dict(n=15, a=6, r=9)
specs('O21a-cas-1', [('juste', 0, 'afficher nombre × 3', 'correct', V1), ('juste, par une addition', 0, 'afficher nombre + 8', 'correct', V1), ('résultat recopié', 0, 'afficher 12', 'incorrect', V1), ('ajoute le résultat', 0, 'afficher nombre + 12', 'incorrect', V1), ('rien d\'affiché', 0, 'mettre résultat à nombre × 3', 'incorrect', V1),
                     ('juste', 1, 'afficher nombre - 6', 'correct', V2), ('addition', 1, 'afficher nombre + 6', 'incorrect', V2)])
DEUX = 'affiche $%s$ quand on choisit ${{n}}$, et $%s$ quand on choisit ${{m}}$.'
H21 = 'Cherche une opération qui marche pour ${{n}}$, puis essaie-la avec ${{m}}$.'
m21('O21b-cas-2', T21 % 2, 'Deux nombres et leurs résultats.',
    [programme(DEUX % (ev('n*a'), ev('m*a')), 'afficher nombre × {{a}}', '{{n}} ; {{m}}', vs(n='3..6', m='7..10', a='3..9'), ['Ajouter $%s$ marche pour ${{n}}$, mais pas pour ${{m}}$.' % ev('n*a-n'), 'Multiplier par ${{a}}$ marche pour les deux : ${{n}}\\times{{a}}=%s$ et ${{m}}\\times{{a}}=%s$.' % (ev('n*a'), ev('m*a')), 'Le programme affiche « nombre $\\times$ ${{a}}$ ».'], H21),
     programme(DEUX % (ev('n*k'), ev('m+n*k-n')), 'afficher nombre + {{a}}', '{{n}} ; {{m}}', vs(n='3..6', m='7..10', k='2..4', a='eval:n*k-n'), ['Multiplier par ${{k}}$ marche pour ${{n}}$, mais pas pour ${{m}}$.', 'Ajouter ${{a}}$ marche pour les deux : ${{n}}+{{a}}=%s$ et ${{m}}+{{a}}=%s$.' % (ev('n*k'), ev('m+a')), 'Le programme affiche « nombre $+$ ${{a}}$ ».'], H21)], delay=300)
V1, V2 = dict(n=4, m=10, a=3), dict(n=4, m=10, k=3, a=8)
specs('O21b-cas-2', [('juste', 0, 'afficher nombre × 3', 'correct', V1), ('ne marche que pour le premier', 0, 'afficher nombre + 8', 'incorrect', V1), ('ne marche que pour le second', 0, 'afficher nombre + 20', 'incorrect', V1), ('résultat recopié', 0, 'afficher 12', 'incorrect', V1),
                     ('juste', 1, 'afficher nombre + 8', 'correct', V2), ('ne marche que pour le premier', 1, 'afficher nombre × 3', 'incorrect', V2)])
