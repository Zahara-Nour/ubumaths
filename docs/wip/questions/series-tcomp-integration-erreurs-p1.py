"""Ajoute les erreurs prévues à 12 modèles publiés repris dans les séries du chapitre Intégration (Tle compl.),
partie 1 et Préparation.

Chantier series-tcomp-integration. Phase 0 validée par David (journal, « Erreurs prévues des 21 publiés »). Source :
l'instantané de prod `scripts/questions/tcomp-series-integration-publies/` ; sortie :
`scripts/questions/tcomp-series-integration-erreurs/` (même dossier que les autres parties, ids disjoints).

Seuls changent : `expectedErrors` des cases signalées par `question:specs` (« aucune erreur prévue ») et les
`testSpecs` (une spec `incorrect` par erreur, avec son message, ajoutée à la fin). Rien d'autre : contrôlé à la fin
du script face à la source.

Chaque erreur est écrite comme une expression (`{{eval:…}}`, ou `{{if:…|…|…}}`), évaluée ici sur TOUS les tirages
(énumération complète des variables et des conditions) : aucune ne vaut la bonne réponse ni une autre erreur de la
même case sur un tirage. D'où, sur quelques cases, moins de trois erreurs.

Usage : python3 docs/wip/questions/series-tcomp-integration-erreurs-p1.py
"""
import copy
import itertools
import json
import math
import os
import re
from fractions import Fraction

SOURCE = 'scripts/questions/tcomp-series-integration-publies'
SORTIE = 'scripts/questions/tcomp-series-integration-erreurs'


# ---------------------------------------------------------------------------------------------
# Écriture des erreurs : X = calcul, G = calcul gardé par une condition (deux branches, même message)
# ---------------------------------------------------------------------------------------------

def X(expr, message, label, fmt=''):
    return {'answer': '{{eval:' + _fmt(expr, fmt) + '}}', 'message': message, 'label': label}


def G(cond, expr_vrai, expr_faux, message, label, fmt=''):
    return {'answer': '{{if:' + cond + '|{{eval:' + _fmt(expr_vrai, fmt) + '}}|{{eval:' + _fmt(expr_faux, fmt)
                      + '}}}}', 'message': message, 'label': label}


def L(latex, message, label):
    """Réponse écrite telle quelle (valeur exacte non rationnelle)."""
    return {'answer': latex, 'message': message, 'label': label}


def _fmt(expr, fmt):
    if fmt.startswith('['):
        return '(' + expr + ')' + fmt
    return expr + fmt


# ---------------------------------------------------------------------------------------------
# Évaluateur des gabarits (même syntaxe que le moteur, pour les cas présents ici)
# ---------------------------------------------------------------------------------------------

LITTERAUX = {'\\ln(2)': math.log(2)}


def _py(expr):
    expr = re.sub(r'\[[a-z]+\^?\d?\]', '', expr)  # unités
    expr = expr.replace('^', '**').replace('&&', ' and ').replace('||', ' or ')
    return re.sub(r'\b(\d+)\b', r'F(\1)', expr)  # calcul exact


def _valeur(expr, env):
    v = eval(_py(expr), {'abs': abs, 'max': max, 'min': min, 'F': Fraction}, dict(env))
    return Fraction(v) if isinstance(v, int) else v


def _fermante(s, i):
    """Indice de la fin du `{{…}}` ouvert en i."""
    prof = 0
    while i < len(s):
        if s.startswith('{{', i):
            prof += 1
            i += 2
        elif s.startswith('}}', i):
            prof -= 1
            i += 2
            if prof == 0:
                return i
        else:
            i += 1
    raise ValueError(s)


def _separe(corps):
    """Découpe le corps d'un `{{if:…}}` sur les `|` de premier niveau (hors `||`)."""
    parts, prof, cur, i = [], 0, '', 0
    while i < len(corps):
        if corps.startswith('{{', i):
            prof += 1
            cur += '{{'
            i += 2
        elif corps.startswith('}}', i):
            prof -= 1
            cur += '}}'
            i += 2
        elif corps.startswith('||', i):
            cur += '||'
            i += 2
        elif corps[i] == '|' and prof == 0:
            parts.append(cur)
            cur = ''
            i += 1
        else:
            cur += corps[i]
            i += 1
    parts.append(cur)
    return parts


