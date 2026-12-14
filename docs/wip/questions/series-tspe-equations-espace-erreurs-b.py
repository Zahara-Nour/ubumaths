"""Erreurs prévues de 10 modèles publiés repris dans les séries des Équations dans l'espace (Tle spé), lot b.

Même démarche que le lot du Produit scalaire (docs/wip/questions/series-tspe-produit-scalaire-erreurs.py) :
une à trois vraies erreurs d'élèves par case d'écriture sans erreur, moins là où une erreur égalerait la bonne
réponse sur un tirage (vérifié sur tous les tirages, ou sur 300 000 tirages au hasard), et une spec `incorrect`
par erreur. Rien d'autre ne change.

Lit l'instantané de prod scripts/questions/tspe-series-equations-espace-publies/<id8>.json, écrit
scripts/questions/tspe-series-equations-espace-erreurs/<id8>.json (le lot a écrit d'autres ids dans le même
dossier). Les messages attendus sont recopiés tels que le juge les réécrit.

Une entrée : E(id8, variation, variables de la spec, réponses justes sous ces variables,
{case: [(réponse du modèle, réponse sous ces variables, message, libellé[, message rendu]), …]}).

Cases laissées sans erreur (raison) :
- 0027cea7 v1 (coordonnées dans une base, trois cases) : a, b ou c peut être nul et u1, v2, w3 peuvent valoir 1 ;
  « terme oublié », « signe », « division oubliée » égalent alors la bonne réponse.
- 0808e518 v1 (cases x, y, z de I), v2 et v3 (toutes les cases) : chaque coordonnée u1, u2, u3 du vecteur
  directeur peut être nulle (x0 aussi) ; toute erreur sur le paramètre (signe, A ou B recopié, t pris pour la
  cote) donne alors la bonne coordonnée. La cote de v3 se lit dans l'équation du plan.
- 95f04c3e v1 (case y) : b peut être nul, et y_H = y_M ; v2 (cases x, y) : recopiées de M, aucune erreur réelle.
- eae25eba v1 (cases y, z) : u2, u3 peuvent être nuls (et w1, w2, w3 aussi) ; « signe », « A donné »,
  « M donné » égalent alors la bonne réponse. « Division par ‖u‖² oubliée » égale la bonne réponse quand
  ‖u‖ = 1 (v1 et v2).
- c22cea08 v1 (vecteur directeur, colinéarité) : (a ; b ; d), les coordonnées de A ou les signes perdus sont
  colinéaires à (a ; b ; c) sur certains tirages.
- 8767110f v3 (centre) : (x_B − x_A)/2 égale x_Ω quand x_A = 0 ; rayon : ‖w‖² égale ‖w‖ quand ‖w‖ = 1.
- b9696ffd v1 (quatre cases) : x0, y0, u1, u2 peuvent être nuls ; « division par 2 oubliée », « signe »,
  « x0 et y0 échangés » égalent alors la bonne réponse.
- 34b03dee v1 (cases x, y du centre) : a, b peuvent être nuls ; ρ² égale ρ quand ρ = 1.

Usage : python3 docs/wip/questions/series-tspe-equations-espace-erreurs-b.py
"""
import copy
import json
import os

SOURCE = 'scripts/questions/tspe-series-equations-espace-publies'
SORTIE = 'scripts/questions/tspe-series-equations-espace-erreurs'

ENTREES = []


def E(id8, vi, variables, justes, cases):
    ENTREES.append((id8, vi, variables, justes, cases))


# ---------------------------------------------------------------------------------------------

# 0808e518 — intersection d'une droite et d'un plan (v1 : paramètre seulement, cf. en-tête)
E('0808e518', 0, {'a': 1, 'b': 2, 'c': -1, 't0': 2, 'u1': 1, 'u2': -1, 'u3': 1, 'x0': 1, 'y0': 0, 'z0': 2},
  ['2', '3', '-2', '4'], {0: [
      ('{{eval:-t0}}', '-2', 'Isole $t$ avec soin : en passant de l\'autre côté du signe égal, le terme constant '
       'change de signe.', 'Signe de t')]})

