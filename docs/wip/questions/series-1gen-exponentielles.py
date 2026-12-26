"""Écrit les 11 modèles neufs du chantier series-1gen-exponentielles (1re générale, « Évoluer en continu
au même taux : les fonctions exponentielles ») dans scripts/questions/1gen-series-exponentielles/.

Phase 0 : docs/wip/series-1gen-exponentielles-progress.md, section « Lot des modèles : phase 0 » (K1, C1
à C5, M1 à M5), validée par David le 2026-12-18 ; contenu : la composition validée,
docs/wip/questions/series-1gen-exponentielles-composition.py.

Programme de 1re G : x ↦ a^x pour a > 0 et x ⩾ 0, prolongement des suites géométriques ; propriétés
admises par extension des puissances entières ; exposant 1/n ; taux d'évolution moyen ; seuil sur la
courbe. Ni e, ni exposant négatif, ni logarithme.

Formes : comme le lot series-1gen-geometriques (vrai/faux `melanger: non` ; choix simple, bonne
proposition en premier, ou choix à ordre fixe ; étapes à ranger, places des specs relevées par
scripts/questions/ranger-attendus.ts). Intention (ADR 0057) : `intent` = course (Cours, carte comprise),
method (Méthodes). Aucune case à saisir : pas d'erreur prévue (outil n° 124), le piège de chaque option
va dans la correction. Aucune variable `e` ni `i`. Données fictives.

Usage : python3 docs/wip/questions/series-1gen-exponentielles.py scripts/questions/1gen-series-exponentielles
"""
import json
import os
import sys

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
# Briques (comme series-1gen-geometriques.py)
# ---------------------------------------------------------------------------------------------


def spec(desc, vi, answers, status, variables=None):
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': {'status': status}}


def modele(title, noeud, point, level, variations, specs, description, delay=30, intent='course',
           options=None):
    opts = {'intent': intent} if intent else {}
    if options:
        opts.update(options)
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['1_GEN'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if opts:
        m['options'] = opts
    m.update({'shared': {}, 'variations': variations, 'testSpecs': specs})
    return m


def choix(enonce, bonne, autres, steps, hint):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps}, 'hint': hint}


def choix_fixe(enonce, options, bonne, steps, hint):
    """Case choix à ordre fixe (croissante, décroissante, constante) : `bonne` = index."""
    bloc = '\n\n```choix\nmelanger: non\n' + ''.join('- ' + l + '\n' for l in options) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': str(bonne)}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]}, 'hint': hint}


def vrai_faux(affirmation, vrai, steps, hint):
    return {'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]}, 'hint': hint}


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def carte(statement, steps, hint):
    return {'statement': statement, 'variables': [], 'correction': {'steps': steps}, 'hint': hint}


def specs_choix(vi, juste, erreurs):
    out = [spec(juste, vi, '0', 'correct')]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect'))
    return out


def specs_fixe(vi, bonne, n, noms):
    out = [spec('Réponse ' + noms[bonne], vi, str(bonne), 'correct')]
    for k in range(n):
        if k != bonne:
            out.append(spec('Erreur : ' + noms[k], vi, str(k), 'incorrect'))
    return out


def specs_vf(vi, vrai):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct'),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect')]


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


def vf_modele(items, hint):
    """items = [(affirmation, vrai, steps)] → variations et specs."""
    vs = [vrai_faux(a, v, s, hint) for a, v, s in items]
    sp = [x for k, (_, v, _) in enumerate(items) for x in specs_vf(k, v)]
    return vs, sp


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# Places des étapes à ranger dans l'ordre AFFICHÉ, relevées par scripts/questions/ranger-attendus.ts
# (tirage fixe des specs).
ORDRES = json.loads('{"M5-0":["3","0","1","2"],"M5-1":["3","0","1","2"]}')


def ordre(cle, n):
    return ORDRES.get(cle, [str(k) for k in range(n)])


N_AX = 'Fonctions > Fonction exponentielle > fonctions x ↦ aˣ'
N_EXP = 'Fonctions > Fonction exponentielle > croissance et décroissance exponentielles'
N_TM = "Proportionnalité > Évolutions > taux d'évolution moyen"
N_SEUIL = "Suites > Modèles d'évolution > seuil"

SENS = ['croissante', 'décroissante', 'constante']

# =============================================================================================
# Partie 1 : Les fonctions x ↦ aˣ
# =============================================================================================

# --- K1 : carte de la fonction x ↦ aˣ (1GEN-032) ---------------------------------------------

