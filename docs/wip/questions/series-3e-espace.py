"""Écrit les 21 modèles neufs du chantier series-3e-espace (3e, « Couper un solide : la sphère et
les sections ») dans scripts/questions/3-series-espace/.

Phase 0 validée par David le 2026-12-16 : docs/wip/series-3e-espace-progress.md, section
« Lot des modèles : phase 0 », groupes A à D.

Formes (comme le lot series-3e-probabilites) :
- Cours : marqueur « question de cours » (`options.courseQuestion`) ; vrai/faux en `melanger: non`
  (Vrai = 0, Faux = 1). Les cartes à retourner sont des modèles à part (`courseCard`).
- Méthodes : choix simple de la démarche (bonne proposition écrite en premier, index 0), jamais de
  calcul, ou étapes à ranger (```ranger, `signe: aucun`, ordre affiché relevé par
  scripts/questions/ranger-attendus.ts).
- Applications et Problèmes : une case, trois erreurs prévues, vérifiées sur tous les tirages par ce
  script (aucune ne vaut la bonne réponse, deux erreurs d'une case jamais égales), à la précision
  demandée (arrondi au dixième, au centième, à l'unité).
- Figures : bloc ```solide (boule et sa section, pavé, cylindre coupés).
Énoncés (enonces-redaction.md) : phrase à trou ; aucune consigne commune. Un coup de pouce par
variation, qui ne donne jamais la réponse.

Rangement : chaque modèle sur le nœud de son point (3-018, 3-019 « propriétés » ; 3-020 « sections
planes » ; 3-021 « boule »).

Usage : python3 docs/wip/questions/series-3e-espace.py scripts/questions/3-series-espace
"""
import itertools
import json
import math
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


# ---------------------------------------------------------------------------------------------
# Briques (comme series-3e-probabilites.py)
# ---------------------------------------------------------------------------------------------


