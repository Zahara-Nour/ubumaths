"""Écrit les 19 modèles neufs du chantier series-3e-vecteurs (3e, « Décrire un glissement : translations et
vecteurs ») dans scripts/questions/3-series-vecteurs/.

Phase 0 validée par David le 2026-12-14 : docs/wip/series-3e-vecteurs-progress.md, section « Lot des
modèles : phase 0 », groupes A à D.

Formes (comme le lot series-3e-equations) :
- Cours : marqueur « question de cours » (`options.courseQuestion`) ; vrai/faux en `melanger: non`
  (Vrai = 0, Faux = 1). Les cartes à retourner sont des modèles à part (`courseCard`).
- Méthodes : choix simple de la démarche (bonne proposition écrite en premier, index 0), sans
  construction ni calcul.
- Cases à écrire : coordonnées de points, distance, nombre de carreaux ; trois erreurs prévues par
  case ; les conditions des variations écartent tout tirage où une erreur vaut la bonne réponse.
Un coup de pouce par variation, qui ne donne jamais la réponse.

Écart à la phase 0 : P3 v1 (robot) a deux cases (vers la droite, vers le haut), pas une : une seule
case laissait la moitié des données sans usage.

Rangement = nœud du point (arbre en prod, 2026-12-14) : 3-024 → « Translations » (P1 → « frises et
pavages ») ; 3-025 → « égalité de vecteurs » ; 3-026, 3-027 → « somme et relation de Chasles ».

Usage : python3 docs/wip/questions/series-3e-vecteurs.py scripts/questions/3-series-vecteurs
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
PRIM = r'\textcolor{{{color:primary.0}}}'


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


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
    return {'statement': enonce + bloc,
            'variables': [{'name': n, 'expression': e} for n, e in (variables or [])],
            'conditions': conditions or [],
            'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps}, 'hint': hint}


def vrai_faux(affirmation, vrai, steps, hint):
    return {'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
            'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None):
    c = {'expectedAnswer': attendue}
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def var(enonce, blanks, steps, hint, variables, conditions=None):
    """Variation à variables tirées : [(nom, expression)]."""
    return {'statement': enonce,
            'variables': [{'name': n, 'expression': e} for n, e in variables],
            'conditions': conditions or [], 'blanks': blanks,
            'correction': {'steps': steps}, 'hint': hint}


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct'),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect')]


def selon(nom_var, valeurs):
    """Expression qui vaut valeurs[k] quand la variable vaut k (configurations finies)."""
    return ''.join('{{if:' + nom_var + '==' + str(k) + '|' + str(v) + '|}}'
                   for k, v in enumerate(valeurs))


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


def c(contenu):
    return PRIM + '{' + contenu + '}'


def vec(ab):
    return r'\overrightarrow{' + ab + '}'


N_TR = 'Géométrie > Translations'
N_PAV = 'Géométrie > Translations > frises et pavages'
N_EGA = 'Géométrie > Vecteurs > égalité de vecteurs'
N_SOM = 'Géométrie > Vecteurs > somme et relation de Chasles'

REPERE = 'axes: oui\ngrille: 1\ngraduations: 1 ; 1\ntaille: moyenne\n'


# =============================================================================================
# A. Translation (3-024)
# =============================================================================================

ajouter('C1-cours-carte-translation', modele(
    'Cours : la translation et le parallélogramme', N_TR, '3-024', 1,
    [carte_v('Qu\'est-ce que l\'image d\'un point $M$ par la **translation qui transforme $A$ en $B$** ?',
             [r'C\'est le point $M\'$ tel que **$ABM\'M$ est un parallélogramme** (aplati si $M$ est sur'
              r' la droite $(AB)$). Attention à l\'ordre des sommets : $A$, $B$, puis $M\'$, puis $M$.'
              '\n\n```figure\nfenetre: 0 ; 8 ; 0 ; 6\ngrille: 1\ndescription: Le parallélogramme ABM\'M'
              ' et les flèches de A vers B et de M vers M\'.\n---\nA = point(1, 1, etiquette="bas")\n'
              'B = point(5, 2, etiquette="bas")\nM = point(2, 4, etiquette="haut")\n'
              'M\' = point(6, 5, etiquette="haut")\nvecteur(A, B)\nvecteur(M, M\')\n'
              'segment(A, M, trait="tirets")\nsegment(B, M\', trait="tirets")\n```',
              r'Chaque point **glisse** comme de $A$ à $B$ : même direction, même sens, même longueur.',
              r'Une translation conserve les longueurs, les angles, les aires et le parallélisme : une'
              r' figure et son image sont superposables, sans tourner ni se retourner.'],
             'Pense au parallélogramme : $A$, $B$, $M\'$, $M$.')],
    [], 'Carte de cours : M\' image de M ⇔ ABM\'M parallélogramme (ordre des sommets), glissement'
    ' (direction, sens, longueur), ce qu\'une translation conserve', cours=True, carte=True))

H_C2 = ('L\'image $M\'$ de $M$ par la translation qui transforme $A$ en $B$ est le point tel que'
        ' $ABM\'M$ est un parallélogramme.')
ajouter('C2-cours-vrai-faux-translation', modele(
    'Cours : translation, vrai ou faux', N_TR, '3-024', 1,
    [vrai_faux(r'Si $M\'$ est l\'image de $M$ par la translation qui transforme $A$ en $B$, alors'
               r' $ABM\'M$ est un parallélogramme.', True,
               [r'C\'est la définition : $M$ glisse comme $A$, donc $[AM\']$ et $[BM]$ ont le même milieu.',
                r'Les sommets se lisent dans l\'ordre $A$, $B$, $M\'$, $M$.'], H_C2),
     vrai_faux(r'Si $M\'$ est l\'image de $M$ par la translation qui transforme $A$ en $B$, alors'
               r' $ABMM\'$ est un parallélogramme.', False,
               [r'L\'ordre des sommets compte : c\'est $ABM\'M$ qui est un parallélogramme.',
                r'Dans $ABMM\'$, les côtés $[AB]$ et $[MM\']$ ne seraient pas opposés : la figure'
                r' serait croisée.'], H_C2),
     vrai_faux(r'La translation qui transforme $A$ en $B$ transforme aussi $B$ en $A$.', False,
               [r'Elle fait glisser $B$ encore une fois dans le même sens, plus loin que $B$.',
                r'C\'est la translation qui transforme $B$ en $A$ qui ramène $B$ en $A$ : elle fait'
                r' glisser dans l\'autre sens.'], H_C2),
     vrai_faux(r'Une translation transforme deux points $M$ et $N$ en deux points $M\'$ et $N\'$ tels'
               r' que $M\'N\' = MN$.', True,
               [r'Une translation fait glisser la figure sans la déformer : elle conserve les'
                r' longueurs.', r'$MNN\'M\'$ est un parallélogramme : $M\'N\' = MN$.'], H_C2)],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, False) + specs_vf(3, True),
    'Vrai ou faux : ABM\'M parallélogramme (vrai) ; ABMM\' (faux, ordre des sommets) ; B a pour'
    ' image A (faux) ; longueurs conservées (vrai)', cours=True))

H_M1 = ('Une translation fait glisser chaque point comme de $A$ à $B$ ; sans quadrillage, on pense'
        ' au parallélogramme.')
ajouter('M1-methode-translation-quelle-demarche', modele(
    'Méthode : translation, quelle démarche ?', N_TR, '3-024', 1,
    [choix(r'Sur un quadrillage, pour placer l\'image du point $M$ par la translation qui transforme'
           r' $A$ en $B$, on…',
           r'compte les carreaux pour aller de $A$ à $B$, et on fait le même déplacement depuis $M$',
           [r'compte les carreaux pour aller de $B$ à $A$, et on fait ce déplacement depuis $M$',
            r'place le symétrique de $M$ par rapport à $B$',
            r'place un point de la droite $(AB)$, à la même distance de $B$ que $M$'],
           [r'Chaque point glisse **comme $A$ glisse vers $B$** : même nombre de carreaux, dans le'
            r' même sens.',
            r'Le déplacement de $B$ vers $A$ va dans l\'autre sens ; une symétrie retourne la figure ;'
            r' l\'image de $M$ n\'est sur $(AB)$ que si $M$ y est.'], H_M1),
     choix(r'Sans quadrillage, pour construire l\'image $M\'$ du point $M$ par la translation qui'
           r' transforme $A$ en $B$ (avec $M$ hors de la droite $(AB)$), on…',
           r'construit le point $M\'$ tel que $ABM\'M$ soit un parallélogramme',
           [r'construit le point $M\'$ tel que $ABMM\'$ soit un parallélogramme',
            r'place $M\'$ au milieu du segment $[MB]$',
            r'place $M\'$ sur la droite $(AB)$'],
           [r'Par définition, $ABM\'M$ est un parallélogramme : on le construit (au compas, ou avec'
            r' ses diagonales qui ont le même milieu).',
            r'Avec $ABMM\'$, l\'ordre des sommets est faux et $M\'$ glisserait dans l\'autre sens.'],
           H_M1),
     choix(r'On veut démontrer que le quadrilatère $ABDC$ est un parallélogramme. On peut montrer que…',
           r'$D$ est l\'image de $C$ par la translation qui transforme $A$ en $B$',
           [r'$AB = CD$, sans rien d\'autre', r'les droites $(AB)$ et $(CD)$ sont parallèles,'
            r' sans rien d\'autre', r'le triangle $ABC$ est rectangle'],
           [r'Si $D$ est l\'image de $C$ par la translation qui transforme $A$ en $B$, alors $ABDC$'
            r' est un parallélogramme (non aplati si $C$ n\'est pas sur $(AB)$).',
            r'Deux côtés de même longueur, ou deux côtés parallèles, ne suffisent pas : un trapèze a'
            r' deux côtés parallèles.'], H_M1)],
    specs_choix(0, 'même déplacement depuis M', ['déplacement inversé', 'symétrique', 'sur (AB)'])
    + specs_choix(1, 'parallélogramme ABM\'M', ['ABMM\'', 'milieu de [MB]', 'sur (AB)'])
    + specs_choix(2, 'image par la translation', ['longueurs seules', 'parallèles seules',
                                                    'triangle rectangle']),
    'Choisir la démarche sans construire : au quadrillage, le même déplacement ; sans quadrillage, le'
    ' parallélogramme ABM\'M ; démontrer un parallélogramme par une translation'))


# --- A1 et P2 : image d'un point dans un repère ---

def figure_abm(fen, desc, noms=('A', 'B', 'M')):
    a, b, m = noms
    return ('\n\n```figure\nfenetre: ' + fen + '\n' + REPERE + 'description: ' + desc + '\n---\n'
            + a + ' = point({{xa}}, {{ya}}, etiquette="bas")\n'
            + b + ' = point({{xb}}, {{yb}}, etiquette="haut")\n'
            'vecteur(' + a + ', ' + b + ')\n'
            + m + ' = point({{xm}}, {{ym}}, etiquette="bas")\n```')


def vars_abm(lo, hi):
    return [('xa', f'{lo}..{hi}'), ('ya', f'{lo}..{hi}'), ('dx', '-4..4'), ('dy', '-4..4'),
            ('xm', f'{lo}..{hi}'), ('ym', f'{lo}..{hi}'),
            ('xb', 'eval:xa+dx'), ('yb', 'eval:ya+dy'),
            ('xi', 'eval:xm+dx'), ('yi', 'eval:ym+dy')]


def conds_abm(lo, hi, pas_sur_b=False):
    out = ['dx != 0', 'dy != 0', 'xa != 0', 'ya != 0', 'xm != 0', 'ym != 0',
           f'xb >= {lo}', f'xb <= {hi}', f'yb >= {lo}', f'yb <= {hi}',
           f'xi >= {lo}', f'xi <= {hi}', f'yi >= {lo}', f'yi <= {hi}',
           '(xm-xa)*dy - (ym-ya)*dx != 0']
    if pas_sur_b:
        out += ['xm != xa', 'ym != ya']
    return out


M_INV = 'Tu as fait le déplacement de B vers A : il faut aller dans le même sens que de A vers B.'
M_PLUS_B = ('Tu as ajouté les coordonnées de B : il faut ajouter le déplacement de A vers B, pas'
            ' le point B.')
M_DEPL = 'Tu as donné le déplacement de A vers B : il faut l\'appliquer au point M.'


def cases_image(m_inv, m_plus_b, m_trois, err_trois_x, err_trois_y):
    return [case('{{xi}}', [erreur('{{eval:xm-dx}}', m_inv, 'Déplacement inversé'),
                            erreur('{{eval:xm+xb}}', m_plus_b, 'Coordonnées de B ajoutées'),
                            erreur(err_trois_x, m_trois, 'Troisième')]),
            case('{{yi}}', [erreur('{{eval:ym-dy}}', m_inv, 'Déplacement inversé'),
                            erreur('{{eval:ym+yb}}', m_plus_b, 'Coordonnées de B ajoutées'),
                            erreur(err_trois_y, m_trois, 'Troisième')])]


def steps_image(a='A', b='B', m='M', i="M'"):
    return [r'De $' + a + r'$ à $' + b + r'$, on se déplace de ${{dx}}$ en abscisse et de ${{dy}}$'
            r' en ordonnée : $x_' + b + ' - x_' + a + r' = {{xb}} - {{eval:xa;()}} = {{dx}}$ et'
            r' $y_' + b + ' - y_' + a + r' = {{yb}} - {{eval:ya;()}} = {{dy}}$.',
            r'$' + m + r'$ fait le même déplacement : $x = {{xm}} + {{eval:dx;()}} = {{xi}}$ et'
            r' $y = {{ym}} + {{eval:dy;()}} = {{yi}}$.',
            r'$' + i + '(' + c('{{xi}}') + r'\,;\,' + c('{{yi}}') + ')$.']


def a1_var(fen, lo, hi):
    return var(r'Dans le repère ci-dessous, $M\'$ est l\'image du point $M$ par la translation qui'
               r' transforme $A$ en $B$. Donne les coordonnées de $M\'$.'
               + figure_abm(fen, 'Repère gradué de 1 en 1 ; les points A, B, M et la flèche de A vers B.')
               + '\n\n$M\'(?\\,;\\,?)$',
               cases_image(M_INV, M_PLUS_B, M_DEPL, '{{dx}}', '{{dy}}'),
               steps_image(),
               'Compte le déplacement de $A$ à $B$ (en abscisse, puis en ordonnée), et fais-le faire à $M$.',
               vars_abm(lo, hi), conds_abm(lo, hi))


S_A1 = []
for vi, vs in ((0, {'xa': 1, 'ya': 2, 'dx': 4, 'dy': 3, 'xm': 2, 'ym': 5}),
               (1, {'xa': -3, 'ya': 1, 'dx': 5, 'dy': -3, 'xm': -2, 'ym': 4})):
    full = dict(vs, xb=vs['xa'] + vs['dx'], yb=vs['ya'] + vs['dy'],
                xi=vs['xm'] + vs['dx'], yi=vs['ym'] + vs['dy'])
    juste = [str(full['xi']), str(full['yi'])]
    S_A1.append(spec(f'v{vi} : juste', vi, juste, 'correct', full))
    for lab, x, y, msg in (('déplacement inversé', full['xm'] - vs['dx'], full['ym'] - vs['dy'], M_INV),
                           ('coordonnées de B ajoutées', full['xm'] + full['xb'], full['ym'] + full['yb'], M_PLUS_B),
                           ('déplacement seul', vs['dx'], vs['dy'], M_DEPL)):
        S_A1.append(spec(f'v{vi} : {lab} (abscisse)', vi, [str(x), juste[1]], 'incorrect', full, msg))
        S_A1.append(spec(f'v{vi} : {lab} (ordonnée)', vi, [juste[0], str(y)], 'incorrect', full, msg))

ajouter('A1-image-point-translation-repere', modele(
    'Image d\'un point par une translation dans un repère', N_TR, '3-024', 2,
    [a1_var('-1 ; 10 ; -1 ; 10', 0, 9), a1_var('-6 ; 6 ; -6 ; 6', -5, 5)], S_A1,
    'Coordonnées de l\'image de M par la translation qui transforme A en B, lues dans un repère ;'
    ' erreurs : déplacement inversé, coordonnées de B ajoutées, déplacement seul', delay=60))


# --- P1 : pavages ---
SQ3 = 1.732


def pt_tri(i, j):
    return (2 * i + j, round(SQ3 * j, 3))


def pt_par(i, j):
    return (2 * i + j, 1.5 * j)


def tri(i, j, haut):
    if haut:
        return [pt_tri(i, j), pt_tri(i + 1, j), pt_tri(i, j + 1)]
    return [pt_tri(i + 1, j), pt_tri(i, j + 1), pt_tri(i + 1, j + 1)]


def par(i, j):
    return [pt_par(i, j), pt_par(i + 1, j), pt_par(i + 1, j + 1), pt_par(i, j + 1)]


def fmt(x):
    x = round(x, 3)
    return str(int(x)) if x == int(x) else str(x)


def centre(pts):
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))


# Configurations : (source (i, j), translation (p, q), A (i, j), étiquettes [image, inverse, décalée, piège])
TRI_CFG = [((2, 1), (2, 1), (0, 2), [2, 4, 1, 3]),
           ((3, 2), (-2, 1), (4, 0), [3, 1, 4, 2]),
           ((3, 2), (2, -1), (1, 3), [1, 3, 2, 4]),
           ((3, 1), (-2, 1), (5, 2), [4, 2, 3, 1])]
PAR_CFG = TRI_CFG


def pavage_var(kind):
    """kind = 'tri' (triangles équilatéraux) ou 'par' (parallélogrammes)."""
    pt = pt_tri if kind == 'tri' else pt_par
    lignes = []
    k = 0
    # Réseau : 6 colonnes, 4 rangées
    for j in range(5):
        a, b = pt(0, j), pt(6, j)
        lignes.append(f'h{j}a = point({fmt(a[0])}, {fmt(a[1])}, visible=faux)')
        lignes.append(f'h{j}b = point({fmt(b[0])}, {fmt(b[1])}, visible=faux)')
        lignes.append(f'segment(h{j}a, h{j}b, couleur="gris")')
    for i in range(7):
        a, b = pt(i, 0), pt(i, 4)
        lignes.append(f'o{i}a = point({fmt(a[0])}, {fmt(a[1])}, visible=faux)')
        lignes.append(f'o{i}b = point({fmt(b[0])}, {fmt(b[1])}, visible=faux)')
        lignes.append(f'segment(o{i}a, o{i}b, couleur="gris")')
    if kind == 'tri':
        for s in range(1, 10):
            j0, j1 = max(0, s - 6), min(4, s)
            a, b = pt(s - j0, j0), pt(s - j1, j1)
            lignes.append(f'd{s}a = point({fmt(a[0])}, {fmt(a[1])}, visible=faux)')
            lignes.append(f'd{s}b = point({fmt(b[0])}, {fmt(b[1])}, visible=faux)')
            lignes.append(f'segment(d{s}a, d{s}b, couleur="gris")')
    # Formes : source F et quatre candidates, coordonnées selon la configuration
    variables = [('c', '0..3')]

    def forme(cfg_idx_pts, nom):
        """cfg_idx_pts[k] = liste de points de la forme pour la configuration k."""
        n = len(cfg_idx_pts[0])
        noms = []
        for s in range(n):
            for ax in (0, 1):
                v = f'{nom}{s}{"xy"[ax]}'
                variables.append((v, selon('c', [fmt(p[s][ax]) for p in cfg_idx_pts])))
            lignes.append(f'{nom}{s} = point({{{{{nom}{s}x}}}}, {{{{{nom}{s}y}}}}, visible=faux)')
            noms.append(f'{nom}{s}')
        lignes.append(f'polygone({", ".join(noms)}, remplissage="bleu")')
        cx = [centre(p) for p in cfg_idx_pts]
        variables.append((f'{nom}cx', selon('c', [fmt(q[0]) for q in cx])))
        variables.append((f'{nom}cy', selon('c', [fmt(q[1]) for q in cx])))

    def forme_de(i, j, haut=True):
        return tri(i, j, haut) if kind == 'tri' else par(i, j)

    sources, cands = [], [[], [], [], []]
    a_pts, b_pts = [], []
    for (si, sj), (p, q), (ai, aj), _ in TRI_CFG:
        sources.append(forme_de(si, sj))
        ii, jj = si + p, sj + q
        cands[0].append(forme_de(ii, jj))
        cands[1].append(forme_de(si - p, sj - q))
        cands[2].append(forme_de(ii - 1, jj))
        # piège : le triangle retourné voisin ; pour les parallélogrammes, la rangée symétrique
        cands[3].append(tri(ii, jj, False) if kind == 'tri' else par(ii, sj - q))
        a_pts.append(pt(ai, aj))
        b_pts.append(pt(ai + p, aj + q))
    forme(sources, 'F')
    for n, cd in enumerate(cands):
        forme(cd, f'K{n}')
    for nom, pts in (('A', a_pts), ('B', b_pts)):
        variables.append((f'{nom.lower()}x', selon('c', [fmt(p[0]) for p in pts])))
        variables.append((f'{nom.lower()}y', selon('c', [fmt(p[1]) for p in pts])))
    lignes.append('A = point({{ax}}, {{ay}}, etiquette="bas-gauche", couleur="rouge")')
    lignes.append('B = point({{bx}}, {{by}}, etiquette="haut-droite", couleur="rouge")')
    lignes.append('vecteur(A, B, couleur="rouge")')
    lignes.append('texte({{Fcx}}, {{Fcy}}, "F", ancre="centre")')
    for n in range(4):
        variables.append((f'l{n}', selon('c', [cfg[3][n] for cfg in TRI_CFG])))
        lignes.append(f'texte({{{{K{n}cx}}}}, {{{{K{n}cy}}}}, "{{{{l{n}}}}}", ancre="centre")')
    h = 4 * SQ3 if kind == 'tri' else 6
    fen = f'-0.5 ; 16.5 ; -1 ; {fmt(h + 0.5)}'
    piece = 'triangle' if kind == 'tri' else 'pièce'
    if kind == 'tri':
        intro = (r'Ce pavage est fait de triangles équilatéraux (six d\'entre eux, autour d\'un même'
                 r' sommet, forment un hexagone régulier).')
        desc = ('Pavage de triangles équilatéraux ; la flèche de A vers B ; le triangle F et quatre'
                ' triangles numérotés de 1 à 4.')
    else:
        intro = r'Ce pavage est fait de parallélogrammes tous identiques.'
        desc = ('Pavage de parallélogrammes ; la flèche de A vers B ; la pièce F et quatre pièces'
                ' numérotées de 1 à 4.')
    fig = ('\n\n```figure\nfenetre: ' + fen + '\ndescription: ' + desc + '\n---\n'
           + '\n'.join(lignes) + '\n```')
    enonce = (intro + ' Quelle est l\'image ' + ('du triangle' if kind == 'tri' else 'de la pièce')
              + r' $F$ par la translation qui transforme $A$ en $B$ ?' + fig)
    autres = [f'{"le " + piece if kind == "tri" else "la " + piece} {{{{l{n}}}}}' for n in (1, 2, 3)]
    bonne = f'{"le " + piece if kind == "tri" else "la " + piece} {{{{l0}}}}'
    piege = ('le triangle {{l3}} est retourné : une translation ne retourne pas la figure'
             if kind == 'tri' else
             'la pièce {{l3}} a glissé vers le haut au lieu du bas, ou l\'inverse')
    steps = [r'La translation fait glisser $F$ comme la flèche de $A$ à $B$ : même direction, même'
             r' sens, même longueur, sans tourner ni se retourner.',
             r'L\'image de $F$ est ' + ('le triangle ' if kind == 'tri' else 'la pièce ') + '$'
             + c('{{l0}}') + '$.',
             (r'Le ' if kind == 'tri' else 'La ') + piece + r' {{l1}} est obtenu' + ('' if kind == 'tri' else 'e')
             + r' en glissant de $B$ vers $A$ ; ' + ('le ' if kind == 'tri' else 'la ') + piece
             + r' {{l2}} est décalé' + ('' if kind == 'tri' else 'e') + r' d\'une case ; ' + piege + '.']
    hint = 'Suis la flèche de $A$ à $B$ depuis un sommet de $F$ : chaque sommet glisse de la même façon.'
    return choix(enonce, bonne, autres, steps, hint, variables)


ajouter('P1-probleme-translations-pavage', modele(
    'Problème : translations dans un pavage', N_PAV, '3-024', 2,
    [pavage_var('tri'), pavage_var('par')],
    specs_choix(0, 'image', ['glissement inversé', 'décalé d\'une case', 'retourné'], {'c': 0})
    + specs_choix(1, 'image', ['glissement inversé', 'décalée d\'une case', 'rangée symétrique'],
                  {'c': 2}),
    'Reconnaître l\'image d\'une pièce par une translation dans un pavage de triangles équilatéraux'
    ' (hexagone) ou de parallélogrammes ; pièges : glissement inversé, une case de trop, pièce'
    ' retournée', delay=60))


M_P2_INV = ('Tu as fait le déplacement dans l\'autre sens : le courant pousse tous les bateaux comme'
            ' de A vers B.')
M_P2_B = ('Le second bateau ne rejoint pas B : il fait le même déplacement que le premier, depuis M.')
M_P2_PLUSB = 'Tu as ajouté les coordonnées de B : il faut ajouter le déplacement de A vers B.'
M_P2_INV_T = ('Tu as fait le déplacement dans l\'autre sens : le tapis emporte tout comme de A vers B.')
M_P2_B_T = 'La valise ne rejoint pas B : elle fait le même déplacement que le sac, depuis M.'


def p2_var(texte, fen, lo, hi, minv, mb):
    return var(texte + figure_abm(fen, 'Repère gradué de 1 en 1 ; les points A, B, M et la flèche de A'
                                  ' vers B.') + '\n\n$M\'(?\\,;\\,?)$',
               cases_image(minv, M_P2_PLUSB, mb, '{{xb}}', '{{yb}}'),
               steps_image(),
               'Le déplacement est le même pour tous : compte-le de $A$ à $B$, puis fais-le depuis $M$.',
               vars_abm(lo, hi), conds_abm(lo, hi, pas_sur_b=True))


S_P2 = []
for vi, vs, mi, mb in ((0, {'xa': 1, 'ya': 2, 'dx': 3, 'dy': 4, 'xm': 5, 'ym': 1}, M_P2_INV, M_P2_B),
                       (1, {'xa': -4, 'ya': -3, 'dx': 3, 'dy': 2, 'xm': 1, 'ym': -4}, M_P2_INV_T, M_P2_B_T)):
    full = dict(vs, xb=vs['xa'] + vs['dx'], yb=vs['ya'] + vs['dy'],
                xi=vs['xm'] + vs['dx'], yi=vs['ym'] + vs['dy'])
    juste = [str(full['xi']), str(full['yi'])]
    S_P2.append(spec(f'v{vi} : juste', vi, juste, 'correct', full))
    for lab, x, y, msg in (('déplacement inversé', vs['xm'] - vs['dx'], vs['ym'] - vs['dy'], mi),
                           ('coordonnées de B ajoutées', vs['xm'] + full['xb'], vs['ym'] + full['yb'], M_P2_PLUSB),
                           ('rejoint B', full['xb'], full['yb'], mb)):
        S_P2.append(spec(f'v{vi} : {lab} (abscisse)', vi, [str(x), juste[1]], 'incorrect', full, msg))
        S_P2.append(spec(f'v{vi} : {lab} (ordonnée)', vi, [juste[0], str(y)], 'incorrect', full, msg))

ajouter('P2-probleme-courant-bateaux', modele(
    'Problème : un courant qui déplace les bateaux', N_TR, '3-024', 2,
    [p2_var(r'Sur cette carte, un courant déplace tous les bateaux de la même façon : un bateau laissé'
            r' en $A$ dérive jusqu\'en $B$. Un second bateau est laissé en $M$ pendant la même durée.'
            r' Donne les coordonnées du point $M\'$ où il arrive.', '-1 ; 10 ; -1 ; 10', 0, 9,
            M_P2_INV, M_P2_B),
     p2_var(r'Sur ce plan d\'aéroport, un tapis roulant emporte tout de la même façon : un sac posé'
            r' en $A$ arrive en $B$. Une valise est posée en $M$ sur le même tapis, pendant la même'
            r' durée. Donne les coordonnées du point $M\'$ où elle arrive.', '-6 ; 6 ; -6 ; 6', -5, 5,
            M_P2_INV_T, M_P2_B_T)],
    S_P2,
    'Modéliser une dérive ou un tapis roulant par une translation ; coordonnées d\'arrivée ;'
    ' erreurs : sens inversé, coordonnées de B ajoutées, le point B lui-même', delay=90))


# =============================================================================================
# B. Vecteurs égaux, opposés, nul (3-025)
# =============================================================================================

ajouter('C3-cours-carte-vecteur', modele(
    'Cours : vecteur, vecteurs égaux et opposés', N_EGA, '3-025', 1,
    [carte_v('Qu\'est-ce que le **vecteur** $' + vec('AB') + '$ ? Quand deux vecteurs sont-ils **égaux** ?',
             [r'La translation qui transforme $A$ en $B$ s\'appelle la **translation de vecteur $'
              + vec('AB') + r'$**. Un vecteur a une direction (celle de $(AB)$), un sens (de $A$ vers'
              r' $B$) et une longueur ($AB$).',
              r'$' + vec('AB') + ' = ' + vec('CD') + r'$ **si et seulement si $ABDC$ est un'
              r' parallélogramme** (attention à l\'ordre des sommets).'
              '\n\n```figure\nfenetre: 0 ; 8 ; 0 ; 5\ngrille: 1\ndescription: Le parallélogramme ABDC'
              ' et les flèches égales de A vers B et de C vers D.\n---\nA = point(1, 1, etiquette="bas")\n'
              'B = point(5, 2, etiquette="bas")\nC = point(2, 3, etiquette="haut")\n'
              'D = point(6, 4, etiquette="haut")\nvecteur(A, B)\nvecteur(C, D)\n'
              'segment(A, C, trait="tirets")\nsegment(B, D, trait="tirets")\n```',
              r'Le **vecteur nul** : $' + vec('AA') + r' = \vec{0}$. L\'**opposé** de $' + vec('AB')
              + r'$ est $' + vec('BA') + r'$ : même direction, même longueur, sens contraire ; $'
              + vec('BA') + ' = -' + vec('AB') + '$.'],
             'Pense au parallélogramme $ABDC$.')],
    [], 'Carte de cours : translation de vecteur AB, direction, sens, longueur ; AB = CD ⇔ ABDC'
    ' parallélogramme ; vecteur nul ; opposé BA', cours=True, carte=True))

H_C4 = ('$' + vec('AB') + ' = ' + vec('CD') + r'$ si et seulement si $ABDC$ est un parallélogramme ;'
        r' l\'opposé de $' + vec('AB') + r'$ est $' + vec('BA') + '$.')
ajouter('C4-cours-vrai-faux-vecteurs-egaux', modele(
    'Cours : vecteurs égaux et opposés, vrai ou faux', N_EGA, '3-025', 1,
    [vrai_faux(r'Pour tous points distincts $A$ et $B$, $' + vec('AB') + ' = ' + vec('BA') + '$.', False,
               [r'$' + vec('AB') + '$ et $' + vec('BA') + r'$ ont la même direction et la même longueur,'
                r' mais pas le même sens.', r'Ils sont **opposés** : $' + vec('BA') + ' = -' + vec('AB')
                + '$.'], H_C4),
     vrai_faux(r'Si $ABDC$ est un parallélogramme, alors $' + vec('AB') + ' = ' + vec('CD') + '$.', True,
               [r'C\'est la propriété du cours, dans l\'ordre des sommets $A$, $B$, $D$, $C$.',
                r'$C$ glisse comme $A$ : la translation qui transforme $A$ en $B$ transforme $C$ en $D$.'],
               H_C4),
     vrai_faux(r'Si $' + vec('AB') + ' = ' + vec('CD') + r'$, alors $ABCD$ est un parallélogramme.', False,
               [r'C\'est $ABDC$ qui est un parallélogramme, pas $ABCD$.',
                r'Dans $ABCD$, les vecteurs égaux seraient $' + vec('AB') + '$ et $' + vec('DC') + '$.'],
               H_C4),
     vrai_faux(r'Si $' + vec('AB') + ' = ' + vec('CD') + r'$, alors les longueurs $AB$ et $CD$ sont'
               r' égales.', True,
               [r'Deux vecteurs égaux ont la même longueur (et la même direction, et le même sens).',
                r'La réciproque est fausse : $AB = CD$ ne suffit pas pour que les vecteurs soient égaux.'],
               H_C4),
     vrai_faux(r'L\'opposé du vecteur $' + vec('AB') + '$ est le vecteur $' + vec('BA') + '$.', True,
               [r'$' + vec('BA') + r'$ a la même direction et la même longueur que $' + vec('AB')
                + r'$, et le sens contraire.', r'$' + vec('AB') + ' + ' + vec('BA') + ' = ' + vec('AA')
                + r' = \vec{0}$.'], H_C4)],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, True) + specs_vf(4, True),
    'Vrai ou faux : AB = BA (faux) ; ABDC parallélogramme ⇒ AB = CD (vrai) ; AB = CD ⇒ ABCD'
    ' (faux) ; mêmes longueurs (vrai) ; opposé BA (vrai)', cours=True))

H_M2 = ('Des vecteurs égaux se lisent sur un parallélogramme ; un milieu se lit sur deux vecteurs'
        ' égaux.')
ajouter('M2-methode-demontrer-vecteurs-egaux', modele(
    'Méthode : démontrer avec des vecteurs égaux', N_EGA, '3-025', 1,
    [choix(r'Pour démontrer que $' + vec('AB') + ' = ' + vec('DC') + r'$, on peut montrer que…',
           r'$ABCD$ est un parallélogramme',
           [r'les longueurs $AB$ et $DC$ sont égales', r'les droites $(AB)$ et $(DC)$ sont parallèles',
            r'$ABDC$ est un parallélogramme'],
           [r'$' + vec('AB') + ' = ' + vec('DC') + r'$ si et seulement si $ABCD$ est un parallélogramme'
            r' (les sommets $A$, $B$, $C$, $D$ dans cet ordre).',
            r'Une longueur égale ou des droites parallèles ne suffisent pas : il faut aussi la même'
            r' direction et le même sens. Avec $ABDC$, on aurait $' + vec('AB') + ' = ' + vec('CD') + '$.'],
           H_M2),
     choix(r'Pour démontrer que $I$ est le milieu du segment $[AB]$ avec des vecteurs, on peut montrer'
           r' que…',
           r'$' + vec('AI') + ' = ' + vec('IB') + '$',
           [r'$' + vec('AI') + ' = ' + vec('BI') + '$', r'$' + vec('AI') + ' + ' + vec('IB') + ' = '
            + vec('AB') + '$', r'les longueurs $IA$ et $IB$ sont égales'],
           [r'$' + vec('AI') + ' = ' + vec('IB') + r'$ : $I$ est à mi-chemin de $A$ à $B$, dans le'
            r' même sens.',
            r'$' + vec('AI') + ' + ' + vec('IB') + ' = ' + vec('AB') + r'$ est vrai pour **tout** point'
            r' $I$ ; $IA = IB$ vaut pour tous les points de la médiatrice de $[AB]$.'], H_M2)],
    specs_choix(0, 'ABCD parallélogramme', ['longueurs', 'parallèles', 'ABDC'])
    + specs_choix(1, 'AI = IB', ['AI = BI', 'Chasles toujours vraie', 'longueurs']),
    'Choisir la démarche : vecteurs égaux ⇔ parallélogramme (ordre des sommets) ; milieu ⇔ AI = IB'))


M_A2_ORDRE0 = ('Attention à l\'ordre des lettres : $\\overrightarrow{AB} = \\overrightarrow{CD}$, le point'
               ' $D$ est l\'extrémité, il se trouve en partant de $C$ dans le sens de $A$ vers $B$.')
M_A2_ORDRE1 = ('Attention à l\'ordre des lettres : $\\overrightarrow{AB} = \\overrightarrow{DC}$, le point'
               ' $D$ est l\'origine : de $D$ à $C$, on va comme de $A$ à $B$.')
M_A2_PLUS = 'Tu as ajouté les coordonnées de B : il faut ajouter le déplacement de A vers B.'
M_A2_DEPL = 'Tu as donné le déplacement de A vers B : il faut l\'appliquer depuis le point C.'
M_A2_DEPL1 = 'Tu as donné le déplacement de B vers A : il faut l\'appliquer depuis le point C.'


def a2_var(egalite, signe, m_ordre, m_depl, err3x, err3y, fen, lo, hi):
    """signe = +1 : D = C + (B − A) ; −1 : D = C − (B − A)."""
    s = '+' if signe > 0 else '-'
    autre = '-' if signe > 0 else '+'
    variables = [('xa', f'{lo}..{hi}'), ('ya', f'{lo}..{hi}'), ('dx', '-4..4'), ('dy', '-4..4'),
                 ('xc', f'{lo}..{hi}'), ('yc', f'{lo}..{hi}'),
                 ('xb', 'eval:xa+dx'), ('yb', 'eval:ya+dy'),
                 ('xd', f'eval:xc{s}dx'), ('yd', f'eval:yc{s}dy')]
    conds = ['dx != 0', 'dy != 0', 'xa != 0', 'ya != 0', 'xc != 0', 'yc != 0',
             f'xb >= {lo}', f'xb <= {hi}', f'yb >= {lo}', f'yb <= {hi}',
             f'xd >= {lo}', f'xd <= {hi}', f'yd >= {lo}', f'yd <= {hi}',
             '(xc-xa)*dy - (yc-ya)*dx != 0', f'xb {autre} dx != 0' if signe < 0 else 'xa != 0',
             f'yb {autre} dy != 0' if signe < 0 else 'ya != 0']
    fig = ('\n\n```figure\nfenetre: ' + fen + '\n' + REPERE + 'description: Repère gradué de 1 en 1 ;'
           ' les points A, B et C.\n---\nA = point({{xa}}, {{ya}}, etiquette="bas")\n'
           'B = point({{xb}}, {{yb}}, etiquette="haut")\nC = point({{xc}}, {{yc}}, etiquette="bas")\n```')
    blanks = [case('{{xd}}', [erreur(f'{{{{eval:xc{autre}dx}}}}', m_ordre, 'Ordre des lettres'),
                              erreur('{{eval:xc+xb}}', M_A2_PLUS, 'Coordonnées de B ajoutées'),
                              erreur(err3x, m_depl, 'Déplacement seul')]),
              case('{{yd}}', [erreur(f'{{{{eval:yc{autre}dy}}}}', m_ordre, 'Ordre des lettres'),
                              erreur('{{eval:yc+yb}}', M_A2_PLUS, 'Coordonnées de B ajoutées'),
                              erreur(err3y, m_depl, 'Déplacement seul')])]
    if signe > 0:
        st = [r'$' + vec('AB') + ' = ' + vec('CD') + r'$ : $D$ est l\'image de $C$ par la translation qui'
              r' transforme $A$ en $B$ ($ABDC$ est un parallélogramme).',
              r'De $A$ à $B$ : ${{dx}}$ en abscisse, ${{dy}}$ en ordonnée. Depuis $C$ :'
              r' $x_D = {{xc}} + {{eval:dx;()}} = {{xd}}$, $y_D = {{yc}} + {{eval:dy;()}} = {{yd}}$.']
    else:
        st = [r'$' + vec('AB') + ' = ' + vec('DC') + r'$ : de $D$ à $C$, on va comme de $A$ à $B$ ; donc'
              r' de $C$ à $D$, on va dans l\'autre sens ($ABCD$ est un parallélogramme).',
              r'De $A$ à $B$ : ${{dx}}$ en abscisse, ${{dy}}$ en ordonnée. Depuis $C$, en sens inverse :'
              r' $x_D = {{xc}} - {{eval:dx;()}} = {{xd}}$, $y_D = {{yc}} - {{eval:dy;()}} = {{yd}}$.']
    st.append(r'$D(' + c('{{xd}}') + r'\,;\,' + c('{{yd}}') + ')$.')
    return var(r'Dans le repère ci-dessous, place le point $D$ tel que $' + egalite
               + r'$ : donne ses coordonnées.' + fig + '\n\n$D(?\\,;\\,?)$',
               blanks, st, 'Repère l\'origine et l\'extrémité de chaque vecteur : de quel point'
               ' part-on pour trouver $D$, et dans quel sens ?', variables, conds)


S_A2 = []
for vi, vs, sg, mo, md, e3 in (
        (0, {'xa': 1, 'ya': 1, 'dx': 3, 'dy': 2, 'xc': 2, 'yc': 5}, 1, M_A2_ORDRE0, M_A2_DEPL, 'd'),
        (1, {'xa': -4, 'ya': 2, 'dx': 3, 'dy': -2, 'xc': 2, 'yc': -1}, -1, M_A2_ORDRE1, M_A2_DEPL1, 'm')):
    full = dict(vs, xb=vs['xa'] + vs['dx'], yb=vs['ya'] + vs['dy'],
                xd=vs['xc'] + sg * vs['dx'], yd=vs['yc'] + sg * vs['dy'])
    juste = [str(full['xd']), str(full['yd'])]
    S_A2.append(spec(f'v{vi} : juste', vi, juste, 'correct', full))
    t3x, t3y = (vs['dx'], vs['dy']) if e3 == 'd' else (-vs['dx'], -vs['dy'])
    for lab, x, y, msg in (('ordre des lettres', vs['xc'] - sg * vs['dx'], vs['yc'] - sg * vs['dy'], mo),
                           ('coordonnées de B ajoutées', vs['xc'] + full['xb'], vs['yc'] + full['yb'], M_A2_PLUS),
                           ('déplacement seul', t3x, t3y, md)):
        S_A2.append(spec(f'v{vi} : {lab} (abscisse)', vi, [str(x), juste[1]], 'incorrect', full, msg))
        S_A2.append(spec(f'v{vi} : {lab} (ordonnée)', vi, [juste[0], str(y)], 'incorrect', full, msg))

ajouter('A2-placer-point-egalite-vecteurs', modele(
    'Placer un point défini par une égalité de vecteurs', N_EGA, '3-025', 2,
    [a2_var(vec('AB') + ' = ' + vec('CD'), 1, M_A2_ORDRE0, M_A2_DEPL, '{{dx}}', '{{dy}}',
            '-1 ; 10 ; -1 ; 10', 0, 9),
     a2_var(vec('AB') + ' = ' + vec('DC'), -1, M_A2_ORDRE1, M_A2_DEPL1, '{{eval:-dx}}', '{{eval:-dy}}',
            '-6 ; 6 ; -6 ; 6', -5, 5)],
    S_A2,
    'Coordonnées du point D tel que AB = CD, puis AB = DC (l\'ordre des lettres change le sens) ;'
    ' erreurs : ordre des lettres, coordonnées de B ajoutées, déplacement seul', delay=60))


# =============================================================================================
# C. Somme de deux vecteurs (3-026)
# =============================================================================================

ajouter('C5-cours-carte-somme-vecteurs', modele(
    'Cours : somme de deux vecteurs et translations', N_SOM, '3-026', 1,
    [carte_v(r'Qu\'est-ce que la **somme** $\vec{u} + \vec{v}$ de deux vecteurs ?',
             [r'Appliquer la translation de vecteur $\vec{u}$, puis celle de vecteur $\vec{v}$, revient'
              r' à appliquer **une seule** translation : celle de vecteur $\vec{u} + \vec{v}$.',
              r'Pour le construire, on place $\vec{v}$ **au bout** de $\vec{u}$ : $\vec{u} + \vec{v}$ va'
              r' de l\'origine de $\vec{u}$ à l\'extrémité de $\vec{v}$.'
              '\n\n```figure\nfenetre: 0 ; 9 ; 0 ; 5\ngrille: 1\ndescription: Les vecteurs u et v'
              ' bout à bout et leur somme.\n---\nA = point(1, 1, etiquette="bas")\n'
              'B = point(5, 2, etiquette="bas")\nC = point(7, 4, etiquette="haut")\n'
              'vecteur(A, B)\nvecteur(B, C)\nvecteur(A, C, couleur="rouge")\n'
              'texte(3, 2.1, "u⃗")\ntexte(5.6, 3.4, "v⃗")\ntexte(3.6, 3.2, "u⃗ + v⃗", couleur="rouge")\n```',
              r'Si $\vec{u}$ et $\vec{v}$ ont la même origine $A$, $\vec{u} + \vec{v}$ est la diagonale'
              r' issue de $A$ du parallélogramme construit sur eux.',
              r'La longueur de $\vec{u} + \vec{v}$ **n\'est pas** la somme des longueurs (sauf si les'
              r' deux vecteurs ont même direction et même sens).'],
             'Pense à deux glissements à la suite.')],
    [], 'Carte de cours : deux translations à la suite = translation de vecteur u + v ; bout à bout ;'
    ' règle du parallélogramme ; longueur de u + v ≠ somme des longueurs', cours=True, carte=True))

H_C6 = r'Faire glisser de $\vec{u}$, puis de $\vec{v}$, revient à faire glisser de $\vec{u} + \vec{v}$.'
ajouter('C6-cours-vrai-faux-somme-vecteurs', modele(
    'Cours : somme de deux vecteurs et translations, vrai ou faux', N_SOM, '3-026', 1,
    [vrai_faux(r'Appliquer deux translations à la suite revient à appliquer une seule translation.',
               True, [r'La translation de vecteur $\vec{u}$, puis celle de vecteur $\vec{v}$, revient à'
                      r' la translation de vecteur $\vec{u} + \vec{v}$.',
                      r'C\'est ainsi qu\'on définit la somme de deux vecteurs.'], H_C6),
     vrai_faux(r'La longueur du vecteur $\vec{u} + \vec{v}$ est toujours la somme des longueurs de'
               r' $\vec{u}$ et de $\vec{v}$.', False,
               [r'Si $\vec{u}$ fait $3$ carreaux vers la droite et $\vec{v}$ $4$ vers le haut,'
                r' $\vec{u} + \vec{v}$ mesure $5$ carreaux (Pythagore), pas $7$.',
                r'Les longueurs ne s\'ajoutent que si les deux vecteurs ont même direction et même'
                r' sens.'], H_C6),
     vrai_faux(r'Pour tous vecteurs $\vec{u}$ et $\vec{v}$, $\vec{u} + \vec{v} = \vec{v} + \vec{u}$.',
               True, [r'Glisser de $\vec{u}$ puis de $\vec{v}$, ou de $\vec{v}$ puis de $\vec{u}$, mène'
                      r' au même point : ce sont les deux chemins d\'un parallélogramme.',
                      r'L\'ordre des termes d\'une somme de vecteurs ne compte pas.'], H_C6)],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, True),
    'Vrai ou faux : deux translations = une seule (vrai) ; longueur de u + v = somme des longueurs'
    ' (faux) ; u + v = v + u (vrai)', cours=True))

H_M3 = r'Pour ajouter deux vecteurs, on les met bout à bout, comme deux déplacements à la suite.'
ajouter('M3-methode-construire-somme-vecteurs', modele(
    'Méthode : construire la somme de deux vecteurs', N_SOM, '3-026', 1,
    [choix(r'Pour construire le vecteur $\vec{u} + \vec{v}$, on…',
           r'place l\'origine de $\vec{v}$ à l\'extrémité de $\vec{u}$, puis on relie l\'origine de'
           r' $\vec{u}$ à l\'extrémité de $\vec{v}$',
           [r'trace un vecteur dont la longueur est la somme des longueurs de $\vec{u}$ et de $\vec{v}$',
            r'trace $\vec{u}$ et $\vec{v}$ depuis le même point, puis on relie leurs extrémités',
            r'prend le milieu des extrémités de $\vec{u}$ et de $\vec{v}$'],
           [r'Bout à bout : on fait le déplacement $\vec{u}$, puis le déplacement $\vec{v}$ ;'
            r' $\vec{u} + \vec{v}$ va du départ à l\'arrivée.',
            r'Relier les extrémités de $\vec{u}$ et $\vec{v}$ tracés du même point donne'
            r' $\vec{v} - \vec{u}$ (ou son opposé), pas la somme.'], H_M3),
     choix(r'Les vecteurs $\vec{u}$ et $\vec{v}$ sont tracés avec la même origine $A$. Pour construire'
           r' $\vec{u} + \vec{v}$ depuis $A$, on…',
           r'construit le parallélogramme sur $\vec{u}$ et $\vec{v}$ : $\vec{u} + \vec{v}$ est sa'
           r' diagonale issue de $A$',
           [r'construit le parallélogramme : $\vec{u} + \vec{v}$ est son autre diagonale',
            r'prend le côté le plus long du parallélogramme',
            r'va de $A$ au milieu de la diagonale issue de $A$'],
           [r'Glisser de $\vec{u}$ depuis $A$, puis de $\vec{v}$, mène au quatrième sommet du'
            r' parallélogramme : $\vec{u} + \vec{v}$ est la diagonale issue de $A$.',
            r'L\'autre diagonale relie les extrémités de $\vec{u}$ et de $\vec{v}$ : elle ne part pas'
            r' de $A$.'], H_M3)],
    specs_choix(0, 'bout à bout', ['longueurs ajoutées', 'extrémités reliées', 'milieu'])
    + specs_choix(1, 'diagonale issue de A', ['autre diagonale', 'côté', 'milieu']),
    'Choisir la construction de u + v sans la faire : bout à bout ; règle du parallélogramme'))


M_A3_OUBLI = r'Tu n\'as appliqué que la première translation : fais ensuite le déplacement $\vec{v}$.'
M_A3_MOINS = r'Tu as retranché $\vec{v}$ : il faut faire le déplacement $\vec{v}$ dans son sens, après $\vec{u}$.'
M_A3_SEUL = r'Tu n\'as appliqué que la seconde translation : fais d\'abord le déplacement $\vec{u}$.'


def a3_var(fen, signes, anc_u, anc_v, xm_dom, ym_dom):
    dom = '1..3' if signes == 'positifs' else '-3..3'
    variables = [('ux', dom), ('uy', dom), ('vx', dom), ('vy', dom),
                 ('xm', xm_dom), ('ym', ym_dom),
                 ('xi', 'eval:xm+ux+vx'), ('yi', 'eval:ym+uy+vy')]
    conds = ['ux != 0', 'uy != 0', 'vx != 0', 'vy != 0', 'xm != 0', 'ym != 0']
    if signes != 'positifs':
        conds += ['ux*uy*vx*vy < 0']
    x0, x1, y0, y1 = [float(t) for t in fen.split(';')]
    conds += [f'xi >= {int(x0) + 1}', f'xi <= {int(x1) - 1}', f'yi >= {int(y0) + 1}', f'yi <= {int(y1) - 1}',
              f'xm+ux >= {int(x0) + 1}', f'xm+ux <= {int(x1) - 1}', f'ym+uy >= {int(y0) + 1}',
              f'ym+uy <= {int(y1) - 1}']
    lab = ('texte({{eval:round(100*(%s+(%s)/2-0.7*(%s)/sqrt((%s)^2+(%s)^2)))/100;d}}, '
           '{{eval:round(100*(%s+(%s)/2+0.7*(%s)/sqrt((%s)^2+(%s)^2)))/100;d}}, "%s")')
    fig = ('\n\n```figure\nfenetre: ' + fen + '\n' + REPERE + 'description: Repère gradué de 1 en 1 ;'
           ' le point M et les vecteurs u et v, tracés à part.\n---\n'
           f'vecteur({{{{ux}}}}, {{{{uy}}}}, ancre=({anc_u[0]}, {anc_u[1]}))\n'
           + lab % (anc_u[0], 'ux', 'uy', 'ux', 'uy', anc_u[1], 'uy', 'ux', 'ux', 'uy', 'u⃗') + '\n'
           f'vecteur({{{{vx}}}}, {{{{vy}}}}, ancre=({anc_v[0]}, {anc_v[1]}))\n'
           + lab % (anc_v[0], 'vx', 'vy', 'vx', 'vy', anc_v[1], 'vy', 'vx', 'vx', 'vy', 'v⃗') + '\n'
           'M = point({{xm}}, {{ym}}, etiquette="bas")\n```')
    blanks = [case('{{xi}}', [erreur('{{eval:xm+ux}}', M_A3_OUBLI, 'Seconde translation oubliée'),
                              erreur('{{eval:xm+ux-vx}}', M_A3_MOINS, 'v retranché'),
                              erreur('{{eval:xm+vx}}', M_A3_SEUL, 'Première translation oubliée')]),
              case('{{yi}}', [erreur('{{eval:ym+uy}}', M_A3_OUBLI, 'Seconde translation oubliée'),
                              erreur('{{eval:ym+uy-vy}}', M_A3_MOINS, 'v retranché'),
                              erreur('{{eval:ym+vy}}', M_A3_SEUL, 'Première translation oubliée')])]
    steps = [r'Lire les vecteurs sur le quadrillage : $\vec{u}$ fait ${{ux}}$ en abscisse et ${{uy}}$'
             r' en ordonnée ; $\vec{v}$ fait ${{vx}}$ et ${{vy}}$.',
             r'Les deux translations à la suite reviennent à la translation de vecteur $\vec{u}+\vec{v}$ :'
             r' $x = {{xm}} + {{eval:ux;()}} + {{eval:vx;()}} = {{xi}}$ et'
             r' $y = {{ym}} + {{eval:uy;()}} + {{eval:vy;()}} = {{yi}}$.',
             r'$N(' + c('{{xi}}') + r'\,;\,' + c('{{yi}}') + ')$.']
    return var(r'On applique au point $M$ la translation de vecteur $\vec{u}$, puis la translation de'
               r' vecteur $\vec{v}$. On obtient le point $N$. Donne ses coordonnées.' + fig
               + '\n\n$N(?\\,;\\,?)$', blanks, steps,
               r'Compte les carreaux de chaque vecteur, puis fais les deux déplacements à la suite depuis $M$.',
               variables, conds)


S_A3 = []
for vi, vs in ((0, {'ux': 2, 'uy': 1, 'vx': 3, 'vy': 2, 'xm': 6, 'ym': 2}),
               (1, {'ux': 3, 'uy': -2, 'vx': 1, 'vy': 3, 'xm': 9, 'ym': 5})):
    full = dict(vs, xi=vs['xm'] + vs['ux'] + vs['vx'], yi=vs['ym'] + vs['uy'] + vs['vy'])
    juste = [str(full['xi']), str(full['yi'])]
    S_A3.append(spec(f'v{vi} : juste', vi, juste, 'correct', full))
    for lab, x, y, msg in (('seconde oubliée', vs['xm'] + vs['ux'], vs['ym'] + vs['uy'], M_A3_OUBLI),
                           ('v retranché', vs['xm'] + vs['ux'] - vs['vx'], vs['ym'] + vs['uy'] - vs['vy'], M_A3_MOINS),
                           ('première oubliée', vs['xm'] + vs['vx'], vs['ym'] + vs['vy'], M_A3_SEUL)):
        S_A3.append(spec(f'v{vi} : {lab} (abscisse)', vi, [str(x), juste[1]], 'incorrect', full, msg))
        S_A3.append(spec(f'v{vi} : {lab} (ordonnée)', vi, [juste[0], str(y)], 'incorrect', full, msg))

ajouter('A3-image-point-deux-translations', modele(
    'Image d\'un point par deux translations à la suite', N_SOM, '3-026', 2,
    [a3_var('-1 ; 14 ; -1 ; 11', 'positifs', (1, 7), (1, 3), '6..7', '2..3'),
     a3_var('-1 ; 14 ; -1 ; 11', 'mixtes', (3, 7), (3, 3), '8..10', '4..6')],
    S_A3,
    'Coordonnées de l\'image de M par la translation de vecteur u puis celle de vecteur v (u et v'
    ' lus sur le quadrillage) ; erreurs : une translation oubliée, v retranché', delay=60))


# --- P3 : deux déplacements ---
TRIPLETS = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15)]
M_P3_SOMME = ('Les longueurs ne s\'ajoutent pas : les deux déplacements forment un triangle rectangle,'
              ' utilise le théorème de Pythagore.')
M_P3_DIFF = 'Ce n\'est pas une différence : utilise le théorème de Pythagore dans le triangle rectangle.'
M_P3_RAC = 'Tu as trouvé le carré de la distance : prends sa racine carrée.'
V_P3_0 = var(r'Un bateau quitte le port. Il navigue ${{a}}~\unit{km}$ vers l\'est, puis ${{b}}~\unit{km}$'
             r' vers le nord. À quelle distance du port se trouve-t-il ?' + '\n\n$d = ?~\\unit{km}$',
             [case('{{d}}', [erreur('{{eval:a+b}}', M_P3_SOMME, 'Longueurs ajoutées'),
                             erreur('{{eval:b-a}}', M_P3_DIFF, 'Différence'),
                             erreur('{{eval:a*a+b*b}}', M_P3_RAC, 'Racine oubliée')])],
             [r'Le déplacement unique qui remplace les deux est leur somme : du port à l\'arrivée.',
              r'Les deux trajets sont perpendiculaires (est, puis nord) : le triangle est rectangle,'
              r' et d\'après le théorème de Pythagore, $d^2 = {{a}}^2 + {{b}}^2 = {{eval:a*a+b*b}}$.',
              r'$d = \sqrt{ {{eval:a*a+b*b}} } = ' + c('{{d}}~\\unit{km}') + '$, et non ${{eval:a+b}}~\\unit{km}$.'],
             'Dessine les deux trajets bout à bout, puis le trajet direct : quel triangle obtiens-tu ?',
             [('t', '0..4'), ('a', selon('t', [x[0] for x in TRIPLETS])),
              ('b', selon('t', [x[1] for x in TRIPLETS])), ('d', selon('t', [x[2] for x in TRIPLETS]))])

M_P3_R_MOINS = 'Tu as retranché les déplacements : on les ajoute, en comptant négatif un déplacement vers la gauche ou vers le bas.'
M_P3_R_PREM = 'Tu n\'as gardé que le premier déplacement : le second compte aussi.'
M_P3_R_SEC = 'Tu n\'as gardé que le second déplacement : le premier compte aussi.'


def depl(n, pos, neg):
    return ('{{if:' + n + '>0|{{' + n + '}} carreau(x) vers la ' + pos + '|{{eval:-' + n
            + '}} carreau(x) vers la ' + neg + '}}')


def depl_h(n):
    return ('{{if:' + n + '>0|{{' + n + '}} vers le haut|{{eval:-' + n + '}} vers le bas}}')


V_P3_1 = var(r'Un robot se déplace sur un quadrillage. Il fait ${{a}}$ carreau(x) vers la droite et'
             r' ${{b}}$ vers le haut, puis ' + depl('c', 'droite', 'gauche') + ' et ' + depl_h('d')
             + r'. Quel déplacement unique remplace ces deux déplacements ?' + '\n\n'
             r'Vers la droite : $?$ carreau(x) ; vers le haut : $?$ carreau(x).',
             [case('{{eval:a+c}}', [erreur('{{eval:a-c}}', M_P3_R_MOINS, 'Retranché'),
                                    erreur('{{a}}', M_P3_R_PREM, 'Premier seul'),
                                    erreur('{{c}}', M_P3_R_SEC, 'Second seul')]),
              case('{{eval:b+d}}', [erreur('{{eval:b-d}}', M_P3_R_MOINS, 'Retranché'),
                                    erreur('{{b}}', M_P3_R_PREM, 'Premier seul'),
                                    erreur('{{d}}', M_P3_R_SEC, 'Second seul')])],
             [r'Deux déplacements à la suite = un seul déplacement : leur somme.',
              r'Vers la droite : ${{a}} + {{eval:c;()}} = ' + c('{{eval:a+c}}') + r'$ ; vers le haut :'
              r' ${{b}} + {{eval:d;()}} = ' + c('{{eval:b+d}}') + r'$ (un déplacement vers la gauche ou vers'
              r' le bas compte en négatif).'],
             'Compte un déplacement vers la gauche ou vers le bas en négatif, puis ajoute.',
             [('a', '2..6'), ('b', '2..6'), ('c', '-5..5'), ('d', '-5..5')],
             ['c != 0', 'd != 0', 'a+c > 0', 'b+d > 0', 'c*d < 0'])
S_P3 = [spec('v0 : 3-4-5', 0, '5', 'correct', {'t': 0, 'a': 3, 'b': 4, 'd': 5}),
        spec('v0 : longueurs ajoutées', 0, '7', 'incorrect', {'t': 0, 'a': 3, 'b': 4, 'd': 5}, M_P3_SOMME),
        spec('v0 : différence', 0, '1', 'incorrect', {'t': 0, 'a': 3, 'b': 4, 'd': 5}, M_P3_DIFF),
        spec('v0 : racine oubliée', 0, '25', 'incorrect', {'t': 0, 'a': 3, 'b': 4, 'd': 5}, M_P3_RAC),
        spec('v0 : 5-12-13', 0, '13', 'correct', {'t': 2, 'a': 5, 'b': 12, 'd': 13})]
V1 = {'a': 4, 'b': 3, 'c': -2, 'd': 5}
S_P3 += [spec('v1 : juste', 1, ['2', '8'], 'correct', V1),
         spec('v1 : retranché (droite)', 1, ['6', '8'], 'incorrect', V1, M_P3_R_MOINS),
         spec('v1 : premier seul (droite)', 1, ['4', '8'], 'incorrect', V1, M_P3_R_PREM),
         spec('v1 : second seul (droite)', 1, ['-2', '8'], 'incorrect', V1, M_P3_R_SEC),
         spec('v1 : retranché (haut)', 1, ['2', '-2'], 'incorrect', V1, M_P3_R_MOINS),
         spec('v1 : premier seul (haut)', 1, ['2', '3'], 'incorrect', V1, M_P3_R_PREM),
         spec('v1 : second seul (haut)', 1, ['2', '5'], 'incorrect', V1, M_P3_R_SEC)]
ajouter('P3-probleme-deux-deplacements', modele(
    'Problème : deux déplacements à la suite', N_SOM, '3-026', 2, [V_P3_0, V_P3_1], S_P3,
    'Somme de deux déplacements : distance au port (Pythagore : la longueur de u + v n\'est pas la'
    ' somme des longueurs) ; déplacement unique d\'un robot ; erreurs : longueurs ajoutées,'
    ' différence, racine oubliée, un déplacement oublié', delay=90))


# =============================================================================================
# D. Relation de Chasles (3-027)
# =============================================================================================

ajouter('C7-cours-carte-chasles', modele(
    'Cours : la relation de Chasles', N_SOM, '3-027', 1,
    [carte_v('Que dit la **relation de Chasles** ?',
             [r'Pour tous points $A$, $B$, $C$ : $\boxed{' + vec('AB') + ' + ' + vec('BC') + ' = ' + vec('AC')
              + r'}$. L\'extrémité du premier vecteur est l\'origine du second.',
              r'Aller de $A$ à $B$, puis de $B$ à $C$, c\'est aller de $A$ à $C$.',
              r'$' + vec('AB') + ' + ' + vec('BA') + ' = ' + vec('AA') + r' = \vec{0}$.',
              r'On peut changer l\'ordre des termes : $' + vec('BC') + ' + ' + vec('AB') + ' = ' + vec('AB')
              + ' + ' + vec('BC') + ' = ' + vec('AC') + r'$. On peut aussi « passer par » un point $M$ :'
              r' $' + vec('AC') + ' = ' + vec('AM') + ' + ' + vec('MC') + '$.'],
             'Les lettres du milieu se « touchent » : $A\\underline{B}$ puis $\\underline{B}C$.')],
    [], 'Carte de cours : AB + BC = AC, AB + BA = 0, ordre des termes, passer par un point M',
    cours=True, carte=True))

H_C8 = ('Relation de Chasles : $' + vec('AB') + ' + ' + vec('BC') + ' = ' + vec('AC')
        + r'$, l\'extrémité du premier vecteur est l\'origine du second.')
ajouter('C8-cours-vrai-faux-chasles', modele(
    'Cours : relation de Chasles, vrai ou faux', N_SOM, '3-027', 1,
    [vrai_faux(r'Pour tous points $A$, $B$, $C$ : $' + vec('AB') + ' + ' + vec('BC') + ' = ' + vec('AC') + '$.',
               True, [r'C\'est la relation de Chasles : aller de $A$ à $B$, puis de $B$ à $C$, c\'est aller'
                      r' de $A$ à $C$.', r'Elle vaut pour tous points, alignés ou non.'], H_C8),
     vrai_faux(r'Pour tous points $A$, $B$, $C$ : $' + vec('AB') + ' + ' + vec('AC') + ' = ' + vec('BC') + '$.',
               False, [r'Les deux vecteurs partent de $A$ : ils ne sont pas bout à bout, la relation de'
                       r' Chasles ne s\'applique pas ainsi.',
                       r'En revanche, $' + vec('BA') + ' + ' + vec('AC') + ' = ' + vec('BC') + '$.'], H_C8),
     vrai_faux(r'Pour tous points $A$ et $B$ : $' + vec('AB') + ' + ' + vec('BA') + r' = \vec{0}$.', True,
               [r'D\'après la relation de Chasles, $' + vec('AB') + ' + ' + vec('BA') + ' = ' + vec('AA') + '$.',
                r'$' + vec('AA') + r'$ est le vecteur nul : aller de $A$ à $B$ puis revenir, c\'est rester'
                r' en $A$.'], H_C8),
     vrai_faux(r'Comme $' + vec('AB') + ' + ' + vec('BC') + ' = ' + vec('AC') + r'$, on a toujours'
               r' $AB + BC = AC$ pour les longueurs.', False,
               [r'La relation de Chasles porte sur les vecteurs, pas sur les longueurs.',
                r'Pour les longueurs, $AB + BC = AC$ seulement si $B$ est sur le segment $[AC]$ ; sinon'
                r' $AB + BC > AC$.'], H_C8)],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, True) + specs_vf(3, False),
    'Vrai ou faux : AB + BC = AC (vrai) ; AB + AC = BC (faux) ; AB + BA = 0 (vrai) ; longueurs'
    ' (faux)', cours=True))

H_M4 = r'Pour appliquer la relation de Chasles, il faut que les vecteurs soient bout à bout.'
ajouter('M4-methode-chasles-quelle-ecriture', modele(
    'Méthode : relation de Chasles, quelle écriture ?', N_SOM, '3-027', 1,
    [choix(r'Pour simplifier $' + vec('BC') + ' + ' + vec('AB') + r'$, on commence par…',
           r'changer l\'ordre des termes : $' + vec('AB') + ' + ' + vec('BC') + '$',
           [r'rien : on ne peut pas simplifier', r'écrire $' + vec('BA') + ' + ' + vec('BC') + '$',
            r'écrire $' + vec('AB') + ' + ' + vec('CB') + '$'],
           [r'L\'ordre des termes d\'une somme de vecteurs ne compte pas : on écrit $' + vec('AB') + ' + '
            + vec('BC') + r'$, bout à bout.', r'Puis la relation de Chasles donne $' + vec('AC') + '$.'
            r' Remplacer $' + vec('AB') + '$ par $' + vec('BA') + r'$ change le vecteur.'], H_M4),
     choix(r'Pour écrire le vecteur $' + vec('AC') + r'$ comme une somme qui passe par le point $M$, on'
           r' écrit…',
           r'$' + vec('AM') + ' + ' + vec('MC') + '$',
           [r'$' + vec('AM') + ' + ' + vec('CM') + '$', r'$' + vec('MA') + ' + ' + vec('MC') + '$',
            r'$' + vec('AC') + ' + ' + vec('CM') + '$'],
           [r'On part de $A$, on passe par $M$, on arrive en $C$ : $' + vec('AC') + ' = ' + vec('AM') + ' + '
            + vec('MC') + '$.', r'Dans les autres écritures, les vecteurs ne sont pas bout à bout, ou'
            r' n\'arrivent pas en $C$.'], H_M4)],
    specs_choix(0, 'changer l\'ordre', ['impossible', 'BA', 'CB'])
    + specs_choix(1, 'AM + MC', ['AM + CM', 'MA + MC', 'AC + CM']),
    'Choisir l\'écriture sans calculer : changer l\'ordre des termes ; passer par un point M'))


# --- A4 : compléter une relation de Chasles (lettres tirées) ---
LETTRES = [('A', 'B', 'C', 'D', 'M'), ('E', 'F', 'G', 'H', 'K'), ('R', 'S', 'T', 'U', 'N'),
           ('I', 'J', 'K', 'L', 'P')]


def L(k):
    return selon('j', [s[k] for s in LETTRES])


A_, B_, C_, D_, M_ = (L(k) for k in range(5))
TROU = r'\square'
H_A4 = r'Dans la relation de Chasles, l\'extrémité d\'un vecteur est l\'origine du suivant.'
ajouter('A4-completer-relation-chasles', modele(
    'Compléter une relation de Chasles', N_SOM, '3-027', 2,
    [choix(r'Quelle lettre faut-il écrire à la place de $' + TROU + r'$ ?' + '\n\n$$'
           + r'\overrightarrow{' + A_ + M_ + r'} + \overrightarrow{' + M_ + TROU + r'} = \overrightarrow{'
           + A_ + C_ + '}$$',
           '$' + C_ + '$', ['$' + A_ + '$', '$' + M_ + '$'],
           [r'On part de $' + A_ + r'$, on passe par $' + M_ + r'$ et l\'on doit arriver en $' + C_ + '$.',
            r'$\overrightarrow{' + A_ + M_ + r'} + \overrightarrow{' + M_ + c(C_) + r'} = \overrightarrow{'
            + A_ + C_ + '}$.'], H_A4, [('j', '0..3')]),
     choix(r'Quelle lettre faut-il écrire à la place de $' + TROU + r'$ ?' + '\n\n$$'
           + r'\overrightarrow{' + TROU + B_ + r'} + \overrightarrow{' + B_ + C_ + r'} = \overrightarrow{'
           + A_ + C_ + '}$$',
           '$' + A_ + '$', ['$' + C_ + '$', '$' + B_ + '$'],
           [r'Le résultat part de $' + A_ + r'$ : le premier vecteur doit partir de $' + A_ + '$.',
            r'$\overrightarrow{' + c(A_) + B_ + r'} + \overrightarrow{' + B_ + C_ + r'} = \overrightarrow{'
            + A_ + C_ + '}$.'], H_A4, [('j', '0..3')]),
     choix(r'Quelle lettre faut-il écrire à la place de $' + TROU + r'$ ?' + '\n\n$$'
           + r'\overrightarrow{' + A_ + B_ + r'} + \overrightarrow{' + B_ + C_ + r'} + \overrightarrow{'
           + C_ + TROU + r'} = \overrightarrow{' + A_ + D_ + '}$$',
           '$' + D_ + '$', ['$' + A_ + '$', '$' + C_ + '$', '$' + B_ + '$'],
           [r'$\overrightarrow{' + A_ + B_ + r'} + \overrightarrow{' + B_ + C_ + r'} = \overrightarrow{'
            + A_ + C_ + r'}$ ; il faut ensuite aller de $' + C_ + '$ à $' + D_ + '$.',
            r'$\overrightarrow{' + A_ + B_ + r'} + \overrightarrow{' + B_ + C_ + r'} + \overrightarrow{'
            + C_ + c(D_) + r'} = \overrightarrow{' + A_ + D_ + '}$.'], H_A4, [('j', '0..3')])],
    specs_choix(0, 'C', ['A, l\'origine', 'M, recopiée'], {'j': 0})
    + specs_choix(1, 'A', ['C', 'B, recopiée'], {'j': 1})
    + specs_choix(2, 'D', ['A', 'C, recopiée', 'B'], {'j': 2}),
    'Compléter une relation de Chasles (lettre manquante, lettres tirées) : AM + M… = AC ;'
    ' …B + BC = AC ; AB + BC + C… = AD', delay=30))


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