# 31b49cdf — distance d'un point à un plan
E('31b49cdf', 0, {'a': 1, 'b': 2, 'c': -1, 'k': -2, 'hx': 1, 'hy': 0, 'hz': 2}, ['2\\sqrt{6}'], {0: [
    ('{{eval:abs(k)}}', '2', 'On divise par la norme du vecteur normal, $\\sqrt{a^2+b^2+c^2}$, pas par son carré.',
     'Divisé par la norme au carré'),
    ('{{eval:abs(k)*(a^2+b^2+c^2)}}', '12', 'Divise par la norme du vecteur normal, $\\sqrt{a^2+b^2+c^2}$.',
     'Sans diviser par la norme')]})

# 95f04c3e — projeté orthogonal sur un plan
M_SIGNE_T = 'Vérifie le signe du paramètre $t$ : le point obtenu doit vérifier l\'équation du plan.'
M_DIV_T = 'En remplaçant dans l\'équation du plan, $t$ est multiplié par $a^2+b^2+c^2$ : divise par ce nombre.'
R_DIV_T = 'En remplaçant dans l\'équation du plan, $t$ est multiplié par $a^2 + b^2 + c^2$ : divise par ce nombre.'
E('95f04c3e', 0, {'a': 1, 'b': 2, 'c': -1, 'k': 1, 'hx': 1, 'hy': 0, 'hz': 2}, ['1', '0', '2'], {
    0: [('{{eval:mx+k*a}}', '3', M_SIGNE_T, 'Signe de t'),
        ('{{eval:mx-k*(a^2+b^2+c^2)*a}}', '-4', M_DIV_T, 'Division oubliée',
         R_DIV_T)],
    2: [('{{eval:mz+k*c}}', '0', M_SIGNE_T, 'Signe de t'),
        ('{{eval:mz-k*(a^2+b^2+c^2)*c}}', '7', M_DIV_T, 'Division oubliée',
         R_DIV_T)]})
E('95f04c3e', 1, {'h': 1, 'mx': 2, 'my': -3, 'mz': 4}, ['2', '-3', '1'], {2: [
    ('{{mz}}', '4', 'Le projeté $H$ est dans le plan $\\mathcal{P}$ : sa cote vérifie l\'équation du plan.',
     'Cote de M recopiée'),
    ('{{eval:2*h-mz}}', '-2', 'C\'est le symétrique de $M$ par rapport au plan : le projeté est sur le plan.',
     'Symétrique de M')]})

# eae25eba — projeté orthogonal d'un point sur une droite
E('eae25eba', 0, {'r': 1, 's': 1, 'ax': 1, 'ay': 0, 'az': -1, 'u1': 1, 'u2': 2, 'u3': -1, 'sel': 0},
  ['2', '2', '-2'], {0: [
      ('{{eval:ax-s*u1}}', '0', 'Vérifie le signe du paramètre : $\\overrightarrow{AH}\\cdot\\vec{u}=\\overrightarrow{AM}'
       '\\cdot\\vec{u}$, pas $\\overrightarrow{MA}\\cdot\\vec{u}$.', 'Signe du paramètre'),
      ('{{ax}}', '1', 'Ce sont les coordonnées de $A$ : le projeté $H$ est le point de $d$ tel que '
       '$\\overrightarrow{MH}\\cdot\\vec{u}=0$.', 'A donné')]})
E('eae25eba', 1, {'r': 1, 's': 1, 'ax': 1, 'ay': 0, 'az': -1, 'u1': 1, 'u2': 2, 'u3': -1, 'sel': 0}, ['1'], {0: [
    ('{{eval:-s}}', '-1', 'Vérifie le signe : $\\overrightarrow{MH}\\cdot\\vec{u}=0$ donne $t$ en isolant avec soin.',
     'Signe du paramètre')]})

# 8767110f — lieux géométriques (plan médiateur, sphère de diamètre [AB])
E('8767110f', 1, {'ax': 1, 'ay': 0, 'az': -1, 'w1': 1, 'w2': 2, 'w3': -1}, ['2x+4y-2z-16=0'], {0: [
    ('{{eval:2*w1}}x+({{eval:2*w2}})y+({{eval:2*w3}})z+({{eval:-2*(ax*w1+ay*w2+az*w3)}})=0', '2x+4y-2z-4=0',
     'Le plan médiateur de $\\left[ AB \\right]$ passe par le milieu de $\\left[ AB \\right]$, pas par $A$.',
     'Plan passant par A'),
    ('{{eval:2*w1}}x+({{eval:2*w2}})y+({{eval:2*w3}})z+({{eval:-2*(bx*w1+by*w2+bz*w3)}})=0', '2x+4y-2z-28=0',
     'Le plan médiateur de $\\left[ AB \\right]$ passe par le milieu de $\\left[ AB \\right]$, pas par $B$.',
     'Plan passant par B')]})