STEPS_K1 = [
    r"Pour $a>0$, la fonction $x\mapsto a^x$ est définie pour tout réel $x\geqslant0$. Elle"
    r" **prolonge** la suite géométrique $u(n)=a^n$ aux valeurs non entières : par exemple"
    r" $2^{1{,}5}\approx2{,}83$ (calculatrice).",
    r"Valeurs à connaître : " + p(r'a^0=1') + r", " + p(r'a^1=a') + r" et " + p(r'a^x>0')
    + r" pour tout $x\geqslant0$.",
    r"Règles de calcul (les mêmes que pour les puissances entières) : $a^x\times a^y=a^{x+y}$,"
    r" $\dfrac{a^x}{a^y}=a^{x-y}$ (pour $x\geqslant y$), $\left(a^x\right)^y=a^{xy}$,"
    r" $a^x\times b^x=(ab)^x$. Aucune règle pour une somme $a^x+a^y$.",
    r"Sens de variation sur $[0\,;+\infty[$ : **croissante** si $a>1$, **décroissante** si"
    r" $0<a<1$, **constante** (égale à $1$) si $a=1$, comme la suite $a^n$.",
    r"Courbe : elle passe par les points $(0\,;1)$ et $(1\,;a)$, et reste au-dessus de l'axe des"
    r" abscisses.",
]
V_K1 = [
    carte(r"La fonction $x\mapsto a^x$ ($a>0$, $x\geqslant0$) : définition, valeurs à connaître,"
          r" règles de calcul.", STEPS_K1, "Elle prolonge la suite géométrique aⁿ."),
    carte(r"La fonction $x\mapsto a^x$ ($a>0$, $x\geqslant0$) : sens de variation et courbe.",
          STEPS_K1, "Compare a à 1 ; la courbe passe par (0 ; 1)."),
]
ajouter('K1-carte-la-fonction-x-a-puissance-x', modele(
    'Carte : la fonction x ↦ aˣ (1re G)', N_AX, '1GEN-032', 1, V_K1, [],
    'Carte de cours : x ↦ aˣ prolonge la suite aⁿ ; a⁰ = 1, a¹ = a, aˣ > 0 ; règles de calcul ;'
    ' sens de variation selon a ; courbe par (0 ; 1) et (1 ; a)',
    options={'courseCard': True}))

# --- C1 : vrai ou faux sur x ↦ aˣ (1GEN-033) -------------------------------------------------

H_C1 = "Les règles des puissances entières restent vraies pour des exposants réels positifs."
V_C1, S_C1 = vf_modele([
    (r"Pour tout réel $a>0$, $a^0=1$.", True,
     [r" Comme pour les puissances entières, " + p(r'a^0=1') + r" : la courbe de $x\mapsto a^x$"
      r" passe par le point $(0\,;1)$."]),
    (r"Pour $a>0$, la fonction $x\mapsto a^x$, définie pour $x\geqslant0$, prend les mêmes valeurs"
     r" que la suite géométrique $u(n)=a^n$ aux entiers $n$.", True,
     [r" Elle **prolonge** la suite : pour tout entier $n$, " + p(r'a^n=u(n)')
      + r", et elle est aussi définie entre deux entiers."]),
    (r"Pour tout réel $a>0$ et tout réel $x\geqslant0$, $a^x>0$.", True,
     [r" Une puissance d'un nombre strictement positif est " + PRIM_T('strictement positive')
      + r" : la courbe reste au-dessus de l'axe des abscisses."]),
    (r"Pour tout réel $a>0$ et tous réels $x\geqslant0$ et $y\geqslant0$,"
     r" $a^x\times a^y=a^{x+y}$.", True,
     [r" C'est la règle du produit : on " + PRIM_T('ajoute') + r" les exposants, comme pour"
      r" $2^3\times2^4=2^7$."]),
    (r"Pour tout réel $a>0$ et tous réels $x\geqslant0$ et $y\geqslant0$,"
     r" $a^x+a^y=a^{x+y}$.", False,
     [r" Aucune règle pour une " + PRIM_T('somme') + r" : par exemple $2^1+2^2=6$, alors que"
      r" $2^{1+2}=8$.",
      r"La règle $a^{x+y}=a^x\times a^y$ concerne un **produit**."]),
    (r"Pour tout réel $a>0$ et tous réels $x\geqslant0$ et $y\geqslant0$,"
     r" $\left(a^x\right)^y=a^{x+y}$.", False,
     [r" Pour une puissance de puissance, on " + PRIM_T('multiplie') + r" les exposants :"
      r" $\left(a^x\right)^y=a^{xy}$.",
      r"Exemple : $\left(2^1\right)^3=8=2^3$, et non $2^{1+3}=16$."]),
    (r"$2^{1{,}5}=3$.", False,
     [r" $2^{1{,}5}$ n'est pas $2\times1{,}5$ : à la calculatrice, " + p(r'2^{1{,}5}\approx2{,}83')
      + r".",
      r"$2^{1{,}5}$ est compris entre $2^1=2$ et $2^2=4$, mais n'est pas leur milieu."]),
], H_C1)
ajouter('C1-cours-la-fonction-x-a-puissance-x-vrai-ou-faux', modele(
    'Cours : la fonction x ↦ aˣ, vrai ou faux', N_AX, '1GEN-033', 1, V_C1, S_C1,
    'Vrai/faux à vérité fixe : a⁰ = 1 ; aˣ prolonge la suite aⁿ ; aˣ > 0 ; aˣ × aʸ = aˣ⁺ʸ (vrais) ;'
    ' aˣ + aʸ = aˣ⁺ʸ ; (aˣ)ʸ = aˣ⁺ʸ ; 2^1,5 = 3 (faux)'))