def spec(desc, vi, answers, status, variables=None, message=None, violations=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = message
    if violations:
        expected['constraintViolations'] = violations
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def modele(title, noeud, point, level, variations, specs, description, cours=False,
           carte=False, delay=30):
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['3'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if options:
        m['options'] = options
    m.update({'shared': {}, 'variations': variations, 'testSpecs': specs})
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': variables or [],
            'conditions': conditions or [], 'blanks': [{'expectedAnswer': '0'}],
            'correction': {'steps': steps}, 'hint': hint}


def vrai_faux(affirmation, vrai, steps, hint, variables=None):
    return {'statement': affirmation + VRAI_FAUX, 'variables': variables or [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
            'hint': hint}


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + x + '\n' for x in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def variation(enonce, blanks, steps, hint, variables=None, conditions=None):
    return {'statement': enonce, 'variables': variables or [], 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, x in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + x, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


def specs_ranger(vi, juste):
    """`juste` = places dans l'ordre affiché (ranger-attendus.ts)."""
    faux_un = list(juste)
    faux_un[1], faux_un[2] = faux_un[2], faux_un[1]
    out = [spec('Étapes dans l\'ordre', vi, juste, 'correct'),
           spec('Erreur : deuxième et troisième étapes échangées', vi, faux_un, 'incorrect')]
    affiche = [str(k) for k in range(len(juste))]
    if affiche != juste:
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect'))
    return out


def arrondi(x, n=0):
    """Arrondi comme Math.round (demi vers le haut), à n chiffres après la virgule."""
    return math.floor(x * 10 ** n + 0.5) / 10 ** n


def tex(x, n=0):
    """Nombre tel que l'élève le tape : virgule `{,}`, sans zéro inutile."""
    x = arrondi(x, n)
    if x == int(x):
        return str(int(x))
    t = ('%.' + str(n) + 'f') % x
    return t.rstrip('0').replace('.', '{,}')


def verifier(nom, tirages, juste, erreurs):
    """Chaque erreur ≠ bonne réponse, et deux erreurs jamais égales, sur TOUS les tirages retenus.
    Les valeurs sont comparées telles que l'élève les tape (après arrondi)."""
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


MODELES = []
BILAN = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# Ordre affiché des étapes à ranger, relevé par ranger-attendus.ts (None = pas encore relevé)
ORDRES = {
    'M3': ['3', '0', '1', '2'],
}

N_PROP = 'Géométrie > Solides > propriétés'
N_SEC = 'Géométrie > Solides > sections planes'
N_BOULE = 'Grandeurs et mesures > Volumes > boule'
PRIM = r'\textcolor{{{color:primary.0}}}'
PI = r'\pi'


def solide(*lignes):
    return '\n\n```solide\n' + '\n'.join(lignes) + '\n```'


# Triplets (hypoténuse, côté, autre côté) : R² = a² + b²
TRIPLETS = [(5, 4, 3), (5, 3, 4), (10, 8, 6), (10, 6, 8), (13, 12, 5), (13, 5, 12), (17, 15, 8),
            (17, 8, 15)]


def tirage_triplet(noms):
    """Variables t, puis les trois longueurs du triplet n° t, écrites par des {{if}}."""
    out = [var('t', '0..' + str(len(TRIPLETS) - 1))]
    for k, nom in enumerate(noms):
        expr = ''.join('{{if:t==' + str(i) + '|' + str(tr[k]) + '|}}'
                       for i, tr in enumerate(TRIPLETS))
        out.append(var(nom, expr))
    return out


# =============================================================================================
# A. Sphère et boule, 3-018 et 3-019
# =============================================================================================

ajouter('C1-cours-carte-sphere-et-boule', modele(
    'Carte : sphère et boule', N_PROP, '3-018', 1,
    [carte_v(r'Qu\'est-ce que la sphère de centre $O$ et de rayon $r$ ? la boule ? un diamètre ?'
             r' un grand cercle ?'
             + solide('forme: boule 3', 'sommets: O', 'section: 0'),
             [r'La **sphère** de centre $O$ et de rayon $r$ est formée des points $M$ de l\'espace'
              r' tels que $' + PRIM + r'{OM = r}$ : c\'est la « peau » du ballon.',
              r'La **boule** de centre $O$ et de rayon $r$ est formée des points tels que $'
              + PRIM + r'{OM \leqslant r}$ : la sphère et tout son intérieur.',
              r'Un **diamètre** est un segment qui joint deux points de la sphère en passant par'
              r' $O$ : il mesure $2r$.',
              r'Un **grand cercle** est un cercle de la sphère de centre $O$ : il a le même rayon'
              r' $r$ que la sphère (sur la Terre : l\'équateur, un méridien et son opposé).'],
             'La sphère, c\'est la surface ; la boule, c\'est le solide plein.')],
    [], 'Carte de cours : sphère (OM = r), boule (OM ⩽ r), diamètre, grand cercle', cours=True,
    carte=True))

H_C2 = 'La sphère est une surface ; un grand cercle a pour centre le centre de la sphère.'
ajouter('C2-cours-vrai-faux-sphere-et-boule', modele(
    'Cours : vrai ou faux sur la sphère et la boule', N_PROP, '3-019', 1,
    [vrai_faux(r'La sphère de centre $O$ et de rayon $5~\unit{cm}$ contient le point $M$ tel que'
               r' $OM = 2~\unit{cm}$.', False,
               [r'La sphère ne contient que les points situés à $5~\unit{cm}$ de $O$.',
                r'$M$, à $2~\unit{cm}$ de $O$, est dans la **boule**, pas sur la sphère.'], H_C2),
     vrai_faux(r'Un grand cercle d\'une sphère a le même rayon que la sphère.', True,
               [r'Un grand cercle a pour centre le centre de la sphère, et ses points sont sur la'
                r' sphère : son rayon est celui de la sphère.'], H_C2),
     vrai_faux(r'Tout cercle tracé sur une sphère est un grand cercle.', False,
               [r'Sur la Terre, le parallèle de latitude $45^{\circ}$ Nord est un cercle tracé sur'
                r' la sphère, mais son centre n\'est pas le centre de la Terre.',
                r'Il est plus petit que l\'équateur : ce n\'est pas un grand cercle.'], H_C2),
     vrai_faux(r'Un diamètre d\'une sphère mesure le double de son rayon.', True,
               [r'Un diamètre passe par le centre $O$ : il est fait de deux rayons bout à bout.'],
               H_C2)],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, True),
    'Vrai ou faux : la sphère n\'est pas la boule, rayon d\'un grand cercle, un parallèle n\'est pas'
    ' un grand cercle, le diamètre', cours=True))

M_A1_PI_R = ('C\'est la longueur d\'un demi-cercle : la longueur d\'un cercle de rayon $r$ est'
             ' $2 \\pi r$.')
M_A1_AIRE = ('C\'est l\'aire du disque ($\\pi r^2$) : on demande une longueur, celle du cercle,'
             ' $2 \\pi r$.')
M_A1_4PI = 'Tu as pris le diamètre pour le rayon : la longueur est $2 \\pi r$, ou $\\pi$ fois le diamètre.'
M_A1_DEMI = 'C\'est un demi-cercle : la longueur du cercle entier est $\\pi$ fois le diamètre.'
M_A1_2PID = 'Tu as doublé deux fois : la longueur est $\\pi$ fois le diamètre, ou $2 \\pi$ fois le rayon.'
M_A1_AIRE2 = 'C\'est l\'aire du disque : on demande la longueur du cercle, $\\pi$ fois le diamètre.'
ajouter('A1-longueur-d-un-grand-cercle', modele(
    'Longueur d\'un grand cercle', N_PROP, '3-019', 2,
    [variation(r'Une sphère a pour rayon ${{r}}~\unit{cm}$.'
               '\n\nLa longueur d\'un grand cercle de cette sphère est, en valeur exacte,'
               r' $?~\unit{cm}$.',
               [{'expectedAnswer': '{{eval:2*r}}\\pi',
                 'expectedErrors': [
                     erreur('{{r}}\\pi', M_A1_PI_R, 'Demi-cercle'),
                     erreur('{{eval:r^2}}\\pi', M_A1_AIRE, 'Aire du disque'),
                     erreur('{{eval:4*r}}\\pi', M_A1_4PI, 'Diamètre pris pour le rayon')]}],
               [r'Un grand cercle a le même rayon que la sphère : ${{r}}~\unit{cm}$.',
                r'Sa longueur : $2 \times \pi \times {{r}} = ' + PRIM
                + r'{ {{eval:2*r}}\pi~\unit{cm} }$.'],
               'Quel est le rayon d\'un grand cercle ? Comment calcule-t-on la longueur d\'un'
               ' cercle ?',
               [var('r', '3..12')], ['r!=4']),
     variation(r'Un ballon de football est une sphère de diamètre ${{d}}~\unit{cm}$. On trace un'
               r' grand cercle sur ce ballon.'
               '\n\nLa longueur de ce cercle, arrondie au dixième, est $?~\\unit{cm}$.',
               [{'expectedAnswer': '{{eval:round(10*\\pi*d)/10;d}}',
                 'expectedErrors': [
                     erreur('{{eval:round(10*\\pi*d/2)/10;d}}', M_A1_DEMI, 'Demi-cercle'),
                     erreur('{{eval:round(20*\\pi*d)/10;d}}', M_A1_2PID, 'Double du diamètre'),
                     erreur('{{eval:round(10*\\pi*d^2/4)/10;d}}', M_A1_AIRE2, 'Aire du disque')]}],
               [r'Un grand cercle a le même diamètre que la sphère : ${{d}}~\unit{cm}$.',
                r'Sa longueur : $\pi \times {{d}} \approx ' + PRIM
                + r'{ {{eval:round(10*\pi*d)/10;d}}~\unit{cm} }$.'],
               'La longueur d\'un cercle, c\'est $\\pi$ fois son diamètre.',
               [var('d', '20..24')])],
    [],  # specs ajoutées plus bas
    'Longueur d\'un grand cercle d\'une sphère : valeur exacte depuis le rayon, valeur arrondie depuis'
    ' le diamètre (ballon)', delay=60))


# =============================================================================================
# B. Sections du pavé et du cylindre, 3-020
# =============================================================================================

ajouter('C3-cours-carte-sections-pave-cylindre', modele(
    'Carte : sections du pavé et du cylindre', N_SEC, '3-020', 1,
    [carte_v(r'Quelle est la section d\'un pavé droit par un plan parallèle à une face ? d\'un'
             r' cylindre par un plan perpendiculaire à son axe ? parallèle à son axe ?'
             + solide('forme: pave 5 3 3', 'sommets: A B C D E F G H', 'section: parallele dessus 1'),
             [r'**Pavé droit**, plan parallèle à une face : la section est un $' + PRIM
              + r'{\text{rectangle}}$ de mêmes dimensions que cette face.',
              r'**Cylindre**, plan perpendiculaire à son axe : un $' + PRIM
              + r'{\text{disque}}$ de même rayon que la base (on le dessine en ellipse, en'
              r' perspective).',
              r'**Cylindre**, plan parallèle à son axe : un $' + PRIM
              + r'{\text{rectangle}}$ dont un côté est la hauteur du cylindre.'
              + solide('forme: cylindre 2 4', 'sommets: O O\'', 'section: parallele 1')],
             'Imagine qu\'on coupe le solide d\'un coup de couteau, dans la direction donnée.')],
    [], 'Carte de cours : section d\'un pavé parallèlement à une face, d\'un cylindre'
    ' perpendiculairement ou parallèlement à son axe', cours=True, carte=True))

H_C4 = 'Imagine la coupe d\'un coup de couteau : une tranche de cake, une rondelle de saucisson.'
ajouter('C4-cours-vrai-faux-sections-pave-cylindre', modele(
    'Cours : vrai ou faux sur les sections du pavé et du cylindre', N_SEC, '3-020', 1,
    [vrai_faux(r'La section d\'un pavé droit par un plan parallèle à une face est un rectangle'
               r' superposable à cette face.', True,
               [r'Le plan coupe les quatre arêtes perpendiculaires à la face : la section a les'
                r' mêmes dimensions que la face.'], H_C4),
     vrai_faux(r'La section d\'un cylindre par un plan perpendiculaire à son axe est une ellipse.',
               False,
               [r'C\'est un **disque** de même rayon que la base.',
                r'En perspective, on le dessine en ellipse, mais en vraie grandeur c\'est un'
                r' disque.'], H_C4),
     vrai_faux(r'La section d\'un cylindre par un plan parallèle à son axe est un rectangle.', True,
               [r'Deux côtés de la section sont des segments de la surface parallèles à l\'axe,'
                r' de la longueur de la hauteur ; les deux autres sont sur les bases.'], H_C4),
     vrai_faux(r'La section d\'un cylindre par un plan parallèle à son axe a toujours pour largeur'
               r' le diamètre de la base.', False,
               [r'C\'est vrai seulement si le plan passe par l\'axe.',
                r'Plus le plan s\'éloigne de l\'axe, plus le rectangle est étroit.'], H_C4)],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, True) + specs_vf(3, False),
    'Vrai ou faux : section d\'un pavé parallèle à une face, d\'un cylindre perpendiculaire (disque,'
    ' pas ellipse) et parallèle à l\'axe (largeur)', cours=True))

H_M1 = 'Le plan de coupe est parallèle à quoi ? C\'est là que se lisent les dimensions.'
ajouter('M1-methode-dimensions-d-une-section', modele(
    'Méthode : dimensions d\'une section de pavé ou de cylindre', N_SEC, '3-020', 2,
    [choix(r'Le pavé droit $ABCDEFGH$ est coupé par un plan parallèle à la face $ABFE$.'
           + solide('forme: pave 5 3 3', 'sommets: A B C D E F G H', 'section: parallele ABFE 1')
           + '\n\nPour connaître les dimensions de la section, on regarde :',
           r'les dimensions de la face $ABFE$',
           [r'les dimensions de la face $EFGH$', r'la longueur de l\'arête $[AD]$',
            r'la distance entre le plan et la face $ABFE$'],
           [r'La section d\'un pavé par un plan parallèle à une face est superposable à $' + PRIM
            + r'{\text{cette face}}$ : ici $ABFE$, de dimensions $AB$ et $AE$.',
            r'La distance du plan à la face ne change pas les dimensions de la section.'], H_M1),
     choix(r'Un cylindre de rayon $r$ est coupé par un plan parallèle à son axe, à la distance $d$'
           r' de l\'axe.' + solide('forme: cylindre 3 4', 'sommets: O O\'', 'section: parallele 2')
           + '\n\nPour trouver la largeur du rectangle obtenu, on :',
           r'utilise le théorème de Pythagore dans un triangle rectangle de la base',
           [r'prend le diamètre de la base', r'calcule $r - d$', r'ne peut pas la trouver'],
           [r'Dans la base, le centre, le milieu du côté du rectangle et une de ses extrémités'
            r' forment un triangle rectangle d\'hypoténuse $r$.',
            r'On trouve la demi-largeur par $' + PRIM + r'{\text{le théorème de Pythagore}}$,'
            r' puis on la double.',
            r'Le diamètre n\'est la largeur que si le plan passe par l\'axe ($d = 0$).'], H_M1)],
    specs_choix(0, 'la face ABFE', ['EFGH', 'AD', 'distance'])
    + specs_choix(1, 'Pythagore', ['diamètre', 'r − d', 'impossible']),
    'Choisir d\'où viennent les dimensions d\'une section : la face parallèle au plan (pavé),'
    ' Pythagore (cylindre coupé parallèlement à l\'axe)', cours=True, delay=45))

M_A2_AUTRE = 'C\'est l\'aire d\'une autre face : la section est superposable à la face parallèle au plan.'
M_A2_VOL = 'C\'est le volume du pavé : la section est une surface plane, on demande son aire.'
M_A2_PERI = 'C\'est le périmètre de la section : on demande son aire, longueur fois largeur.'
ajouter('A2-aire-de-la-section-d-un-pave', modele(
    'Aire de la section d\'un pavé', N_SEC, '3-020', 2,
    [variation(r'Le pavé droit $ABCDEFGH$ a pour dimensions $AB = {{l}}~\unit{cm}$,'
               r' $BC = {{p}}~\unit{cm}$ et $AE = {{h}}~\unit{cm}$. On le coupe par un plan'
               r' parallèle à la face $ABCD$.'
               + solide('forme: pave {{l}} {{p}} {{h}}', 'sommets: A B C D E F G H',
                        'section: parallele ABCD {{k}}')
               + '\n\nL\'aire de la section est $?~\\unit{cm^2}$.',
               [{'expectedAnswer': '{{eval:l*p}}',
                 'expectedErrors': [
                     erreur('{{eval:l*h}}', M_A2_AUTRE, 'Autre face'),
                     erreur('{{eval:l*p*h}}', M_A2_VOL, 'Volume'),
                     erreur('{{eval:2*(l+p)}}', M_A2_PERI, 'Périmètre')]}],
               [r'La section est un rectangle superposable à la face $ABCD$ : ${{l}}~\unit{cm}$ sur'
                r' ${{p}}~\unit{cm}$.',
                r'Son aire : ${{l}} \times {{p}} = ' + PRIM + r'{ {{eval:l*p}}~\unit{cm^2} }$.'],
               'À quelle face la section est-elle superposable ?',
               [var('l', '4..9'), var('p', '2..7'), var('h', '3..8'), var('k', '1..2')],
               ['l!=p', 'l!=h', 'p!=h', 'k<h', 'l*p!=2*(l+p)', 'l*h!=2*(l+p)']),
     variation(r'Le pavé droit $ABCDEFGH$ a pour dimensions $AB = {{l}}~\unit{cm}$,'
               r' $BC = {{p}}~\unit{cm}$ et $AE = {{h}}~\unit{cm}$. On le coupe par un plan'
               r' parallèle à la face $ABFE$.'
               + solide('forme: pave {{l}} {{p}} {{h}}', 'sommets: A B C D E F G H',
                        'section: parallele ABFE {{k}}')
               + '\n\nL\'aire de la section est $?~\\unit{cm^2}$.',
               [{'expectedAnswer': '{{eval:l*h}}',
                 'expectedErrors': [
                     erreur('{{eval:l*p}}', M_A2_AUTRE, 'Autre face'),
                     erreur('{{eval:l*p*h}}', M_A2_VOL, 'Volume'),
                     erreur('{{eval:2*(l+h)}}', M_A2_PERI, 'Périmètre')]}],
               [r'La section est un rectangle superposable à la face $ABFE$ : ${{l}}~\unit{cm}$ sur'
                r' ${{h}}~\unit{cm}$.',
                r'Son aire : ${{l}} \times {{h}} = ' + PRIM + r'{ {{eval:l*h}}~\unit{cm^2} }$.'],
               'À quelle face la section est-elle superposable ?',
               [var('l', '4..9'), var('p', '2..7'), var('h', '3..8'), var('k', '1..2')],
               ['l!=p', 'l!=h', 'p!=h', 'k<p', 'l*h!=2*(l+h)', 'l*p!=2*(l+h)'])],
    [],  # specs ajoutées plus bas
    'Aire de la section d\'un pavé droit par un plan parallèle à une face (la face du bas, la face de'
    ' devant)', delay=45))

M_A3_DEMI = ('C\'est la moitié de la largeur : Pythagore donne la distance du milieu du côté à son'
             ' extrémité ; double-la.')
M_A3_DIAM = 'C\'est le diamètre : la largeur ne vaut le diamètre que si le plan passe par l\'axe.'
M_A3_PLUS = ('Le rayon est l\'hypoténuse du triangle rectangle : on soustrait les carrés, on ne les'
             ' ajoute pas.')
ajouter('A3-largeur-de-la-section-d-un-cylindre', modele(
    'Largeur de la section d\'un cylindre parallèle à son axe', N_SEC, '3-020', 3,
    [variation(r'Un cylindre de révolution a pour rayon ${{r}}~\unit{cm}$. On le coupe par un plan'
               r' parallèle à son axe, à ${{d}}~\unit{cm}$ de l\'axe : la section est un rectangle.'
               + solide('forme: cylindre {{r}} 12', 'sommets: O O\'', 'section: parallele {{d}}')
               + '\n\nLa largeur de ce rectangle (son côté dans la base) est $?~\\unit{cm}$.',
               [{'expectedAnswer': '{{eval:2*c}}',
                 'expectedErrors': [
                     erreur('{{c}}', M_A3_DEMI, 'Demi-largeur'),
                     erreur('{{eval:2*r}}', M_A3_DIAM, 'Diamètre'),
                     erreur('{{eval:round(20*sqrt(r^2+d^2))/10;d}}', M_A3_PLUS, 'Carrés ajoutés')]}],
               [r'Dans la base, on note $H$ le milieu du côté du rectangle et $M$ une de ses'
                r' extrémités : le triangle $OHM$ est rectangle en $H$, avec $OH = {{d}}$ et'
                r' $OM = {{r}}$ (un rayon).',
                r'Pythagore : $HM^2 = {{r}}^2 - {{d}}^2 = {{eval:r^2-d^2}}$, donc $HM = {{c}}$.',
                r'La largeur est le double : $2 \times {{c}} = ' + PRIM
                + r'{ {{eval:2*c}}~\unit{cm} }$.'],
               'Dans la base, cherche un triangle rectangle dont l\'hypoténuse est un rayon.',
               tirage_triplet(['r', 'c', 'd']))],
    [],  # specs ajoutées plus bas
    'Largeur de la section rectangulaire d\'un cylindre coupé parallèlement à son axe, par le'
    ' théorème de Pythagore dans la base', delay=90))


# =============================================================================================
# C. Section d'une boule, 3-020
# =============================================================================================

ajouter('C5-cours-carte-section-d-une-boule', modele(
    'Carte : section d\'une boule', N_SEC, '3-020', 1,
    [carte_v(r'Une boule de centre $O$ et de rayon $R$ est coupée par un plan à la distance $d$ de'
             r' $O$. Quelle est la section ? Comment trouver son rayon ?'
             + solide('forme: boule 3', 'sommets: O', 'section: 2'),
             [r'Si $d < R$, la section est un $' + PRIM + r'{\text{disque}}$ (la sphère est coupée'
              r' suivant un cercle) ; son centre $H$ est le pied de la perpendiculaire au plan'
              r' passant par $O$.',
              r'Avec $M$ sur le bord de la section, le triangle $OHM$ est rectangle en $H$ :'
              r' $' + PRIM + r'{R^2 = d^2 + r^2}$, où $r = HM$ est le rayon de la section.',
              r'Si $d = 0$, la section est un grand cercle (rayon $R$) ; si $d = R$, un seul'
              r' point ; si $d > R$, le plan ne coupe pas la boule.'],
             'Le rayon de la boule, $OM$, est l\'hypoténuse.')],
    [], 'Carte de cours : section d\'une boule par un plan, triangle OHM rectangle en H, cas d = 0,'
    ' d = R, d > R', cours=True, carte=True))

H_C6 = 'Compare la distance du plan au centre avec le rayon de la boule.'
ajouter('C6-cours-vrai-faux-section-d-une-boule', modele(
    'Cours : vrai ou faux sur la section d\'une boule', N_SEC, '3-020', 1,
    [vrai_faux(r'La section d\'une sphère par un plan est toujours un cercle.', False,
               [r'Un plan à la distance $R$ du centre touche la sphère en un seul point ; plus'
                r' loin, il ne la coupe pas.',
                r'La section n\'est un cercle que si la distance est inférieure au rayon.'], H_C6),
     vrai_faux(r'Plus le plan de coupe est proche du centre de la boule, plus la section est'
               r' grande.', True,
               [r'$r^2 = R^2 - d^2$ : quand $d$ diminue, $r$ augmente.',
                r'La plus grande section passe par le centre : un grand cercle.'], H_C6),
     vrai_faux(r'$O$ est le centre de la boule, $H$ celui de la section, $M$ un point du bord de la'
               r' section. Dans le triangle $OHM$, l\'hypoténuse est le rayon de la boule.', True,
               [r'Le triangle $OHM$ est rectangle en $H$ ; l\'hypoténuse est $[OM]$.',
                r'$M$ est sur la sphère : $OM$ est le rayon de la boule.'], H_C6),
     vrai_faux(r'Un plan situé à $7~\unit{cm}$ du centre d\'une boule de rayon $5~\unit{cm}$ la'
               r' coupe suivant un petit disque.', False,
               [r'$7 > 5$ : le plan passe à l\'extérieur de la boule, il ne la coupe pas.'], H_C6)],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True) + specs_vf(3, False),
    'Vrai ou faux : la section d\'une sphère n\'est pas toujours un cercle, taille selon la distance,'
    ' hypoténuse du triangle OHM, plan trop loin', cours=True))

