"""Écrit les 9 modèles neufs du groupe « Écrire un cosinus, un sinus ou une tangente » (objectifs 1 à 4).

Usage : python3 docs/wip/questions/objectifs-3e-trigonometrie/g1.py scripts/questions/3-objectifs-trigonometrie-rapports
Bloc `associer` : la réponse attendue est la place AFFICHÉE de l'étiquette (`places.json`), relevée par places.py.
"""
import sys

from commun import *  # noqa: F403

modele = ecrire_modeles(groupe(sys.argv[1], N, G))
VIDE = [{}]

# --- 1 : reconnaître les trois côtés -----------------------------------------------------------------------------
H1 = 'Commence par l\'hypoténuse : elle est en face de l\'angle droit. Le côté adjacent touche l\'angle, le côté opposé est en face.'


def associer(noms, incline, g, al, h=None):
    """Avec `h` : on travaille dans le triangle rectangle en `h` (moitié de la figure), angle au même sommet."""
    a, b, c = noms
    t = (h, b, a) if h else noms
    co = cotes(t)
    intrus = [cotes(noms)['hyp'], cotes(noms)['opp']] if h else []
    lignes = ''.join(f'- {ROLE[r]} -> $[{co[r]}]$\n' for r in ('hyp', 'adj', 'opp')) + ''.join(f'- -> $[{x}]$\n' for x in intrus)
    enonce = f'Le triangle ${a}{b}{c}$ est rectangle en ${a}$' + (f' et ${h}$ est le pied de la hauteur issue de ${a}$ sur la figure.' if h else ' sur cette figure.')
    consigne = (f'On se place dans le triangle ${a}{b}{h}$ et on regarde l\'angle ${hat(t)}$ de ce triangle.' if h else f'On regarde l\'angle ${hat(t)}$ de ce triangle.')
    etapes = [f'L\'angle droit est en ${t[0]}$ et l\'hypoténuse est en face : c\'est $[{co["hyp"]}]$ dans ce triangle.',
              f'Le côté adjacent touche l\'angle ${hat(t)}$ sans être l\'hypoténuse : c\'est $[{co["adj"]}]$ ici. Le côté opposé est en face de l\'angle : c\'est $[{co["opp"]}]$ ici.']
    if h:
        etapes.append(f'$[{intrus[0]}]$ et $[{intrus[1]}]$ sont des côtés du grand triangle ${a}{b}{c}$ et pas du triangle ${a}{b}{h}$ étudié.')
    return variation(f'{enonce} {consigne}\n\n{triangle(noms, al, incline, g, h)}\n\nAssocie chaque nom au bon côté.\n\n```associer\ngeste: étiquettes\n{lignes}```',
                     [], [], etapes, H1 if not h else f'Ne regarde que le triangle ${a}{b}{h}$ : où est son angle droit ? Son hypoténuse est en face.')


_p = os.path.join(ICI, 'places.json')
PLACES = json.load(open(_p)) if os.path.exists(_p) else {}


def specs_associer(cle):
    specs = []
    for vi, (hyp, adj, opp, *reste) in enumerate(PLACES.get(cle, [])):
        specs += [spec('juste', vi, [hyp, adj, opp], 'correct', {}), spec('Erreur : adjacent et opposé échangés', vi, [hyp, opp, adj], 'incorrect', {}),
                  spec('Erreur : hypoténuse prise pour le côté adjacent', vi, [adj, hyp, opp], 'incorrect', {})]
        if reste:
            specs.append(spec('Erreur : côté du grand triangle', vi, [reste[0], adj, opp], 'incorrect', {}))
    return specs


A1 = [associer(L1, 20, 1, 35), associer(L2, 200, -1, 38), associer(L3, 110, 1, 50), associer(L4, -35, 1, 40), associer(L5, 155, 1, 55), associer(L6, 250, -1, 33)]
modele('O1a-cotes-un-triangle', 'Reconnaître l\'hypoténuse, le côté adjacent et le côté opposé : cas 1', 'Un seul triangle, penché.', '3-023', A1, VIDE * 6, specs_associer('O1a'), delay=45)
B1 = [associer(L1, 40, -1, 40, 'H'), associer(L2, 130, 1, 50, 'H'), associer(L3, 220, 1, 38, 'H'), associer(L4, -42, 1, 42, 'H')]
modele('O1b-cotes-avec-hauteur', 'Reconnaître l\'hypoténuse, le côté adjacent et le côté opposé : cas 2', 'Triangle coupé par sa hauteur.', '3-023', B1, VIDE * 4, specs_associer('O1b'), level=2, delay=60)