E('8767110f', 2, {'ax': 1, 'ay': 0, 'az': -1, 'w1': 1, 'w2': 2, 'w3': -1}, ['2', '2', '-2', '\\sqrt{6}'], {3: [
    ('{{eval:2*sqrt(w1^2+w2^2+w3^2)}}', '2\\sqrt{6}', 'C\'est le diamètre $AB$ : le rayon en est la moitié.',
     'Diamètre')]})

# b9696ffd — intersection de deux plans (v1 : aucune erreur, cf. en-tête)
M_X_OUBLIE = 'Remplace $x$ par sa valeur dans les deux équations avant de résoudre le système en $y$ et $z$.'
M_X_SIGNE = 'En passant le terme en $x$ dans l\'autre membre, il change de signe.'
E('b9696ffd', 2, {'a': 2, 'b': 3, 'x0': 1, 'y0': -2, 'z0': 3}, ['-2', '3'], {
    0: [('{{eval:d1-a*z0}}', '-1', M_X_OUBLIE, 'x oublié'),
        ('{{eval:d1+x0-a*z0}}', '0', M_X_SIGNE, 'Signe de x')],
    1: [('{{eval:(d1+d2)/(a+b)}}', '\\frac{17}{5}', M_X_OUBLIE, 'x oublié'),
        ('{{eval:(d1+d2+2*x0)/(a+b)}}', '\\frac{19}{5}', M_X_SIGNE, 'Signe de x'),
        ('{{eval:(d1+d2-x0)/(a+b)}}', '\\frac{16}{5}', 'En ajoutant les deux équations, le terme en $x$ apparaît '
         'deux fois.', 'x compté une fois')]})

# 15f1bdd0 — intersection d'une sphère et d'une droite
E('15f1bdd0', 0, {'a': 1, 'b': -2, 'c': 3, 'p': 1, 'q': -1, 'r2': 14}, ['6', '4', '-12'], {
    0: [('4', '4', 'Attention au carré de $2t$ : le coefficient $2$ est élevé au carré aussi.', 'Carré de 2t',
         'Attention au carré de $2 t$ : le coefficient $2$ est élevé au carré aussi.')],
    1: [('{{eval:p-q}}', '2', 'Développe les carrés avec l\'identité remarquable : n\'oublie pas le facteur $2$ du '
         'double produit.', 'Double produit')],
    2: [('{{eval:p^2+q^2}}', '2', 'Passe tout dans le membre de gauche : le second membre de l\'équation de '
         '$\\mathcal{S}$ aussi.', 'Second membre oublié'),
        ('{{eval:p^2+q^2+r2}}', '16', 'En passant dans le membre de gauche, le second membre change de signe.',
         'Signe du second membre')]})
M_T_NEG = 'Deux points conviennent : garde celui dont le paramètre $t$ est positif.'
M_T_RAYON = 'Le paramètre $t$ n\'est pas une distance : remplace $x$, $y$ et $z$ dans l\'équation de ' \
    '$\\mathcal{S}$ pour trouver $t$.'
E('15f1bdd0', 1, {'a': 1, 'b': -2, 'c': 1, 'k': 2}, ['3', '2', '5'], {
    0: [('{{eval:a-k}}', '-1', M_T_NEG, 'Point de paramètre négatif'),
        ('{{eval:a+3*k}}', '7', M_T_RAYON, 'Rayon pris pour t')],
    1: [('{{eval:b-2*k}}', '-6', M_T_NEG, 'Point de paramètre négatif'),
        ('{{eval:b+6*k}}', '10', M_T_RAYON, 'Rayon pris pour t')],
    2: [('{{eval:c-2*k}}', '-3', M_T_NEG, 'Point de paramètre négatif'),
        ('{{eval:c+6*k}}', '13', M_T_RAYON, 'Rayon pris pour t')]})

