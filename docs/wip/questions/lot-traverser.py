"""Écrit les 6 modèles de grilles à traverser (chantier peages, PR 2).

Usage : python3 docs/wip/questions/lot-traverser.py scripts/questions/traverser-modeles
puis   pnpm tsx scripts/questions/labyrinthe-chemins.ts --dir scripts/questions/traverser-modeles --ecrire

Décisions de David le 2026-12-26 (journal docs/wip/peages-progress.md § PR 2) : une petite et une
grande grille en 5e, 4e et 2de ; carrés dans la grande de 2de seulement ; textes validés.
Le bloc tire la grille (graine posée par le générateur) ; une spec tourne à graine fixe :
`A_CALCULER` est remplacé par le bon chemin. L'`id` d'un modèle déjà créé est gardé.
"""
import json
import os
import sys

DOSSIER = sys.argv[1]
os.makedirs(DOSSIER, exist_ok=True)

CONSIGNE = ('Trouve le chemin qui donne la valeur demandée à la sortie. Pars de la case en haut à '
            'gauche, passe d’une case à sa voisine et sors par la case en bas à droite. Chaque '
            'case sert une fois au plus.')
CONTROLES = ('Une case « passe si » ne change pas le nombre : elle le laisse passer ou le bloque.')

SORTIE = ('Pars aussi de la sortie : quel nombre doit arriver dans la dernière case pour donner '
          'la valeur demandée ?')
INDICES = {
    None: SORTIE,
    'comparaison': SORTIE + ' Avant d’entrer dans une case « passe si », calcule ton nombre et '
                            'vérifie qu’il passe.',
    'distance': '$|x - 2| < 5$ se lit « $x$ est à moins de $5$ de $2$ » : $x$ est strictement '
                'entre $-3$ et $7$. Pour $|x + 3| < 5$ : $x + 3 = x - (-3)$, donc $x$ est à '
                'moins de $5$ de $-3$. Avant d’entrer dans une case « passe si », vérifie que ton nombre passe.',
}

METHODE = ('**La méthode.** On calcule le nombre après chaque case, et on remonte depuis la sortie '
           'pour écarter des chemins.')
EXEMPLE = ('**Un exemple.** La sortie demande $-4$ et la dernière case est « $+\\,5$ » : il faut y '
           'arriver avec $-9$, car $-9 + 5 = -4$.')
CORRIGES = {
    None: [METHODE, EXEMPLE],
    'comparaison': [
        METHODE, EXEMPLE,
        '**Les contrôles.** Dans la case « passe si $> -4$ », $-3$ passe, car $-3 > -4$ ; $-6$ est '
        'bloqué, car $-6 < -4$.',
    ],
    'distance': [
        METHODE, EXEMPLE,
        '**Les contrôles.** Dans la case « passe si $|x - 2| < 5$ », $4$ passe, car il est à $2$ de '
        '$2$ ; $8$ est bloqué, car il est à $6$ de $2$.',
        '**Avec un plus.** $x + 3 = x - (-3)$, donc $|x + 3| < 5$ se lit « $x$ est à moins de $5$ '
        'de $-3$ » : $x$ est strictement entre $-8$ et $2$.',
    ],
}


def variation(grille, operations, controle):
    lignes = [f'grille: {grille}', f'opérations: {operations}']
    if controle:
        lignes.append(f'contrôles: {controle}')
    lignes.append('traverser: oui')
    consigne = CONSIGNE + (' ' + CONTROLES if controle else '')
    return {
        'statement': consigne + '\n\n```traverser\n' + '\n'.join(lignes) + '\n```',
        'variables': [],
        'conditions': [],
        'correction': {'steps': CORRIGES[controle]},
        'hint': INDICES[controle],
    }


def specs(grilles):
    out = []
    for i, g in enumerate(grilles):
        for texte, status, marque in (
                ('le bon chemin', 'correct', 'A_CALCULER'),
                ('le chemin s’arrête avant la sortie', 'incorrect', 'A_CALCULER:sans-fin'),
                ('le chemin ne part pas de l’entrée', 'incorrect', 'A_CALCULER:sans-debut')):
            out.append({'description': f'Grille {g} : {texte}', 'variationIndex': i,
                        'variables': {}, 'expected': {'status': status}, 'answers': [marque]})
    return out


def modele(fichier, titre, description, grade, level, delay, operations, controle, grilles, noeud,
           point):
    m = {
        'title': titre,
        'description': f'{description} (grilles {", ".join(g.replace("x", "×") for g in grilles)})',
        'grades': [grade],
        'level': level,
        'delay': delay,
        'status': 'draft',
        'variations': [variation(g, operations, controle) for g in grilles],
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


PETITE = ['3 x 3', '4 x 3']
GRANDE = ['4 x 3', '4 x 4']
SOMMES = 'Nombres et calculs > Relatifs : calculs > sommes algébriques'
CALCULS = 'Nombres et calculs > Relatifs : calculs'
DISTANCES = 'Fonctions > Fonction valeur absolue > équations et inéquations'
QUOI = 'Trouver le chemin qui donne la valeur demandée'

modele('01-traverser-sommes-petite.json',
       'Grille à traverser : additions et soustractions de relatifs (petite grille)',
       f'{QUOI} avec des additions et des soustractions de relatifs',
       '5', 5, 180, '+, −', None, PETITE, SOMMES, '5-023')
modele('02-traverser-sommes-grande.json',
       'Grille à traverser : additions, soustractions et comparaisons (grande grille)',
       f'{QUOI} avec des additions, des soustractions et des comparaisons de relatifs',
       '5', 6, 300, '+, −', 'comparaison', GRANDE, SOMMES, '5-023')
modele('03-traverser-produits-petite.json',
       'Grille à traverser : enchaîner des opérations avec des relatifs (petite grille)',
       f'{QUOI} avec des additions, des soustractions et des multiplications de relatifs',
       '4', 5, 180, '+, −, ×', None, PETITE, CALCULS, '4-003')
modele('04-traverser-produits-grande.json',
       'Grille à traverser : enchaîner des opérations et comparer (grande grille)',
       f'{QUOI} avec des opérations et des comparaisons de relatifs',
       '4', 6, 300, '+, −, ×', 'comparaison', GRANDE, CALCULS, '4-003')
modele('05-traverser-distances-petite.json',
       'Grille à traverser : la valeur absolue comme distance (petite grille)',
       f'{QUOI} en passant des contrôles comme |x − 2| < 5',
       '2', 3, 180, '+, −, ×', 'distance', PETITE, DISTANCES, '2-246')
modele('06-traverser-distances-grande.json',
       'Grille à traverser : la valeur absolue comme distance, avec des carrés (grande grille)',
       f'{QUOI} avec des carrés et des contrôles comme |x − 2| < 5',
       '2', 4, 300, '+, −, ×, carré', 'distance', GRANDE, DISTANCES, '2-246')