# --- 2 : écrire le quotient ----------------------------------------------------------------------------------------
H2 = {'cos': 'Repère l\'hypoténuse, puis le côté qui touche l\'angle. Le cosinus divise par l\'hypoténuse.',
      'sin': 'Repère l\'hypoténuse, puis le côté en face de l\'angle. Le sinus divise par l\'hypoténuse.',
      'tan': 'La tangente n\'utilise pas l\'hypoténuse : repère le côté en face de l\'angle et celui qui le touche.'}


def frac(h, b):
    return f'\\frac{{{h}}}{{{b}}}'


def ecrire(f, noms, incline, g, al, h=None):
    a, b, c = noms
    t = (h, b, a) if h else noms
    co = cotes(t)
    haut, bas = (co[r] for r in FN[f])
    renv = err(frac(bas, haut), 'Quotient renversé', f'Ton quotient est renversé : {"le côté adjacent" if f == "tan" else "l’hypoténuse".replace("’", chr(39))} va au dénominateur.')
    if f == 'tan':
        faux = [renv, err(frac(co['opp'], co['hyp']), 'Sinus au lieu de tangente', 'C\'est le sinus : la tangente n\'utilise pas l\'hypoténuse.'),
                err(frac(co['adj'], co['hyp']), 'Cosinus au lieu de tangente', 'C\'est le cosinus : la tangente n\'utilise pas l\'hypoténuse.')]
    else:
        autre = 'opp' if f == 'cos' else 'adj'
        faux = [renv, err(frac(co[autre], co['hyp']), 'Mauvais côté de l\'angle droit', f'{co[autre]} est le {ROLE[autre]} : {NOM[f]} utilise l\'autre côté de l\'angle droit.'),
                err(frac(co['opp'], co['adj']), 'Tangente à la place', f'C\'est la tangente : {NOM[f]} utilise l\'hypoténuse.')]
    if h:
        grand = quotient(f, noms).replace('dfrac', 'frac')
        faux.append(err(grand, 'Côtés du grand triangle', f'Ce quotient se lit dans le triangle {a}{b}{c}. Ici, il faut deux côtés du triangle {a}{b}{h}.'))
        enonce = (f'Le triangle ${a}{b}{c}$ est rectangle en ${a}$ et ${h}$ est le pied de la hauteur issue de ${a}$ sur la figure.\n\n{triangle(noms, al, incline, g, h)}\n\n'
                  f'Dans le triangle ${a}{b}{h}$ seulement, écris $\\{f}{hat(t)}$ comme un quotient de deux longueurs.')
        debut = f'Dans le triangle ${a}{b}{h}$ l\'angle droit est en ${h}$ et l\'hypoténuse est $[{co["hyp"]}]$ cette fois.'
    else:
        enonce = f'{rect(noms)}\n\n{triangle(noms, al, incline, g)}\n\nÉcris $\\{f}{hat(t)}$ comme un quotient de deux longueurs.'
        debut = reperer(t)
    return variation(f'{enonce}\n\n$\\{f}{hat(t)}=?$', [], [case(frac(haut, bas), faux)], [debut, f'{DEF[f]}', f'$$\\{f}{hat(t)}={q(haut, bas)}$$'], H2[f])


def envers(vs):
    """Les lettres d'une longueur s'écrivent dans les deux ordres : AB ou BA."""
    return [spec('juste, lettres dans l\'autre ordre', vi, [re.sub(r'([A-Z])([A-Z])', r'\2\1', v['blanks'][0]['expectedAnswer'])], 'correct', {}) for vi, v in enumerate(vs)]


V = [ecrire('cos', L1, 15, -1, 35), ecrire('sin', L2, 200, 1, 38), ecrire('cos', L3, 115, 1, 48), ecrire('sin', L4, 0, -1, 36), ecrire('cos', L5, 180, 1, 52), ecrire('sin', L6, -50, 1, 42)]
modele('O2a-ecrire-cos-sin', 'Écrire cos, sin ou tan avec les côtés du triangle : cas 1', 'Un cosinus ou un sinus.', '3-023', V, VIDE * 6, envers(V), delay=45)
V = [ecrire('tan', L1, 0, -1, 35), ecrire('tan', L2, 160, 1, 50), ecrire('tan', L3, 250, 1, 40), ecrire('tan', L4, 40, 1, 36)]
modele('O2b-ecrire-tan', 'Écrire cos, sin ou tan avec les côtés du triangle : cas 2', 'Une tangente.', '3-023', V, VIDE * 4, envers(V), delay=45)
V = [ecrire('cos', L1, 40, -1, 40, 'H'), ecrire('sin', L2, 130, 1, 50, 'H'), ecrire('tan', L3, 220, 1, 38, 'H'), ecrire('sin', L4, -42, 1, 42, 'H')]
modele('O2c-ecrire-avec-hauteur', 'Écrire cos, sin ou tan avec les côtés du triangle : cas 3', 'Triangle coupé par sa hauteur.', '3-023', V, VIDE * 4, envers(V), level=2, delay=75)