H_M2 = 'Le triangle $OHM$ est rectangle en $H$ : l\'hypoténuse est le côté opposé à l\'angle droit.'
ajouter('M2-methode-le-triangle-d-une-section-de-boule', modele(
    'Méthode : le triangle rectangle d\'une section de boule', N_SEC, '3-020', 2,
    [choix(r'Une boule de centre $O$ est coupée par un plan ; $H$ est le centre de la section, $M$'
           r' un point de son bord. Le triangle $OHM$ est rectangle en $H$.'
           + solide('forme: boule 3', 'sommets: O', 'section: 2')
           + '\n\nL\'hypoténuse de ce triangle est :',
           r'$[OM]$, un rayon de la boule',
           [r'$[HM]$, un rayon de la section', r'$[OH]$, la distance du plan au centre',
            r'un diamètre de la boule'],
           [r'L\'hypoténuse est opposée à l\'angle droit en $H$ : c\'est $' + PRIM + r'{[OM]}$.',
            r'$M$ est sur la sphère, donc $OM$ est le rayon de la boule.'], H_M2),
     choix(r'Une boule de rayon $R$ est coupée par un plan à la distance $d$ de son centre. On'
           r' cherche le rayon $r$ de la section. On calcule :',
           r'$r^2 = R^2 - d^2$',
           [r'$r^2 = R^2 + d^2$', r'$r = R - d$', r'$r = R$'],
           [r'Pythagore dans $OHM$, d\'hypoténuse $R$ : $R^2 = d^2 + r^2$, donc $' + PRIM
            + r'{r^2 = R^2 - d^2}$.',
            r'On ne soustrait pas les longueurs : ce sont les carrés qui s\'ajoutent.'], H_M2)],
    specs_choix(0, '[OM]', ['[HM]', '[OH]', 'diamètre'])
    + specs_choix(1, 'R² − d²', ['R² + d²', 'R − d', 'R']),
    'Repérer l\'hypoténuse du triangle d\'une section de boule et choisir l\'égalité qui donne le'
    ' rayon de la section', cours=True, delay=45))