def evalue(gabarit, env):
    """Valeur numérique d'un gabarit fait d'un seul `{{eval}}` / `{{if}}`, ou d'un littéral connu."""
    g = gabarit.strip()
    if g in LITTERAUX:
        return LITTERAUX[g]
    assert g.startswith('{{') and _fermante(g, 0) == len(g), g
    corps = g[2:-2]
    if corps.startswith('eval:'):
        return _valeur(corps[5:].split(';')[0], env)
    if corps.startswith('if:'):
        cond, vrai, faux = _separe(corps[3:])
        return evalue(vrai if _valeur(cond, env) else faux, env)
    raise ValueError(g)


# ---------------------------------------------------------------------------------------------
# Tirages : énumération complète des variables d'une variation
# ---------------------------------------------------------------------------------------------

def tirages(variation):
    noms, domaines = [], []
    derivees = []
    for v in variation.get('variables', []):
        e = v['expression']
        if e.startswith('eval:'):
            derivees.append((v['name'], e[5:]))
            continue
        noms.append(v['name'])
        domaines.append(e)
    conditions = variation.get('conditions') or []

    def valeurs(e, env):
        exclus = None
        if '!' in e:
            e, exclus = e.split('!')
        signe = e.endswith(';±')
        e = e.removesuffix(';±')
        if '..' in e:
            lo, hi = e.split('..')
            vals = list(range(int(lo), int(hi) + 1))
        else:
            vals = [int(x) for x in e.split('|')]
        if signe:
            vals = sorted(set(vals + [-x for x in vals]))
        if exclus:
            vals = [x for x in vals if x != env[exclus]]
        return vals

    def rec(i, env):
        if i == len(noms):
            env = dict(env)
            for n, e in derivees:
                env[n] = _valeur(e, env)
            if all(_valeur(c, env) for c in conditions):
                yield env
            return
        for x in valeurs(domaines[i], env):
            yield from rec(i + 1, {**env, noms[i]: Fraction(x)})

    return list(rec(0, {}))


def egal(x, y):
    return abs(float(x) - float(y)) < 1e-9


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

# 6ed907d7 — aire d'une figure simple
M_LARGEUR = 'Relis la largeur : c\'est la longueur de l\'intervalle, borne de droite moins borne de gauche.'
M_RECT_DEMI = 'Le domaine est un rectangle : son aire est largeur fois hauteur, sans diviser par 2.'
M_TRI_DEMI = 'Le domaine est un triangle : son aire est base fois hauteur, divisé par 2.'
M_BASE_TRI = 'Relis la base du triangle : c\'est la longueur de l\'intervalle, borne de droite moins borne de gauche.'
M_TRAP_UNE = 'Le domaine est un trapèze : multiplie la largeur par la moyenne des deux hauteurs, pas par une seule.'
M_TRAP_DEMI = 'Le domaine est un trapèze : la somme des deux hauteurs se divise par 2.'
M_COMP_RECT = 'La partie de droite est un triangle : son aire est base fois hauteur, divisé par 2.'
M_COMP_TOUT_TRI = 'La partie de gauche est un rectangle : on ne divise par 2 que l\'aire du triangle.'
M_COMP_RECT_OUBLIE = 'Le domaine a deux parties : ajoute l\'aire du rectangle de gauche à celle du triangle.'