# --- M1 : quelle règle pour une seule puissance ? (1GEN-033) ---------------------------------

H_M1 = "Repère l'opération (produit, quotient, puissance, somme) et ce qui est commun (base ou exposant)."
R_ADD = 'ajouter les exposants'
R_SOUS = 'soustraire les exposants'
R_MULT = 'multiplier les exposants'
R_BASES = "multiplier les bases et garder l'exposant"
R_AUCUNE = 'aucune règle : calculer chaque puissance, puis faire le calcul'
PIEGES_M1 = {
    R_ADD: r"On ajoute les exposants pour un **produit** de deux puissances de même base.",
    R_SOUS: r"On soustrait les exposants pour un **quotient** de deux puissances de même base.",
    R_MULT: r"On multiplie les exposants pour une **puissance d'une puissance**.",
    R_BASES: r"On multiplie les bases pour un produit de deux puissances de **même exposant**.",
    R_AUCUNE: r"Pour une **somme**, aucune règle : on calcule chaque puissance.",
}


def m1(expr, bonne, autres, exemple):
    return choix(r"Pour écrire " + expr + r" sous la forme la plus simple, il faut :", bonne, autres,
                 [r"La règle qui convient : " + PRIM_T(bonne) + r". " + exemple,
                  ' '.join(PIEGES_M1[a] for a in autres)], H_M1)


V_M1 = [
    m1(r"$1{,}5^{2{,}5}\times1{,}5^{0{,}5}$", R_ADD, [R_MULT, R_BASES, R_AUCUNE],
       r"$1{,}5^{2{,}5}\times1{,}5^{0{,}5}=1{,}5^{2{,}5+0{,}5}=1{,}5^3$."),
    m1(r"$\dfrac{3^{4{,}5}}{3^{1{,}5}}$", R_SOUS, [R_ADD, R_MULT, R_AUCUNE],
       r"$\dfrac{3^{4{,}5}}{3^{1{,}5}}=3^{4{,}5-1{,}5}=3^3$."),
    m1(r"$\left(2^{1{,}5}\right)^3$", R_MULT, [R_ADD, R_BASES, R_AUCUNE],
       r"$\left(2^{1{,}5}\right)^3=2^{1{,}5\times3}=2^{4{,}5}$."),
    m1(r"$2^{0{,}5}\times5^{0{,}5}$", R_BASES, [R_ADD, R_MULT, R_AUCUNE],
       r"$2^{0{,}5}\times5^{0{,}5}=(2\times5)^{0{,}5}=10^{0{,}5}$."),
    m1(r"$2^{1{,}5}+2^{0{,}5}$", R_AUCUNE, [R_ADD, R_MULT, R_BASES],
       r"$2^{1{,}5}+2^{0{,}5}\approx2{,}83+1{,}41\approx4{,}24$, qui n'est pas $2^2=4$."),
]
S_M1 = (specs_choix(0, 'Produit : ajouter', ['multiplier', 'bases', 'aucune'])
        + specs_choix(1, 'Quotient : soustraire', ['ajouter', 'multiplier', 'aucune'])
        + specs_choix(2, 'Puissance : multiplier', ['ajouter', 'bases', 'aucune'])
        + specs_choix(3, 'Même exposant : bases', ['ajouter', 'multiplier', 'aucune'])
        + specs_choix(4, 'Somme : aucune règle', ['ajouter', 'multiplier', 'bases']))
ajouter('M1-methode-quelle-regle-pour-une-seule-puissance-exposants-reels', modele(
    'Méthode : quelle règle pour écrire sous une seule puissance (exposants réels) ?', N_AX,
    '1GEN-033', 2, V_M1, S_M1,
    'Choisir la règle sans faire le calcul, exposants décimaux : produit (ajouter), quotient'
    ' (soustraire), puissance (multiplier), même exposant (multiplier les bases), somme (aucune'
    ' règle)', intent='method', delay=40))

# --- C2 : sens de variation et courbe (1GEN-034) ---------------------------------------------

H_C2 = "Compare a à 1, comme pour la raison d'une suite géométrique."
NOMS_SENS = ['croissante', 'décroissante', 'constante']


def c2_sens(condition, bonne, explication):
    return choix_fixe(r"Si " + condition + r", la fonction $x\mapsto a^x$ est, sur"
                      r" $[0\,;+\infty[$ :", SENS, bonne, [explication], H_C2)


