"""Écrit les 12 modèles neufs du chantier series-1gen-second-degre (1re générale, « Trouver un sommet :
les fonctions du second degré ») dans scripts/questions/1gen-series-second-degre/.

Phase 0 : docs/wip/series-1gen-second-degre-progress.md, section « Phase 0 du lot » (C1 à C6, M1 à M3,
P1 à P3), validée par David le 2026-12-16 ; contenu : la composition validée,
docs/wip/questions/series-1gen-second-degre-composition.py.

Programme de 1re G : formes ax², ax² + c, a(x − x1)(x − x2) ; aucune formule du sommet, ni discriminant,
ni forme canonique : l'axe vient du milieu des racines ou de f(x) = c.

Formes : comme le lot series-1gen-ajustement (vrai/faux `melanger: non` ; choix simple, bonne
proposition en premier ; étapes à ranger, places des specs relevées par
scripts/questions/ranger-attendus.ts ; carte de cours). Un vrai/faux « tiré vrai ou faux » = deux
variations de la même affirmation, l'une vraie, l'autre fausse (le tirage de la variation fait le
hasard). Intention (ADR 0057) : `intent` = course (Cours), method (Méthodes) ; rien pour les
Problèmes. P1, P2, P3 : trois erreurs prévues par case, vérifiées sur tous les tirages par la fonction
`verifier` ci-dessous (aucune n'égale la bonne réponse, deux erreurs d'une case jamais égales).
Aucune variable `e` ni `i`. Données fictives.

Usage : python3 docs/wip/questions/series-1gen-second-degre.py scripts/questions/1gen-series-second-degre
"""
import itertools
import json
import os
import sys
from fractions import Fraction as Fr

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'

PRIM = r'\textcolor{{{color:primary.0}}}'


def p(x):
    """Formule mise en couleur, entre dollars."""
    return '$' + PRIM + '{' + x + '}$'


def PRIM_T(mots):
    """Mots mis en couleur : \\textcolor toujours entre dollars."""
    return '$' + PRIM + r'{\text{' + mots + '}}$'


# ---------------------------------------------------------------------------------------------
# Briques (comme series-1gen-ajustement.py)
# ---------------------------------------------------------------------------------------------


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def modele(title, noeud, point, level, variations, specs, description, delay=30, intent='course',
           options=None, shared=None):
    opts = {}
    if intent:
        opts['intent'] = intent
    if options:
        opts.update(options)
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['1_GEN'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if opts:
        m['options'] = opts
    m.update({'shared': shared or {}, 'variations': variations, 'testSpecs': specs})
    return m


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': variables or [],
            'conditions': conditions or [], 'blanks': [{'expectedAnswer': '0'}],
            'correction': {'steps': steps}, 'hint': hint}


