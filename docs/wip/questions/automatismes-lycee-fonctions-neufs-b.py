"""Écrit N3 « Signes de m et p lus sur une droite » du chantier automatismes-lycee-fonctions dans
scripts/questions/automatismes-lycee-fonctions-neufs/n3-signes-m-et-p.json (brouillon, jamais publié
par ce script).

Fiche validée par David (docs/archive/wip/automatismes-lycee-fonctions/automatismes-lycee-fonctions-fiches.md, § N3). Modèle de Seconde
(grades ["2"]), niveau 1, `rangement` {noeud: "Fonctions > Fonctions affines > variations et signe",
point: "2-348"}, ni theme, ni domain, ni subdomain, ni id. Réglages fixés dès la création
(couvrir-un-niveau.md § 3 bis) : titre, description, grades, level, delay, status « draft ».

Trois variations, réponse en case choix (quatre propositions, mélangées à l'affichage ; la bonne
réponse est toujours l'indice d'ORIGINE) :
- v1 : une droite SANS graduation, ses signes de m et p parmi quatre ;
- v2 : signes donnés, la droite parmi quatre tracés (sans graduation) ;
- v3 : une droite SANS graduation, son équation parmi quatre (mêmes nombres, signes changés).

Repère « sans graduation » : AUCUNE option du bloc ```courbe ne masque les graduations (clés connues :
x, y, grille, points, asymptotes, aire, tangente, taille, description, placer, tracer, axes, case,
vecteurs, données, solution). Le plus proche, sans inventer d'outil : `grille: 100 ; 100`, un pas
plus grand que la fenêtre (x et y de −6 à 6) ; les seuls multiples du pas sont 0, où passent les axes
(l'origine n'est pas étiquetée) : ni quadrillage, ni nombre. Les axes restent tracés (titres `x` et
`y` pour savoir lequel est lequel). À confirmer à l'écran (`pnpm voir`).

Écarts à la fiche (ÉCART À LA FICHE) :
- ÉCART À LA FICHE (v1, p = 0) : la fiche dit « p = 0 une fois sur cinq » sans dire les propositions ;
  pour p = 0 elles sont : « m (bon signe) et p = 0 » (juste), « m (signe contraire) et p = 0 »,
  « m (bon signe) et p > 0 », « m (bon signe) et p < 0 ».
- ÉCART À LA FICHE (v3) : p = 0 aussi, une fois sur cinq (la fiche cite F07-6 « p = 0 compris »,
  sans l'écrire dans les variations). Propositions : y = mx (juste), y = −mx, y = mx + b, y = mx − b.
- ÉCART À LA FICHE (v2) : p non nul seulement (les quatre tracés couvrent les quatre cas de signes ;
  « p = 0 » n'y a pas de sens à comparer sans graduation).
- Plages (la fiche n'en donne pas) : |m| de 1 à 3 (v1, v2) et 2 à 3 (v3 : « 1x » s'écrirait mal) ;
  |p| de 2 à 4 (assez loin de l'origine pour que le signe se lise sans graduation).
- Pas d'`expectedErrors` : une case choix n'en porte pas (couvrir-un-niveau.md § 5) ; les trois
  mauvaises propositions SONT les erreurs prévues (m pris positif pour une droite qui descend ; signe
  de p lu ailleurs que sur l'axe des ordonnées ; p = 0 oublié), chacune a sa spec `incorrect`.

Aucune variable `e` ni `i`.

Usage : python3 docs/wip/questions/automatismes-lycee-fonctions-neufs-b.py [dossier]
"""
import json
import os
import sys
from itertools import product

DOSSIER = sys.argv[1] if len(sys.argv) > 1 else 'scripts/questions/automatismes-lycee-fonctions-neufs'
PRIMAIRE = '\\textcolor{{{color:primary.0}}}'
GRILLE = '100 ; 100'  # pas plus grand que la fenêtre : aucune graduation, que les axes