# --- 3 : calculer la valeur ------------------------------------------------------------------------------------------
# Triplets (2u+1 ; 2u(u+1) ; 2u(u+1)+1) agrandis w fois : 3-4-5, 5-12-13, 7-24-25. `r` échange les deux côtés de l'angle droit.
TRIPLET = [var('u', '1..3'), var('w', '1..4'), var('r', '0..1'), var('pu', 'eval:(2*u+1)*w'), var('gu', 'eval:2*u*(u+1)*w'),
           var('ab', 'eval:pu+r*(gu-pu)'), var('ac', 'eval:gu-r*(gu-pu)'), var('bc', 'eval:(2*u*(u+1)+1)*w')]
AL = 'max(24,min(66,atan(ac/ab)*180/\\pi))'  # dessin : angle borné, le triangle 7-24-25 serait trop plat
VAL = {'adj': 'ab', 'opp': 'ac', 'hyp': 'bc'}
FORME = 'Donne une fraction ou un nombre décimal exact.'


def simple(h, b):
    return f'\\frac{{ {E(f"({h})/gcd({h},{b})")} }}{{ {E(f"({b})/gcd({h},{b})")} }}'


def valeur(f, noms, incline, g, caches=None):
    """`caches` : côté dont la longueur n'est pas donnée (à calculer avec Pythagore)."""
    a, b, c = noms
    co = cotes(noms)
    h, d = (VAL[r] for r in FN[f])
    donnes = [r for r in ('adj', 'opp', 'hyp') if r != caches]
    d1 = [long(co[r], f'{{{{{VAL[r]}}}}}') for r in donnes]
    donnees = '- ' + ' et '.join(d1[:2]) + (f'\n- {d1[2]}' if len(d1) > 2 else '')
    renv = err(simple(d, h), 'Quotient renversé', 'Ton quotient est renversé : ' + ('le côté adjacent' if f == 'tan' else 'l\'hypoténuse') + ' va au dénominateur.')
    autres = {x: (VAL[FN[x][0]], VAL[FN[x][1]]) for x in FN if x != f}
    faux = [renv] + [err(simple(*hb), f'{NOM[x].split()[-1].capitalize()} à la place', f'C\'est {NOM[x]} de cet angle : vérifie quels côtés utilise {NOM[f]}.') for x, hb in autres.items()]
    etapes = []
    if caches == 'hyp':
        etapes.append(f'Il manque l\'hypoténuse. Avec le théorème de Pythagore : ${co["hyp"]}^2={{{{ab}}}}^2+{{{{ac}}}}^2={E("bc*bc")}$ donc {long(co["hyp"], "{{bc}}")} exactement.')
    elif caches:
        r = 'ab' if caches == 'opp' else 'ac'
        etapes.append(f'Il manque un côté de l\'angle droit. Avec le théorème de Pythagore : ${co[caches]}^2={{{{bc}}}}^2-{{{{{r}}}}}^2={E(f"{VAL[caches]}*{VAL[caches]}")}$ donc {long(co[caches], f"{{{{{VAL[caches]}}}}}")} exactement.')
    etapes += [DEF[f], f'$$\\{f}{hat(noms)}={quotient(f, noms)}={q(f"{{{{{h}}}}}", f"{{{{{d}}}}}")}{{{{if:gcd({h},{d})>1|={simple(h, d).replace("frac", "dfrac")}|}}}}$$']
    hint = (H2[f] if not caches else 'Une des deux longueurs utiles n\'est pas donnée : calcule-la d\'abord avec le théorème de Pythagore.')
    return variation(f'{rect(noms)} On donne :\n\n{donnees}\n\n{triangle(noms, AL, incline, g)}\n\nCalcule $\\{f}{hat(noms)}$ sans arrondir. {FORME}\n\n$\\{f}{hat(noms)}=?$',
                     TRIPLET, [{**case(simple(h, d), faux), 'acceptDecimal': True}], etapes, hint, ['bc <= 60'])


J = [{'u': 1, 'w': 2, 'r': 1}, {'u': 2, 'w': 1, 'r': 0}, {'u': 1, 'w': 3, 'r': 0}, {'u': 3, 'w': 1, 'r': 1}]
modele('O3a-calculer-trois-longueurs', 'Calculer le cosinus, le sinus ou la tangente d\'un angle : cas 1', 'Les trois longueurs sont données.', '3-023',
       [valeur('cos', L1, 0, -1), valeur('sin', L2, 200, 1), valeur('tan', L3, 120, 1)], J[:3], delay=75)
