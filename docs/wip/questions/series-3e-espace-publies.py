"""Ajoute les erreurs prévues (et leurs specs) à 7 modèles publiés repris dans les séries du chantier
series-3e-espace (3e), exportés de la prod dans scripts/questions/3-series-espace-publies/
(`export-question-templates.ts`) : cd756e21, 7bb95104, 87f79961 (séries du bloc), 0761124d,
47971d3d, 6a770d04, 35002b15 (Préparation « Volumes du collège »).

Phase 0 validée par David (journal docs/wip/series-3e-espace-progress.md, § E). Seules les cases
listées changent : `expectedErrors` des cases et specs ajoutées en fin de `testSpecs` (description
préfixée « Erreur prévue : ») ; ni énoncés, ni variables, ni conditions, ni specs d'origine.

Chaque erreur est vérifiée sur TOUS les tirages (énumération des variables, conditions du modèle) :
le script refuse d'écrire si une erreur vaut la bonne réponse, ou une autre erreur de la même case,
sur un seul tirage. Les réponses en « k π » sont comparées par leur coefficient, et distinguées d'un
nombre sans π.

Idempotent : relancé, il réécrit les mêmes erreurs et remplace ses propres specs. Indentation :
tabulations, comme l'export.

Usage : python3 docs/wip/questions/series-3e-espace-publies.py scripts/questions/3-series-espace-publies
"""
import itertools
import json
import math
import os
import sys
from fractions import Fraction as Fr

DOSSIER = sys.argv[1]
PREFIXE = 'Erreur prévue : '
BILAN = []
PIv = math.pi


