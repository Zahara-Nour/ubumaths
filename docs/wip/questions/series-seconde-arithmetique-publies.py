"""Ajoute les erreurs prévues (et leurs specs) aux 8 modèles publiés repris dans les séries du
chantier series-seconde-arithmetique, exportés dans scripts/questions/2-series-arithmetique-publies/.

Phase 0 validée par David le 2026-12-13 : docs/wip/series-seconde-arithmetique-progress.md,
section « Lot des modèles : phase 0 », « Publiés à compléter ». Seules les cases d'écriture en
reçoivent (ni choix, ni étapes à ranger). Le juge compare la valeur : une écriture de même valeur
(fraction simplifiée à moitié) n'est pas une erreur prévue.

Idempotent : relancé, il réécrit les mêmes erreurs et remplace ses propres specs (description
préfixée « Erreur prévue : »).

Usage : python3 docs/wip/questions/series-seconde-arithmetique-publies.py scripts/questions/2-series-arithmetique-publies
"""
import json
import os
import sys

DOSSIER = sys.argv[1]
PREFIXE = 'Erreur prévue : '


def e(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def s(vi, variables, answer, message, desc):
    return {'description': PREFIXE + desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()}, 'answers': [answer],
            'expected': {'status': 'incorrect', 'expectedErrorMessage': message}}


# id8 → [(variation, case, [erreurs], [specs])]
LOT = {}

# --- 83082954 : somme de deux multiples de a ---------------------------------------------------
LOT['83082954'] = [
    (0, 0, [e('{{eval:a}}k', 'Tu as repris l\'entier $k$ de $x$ : rien ne dit que $x$ et $y$ sont'
              ' égaux, il faut un autre entier, $m$.', 'Même entier k que pour x'),
            e('m', 'Il manque le facteur ${{eval:a}}$ : $y$ est un multiple de ${{eval:a}}$.',
              'Facteur a oublié'),
            e('m+{{eval:a}}', 'Un multiple de ${{eval:a}}$ s\'obtient en multipliant par'
              ' ${{eval:a}}$, pas en ajoutant.', 'Addition au lieu d\'un produit')],
     [s(0, {'a': 3}, '3k', 'Tu as repris l\'entier $k$ de $x$ : rien ne dit que $x$ et $y$ sont'
        ' égaux, il faut un autre entier, $m$.', '3k'),
      s(0, {'a': 3}, 'm', 'Il manque le facteur $3$ : $y$ est un multiple de $3$.', 'm'),
      s(0, {'a': 3}, 'm+3', 'Un multiple de $3$ s\'obtient en multipliant par $3$, pas en'
        ' ajoutant.', 'm + 3')]),
    (1, 0, [e('km', 'Tu as multiplié $k$ par $m$ : quand on met en facteur une somme, il reste une'
              ' somme dans la parenthèse.', 'Produit au lieu d\'une somme'),
            e('{{eval:a}}k+{{eval:a}}m', 'Tu as recopié l\'expression : mettre ${{eval:a}}$ en'
              ' facteur, c\'est diviser chaque terme par ${{eval:a}}$.', 'Rien mis en facteur'),
            e('k+{{eval:a}}m', 'Tu n\'as divisé que le premier terme par ${{eval:a}}$ : il faut'
              ' diviser les deux.', 'Un seul terme divisé')],
     [s(1, {'a': 3}, 'km', 'Tu as multiplié $k$ par $m$ : quand on met en facteur une somme, il'
        ' reste une somme dans la parenthèse.', 'km'),
      s(1, {'a': 3}, '3k+3m', 'Tu as recopié l\'expression : mettre $3$ en facteur, c\'est diviser'
        ' chaque terme par $3$.', '3k + 3m'),
      s(1, {'a': 3}, 'k+3m', 'Tu n\'as divisé que le premier terme par $3$ : il faut diviser les'
        ' deux.', 'k + 3m')]),
]