# 34b03dee — intersection d'une sphère et d'un plan
M_R_SPHERE = 'C\'est le rayon de la sphère : le rayon du cercle se trouve par Pythagore dans un triangle ' \
    'rectangle de sommet $\\Omega$.'
M_R_SIGNE = 'Pythagore : le rayon de la sphère est l\'hypoténuse ; vérifie le signe en isolant $\\rho^2$.'
M_R_DIFF = 'Pythagore porte sur les carrés des longueurs : on ne soustrait pas directement les longueurs.'
E('34b03dee', 0, {'a': 1, 'b': -2, 'c': 3, 's': -3, 'rho': 4}, ['1', '-2', '0', '4'], {
    2: [('{{c}}', '3', '$H$ est dans le plan $\\mathcal{P}$ : sa cote est donnée par l\'équation du plan.',
         'Cote du centre de la sphère')],
    3: [('{{eval:sqrt(R2)}}', '5', M_R_SPHERE, 'Rayon de la sphère'),
        ('{{eval:sqrt(R2+s^2)}}', '\\sqrt{34}', M_R_SIGNE, 'Signe'),
        ('{{eval:sqrt(R2)-abs(s)}}', '2', M_R_DIFF, 'Longueurs soustraites')]})
E('34b03dee', 1, {'a': 1, 'b': 0, 'c': -1, 's2': 1, 's3': -1, 'rho': 4, 'delta': 2}, ['2', '4'], {
    0: [('{{eval:3*delta}}', '6', 'Divise par la norme du vecteur normal, $\\sqrt{a^2+b^2+c^2}$.',
         'Sans diviser par la norme'),
        ('{{eval:delta/3}}', '\\frac{2}{3}', 'On divise par la norme du vecteur normal, $\\sqrt{a^2+b^2+c^2}$, '
         'pas par son carré.', 'Divisé par la norme au carré')],
    1: [('{{eval:sqrt(R2)}}', '2\\sqrt{5}', M_R_SPHERE, 'Rayon de la sphère'),
        ('{{eval:sqrt(R2+delta^2)}}', '2\\sqrt{6}', M_R_SIGNE, 'Signe'),
        ('{{eval:sqrt(R2)-delta}}', '2\\sqrt{5}-2', M_R_DIFF, 'Longueurs soustraites')]})

# ---------------------------------------------------------------------------------------------

def main():
    os.makedirs(SORTIE, exist_ok=True)
    par_id = {}
    for e in ENTREES:
        par_id.setdefault(e[0], []).append(e)
    total = 0
    for id8, entrees in sorted(par_id.items()):
        with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
            m = json.load(f)
        source = copy.deepcopy(m)
        for _, vi, variables, justes, cases in entrees:
            blanks = m['variations'][vi]['blanks']
            for ci, erreurs in cases.items():
                if source['variations'][vi]['blanks'][ci].get('expectedErrors'):
                    raise SystemExit(f'{id8} v{vi} case {ci} : erreurs déjà prévues')
                deja = blanks[ci].setdefault('expectedErrors', [])
                for tmpl, conc, msg, label, *rendu in erreurs:
                    if tmpl is not None:
                        deja.append({'answer': tmpl, 'message': msg, 'label': label})
                    answers = list(justes)
                    answers[ci] = conc
                    m['testSpecs'].append({
                        'description': f'v{vi} : erreur prévue « {label} »' + (f' ({variables})' if variables else ''), 'variationIndex': vi,
                        'variables': {k: str(v) for k, v in variables.items()}, 'answers': answers,
                        'expected': {'status': 'incorrect', 'expectedErrorMessage': rendu[0] if rendu else msg}})
                    total += 1
            m['testSpecs'].append({
                'description': f'v{vi} : réponse juste sous les variables des erreurs', 'variationIndex': vi,
                'variables': {k: str(v) for k, v in variables.items()}, 'answers': list(justes),
                'expected': {'status': 'correct'}})
        with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
            json.dump(m, f, ensure_ascii=False, indent=2)
            f.write('\n')
    print(len(par_id), 'modèles,', total, 'erreurs prévues →', SORTIE)


if __name__ == '__main__':
    main()