# a32e6d38 — aire algébrique
M_ALG_GEO = 'Sous l\'axe des abscisses, l\'aire compte négativement dans l\'intégrale : retranche-la.'
M_ALG_SIGNE = 'Vérifie le signe : la partie au-dessus de l\'axe compte positivement, celle en dessous négativement.'
M_ALG_DEMI = 'Les deux parties sont des triangles : leur aire est base fois hauteur, divisé par 2.'
M_AIRE_INTEGRALE = 'On demande une aire : elle est positive, la partie sous l\'axe s\'ajoute au lieu de se retrancher.'
M_AIRE_TRI_OUBLIE = 'Le domaine a deux triangles, de part et d\'autre de l\'axe : ajoute leurs deux aires.'
M_CONST_NEG = 'La fonction est négative : son intégrale est négative, c\'est l\'opposé de l\'aire.'
M_VALEURS = 'L\'intégrale n\'est pas la différence des valeurs de f : c\'est une aire, ici largeur fois hauteur.'

# 3b396d9c — Chasles
M_CH_SOUS = 'La relation de Chasles ajoute les intégrales sur deux intervalles qui se suivent : ne les soustrais pas.'
M_CH_SIGNE = 'Les deux intervalles se suivent dans le bon sens : on ajoute les intégrales, sans changer le signe.'
M_CH_UNE = 'Une seule intégrale ne suffit pas : la relation de Chasles les ajoute toutes les deux.'
M_CH_AJOUT = 'Écris la relation de Chasles avec l\'intégrale cherchée : elle se calcule par une soustraction.'
M_CH_ORDRE = 'Soustrais dans le bon ordre : l\'intégrale sur le grand intervalle moins celle sur le petit.'
M_CH_RECOPIE = 'Tu as recopié une intégrale de l\'énoncé : écris la relation de Chasles avec l\'intégrale cherchée.'
M_BORNES_SIGNE = 'Échanger les bornes change le signe de l\'intégrale.'
M_BORNES_NULLE = 'Une intégrale aux bornes échangées n\'est pas nulle : c\'est l\'opposée de l\'intégrale donnée.'

# dd0ee69a — encadrement
M_ENC_ECHANGE = 'Tu as échangé les deux bornes de l\'encadrement : la plus petite valeur va à gauche.'
M_ENC_LARGEUR = 'La longueur de l\'intervalle est la borne de droite moins la borne de gauche : on compte les écarts,' \
                ' pas les nombres entiers.'
M_ENC_DECROIT = 'La fonction est décroissante : sa plus petite valeur est atteinte en 3, la plus grande en 0.'
M_ENC_FOIS3 = 'Multiplie par la longueur de l\'intervalle, ici 3 : l\'intégrale d\'une constante vaut cette constante' \
              ' fois la longueur.'
M_ENC_LONGUEUR = 'La longueur de l\'intervalle de 0 à 3 est 3 : on compte les écarts, pas les graduations.'

# 822d0318 — rectangles
M_RECT_COTE = 'Relis l\'énoncé : la hauteur de chaque rectangle se prend de l\'autre côté de l\'intervalle.'
M_RECT_LARGEUR = 'Chaque rectangle a pour aire largeur fois hauteur : multiplie la somme des hauteurs par la largeur.'
M_RECT_EXACTE = 'Tu as donné la valeur de l\'intégrale : on demande la somme des aires des rectangles, qui en est' \
                ' une valeur approchée.'

# 4625cdec — trapèzes
M_TRAP_GAUCHE = 'La fonction ajoute l\'aire de trapèzes, pas de rectangles : chaque terme utilise les deux valeurs' \
                ' de f, au début et à la fin de l\'intervalle.'
M_TRAP_SANS2 = 'Relis la ligne de la boucle : chaque trapèze est divisé par 2.'
M_TRAP_EXACTE = 'Tu as donné la valeur exacte de l\'intégrale : la fonction renvoie une valeur approchée, à calculer' \
                ' pas à pas.'

# 4cf87b77, e05ecec7 — Monte-Carlo
M_MC_SANS16 = 'Relis la dernière ligne : la proportion de points sous la courbe est multipliée par l\'aire du' \
              ' rectangle.'
M_MC_SANS_N = 'Relis la dernière ligne : on divise par le nombre de points tirés.'
M_MC_HAUTEUR = 'L\'aire du rectangle où l\'on tire les points est largeur fois hauteur : relis la dernière ligne.'
M_MC_SANS_N_PARA = 'Relis la dernière ligne : la fonction renvoie la proportion, le compteur divisé par le nombre de' \
                   ' points.'