ajouter('M3-methode-ranger-rayon-section-boule', modele(
    'Méthode : les étapes pour le rayon d\'une section de boule', N_SEC, '3-020', 2,
    [ranger(r'Une boule de centre $O$ et de rayon $13~\unit{cm}$ est coupée par un plan à'
            r' $5~\unit{cm}$ de son centre. Range les étapes du calcul du rayon de la section.',
            [r'On note $H$ le centre de la section et $M$ un point de son bord : le triangle $OHM$'
             r' est rectangle en $H$.',
             r'Pythagore : $OM^2 = OH^2 + HM^2$.',
             r'On remplace : $13^2 = 5^2 + HM^2$.',
             r'$HM^2 = 169 - 25 = 144$, donc $HM = 12~\unit{cm}$.'],
            [r'On place d\'abord le triangle rectangle, puis on écrit l\'égalité de Pythagore,'
             r' on remplace par les longueurs et on calcule.',
             r'Le rayon de la section est $' + PRIM + r'{12~\unit{cm}}$.'],
            'Avant d\'écrire une égalité de Pythagore, il faut un triangle rectangle.')],
    [],  # specs ajoutées plus bas (ordre affiché)
    'Ranger les étapes du calcul du rayon de la section d\'une boule : triangle rectangle,'
    ' Pythagore, remplacer, calculer', cours=True, delay=60))

M_A4_DIFF = 'On ne soustrait pas les longueurs : le rayon de la boule est l\'hypoténuse, utilise Pythagore.'
M_A4_CARRE = 'C\'est le carré de la distance : prends sa racine carrée.'
M_A4_PLUS = 'Le rayon de la boule est l\'hypoténuse : on soustrait les carrés, $d^2 = R^2 - r^2$.'
ajouter('A4-distance-du-centre-au-plan-de-section', modele(
    'Distance du centre au plan d\'une section de boule', N_SEC, '3-020', 3,
    [variation(r'Une boule de centre $O$ et de rayon ${{R}}~\unit{cm}$ est coupée par un plan : la'
               r' section est un disque de rayon ${{r}}~\unit{cm}$.'
               + solide('forme: boule {{R}}', 'sommets: O', 'section: {{d}}')
               + '\n\nLa distance du centre $O$ au plan est $?~\\unit{cm}$.',
               [{'expectedAnswer': '{{d}}',
                 'expectedErrors': [
                     erreur('{{eval:R-r}}', M_A4_DIFF, 'Rayons soustraits'),
                     erreur('{{eval:R^2-r^2}}', M_A4_CARRE, 'Sans racine'),
                     erreur('{{eval:round(10*sqrt(R^2+r^2))/10;d}}', M_A4_PLUS, 'Carrés ajoutés')]}],
               [r'$H$ centre de la section, $M$ sur son bord : $OHM$ est rectangle en $H$,'
                r' d\'hypoténuse $OM = {{R}}$.',
                r'Pythagore : $OH^2 = {{R}}^2 - {{r}}^2 = {{eval:R^2-r^2}}$.',
                r'$OH = ' + PRIM + r'{ {{d}}~\unit{cm} }$.'],
               'Le centre de la boule, le centre de la section et un point du bord forment un'
               ' triangle rectangle.',
               tirage_triplet(['R', 'r', 'd']))],
    [],  # specs ajoutées plus bas
    'Distance du centre d\'une boule au plan de section, connaissant les deux rayons (Pythagore)',
    delay=90))

R_TERRE = 6370
M_P1_R = 'Ce parallèle n\'est pas un grand cercle : son centre n\'est pas celui de la Terre, son rayon est plus petit.'
M_P1_SIN = ('Dans le triangle rectangle, le rayon du parallèle est le côté adjacent à l\'angle de'
            ' la latitude : c\'est le cosinus.')
M_P1_PROP = ('Le rayon n\'est pas proportionnel à la latitude : utilise le cosinus dans le triangle'
             ' rectangle.')
P1_LAT = ['60', '30']
ajouter('P1-probleme-rayon-d-un-parallele', modele(
    'Problème : le rayon d\'un parallèle terrestre', N_SEC, '3-020', 3,
    [variation(r'On assimile la Terre à une sphère de centre $O$ et de rayon $6\,370~\unit{km}$. Le'
               r' parallèle de latitude $' + lat + r'^{\circ}$ Nord est un cercle de centre $H$,'
               r' sur l\'axe des pôles. Pour un point $M$ de ce parallèle, le triangle $OHM$ est'
               r' rectangle en $H$ et l\'angle $\widehat{OMH}$ mesure $' + lat + r'^{\circ}$.'
               + solide('forme: boule 3', 'sommets: O', 'section: ' + ('2.6' if lat == '60' else '1.5'))
               + '\n\nLe rayon de ce parallèle, arrondi au kilomètre, est $?~\\unit{km}$.',
               [{'expectedAnswer': str(round(R_TERRE * math.cos(math.radians(int(lat))))),
                 'expectedErrors': [
                     erreur(str(R_TERRE), M_P1_R, 'Grand cercle'),
                     erreur(str(round(R_TERRE * math.sin(math.radians(int(lat))))), M_P1_SIN,
                            'Sinus'),
                     erreur(str(round(R_TERRE * int(lat) / 90)), M_P1_PROP, 'Proportion')]}],
               [r'Dans le triangle $OHM$ rectangle en $H$, l\'hypoténuse est $OM = 6\,370~\unit{km}$'
                r' et $HM$ est le côté adjacent à l\'angle $\widehat{OMH}$.',
                r'$HM = 6\,370 \times \cos(' + lat + r'^{\circ}) \approx ' + PRIM + r'{'
                + str(round(R_TERRE * math.cos(math.radians(int(lat))))).replace('', '')
                + r'~\unit{km}}$.'],
               'Dans le triangle rectangle $OHM$, quel côté est le rayon du parallèle ? Quel'
               ' rapport trigonométrique le relie à l\'hypoténuse ?')
     for lat in P1_LAT],
    [],  # specs ajoutées plus bas
    'Rayon d\'un parallèle terrestre (latitude 60° ou 30° Nord) par le cosinus dans le triangle'
    ' OHM', delay=120))

# P2 : bol en demi-boule de rayon R, eau sur une hauteur h ; (R, h) tels que la réponse est entière
P2_COUPLES = [(5, 1), (5, 2), (10, 2), (10, 4), (13, 8)]
P2_R = {5: {1: 3, 2: 4}, 10: {2: 6, 4: 8}, 13: {8: 12}}