V_C2 = [
    c2_sens(r"$a>1$", 0, r" Pour $a>1$, $x\mapsto a^x$ est " + PRIM_T('croissante')
            + r" : plus l'exposant est grand, plus $a^x$ est grand."),
    c2_sens(r"$0<a<1$", 1, r" Pour $0<a<1$, $x\mapsto a^x$ est " + PRIM_T('décroissante')
            + r" : multiplier par un nombre plus petit que $1$ fait diminuer."),
    c2_sens(r"$a=1$", 2, r" $1^x=1$ pour tout $x$ : la fonction est " + PRIM_T('constante')
            + r"."),
    vrai_faux(r"Pour tout réel $a>0$, la courbe de $x\mapsto a^x$ passe par le point $(0\,;1)$.",
              True, [r" $a^0=1$ : le point " + p(r'(0\,;1)') + r" est sur la courbe, quel que soit"
                     r" $a$."], H_C2),
    vrai_faux(r"Pour tout réel $a>0$, la courbe de $x\mapsto a^x$ passe par le point $(1\,;a)$.",
              True, [r" $a^1=a$ : le point " + p(r'(1\,;a)') + r" est sur la courbe. On y lit la"
                     r" valeur de $a$."], H_C2),
    vrai_faux(r"La fonction $x\mapsto a^x$ et la suite géométrique $u(n)=a^n$ ont le même sens de"
              r" variation.", True,
              [r" La fonction prolonge la suite : toutes deux sont " + PRIM_T('croissantes')
               + r" si $a>1$, " + PRIM_T('décroissantes') + r" si $0<a<1$."], H_C2),
]
S_C2 = (specs_fixe(0, 0, 3, NOMS_SENS) + specs_fixe(1, 1, 3, NOMS_SENS)
        + specs_fixe(2, 2, 3, NOMS_SENS) + specs_vf(3, True) + specs_vf(4, True)
        + specs_vf(5, True))
ajouter('C2-cours-sens-de-variation-et-courbe-de-x-a-puissance-x', modele(
    'Cours : sens de variation et courbe de x ↦ aˣ', N_AX, '1GEN-034', 3, V_C2, S_C2,
    'Sens de variation selon a (a > 1, 0 < a < 1, a = 1) ; vrai/faux : la courbe passe par'
    ' (0 ; 1) et (1 ; a) ; même sens que la suite géométrique aⁿ'))

# --- M2 : que lire sur la courbe ? (1GEN-059) -------------------------------------------------

H_M2 = "a⁰ = 1 et a¹ = a."
V_M2 = [
    choix(r"On dispose de la courbe d'une fonction $f:x\mapsto a^x$. Pour trouver $a$, on lit :",
          r"l'ordonnée du point d'abscisse $1$",
          [r"l'ordonnée du point d'abscisse $0$", r"l'abscisse du point d'ordonnée $1$",
           r"la pente de la courbe en $0$"],
          [r"$f(1)=a^1=a$ : on lit " + PRIM_T("l'ordonnée du point d'abscisse 1") + r".",
           r"Le point d'abscisse $0$ a toujours pour ordonnée $a^0=1$ : il ne dit rien de $a$ ; le"
           r" point d'ordonnée $1$ est ce même point."], H_M2),
    choix(r"On dispose de la courbe d'une fonction $f:x\mapsto a^x$. Pour savoir si $f$ est"
          r" croissante, on regarde :",
          r"si $f(1)=a$ est plus grand que $1$",
          [r"si $f(1)=a$ est positif", r"si la courbe passe par $(0\,;1)$",
           r"si $f(0)$ est plus grand que $1$"],
          [r"$f$ est croissante si et seulement si " + p(r'a>1') + r", c'est-à-dire si le point"
           r" d'abscisse $1$ est au-dessus de la droite $y=1$.",
           r"$a$ est toujours positif et la courbe passe toujours par $(0\,;1)$ : ces deux"
           r" remarques ne disent pas le sens de variation."], H_M2),
    choix(r"Pour tracer la courbe de $f:x\mapsto1{,}5^x$ sur $[0\,;4]$, on :",
          r"calcule $f(0)$, $f(1)$, $f(2)$, … et relie les points par une courbe sans angle",
          [r"place $(0\,;1)$ et $(4\,;f(4))$ et les relie à la règle",
           r"calcule $f(0)$, $f(1)$, $f(2)$, … et relie les points à la règle",
           r"trace la droite de coefficient directeur $1{,}5$ passant par $(0\,;1)$"],
          [r"On place quelques points de la courbe, puis on les relie par une "
           + PRIM_T('courbe sans angle') + r" : $f$ n'est pas affine.",
           r"Relier à la règle tracerait des segments : la courbe s'écarte de plus en plus d'une"
           r" droite."], H_M2),
]
S_M2 = (specs_choix(0, "Ordonnée en 1", ['ordonnée en 0', 'abscisse en 1', 'pente'])
        + specs_choix(1, 'a > 1', ['a positif', 'passe par (0 ; 1)', 'f(0) > 1'])
        + specs_choix(2, 'Points et courbe sans angle', ['deux points', 'règle', 'droite']))
