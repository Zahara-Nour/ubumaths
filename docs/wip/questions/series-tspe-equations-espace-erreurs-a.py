"""Erreurs prévues de 10 modèles publiés repris dans les séries des Équations de l'espace (Tle spé), lot a.

Même démarche que le lot du Produit scalaire (docs/wip/questions/series-tspe-produit-scalaire-erreurs.py) :
de vraies erreurs d'élèves par case d'écriture sans erreur, moins là où une erreur égalerait la bonne réponse
(ou un vecteur colinéaire, ou une équation équivalente) sur un tirage — vérifié sur tous les tirages — et une
spec `incorrect` par erreur. Rien d'autre ne change.

Lit l'instantané de prod scripts/questions/tspe-series-equations-espace-publies/<id8>.json, écrit
scripts/questions/tspe-series-equations-espace-erreurs/<id8>.json. Les messages attendus sont recopiés tels que
le juge les réécrit.

Une entrée : E(id8, variation, variables de la spec, réponses justes sous ces variables,
{case: [(réponse du modèle, réponse sous ces variables, message, libellé[, rendu]), …]}).

Cases laissées sans erreur (raison) :
- 33be404b v1 (vecteur directeur lu) : le point (x0 ; y0 ; z0) pris pour vecteur est colinéaire au vecteur
  directeur (ou nul) sur certains tirages ; « point en t = 1 » de même.
- 33be404b v2 cases x et y : u1 ou u2 peut être nul, et x0 ou y0 aussi ; « signe de t », « t oublié »,
  « t ajouté », « constante oubliée » égalent alors la bonne réponse (t ajouté : k = u1 = 2).
- 33be404b v4 case m : u2 peut être nul ; toute erreur sur le paramètre t donne alors y0, la bonne réponse.
- 35697e01 v1, v2 (coordonnée manquante d'un point du plan) : M peut être l'origine (d = 0, réponse 0) ; toute
  erreur de calcul (signe, division oubliée, d oublié) donne aussi 0.
- 646b4cd3 v4 cases x, y et r : x_Ω ou y_Ω peut être nul (signe, division par −2 oubliée égalent 0) ; r peut
  valoir 1 (r² = r), et r² − (x_Ω² + y_Ω² + z_Ω²), √(x_Ω² + y_Ω² + z_Ω² + d) tombent juste sur d'autres tirages.
- d6eebe08 v1 (coordonnées de ΩA) : chaque coordonnée de Ω ou de ΩA peut être nulle ; AΩ, A, A + Ω égalent
  alors la bonne réponse sur la case.
Équations (d192da3e v4, v6 ; 646b4cd3) : « d oublié » et « signe de d » donnent une équation équivalente
quand d = 0, « r au lieu de r² » quand r = 1, « signes du centre » (v3) quand Ω est l'origine : écartées.

Usage : python3 docs/wip/questions/series-tspe-equations-espace-erreurs-a.py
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

# 0dacdcc5 — démontrer l'équation cartésienne d'un plan (v2 : calcul de d)
E('0dacdcc5', 1, {'a': 2, 'b': 3, 'c': 4, 'xa': 1, 'ya': 2, 'za': 3}, ['-20'], {0: [
    ('{{eval:a*xa+b*ya+c*za}}', '20', 'Attention au signe : en développant $a(x-x_A)$, la constante est $-a\\,x_A$.',
     'Signe de d', 'Attention au signe : en développant $a \\left( x - x_A \\right)$, la constante est '
     '$-a\\,x_A$.'),
    ('{{eval:-(a*xa+b*ya)}}', '-8', 'Les trois parenthèses se développent : le terme en $z$ apporte aussi une '
     'constante.', 'Terme en z oublié'),
    ('{{eval:-(xa+ya+za)}}', '-6', 'En développant, chaque coordonnée de $A$ est multipliée par le coefficient '
     'placé devant la parenthèse.', 'Coefficients oubliés')]})

# 33be404b — lire une représentation paramétrique (v1 et cases x, y de v2, m de v4 : cf. en-tête)
M_SIGNE_T = 'Remplace $t$ par sa valeur dans l\'expression de $z$, en gardant les signes.'
E('33be404b', 1, {'x0': 1, 'y0': -2, 'z0': 0, 'u1': 3, 'u2': 0, 'u3': -1, 'k': 2}, ['7', '-2', '-2'], {2: [
    ('{{eval:z0-k*u3}}', '2', M_SIGNE_T, 'Signe')]})
E('33be404b', 2, {'x0': 1, 'y0': -2, 'z0': 0, 'u1': 3, 'u2': 0, 'u3': -1, 'k': 2}, ['2'], {0: [
    ('{{eval:-k}}', '-2', 'Vérifie en remplaçant $t$ par ta valeur : tu dois retrouver les coordonnées de $M$. '
     'Attention au signe.', 'Signe de t')]})
E('33be404b', 3, {'x0': 1, 'y0': -2, 'z0': 0, 'u1': 3, 'u2': 1, 'u3': -1, 'k': 2}, ['0', '-2'], {1: [
    ('{{eval:z0-k*u3}}', '2', 'Trouve d\'abord $t$ avec l\'abscisse de $M$, en faisant attention au signe, puis '
     'remplace-le dans l\'expression de $z$.', 'Signe de t')]})

# 86efd357 — reconnaître un plan par son équation (v3 : d)
E('86efd357', 2, {'a': 2, 'b': -1, 'p': 1, 'q': 2, 's': 3}, ['-3'], {0: [
    ('{{eval:-a*p-b*q+s}}', '3', 'En passant $z$ et la constante du membre de droite à gauche, leurs signes '
     'changent.', 'Signe de la constante'),
    ('{{eval:-a*p-b*q}}', '0', 'La constante du membre de droite passe aussi à gauche : elle compte dans $d$.',
     'Constante oubliée')]})

# 91c7b083 — vecteur normal lu sur une équation
M_DU_PLAN = 'Ce vecteur est parallèle au plan : un vecteur normal se lit sur les coefficients de $x$, $y$ et $z$.'
E('91c7b083', 0, {'a': 2, 'b': -1, 'c': 3, 'd': -5}, ['(2;-1;3)'], {0: [
    ('({{b}};{{eval:-a}};0)', '(-1;-2;0)', M_DU_PLAN, 'Vecteur du plan')]})
E('91c7b083', 1, {'a': 3, 'c': -1, 'd': 2}, ['(3;0;-1)'], {0: [
    ('({{a}};{{c}};{{d}})', '(3;-1;2)', 'Il n\'y a pas de terme en $y$ : son coefficient est $0$. La constante '
     'n\'est pas une coordonnée du vecteur normal.', 'Coefficient de y oublié'),
    ('({{c}};0;{{eval:-a}})', '(-1;0;-3)', M_DU_PLAN, 'Vecteur du plan')]})
E('91c7b083', 2, {'a': 2, 'b': -1, 'c': 3, 'd': 4}, ['(2;-1;-3)'], {0: [
    ('({{a}};{{b}};{{c}})', '(2;-1;3)', 'Écris d\'abord l\'équation sous la forme $ax+by+cz+d=0$ : le terme en $z$ '
     'change de signe en passant à gauche.', 'Terme en z non passé à gauche',
     'Écris d\'abord l\'équation sous la forme $a x + b y + c z + d = 0$ : le terme en $z$ change de signe en '
     'passant à gauche.'),
    ('({{b}};{{eval:-a}};0)', '(-1;-2;0)', M_DU_PLAN, 'Vecteur du plan')]})

# d192da3e — équation cartésienne d'un plan
M_Z_D = 'Remplace les trois coordonnées de $A$ dans l\'équation : le terme en $z$ compte aussi.'
E('d192da3e', 0, {'a': 2, 'b': -1, 'c': 3, 'ax': 1, 'ay': 4, 'az': -2}, ['8'], {0: [
    ('{{eval:-(a*ax+b*ay)}}', '2', M_Z_D, 'z oublié')]})
E('d192da3e', 1, {'ax': 1, 'ay': 0, 'az': -1, 'w1': 1, 'w2': -1, 'w3': 2}, ['-10'], {0: [
    ('{{eval:-(n1*ax+n2*ay+n3*az)}}', '2', 'Le plan médiateur passe par le milieu de $\\left[ AB \\right]$, pas '
     'par $A$.', 'A au lieu du milieu'),
    ('{{eval:-(n1*bx+n2*by+n3*bz)}}', '-22', 'Le plan médiateur passe par le milieu de $\\left[ AB \\right]$, pas '
     'par $B$.', 'B au lieu du milieu')]})
E('d192da3e', 2, {'a': 2, 'b': -1, 'c': 3, 'ax': 1, 'ay': 4, 'az': -2, 'q': 5}, ['8'], {0: [
    ('{{q}}', '5', 'Deux plans parallèles ont les mêmes coefficients, pas forcément la même constante : le plan '
     'cherché passe par $A$.', 'Constante de Q recopiée'),
    ('{{eval:-(a*ax+b*ay)}}', '2', M_Z_D, 'z oublié')]})
E('d192da3e', 3, {'a': 2, 'b': -1, 'c': 3, 'ax': 1, 'ay': 4, 'az': -2}, ['2x-y+3z+8=0'], {0: [
    ('{{a}}x+({{b}})y+({{c}})z+({{eval:-(a*ax+b*ay)}})=0', '2x-y+3z+2=0', 'Le plan passe par $A$ : remplace ses '
     'trois coordonnées pour trouver la constante, le terme en $z$ compris.', 'z oublié dans d')]})
E('d192da3e', 5, {'a': 2, 'b': 1, 'c': 3, 'x0': 1, 'y0': 2, 'z0': -1}, ['2x+y+3z-1=0'], {0: [
    ('{{a}}x+({{b}})y+({{c}})z+({{eval:-(a*x0+b*y0)}})=0', '2x+y+3z-4=0', 'Le plan contient le point de $d$ de '
     'paramètre $0$ : ses trois coordonnées donnent la constante, la cote comprise.', 'Cote oubliée dans d'),
    ('{{b}}x+({{na}})y+({{eval:-(b*x0+na*y0)}})=0', 'x-2y+3=0', 'Le vecteur directeur de $d$ est parallèle au '
     'plan, il n\'est pas normal : utilise $\\vec{n}$.', 'Vecteur directeur pris pour normal')]})

# 2b240d8c — vecteur normal à un plan, vecteur directeur d'une intersection
M_DANS = ' est dans le plan : un vecteur normal est orthogonal à $\\overrightarrow{AB}$ et à $\\overrightarrow{AC}$.'
E('2b240d8c', 0, {'ax': 0, 'ay': 0, 'az': 0, 'p1': 1, 'p2': 2, 'p3': 0, 'q1': 0, 'q2': 1, 'q3': -1}, ['(-2;1;1)'],
  {0: [('({{p1}};{{p2}};{{p3}})', '(1;2;0)', '$\\overrightarrow{AB}$' + M_DANS, 'AB donné'),
       ('({{q1}};{{q2}};{{q3}})', '(0;1;-1)', '$\\overrightarrow{AC}$' + M_DANS, 'AC donné')]})
M_INTER = ' : la droite d\'intersection est dans les deux plans, son vecteur directeur est orthogonal aux deux ' \
    'vecteurs normaux.'
E('2b240d8c', 1, {'a1': 1, 'a2': 1, 'a3': 0, 'b1': 0, 'b2': 1, 'b3': 1, 'd': 1, 'q': -2}, ['(1;-1;1)'], {0: [
    ('({{a1}};{{a2}};{{a3}})', '(1;1;0)', 'Ce vecteur est normal à $\\mathcal{P}$' + M_INTER, 'Normal à P'),
    ('({{b1}};{{b2}};{{b3}})', '(0;1;1)', 'Ce vecteur est normal à $\\mathcal{Q}$' + M_INTER, 'Normal à Q')]})

# 646b4cd3 — sphère (v4 : cases x, y et r sans erreur, cf. en-tête)
M_SIGNES_C = 'Regarde les signes dans les parenthèses : le centre $\\Omega$ donne $(x-x_\\Omega)^2$.'
M_SIGNES_C_RENDU = 'Regarde les signes dans les parenthèses : le centre $\\Omega$ donne ' \
    '$\\left( x - x_\\Omega \\right)^2$.'
for vi in (0, 1):
    E('646b4cd3', vi, {'a': 1, 'b': -2, 'c': 3, 'r': 4}, ['(x-1)^2+(y+2)^2+(z-3)^2=16'], {0: [
        ('(x+({{a}}))^2+(y+({{b}}))^2+(z+({{c}}))^2={{r2}}', '(x+1)^2+(y-2)^2+(z+3)^2=16', M_SIGNES_C,
         'Signes du centre', M_SIGNES_C_RENDU)]})
E('646b4cd3', 2, {'a': 1, 'b': -2, 'c': 0, 'ax': 2, 'ay': 0, 'az': 1}, ['(x-1)^2+(y+2)^2+z^2=6'], {0: [
    ('(x-({{ax}}))^2+(y-({{ay}}))^2+(z-({{az}}))^2={{r2}}', '(x-2)^2+y^2+(z-1)^2=6', 'C\'est $\\Omega$ le '
     'centre : $A$ est un point de la sphère, il sert à calculer le rayon.', 'Centre et point échangés')]})
E('646b4cd3', 3, {'a': 1, 'b': -2, 'c': 3, 'r': 4}, ['1', '-2', '3', '4'], {2: [
    ('{{eval:2*c}}', '6', 'Le coefficient de $z$ vaut $-2 z_\\Omega$ : n\'oublie pas de diviser par $-2$.',
     'Division par 2 oubliée'),
    ('{{eval:-c}}', '-3', 'Le coefficient de $z$ vaut $-2 z_\\Omega$ : attention au signe en divisant par $-2$.',
     'Signe'),
    ('{{pc}}', '-6', 'Le coefficient de $z$ n\'est pas la cote du centre : il vaut $-2 z_\\Omega$.',
     'Coefficient recopié')]})

# bf13ac32 — point d'une sphère
E('bf13ac32', 0, {'a': 1, 'b': -2, 'c': 0, 'k': 2, 'p': 2, 'q': -1}, ['2'], {0: [
    ('{{eval:c-k}}', '-2', 'L\'équation en $t$ a deux solutions : garde celle qui vérifie la condition de '
     'l\'énoncé.', 'Autre solution')]})

# d6eebe08 — plan tangent (v1 : sans erreur, cf. en-tête)
E('d6eebe08', 1, {'a': 1, 'b': -1, 'c': 2, 'r2': 9, 'v1': 2, 'v2': 1, 'v3': -2, 'xa': 3, 'ya': 0, 'za': 0}, ['-6'],
  {0: [('{{eval:-(v1*a+v2*b+v3*c)}}', '3', 'Le plan tangent passe par $A$, pas par le centre $\\Omega$ : ce sont '
        'les coordonnées de $A$ qui vérifient l\'équation.', 'Ω au lieu de A')]})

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
