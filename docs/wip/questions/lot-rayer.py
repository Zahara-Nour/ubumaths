"""Écrit les 6 modèles de grilles à rayer (chantier comptes-mere-ubu, PR 2).

Usage : python3 docs/wip/questions/lot-rayer.py scripts/questions/rayer-modeles
puis   pnpm tsx scripts/questions/labyrinthe-chemins.ts --dir scripts/questions/rayer-modeles --ecrire

Décisions de David le 2026-12-19 (journal docs/archive/wip/comptes-mere-ubu-progress.md § PR 2) :
deux paliers par sorte de nombres ; entiers en 6e sans point ; décimaux 0,1 à 5 puis 0,1 à 9,9 ;
niveaux à la suite de ceux du point. Le bloc tire la grille (graine posée par le générateur) ;
une spec tourne à graine fixe : `A_CALCULER` est remplacé par la solution.
Réécrire un lot déjà créé efface l'`id` des fichiers : le remettre.
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

CONSIGNE = 'Raye des nombres pour que chaque ligne et chaque colonne donne son total.'

NOEUD_ENTIERS = 'Nombres et calculs > Entiers : addition et soustraction'
NOEUD_DECIMAUX = 'Nombres et calculs > Décimaux : calculs > addition'
NOEUD_RELATIFS = 'Nombres et calculs > Relatifs : calculs > sommes'

CONTROLE = ('**Le contrôle.** Une case rayée compte à la fois pour sa ligne et pour sa colonne : '
            'chaque choix se vérifie sur la colonne avant de passer à la ligne suivante.')

CORRIGES = {
    'entiers': [
        '**La méthode.** On additionne tous les nombres d’une ligne et on compare avec son '
        'total : l’écart, c’est ce qu’il faut rayer dans cette ligne.',
        '**Un exemple.** La ligne $3$, $5$, $4$ doit donner $7$. Toute la ligne fait '
        '$3 + 5 + 4 = 12$ : il faut rayer $12 - 7 = 5$, donc le $5$.',
        CONTROLE,
    ],
    'décimaux': [
        '**La méthode.** On additionne tous les nombres d’une ligne et on compare avec son '
        'total : l’écart, c’est ce qu’il faut rayer dans cette ligne.',
        '**Un exemple.** La ligne $1{,}2$, $0{,}7$, $2{,}5$ doit donner $3{,}7$. Toute la ligne '
        'fait $1{,}2 + 0{,}7 + 2{,}5 = 4{,}4$ : il faut rayer $4{,}4 - 3{,}7 = 0{,}7$, donc le '
        '$0{,}7$.',
        CONTROLE,
    ],
    'relatifs': [
        '**La méthode.** On additionne tous les nombres d’une ligne et on compare avec son '
        'total : l’écart, c’est la somme des nombres à rayer. Rayer un nombre positif fait '
        'baisser le total, rayer un nombre négatif le fait monter.',
        '**Un exemple.** La ligne $-3$, $5$, $4$ doit donner $9$. Toute la ligne fait '
        '$-3 + 5 + 4 = 6$, c’est $3$ de moins que $9$ : il faut rayer des nombres dont la somme '
        'est $-3$, donc le $-3$.',
        CONTROLE,
    ],
}

INDICES = {
    'entiers': 'Additionne toute une ligne : l’écart avec son total, c’est ce qu’il faut rayer. '
               'Commence par la ligne où l’écart est le plus petit.',
    'décimaux': 'Additionne toute une ligne : l’écart avec son total, c’est ce qu’il faut rayer. '
                'Commence par la ligne où l’écart est le plus petit.',
    'relatifs': 'Additionne toute une ligne et compare avec son total. Rayer un nombre négatif '
                'fait monter le total de la ligne.',
}


def bloc(*lignes):
    return '```rayer\n' + '\n'.join(lignes) + '\n```'


def variation(sorte, grille, nombres):
    lignes = [f'grille: {grille}']
    if nombres:
        lignes.append(f'nombres: {nombres}')
    lignes.append('rayer: oui')
    return {
        'statement': CONSIGNE + '\n\n' + bloc(*lignes),
        'variables': [],
        'conditions': [],
        'correction': {'steps': CORRIGES[sorte]},
        'hint': INDICES[sorte],
    }


def specs(grilles):
    out = []
    for i, g in enumerate(grilles):
        out += [
            {'description': f'Grille {g} : la bonne grille', 'variationIndex': i, 'variables': {},
             'expected': {'status': 'correct'}, 'answers': ['A_CALCULER']},
            {'description': f'Grille {g} : une case oubliée', 'variationIndex': i,
             'variables': {}, 'expected': {'status': 'incorrect'},
             'answers': ['A_CALCULER:sans-fin']},
            {'description': f'Grille {g} : une autre case oubliée', 'variationIndex': i,
             'variables': {}, 'expected': {'status': 'incorrect'},
             'answers': ['A_CALCULER:sans-debut']},
        ]
    return out


def modele(fichier, titre, description, grades, level, delay, sorte, nombres, grilles, noeud,
           point):
    m = {
        'title': titre,
        'description': description,
        'grades': grades,
        'level': level,
        'delay': delay,
        'status': 'draft',
        'variations': [variation(sorte, g, nombres) for g in grilles],
        'testSpecs': specs(grilles),
        'rangement': {'noeud': noeud, 'point': point},
    }
    chemin = os.path.join(DOSSIER, fichier)
    if os.path.exists(chemin):
        ancien = json.load(open(chemin, encoding='utf-8'))
        if 'id' in ancien:
            m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')


X = '\u00d7'

modele('01-rayer-entiers-petite.json', 'Grille à rayer : des entiers (petite grille)',
       f'Rayer des nombres de 1 à 9 pour que chaque ligne et chaque colonne donne son total '
       f'(grilles 3 {X} 3, 4 {X} 3, 3 {X} 4)',
       ['6'], 1, 120, 'entiers', None, ['3 x 3', '4 x 3', '3 x 4'], NOEUD_ENTIERS, None)

modele('02-rayer-entiers-grande.json', 'Grille à rayer : des entiers (grande grille)',
       f'Rayer des nombres de 1 à 9 pour que chaque ligne et chaque colonne donne son total '
       f'(grilles 4 {X} 4, 5 {X} 4, 5 {X} 5)',
       ['6'], 2, 240, 'entiers', None, ['4 x 4', '5 x 4', '5 x 5'], NOEUD_ENTIERS, None)

modele('03-rayer-decimaux-petite.json', 'Grille à rayer : des décimaux (petite grille)',
       f'Rayer des décimaux de 0,1 à 5 pour que chaque ligne et chaque colonne donne son total '
       f'(grilles 3 {X} 3, 4 {X} 3)',
       ['6'], 6, 180, 'décimaux', 'décimaux de 0,1 à 5', ['3 x 3', '4 x 3'], NOEUD_DECIMAUX,
       '6-114')

modele('04-rayer-decimaux-grande.json', 'Grille à rayer : des décimaux (grande grille)',
       f'Rayer des décimaux de 0,1 à 9,9 pour que chaque ligne et chaque colonne donne son total '
       f'(grille 4 {X} 4)',
       ['6'], 7, 300, 'décimaux', 'décimaux de 0,1 à 9,9', ['4 x 4'], NOEUD_DECIMAUX, '6-114')

modele('05-rayer-relatifs-petite.json', 'Grille à rayer : des relatifs (petite grille)',
       f'Rayer des relatifs de −5 à 5 pour que chaque ligne et chaque colonne donne son total '
       f'(grilles 3 {X} 3, 4 {X} 3)',
       ['5'], 3, 180, 'relatifs', 'relatifs de -5 à 5', ['3 x 3', '4 x 3'], NOEUD_RELATIFS,
       '5-019')

modele('06-rayer-relatifs-grande.json', 'Grille à rayer : des relatifs (grande grille)',
       f'Rayer des relatifs de −9 à 9 pour que chaque ligne et chaque colonne donne son total '
       f'(grilles 4 {X} 4, 5 {X} 5)',
       ['5'], 4, 300, 'relatifs', 'relatifs de -9 à 9', ['4 x 4', '5 x 5'], NOEUD_RELATIFS,
       '5-019')