modele('O3b-calculer-avec-pythagore', 'Calculer le cosinus, le sinus ou la tangente d\'un angle : cas 2', 'Deux longueurs données, la troisième avec Pythagore.', '3-023',
       [valeur('cos', L4, 20, -1, 'hyp'), valeur('sin', L1, 180, 1, 'hyp'), valeur('sin', L2, 0, -1, 'opp'), valeur('tan', L5, 250, 1, 'opp')], J, level=2, delay=120)

# --- 4 : choisir ------------------------------------------------------------------------------------------------------
TROIS = ['le cosinus', 'le sinus', 'la tangente']
RANG = {'cos': 0, 'sin': 1, 'tan': 2}


def raisons(f):
    """Un message par mauvais choix."""
    utiles = {'cos': 'le côté adjacent et l\'hypoténuse', 'sin': 'le côté opposé et l\'hypoténuse', 'tan': 'les deux côtés de l\'angle droit'}
    return {RANG[x]: (TROIS[RANG[x]].split()[-1].capitalize() + ' à tort', f'{NOM[x].capitalize()} utilise {utiles[x]}. Ici, les deux côtés en jeu sont {utiles[f]}.') for x in FN if x != f}


def choisir(f, noms, incline, g, connu=None):
    """`connu` : côté connu (on cherche l'autre) ; sans `connu`, les deux côtés sont connus et on cherche l'angle."""
    co = cotes(noms)
    r1, r2 = FN[f]
    if connu:
        cherche = r2 if connu == r1 else r1
        situation = f'On connaît {long(co[connu], "{{k}}")} et ${hat(noms)}={deg("{{b}}")}$ dans ce triangle. On cherche la longueur ${co[cherche]}$ en un seul calcul.'
        variables, al, cond = [var('b', '25..65'), var('k', '4..15')], 'b', ['b != 45']
    else:
        x, y = co[r1], co[r2]
        situation = f'On connaît {long(x, "{{m}}")} et {long(y, "{{n}}")} dans ce triangle. On cherche la mesure de l\'angle ${hat(noms)}$ en un seul calcul.'
        variables, al = [var('m', '4..12'), var('n', '6..15')], {'cos': 'acos(m/n)', 'sin': 'asin(m/n)', 'tan': 'atan(m/n)'}[f] + '*180/\\pi'
        cond = ['m < n', f'{al} >= 25', f'{al} <= 65']
    return qcm(f'{rect(noms)} {situation}\n\n{triangle(noms, al, incline, g)}\n\nPour cela, on utilise :', TROIS, RANG[f], raisons(f), variables,
               [reperer(noms), f'Les deux côtés en jeu sont le {ROLE[r1]} et {"l" + chr(39) if r2 == "hyp" else "le "}{ROLE[r2]}. {DEF[f]}'],
               'Repère les deux côtés dont on parle : hypoténuse, côté adjacent ou côté opposé ? Puis cherche le quotient qui utilise ces deux-là.', cond)


modele('O4a-choisir-pour-une-longueur', 'Choisir entre le cosinus, le sinus et la tangente : cas 1', 'On cherche une longueur.', '3-061', [
    choisir('cos', L1, 15, -1, 'hyp'), choisir('sin', L2, 200, 1, 'hyp'), choisir('tan', L3, 110, 1, 'adj'),
    choisir('cos', L4, 0, -1, 'adj'), choisir('sin', L5, 180, 1, 'opp'), choisir('tan', L6, -40, 1, 'opp')],
    [{'b': 35, 'k': 8}, {'b': 50, 'k': 9}, {'b': 40, 'k': 6}, {'b': 32, 'k': 7}, {'b': 58, 'k': 5}, {'b': 44, 'k': 10}], delay=45)
modele('O4b-choisir-pour-un-angle', 'Choisir entre le cosinus, le sinus et la tangente : cas 2', 'On cherche un angle.', '3-061', [
    choisir('cos', L2, 20, -1), choisir('sin', L1, 180, 1), choisir('tan', L4, 110, 1), choisir('cos', L6, 230, 1), choisir('sin', L3, 0, -1), choisir('tan', L5, -40, 1)],
    [{'m': 6, 'n': 10}, {'m': 5, 'n': 8}, {'m': 7, 'n': 9}, {'m': 8, 'n': 11}, {'m': 9, 'n': 14}, {'m': 6, 'n': 7}], noeud=ANGLE, delay=45)