M_MC_COMPLEMENT = 'Le compteur compte les points sous la parabole : la proportion est celle de ces points-là.'
M_MC_VIRGULE = 'On divise par 10 000 : vérifie la place de la virgule.'

# dc220b3b, e206964d — figures composées
M_FC_DEMI_TRI = 'L\'aire d\'un triangle rectangle est le produit des côtés de l\'angle droit, divisé par 2.'
M_FC_DEMI_TRI_BH = 'L\'aire d\'un triangle est base fois hauteur, divisé par 2.'
M_FC_OUBLI = 'La figure a deux parties : ajoute l\'aire de la seconde à celle du rectangle.'
M_FC_RETRANCHE = 'Les deux parties sont accolées : on ajoute leurs aires, on ne les retranche pas.'
M_FC_DISQUE = 'C\'est un demi-disque : son aire est la moitié de celle du disque.'
M_FC_RAYON = 'Le rayon est la moitié du diamètre : prends-le pour calculer l\'aire du demi-disque.'
M_FC_OUBLI_PARA = 'La figure a deux parties : ajoute l\'aire du triangle à celle du parallélogramme.'
M_FR_AJOUTE = 'On a retiré une partie : son aire se retranche, elle ne s\'ajoute pas.'
M_FR_DEMI = 'Le coin retiré est un triangle rectangle : son aire est le produit des côtés de l\'angle droit, divisé' \
            ' par 2.'
M_FR_OUBLI = 'Retranche l\'aire du coin coupé à celle du rectangle.'
M_FR_RAYON = 'Le rayon du disque est la moitié du côté du carré.'
M_FR_DISQUE_SEUL = 'Tu as calculé l\'aire du disque retiré : on demande celle de ce qui reste dans le carré.'
M_CADRE_UN = 'La bordure fait 1 cm de chaque côté : le rectangle intérieur est plus court de 2 cm dans chaque sens.'
M_CADRE_OUBLI = 'Retranche l\'aire du rectangle intérieur à celle du grand rectangle.'
M_CADRE_AJOUTE = 'Le rectangle intérieur est retiré : son aire se retranche, elle ne s\'ajoute pas.'

# 72ac333e, f3ae46e9 — aire d'un triangle
M_T_DEMI = 'Tu as oublié de diviser par 2 : l\'aire d\'un triangle est la moitié de celle du rectangle.'
M_T_SOMME = 'On multiplie les deux longueurs, on ne les additionne pas : l\'aire d\'un triangle est un produit' \
            ' divisé par 2.'
M_T_FOIS2 = 'On divise par 2, on ne multiplie pas : l\'aire d\'un triangle est la moitié de celle du rectangle.'

# ---------------------------------------------------------------------------------------------
# Erreurs : id8 → [(variation, case, [erreurs])], variation et case comptées depuis 0
# ---------------------------------------------------------------------------------------------

D = ';d'
UNITES = ['mm', 'cm', 'dm', 'm', 'dam', 'hm', 'km']


def triangle(vi):
    u = '[' + UNITES[vi] + '^2]'
    return (vi, 0, [X('a*b', M_T_DEMI, 'Oubli du ½', u),
                    X('(a+b)/2', M_T_SOMME, 'Somme divisée par 2', u),
                    X('2*a*b', M_T_FOIS2, 'Multiplié par 2', u)])