def e(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def lire(nom):
    with open(os.path.join(DOSSIER, nom + '.json'), encoding='utf-8') as f:
        return json.load(f)


def ecrire(nom, m):
    with open(os.path.join(DOSSIER, nom + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')


def verifier(nom, tirages, juste, erreurs):
    """Refuse d'écrire si une erreur vaut la bonne réponse ou une autre erreur de la case.
    Une valeur est un nombre (Fraction, ou flottant arrondi) ou ('pi', coefficient)."""
    tirages = list(tirages)
    if not tirages:
        sys.exit(f'⛔ {nom} : aucun tirage')
    for t in tirages:
        j = juste(t)
        vus = []
        for label, f in erreurs:
            v = f(t)
            if v == j:
                sys.exit(f'⛔ {nom} : « {label} » vaut la bonne réponse sur {t}')
            if v in vus:
                sys.exit(f'⛔ {nom} : « {label} » vaut une autre erreur sur {t}')
            vus.append(v)
    BILAN.append((nom, len(tirages)))


def produit(**plages):
    noms = list(plages)
    for vals in itertools.product(*plages.values()):
        yield dict(zip(noms, vals))


def pi(k):
    return ('pi', Fr(k))


def arrondi(x, n=0):
    return math.floor(x * 10 ** n + 0.5) / 10 ** n


def poser(m, vi, erreurs):
    m['variations'][vi]['blanks'][0]['expectedErrors'] = erreurs


def s(vi, variables, valeur, message, desc):
    return {'description': PREFIXE + desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()}, 'answers': [valeur],
            'expected': {'status': 'incorrect', 'expectedErrorMessage': message}}


def specs_propres(m, nouvelles):
    m['testSpecs'] = [x for x in m['testSpecs'] if not x['description'].startswith(PREFIXE)]
    m['testSpecs'] += nouvelles


# =============================================================================================
# cd756e21 — Grands cercles et diamètre d'une sphère (3-019), v0 et v1
# =============================================================================================

m = lire('cd756e21')
M_RECOPIE = 'Tu as recopié la longueur donnée : le diamètre est le double du rayon.'
M_INVERSE = ('Tu as fait l\'opération inverse : le diamètre est le **double** du rayon, le rayon la'
             ' **moitié** du diamètre.')
M_DEUX_FOIS = 'Tu as fait l\'opération deux fois : une seule suffit (× 2 ou ÷ 2).'
poser(m, 0, [
    e('{{if:w==0|{{r}}|}}{{if:w==1|{{d}}|}}', M_RECOPIE, 'Recopié'),
    e('{{if:w==0|{{eval:r/2;d}}|}}{{if:w==1|{{eval:2*d}}|}}', M_INVERSE, 'Opération inverse'),
    e('{{if:w==0|{{eval:4*r}}|}}{{if:w==1|{{eval:d/4;d}}|}}', M_DEUX_FOIS, 'Deux fois')])
verifier('cd756e21 v0', produit(r=range(2, 16), w=[0, 1]),
         lambda t: Fr(2 * t['r']) if t['w'] == 0 else Fr(t['r']),
         [('recopié', lambda t: Fr(t['r']) if t['w'] == 0 else Fr(2 * t['r'])),
          ('inverse', lambda t: Fr(t['r'], 2) if t['w'] == 0 else Fr(4 * t['r'])),
          ('deux fois', lambda t: Fr(4 * t['r']) if t['w'] == 0 else Fr(t['r'], 2))])
M_MOITIE = 'Le grand cercle n\'est pas plus petit que la sphère : il a le même rayon qu\'elle.'
M_DIAM = 'C\'est le diamètre : on demande le rayon du cercle, celui de la sphère.'
M_LONG = 'C\'est la longueur du cercle : on demande son rayon.'
poser(m, 1, [
    e('{{eval:r/2;d}}', M_MOITIE, 'Moitié'),
    e('{{eval:2*r}}', M_DIAM, 'Diamètre'),
    e('{{eval:2*r}}\\pi', M_LONG, 'Longueur du cercle')])
verifier('cd756e21 v1', produit(r=range(2, 13)), lambda t: Fr(t['r']),
         [('moitié', lambda t: Fr(t['r'], 2)), ('diamètre', lambda t: Fr(2 * t['r'])),
          ('longueur', lambda t: pi(2 * t['r']))])
specs_propres(m, [
    s(0, {'r': 7, 'd': 14, 'w': 0}, '7', M_RECOPIE, 'v0 rayon → diamètre, recopié'),
    s(0, {'r': 7, 'd': 14, 'w': 0}, '3{,}5', M_INVERSE, 'v0 rayon → diamètre, inverse'),
    s(0, {'r': 7, 'd': 14, 'w': 0}, '28', M_DEUX_FOIS, 'v0 rayon → diamètre, deux fois'),
    s(0, {'r': 6, 'd': 12, 'w': 1}, '12', M_RECOPIE, 'v0 diamètre → rayon, recopié'),
    s(0, {'r': 6, 'd': 12, 'w': 1}, '24', M_INVERSE, 'v0 diamètre → rayon, inverse'),
    s(0, {'r': 6, 'd': 12, 'w': 1}, '3', M_DEUX_FOIS, 'v0 diamètre → rayon, deux fois'),
    s(1, {'r': 8}, '4', M_MOITIE, 'v1 moitié'),
    s(1, {'r': 8}, '16', M_DIAM, 'v1 diamètre'),
    s(1, {'r': 8}, '16\\pi', M_LONG, 'v1 longueur')])
ecrire('cd756e21', m)


# =============================================================================================
# 7bb95104 — Sections de solides (3-020), v3 (rayon de la section d'une boule)
# =============================================================================================

m = lire('7bb95104')
T_SEC = [(5, 3, 4), (5, 4, 3), (10, 6, 8), (10, 8, 6), (13, 5, 12), (13, 12, 5), (15, 9, 12),
         (17, 8, 15)]
M_SEC_DIFF = 'On ne soustrait pas les longueurs : dans le triangle rectangle, utilise Pythagore.'
M_SEC_CARRE = 'C\'est le carré du rayon de la section : prends sa racine carrée.'
M_SEC_PLUS = ('Le rayon de la boule est l\'hypoténuse : on soustrait les carrés,'
              ' $r^2 = R^2 - d^2$.')
poser(m, 3, [
    e('{{eval:R-d}}', M_SEC_DIFF, 'Longueurs soustraites'),
    e('{{eval:R^2-d^2}}', M_SEC_CARRE, 'Sans racine'),
    e('{{eval:round(10*sqrt(R^2+d^2))/10;d}}', M_SEC_PLUS, 'Carrés ajoutés')])
verifier('7bb95104 v3', [{'R': a, 'd': b, 'rho': c} for a, b, c in T_SEC], lambda t: t['rho'],
         [('R − d', lambda t: t['R'] - t['d']), ('carré', lambda t: t['R'] ** 2 - t['d'] ** 2),
          ('plus', lambda t: arrondi(math.hypot(t['R'], t['d']), 1))])
specs_propres(m, [
    s(3, {'t': 2}, '4', M_SEC_DIFF, 'v3 longueurs soustraites'),
    s(3, {'t': 2}, '64', M_SEC_CARRE, 'v3 sans racine'),
    s(3, {'t': 2}, '11{,}7', M_SEC_PLUS, 'v3 carrés ajoutés')])
ecrire('7bb95104', m)


# =============================================================================================
# 87f79961 — Volume d'une boule (3-021), v0 à v4
# =============================================================================================

m = lire('87f79961')
M_B_SANS43 = 'Tu as oublié le $\\dfrac{4}{3}$ : le volume d\'une boule est $\\dfrac{4}{3} \\pi r^3$.'
M_B_SANS3 = 'Tu as oublié de diviser par $3$ : le volume d\'une boule est $\\dfrac{4}{3} \\pi r^3$.'
M_B_SANSPI = 'On demande la valeur exacte : garde $\\pi$ dans le résultat.'
M_B_DIAM = 'La formule demande le rayon : divise d\'abord le diamètre par $2$.'
M_B_ENTIERE = 'C\'est le volume de la boule entière : un bol en demi-boule en contient la moitié.'
M_B_QUART = 'Tu as divisé deux fois par $2$ : la demi-boule est la moitié de la boule, pas le quart.'
M_B_ARR_SANSPI = 'Tu as oublié $\\pi$ dans la formule : $V = \\dfrac{4}{3} \\pi r^3$.'
R36 = [3, 6, 9]
for vi in (0, 3):
    pass
poser(m, 0, [
    e('{{eval:r^3}}\\pi', M_B_SANS43, 'Sans 4/3'),
    e('{{eval:4*r^3}}\\pi', M_B_SANS3, 'Sans ÷ 3'),
    e('{{eval:4*r^3/3}}', M_B_SANSPI, 'Sans π')])
verifier('87f79961 v0', produit(r=R36), lambda t: pi(Fr(4 * t['r'] ** 3, 3)),
         [('sans 4/3', lambda t: pi(t['r'] ** 3)), ('sans ÷ 3', lambda t: pi(4 * t['r'] ** 3)),
          ('sans π', lambda t: Fr(4 * t['r'] ** 3, 3))])
poser(m, 1, [
    e('{{eval:r^3}}\\pi', M_B_SANS43, 'Sans 4/3'),
    e('{{eval:4*r^3}}\\pi', M_B_SANS3, 'Sans ÷ 3'),
    e('\\dfrac{{{eval:4*r^3}}}{3}', M_B_SANSPI, 'Sans π')])
verifier('87f79961 v1', (t for t in produit(r=range(1, 9)) if t['r'] % 3),
         lambda t: pi(Fr(4 * t['r'] ** 3, 3)),
         [('sans 4/3', lambda t: pi(t['r'] ** 3)), ('sans ÷ 3', lambda t: pi(4 * t['r'] ** 3)),
          ('sans π', lambda t: Fr(4 * t['r'] ** 3, 3))])
poser(m, 2, [
    e('{{eval:round(\\pi*r^3);d}}', M_B_SANS43, 'Sans 4/3'),
    e('{{eval:round(4*\\pi*r^3);d}}', M_B_SANS3, 'Sans ÷ 3'),
    e('{{eval:round(4*r^3/3);d}}', M_B_ARR_SANSPI, 'Sans π')])
T2 = [t for t in produit(r=range(4, 16))
      if abs(4 * PIv * t['r'] ** 3 / 3 - round(4 * PIv * t['r'] ** 3 / 3)) < 0.4]
verifier('87f79961 v2', T2, lambda t: arrondi(4 * PIv * t['r'] ** 3 / 3),
         [('sans 4/3', lambda t: arrondi(PIv * t['r'] ** 3)),
          ('sans ÷ 3', lambda t: arrondi(4 * PIv * t['r'] ** 3)),
          ('sans π', lambda t: arrondi(4 * t['r'] ** 3 / 3))])
poser(m, 3, [
    e('{{eval:4*d^3/3}}\\pi', M_B_DIAM, 'Diamètre au cube'),
    e('{{eval:r^3}}\\pi', M_B_SANS43, 'Sans 4/3'),
    e('{{eval:4*r^3/3}}', M_B_SANSPI, 'Sans π')])
verifier('87f79961 v3', produit(r=R36), lambda t: pi(Fr(4 * t['r'] ** 3, 3)),
         [('diamètre', lambda t: pi(Fr(4 * (2 * t['r']) ** 3, 3))),
          ('sans 4/3', lambda t: pi(t['r'] ** 3)), ('sans π', lambda t: Fr(4 * t['r'] ** 3, 3))])
poser(m, 4, [
    e('{{eval:4*r^3/3}}\\pi', M_B_ENTIERE, 'Boule entière'),
    e('{{eval:r^3/3}}\\pi', M_B_QUART, 'Quart de boule'),
    e('{{eval:2*r^3}}\\pi', M_B_SANS3, 'Sans ÷ 3')])
verifier('87f79961 v4', produit(r=R36), lambda t: pi(Fr(2 * t['r'] ** 3, 3)),
         [('entière', lambda t: pi(Fr(4 * t['r'] ** 3, 3))), ('quart', lambda t: pi(Fr(t['r'] ** 3, 3))),
          ('sans ÷ 3', lambda t: pi(2 * t['r'] ** 3))])
specs_propres(m, [
    s(0, {'r': 6}, '216\\pi', M_B_SANS43, 'v0 sans 4/3'),
    s(0, {'r': 6}, '864\\pi', M_B_SANS3, 'v0 sans ÷ 3'),
    s(0, {'r': 6}, '288', M_B_SANSPI, 'v0 sans π'),
    s(1, {'r': 2}, '8\\pi', M_B_SANS43, 'v1 sans 4/3'),
    s(1, {'r': 2}, '32\\pi', M_B_SANS3, 'v1 sans ÷ 3'),
    s(1, {'r': 2}, '\\dfrac{32}{3}', M_B_SANSPI, 'v1 sans π'),
    s(2, {'r': 5}, str(round(PIv * 125)), M_B_SANS43, 'v2 sans 4/3'),
    s(2, {'r': 5}, str(round(PIv * 500)), M_B_SANS3, 'v2 sans ÷ 3'),
    s(2, {'r': 5}, str(round(500 / 3)), M_B_ARR_SANSPI, 'v2 sans π'),
    s(3, {'r': 3, 'd': 6}, '288\\pi', M_B_DIAM, 'v3 diamètre au cube'),
    s(3, {'r': 3, 'd': 6}, '27\\pi', M_B_SANS43, 'v3 sans 4/3'),
    s(3, {'r': 3, 'd': 6}, '36', M_B_SANSPI, 'v3 sans π'),
    s(4, {'r': 3}, '36\\pi', M_B_ENTIERE, 'v4 boule entière'),
    s(4, {'r': 3}, '9\\pi', M_B_QUART, 'v4 quart'),
    s(4, {'r': 3}, '54\\pi', M_B_SANS3, 'v4 sans ÷ 3')])
ecrire('87f79961', m)


# =============================================================================================
# 0761124d — Volume d'un cube ou d'un pavé droit (5e), v1
# =============================================================================================

m = lire('0761124d')
M_P_SOMME = 'Tu as additionné les dimensions : le volume d\'un pavé est le **produit** des trois.'
M_P_BASE = 'C\'est l\'aire d\'une face : multiplie encore par la troisième dimension.'
M_P_AIRE = 'C\'est l\'aire totale des six faces : le volume est longueur × largeur × hauteur.'
poser(m, 1, [
    e('{{eval:L+l+h}}', M_P_SOMME, 'Somme'),
    e('{{if:L*l==L+l+h|{{eval:l*h}}|{{eval:L*l}}}}', M_P_BASE, 'Aire de la base'),
    e('{{eval:2*(L*l+l*h+L*h)}}', M_P_AIRE, 'Aire totale')])
T_PAVE = [t for t in produit(L=range(4, 16), l=range(2, 11), h=range(2, 13)) if t['l'] < t['L']]
# Gardes : retirer les tirages où deux candidates tombent ensemble (conditions inchangées) → on vérifie
bad = [t for t in T_PAVE if len({t['L'] * t['l'] * t['h'], t['L'] + t['l'] + t['h'], t['L'] * t['l'],
                                  2 * (t['L'] * t['l'] + t['l'] * t['h'] + t['L'] * t['h'])}) < 4]
if bad:
    # L·l·h = 2(Ll + lh + Lh) arrive (pavés « dont le volume égale l'aire ») : garde sur l'aire totale
    m['variations'][1]['blanks'][0]['expectedErrors'][2]['answer'] = (
        '{{if:L*l*h==2*(L*l+l*h+L*h)|{{eval:L*l*h*2}}|{{eval:2*(L*l+l*h+L*h)}}}}')
verifier('0761124d v1', T_PAVE, lambda t: t['L'] * t['l'] * t['h'],
         [('somme', lambda t: t['L'] + t['l'] + t['h']),
          ('base', lambda t: t['l'] * t['h'] if t['L'] * t['l'] == t['L'] + t['l'] + t['h'] else t['L'] * t['l']),
          ('aire', lambda t: (2 * t['L'] * t['l'] * t['h'])
           if t['L'] * t['l'] * t['h'] == 2 * (t['L'] * t['l'] + t['l'] * t['h'] + t['L'] * t['h'])
           else 2 * (t['L'] * t['l'] + t['l'] * t['h'] + t['L'] * t['h']))])
specs_propres(m, [
    s(1, {'L': 8, 'l': 5, 'h': 3}, '16', M_P_SOMME, 'v1 somme'),
    s(1, {'L': 8, 'l': 5, 'h': 3}, '40', M_P_BASE, 'v1 aire de la base'),
    s(1, {'L': 8, 'l': 5, 'h': 3}, '158', M_P_AIRE, 'v1 aire totale')])
ecrire('0761124d', m)


# =============================================================================================
# 47971d3d — Volume d'un cylindre, valeur exacte (5e), v0 et v1
# =============================================================================================

m = lire('47971d3d')
M_C_CARRE = 'Le rayon est au carré : l\'aire de la base est $\\pi r^2$.'
M_C_SANSPI = 'On demande la valeur exacte : garde $\\pi$ dans le résultat.'
M_C_DIAM = 'Tu as pris le diamètre pour le rayon : le rayon est la moitié du diamètre.'
M_C_LAT = 'C\'est l\'aire latérale ($2 \\pi r h$) : le volume est aire de la base × hauteur.'
poser(m, 0, [
    e('{{if:r==1|{{eval:2*h}}|{{eval:r*h}}}}\\pi', M_C_CARRE, 'Sans carré'),
    e('{{eval:r^2*h}}', M_C_SANSPI, 'Sans π'),
    e('{{eval:4*r^2*h}}\\pi', M_C_DIAM, 'Diamètre')])
T_CYL0 = [t for t in produit(r=range(1, 7), h=range(2, 11)) if t['r'] != t['h'] and (t['r'] >= 2 or t['h'] >= 3)]
verifier('47971d3d v0', T_CYL0, lambda t: pi(t['r'] ** 2 * t['h']),
         [('sans carré', lambda t: pi(2 * t['h'] if t['r'] == 1 else t['r'] * t['h'])),
          ('sans π', lambda t: Fr(t['r'] ** 2 * t['h'])), ('diamètre', lambda t: pi(4 * t['r'] ** 2 * t['h']))])
poser(m, 1, [
    e('{{eval:d^2*h}}\\pi', M_C_DIAM, 'Diamètre'),
    e('{{eval:r*h}}\\pi', M_C_CARRE, 'Sans carré'),
    e('{{eval:r^2*h}}', M_C_SANSPI, 'Sans π')])
T_CYL1 = [t for t in produit(r=range(2, 7), h=range(2, 11)) if 2 * t['r'] != t['h']]
verifier('47971d3d v1', T_CYL1, lambda t: pi(t['r'] ** 2 * t['h']),
         [('diamètre', lambda t: pi(4 * t['r'] ** 2 * t['h'])), ('sans carré', lambda t: pi(t['r'] * t['h'])),
          ('sans π', lambda t: Fr(t['r'] ** 2 * t['h']))])
specs_propres(m, [
    s(0, {'r': 3, 'h': 5}, '15\\pi', M_C_CARRE, 'v0 sans carré'),
    s(0, {'r': 3, 'h': 5}, '45', M_C_SANSPI, 'v0 sans π'),
    s(0, {'r': 3, 'h': 5}, '180\\pi', M_C_DIAM, 'v0 diamètre'),
    s(0, {'r': 1, 'h': 4}, '8\\pi', M_C_CARRE, 'v0 sans carré, garde r = 1'),
    s(1, {'r': 4, 'd': 8, 'h': 3}, '192\\pi', M_C_DIAM, 'v1 diamètre'),
    s(1, {'r': 4, 'd': 8, 'h': 3}, '12\\pi', M_C_CARRE, 'v1 sans carré'),
    s(1, {'r': 4, 'd': 8, 'h': 3}, '48', M_C_SANSPI, 'v1 sans π')])
ecrire('47971d3d', m)


# =============================================================================================
# 6a770d04 — Volume d'une pyramide (4e), v1 et v3
# =============================================================================================

m = lire('6a770d04')
M_Y_SANS3 = 'Tu as oublié de diviser par $3$ : le volume d\'une pyramide est aire de la base × hauteur ÷ 3.'
M_Y_DEMI = 'On divise par $3$, pas par $2$ : le volume d\'une pyramide est le tiers de celui du prisme.'
M_Y_FOIS3 = 'On divise par $3$, on ne multiplie pas : la pyramide est plus petite que le pavé de même base.'
poser(m, 1, [
    e('{{eval:a^2*h}}', M_Y_SANS3, 'Sans ÷ 3'),
    e('{{eval:a^2*h/2;d}}', M_Y_DEMI, '÷ 2'),
    e('{{eval:3*a^2*h}}', M_Y_FOIS3, '× 3')])
T_PYR1 = [t for t in produit(a=range(2, 13), h=range(3, 16))
          if (t['a'] ** 2 * t['h']) % 3 == 0 and t['h'] <= 10 * t['a'] and t['a'] <= 10 * t['h']]
verifier('6a770d04 v1', T_PYR1, lambda t: Fr(t['a'] ** 2 * t['h'], 3),
         [('sans ÷ 3', lambda t: Fr(t['a'] ** 2 * t['h'])), ('÷ 2', lambda t: Fr(t['a'] ** 2 * t['h'], 2)),
          ('× 3', lambda t: Fr(3 * t['a'] ** 2 * t['h']))])
poser(m, 3, [
    e('{{eval:b*h}}', M_Y_SANS3, 'Sans ÷ 3'),
    e('{{eval:b*h/2;d}}', M_Y_DEMI, '÷ 2'),
    e('{{eval:3*b*h}}', M_Y_FOIS3, '× 3')])
T_PYR3 = [t for t in produit(b=range(10, 81), h=range(3, 16)) if (t['b'] * t['h']) % 3 == 0]
verifier('6a770d04 v3', T_PYR3, lambda t: Fr(t['b'] * t['h'], 3),
         [('sans ÷ 3', lambda t: Fr(t['b'] * t['h'])), ('÷ 2', lambda t: Fr(t['b'] * t['h'], 2)),
          ('× 3', lambda t: Fr(3 * t['b'] * t['h']))])
specs_propres(m, [
    s(1, {'a': 6, 'h': 5}, '180', M_Y_SANS3, 'v1 sans ÷ 3'),
    s(1, {'a': 6, 'h': 5}, '90', M_Y_DEMI, 'v1 ÷ 2'),
    s(1, {'a': 6, 'h': 5}, '540', M_Y_FOIS3, 'v1 × 3'),
    s(3, {'b': 25, 'h': 3}, '75', M_Y_SANS3, 'v3 sans ÷ 3'),
    s(3, {'b': 25, 'h': 3}, '37{,}5', M_Y_DEMI, 'v3 ÷ 2'),
    s(3, {'b': 25, 'h': 3}, '225', M_Y_FOIS3, 'v3 × 3')])
ecrire('6a770d04', m)


# =============================================================================================
# 35002b15 — Volume d'un cône (4e), v1 et v3
# =============================================================================================

m = lire('35002b15')
M_K_SANS3 = 'Tu as oublié de diviser par $3$ : c\'est le volume du cylindre de même base et même hauteur.'
M_K_SANSPI = 'On demande la valeur exacte : garde $\\pi$ dans le résultat.'
M_K_FOIS3 = 'On divise par $3$, on ne multiplie pas : le cône est plus petit que le cylindre.'
M_K_DIAM = 'Tu as pris le diamètre pour le rayon : le rayon est la moitié du diamètre.'
poser(m, 1, [
    e('{{eval:r^2*h}}\\pi', M_K_SANS3, 'Sans ÷ 3'),
    e('{{eval:r^2*h/3}}', M_K_SANSPI, 'Sans π'),
    e('{{eval:3*r^2*h}}\\pi', M_K_FOIS3, '× 3')])
T_CONE1 = [t for t in produit(r=range(2, 10), h=range(3, 16))
           if (t['r'] ** 2 * t['h']) % 3 == 0 and 2 * t['h'] > t['r'] and t['h'] <= 10 * t['r']]
verifier('35002b15 v1', T_CONE1, lambda t: pi(Fr(t['r'] ** 2 * t['h'], 3)),
         [('sans ÷ 3', lambda t: pi(t['r'] ** 2 * t['h'])), ('sans π', lambda t: Fr(t['r'] ** 2 * t['h'], 3)),
          ('× 3', lambda t: pi(3 * t['r'] ** 2 * t['h']))])
poser(m, 3, [
    e('{{eval:d^2*h/3}}\\pi', M_K_DIAM, 'Diamètre'),
    e('{{eval:r^2*h}}\\pi', M_K_SANS3, 'Sans ÷ 3'),
    e('{{eval:r^2*h/3}}', M_K_SANSPI, 'Sans π')])
T_CONE3 = [t for t in produit(r=range(2, 10), h=range(3, 16)) if (t['r'] ** 2 * t['h']) % 3 == 0]
verifier('35002b15 v3', T_CONE3, lambda t: pi(Fr(t['r'] ** 2 * t['h'], 3)),
         [('diamètre', lambda t: pi(Fr(4 * t['r'] ** 2 * t['h'], 3))), ('sans ÷ 3', lambda t: pi(t['r'] ** 2 * t['h'])),
          ('sans π', lambda t: Fr(t['r'] ** 2 * t['h'], 3))])
specs_propres(m, [
    s(1, {'r': 3, 'h': 4}, '36\\pi', M_K_SANS3, 'v1 sans ÷ 3'),
    s(1, {'r': 3, 'h': 4}, '12', M_K_SANSPI, 'v1 sans π'),
    s(1, {'r': 3, 'h': 4}, '108\\pi', M_K_FOIS3, 'v1 × 3'),
    s(3, {'r': 3, 'd': 6, 'h': 5}, '60\\pi', M_K_DIAM, 'v3 diamètre'),
    s(3, {'r': 3, 'd': 6, 'h': 5}, '45\\pi', M_K_SANS3, 'v3 sans ÷ 3'),
    s(3, {'r': 3, 'd': 6, 'h': 5}, '15', M_K_SANSPI, 'v3 sans π')])
ecrire('35002b15', m)

print('Erreurs vérifiées :', ', '.join(f'{n} ({k})' for n, k in BILAN))