def p2_vars():
    out = [var('t', '0..' + str(len(P2_COUPLES) - 1))]
    out.append(var('R', ''.join('{{if:t==' + str(i) + '|' + str(c[0]) + '|}}'
                                for i, c in enumerate(P2_COUPLES))))
    out.append(var('h', ''.join('{{if:t==' + str(i) + '|' + str(c[1]) + '|}}'
                                for i, c in enumerate(P2_COUPLES))))
    out.append(var('s', ''.join('{{if:t==' + str(i) + '|' + str(P2_R[c[0]][c[1]]) + '|}}'
                                for i, c in enumerate(P2_COUPLES))))
    return out


M_P2_H = ('La hauteur d\'eau n\'est pas la distance au centre : le centre de la boule est au niveau'
          ' du bord du bol, la distance est $R - h$.')
M_P2_RH = 'C\'est la distance du centre à la surface de l\'eau : le rayon de la surface vient de Pythagore.'
M_P2_R = 'C\'est le rayon du bol : la surface de l\'eau est plus petite, sauf si le bol est plein.'
P2_ETAPES = [r'Le centre $O$ de la boule est au milieu du bord du bol ; la surface de l\'eau est'
             r' une section de la boule, de centre $H$, à la distance $OH = {{R}} - {{h}} ='
             r' {{eval:R-h}}~\unit{cm}$ de $O$.',
             r'Pour $M$ sur le bord de la surface, $OHM$ est rectangle en $H$ et $OM = {{R}}$ :'
             r' $HM^2 = {{R}}^2 - {{eval:R-h}}^2 = {{eval:R^2-(R-h)^2}}$, donc $HM = {{s}}$.']
ajouter('P2-probleme-surface-de-l-eau-dans-un-bol', modele(
    'Problème : la surface de l\'eau dans un bol', N_SEC, '3-020', 3,
    [variation(r'Un bol a la forme d\'une demi-boule de rayon ${{R}}~\unit{cm}$. On y verse de l\'eau'
               r' sur une hauteur de ${{h}}~\unit{cm}$ (au plus profond).'
               '\n\nLa surface de l\'eau est un disque de rayon $?~\\unit{cm}$.',
               [{'expectedAnswer': '{{s}}',
                 'expectedErrors': [
                     erreur('{{eval:round(10*sqrt(R^2-h^2))/10;d}}', M_P2_H, 'Hauteur prise pour la distance'),
                     erreur('{{eval:R-h}}', M_P2_RH, 'Distance au centre'),
                     erreur('{{R}}', M_P2_R, 'Rayon du bol')]}],
               P2_ETAPES + [r'Le rayon de la surface de l\'eau est $' + PRIM
                            + r'{ {{s}}~\unit{cm} }$.'],
               'Où est le centre de la boule ? À quelle distance de ce centre est la surface de'
               ' l\'eau ?',
               p2_vars()),
     variation(r'Un saladier a la forme d\'une demi-boule de rayon ${{R}}~\unit{cm}$. On y verse de'
               r' l\'eau sur une hauteur de ${{h}}~\unit{cm}$ (au plus profond).'
               '\n\nLa surface de l\'eau est un disque de diamètre $?~\\unit{cm}$.',
               [{'expectedAnswer': '{{eval:2*s}}',
                 'expectedErrors': [
                     erreur('{{eval:round(20*sqrt(R^2-h^2))/10;d}}', M_P2_H, 'Hauteur prise pour la distance'),
                     erreur('{{eval:2*(R-h)}}', M_P2_RH, 'Distance au centre'),
                     erreur('{{eval:2*R}}', M_P2_R, 'Diamètre du saladier')]}],
               P2_ETAPES + [r'Le diamètre de la surface est le double : $2 \times {{s}} = ' + PRIM
                            + r'{ {{eval:2*s}}~\unit{cm} }$.'],
               'Où est le centre de la boule ? À quelle distance de ce centre est la surface de'
               ' l\'eau ?',
               p2_vars())],
    [],  # specs ajoutées plus bas
    'Rayon ou diamètre de la surface de l\'eau dans un bol en demi-boule : la section est à R − h'
    ' du centre', delay=120))


# =============================================================================================
# D. Volume d'une boule, 3-021
# =============================================================================================

ajouter('C7-cours-carte-volume-d-une-boule', modele(
    'Carte : volume d\'une boule', N_BOULE, '3-021', 1,
    [carte_v(r'Quel est le volume d\'une boule de rayon $r$ ?',
             [r'$' + PRIM + r'{V = \dfrac{4}{3} \times \pi \times r^3}$, avec $r$ le **rayon**'
              r' (pas le diamètre).',
              r'Valeur exacte : on garde $\pi$ ($r = 3~\unit{cm}$ : $V = 36\pi~\unit{cm^3}$) ;'
              r' valeur approchée : à la calculatrice ($V \approx 113~\unit{cm^3}$).',
              r'Unités : $\unit{cm^3}$, $\unit{m^3}$… et $1~\unit{L} = 1~\unit{dm^3} ='
              r' 1\,000~\unit{cm^3}$.',
              r'Archimède : la boule occupe les $\dfrac{2}{3}$ du cylindre qui la contient juste.'],
             'Rayon au cube, fois $\\pi$, fois $\\dfrac{4}{3}$.')],
    [], 'Carte de cours : volume d\'une boule, valeur exacte ou approchée, litres, Archimède',
    cours=True, carte=True))

H_C8 = 'Le volume se calcule avec le rayon au cube : $V = \\dfrac{4}{3} \\pi r^3$.'
ajouter('C8-cours-formule-du-volume-d-une-boule', modele(
    'Cours : la formule du volume d\'une boule', N_BOULE, '3-021', 1,
    [choix(r'Le volume d\'une boule de rayon $r$ est :',
           r'$V = \dfrac{4}{3} \pi r^3$',
           [r'$V = 4 \pi r^2$', r'$V = \pi r^3$', r'$V = \dfrac{4}{3} \pi r^2$'],
           [r'$' + PRIM + r'{V = \dfrac{4}{3} \pi r^3}$ : un volume se calcule avec une longueur'
            r' **au cube**.',
            r'$4 \pi r^2$ est l\'aire de la sphère, pas le volume de la boule.'], H_C8),
     vrai_faux(r'Si on double le rayon d\'une boule, son volume est multiplié par $8$.', True,
               [r'Le rayon est au cube : $(2r)^3 = 8r^3$.',
                r'Le volume est donc multiplié par $2^3 = 8$.'], H_C8),
     vrai_faux(r'Le volume d\'une boule de diamètre $d$ est $\dfrac{4}{3} \pi d^3$.', False,
               [r'La formule utilise le **rayon** : $V = \dfrac{4}{3} \pi r^3$ avec'
                r' $r = \dfrac{d}{2}$.',
                r'Avec le diamètre au cube, on trouve un volume $8$ fois trop grand.'], H_C8),
     vrai_faux(r'Une boule occupe les $\dfrac{2}{3}$ du cylindre qui la contient juste (même rayon,'
               r' hauteur égale au diamètre).', True,
               [r'Cylindre : $\pi r^2 \times 2r = 2\pi r^3$. Boule : $\dfrac{4}{3}\pi r^3$.',
                r'$\dfrac{4}{3}\pi r^3 \div 2\pi r^3 = \dfrac{2}{3}$ : c\'est le résultat'
                r' d\'Archimède.'], H_C8)],
    specs_choix(0, '4/3 π r³', ['4 π r²', 'π r³', '4/3 π r²'])
    + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, True),
    'La formule du volume d\'une boule ; vrai ou faux : rayon doublé (× 8), le diamètre n\'est pas'
    ' le rayon, Archimède', cours=True))

H_M4 = 'La formule demande le rayon, et donne un volume dans l\'unité de longueur au cube.'
ajouter('M4-methode-avant-et-apres-la-formule', modele(
    'Méthode : avant et après la formule du volume d\'une boule', N_BOULE, '3-021', 2,
    [choix(r'On connaît le **diamètre** d\'une boule et on veut son volume. Avant d\'appliquer la'
           r' formule, on :',
           r'divise le diamètre par $2$ pour avoir le rayon',
           [r'met le diamètre au cube', r'multiplie le diamètre par $2$',
            r'ne fait rien : la formule marche avec le diamètre'],
           [r'La formule $V = \dfrac{4}{3} \pi r^3$ utilise le **rayon** : $' + PRIM
            + r'{r = d \div 2}$.'], H_M4),
     choix(r'Pour calculer le volume d\'une **demi-boule** de rayon $r$, on :',
           r'calcule le volume de la boule, puis on le divise par $2$',
           [r'divise le rayon par $2$, puis on applique la formule',
            r'applique la formule sans rien changer',
            r'calcule le volume de la boule, puis on le divise par $4$'],
           [r'Une demi-boule est la moitié de la boule : $' + PRIM
            + r'{V = \dfrac{4}{3} \pi r^3 \div 2}$.',
            r'Diviser le rayon par $2$ donnerait une boule $8$ fois plus petite.'], H_M4),
     choix(r'Le rayon d\'une boule est donné en centimètres et on demande son volume en litres.'
           r' On :',
           r'calcule le volume en $\unit{cm^3}$, puis on divise par $1\,000$',
           [r'calcule le volume en $\unit{cm^3}$, puis on multiplie par $1\,000$',
            r'calcule le volume en $\unit{cm^3}$, puis on divise par $100$',
            r'n\'a rien à convertir'],
           [r'$1~\unit{L} = 1~\unit{dm^3} = 1\,000~\unit{cm^3}$ : $' + PRIM
            + r'{\text{on divise par } 1\,000}$.'], H_M4)],
    specs_choix(0, 'diviser par 2', ['au cube', 'fois 2', 'rien'])
    + specs_choix(1, 'volume ÷ 2', ['rayon ÷ 2', 'rien', '÷ 4'])
    + specs_choix(2, '÷ 1 000', ['× 1 000', '÷ 100', 'rien']),
    'Choisir ce qu\'on fait avant ou après la formule : diamètre → rayon, demi-boule, conversion'
    ' en litres', cours=True, delay=45))