ajouter('M2-methode-que-lire-sur-la-courbe-de-x-a-puissance-x', modele(
    'Méthode : que lire sur la courbe de x ↦ aˣ ?', N_AX, '1GEN-059', 4, V_M2, S_M2,
    'Choisir quoi lire ou faire, sans lire : a = ordonnée du point d\'abscisse 1 ; croissante si'
    ' a > 1 ; tracer en calculant des points et en reliant sans angle', intent='method', delay=40))

# --- C3 : l'exposant 1/n (1GEN-036) -----------------------------------------------------------

H_C3 = "a^(1/n) est le nombre positif dont la puissance n vaut a."
V_C3, S_C3 = vf_modele([
    (r"Pour $a>0$ et $n$ entier non nul, $a^{\frac{1}{n}}$ est le nombre positif dont la puissance"
     r" $n$ vaut $a$.", True,
     [r" $\left(a^{\frac{1}{n}}\right)^n=a^{\frac{1}{n}\times n}=a^1=a$ : c'est la "
      + PRIM_T('racine n-ième') + r" de $a$."]),
    (r"Pour $a>0$, $a^{\frac{1}{2}}=\sqrt{a}$.", True,
     [r" $\left(a^{\frac{1}{2}}\right)^2=a$ et $a^{\frac{1}{2}}>0$ : c'est " + p(r'\sqrt{a}')
      + r"."]),
    (r"$8^{\frac{1}{3}}=2$.", True,
     [r" $2^3=8$ et $2>0$ : " + p(r'8^{\frac{1}{3}}=2') + r"."]),
    (r"Pour $a>0$ et $n$ entier non nul, $a^{\frac{1}{n}}=\dfrac{a}{n}$.", False,
     [r" Élever à la puissance $\dfrac{1}{n}$ n'est pas " + PRIM_T('diviser par n')
      + r" : $8^{\frac{1}{3}}=2$, alors que $\dfrac{8}{3}\approx2{,}67$."]),
    (r"Pour $a>0$ et $n$ entier non nul, $\left(a^{\frac{1}{n}}\right)^n=a$.", True,
     [r" On multiplie les exposants : $\dfrac{1}{n}\times n=1$, donc "
      + p(r'\left(a^{\frac{1}{n}}\right)^n=a') + r"."]),
], H_C3)
ajouter('C3-cours-l-exposant-1-sur-n-vrai-ou-faux', modele(
    "Cours : l'exposant 1/n, vrai ou faux", N_AX, '1GEN-036', 5, V_C3, S_C3,
    'Vrai/faux : a^(1/n) est le positif dont la puissance n vaut a ; a^(1/2) = √a ; 8^(1/3) = 2 ;'
    ' (a^(1/n))ⁿ = a (vrais) ; a^(1/n) = a/n (faux)'))

# --- C4 : taux d'évolution moyen (1GEN-037) ---------------------------------------------------

H_C4 = "Le taux moyen t, appliqué n fois, donne la même évolution globale : (1 + t)ⁿ = coefficient global."
V_C4, S_C4 = vf_modele([
    (r"Une grandeur subit $n$ évolutions successives de coefficient global $C$. Son taux"
     r" d'évolution moyen $t$ vérifie $(1+t)^n=C$.", True,
     [r" Le taux moyen est le taux qui, appliqué $n$ fois, donne la même évolution : "
      + p(r'(1+t)^n=C') + r", donc $t=C^{\frac{1}{n}}-1$."]),
    (r"Le taux d'évolution moyen de plusieurs évolutions successives est la moyenne de leurs"
     r" taux.", False,
     [r" Les évolutions se " + PRIM_T('multiplient') + r", elles ne s'ajoutent pas : le taux"
      r" moyen se calcule avec le coefficient global, $t=C^{\frac{1}{n}}-1$."]),
    (r"Un prix augmente de $10\,\%$ puis baisse de $10\,\%$. Le taux d'évolution moyen de ces"
     r" deux évolutions est nul.", False,
     [r" Coefficient global : $1{,}1\times0{,}9=0{,}99$, une baisse de $1\,\%$.",
      r"Taux moyen : $0{,}99^{\frac{1}{2}}-1\approx" + PRIM + r"{-0{,}5\,\%}$, pas $0$."]),
    (r"Une population augmente de $21\,\%$ en $2$ ans. Son taux d'évolution annuel moyen est"
     r" $10\,\%$.", True,
     [r" $1{,}21^{\frac{1}{2}}=1{,}1$ : le taux annuel moyen est " + p(r'10\,\%')
      + r" ($1{,}1\times1{,}1=1{,}21$)."]),
    (r"Un prix augmente de $50\,\%$ en $5$ ans. Son taux d'évolution annuel moyen est $10\,\%$.",
     False,
     [r" $1{,}5^{\frac{1}{5}}\approx1{,}0845$ : le taux annuel moyen est d'environ "
      + p(r'8{,}45\,\%') + r".",
      r"$10\,\%$ par an pendant $5$ ans donnerait $1{,}1^5\approx1{,}61$, soit $+61\,\%$."]),
], H_C4)
ajouter('C4-cours-taux-d-evolution-moyen-vrai-ou-faux', modele(
    "Cours : taux d'évolution moyen, vrai ou faux", N_TM, '1GEN-037', 1, V_C4, S_C4,
    'Vrai/faux : (1 + t)ⁿ = coefficient global (vrai) ; moyenne des taux (faux) ; +10 % puis'
    ' −10 % → taux moyen nul (faux) ; +21 % en 2 ans → 10 % par an (vrai) ; +50 % en 5 ans → 10 %'
    ' par an (faux)'))