ERREURS = {
    '6ed907d7': [
        (0, 0, [G('a*(a+b)==0', 'c*(b-a+1)', 'c*b', M_LARGEUR, 'Largeur mal lue'),
                X('c*(b-a)/2', M_RECT_DEMI, 'Divisé par 2')]),
        (1, 0, [X('m*L^2', M_TRI_DEMI, 'Oubli du ½'),
                G('a<0 && a+L>0', 'm*(a+L)*L/2', 'm*(L+1)*L/2', M_BASE_TRI, 'Base mal lue')]),
        (2, 0, [X('p*L', M_TRAP_UNE, 'Hauteur de gauche seule'),
                X('q*L', M_TRAP_UNE, 'Hauteur de droite seule'),
                X('(p+q)*L', M_TRAP_DEMI, 'Oubli du ½')]),
        (3, 0, [X('h*(L1+L2)', M_COMP_RECT, 'Triangle compté comme un rectangle'),
                X('h*(L1+L2)/2', M_COMP_TOUT_TRI, 'Tout divisé par 2'),
                X('h*L2/2', M_COMP_RECT_OUBLIE, 'Rectangle oublié')]),
    ],
    'a32e6d38': [
        (0, 0, [X('(d^2+c^2)/2', M_ALG_GEO, 'Aire géométrique'),
                X('(c^2-d^2)/2', M_ALG_SIGNE, 'Signe'),
                X('d^2-c^2', M_ALG_DEMI, 'Oubli du ½')]),
        (1, 0, [X('(d^2-c^2)/2', M_AIRE_INTEGRALE, 'Intégrale au lieu de l\'aire'),
                X('d^2+c^2', M_ALG_DEMI, 'Oubli du ½'),
                X('d^2/2', M_AIRE_TRI_OUBLIE, 'Triangle sous l\'axe oublié')]),
        (2, 0, [X('h*(b-a)', M_CONST_NEG, 'Aire positive'),
                G('a==0', '-h*(b+1)', '-h*b', M_LARGEUR, 'Largeur mal lue'),
                X('0', M_VALEURS, 'f(b) − f(a)')]),
    ],
    '3b396d9c': [
        (0, 0, [X('p-q', M_CH_SOUS, 'Soustraction'),
                X('-(p+q)', M_CH_SIGNE, 'Signe'),
                G('p^2==4*q^2', 'p', 'q', M_CH_UNE, 'Une seule intégrale')]),
        (1, 0, [X('r+p', M_CH_AJOUT, 'Addition'),
                X('p-r', M_CH_ORDRE, 'Soustraction à l\'envers'),
                G('p==2*r', 'p', 'r', M_CH_RECOPIE, 'Intégrale recopiée')]),
        (2, 0, [X('p', M_BORNES_SIGNE, 'Signe oublié'),
                X('0', M_BORNES_NULLE, 'Intégrale nulle')]),
    ],
    'dd0ee69a': [
        (0, 0, [X('M*(b-a)', M_ENC_ECHANGE, 'Bornes échangées')]),
        (0, 1, [X('m*(b-a)', M_ENC_ECHANGE, 'Bornes échangées'),
                X('M*(b-a+1)', M_ENC_LARGEUR, 'Longueur de l\'intervalle')]),
        (1, 0, [X('3*c', M_ENC_DECROIT, 'f(0) et f(3) inversés'),
                X('c/4', M_ENC_FOIS3, 'Sans multiplier par 3'),
                X('c', M_ENC_LONGUEUR, 'Longueur 4')]),
        (1, 1, [X('3*c/4', M_ENC_DECROIT, 'f(0) et f(3) inversés'),
                X('c', M_ENC_FOIS3, 'Sans multiplier par 3'),
                X('4*c', M_ENC_LONGUEUR, 'Longueur 4')]),
    ],
    '822d0318': [
        (0, 0, [G('s==0', '(n+1)*(2*n+1)/(6*n^2)', '(n-1)*(2*n-1)/(6*n^2)', M_RECT_COTE, 'Gauche et droite'),
                G('s==0', '(n-1)*(2*n-1)/(6*n)', '(n+1)*(2*n+1)/(6*n)', M_RECT_LARGEUR, 'Largeur oubliée'),
                X('1/3', M_RECT_EXACTE, 'Valeur de l\'intégrale')]),
        (1, 0, [{'answer': '{{if:n==2|{{if:s==0|{{eval:(1/2)*(2/3+1/2)}}|{{eval:(1/2)*(1+2/3)}}}}|{{if:s==0|'
                           '{{eval:(1/4)*(4/5+2/3+4/7+1/2)}}|{{eval:(1/4)*(1+4/5+2/3+4/7)}}}}}}',
                 'message': M_RECT_COTE, 'label': 'Gauche et droite'},
                {'answer': '{{if:n==2|{{if:s==0|{{eval:1+2/3}}|{{eval:2/3+1/2}}}}|{{if:s==0|'
                           '{{eval:1+4/5+2/3+4/7}}|{{eval:4/5+2/3+4/7+1/2}}}}}}',
                 'message': M_RECT_LARGEUR, 'label': 'Largeur oubliée'},
                L('\\ln(2)', M_RECT_EXACTE, 'Valeur de l\'intégrale')]),
        (2, 0, [G('s==0', '5*m/2+2*p', '3*m/2+2*p', M_RECT_COTE, 'Gauche et droite'),
                G('s==0', '3*m+4*p', '5*m+4*p', M_RECT_LARGEUR, 'Largeur oubliée'),
                X('2*m+2*p', M_RECT_EXACTE, 'Valeur de l\'intégrale')]),
    ],
    '4625cdec': [
        (0, 0, [X('h^3*(n-1)*n*(2*n-1)/6', M_TRAP_GAUCHE, 'Rectangles à gauche'),
                X('2*r', M_TRAP_SANS2, 'Oubli du /2'),
                X('B^3/3', M_TRAP_EXACTE, 'Valeur de l\'intégrale')]),
    ],
    '4cf87b77': [
        (0, 0, [X('c/1000', M_MC_SANS16, 'Sans × 16', D),
                X('16*c', M_MC_SANS_N, 'Sans / N'),
                X('8*c/1000', M_MC_HAUTEUR, '× 8 au lieu de × 16', D)]),
    ],
    'dc220b3b': [
        (0, 0, [X('L*l+t*l', M_FC_DEMI_TRI, 'Oubli du ½', D),
                X('L*l', M_FC_OUBLI, 'Triangle oublié', D),
                X('L*l-t*l/2', M_FC_RETRANCHE, 'Retranché', D)]),
        (1, 0, [X('L*d+314*r^2/100', M_FC_DISQUE, 'Disque entier', D),
                X('L*d', M_FC_OUBLI, 'Demi-disque oublié', D),
                X('L*d+157*d^2/100', M_FC_RAYON, 'Diamètre pris pour rayon', D)]),
        (2, 0, [X('b*h+b*t', M_FC_DEMI_TRI_BH, 'Oubli du ½', D),
                X('b*h', M_FC_OUBLI_PARA, 'Triangle oublié', D),
                X('b*h-b*t/2', M_FC_RETRANCHE, 'Retranché', D)]),
    ],
    'e206964d': [
        (0, 0, [X('L*l+u*v/2', M_FR_AJOUTE, 'Ajouté', D),
                X('L*l-u*v', M_FR_DEMI, 'Oubli du ½', D),
                X('L*l', M_FR_OUBLI, 'Coin oublié', D)]),
        (1, 0, [X('c^2+314*r^2/100', M_FR_AJOUTE, 'Ajouté', D),
                X('c^2-314*c^2/100', M_FR_RAYON, 'Côté pris pour rayon', D),
                X('314*r^2/100', M_FR_DISQUE_SEUL, 'Aire du disque', D)]),
        (2, 0, [X('L+l-1', M_CADRE_UN, 'Bordure retirée une fois'),
                X('L*l', M_CADRE_OUBLI, 'Intérieur oublié'),
                X('L*l+(L-2)*(l-2)', M_CADRE_AJOUTE, 'Ajouté')]),
    ],
    '72ac333e': [triangle(vi) for vi in range(7)],
    'f3ae46e9': [triangle(vi) for vi in range(7)],
    'e05ecec7': [
        (0, 0, [X('c', M_MC_SANS_N_PARA, 'Compteur'),
                X('1-c/10000', M_MC_COMPLEMENT, 'Complément', D),
                X('c/1000', M_MC_VIRGULE, 'Virgule', D)]),
    ],
}