M_A5_NC = 'C\'est le volume en $\\unit{cm^3}$ : convertis-le en litres, $1~\\unit{L} = 1\\,000~\\unit{cm^3}$.'
M_A5_100 = 'Un litre vaut $1\\,000~\\unit{cm^3}$, pas $100$ : divise par $1\\,000$.'
M_A5_AIRE = 'Tu as calculé avec $4 \\pi r^2$, l\'aire de la sphère : le volume est $\\dfrac{4}{3} \\pi r^3$.'
M_A5_NC2 = 'C\'est le volume en $\\unit{mm^3}$ : convertis-le en $\\unit{cm^3}$, $1~\\unit{cm^3} = 1\\,000~\\unit{mm^3}$.'
M_A5_1002 = 'Un $\\unit{cm^3}$ vaut $1\\,000~\\unit{mm^3}$, pas $100$ : divise par $1\\,000$.'
ajouter('A5-volume-d-une-boule-en-litres', modele(
    'Volume d\'une boule en litres ou en cm³', N_BOULE, '3-021', 2,
    [variation(r'Une boule de bowling a pour rayon ${{r}}~\unit{cm}$.'
               '\n\nSon volume, arrondi au dixième de litre, est $?~\\unit{L}$.',
               [{'expectedAnswer': '{{eval:round(4*\\pi*r^3/300)/10;d}}',
                 'expectedErrors': [
                     erreur('{{eval:round(4*\\pi*r^3/3);d}}', M_A5_NC, 'Non converti'),
                     erreur('{{eval:round(4*\\pi*r^3/30)/10;d}}', M_A5_100, 'Divisé par 100'),
                     erreur('{{eval:round(4*\\pi*r^2/100)/10;d}}', M_A5_AIRE, 'Aire de la sphère')]}],
               [r'$V = \dfrac{4}{3} \times \pi \times {{r}}^3 \approx'
                r' {{eval:round(4*\pi*r^3/3);d}}~\unit{cm^3}$.',
                r'$1~\unit{L} = 1\,000~\unit{cm^3}$ : $V \approx ' + PRIM
                + r'{ {{eval:round(4*\pi*r^3/300)/10;d}}~\unit{L} }$.'],
               'Calcule d\'abord le volume en $\\unit{cm^3}$. Combien de $\\unit{cm^3}$ dans un'
               ' litre ?',
               [var('r', '8..13')]),
     variation(r'Une bille a pour rayon ${{r}}~\unit{mm}$.'
               '\n\nSon volume, arrondi au centième, est $?~\\unit{cm^3}$.',
               [{'expectedAnswer': '{{eval:round(4*\\pi*r^3/30)/100;d}}',
                 'expectedErrors': [
                     erreur('{{eval:round(4*\\pi*r^3/3);d}}', M_A5_NC2, 'Non converti'),
                     erreur('{{eval:round(4*\\pi*r^3/3)/100;d}}', M_A5_1002, 'Divisé par 100'),
                     erreur('{{eval:round(4*\\pi*r^2/10)/100;d}}', M_A5_AIRE, 'Aire de la sphère')]}],
               [r'$V = \dfrac{4}{3} \times \pi \times {{r}}^3 \approx'
                r' {{eval:round(4*\pi*r^3/3);d}}~\unit{mm^3}$.',
                r'$1~\unit{cm^3} = 1\,000~\unit{mm^3}$ : $V \approx ' + PRIM
                + r'{ {{eval:round(4*\pi*r^3/30)/100;d}}~\unit{cm^3} }$.'],
               'Calcule d\'abord le volume en $\\unit{mm^3}$. Combien de $\\unit{mm^3}$ dans un'
               ' $\\unit{cm^3}$ ?',
               [var('r', '6..12')])],
    [],  # specs ajoutées plus bas
    'Volume d\'une boule avec conversion : en litres depuis un rayon en cm, en cm³ depuis un rayon'
    ' en mm', delay=90))

M_P3_HAUT = ('On ne peut pas servir une boule incomplète : on garde la partie entière du quotient,'
             ' sans arrondir au-dessus.')
M_P3_43 = 'Tu as oublié le $\\dfrac{4}{3}$ de la formule : le volume d\'une boule est $\\dfrac{4}{3} \\pi r^3$.'
M_P3_D = ('Tu as mis le diamètre au cube : le volume d\'une boule se calcule avec le rayon,'
          ' $\\dfrac{4}{3} \\pi r^3$.')
ajouter('P3-probleme-combien-de-boules-de-glace', modele(
    'Problème : combien de boules de glace ?', N_BOULE, '3-021', 3,
    [variation(r'Un bac de glace a la forme d\'un pavé droit de ${{L}}~\unit{cm}$ sur ${{l}}~\unit{cm}$'
               r' sur ${{h}}~\unit{cm}$. Le glacier sert des boules de rayon ${{r}}~\unit{cm}$.'
               '\n\nAvec ce bac, il peut servir au plus $?$ boules entières.',
               [{'expectedAnswer': '{{eval:floor(3*L*l*h/(4*\\pi*r^3))}}',
                 'expectedErrors': [
                     erreur('{{eval:floor(3*L*l*h/(4*\\pi*r^3))+1}}', M_P3_HAUT, 'Arrondi au-dessus'),
                     erreur('{{eval:floor(L*l*h/(\\pi*r^3))}}', M_P3_43, 'Sans 4/3'),
                     erreur('{{eval:floor(3*L*l*h/(32*\\pi*r^3))}}', M_P3_D, 'Diamètre au cube')]}],
               [r'Bac : ${{L}} \times {{l}} \times {{h}} = {{eval:L*l*h}}~\unit{cm^3}$.',
                r'Une boule : $\dfrac{4}{3} \times \pi \times {{r}}^3 \approx'
                r' {{eval:round(40*\pi*r^3/3)/10;d}}~\unit{cm^3}$.',
                r'${{eval:L*l*h}} \div {{eval:round(40*\pi*r^3/3)/10;d}} \approx'
                r' {{eval:round(30*L*l*h/(4*\pi*r^3))/10;d}}$ : $' + PRIM
                + r'{ {{eval:floor(3*L*l*h/(4*\pi*r^3))}} }$ boules entières.'],
               'Combien de fois le volume d\'une boule tient-il dans le volume du bac ?',
               [var('L', '20|24|30'), var('l', '12|15'), var('h', '8|10'),
                var('r', '3|4')],
               ['3*L*l*h/(4*\\pi*r^3)-floor(3*L*l*h/(4*\\pi*r^3))>0.05', '3*L*l*h/(4*\\pi*r^3)-floor(3*L*l*h/(4*\\pi*r^3))<0.95']),
     variation(r'Un pot de glace est un cylindre de rayon ${{R}}~\unit{cm}$ et de hauteur'
               r' ${{H}}~\unit{cm}$. On sert des boules de rayon ${{r}}~\unit{cm}$.'
               '\n\nAvec ce pot, on peut servir au plus $?$ boules entières.',
               [{'expectedAnswer': '{{eval:floor(3*R^2*H/(4*r^3))}}',
                 'expectedErrors': [
                     erreur('{{eval:floor(3*R^2*H/(4*r^3))+1}}', M_P3_HAUT, 'Arrondi au-dessus'),
                     erreur('{{eval:floor(R^2*H/r^3)}}', M_P3_43, 'Sans 4/3'),
                     erreur('{{eval:floor(3*R^2*H/(32*r^3))}}', M_P3_D, 'Diamètre au cube')]}],
               [r'Pot : $\pi \times {{R}}^2 \times {{H}} = {{eval:R^2*H}}\pi~\unit{cm^3}$.',
                r'Une boule : $\dfrac{4}{3} \times \pi \times {{r}}^3 ='
                r' \dfrac{ {{eval:4*r^3}} }{3}\pi~\unit{cm^3}$.',
                r'${{eval:R^2*H}}\pi \div \dfrac{ {{eval:4*r^3}} }{3}\pi \approx'
                r' {{eval:round(30*R^2*H/(4*r^3))/10;d}}$ : $' + PRIM
                + r'{ {{eval:floor(3*R^2*H/(4*r^3))}} }$ boules entières.'],
               'Combien de fois le volume d\'une boule tient-il dans le volume du pot ?',
               [var('R', '6|7|8'), var('H', '10|12|15'), var('r', '2|3')],
               ['3*R^2*H/(4*r^3)-floor(3*R^2*H/(4*r^3))>0.05', '3*R^2*H/(4*r^3)-floor(3*R^2*H/(4*r^3))<0.95'])],
    [],  # specs ajoutées plus bas
    'Nombre de boules de glace de rayon donné dans un bac en pavé ou un pot cylindrique (partie'
    ' entière du quotient des volumes)', delay=120))