# --- M3 : quel calcul pour un taux moyen ? (1GEN-040) -----------------------------------------

H_M3 = "Passe par le coefficient global, puis prends sa puissance 1/n."
V_M3 = [
    choix(r"Une grandeur a été multipliée par $C$ en $n$ ans. Son taux d'évolution annuel moyen"
          r" $t$ s'obtient par :",
          r"$t=C^{\frac{1}{n}}-1$",
          [r"$t=\dfrac{C-1}{n}$", r"$t=C^n-1$", r"$t=C^{\frac{1}{n}}$"],
          [r"$(1+t)^n=C$, donc $1+t=C^{\frac{1}{n}}$ et " + p(r't=C^{\frac{1}{n}}-1') + r".",
           r"$\dfrac{C-1}{n}$ partage l'évolution globale comme si elle s'ajoutait ;"
           r" $C^{\frac{1}{n}}$ est le coefficient moyen, pas le taux."], H_M3),
    choix(r"Un prix évolue de $t_1$, puis de $t_2$ (taux écrits en décimal). Le taux d'évolution"
          r" moyen de ces deux évolutions s'obtient par :",
          r"$\left((1+t_1)(1+t_2)\right)^{\frac{1}{2}}-1$",
          [r"$\dfrac{t_1+t_2}{2}$", r"$(1+t_1)(1+t_2)-1$", r"$\sqrt{t_1\times t_2}$"],
          [r"Coefficient global : $(1+t_1)(1+t_2)$ ; sur deux évolutions, on prend sa puissance"
           r" $\dfrac{1}{2}$ : " + p(r'\left((1+t_1)(1+t_2)\right)^{\frac{1}{2}}-1') + r".",
           r"$\dfrac{t_1+t_2}{2}$ est la moyenne des taux, fausse en général ;"
           r" $(1+t_1)(1+t_2)-1$ est le taux global."], H_M3),
    choix(r"Une population passe de $V_0$ à $V_1$ habitants en $n$ ans. Son taux d'évolution"
          r" annuel moyen s'obtient par :",
          r"$\left(\dfrac{V_1}{V_0}\right)^{\frac{1}{n}}-1$",
          [r"$\dfrac{V_1-V_0}{n}$", r"$\dfrac{V_1-V_0}{n\,V_0}$",
           r"$\left(\dfrac{V_1}{V_0}\right)^n-1$"],
          [r"Le coefficient global est $\dfrac{V_1}{V_0}$ ; le taux moyen est "
           + p(r'\left(\dfrac{V_1}{V_0}\right)^{\frac{1}{n}}-1') + r".",
           r"$\dfrac{V_1-V_0}{n}$ est un accroissement moyen en habitants, pas un taux ;"
           r" $\dfrac{V_1-V_0}{n\,V_0}$ fait comme si les hausses s'ajoutaient."], H_M3),
]
S_M3 = (specs_choix(0, 'C^(1/n) − 1', ['(C − 1)/n', 'Cⁿ − 1', 'sans − 1'])
        + specs_choix(1, 'Puissance 1/2 du coefficient global', ['moyenne', 'taux global',
                                                                 'racine du produit'])
        + specs_choix(2, '(V₁/V₀)^(1/n) − 1', ['accroissement moyen', 'linéaire', 'puissance n']))
ajouter('M3-methode-quel-calcul-pour-un-taux-d-evolution-moyen', modele(
    "Méthode : quel calcul pour un taux d'évolution moyen ?", N_TM, '1GEN-040', 2, V_M3, S_M3,
    'Choisir le calcul sans le faire : C^(1/n) − 1 ; puissance 1/2 du coefficient global de deux'
    ' évolutions ; (V₁/V₀)^(1/n) − 1 (pièges : moyenne des taux, (C − 1)/n, oubli du − 1)',
    intent='method', delay=45))