def spec(desc, vi, variables_, status, answers):
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables_.items()},
            'expected': {'status': status}, 'answers': answers}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def variation(statement, variables, expected, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': [{'expectedAnswer': expected}], 'correction': {'steps': steps}, 'hint': hint}


def courbe(droite, indent='', taille='moyenne', point=None, nom=True):
    """Bloc ```courbe d'une droite sans graduation ; `droite` = « (m)*x+(p) »."""
    lignes = ['```courbe', 'x: -6 ; 6', 'y: -6 ; 6', 'grille: ' + GRILLE,
              'axes: x = x ; y = y',
              'f(x) = ' + droite + '   bleu' + ('   nom=d' if nom else '')]
    if point:
        lignes.append('points: ' + point)
    lignes += ['taille: ' + taille,
               'description: Droite tracée dans un repère dont les graduations ne sont pas écrites.',
               '```']
    return '\n'.join(indent + ligne for ligne in lignes)


def bloc_choix(items):
    """items : textes, un item peut tenir sur plusieurs lignes (bloc courbe, déjà en retrait de 2)."""
    return '````choix\n' + '\n'.join('- ' + i[2:] if i.startswith('  ') else '- ' + i for i in items) + '\n````'


def ecrire(nom, m):
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
    print(f'{nom} : {len(m["variations"])} variations, {len(m["testSpecs"])} specs')


# =============================================================================================
# Sémantique des propositions (v1 et v3), pour vérifier tous les tirages
# =============================================================================================

def signe(x):
    return (x > 0) - (x < 0)


def propositions(sm, z, sp):
    """Signes (m, p) que dit chaque proposition d'origine 0..3 ; sm, sp valent 0 ou 1."""
    s = 2 * sm - 1
    if z > 0:
        return [(1, 1), (1, -1), (-1, 1), (-1, -1)]
    return [(s, 0), (-s, 0), (s, 1), (s, -1)]


def bonne(sm, z, sp):
    """Indice d'origine attendu : la formule écrite dans `expectedAnswer`."""
    return min(z, 1) * (2 * (1 - sm) + (1 - sp))


def verifier_signes():
    n = 0
    for sm, z, sp, am, ap in product((0, 1), range(5), (0, 1), (1, 2, 3), (2, 3, 4)):
        m = (2 * sm - 1) * am
        p = min(z, 1) * (2 * sp - 1) * ap
        props = propositions(sm, z, sp)
        assert len(set(props)) == 4, (sm, z, sp, props)
        vrai = [i for i, pr in enumerate(props) if pr == (signe(m), signe(p))]
        assert vrai == [bonne(sm, z, sp)], (sm, z, sp, vrai)
        n += 1
    return n


# =============================================================================================
# v1 : signes de m et p lus sur une droite
# =============================================================================================

V_DROITE = [var('sm', '0..1'), var('z', '0..4'), var('sp', '0..1'),
            var('am', '1|2|3'), var('ap', '2|3|4'),
            var('m', 'eval:(2*sm-1)*am'), var('p', 'eval:min(z,1)*(2*sp-1)*ap')]
SGN_M = '{{if:sm==1|>|<}}'
SGN_M_CONTRAIRE = '{{if:sm==1|<|>}}'


def prop_signes():
    return [
        '{{if:z>0|$m>0$ et $p>0$|$m' + SGN_M + '0$ et $p=0$}}',
        '{{if:z>0|$m>0$ et $p<0$|$m' + SGN_M_CONTRAIRE + '0$ et $p=0$}}',
        '{{if:z>0|$m<0$ et $p>0$|$m' + SGN_M + '0$ et $p>0$}}',
        '{{if:z>0|$m<0$ et $p<0$|$m' + SGN_M + '0$ et $p<0$}}']


EXPECTED = '{{eval:min(z,1)*(2*(1-sm)+(1-sp))}}'
LECTURE_M = ('La droite {{if:sm==1|**monte**|**descend**}} quand on la parcourt de gauche à droite : '
             'son coefficient directeur est $' + PRIMAIRE + '{ {{if:sm==1|m>0|m<0}} }$.')
LECTURE_P = ('{{if:z>0|Elle coupe l\'axe des ordonnées {{if:sp==1|**au-dessus**|**en dessous**}} de '
             'l\'origine : $' + PRIMAIRE + '{ {{if:sp==1|p>0|p<0}} }$.|Elle passe par l\'origine '
             '$O$ : $' + PRIMAIRE + '{ p=0 }$.}}')


def v1():
    stmt = ('La droite $d$ a pour équation réduite $y=mx+p$. Elle est tracée dans un repère dont on n\'a '
            'pas écrit les graduations.\n\n' + courbe('({{m}})*x+({{p}})') +
            '\n\nQue peut-on dire des signes de $m$ et de $p$ ?\n\n' + bloc_choix(prop_signes()))
    corrige = [
        'Le signe de $m$ se lit sur le sens de la droite, celui de $p$ sur l\'endroit où elle coupe '
        'l\'axe des ordonnées : aucune graduation n\'est nécessaire.',
        courbe('({{m}})*x+({{p}})', point='A(0 ; {{p}})', nom=True),
        LECTURE_M + ' ' + LECTURE_P]
    hint = ('Le signe de $m$ se lit sur le sens de la droite, de gauche à droite ; celui de $p$ à '
            'l\'endroit où elle coupe l\'axe des ordonnées, par rapport à l\'origine. Pense aussi au cas '
            'où elle passe par l\'origine.')
    return variation(stmt, V_DROITE, EXPECTED, corrige, hint)


# =============================================================================================
# v2 : signes donnés, la droite parmi quatre tracés
# =============================================================================================

def v2():
    # Quatre droites, une par couple de signes (+,+) (+,−) (−,+) (−,−), de pentes et d'ordonnées à
    # l'origine différentes quand elles partagent un signe : nettement distinctes.
    variables = [var('sm', '0..1'), var('sp', '0..1'),
                 var('a0', '1|2|3'), var('a1', '1|2|3'), var('a2', '1|2|3'), var('a3', '1|2|3'),
                 var('b0', '2|3|4'), var('b1', '2|3|4'), var('b2', '2|3|4'), var('b3', '2|3|4'),
                 var('ao', 'eval:sm*(sp*a0+(1-sp)*a1)+(1-sm)*(sp*a2+(1-sp)*a3)'),
                 var('bo', 'eval:sm*(sp*b0+(1-sp)*b1)+(1-sm)*(sp*b2+(1-sp)*b3)'),
                 var('mo', 'eval:(2*sm-1)*ao'), var('po', 'eval:(2*sp-1)*bo')]
    conditions = ['a0 != a1', 'a2 != a3', 'b0 != b2', 'b1 != b3']
    droites = ['({{a0}})*x+({{b0}})', '({{a1}})*x+(-{{b1}})', '(-{{a2}})*x+({{b2}})', '(-{{a3}})*x+(-{{b3}})']
    items = [courbe(d, indent='  ', taille='petite', nom=False) for d in droites]
    stmt = ('Une fonction affine $f$ est définie par $f(x)=mx+p$, avec $m' + SGN_M + '0$ et '
            '$p{{if:sp==1|>|<}}0$.\n\nLes quatre droites ci-dessous sont tracées dans des repères dont on '
            'n\'a pas écrit les graduations. Laquelle représente $f$ ?\n\n' + bloc_choix(items))
    corrige = [
        'Avec $m' + SGN_M + '0$, la droite {{if:sm==1|**monte**|**descend**}} de gauche à droite ; avec '
        '$p{{if:sp==1|>|<}}0$, elle coupe l\'axe des ordonnées {{if:sp==1|**au-dessus**|**en dessous**}} '
        'de l\'origine.',
        'Une seule des quatre droites a ces deux caractéristiques :',
        courbe('({{mo}})*x+({{po}})', point='A(0 ; {{po}})')]
    hint = ('Cherche d\'abord les droites qui {{if:sm==1|montent|descendent}} de gauche à droite, puis '
            'regarde où celles qui restent coupent l\'axe des ordonnées par rapport à l\'origine.')
    return variation(stmt, variables, '{{eval:2*(1-sm)+(1-sp)}}', corrige, hint, conditions)


# =============================================================================================
# v3 : une droite sans graduation, son équation parmi quatre
# =============================================================================================

def v3():
    variables = [var('sm', '0..1'), var('z', '0..4'), var('sp', '0..1'),
                 var('am', '2|3'), var('ap', '2|3|4'),
                 var('m', 'eval:(2*sm-1)*am'), var('p', 'eval:min(z,1)*(2*sp-1)*ap')]
    props = [
        '{{if:z>0|$y={{am}}x+{{ap}}$|$y={{eval:(2*sm-1)*am}}x$}}',
        '{{if:z>0|$y={{am}}x-{{ap}}$|$y={{eval:(1-2*sm)*am}}x$}}',
        '{{if:z>0|$y=-{{am}}x+{{ap}}$|$y={{eval:(2*sm-1)*am}}x+{{ap}}$}}',
        '{{if:z>0|$y=-{{am}}x-{{ap}}$|$y={{eval:(2*sm-1)*am}}x-{{ap}}$}}']
    stmt = ('La droite $d$ est tracée dans un repère dont on n\'a pas écrit les graduations.\n\n' +
            courbe('({{m}})*x+({{p}})') +
            '\n\nParmi ces équations, laquelle est celle de $d$ ?\n\n' + bloc_choix(props))
    corrige = [
        'Les nombres sont les mêmes dans les quatre équations : seuls les signes changent. Il suffit '
        'donc de lire le signe de $m$ et celui de $p$.',
        courbe('({{m}})*x+({{p}})', point='A(0 ; {{p}})'),
        LECTURE_M + ' ' + LECTURE_P,
        'L\'équation de $d$ est donc ' + '$' + PRIMAIRE + '{ y={{eval:m}}x{{if:p!=0|{{p;+}}}} }$.']
    hint = ('Les quatre équations ont les mêmes nombres : seuls les signes changent. Lis le sens de '
            'la droite pour le signe de $m$, et l\'endroit où elle coupe l\'axe des ordonnées pour celui '
            'de $p$.')
    return variation(stmt, variables, EXPECTED, corrige, hint)


# =============================================================================================
# Specs
# =============================================================================================

def specs_droite(vi, nom, sm, z, sp, am, ap, toutes_erreurs):
    m = (2 * sm - 1) * am
    p = min(z, 1) * (2 * sp - 1) * ap
    v = {'sm': sm, 'z': z, 'sp': sp, 'am': am, 'ap': ap, 'm': m, 'p': p}
    ok = bonne(sm, z, sp)
    out = [spec(f'{nom} : la bonne proposition', vi, v, 'correct', [str(ok)])]
    faux = [i for i in range(4) if i != ok]
    for i in (faux if toutes_erreurs else faux[:1]):
        out.append(spec(f'{nom} : erreur, proposition {i} choisie', vi, v, 'incorrect', [str(i)]))
    if toutes_erreurs:
        out.append(spec(f'{nom} : réponse vide', vi, v, 'empty', ['']))
    return out


def main():
    n = verifier_signes()
    # v2 : tous les tirages respectent les conditions, les quatre droites sont distinctes
    for sm, sp in product((0, 1), (0, 1)):
        for a in product((1, 2, 3), repeat=4):
            for b in product((2, 3, 4), repeat=4):
                if a[0] == a[1] or a[2] == a[3] or b[0] == b[2] or b[1] == b[3]:
                    continue
                droites = {(a[0], b[0]), (a[1], -b[1]), (-a[2], b[2]), (-a[3], -b[3])}
                assert len(droites) == 4
    print(f'contrôles : {n} tirages de v1/v3, v2 distinctes')

    specs = []
    # v1 : les quatre cas p ≠ 0 (z = 1), puis p = 0 des deux sens (z = 0)
    cas = [('m > 0, p > 0', 1, 1, 1, 2, 3, True), ('m > 0, p < 0', 1, 1, 0, 1, 2, True),
           ('m < 0, p > 0', 0, 2, 1, 3, 4, True), ('m < 0, p < 0', 0, 3, 0, 2, 3, False),
           ('droite qui monte par l\'origine (p = 0)', 1, 0, 1, 2, 3, True),
           ('droite qui descend par l\'origine (p = 0)', 0, 0, 0, 1, 2, False)]
    for vi in (0, 2):
        for nom, sm, z, sp, am, ap, tout in cas:
            if vi == 2:
                am = 2 if am == 1 else am
            specs += specs_droite(vi, nom, sm, z, sp, am, ap, tout)
    # v2 : un tirage par couple de signes
    for nom, sm, sp, a, b in (('m > 0, p > 0', 1, 1, (1, 2, 3, 2), (3, 2, 4, 3)),
                              ('m > 0, p < 0', 1, 0, (2, 1, 3, 2), (2, 4, 3, 2)),
                              ('m < 0, p > 0', 0, 1, (1, 3, 1, 2), (4, 3, 2, 3)),
                              ('m < 0, p < 0', 0, 0, (3, 2, 2, 1), (3, 2, 4, 2))):
        ao = sm * (sp * a[0] + (1 - sp) * a[1]) + (1 - sm) * (sp * a[2] + (1 - sp) * a[3])
        bo = sm * (sp * b[0] + (1 - sp) * b[1]) + (1 - sm) * (sp * b[2] + (1 - sp) * b[3])
        v = {'sm': sm, 'sp': sp, **{f'a{i}': a[i] for i in range(4)}, **{f'b{i}': b[i] for i in range(4)},
             'ao': ao, 'bo': bo, 'mo': (2 * sm - 1) * ao, 'po': (2 * sp - 1) * bo}
        ok = 2 * (1 - sm) + (1 - sp)
        specs.append(spec(f'{nom} : la bonne droite', 1, v, 'correct', [str(ok)]))
        for i in range(4):
            if i != ok:
                specs.append(spec(f'{nom} : erreur, droite {i} choisie', 1, v, 'incorrect', [str(i)]))
        if (sm, sp) == (1, 1):
            specs.append(spec(f'{nom} : réponse vide', 1, v, 'empty', ['']))

    ecrire('n3-signes-m-et-p', {
        'rangement': {'noeud': 'Fonctions > Fonctions affines > variations et signe', 'point': '2-348'},
        'title': 'Signes de m et p lus sur une droite',
        'description': "Sans aucune graduation : lire sur une droite les signes de m et de p (y = mx + p), "
                       "retrouver la droite d'après ces signes parmi quatre tracés, ou choisir son équation "
                       "parmi quatre aux mêmes nombres et aux signes changés ; p = 0 (droite par l'origine) "
                       "se rencontre une fois sur cinq.",
        'grades': ['2'], 'level': 1, 'delay': 30, 'status': 'draft',
        'variations': [v1(), v2(), v3()], 'testSpecs': specs})


main()