# --- ae8fc470 : carré d'un impair --------------------------------------------------------------
M_AE_2K = 'Le double produit $2 a b$ vaut $2\\times 2k\\times 1$ : tu as oublié un facteur $2$.'
M_AE_4 = 'Tu as oublié la lettre : le double produit $2\\times 2k\\times 1$ contient $k$.'
M_AE_K = 'Le double produit est $2\\times a\\times b$, avec $a = 2 k$ et $b = 1$.'
M_AE_PAS = 'Tu n\'as pas divisé par $2$ : il faut le nombre qui, multiplié par $2$, donne $4 k^2 + 4 k$.'
M_AE_UN = 'Tu n\'as divisé que le premier terme par $2$ : il faut diviser $4 k^2$ et $4 k$.'
M_AE_4D = 'Tu as divisé par $4$ : on met $2$ en facteur, pas $4$.'
LOT['ae8fc470'] = [
    (0, 0, [e('2k', M_AE_2K, 'Facteur 2 du double produit oublié'),
            e('4', M_AE_4, 'Lettre k oubliée'),
            e('k', M_AE_K, 'Double produit oublié')],
     [s(0, {}, '2k', M_AE_2K, '2k'), s(0, {}, '4', M_AE_4, '4'), s(0, {}, 'k', M_AE_K, 'k')]),
    (1, 0, [e('4k^2+4k', M_AE_PAS, 'Pas divisé par 2'),
            e('2k^2+4k', M_AE_UN, 'Un seul terme divisé'),
            e('k^2+k', M_AE_4D, 'Divisé par 4')],
     [s(1, {}, '4k^2+4k', M_AE_PAS, '4k² + 4k'), s(1, {}, '2k^2+4k', M_AE_UN, '2k² + 4k'),
      s(1, {}, 'k^2+k', M_AE_4D, 'k² + k')]),
]

# --- 76ada660 : est_multiple sans % (valeur de m en sortie) ------------------------------------
V76 = {'d': 7, 'o': 1, 'q': 4, 'dm': 6, 's': 3, 'r': 3, 'n': 31, 'mf': 35}
LOT['76ada660'] = [
    (1, 0, [e('{{eval:n}}', '$m$ avance de ${{eval:d}}$ en ${{eval:d}}$ : il ne prend la valeur'
              ' ${{eval:n}}$ que si ${{eval:n}}$ est un multiple de ${{eval:d}}$.',
              'Valeur de a donnée'),
            e('{{eval:mf-d}}', 'Tu t\'es arrêté un tour trop tôt : la boucle tourne tant que'
              ' $m<{{eval:n}}$.', 'Un tour de moins'),
            e('{{eval:q+o}}', 'Tu as donné le nombre de tours de boucle : on demande la valeur de'
              ' $m$.', 'Nombre de tours au lieu de m')],
     [s(1, V76, '31', '$m$ avance de $7$ en $7$ : il ne prend la valeur $31$ que si $31$ est un'
        ' multiple de $7$.', '31'),
      s(1, V76, '28', 'Tu t\'es arrêté un tour trop tôt : la boucle tourne tant que $m < 31$.',
        '28'),
      s(1, V76, '5', 'Tu as donné le nombre de tours de boucle : on demande la valeur de $m$.',
        '5')]),
]