M_P4_VOL = ('C\'est le volume de la bille : on demande de combien le niveau monte, une hauteur'
            ' (volume ÷ aire de la base du verre).')
M_P4_R = 'Divise par l\'aire de la base du verre, $\\pi R^2$ : le rayon du verre est au carré.'
M_P4_PI = ('Tu as divisé le volume par $R^2$ au lieu de $\\pi R^2$ : l\'aire de la base du verre'
           ' contient $\\pi$, qui se simplifie avec celui du volume.')
ajouter('P4-probleme-l-eau-monte-dans-le-verre', modele(
    'Problème : l\'eau monte dans le verre', N_BOULE, '3-021', 3,
    [variation(r'Un verre cylindrique de rayon ${{R}}~\unit{cm}$ contient de l\'eau. On y plonge une'
               r' bille de rayon ${{r}}~\unit{cm}$, qui coule au fond et est entièrement recouverte.'
               '\n\nLe niveau de l\'eau monte de $?~\\unit{cm}$ (arrondi au dixième).',
               [{'expectedAnswer': '{{eval:round(40*r^3/(3*R^2))/10;d}}',
                 'expectedErrors': [
                     erreur('{{eval:round(40*\\pi*r^3/3)/10;d}}', M_P4_VOL, 'Volume de la bille'),
                     erreur('{{eval:round(40*r^3/(3*R))/10;d}}', M_P4_R, 'Rayon sans carré'),
                     erreur('{{eval:round(40*\\pi*r^3/(3*R^2))/10;d}}', M_P4_PI, 'Pi gardé')]}],
               [r'L\'eau monte du volume de la bille : $\dfrac{4}{3} \pi \times {{r}}^3 ='
                r' \dfrac{ {{eval:4*r^3}} }{3}\pi~\unit{cm^3}$.',
                r'Ce volume forme un cylindre de base $\pi \times {{R}}^2 = {{eval:R^2}}\pi~\unit{cm^2}$.',
                r'Hausse : $\dfrac{ {{eval:4*r^3}} }{3}\pi \div {{eval:R^2}}\pi \approx' + PRIM
                + r'{ {{eval:round(40*r^3/(3*R^2))/10;d}}~\unit{cm} }$.'],
               'Le volume de la bille devient un cylindre d\'eau de même base que le verre :'
               ' quelle est sa hauteur ?',
               [var('R', '4..6'), var('r', '2..3')], ['r<R'])],
    [],  # specs ajoutées plus bas
    'Hausse du niveau de l\'eau dans un verre cylindrique quand on y plonge une bille (volume ÷ aire'
    ' de la base)', delay=120))


# =============================================================================================
# Vérification des erreurs prévues sur TOUS les tirages, et specs calculées
# =============================================================================================

PIv = math.pi

# A1 v0 : r ∈ 3..12 (réponses en multiples de π : on compare les coefficients)
verifier('A1 v0', (t for t in produit(r=range(3, 13)) if t['r'] != 4), lambda t: 2 * t['r'],
         [('πr', lambda t: t['r']), ('πr²', lambda t: t['r'] ** 2), ('4πr', lambda t: 4 * t['r'])])
# A1 v1 : d ∈ 20..24, au dixième
verifier('A1 v1', produit(d=range(20, 25)), lambda t: arrondi(PIv * t['d'], 1),
         [('demi', lambda t: arrondi(PIv * t['d'] / 2, 1)),
          ('double', lambda t: arrondi(2 * PIv * t['d'], 1)),
          ('aire', lambda t: arrondi(PIv * t['d'] ** 2 / 4, 1))])


def a2_tirages(face):
    for t in produit(l=range(4, 10), p=range(2, 8), h=range(3, 9), k=range(1, 3)):
        l, p, h, k = t['l'], t['p'], t['h'], t['k']
        if l == p or l == h or p == h:
            continue
        if face == 0 and (k >= h or l * p == 2 * (l + p) or l * h == 2 * (l + p)):
            continue
        if face == 1 and (k >= p or l * h == 2 * (l + h) or l * p == 2 * (l + h)):
            continue
        yield t


verifier('A2 v0', a2_tirages(0), lambda t: t['l'] * t['p'],
         [('autre face', lambda t: t['l'] * t['h']), ('volume', lambda t: t['l'] * t['p'] * t['h']),
          ('périmètre', lambda t: 2 * (t['l'] + t['p']))])
verifier('A2 v1', a2_tirages(1), lambda t: t['l'] * t['h'],
         [('autre face', lambda t: t['l'] * t['p']), ('volume', lambda t: t['l'] * t['p'] * t['h']),
          ('périmètre', lambda t: 2 * (t['l'] + t['h']))])
# A3 : triplets (r, c, d), largeur 2c
verifier('A3', [{'r': a, 'c': b, 'd': c} for a, b, c in TRIPLETS], lambda t: 2 * t['c'],
         [('demi', lambda t: t['c']), ('diamètre', lambda t: 2 * t['r']),
          ('carrés ajoutés', lambda t: arrondi(2 * math.hypot(t['r'], t['d']), 1))])
# A4 : triplets (R, r, d), réponse d
verifier('A4', [{'R': a, 'r': b, 'd': c} for a, b, c in TRIPLETS], lambda t: t['d'],
         [('R − r', lambda t: t['R'] - t['r']), ('d²', lambda t: t['R'] ** 2 - t['r'] ** 2),
          ('carrés ajoutés', lambda t: arrondi(math.hypot(t['R'], t['r']), 1))])
# P1 : deux latitudes
for lat in P1_LAT:
    a = math.radians(int(lat))
    verifier('P1 ' + lat, [{}], lambda t: round(R_TERRE * math.cos(a)),
             [('R', lambda t: R_TERRE), ('sin', lambda t: round(R_TERRE * math.sin(a))),
              ('proportion', lambda t: round(R_TERRE * int(lat) / 90))])
# P2 : couples (R, h)
T_P2 = [{'R': R, 'h': h, 's': P2_R[R][h]} for R, h in P2_COUPLES]
for k, coef in ((0, 1), (1, 2)):
    verifier('P2 v' + str(k), T_P2, lambda t: coef * t['s'],
             [('hauteur', lambda t: arrondi(coef * math.sqrt(t['R'] ** 2 - t['h'] ** 2), 1)),
              ('distance', lambda t: coef * (t['R'] - t['h'])), ('rayon', lambda t: coef * t['R'])])
for R, h in P2_COUPLES:
    assert P2_R[R][h] ** 2 == R ** 2 - (R - h) ** 2, (R, h)
# A5 v0 : r ∈ 8..13 cm → L au dixième ; v1 : r ∈ 6..12 mm → cm³ au centième
verifier('A5 v0', produit(r=range(8, 14)), lambda t: arrondi(4 * PIv * t['r'] ** 3 / 3000, 1),
         [('non converti', lambda t: arrondi(4 * PIv * t['r'] ** 3 / 3)),
          ('÷ 100', lambda t: arrondi(4 * PIv * t['r'] ** 3 / 300, 1)),
          ('aire', lambda t: arrondi(4 * PIv * t['r'] ** 2 / 1000, 1))])
verifier('A5 v1', produit(r=range(6, 13)), lambda t: arrondi(4 * PIv * t['r'] ** 3 / 3000, 2),
         [('non converti', lambda t: arrondi(4 * PIv * t['r'] ** 3 / 3)),
          ('÷ 100', lambda t: arrondi(arrondi(4 * PIv * t['r'] ** 3 / 3) / 100, 2)),
          ('aire', lambda t: arrondi(4 * PIv * t['r'] ** 2 / 1000, 2))])


def frac(x):
    return x - math.floor(x)


def p3_v0():
    for t in produit(L=[20, 24, 30], l=[12, 15], h=[8, 10], r=[3, 4]):
        q = 3 * t['L'] * t['l'] * t['h'] / (4 * PIv * t['r'] ** 3)
        if 0.05 < frac(q) < 0.95:
            yield t