# Cases à moins de trois erreurs, et pourquoi (dit au rapport)
MOINS_DE_TROIS = {
    ('6ed907d7', 0, 0): 'le périmètre vaut la bonne réponse (4 sur 4, 3 sur 6) ou l\'autre erreur, la somme largeur'
                        ' + hauteur aussi (2 sur 2)',
    ('6ed907d7', 1, 0): 'la différence des valeurs de f (m L) vaut la bonne réponse quand L = 2',
    ('3b396d9c', 2, 0): 'l\'inverse (1/p) vaut l\'erreur « signe oublié » quand p = ±1',
    ('dd0ee69a', 0, 0): 'quand m = 0, la borne vaut 0 et toute erreur de produit aussi ; sans (b − a), largeur b ou'
                        ' b − a + 1 valent la bonne réponse ou l\'erreur « échangées » sur des tirages',
    ('dd0ee69a', 0, 1): 'sans (b − a) vaut la bonne réponse quand b − a = 1, largeur b quand a = 0',
}


# ---------------------------------------------------------------------------------------------
# Balayage des tirages : aucune erreur ne vaut la bonne réponse ni une autre erreur de la case
# ---------------------------------------------------------------------------------------------

def balaye(id8, m):
    nb = 0
    for vi, ci, erreurs in ERREURS[id8]:
        variation = m['variations'][vi]
        bonne = variation['blanks'][ci]['expectedAnswer']
        tous = tirages(variation)
        assert tous, f'{id8} v{vi}: aucun tirage'
        for env in tous:
            vals = [evalue(bonne, env)] + [evalue(e['answer'], env) for e in erreurs]
            for i, j in itertools.combinations(range(len(vals)), 2):
                assert not egal(vals[i], vals[j]), \
                    f'{id8} v{vi} case {ci}: {"bonne" if i == 0 else erreurs[i - 1]["label"]} = ' \
                    f'{erreurs[j - 1]["label"]} pour {dict((k, str(v)) for k, v in env.items())}'
            nb += 1
        assert len(erreurs) == 3 or (id8, vi, ci) in MOINS_DE_TROIS, (id8, vi, ci)
    return nb