# --- 2806f748 : plus grand multiple de a inférieur ou égal à b ---------------------------------
V28 = {'a': 7, 'b': 50, 'm': 49}
LOT['2806f748'] = [
    (0, 0, [e('{{eval:m+a}}', 'Tu as fait un tour de trop : ${{eval:m+a}}$ dépasse ${{eval:b}}$,'
              ' la boucle s\'arrête avant.', 'Un tour de trop'),
            e('{{eval:b}}', 'La fonction renvoie un multiple de ${{eval:a}}$ : ${{eval:b}}$ n\'en'
              ' est pas un.', 'b renvoyé'),
            e('{{eval:m/a}}', 'Tu as compté les tours de boucle : la fonction renvoie $m$, pas le'
              ' nombre de tours.', 'Nombre de tours au lieu de m')],
     [s(0, V28, '56', 'Tu as fait un tour de trop : $56$ dépasse $50$, la boucle s\'arrête avant.',
        '56'),
      s(0, V28, '50', 'La fonction renvoie un multiple de $7$ : $50$ n\'en est pas un.', '50'),
      s(0, V28, '7', 'Tu as compté les tours de boucle : la fonction renvoie $m$, pas le nombre de'
        ' tours.', '7')]),
]

# --- 5bd3323d : instruction conditionnelle -----------------------------------------------------
V5_0 = {'s': 8, 'x': 5, 'y': 10, 'lt': 1}
# g = 12 : 12 < 12 est faux, donc prix = p2 ; lu « ⩽ » → p1.
V5_1 = {'g': 12, 'p1': 5, 'p2': 8, 'p3': 11, 'm12': 0, 'm18': 1, 'prix': 8}
M_5_BR = ('Compare ${{x}}$ et ${{s}}$ : tu as suivi la mauvaise branche ; le bloc `else` ne'
          ' s\'exécute que si la condition est fausse.')
LOT['5bd3323d'] = [
    (0, 0, [e('{{eval:(1-(lt))*2*(x)+(lt)*((x)-(s))}}', M_5_BR, 'Mauvaise branche suivie')],
     [s(0, V5_0, '-3', 'Compare $5$ et $8$ : tu as suivi la mauvaise branche ; le bloc `else` ne'
        ' s\'exécute que si la condition est fausse.', '−3')]),
    (1, 0, [e('{{eval:min(max(13-(g),0),1)*(p1)+(min(max(19-(g),0),1)-min(max(13-(g),0),1))*(p2)'
              '+(1-min(max(19-(g),0),1))*(p3)}}',
              '« $<$ » est strict : avec ${{g}}$ ans, la condition `age < {{g}}`'
              ' n\'est pas vraie.', 'Inférieur strict lu « inférieur ou égal »'),
            e('{{p3}}', 'Le bloc `else` ne s\'exécute que si aucune condition n\'est vraie : teste'
              ' d\'abord `age < 12`, puis `age < 18`.', 'Bloc else pris'),
],
     [s(1, V5_1, '5', '« $<$ » est strict : avec $12$ ans, la condition `age < 12` n\'est pas vraie.',
        '5 (< lu ⩽)'),
      s(1, V5_1, '11', 'Le bloc `else` ne s\'exécute que si aucune condition n\'est vraie : teste'
        ' d\'abord `age < 12`, puis `age < 18`.', '11 (else)')]),
]