# =============================================================================================
# Partie 2 : Modéliser une évolution continue
# =============================================================================================

# --- C5 : discret ou continu (1GEN-056) -------------------------------------------------------

H_C5 = "Instants entiers : une suite. Tous les instants : une fonction."
V_C5 = [
    choix(r"Un nombre de bactéries est multiplié par $1{,}2$ chaque heure. On le relève à chaque"
          r" heure entière $n=0$, $1$, $2$… On le modélise par :",
          r"une suite géométrique $u(n)=u(0)\times1{,}2^n$",
          [r"une fonction $f(x)=k\times1{,}2^x$ définie pour $x\geqslant0$",
           r"une suite arithmétique de raison $1{,}2$",
           r"une fonction affine de coefficient $1{,}2$"],
          [r"Relevé aux instants entiers : c'est un phénomène " + PRIM_T('discret')
           + r", modélisé par une suite géométrique.",
           r"La fonction $k\times1{,}2^x$ conviendrait pour suivre le nombre à tout instant."],
          H_C5),
    choix(r"Un nombre de bactéries est multiplié par $1{,}2$ chaque heure. On veut le connaître à"
          r" tout instant $x\geqslant0$, en heures. On le modélise par :",
          r"une fonction $f(x)=k\times1{,}2^x$",
          [r"une suite géométrique $u(n)=u(0)\times1{,}2^n$",
           r"une fonction affine $f(x)=1{,}2x+k$", r"une suite arithmétique de raison $1{,}2$"],
          [r"À tout instant : c'est un phénomène " + PRIM_T('continu')
           + r", modélisé par la fonction $x\mapsto k\times1{,}2^x$.",
           r"Une suite ne donne la valeur qu'aux heures entières."], H_C5),
    choix(r"Une suite géométrique est définie par $u(n)=3\times1{,}2^n$. On la prolonge à tous les"
          r" réels $x\geqslant0$ par la fonction :",
          r"$f(x)=3\times1{,}2^x$",
          [r"$f(x)=3+1{,}2x$", r"$f(x)=3{,}6^x$", r"$f(x)=1{,}2\times3^x$"],
          [r"On garde le même premier terme et le même nombre $1{,}2$ : " + p(r'f(x)=3\times1{,}2^x')
           + r", et $f(n)=u(n)$ pour tout entier $n$.",
           r"$3{,}6^x$ multiplie $3$ par $1{,}2$ avant d'élever à la puissance : ce n'est pas la"
           r" même fonction."], H_C5),
    choix(r"Un capital est placé à intérêts composés. On veut sa valeur au bout de $2{,}5$ années."
          r" On utilise :",
          r"une fonction $x\mapsto k\times a^x$, car $2{,}5$ n'est pas un entier",
          [r"une suite géométrique, car les intérêts sont annuels",
           r"une suite arithmétique, car le taux est fixe",
           r"une fonction affine, car le temps s'écoule régulièrement"],
          [r"$2{,}5$ n'est pas un rang entier : la suite ne le donne pas. La fonction "
           + PRIM_T('prolonge') + r" la suite aux valeurs non entières.",
           r"Un taux fixe donne une évolution exponentielle, pas linéaire."], H_C5),
]
S_C5 = (specs_choix(0, 'Suite géométrique', ['fonction', 'arithmétique', 'affine'])
        + specs_choix(1, 'Fonction k × 1,2^x', ['suite', 'affine', 'arithmétique'])
        + specs_choix(2, '3 × 1,2^x', ['affine', '3,6^x', 'inversé'])
        + specs_choix(3, 'Fonction', ['suite', 'arithmétique', 'affine']))
ajouter('C5-cours-croissance-exponentielle-discret-ou-continu', modele(
    'Cours : croissance exponentielle, discret ou continu', N_EXP, '1GEN-056', 1, V_C5, S_C5,
    'Instants entiers → suite géométrique ; tout instant → fonction k × aˣ ; une suite u(0) × qⁿ'
    ' se prolonge par u(0) × qˣ ; valeur au bout de 2,5 ans → fonction'))

# --- M4 : suite géométrique ou fonction ? (1GEN-038) ------------------------------------------

H_M4 = "La grandeur est-elle connue à des instants entiers, ou à tout instant ?"
SUITE = r"une suite géométrique"
FONCTION = r"une fonction $x\mapsto k\times a^x$"
ARITH = r"une suite arithmétique"
AFFINE = r"une fonction affine"


def m4(enonce, est_suite, explication):
    bonne, autres = (SUITE, [FONCTION, ARITH, AFFINE]) if est_suite else (FONCTION,
                                                                          [SUITE, ARITH, AFFINE])
    return choix(enonce + r" Pour la modéliser, on choisit :", bonne, autres,
                 [explication, r"Une évolution à taux constant est exponentielle : ni suite"
                  r" arithmétique ni fonction affine."], H_M4)