# ---------------------------------------------------------------------------------------------
# Specs : une par erreur, sur un tirage choisi (le premier qui n'est pas pris par une garde)
# ---------------------------------------------------------------------------------------------

def latex(v, fmt_decimal, unite):
    if isinstance(v, float):
        raise ValueError(v)
    v = Fraction(v)
    signe = '-' if v < 0 else ''
    v = abs(v)
    if v.denominator == 1:
        s = str(v.numerator)
    elif fmt_decimal:
        d = v.denominator
        while d % 2 == 0:
            d //= 2
        while d % 5 == 0:
            d //= 5
        assert d == 1, v
        s = ('%.6f' % float(v)).rstrip('0').replace('.', '{,}')
    else:
        s = '\\frac{%d}{%d}' % (v.numerator, v.denominator)
    return signe + s + ('\\unit{' + unite + '}' if unite else '')


SPEC_VARIABLES = {
    ('6ed907d7', 0): {'a': -1, 'b': 3, 'c': 2},
    ('6ed907d7', 1): {'a': -1, 'L': 3, 'm': 2},
    ('6ed907d7', 2): {'a': 0, 'L': 2, 'p': 1, 'q': 3},
    ('6ed907d7', 3): {'h': 2, 'L1': 2, 'L2': 3},
    ('a32e6d38', 0): {'c': 1, 'd': 3},
    ('a32e6d38', 1): {'c': 1, 'd': 3},
    ('a32e6d38', 2): {'h': 2, 'a': -1, 'b': 3},
    ('3b396d9c', 0): {'a': -1, 'b': 1, 'c': 4, 'p': 5, 'q': -2},
    ('3b396d9c', 1): {'a': -1, 'b': 1, 'c': 4, 'p': 3, 'r': 7},
    ('3b396d9c', 2): {'a': 0, 'b': 3, 'p': 6},
    ('dd0ee69a', 0): {'a': -1, 'b': 3, 'm': 1, 'M': 4},
    ('dd0ee69a', 1): {'c': 4},
    ('822d0318', 0): {'n': 4, 's': 0},
    ('822d0318', 1): {'n': 2, 's': 0},
    ('822d0318', 2): {'m': 2, 'p': 1, 's': 0},
    ('4625cdec', 0): {'B': 1, 'n': 2},
    ('4cf87b77', 0): {'c': 250},
    ('dc220b3b', 0): {'L': 6, 'l': 4, 't': 3},
    ('dc220b3b', 1): {'L': 5, 'r': 2},
    ('dc220b3b', 2): {'b': 6, 'h': 3, 't': 2},
    ('e206964d', 0): {'L': 8, 'l': 5, 'u': 2, 'v': 3},
    ('e206964d', 1): {'r': 3},
    ('e206964d', 2): {'L': 8, 'l': 5},
    ('e05ecec7', 0): {'c': 3300},
}
for _vi in range(7):
    SPEC_VARIABLES[('72ac333e', _vi)] = {'a': 7, 'b': 4}
    SPEC_VARIABLES[('f3ae46e9', _vi)] = {'a': 7, 'b': 4}