def vrai_faux(affirmation, vrai, steps, hint, variables=None, conditions=None):
    return {'statement': affirmation + VRAI_FAUX, 'variables': variables or [],
            'conditions': conditions or [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]}, 'hint': hint}


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def variation(statement, variables, blanks, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def carte(statement, steps, hint):
    return {'statement': statement, 'variables': [], 'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs, **extra):
    c = {'expectedAnswer': attendue}
    c.update(extra)
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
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


def sauts(x):
    """Les chaînes brutes r"…" gardent « \\n\\n » littéral : on le change en saut de ligne."""
    if isinstance(x, str):
        return x.replace('\\n\\n', '\n\n')
    if isinstance(x, list):
        return [sauts(y) for y in x]
    if isinstance(x, dict):
        return {k: sauts(v) for k, v in x.items()}
    return x


def verifier(nom, domaines, conditions, juste, erreurs):
    """Parcourt tous les tirages : aucune erreur n'égale la bonne réponse, deux erreurs d'une case
    jamais égales."""
    noms = list(domaines)
    n = 0
    for valeurs in itertools.product(*(domaines[k] for k in noms)):
        v = {k: Fr(x) for k, x in zip(noms, valeurs)}
        if not all(c(v) for c in conditions):
            continue
        n += 1
        j = juste(v)
        vals = [f(v) for f in erreurs]
        if j in vals:
            raise SystemExit(f'{nom} : une erreur égale la bonne réponse pour {v}')
        if len(set(vals)) < len(vals):
            raise SystemExit(f'{nom} : deux erreurs égales pour {v} : {vals}')
    if n == 0:
        raise SystemExit(f'{nom} : aucun tirage')
    print(f'{nom} : {n} tirages vérifiés')


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# Places des étapes à ranger dans l'ordre AFFICHÉ, relevées par scripts/questions/ranger-attendus.ts
# (tirage fixe des specs).
ORDRES = json.loads('{"M2-0":["4","0","1","2","3"],"M3-0":["3","0","1","2"]}')


def ordre(cle, n):
    return ORDRES.get(cle, [str(k) for k in range(n)])


R = lambda a, b: list(range(a, b + 1))  # noqa: E731

SD = 'Fonctions > Second degré'
N_PAR = SD + ' > parabole'
N_RAC = SD + ' > racines'
N_SIG = SD + ' > signe'

# =============================================================================================
# Partie 1 — La parabole
# =============================================================================================

# --- C1 : carte de la parabole (1GEN-022) ----------------------------------------------------

STEPS_C1 = [
    r"La courbe d'une fonction du second degré $x\mapsto ax^2+bx+c$ (avec $a\neq0$) est une"
    r" **parabole**.",
    r"Si " + p('a>0') + r", elle est tournée **vers le haut** : la fonction a un minimum. Si "
    + p('a<0') + r", elle est tournée **vers le bas** : la fonction a un maximum.",
    r"Elle a un **axe de symétrie** vertical, qui passe par son **sommet**.",
    r"$f(x)=ax^2$ : sommet $O(0\,;0)$, axe $x=0$. $f(x)=ax^2+c$ : sommet $(0\,;c)$, axe $x=0$.",
    r"$f(x)=a(x-x_1)(x-x_2)$ : la parabole coupe l'axe des abscisses en $x_1$ et $x_2$ ; l'axe de"
    r" symétrie passe au milieu, $x=\dfrac{x_1+x_2}{2}$.",
]
V_C1 = [
    carte(r"À quoi ressemble la courbe d'une fonction du second degré ? Quel est le rôle du"
          r" signe de $a$ ?", STEPS_C1, "Une parabole, tournée vers le haut ou vers le bas."),
    carte(r"Où se trouvent l'axe de symétrie et le sommet de la courbe de $ax^2$, de $ax^2+c$ et"
          r" de $a(x-x_1)(x-x_2)$ ?", STEPS_C1, "L'axe de symétrie passe par le sommet."),
]
ajouter('C1-cours-carte-la-parabole', modele(
    "Carte : la parabole d'une fonction du second degré (1re G)", N_PAR, '1GEN-022', 1, V_C1, [],
    "Carte de cours : parabole, orientation selon le signe de a, axe de symétrie et sommet pour"
    " ax², ax² + c, a(x − x1)(x − x2), sans formule du sommet",
    options={'courseCard': True}))

# --- C2 : expression et parabole, vrai ou faux (1GEN-024) -------------------------------------

H_C2 = "Regarde le signe de a, la valeur en 0, ou les valeurs qui annulent les facteurs."
VARS_POS = [var('a', '2..5'), var('c', '1..9')]
VARS_NEG = [var('a', '-5..-2'), var('c', '1..9')]
VARS_FACT = [var('a', '2..5'), var('u', '1..6'), var('w', '1..6')]
F_AC = r"$f(x)={{a}}x^2+{{c}}$"
F_FACT = r"$f(x)={{a}}(x-{{u}})(x+{{w}})$"
items_c2 = [
    (r"La courbe de " + F_AC + r" est une parabole tournée vers le bas.", True, VARS_NEG, None,
     [r"$a={{a}}<0$ : la parabole est tournée " + PRIM_T('vers le bas') + r"."]),
    (r"La courbe de " + F_AC + r" est une parabole tournée vers le bas.", False, VARS_POS, None,
     [r"$a={{a}}>0$ : la parabole est tournée " + PRIM_T('vers le haut') + r". Le signe de $c$"
      r" ne change pas son orientation."]),
    (r"La courbe de " + F_AC + r" coupe l'axe des ordonnées au point $(0\,;{{c}})$.", True,
     VARS_POS, None,
     [r"$f(0)={{a}}\times0^2+{{c}}=" + PRIM + r"{ {{c}} }$ : la courbe passe par $(0\,;{{c}})$."]),
    (r"La courbe de " + F_AC + r" coupe l'axe des ordonnées au point $(0\,;{{a}})$.", False,
     VARS_POS, ['a != c'],
     [r"$f(0)={{a}}\times0^2+{{c}}={{c}}$ : la courbe coupe l'axe des ordonnées en "
      + p('(0\\,;{{c}})') + r", pas en $(0\,;{{a}})$."]),
    (r"La courbe de " + F_FACT + r" coupe l'axe des abscisses aux points d'abscisses ${{u}}$ et"
     r" $-{{w}}$.", True, VARS_FACT, None,
     [r"$x-{{u}}=0$ pour $x={{u}}$ et $x+{{w}}=0$ pour $x=-{{w}}$ : la courbe coupe l'axe des"
      r" abscisses en " + p('{{u}}') + r" et " + p('-{{w}}') + r"."]),
    (r"La courbe de " + F_FACT + r" coupe l'axe des abscisses aux points d'abscisses $-{{u}}$ et"
     r" ${{w}}$.", False, VARS_FACT, None,
     [r"Piège des signes : $x-{{u}}$ s'annule en " + p('{{u}}') + r", et $x+{{w}}$ en "
      + p('-{{w}}') + r"."]),
]
V_C2, S_C2 = [], []
VS_C2 = [{'a': -3, 'c': 4}, {'a': 3, 'c': 4}, {'a': 2, 'c': 5}, {'a': 2, 'c': 5},
         {'a': 2, 'u': 3, 'w': 1}, {'a': 2, 'u': 3, 'w': 1}]
for k, (aff, vrai, vs, cond, steps) in enumerate(items_c2):
    V_C2.append(vrai_faux(aff, vrai, steps, H_C2, vs, cond))
    S_C2 += specs_vf(k, vrai, VS_C2[k])
ajouter('C2-cours-expression-et-parabole-vrai-faux', modele(
    'Expression et parabole : vrai ou faux', N_PAR, '1GEN-024', 1, V_C2, S_C2,
    "Vrai ou faux : orientation selon le signe de a ; ax² + c coupe l'axe des ordonnées en c ;"
    " a(x − x1)(x − x2) coupe l'axe des abscisses en x1 et x2 (piège : −x1 et −x2)"))

# --- C3 : axe de symétrie et sommet, vrai ou faux (1GEN-052) ---------------------------------

H_C3 = "L'axe de symétrie passe à mi-chemin de deux points de même ordonnée."
VARS_PQ = [var('a', '2..5'), var('u', '1..5'), var('k', '1..4'), var('w', 'eval:u+2*k')]
F_PQ = r"$f(x)={{a}}(x-{{u}})(x-{{w}})$"
items_c3 = [
    (r"La parabole de " + F_PQ + r" a pour axe de symétrie la droite d'équation"
     r" $x={{eval:(u+w)/2}}$.", True, VARS_PQ, None,
     [r"Les racines sont ${{u}}$ et ${{w}}$ ; l'axe passe au milieu : $x=\dfrac{ {{u}}+{{w}} }{2}="
      + PRIM + r"{ {{eval:(u+w)/2}} }$."]),
    (r"La parabole de " + F_PQ + r" a pour axe de symétrie la droite d'équation"
     r" $x={{eval:w-u}}$.", False, VARS_PQ, ['k != u'],
     [r"${{eval:w-u}}$ est l'écart entre les racines. L'axe passe au " + PRIM_T('milieu')
      + r" : $x=\dfrac{ {{u}}+{{w}} }{2}={{eval:(u+w)/2}}$."]),
    (r"Le sommet de la parabole de $f(x)={{a}}x^2+{{c}}$ est le point $(0\,;{{c}})$.", True,
     VARS_POS, None,
     [r"L'axe de symétrie est l'axe des ordonnées, $x=0$, et $f(0)={{c}}$ : le sommet est "
      + p('(0\\,;{{c}})') + r"."]),
    (r"Le sommet de la parabole de $f(x)={{a}}x^2+{{c}}$ est le point $({{c}}\,;0)$.", False,
     VARS_POS, None,
     [r"Coordonnées inversées : le sommet est sur l'axe $x=0$, et $f(0)={{c}}$. C'est "
      + p('(0\\,;{{c}})') + r"."]),
    (r"Une fonction $f$ du second degré vérifie $f({{u}})=f({{w}})$. L'axe de symétrie de sa"
     r" parabole est la droite d'équation $x={{eval:(u+w)/2}}$.", True, VARS_PQ, None,
     [r"Deux points de même ordonnée sont symétriques par rapport à l'axe : il passe au milieu,"
      r" $x=\dfrac{ {{u}}+{{w}} }{2}=" + PRIM + r"{ {{eval:(u+w)/2}} }$."]),
    (r"Une fonction $f$ du second degré vérifie $f({{u}})=f({{w}})$. L'axe de symétrie de sa"
     r" parabole est la droite d'équation $x={{eval:w-u}}$.", False, VARS_PQ, ['k != u'],
     [r"${{eval:w-u}}$ est l'écart entre ${{u}}$ et ${{w}}$. L'axe passe au "
      + PRIM_T('milieu') + r" : $x=\dfrac{ {{u}}+{{w}} }{2}={{eval:(u+w)/2}}$."]),
]
V_C3, S_C3 = [], []
VS_PQ = {'a': 2, 'u': 1, 'k': 2, 'w': 5}
VS_C3 = [VS_PQ, VS_PQ, {'a': 2, 'c': 5}, {'a': 2, 'c': 5}, VS_PQ, VS_PQ]
for k, (aff, vrai, vs, cond, steps) in enumerate(items_c3):
    V_C3.append(vrai_faux(aff, vrai, steps, H_C3, vs, cond))
    S_C3 += specs_vf(k, vrai, VS_C3[k])
ajouter('C3-cours-axe-et-sommet-vrai-faux', modele(
    'Axe de symétrie et sommet : vrai ou faux', N_PAR, '1GEN-052', 1, V_C3, S_C3,
    "Vrai ou faux : l'axe passe par le milieu des racines ; le sommet de ax² + c est (0 ; c) ;"
    " f(p) = f(q) donne l'axe x = (p + q)/2 (pièges : x = q − p, (c ; 0))"))

# --- M1 : trouver l'axe de symétrie, quelle démarche ? (1GEN-052) ----------------------------

H_M1 = "Regarde d'abord la forme de l'expression : ax² + c, forme factorisée ou forme développée."
O_PAIRE = r"c'est l'axe des ordonnées, $x=0$ : $f(-x)=f(x)$"
O_MILIEU = r"il passe au milieu des deux racines"
O_FC = r"on résout $f(x)=c$, puis on prend le milieu des deux solutions"
V_M1 = [
    choix(r"$f(x)={{a}}x^2+{{c}}$. Complète : pour trouver l'axe de symétrie de sa parabole,"
          r" ?", O_PAIRE,
          [O_MILIEU, r"c'est la droite $x={{c}}$", r"c'est la droite $x={{a}}$"],
          [r"$f(-x)={{a}}(-x)^2+{{c}}=f(x)$ : la courbe est symétrique par rapport à "
           + PRIM_T("l'axe des ordonnées") + r", $x=0$.",
           r"Ici $f(x)>0$ pour tout $x$ : il n'y a pas de racine, le milieu des racines ne sert à"
           r" rien. Et $c$ est l'ordonnée du sommet, pas son abscisse."], H_M1,
          [var('a', '2..5'), var('c', '1..9')], ['a != c']),
    choix(r"$f(x)={{a}}(x-{{u}})(x+{{w}})$. Complète : pour trouver l'axe de symétrie de sa"
          r" parabole, ?", O_MILIEU,
          [O_PAIRE, r"on lit $x={{u}}$ dans l'expression",
           r"on prend le milieu de ${{u}}$ et ${{w}}$"],
          [r"La forme factorisée donne les racines, ${{u}}$ et $-{{w}}$ : l'axe passe "
           + PRIM_T('au milieu') + r", $x=\dfrac{ {{u}}+(-{{w}}) }{2}$.",
           r"Attention aux signes : $x+{{w}}$ s'annule en $-{{w}}$, pas en ${{w}}$. Et ${{u}}$"
           r" est une racine, pas l'abscisse du sommet."], H_M1,
          [var('a', '2..5'), var('u', '1..6'), var('w', '1..6')], ['u != w']),
    choix(r"$f(x)={{a}}x^2{{b;+}}x+{{c}}$. Complète : pour trouver l'axe de symétrie de sa"
          r" parabole, ?", O_FC,
          [O_PAIRE, r"c'est la droite $x={{c}}$", r"c'est la droite $x={{b}}$"],
          [r"$f(0)={{c}}$. Résoudre $f(x)={{c}}$ donne ${{a}}x^2{{b;+}}x=0$, soit"
           r" $x({{a}}x{{b;+}})=0$ : deux solutions, $0$ et une autre. L'axe passe "
           + PRIM_T('au milieu') + r" de ces deux points de même ordonnée.",
           r"Avec un terme en $x$, la fonction n'est pas paire : l'axe n'est pas $x=0$. Ni $b$ ni"
           r" $c$ ne se lisent comme l'abscisse du sommet."], H_M1,
          [var('a', '2..4'), var('b', '-9..-5'), var('c', '1..9')], ['c != -b']),
]
S_M1 = (specs_choix(0, 'Paire', ['milieu des racines', 'x = c', 'x = a'], {'a': 2, 'c': 5})
        + specs_choix(1, 'Milieu des racines', ['paire', 'x = u', 'milieu de u et w (signes)'],
                      {'a': 2, 'u': 3, 'w': 1})
        + specs_choix(2, 'f(x) = c', ['paire', 'x = c', 'x = b'], {'a': 2, 'b': -8, 'c': 5}))
ajouter('M1-methode-trouver-l-axe-quelle-demarche', modele(
    "Méthode : trouver l'axe de symétrie, quelle démarche ?", N_PAR, '1GEN-052', 1, V_M1, S_M1,
    "Choix simple, une variation par forme : ax² + c → x = 0 (paire) ; a(x − x1)(x − x2) → milieu"
    " des racines ; ax² + bx + c → résoudre f(x) = c puis milieu ; pièges : x = c, x = a, x = b,"
    " signes des racines", intent='method'))

# --- M2 : l'axe de symétrie en résolvant f(x) = c (1GEN-025) ----------------------------------

H_M2 = "f(0) = c : résoudre f(x) = c donne deux points de même ordonnée que (0 ; c)."
ETAPES_M2 = [
    r"On résout $f(x)=5$ : $2x^2-8x+5=5$",
    r"Donc $2x^2-8x=0$, soit $2x(x-4)=0$",
    r"Les solutions sont $0$ et $4$",
    r"L'axe de symétrie est la droite $x=2$, au milieu de $0$ et $4$",
    r"Le sommet a pour ordonnée $f(2)=-3$",
]
V_M2 = [
    ranger(r"On cherche l'axe de symétrie et le sommet de la parabole de $f(x)=2x^2-8x+5$, sans"
           r" formule. Range les étapes dans l'ordre.", ETAPES_M2,
           [r"$f(0)=5$ : on cherche les autres points d'ordonnée $5$, en résolvant " + p('f(x)=5')
            + r".",
            r"$2x^2-8x=0 \iff 2x(x-4)=0 \iff x=0$ ou $x=4$.",
            r"Les points d'abscisses $0$ et $4$ ont la même ordonnée : l'axe passe au milieu, "
            + p('x=2') + r", et le sommet est $(2\,;f(2))=(2\,;-3)$."], H_M2),
    choix(r"On cherche l'axe de symétrie de la parabole de $f(x)={{a}}x^2{{b;+}}x+{{c}}$."
          r" Complète : on résout l'équation ?", r"$f(x)={{c}}$",
          [r"$f(x)=0$", r"$f(x)={{a}}$", r"$f(x)={{b}}$"],
          [r"$f(0)={{c}}$. L'équation " + p('f(x)={{c}}') + r" s'écrit ${{a}}x^2{{b;+}}x=0$ :"
           r" on factorise par $x$, et on trouve deux solutions dont l'axe est le milieu.",
           r"$f(x)=0$ demanderait de résoudre une équation du second degré complète, et elle peut"
           r" n'avoir aucune solution."], H_M2,
          [var('a', '2..4'), var('b', '-9..-5'), var('c', '5..9')]),
]
S_M2 = (specs_ranger(0, ordre('M2-0', 5))
        + specs_choix(1, 'f(x) = c', ['f(x) = 0', 'f(x) = a', 'f(x) = b'],
                      {'a': 2, 'b': -8, 'c': 5}))
ajouter('M2-methode-axe-en-resolvant-f-x-egal-c', modele(
    'Méthode : l\'axe de symétrie en résolvant f(x) = c', N_PAR, '1GEN-025', 2, V_M2, S_M2,
    "Étapes à ranger pour 2x² − 8x + 5 (f(x) = 5, factoriser, solutions 0 et 4, axe x = 2, sommet) ;"
    " choix de l'équation à résoudre pour ax² + bx + c (f(x) = c ; pièges : f(x) = 0, a, b)",
    intent='method', delay=60))

# --- P1 : atteindre un maximum (1GEN-053) -----------------------------------------------------

M_P1_RAC = ("C'est la deuxième valeur qui annule l'expression : à cet endroit la grandeur est"
            " nulle. Le maximum est atteint au milieu des deux racines.")
M_P1_OPP = ("Attention au signe : les deux racines sont positives, le milieu aussi.")
M_P1_INV = ("C'est la valeur du maximum. On demande d'abord où il est atteint : au milieu des"
            " racines.")
M_P1_SANS = ("Tu as oublié le coefficient devant les parenthèses : multiplie aussi par lui.")
M_P1_PAR = ("Calcule chaque facteur en remplaçant la variable par la valeur trouvée : la"
            " parenthèse ne vaut pas la seconde racine.")
M_P1_CARRE = ("Le coefficient multiplie le produit, il n'est pas élevé au carré.")
M_P1_0 = ("C'est la valeur au départ, à l'instant 0. Le maximum est atteint au milieu des"
          " racines.")
M_P1_PLUS = ("Remplace t par sa valeur dans chaque facteur : t + u et t − w ne valent pas t.")

DOM_P1A = {'k': R(3, 6), 'h': R(5, 20)}
DOM_P1B = {'s': R(1, 4)}
DOM_P1C = {'a': R(2, 3), 'u': R(1, 4), 'k': R(1, 4)}

verifier('P1 v1 case 1', DOM_P1A, [], lambda v: v['h'],
         [lambda v: 2 * v['h'], lambda v: -v['h'], lambda v: v['k'] * v['h'] ** 2])
verifier('P1 v1 case 2', DOM_P1A, [], lambda v: v['k'] * v['h'] ** 2,
         [lambda v: v['h'] ** 2, lambda v: 2 * v['k'] * v['h'] ** 2,
          lambda v: v['k'] ** 2 * v['h'] ** 2])
verifier('P1 v2 case 1', DOM_P1B, [], lambda v: v['s'],
         [lambda v: 2 * v['s'], lambda v: -v['s'], lambda v: 5 * v['s'] ** 2])
verifier('P1 v2 case 2', DOM_P1B, [], lambda v: 5 * v['s'] ** 2,
         [lambda v: v['s'] ** 2, lambda v: 10 * v['s'] ** 2, lambda v: 25 * v['s'] ** 2])
verifier('P1 v3 case 1', DOM_P1C, [], lambda v: v['k'],
         [lambda v: v['u'] + 2 * v['k'], lambda v: 2 * v['k'], lambda v: -v['k']])
verifier('P1 v3 case 2', DOM_P1C, [], lambda v: v['a'] * (v['u'] + v['k']) ** 2,
         [lambda v: (v['u'] + v['k']) ** 2, lambda v: v['a'] * v['u'] * (v['u'] + 2 * v['k']),
          lambda v: v['a'] * v['k'] ** 2])

V_P1 = [
    variation(
        r"Une salle de concert fixe le prix $p$ d'une place, en euros. Sa recette, en euros, est"
        r" modélisée par $R(p)={{k}}p({{eval:2*h}}-p)$, pour $p\in\left[0\,;{{eval:2*h}}\right]$."
        r"\n\nLa recette est maximale pour un prix de $?$ euros, et elle vaut alors $?$ euros.",
        [var('k', '3..6'), var('h', '5..20')],
        [case('{{h}}', [erreur('{{eval:2*h}}', M_P1_RAC, 'Racine non nulle'),
                        erreur('{{eval:-h}}', M_P1_OPP, 'Opposé du milieu'),
                        erreur('{{eval:k*h^2}}', M_P1_INV, 'Maximum à la place du prix')]),
         case('{{eval:k*h^2}}', [erreur('{{eval:h^2}}', M_P1_SANS, 'Sans le coefficient'),
                                 erreur('{{eval:2*k*h^2}}', M_P1_PAR, 'Parenthèse mal calculée'),
                                 erreur('{{eval:k^2*h^2}}', M_P1_CARRE, 'Coefficient au carré')])],
        [r"$R(p)=0$ pour $p=0$ ou $p={{eval:2*h}}$. La parabole est tournée vers le bas"
         r" (coefficient $-{{k}}$ devant $p^2$) : le maximum est atteint au milieu des racines,"
         r" $p=\dfrac{0+{{eval:2*h}}}{2}=" + PRIM + r"{ {{h}} }$ euros.",
         r"$R({{h}})={{k}}\times{{h}}\times({{eval:2*h}}-{{h}})={{k}}\times{{h}}\times{{h}}="
         + PRIM + r"{ {{eval:k*h^2}} }$ euros."],
        "Cherche les deux prix pour lesquels la recette est nulle ; le maximum est au milieu."),
    variation(
        r"Un ballon est frappé depuis le sol. Sa hauteur, en mètres, au bout de $t$ secondes est"
        r" $h(t)=-5t(t-{{eval:2*s}})$, pour $t\in\left[0\,;{{eval:2*s}}\right]$.\n\nLe ballon est"
        r" au plus haut au bout de $?$ s, à une hauteur de $?$ m.",
        [var('s', '1..4')],
        [case('{{s}}', [erreur('{{eval:2*s}}', M_P1_RAC, 'Racine non nulle'),
                        erreur('{{eval:-s}}', M_P1_OPP, 'Opposé du milieu'),
                        erreur('{{eval:5*s^2}}', M_P1_INV, 'Maximum à la place de la durée')]),
         case('{{eval:5*s^2}}', [erreur('{{eval:s^2}}', M_P1_SANS, 'Sans le coefficient'),
                                 erreur('{{eval:10*s^2}}', M_P1_PAR, 'Parenthèse mal calculée'),
                                 erreur('{{eval:25*s^2}}', M_P1_CARRE, 'Coefficient au carré')])],
        [r"$h(t)=0$ pour $t=0$ (le départ) ou $t={{eval:2*s}}$ (le retour au sol). La parabole est"
         r" tournée vers le bas : le ballon est au plus haut au milieu, $t=" + PRIM
         + r"{ {{s}} }$ s.",
         r"$h({{s}})=-5\times{{s}}\times({{s}}-{{eval:2*s}})=-5\times{{s}}\times(-{{s}})=" + PRIM
         + r"{ {{eval:5*s^2}} }$ m."],
        "Le ballon part du sol et y revient : le sommet est à mi-temps."),
    variation(
        r"Une population d'oiseaux, en centaines, est modélisée par"
        r" $P(t)=-{{a}}(t+{{u}})(t-{{eval:u+2*k}})$, où $t$ est le nombre d'années écoulées, pour"
        r" $t\in\left[0\,;{{eval:u+2*k}}\right]$.\n\nLa population est maximale au bout de $?$ ans,"
        r" et compte alors $?$ centaines d'oiseaux.",
        [var('a', '2..3'), var('u', '1..4'), var('k', '1..4')],
        [case('{{k}}', [erreur('{{eval:u+2*k}}', M_P1_RAC, 'Racine non nulle'),
                        erreur('{{eval:2*k}}', M_P1_OPP_SOMME := (
                            "Les racines sont $-{{u}}$ et ${{eval:u+2*k}}$ : leur milieu est la"
                            " moitié de leur somme."), 'Somme des racines'),
                        erreur('{{eval:-k}}', M_P1_OPP, 'Opposé du milieu')]),
         case('{{eval:a*(u+k)^2}}', [
             erreur('{{eval:(u+k)^2}}', M_P1_SANS, 'Sans le coefficient'),
             erreur('{{eval:a*u*(u+2*k)}}', M_P1_0, 'Valeur en 0'),
             erreur('{{eval:a*k^2}}', M_P1_PLUS, 'Facteurs mal calculés')])],
        [r"$P(t)=0$ pour $t=-{{u}}$ ou $t={{eval:u+2*k}}$. La parabole est tournée vers le bas :"
         r" le maximum est au milieu, $t=\dfrac{-{{u}}+{{eval:u+2*k}}}{2}=" + PRIM
         + r"{ {{k}} }$ ans.",
         r"$P({{k}})=-{{a}}\times({{k}}+{{u}})\times({{k}}-{{eval:u+2*k}})={{a}}\times{{eval:u+k}}"
         r"\times{{eval:u+k}}=" + PRIM + r"{ {{eval:a*(u+k)^2}} }$ centaines d'oiseaux."],
        "Cherche les deux valeurs de t qui annulent P(t) ; le maximum est au milieu."),
]
VS_P1A = {'k': 4, 'h': 10}
VS_P1B = {'s': 3}
VS_P1C = {'a': 2, 'u': 2, 'k': 3}
S_P1 = [
    spec('Bonne réponse', 0, ['10', '400'], 'correct', VS_P1A),
    spec('Erreur prévue : racine non nulle', 0, ['20', '400'], 'incorrect', VS_P1A, M_P1_RAC),
    spec('Erreur prévue : sans le coefficient', 0, ['10', '100'], 'incorrect', VS_P1A, M_P1_SANS),
    spec('Erreur prévue : coefficient au carré', 0, ['10', '1600'], 'incorrect', VS_P1A,
         M_P1_CARRE),
    spec('Bonne réponse', 1, ['3', '45'], 'correct', VS_P1B),
    spec('Erreur prévue : maximum à la place de la durée', 1, ['45', '45'], 'incorrect', VS_P1B,
         M_P1_INV),
    spec('Erreur prévue : parenthèse mal calculée', 1, ['3', '90'], 'incorrect', VS_P1B, M_P1_PAR),
    spec('Bonne réponse', 2, ['3', '50'], 'correct', VS_P1C),
    spec('Erreur prévue : opposé du milieu', 2, ['-3', '50'], 'incorrect', VS_P1C, M_P1_OPP),
    spec('Erreur prévue : valeur en 0', 2, ['3', '32'], 'incorrect', VS_P1C, M_P1_0),
]
ajouter('P1-probleme-atteindre-un-maximum', modele(
    'Atteindre un maximum : modèle du second degré', N_PAR, '1GEN-053', 2, V_P1, S_P1,
    "Recette R(p) = k·p(m − p), hauteur h(t) = −5t(t − T), population −a(t + u)(t − w) : où le"
    " maximum est atteint (milieu des racines), puis sa valeur ; pièges : racine non nulle,"
    " opposé, coefficient oublié", intent=None, delay=120))

# --- P2 : la parabole d'une arche (1GEN-024) ------------------------------------------------

M_P2_SOMME = ("Tu as ajouté les abscisses des pieds de l'arche : la largeur est leur écart, la"
              " plus grande moins la plus petite.")
M_P2_X2 = ("C'est l'abscisse du second pied : l'arche ne commence pas en 0, retranche"
           " l'abscisse du premier pied.")
M_P2_NEG = ("Une largeur est positive : c'est la plus grande abscisse moins la plus petite.")
M_P2_F0 = ("C'est la valeur en 0, qui n'est pas sous le sommet. Le sommet est au milieu des"
           " pieds de l'arche.")
M_P2_SANSA = ("Tu as oublié le coefficient devant les parenthèses : multiplie aussi par lui.")
M_P2_OPP = ("Une hauteur au-dessus du sol est positive : vérifie les signes dans le produit.")
M_P2_ZERO = ("Le sommet de cette parabole n'est pas à l'origine : en 0, le câble est à la"
             " hauteur donnée par le terme constant.")
M_P2_PYL = ("C'est la hauteur du câble au pylône. Le point le plus bas est le sommet, en 0.")
M_P2_SIGNE = ("Une hauteur au-dessus de la route est positive : relis le terme constant.")
M_P2_SANSC = ("Tu as oublié d'ajouter le terme constant.")
M_P2_SANSM = ("Il faut diviser le carré par le dénominateur de la fraction.")
M_P2_PASCARRE = ("L'abscisse est élevée au carré avant la division.")

DOM_P2A = {'a': R(2, 3), 'u': R(1, 5), 'k': R(2, 5)}
DOM_P2B = {'m': [10, 20, 50], 'j': R(2, 3), 'c': R(5, 20)}
verifier('P2 v1 case 1', DOM_P2A, [], lambda v: 2 * v['k'],
         [lambda v: 2 * v['u'] + 2 * v['k'], lambda v: v['u'] + 2 * v['k'], lambda v: -2 * v['k']])
verifier('P2 v1 case 2', DOM_P2A, [], lambda v: v['a'] * v['k'] ** 2,
         [lambda v: -v['a'] * v['u'] * (v['u'] + 2 * v['k']), lambda v: v['k'] ** 2,
          lambda v: -v['a'] * v['k'] ** 2])
verifier('P2 v2 case 1', DOM_P2B, [], lambda v: v['c'],
         [lambda v: 0, lambda v: v['m'] * v['j'] ** 2 + v['c'], lambda v: -v['c']])
verifier('P2 v2 case 2', DOM_P2B, [], lambda v: v['m'] * v['j'] ** 2 + v['c'],
         [lambda v: v['m'] * v['j'] ** 2, lambda v: v['m'] ** 2 * v['j'] ** 2 + v['c'],
          lambda v: v['j'] + v['c']])

V_P2 = [
    variation(
        r"Dans un repère dont l'unité est le mètre, l'axe des abscisses représente le sol. Une"
        r" arche est modélisée par la parabole de $f(x)=-{{a}}(x-{{u}})(x-{{eval:u+2*k}})$.\n\n"
        r"L'arche mesure $?$ m de large au sol, et $?$ m de haut.",
        [var('a', '2..3'), var('u', '1..5'), var('k', '2..5')],
        [case('{{eval:2*k}}', [erreur('{{eval:2*u+2*k}}', M_P2_SOMME, 'Somme des racines'),
                               erreur('{{eval:u+2*k}}', M_P2_X2, 'Second pied seul'),
                               erreur('{{eval:-2*k}}', M_P2_NEG, 'Écart négatif')]),
         case('{{eval:a*k^2}}', [erreur('{{eval:-a*u*(u+2*k)}}', M_P2_F0, 'Valeur en 0'),
                                 erreur('{{eval:k^2}}', M_P2_SANSA, 'Sans le coefficient'),
                                 erreur('{{eval:-a*k^2}}', M_P2_OPP, 'Opposé')])],
        [r"Les pieds de l'arche sont les racines : $x={{u}}$ et $x={{eval:u+2*k}}$. Largeur :"
         r" ${{eval:u+2*k}}-{{u}}=" + PRIM + r"{ {{eval:2*k}} }$ m.",
         r"Le sommet est au milieu, $x={{eval:u+k}}$ : $f({{eval:u+k}})=-{{a}}\times{{k}}\times"
         r"(-{{k}})=" + PRIM + r"{ {{eval:a*k^2}} }$ m."],
        "Les pieds de l'arche sont là où f(x) = 0 ; le sommet est au milieu."),
    variation(
        r"Le câble d'un pont suspendu est modélisé, en mètres, par la parabole de"
        r" $f(x)=\dfrac{x^2}{ {{m}} }+{{c}}$ ; $f(x)$ est la hauteur du câble au-dessus de la route."
        r" Un pylône se trouve à l'abscisse $x={{eval:m*j}}$.\n\nAu plus bas, le câble est à $?$ m"
        r" de la route ; il est à $?$ m de haut au pylône.",
        [var('m', '10|20|50'), var('j', '2..3'), var('c', '5..20')],
        [case('{{c}}', [erreur('0', M_P2_ZERO, 'Sommet en O'),
                        erreur('{{eval:m*j^2+c}}', M_P2_PYL, 'Hauteur au pylône'),
                        erreur('{{eval:-c}}', M_P2_SIGNE, 'Signe')]),
         case('{{eval:m*j^2+c}}', [erreur('{{eval:m*j^2}}', M_P2_SANSC, 'Sans le terme constant'),
                                   erreur('{{eval:m^2*j^2+c}}', M_P2_SANSM, 'Sans diviser'),
                                   erreur('{{eval:j+c}}', M_P2_PASCARRE, 'Sans le carré')])],
        [r"$f(x)=\dfrac{x^2}{ {{m}} }+{{c}}$ est de la forme $ax^2+c$ avec $a>0$ : le sommet est"
         r" $(0\,;{{c}})$, le câble est au plus bas à " + p('{{c}}') + r" m.",
         r"$f({{eval:m*j}})=\dfrac{ {{eval:m*j}}^2}{ {{m}} }+{{c}}={{eval:m*j^2}}+{{c}}=" + PRIM
         + r"{ {{eval:m*j^2+c}} }$ m."],
        "Forme ax² + c : où est le sommet ? Puis remplace x par l'abscisse du pylône."),
]
VS_P2A = {'a': 2, 'u': 1, 'k': 3}
VS_P2B = {'m': 20, 'j': 2, 'c': 8}
S_P2 = [
    spec('Bonne réponse', 0, ['6', '18'], 'correct', VS_P2A),
    spec('Erreur prévue : somme des racines', 0, ['8', '18'], 'incorrect', VS_P2A, M_P2_SOMME),
    spec('Erreur prévue : valeur en 0', 0, ['6', '-14'], 'incorrect', VS_P2A, M_P2_F0),
    spec('Erreur prévue : sans le coefficient', 0, ['6', '9'], 'incorrect', VS_P2A, M_P2_SANSA),
    spec('Bonne réponse', 1, ['8', '88'], 'correct', VS_P2B),
    spec('Erreur prévue : sommet en O', 1, ['0', '88'], 'incorrect', VS_P2B, M_P2_ZERO),
    spec('Erreur prévue : sans diviser', 1, ['8', '1608'], 'incorrect', VS_P2B, M_P2_SANSM),
]
ajouter('P2-probleme-la-parabole-d-une-arche', modele(
    "La parabole d'une arche", N_PAR, '1GEN-024', 2, V_P2, S_P2,
    "Arche −a(x − x1)(x − x2) : largeur au sol et hauteur ; câble de pont suspendu x²/m + c : hauteur"
    " au plus bas et au pylône ; pièges : somme des racines, valeur en 0, coefficient oublié",
    intent=None, delay=120))

# =============================================================================================
# Partie 2 — Racines et signe
# =============================================================================================

# --- C4 : carte des racines (1GEN-023) ------------------------------------------------------

STEPS_C4 = [
    r"Un produit est nul si et seulement si **l'un de ses facteurs** est nul.",
    r"Les **racines** de $a(x-x_1)(x-x_2)$ (avec $a\neq0$) sont donc " + p('x_1')
    + r" et " + p('x_2') + r" : $x-x_1=0$ ou $x-x_2=0$.",
    r"Attention aux signes : $(x+3)$ s'annule en $-3$ ; $(4-x)$ s'annule en $4$.",
    r"Ce sont les abscisses des points où la parabole coupe l'axe des abscisses. Aucune formule"
    r" n'est nécessaire.",
]
V_C4 = [
    carte(r"Quelles sont les racines de $a(x-x_1)(x-x_2)$ ? Pourquoi ?", STEPS_C4,
          "Un produit est nul si l'un de ses facteurs l'est."),
    carte(r"Où la courbe de $f(x)=a(x-x_1)(x-x_2)$ coupe-t-elle l'axe des abscisses ?", STEPS_C4,
          "Résous f(x) = 0 facteur par facteur."),
]
ajouter('C4-cours-carte-racines-forme-factorisee', modele(
    'Carte : racines d\'une forme factorisée (1re G)', N_RAC, '1GEN-023', 1, V_C4, [],
    "Carte de cours : racines de a(x − x1)(x − x2) par le produit nul, pièges des signes ((x + 3),"
    " (4 − x)), lien avec l'axe des abscisses, sans discriminant",
    options={'courseCard': True}))

# --- C5 : carte du signe (1GEN-055) ---------------------------------------------------------

TABLEAU_C5 = ("```variation\nvariable: x\ndomain: -inf, 1, 3, +inf\n\nsign: f(x)\n"
              "  -inf,1: +\n  1: z\n  1,3: -\n  3: z\n  3,+inf: +\n```")
STEPS_C5 = [
    r"Avec $x_1<x_2$, $a(x-x_1)(x-x_2)$ est " + PRIM_T('du signe de a') + r" à l'extérieur des"
    r" racines, et " + PRIM_T('du signe contraire') + r" entre elles ; il est nul en $x_1$ et en"
    r" $x_2$.",
    r"Exemple : $f(x)=2(x-1)(x-3)$, avec $a=2>0$ :\n\n" + TABLEAU_C5,
    r"Sur la courbe : la parabole est au-dessus de l'axe des abscisses là où l'expression est"
    r" positive, au-dessous là où elle est négative.",
]
V_C5 = [
    carte(r"Quel est le signe de $a(x-x_1)(x-x_2)$, selon la place de $x$ par rapport aux"
          r" racines ?", STEPS_C5, "Le signe de a, à l'extérieur des racines."),
    carte(r"Comment dresser le tableau de signes de $a(x-x_1)(x-x_2)$ ?", STEPS_C5,
          "Les racines, puis le signe de a à l'extérieur."),
]
ajouter('C5-cours-carte-signe-forme-factorisee', modele(
    'Carte : signe d\'une forme factorisée (1re G)', N_SIG, '1GEN-055', 1, V_C5, [],
    "Carte de cours : a(x − x1)(x − x2) du signe de a à l'extérieur des racines, du signe contraire"
    " entre ; tableau de signes de 2(x − 1)(x − 3) ; lecture sur la parabole",
    options={'courseCard': True}))

# --- C6 : signe d'une forme factorisée, vrai ou faux (1GEN-027) ------------------------------

H_C6 = "Du signe de a à l'extérieur des racines, du signe contraire entre elles."
VARS_C6P = [var('a', '2..5'), var('u', '1..4'), var('k', '2..5'), var('w', 'eval:u+k')]
VARS_C6N = [var('a', '2..5'), var('u', '1..4'), var('w', '1..6')]
F_C6P = r"${{a}}(x-{{u}})(x-{{w}})$"
F_C6M = r"$-{{a}}(x-{{u}})(x-{{w}})$"
F_C6N = r"$-{{a}}(x+{{u}})(x-{{w}})$"
items_c6 = [
    (r"Pour tout $x$ de $\left]{{u}}\,;{{w}}\right[$, " + F_C6P + r" est négatif.", True, VARS_C6P,
     [r"$a={{a}}>0$ : l'expression est du signe contraire de $a$ " + PRIM_T('entre les racines')
      + r" ${{u}}$ et ${{w}}$, donc négative."]),
    (r"Pour tout $x$ de $\left]{{u}}\,;{{w}}\right[$, " + F_C6M + r" est négatif.", False, VARS_C6P,
     [r"$a=-{{a}}<0$ : entre les racines, l'expression est du signe " + PRIM_T('contraire de a')
      + r", donc positive."]),
    (r"Pour $x={{eval:w+1}}$, " + F_C6N + r" est négatif.", True, VARS_C6N,
     [r"${{eval:w+1}}$ est à droite des racines $-{{u}}$ et ${{w}}$ : l'expression a "
      + PRIM_T('le signe de a') + r", $-{{a}}<0$."]),
    (r"Pour $x={{eval:w+1}}$, " + F_C6N + r" est positif.", False, VARS_C6N,
     [r"${{eval:w+1}}$ est à l'extérieur des racines $-{{u}}$ et ${{w}}$ : l'expression a "
      + PRIM_T('le signe de a') + r", $-{{a}}<0$ ; elle est négative."]),
    (r"Pour tout $x$ de $\left]-\infty\,;{{u}}\right[$, " + F_C6P + r" est positif.", True,
     VARS_C6P,
     [r"À gauche des deux racines, l'expression a " + PRIM_T('le signe de a') + r", ${{a}}>0$."]),
    (r"Pour tout $x>{{u}}$, " + F_C6P + r" est positif.", False, VARS_C6P,
     [r"Entre ${{u}}$ et ${{w}}$, l'expression est " + PRIM_T('négative')
      + r" (signe contraire de $a$) ; elle n'est positive que pour $x>{{w}}$."]),
]
V_C6, S_C6 = [], []
VS_C6P = {'a': 2, 'u': 1, 'k': 2, 'w': 3}
VS_C6N = {'a': 2, 'u': 2, 'w': 4}
VS_C6 = [VS_C6P, VS_C6P, VS_C6N, VS_C6N, VS_C6P, VS_C6P]
for k, (aff, vrai, vs, steps) in enumerate(items_c6):
    V_C6.append(vrai_faux(aff, vrai, steps, H_C6, vs))
    S_C6 += specs_vf(k, vrai, VS_C6[k])
ajouter('C6-cours-signe-forme-factorisee-vrai-faux', modele(
    'Signe d\'une forme factorisée : vrai ou faux', N_SIG, '1GEN-027', 1, V_C6, S_C6,
    "Vrai ou faux sur le signe de a(x − x1)(x − x2) : entre les racines (a > 0, a < 0), en un point"
    " extérieur, sur ]−∞ ; x1[ ; piège : positif pour tout x > x1"))

# --- M3 : signe de a(x − x1)(x − x2), les étapes (1GEN-027) ----------------------------------

H_M3 = "Les racines d'abord, puis le signe de a."
ETAPES_M3 = [
    r"Les racines sont $1$ et $4$",
    r"On les place dans l'ordre dans le tableau de signes",
    r"$a=-2<0$ : $f(x)$ est négatif à l'extérieur des racines, positif entre elles",
    r"Conclusion : $f(x)>0$ pour $x\in\left]1\,;4\right[$",
]
V_M3 = [
    ranger(r"On cherche le signe de $f(x)=-2(x-1)(x-4)$. Range les étapes dans l'ordre.",
           ETAPES_M3,
           [r"$x-1=0$ pour $x=1$ et $x-4=0$ pour $x=4$ : les " + PRIM_T('racines') + r" d'abord.",
            r"On les range dans l'ordre, puis on applique la règle : signe de $a$ à l'extérieur,"
            r" signe contraire entre.",
            r"$a=-2<0$ : $f(x)>0$ sur $\left]1\,;4\right[$, $f(x)<0$ sur"
            r" $\left]-\infty\,;1\right[\cup\left]4\,;+\infty\right[$."], H_M3),
    choix(r"On cherche le signe de $f(x)={{a}}(x+{{u}})(x-{{w}})$. Complète : on regarde"
          r" d'abord ?", r"ses racines, $-{{u}}$ et ${{w}}$, et le signe de $a={{a}}$",
          [r"sa forme développée", r"son discriminant $\Delta$",
           r"le signe de ${{a}}$ seulement"],
          [r"La forme factorisée donne tout : les " + PRIM_T('racines') + r" $-{{u}}$ et ${{w}}$,"
           r" et le " + PRIM_T('signe de a') + r", ici négatif.",
           r"Développer fait perdre les racines ; le discriminant n'est pas utile ; le signe de"
           r" $a$ seul ne dit pas où l'expression change de signe."], H_M3,
          [var('a', '-5..-2'), var('u', '1..5'), var('w', '1..6')]),
]
S_M3 = (specs_ranger(0, ordre('M3-0', 4))
        + specs_choix(1, 'Racines et signe de a', ['développer', 'discriminant', 'a seul'],
                      {'a': -3, 'u': 1, 'w': 2}))
ajouter('M3-methode-signe-forme-factorisee-les-etapes', modele(
    'Méthode : signe de a(x − x1)(x − x2), les étapes', N_SIG, '1GEN-027', 2, V_M3, S_M3,
    "Étapes à ranger pour le signe de −2(x − 1)(x − 4) (racines, ordre, règle du signe de a,"
    " conclusion) ; choix de ce qu'on regarde d'abord (racines et signe de a ; pièges : développer,"
    " discriminant, a seul)", intent='method', delay=60))

# --- P3 : quand la grandeur est-elle positive ? (1GEN-027) -----------------------------------

M_P3_COMPL = ("Ce sont les valeurs où la grandeur est négative : le coefficient devant les"
              " parenthèses est négatif, donc elle est positive entre les racines.")
M_P3_FERME = ("L'inégalité est stricte : aux racines, la grandeur est nulle, elles ne sont pas"
              " solutions.")
M_P3_HORS = ("La variable ne prend que les valeurs de l'intervalle d'étude : restreins les"
             " solutions à cet intervalle.")
M_P3_APRES = ("Après le retour au sol, le modèle ne décrit plus le ballon. Il est en l'air entre"
              " les deux racines.")
M_P3_COMPL_E = ("Ce sont les valeurs où l'évolution est négative : la population diminue. Elle"
                " augmente avant la racine positive.")
M_P3_ZERO = ("En 0, l'évolution n'est pas nulle : 0 est dans l'intervalle d'étude et vérifie"
             " l'inégalité.")
V_P3 = [
    variation(
        r"Une entreprise fabrique chaque jour $q$ centaines d'objets, avec"
        r" $q\in\left[0\,;10\right]$. Son bénéfice, en milliers d'euros, est"
        r" $B(q)=-{{k}}(q-{{u}})(q-{{w}})$.\n\nL'entreprise est bénéficiaire, $B(q)>0$, pour $q$"
        r" dans l'ensemble $S=?$.",
        [var('k', '2..5'), var('u', '1..4'), var('w', '6..9')],
        [case(']{{u}};{{w}}[', [
            erreur('[0;{{u}}[\\cup]{{w}};10]', M_P3_COMPL, 'Complémentaire'),
            erreur('[{{u}};{{w}}]', M_P3_FERME, 'Bornes incluses'),
            erreur(']-\\infty;{{u}}[\\cup]{{w}};+\\infty[', M_P3_HORS,
                   'Complémentaire hors de l\'intervalle d\'étude')])],
        [r"$B(q)=0$ pour $q={{u}}$ ou $q={{w}}$. Le coefficient $-{{k}}$ est négatif : $B(q)$ est"
         r" positif " + PRIM_T('entre les racines') + r".",
         r"$S=" + PRIM + r"{\left]{{u}}\,;{{w}}\right[}$."],
        "Cherche les racines de B, puis utilise le signe du coefficient devant les parenthèses."),
    variation(
        r"Un ballon est frappé depuis le sol. Sa hauteur, en mètres, au bout de $t$ secondes est"
        r" $h(t)=-5t(t-{{T}})$, pour $t\in\left[0\,;{{eval:T+1}}\right]$.\n\nLe ballon est en"
        r" l'air, $h(t)>0$, pour $t$ dans l'ensemble $S=?$.",
        [var('T', '2..6')],
        [case(']0;{{T}}[', [
            erreur('[0;{{T}}]', M_P3_FERME, 'Bornes incluses'),
            erreur(']{{T}};{{eval:T+1}}]', M_P3_APRES, 'Après le retour au sol'),
            erreur(']-\\infty;0[\\cup]{{T}};+\\infty[', M_P3_HORS,
                   'Complémentaire hors de l\'intervalle d\'étude')])],
        [r"$h(t)=0$ pour $t=0$ ou $t={{T}}$. Le coefficient $-5$ est négatif : $h(t)>0$ "
         + PRIM_T('entre les racines') + r".",
         r"$S=" + PRIM + r"{\left]0\,;{{T}}\right[}$ : le ballon retombe au sol au bout de ${{T}}$"
         r" s."],
        "Quand le ballon est-il au sol ? Il est en l'air entre ces deux instants."),
    variation(
        r"L'évolution annuelle d'une population d'insectes, en milliers, est modélisée par"
        r" $E(t)=-{{a}}(t+{{u}})(t-{{w}})$, où $t$ est le nombre d'années écoulées, pour"
        r" $t\in\left[0\,;10\right]$.\n\nLa population augmente, $E(t)>0$, pour $t$ dans"
        r" l'ensemble $S=?$.",
        [var('a', '2..4'), var('u', '1..4'), var('w', '3..8')],
        [case('[0;{{w}}[', [
            erreur(']{{w}};10]', M_P3_COMPL_E, 'Complémentaire'),
            erreur(']0;{{w}}[', M_P3_ZERO, '0 exclu'),
            erreur(']-{{u}};{{w}}[', M_P3_HORS, 'Hors de l\'intervalle d\'étude')])],
        [r"$E(t)=0$ pour $t=-{{u}}$ ou $t={{w}}$. Le coefficient $-{{a}}$ est négatif : $E(t)>0$"
         r" entre $-{{u}}$ et ${{w}}$.",
         r"Sur l'intervalle d'étude, $S=" + PRIM + r"{\left[0\,;{{w}}\right[}$."],
        "Cherche les racines de E, le signe entre elles, puis garde seulement t ≥ 0."),
]
VS_P3A = {'k': 2, 'u': 2, 'w': 7}
VS_P3B = {'T': 4}
VS_P3C = {'a': 2, 'u': 1, 'w': 5}
S_P3 = [
    spec('Bonne réponse', 0, [']2;7['], 'correct', VS_P3A),
    spec('Erreur prévue : complémentaire', 0, ['[0;2[\\cup]7;10]'], 'incorrect', VS_P3A,
         M_P3_COMPL),
    spec('Erreur prévue : bornes incluses', 0, ['[2;7]'], 'incorrect', VS_P3A, M_P3_FERME),
    spec('Erreur prévue : hors intervalle', 0, [']-\\infty;2[\\cup]7;+\\infty['], 'incorrect',
         VS_P3A, M_P3_HORS),
    spec('Bonne réponse', 1, [']0;4['], 'correct', VS_P3B),
    spec('Erreur prévue : après le retour au sol', 1, [']4;5]'], 'incorrect', VS_P3B, M_P3_APRES),
    spec('Bonne réponse', 2, ['[0;5['], 'correct', VS_P3C),
    spec('Erreur prévue : 0 exclu', 2, [']0;5['], 'incorrect', VS_P3C, M_P3_ZERO),
    spec('Erreur prévue : hors intervalle', 2, [']-1;5['], 'incorrect', VS_P3C, M_P3_HORS),
]
ajouter('P3-probleme-quand-la-grandeur-est-elle-positive', modele(
    'Quand la grandeur est-elle positive ?', N_SIG, '1GEN-027', 2, V_P3, S_P3,
    "S = ? sur l'intervalle d'étude : bénéfice −k(q − q1)(q − q2), hauteur −5t(t − T), évolution"
    " d'une population −a(t + u)(t − w) ; pièges : complémentaire, bornes, intervalle d'étude"
    " oublié", intent=None, delay=120,
    shared={'blankDefaults': {'answerKind': 'intervalles'}}))


def ecrire(nom, m):
    m = sauts(m)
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