# --- 53c55b4a : problèmes ----------------------------------------------------------------------
LOT['53c55b4a'] = [
    (0, 0, [e('{{eval:n+1}}', 'C\'est l\'entier du milieu : la somme divisée par $3$ donne le'
              ' nombre du milieu, le plus petit est juste avant.', 'Entier du milieu'),
            e('{{eval:n+2}}', 'C\'est le plus grand des trois : on demande le plus petit.',
              'Plus grand des trois')],
     [s(0, {'n': 41}, '42', 'C\'est l\'entier du milieu : la somme divisée par $3$ donne le nombre'
        ' du milieu, le plus petit est juste avant.', '42'),
      s(0, {'n': 41}, '43', 'C\'est le plus grand des trois : on demande le plus petit.', '43')]),
    (1, 0, [e('{{eval:2*(k)}}', 'C\'est le plus petit des deux : on demande le plus grand.',
              'Plus petit des deux'),
            e('{{eval:2*(k)+1}}', '${{eval:2*(k)+1}}$ est impair : deux pairs consécutifs sont'
              ' écartés de $2$.', 'Moitié de la somme (impaire)')],
     [s(1, {'k': 17}, '34', 'C\'est le plus petit des deux : on demande le plus grand.', '34'),
      s(1, {'k': 17}, '35', '$35$ est impair : deux pairs consécutifs sont écartés de $2$.',
        '35')]),
    (2, 0, [e('{{eval:6*(k)-2}}', '${{eval:6*(k)-2}}$ est pair, mais pas un multiple de $3$ : Tom'
              ' n\'arriverait pas exactement en haut.', 'Multiple de 2 seulement'),
            e('{{eval:6*(k)-3}}', '${{eval:6*(k)-3}}$ est un multiple de $3$, mais il est impair :'
              ' Léa n\'arriverait pas exactement en haut.', 'Multiple de 3 seulement')],
     [s(2, {'k': 5}, '28', '$28$ est pair, mais pas un multiple de $3$ : Tom n\'arriverait pas'
        ' exactement en haut.', '28'),
      s(2, {'k': 5}, '27', '$27$ est un multiple de $3$, mais il est impair : Léa n\'arriverait'
        ' pas exactement en haut.', '27')]),
]

# --- b0c57a57 : fraction irréductible (une simplification partielle a la même valeur) -----------
M_B0 = 'Tu as renversé la fraction : le numérateur reste au numérateur.'
LOT['b0c57a57'] = [
    (0, 0, [e('\\frac{ {{q}} }{ {{p}} }', M_B0, 'Fraction renversée')],
     [s(0, {'u': 1, 'v': 1, 'p': 5, 'q': 7}, '\\frac{7}{5}', M_B0, '7/5')]),
    (1, 0, [e('\\frac{ {{q}} }{ {{p}} }', M_B0, 'Fraction renversée')],
     [s(1, {'p': 2, 'q': 3, 'r': 11, 's': 13}, '\\frac{3}{2}', M_B0, '3/2')]),
]

# --- 6cd78094 : disjonction des cas ------------------------------------------------------------
M_6_PAS = 'Tu n\'as pas mis $2$ en facteur dans $2 k + 2$.'
M_6_UN = 'Divise tout $2 k + 2$ par $2$, le terme $2$ compris.'
LOT['6cd78094'] = [
    (1, 0, [e('(2k+1)(2k+2)', M_6_PAS, 'Pas mis 2 en facteur'),
            e('(2k+1)(k+2)', M_6_UN, 'Un seul terme divisé par 2')],
     [s(1, {'c': 3}, '(2k+1)(2k+2)', M_6_PAS, '(2k + 1)(2k + 2)'),
      s(1, {'c': 3}, '(2k+1)(k+2)', M_6_UN, '(2k + 1)(k + 2)')]),
]


def fichier(id8):
    for nom in os.listdir(DOSSIER):
        if nom.startswith(id8) and nom.endswith('.json'):
            return os.path.join(DOSSIER, nom)
    raise SystemExit('introuvable : ' + id8)


for id8, cases in LOT.items():
    chemin = fichier(id8)
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    # Specs déjà écrites par ce script : remplacées ; specs « incorrect » sans message que
    # touche une erreur prévue : retirées (elles sont remplacées par la spec du message).
    nouvelles = [sp for c in cases for sp in c[3]]
    couverts = {(sp['variationIndex'], sp['answers'][0]) for sp in nouvelles}
    specs = [sp for sp in m.get('testSpecs', [])
             if not sp['description'].startswith(PREFIXE)
             and not (sp['expected']['status'] == 'incorrect'
                     and (sp['variationIndex'], sp['answers'][0]) in couverts)]
    for vi, ci, erreurs, _ in cases:
        m['variations'][vi]['blanks'][ci]['expectedErrors'] = erreurs
    m['testSpecs'] = specs + nouvelles
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(id8, sum(len(c[2]) for c in cases), 'erreurs prévues')