def env_de(variation, base):
    """Tirage de l'énumération qui a ces variables de base."""
    for env in tirages(variation):
        if all(env[k] == v for k, v in base.items()):
            return env
    raise ValueError(base)


def specs(id8, m):
    out = []
    for vi, ci, erreurs in ERREURS[id8]:
        variation = m['variations'][vi]
        base = SPEC_VARIABLES[(id8, vi)]
        env = env_de(variation, base)
        bonnes = [b['expectedAnswer'] for b in variation['blanks']]
        unite = None
        if variation['blanks'][ci].get('unit'):
            unite = re.search(r'\[([a-z]+\^2)\]', bonnes[ci]).group(1)
        for e in erreurs:
            if e['answer'] in LITTERAUX:
                rep = e['answer']
            else:
                rep = latex(evalue(e['answer'], env), ';d' in e['answer'], unite)
            reponses = [latex(evalue(b, env), ';d' in b, None) if j != ci else rep for j, b in enumerate(bonnes)]
            out.append({'description': 'Erreur prévue : ' + e['message'], 'variationIndex': vi,
                        'variables': {k: str(v) for k, v in base.items()}, 'answers': reponses,
                        'expected': {'status': 'incorrect', 'expectedErrorMessage': e['message']}})
    return out


# ---------------------------------------------------------------------------------------------
# Contrôle : rien d'autre ne change que les expectedErrors ajoutées et les specs ajoutées à la fin
# ---------------------------------------------------------------------------------------------

def controle(source, sortie, id8):
    s = copy.deepcopy(sortie)
    for vi, ci, _ in ERREURS[id8]:
        assert not source['variations'][vi]['blanks'][ci].get('expectedErrors'), (id8, vi, ci)
        del s['variations'][vi]['blanks'][ci]['expectedErrors']
    n = len(source.get('testSpecs', []))
    assert s['testSpecs'][:n] == source.get('testSpecs', []), id8
    assert all(t['expected']['status'] == 'incorrect' and t['expected']['expectedErrorMessage']
               for t in s['testSpecs'][n:]), id8
    s['testSpecs'] = s['testSpecs'][:n]
    if 'testSpecs' not in source:
        del s['testSpecs']
    assert s == source, f'{id8} : autre chose a changé'


os.makedirs(SORTIE, exist_ok=True)
total = 0
for id8 in ERREURS:
    with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
        source = json.load(f)
    m = copy.deepcopy(source)
    total += balaye(id8, m)
    for vi, ci, erreurs in ERREURS[id8]:
        m['variations'][vi]['blanks'][ci]['expectedErrors'] = erreurs
    m['testSpecs'] = m.get('testSpecs', []) + specs(id8, m)
    controle(source, m, id8)
    with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
print(len(ERREURS), 'modèles écrits dans', SORTIE, '—', total, 'tirages balayés')