def p3_v1():
    for t in produit(R=[6, 7, 8], H=[10, 12, 15], r=[2, 3]):
        q = 3 * t['R'] ** 2 * t['H'] / (4 * t['r'] ** 3)
        if 0.05 < frac(q) < 0.95:
            yield t


V_BAC = lambda t: t['L'] * t['l'] * t['h']
verifier('P3 v0', p3_v0(), lambda t: math.floor(3 * V_BAC(t) / (4 * PIv * t['r'] ** 3)),
         [('au-dessus', lambda t: math.floor(3 * V_BAC(t) / (4 * PIv * t['r'] ** 3)) + 1),
          ('sans 4/3', lambda t: math.floor(V_BAC(t) / (PIv * t['r'] ** 3))),
          ('diamètre', lambda t: math.floor(3 * V_BAC(t) / (32 * PIv * t['r'] ** 3)))])
verifier('P3 v1', p3_v1(), lambda t: math.floor(3 * t['R'] ** 2 * t['H'] / (4 * t['r'] ** 3)),
         [('au-dessus', lambda t: math.floor(3 * t['R'] ** 2 * t['H'] / (4 * t['r'] ** 3)) + 1),
          ('sans 4/3', lambda t: math.floor(t['R'] ** 2 * t['H'] / t['r'] ** 3)),
          ('diamètre', lambda t: math.floor(3 * t['R'] ** 2 * t['H'] / (32 * t['r'] ** 3)))])
# P4 : R ∈ 3..5, r ∈ 1..2
verifier('P4', produit(R=range(4, 7), r=range(2, 4)), lambda t: arrondi(4 * t['r'] ** 3 / (3 * t['R'] ** 2), 1),
         [('volume', lambda t: arrondi(4 * PIv * t['r'] ** 3 / 3, 1)),
          ('rayon', lambda t: arrondi(4 * t['r'] ** 3 / (3 * t['R']), 1)),
          ('pi gardé', lambda t: arrondi(4 * PIv * t['r'] ** 3 / (3 * t['R'] ** 2), 1))])
print('Erreurs vérifiées :', ', '.join(f'{n} ({k})' for n, k in BILAN))


# Specs des cases : bonne réponse et chaque erreur, sur un tirage fixé
def specs_case(vi, variables, juste, erreurs):
    """erreurs : (réponse tapée, message, description)."""
    out = [spec('Bonne réponse', vi, juste, 'correct', variables)]
    for rep, msg, desc in erreurs:
        out.append(spec('Erreur : ' + desc, vi, rep, 'incorrect', variables, msg))
    return out


def poser_specs(nom, specs):
    dict(MODELES)[nom]['testSpecs'] = specs


poser_specs('A1-longueur-d-un-grand-cercle',
            specs_case(0, {'r': 5}, '10\\pi', [('5\\pi', M_A1_PI_R, 'demi-cercle'),
                                                ('25\\pi', M_A1_AIRE, 'aire'),
                                                ('20\\pi', M_A1_4PI, 'diamètre')])
            + specs_case(1, {'d': 22}, tex(PIv * 22, 1),
                         [(tex(PIv * 11, 1), M_A1_DEMI, 'demi-cercle'),
                          (tex(PIv * 44, 1), M_A1_2PID, 'double'),
                          (tex(PIv * 121, 1), M_A1_AIRE2, 'aire')]))
V_A2 = {'l': 6, 'p': 4, 'h': 5, 'k': 1}
poser_specs('A2-aire-de-la-section-d-un-pave',
            specs_case(0, V_A2, '24', [('30', M_A2_AUTRE, 'autre face'), ('120', M_A2_VOL, 'volume'),
                                        ('20', M_A2_PERI, 'périmètre')])
            + specs_case(1, V_A2, '30', [('24', M_A2_AUTRE, 'autre face'), ('120', M_A2_VOL, 'volume'),
                                          ('22', M_A2_PERI, 'périmètre')]))
poser_specs('A3-largeur-de-la-section-d-un-cylindre',
            specs_case(0, {'t': 2}, '16', [('8', M_A3_DEMI, 'demi-largeur'), ('20', M_A3_DIAM, 'diamètre'),
                                            (tex(2 * math.hypot(10, 6), 1), M_A3_PLUS, 'carrés ajoutés')]))
poser_specs('A4-distance-du-centre-au-plan-de-section',
            specs_case(0, {'t': 4}, '5', [('1', M_A4_DIFF, 'rayons soustraits'), ('25', M_A4_CARRE, 'sans racine'),
                                           (tex(math.hypot(13, 12), 1), M_A4_PLUS, 'carrés ajoutés')]))
poser_specs('P1-probleme-rayon-d-un-parallele',
            specs_case(0, {}, '3185', [('6370', M_P1_R, 'grand cercle'), ('5517', M_P1_SIN, 'sinus'),
                                        ('4247', M_P1_PROP, 'proportion')])
            + specs_case(1, {}, '5517', [('6370', M_P1_R, 'grand cercle'), ('3185', M_P1_SIN, 'sinus'),
                                          ('2123', M_P1_PROP, 'proportion')]))
poser_specs('P2-probleme-surface-de-l-eau-dans-un-bol',
            specs_case(0, {'t': 3}, '8', [(tex(math.sqrt(84), 1), M_P2_H, 'hauteur'), ('6', M_P2_RH, 'distance'),
                                           ('10', M_P2_R, 'rayon du bol')])
            + specs_case(1, {'t': 0}, '6', [(tex(2 * math.sqrt(24), 1), M_P2_H, 'hauteur'), ('8', M_P2_RH, 'distance'),
                                             ('10', M_P2_R, 'diamètre')]))
poser_specs('A5-volume-d-une-boule-en-litres',
            specs_case(0, {'r': 11}, tex(4 * PIv * 1331 / 3000, 1),
                       [(tex(4 * PIv * 1331 / 3), M_A5_NC, 'non converti'),
                        (tex(4 * PIv * 1331 / 300, 1), M_A5_100, '÷ 100'),
                        (tex(4 * PIv * 121 / 1000, 1), M_A5_AIRE, 'aire')])
            + specs_case(1, {'r': 8}, tex(4 * PIv * 512 / 3000, 2),
                         [(tex(4 * PIv * 512 / 3), M_A5_NC2, 'non converti'),
                          (tex(arrondi(4 * PIv * 512 / 3) / 100, 2), M_A5_1002, '÷ 100'),
                          (tex(4 * PIv * 64 / 1000, 2), M_A5_AIRE, 'aire')]))
V_P3 = {'L': 30, 'l': 15, 'h': 10, 'r': 4}
q3 = 3 * 4500 / (4 * PIv * 64)
V_P3b = {'R': 7, 'H': 12, 'r': 3}
poser_specs('P3-probleme-combien-de-boules-de-glace',
            specs_case(0, V_P3, str(math.floor(q3)),
                       [(str(math.floor(q3) + 1), M_P3_HAUT, 'au-dessus'),
                        (str(math.floor(4500 / (PIv * 64))), M_P3_43, 'sans 4/3'),
                        (str(math.floor(3 * 4500 / (32 * PIv * 64))), M_P3_D, 'diamètre')])
            + specs_case(1, V_P3b, str(math.floor(3 * 49 * 12 / 108)),
                         [(str(math.floor(3 * 49 * 12 / 108) + 1), M_P3_HAUT, 'au-dessus'),
                          (str(math.floor(49 * 12 / 27)), M_P3_43, 'sans 4/3'),
                          (str(math.floor(3 * 49 * 12 / (32 * 27))), M_P3_D, 'diamètre')]))
poser_specs('P4-probleme-l-eau-monte-dans-le-verre',
            specs_case(0, {'R': 4, 'r': 2}, tex(32 / 48, 1),
                       [(tex(4 * PIv * 8 / 3, 1), M_P4_VOL, 'volume'), (tex(32 / 12, 1), M_P4_R, 'rayon'),
                        (tex(PIv * 32 / 48, 1), M_P4_PI, 'pi gardé')]))

if ORDRES['M3']:
    dict(MODELES)['M3-methode-ranger-rayon-section-boule']['testSpecs'] = specs_ranger(0, ORDRES['M3'])


def sans_barre(x):
    """`\\'` des chaînes brutes → apostrophe simple."""
    if isinstance(x, str):
        return x.replace("\\'", "'")
    if isinstance(x, list):
        return [sans_barre(y) for y in x]
    if isinstance(x, dict):
        return {k: sans_barre(v) for k, v in x.items()}
    return x


def ecrire(nom, m):
    m = sans_barre(m)
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
    # Garder l'id écrit en tête par create-questions --publier, s'il existe
    if os.path.exists(chemin):
        with open(chemin, encoding='utf-8') as f:
            ancien = json.load(f)
        if 'id' in ancien:
            m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