V_M4 = [
    m4(r"Le nombre d'abonnés d'un site augmente de $4\,\%$ par an ; on le relève chaque"
       r" $1^{\text{er}}$ janvier.", True,
       r"Un relevé par an, à des rangs entiers : " + PRIM_T('suite géométrique') + r" de raison"
       r" $1{,}04$."),
    m4(r"La quantité d'un médicament dans le sang baisse de $15\,\%$ par heure ; on veut la"
       r" connaître à tout instant.", False,
       r"À tout instant : " + PRIM_T('fonction') + r" $x\mapsto k\times0{,}85^x$."),
    m4(r"Un capital rapporte $3\,\%$ par an à intérêts composés ; on veut sa valeur au bout de"
       r" $2{,}5$ ans.", False,
       r"$2{,}5$ n'est pas un entier : " + PRIM_T('fonction') + r" $x\mapsto k\times1{,}03^x$."),
    m4(r"Dans le triangle de Sierpinski, le nombre de triangles noirs est multiplié par $3$ à"
       r" chaque étape ; on le compte à l'étape $n$.", True,
       r"Les étapes sont entières : " + PRIM_T('suite géométrique') + r" de raison $3$."),
]
S_M4 = (specs_choix(0, 'Suite', ['fonction', 'arithmétique', 'affine'])
        + specs_choix(1, 'Fonction', ['suite', 'arithmétique', 'affine'])
        + specs_choix(2, 'Fonction', ['suite', 'arithmétique', 'affine'])
        + specs_choix(3, 'Suite', ['fonction', 'arithmétique', 'affine']))
ajouter('M4-methode-suite-geometrique-ou-fonction-k-a-puissance-x', modele(
    'Méthode : suite géométrique ou fonction x ↦ k × aˣ ?', N_EXP, '1GEN-038', 2, V_M4, S_M4,
    'Choisir le modèle sans calcul : abonnés relevés chaque 1er janvier, triangles de Sierpinski'
    ' (suite) ; médicament à tout instant, capital au bout de 2,5 ans (fonction) ; pièges : suite'
    ' arithmétique, fonction affine', intent='method', delay=40))

# --- M5 : seuil sur la courbe (1GEN-060) ------------------------------------------------------

H_M5 = "Le seuil est une ordonnée ; la réponse est une abscisse."
ETAPES_M5 = [
    [r"Tracer la droite d'équation $y=1500$.",
     r"Repérer le point d'intersection de cette droite avec la courbe.",
     r"Lire l'abscisse de ce point.",
     r"Conclure : le capital dépasse $1500$ € à partir de cette durée."],
    [r"Tracer la droite d'équation $y=50$.",
     r"Repérer le point d'intersection de cette droite avec la courbe.",
     r"Lire l'abscisse de ce point.",
     r"Conclure : la quantité passe sous $50$ mg au bout de cette durée."],
]
V_M5 = [
    ranger(r"La courbe de $f(x)=1000\times1{,}04^x$ donne la valeur d'un capital, en euros, au bout"
           r" de $x$ années. On cherche sur le graphique à partir de quand il dépasse $1500$ €.\n\n"
           r"Range les étapes de la démarche dans l'ordre.", ETAPES_M5[0],
           [r"Le seuil $1500$ est une **ordonnée** : on trace la droite $y=1500$, puis on lit"
            r" l'**abscisse** du point où la courbe la " + PRIM_T('coupe') + r".",
            r"La fonction est croissante : au-delà de cette abscisse, le capital dépasse"
            r" $1500$ €."], H_M5),
    ranger(r"La courbe de $f(x)=200\times0{,}8^x$ donne la quantité d'un médicament dans le sang,"
           r" en mg, au bout de $x$ heures. On cherche sur le graphique quand elle passe sous"
           r" $50$ mg.\n\nRange les étapes de la démarche dans l'ordre.", ETAPES_M5[1],
           [r"Le seuil $50$ est une **ordonnée** : on trace la droite $y=50$, puis on lit"
            r" l'**abscisse** du point où la courbe la " + PRIM_T('coupe') + r".",
            r"La fonction est décroissante : au-delà de cette abscisse, la quantité est sous"
            r" $50$ mg."], H_M5),
]
S_M5 = specs_ranger(0, ordre('M5-0', 4)) + specs_ranger(1, ordre('M5-1', 4))
ajouter('M5-methode-seuil-sur-la-courbe-d-une-fonction-exponentielle-etapes', modele(
    "Méthode : seuil sur la courbe d'une fonction exponentielle (étapes)", N_SEUIL, '1GEN-060', 1,
    V_M5, S_M5,
    'Étapes à ranger, croissance (capital) et décroissance (médicament) : tracer la droite y = S,'
    ' repérer l\'intersection avec la courbe, lire son abscisse, conclure', intent='method',
    delay=60))


def ecrire(nom, m):
    m = sauts(m)
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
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
