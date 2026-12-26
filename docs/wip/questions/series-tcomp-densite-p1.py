"""Écrit les modèles neufs W1 à W7 du chantier series-tcomp-densite (Terminale maths complémentaires, chapitre
« Lois à densité ») dans scripts/questions/tcomp-series-densite/. W8 à W13 : series-tcomp-densite-p23.py, même
dossier (ce script n'écrit et n'efface que ses propres fichiers, w01 à w07).

Phase 0 : docs/wip/series-tcomp-densite-progress.md, section « Lot des modèles : phase 0 », W1 à W7.

Formes : Cours = cartes (`courseCard`, modèle à part) ou choix simple ; Méthode (W2) = choix simple de la démarche,
sans calcul ; Application (W3) = une case à écriture par variation, valeurs tirées, trois erreurs prévues par case,
parcourues ici sur TOUS les tirages (aucune n'égale la bonne réponse ni une autre erreur de la case). Les choix et
les cartes n'ont pas d'erreur prévue : le piège de chaque option est dit dans la correction. Un coup de pouce par
variation.

Usage : python3 docs/wip/questions/series-tcomp-densite-p1.py scripts/questions/tcomp-series-densite
"""
import json
import os
import sys
from fractions import Fraction as Fr

DOSSIER = sys.argv[1]

# ---------------------------------------------------------------------------------------------
# Briques (comme docs/wip/questions/series-tcomp-integration.py)
# ---------------------------------------------------------------------------------------------

# Messages d'erreur tels que la résolution les réécrit (sortie « obtenu » de question:specs) : les specs
# attendent cette forme.
REECRIT = {
 r"Une primitive de $2x$ est $x^2$, pas $\dfrac{x^2}{2}$ : le coefficient $2$ s'est perdu.":
 r"Une primitive de $2 x$ est $x^2$, pas $\dfrac{x^2}{2}$ : le coefficient $2$ s'est perdu.",
 r"Une primitive de $3x^2$ est $x^3$, pas $\dfrac{x^3}{3}$ : le coefficient $3$ s'est perdu.":
 r"Une primitive de $3 x^2$ est $x^3$, pas $\dfrac{x^3}{3}$ : le coefficient $3$ s'est perdu.",
 r"Une primitive d'un produit n'est pas le produit des primitives : développe d'abord la densité en"
 r" $6x-6x^2$.":
 r"Une primitive d'un produit n'est pas le produit des primitives : développe d'abord la densité en"
 r" $6 x - 6 x^2$.",
}


def spec(desc, vi, answers, status, variables=None, message=None, violations=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = REECRIT.get(message, message)
    if violations:
        expected['constraintViolations'] = violations
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def modele(title, noeud, point, level, variations, specs, description, cours=False,
           carte=False, shared=None, delay=30, options=None):
    opts = dict(options or {})
    if cours:
        opts['courseQuestion'] = True
    if carte:
        opts['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['T_COMP'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if opts:
        m['options'] = opts
    m.update({'shared': shared or {}, 'variations': variations, 'testSpecs': specs})
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None):
    c = {'expectedAnswer': attendue}
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def variation_tiree(enonce, variables, blanks, steps, hint, conditions=None):
    return {'statement': enonce, 'variables': [{'name': n, 'expression': x} for n, x in variables],
            'conditions': conditions or [], 'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def specs_choix(vi, juste, erreurs):
    out = [spec(juste, vi, '0', 'correct')]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect'))
    return out


def distinctes(nom, juste, erreurs):
    """Garde : aucune erreur prévue n'égale la bonne réponse, ni une autre erreur."""
    valeurs = [juste] + erreurs
    for i, a in enumerate(valeurs):
        for b in valeurs[i + 1:]:
            assert a != b, f'{nom} : deux réponses égales ({a})'


def tex(q):
    """Fraction exacte écrite comme l'élève la tape : entier, ou \\frac, signe devant."""
    q = Fr(q)
    if q.denominator == 1:
        return str(q.numerator)
    signe = '-' if q < 0 else ''
    return signe + r'\frac{' + str(abs(q.numerator)) + '}{' + str(q.denominator) + '}'


def dec(q):
    """Fraction décimale écrite avec la virgule de l'élève ({,})."""
    q = Fr(q)
    n = 0
    while (q * 10 ** n).denominator != 1:
        n += 1
        assert n < 8, f'{q} n\'est pas décimal'
    s = f'{float(q):.{n}f}' if n else str(q.numerator)
    return s.replace('.', '{,}')


N_DENS = 'Probabilités > Autres lois > densité et aire'
N_REP = 'Probabilités > Autres lois > fonction de répartition'
N_EV = 'Probabilités > Autres lois > espérance et variance'
N_UNIF = 'Probabilités > Autres lois > loi uniforme continue'

MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


P0 = r'\textcolor{{{color:primary.0}}}{'
DX = r'\,\mathrm{d}x'


def courbe(*lignes):
    """Bloc ```courbe, vrais sauts de ligne (une chaîne brute les garderait littéraux)."""
    return '```courbe\n' + '\n'.join(lignes) + '\n```'


# =============================================================================================
# W1 — Carte : la loi à densité
# =============================================================================================

# Densité f(x) = 0,75x(2 − x) sur [0 ; 2] : aire totale 0,75 × 4/3 = 1 ; P(0,5 ⩽ X ⩽ 1,5) = 11/16.
COURBE_W1 = courbe(
    'x: -0.5 ; 2.5',
    'y: -0.1 ; 1',
    'grille: 0.5 ; 0.25',
    'f(x) = 0.75*x*(2-x) sur [0 ; 2]   bleu   nom=C_f',
    'aire: f ; 0.5 ; 1.5',
    'taille: moyenne',
    'description: Densité en cloche sur [0 ; 2], de sommet (1 ; 0,75) ; aire coloriée entre 0,5 et 1,5.')
VERSO_W1 = [
    r"Une **densité de probabilité** sur un intervalle $I$ est une fonction $f$ **continue** et **positive** sur"
    r" $I$, dont l'aire totale sous la courbe vaut $1$ : sur $I=[a\,;b]$, $\displaystyle\int_a^b f(x)" + DX
    + r"=1$.",
    r"Une variable aléatoire $X$ de densité $f$ prend ses valeurs dans $I$. Pour $[c\,;d]$ inclus dans $I$ :"
    r" $P(c\leqslant X\leqslant d)=\displaystyle\int_c^d f(x)" + DX + r"$, l'**aire** sous la courbe de $f$"
    r" entre $c$ et $d$.",
    r"Exemple : $f(x)=0{,}75x(2-x)$ est une densité sur $[0\,;2]$. L'aire coloriée est"
    r" $P(0{,}5\leqslant X\leqslant1{,}5)=\displaystyle\int_{0{,}5}^{1{,}5}f(x)" + DX + r"=\dfrac{11}{16}$."
    '\n\n' + COURBE_W1,
    r"Pour tout nombre $c$, $P(X=c)=\displaystyle\int_c^c f(x)" + DX + r"=0$ : un segment n'a pas d'aire.",
    r"Conséquence : les inégalités larges ou strictes donnent la **même** probabilité,"
    r" $P(c<X<d)=P(c\leqslant X\leqslant d)$."]
ajouter('w01-cours-carte-la-loi-a-densite', modele(
    'Cours : la loi à densité (carte)', N_DENS, 'TCOMP-308', 1,
    [carte_v(r"Qu'est-ce qu'une densité de probabilité sur $[a\,;b]$ ? Comment calcule-t-on"
             r" $P(c\leqslant X\leqslant d)$ pour une variable aléatoire $X$ de densité $f$ ? Que vaut $P(X=c)$ ?",
             VERSO_W1, "Pense à une aire sous une courbe : laquelle vaut 1 ?"),
     carte_v(r"$X$ a pour densité $f$ sur $[0\,;2]$. Pourquoi $P(0{,}5<X<1{,}5)$ et"
             r" $P(0{,}5\leqslant X\leqslant1{,}5)$ sont-elles égales ? Comment les lire sur la courbe de $f$ ?",
             VERSO_W1, "Que vaut l'aire sous la courbe au-dessus d'un seul point ?")],
    [], "Carte de cours : densité = f continue, positive, aire totale 1 ; P(c ⩽ X ⩽ d) = intégrale de c à d,"
    " une aire (courbe, aire coloriée) ; P(X = c) = 0, inégalités larges ou strictes équivalentes",
    cours=True, carte=True))

# =============================================================================================
# W2 — Méthode : loi à densité, quelle démarche ?
# =============================================================================================

Q_W2 = "\n\nQuelle démarche choisir ?"
H_W2 = ("Une probabilité, pour une loi à densité, est une aire sous la courbe ; et l'aire totale vaut 1.")
ajouter('w02-methode-loi-a-densite-quelle-demarche', modele(
    'Méthode : loi à densité, quelle démarche ?', N_DENS, 'TCOMP-314', 2,
    [choix(r"On veut savoir si une fonction $f$, donnée par sa formule sur $[0\,;2]$, est une densité de"
           r" probabilité sur $[0\,;2]$." + Q_W2,
           r"vérifier que $f$ est continue et positive sur $[0\,;2]$, puis que $\displaystyle\int_0^2 f(x)" + DX
           + r"=1$",
           [r"vérifier seulement que $\displaystyle\int_0^2 f(x)" + DX + r"=1$",
            r"vérifier que $f(x)\leqslant1$ pour tout $x$ de $[0\,;2]$",
            r"vérifier que $f(2)=1$"],
           [r"Une densité est continue, **positive**, et l'aire totale sous sa courbe vaut $1$ : il faut les trois"
            r" conditions.",
            r"Le piège : l'intégrale seule ; une fonction négative par endroits peut avoir une intégrale égale à"
            r" $1$, mais ses « probabilités » négatives n'ont pas de sens.",
            r"$f(x)$ n'est pas une probabilité : une densité peut dépasser $1$ (sur $[0\,;0{,}5]$, la densité"
            r" constante vaut $2$). Et $f(2)=1$ ne dit rien de l'aire."], H_W2),
     choix(r"$f(x)=kx^2$ sur $[0\,;3]$, avec $k$ réel strictement positif. On cherche $k$ pour que $f$ soit une"
           r" densité de probabilité sur $[0\,;3]$." + Q_W2,
           r"résoudre l'équation $\displaystyle\int_0^3 kx^2" + DX + r"=1$",
           [r"résoudre l'équation $f(3)=1$",
            r"résoudre l'équation $\displaystyle\int_0^3 kx^2" + DX + r"=0$",
            r"choisir $k$ pour que $f(x)\leqslant1$ sur $[0\,;3]$"],
           [r"$f$ est continue et positive pour $k>0$ ; il reste à imposer une aire totale égale à $1$ :"
            r" $\displaystyle\int_0^3 kx^2" + DX + r"=9k=1$, donc $k=\dfrac{1}{9}$.",
            r"Le piège : $f(3)=1$ confond la densité avec une probabilité ; c'est l'**aire** sous la courbe qui"
            r" vaut $1$, pas une valeur de $f$."], H_W2),
     choix(r"$X$ a pour densité une fonction $f$ sur $[0\,;4]$. On veut calculer $P(X\geqslant1)$." + Q_W2,
           r"calculer $\displaystyle\int_1^4 f(x)" + DX + r"$, ou $1-P(X<1)$",
           [r"calculer $f(1)$",
            r"calculer $\displaystyle\int_0^1 f(x)" + DX + r"$",
            r"calculer $1-f(1)$"],
           [r"$P(X\geqslant1)$ est l'aire sous la courbe entre $1$ et $4$ ; ou bien, par le complémentaire, $1$"
            r" moins l'aire entre $0$ et $1$.",
            r"Le piège : $f(1)$ est une valeur de la densité, pas une probabilité ; et"
            r" $\displaystyle\int_0^1 f(x)" + DX + r"$ est $P(X\leqslant1)$, l'événement contraire."], H_W2),
     choix(r"$X$ a pour densité une fonction $f$ sur $[0\,;5]$. On veut calculer $P(X=2)$." + Q_W2,
           r"rien à calculer : $P(X=2)=0$",
           [r"calculer $f(2)$",
            r"calculer $\displaystyle\int_0^2 f(x)" + DX + r"$",
            r"calculer $\displaystyle\int_2^5 f(x)" + DX + r"$"],
           [r"$P(X=2)=\displaystyle\int_2^2 f(x)" + DX + r"=0$ : l'aire au-dessus d'un seul point est nulle.",
            r"Le piège : $f(2)$, la valeur de la densité, n'est pas une probabilité ; les deux intégrales"
            r" donnent $P(X\leqslant2)$ et $P(X\geqslant2)$."], H_W2)],
    specs_choix(0, 'continue, positive, intégrale 1', ['intégrale seule', 'f ⩽ 1', 'f(2) = 1'])
    + specs_choix(1, 'intégrale = 1', ['f(3) = 1', 'intégrale = 0', 'f ⩽ 1'])
    + specs_choix(2, 'intégrale de 1 à 4', ['f(1)', 'intégrale de 0 à 1', '1 − f(1)'])
    + specs_choix(3, 'P(X = 2) = 0', ['f(2)', 'intégrale de 0 à 2', 'intégrale de 2 à 5']),
    "Choisir la démarche, sans calcul : est-ce une densité (continue, positive, intégrale 1) ; trouver k"
    " (intégrale = 1) ; P(X ⩾ c) (intégrale de c à b ou 1 − P(X < c)) ; P(X = c) = 0", delay=45))

# =============================================================================================
# W3 — Loi à densité : une probabilité par une intégrale (valeurs tirées, trois erreurs par case)
# =============================================================================================

# v0 : f(x) = 2x sur [0 ; 1], P(X ⩽ t), t = k/10. Juste t² ; erreurs : f(t) = 2t, complémentaire 1 − t²,
# primitive fausse x²/2 (coefficient 2 oublié).
for k in range(1, 10):
    t = Fr(k, 10)
    distinctes(f'W3 v0 k={k}', t * t, [2 * t, 1 - t * t, t * t / 2])

# v1 : f(x) = 3x² sur [0 ; 1], P(a ⩽ X ⩽ b), a = u/10 < b = w/10. Juste b³ − a³ ; erreurs : f(b) − f(a),
# F(b) seul (borne a oubliée), primitive fausse x³/3.
for u in range(1, 9):
    for w in range(u + 1, 10):
        a, b = Fr(u, 10), Fr(w, 10)
        distinctes(f'W3 v1 u={u} w={w}', b ** 3 - a ** 3, [3 * b * b - 3 * a * a, b ** 3, (b ** 3 - a ** 3) / 3])

# v2 : f(x) = 2/x² sur [1 ; 2], P(X ⩽ c), c = m/10. F(x) = −2/x ; juste 2 − 2/c ; erreurs : f(c) = 2/c²,
# F(c) seul (borne 1 oubliée), complémentaire 2/c − 1.
for m in range(11, 20):
    c = Fr(m, 10)
    distinctes(f'W3 v2 m={m}', 2 - 2 / c, [2 / (c * c), -2 / c, 2 / c - 1])

# v3 : f(x) = 6x(1 − x) sur [0 ; 1], P(X ⩽ 1/q). F(x) = 3x² − 2x³ ; erreurs : f(1/q), complémentaire,
# primitive d'un produit prise comme produit (3x² × (1 − x)).
for q in range(3, 7):
    s = Fr(1, q)
    distinctes(f'W3 v3 q={q}', 3 * s * s - 2 * s ** 3, [6 * s * (1 - s), 1 - (3 * s * s - 2 * s ** 3),
                                                       3 * s * s * (1 - s)])
assert 3 * Fr(1, 9) - 2 * Fr(1, 27) == Fr(7, 27)

M_FT = (r"Tu as calculé la valeur de la densité au seuil. Une probabilité est une aire sous la courbe : il faut"
        r" intégrer la densité.")
M_COMP = (r"Tu as calculé la probabilité de l'événement contraire. Relis le sens de l'inégalité, et l'intervalle"
          r" d'intégration.")
M_V0_PRIM = r"Une primitive de $2x$ est $x^2$, pas $\dfrac{x^2}{2}$ : le coefficient $2$ s'est perdu."
M_V1_DIFF = (r"Tu as fait la différence des valeurs de la densité aux bornes. Une probabilité est une aire : on"
             r" prend une primitive de la densité, puis la différence de ses valeurs.")
M_V1_BAS = (r"Tu as oublié de retrancher la valeur de la primitive à la borne du bas : l'intervalle ne part pas"
            r" de $0$.")
M_V1_PRIM = r"Une primitive de $3x^2$ est $x^3$, pas $\dfrac{x^3}{3}$ : le coefficient $3$ s'est perdu."
M_V2_BAS = (r"Tu as oublié de retrancher la valeur de la primitive en $1$, la borne du bas. Une probabilité est"
            r" toujours entre $0$ et $1$.")
M_V3_PROD = (r"Une primitive d'un produit n'est pas le produit des primitives : développe d'abord la densité en"
             r" $6x-6x^2$.")

INT_V0 = r"\displaystyle\int_0^{ {{eval:k/10;d}} }2x" + DX
v0 = variation_tiree(
    r"La variable aléatoire $X$ a pour densité la fonction $f$ définie sur $[0\,;1]$ par $f(x)=2x$." '\n\n'
    r"Calcule $P(X\leqslant {{eval:k/10;d}})$. Donne la valeur exacte." '\n\n'
    r"$P(X\leqslant {{eval:k/10;d}})=?$",
    [('k', '1..9')],
    [case('{{eval:k^2/100}}', [
        erreur('{{eval:2*k/10}}', M_FT, 'Valeur de la densité au lieu de l\'intégrale'),
        erreur('{{eval:1-k^2/100}}', M_COMP, 'Événement contraire'),
        erreur('{{eval:k^2/200}}', M_V0_PRIM, 'Primitive fausse : x²/2')])],
    [r"$P(X\leqslant {{eval:k/10;d}})$ est l'aire sous la courbe de $f$ entre $0$ et ${{eval:k/10;d}}$ :"
     r" $P(X\leqslant {{eval:k/10;d}})=" + INT_V0 + r"$.",
     r"Une primitive de $2x$ est $x^2$.",
     r"$P(X\leqslant {{eval:k/10;d}})=\Big[x^2\Big]_0^{ {{eval:k/10;d}} }={{eval:k/10;d}}^2-0^2="
     + P0 + r"{{eval:k^2/100;d}}}$."],
    r"Une probabilité est une aire : intègre la densité de $0$ jusqu'au seuil.")

v1 = variation_tiree(
    r"La variable aléatoire $X$ a pour densité la fonction $f$ définie sur $[0\,;1]$ par $f(x)=3x^2$." '\n\n'
    r"Calcule $P({{eval:u/10;d}}\leqslant X\leqslant {{eval:w/10;d}})$. Donne la valeur exacte." '\n\n'
    r"$P({{eval:u/10;d}}\leqslant X\leqslant {{eval:w/10;d}})=?$",
    [('u', '1..8'), ('w', '{{eval:u+1}}..9')],
    [case('{{eval:(w^3-u^3)/1000}}', [
        erreur('{{eval:3*(w^2-u^2)/100}}', M_V1_DIFF, 'Différence des valeurs de la densité'),
        erreur('{{eval:w^3/1000}}', M_V1_BAS, 'Borne du bas oubliée'),
        erreur('{{eval:(w^3-u^3)/3000}}', M_V1_PRIM, 'Primitive fausse : x³/3')])],
    [r"La probabilité est l'aire sous la courbe de $f$ entre ${{eval:u/10;d}}$ et ${{eval:w/10;d}}$ :"
     r" $\displaystyle\int_{ {{eval:u/10;d}} }^{ {{eval:w/10;d}} }3x^2" + DX + r"$.",
     r"Une primitive de $3x^2$ est $x^3$.",
     r"$P({{eval:u/10;d}}\leqslant X\leqslant {{eval:w/10;d}})={{eval:w/10;d}}^3-{{eval:u/10;d}}^3"
     r"={{eval:w^3/1000;d}}-{{eval:u^3/1000;d}}=" + P0 + r"{{eval:(w^3-u^3)/1000;d}}}$."],
    r"Cherche une primitive $F$ de $3x^2$, puis calcule $F(b)-F(a)$ avec les deux bornes.")

v2 = variation_tiree(
    r"La variable aléatoire $X$ a pour densité la fonction $f$ définie sur $[1\,;2]$ par"
    r" $f(x)=\dfrac{2}{x^2}$." '\n\n'
    r"Calcule $P(X\leqslant {{eval:m/10;d}})$. Donne la valeur exacte, sous la forme d'une fraction"
    r" irréductible." '\n\n'
    r"$P(X\leqslant {{eval:m/10;d}})=?$",
    [('m', '11..19')],
    [case('{{eval:2-20/m}}', [
        erreur('{{eval:200/m^2}}', M_FT, 'Valeur de la densité au lieu de l\'intégrale'),
        erreur('{{eval:-20/m}}', M_V2_BAS, 'Borne du bas oubliée'),
        erreur('{{eval:20/m-1}}', M_COMP, 'Événement contraire')])],
    [r"$X$ prend ses valeurs dans $[1\,;2]$ : $P(X\leqslant {{eval:m/10;d}})="
     r"\displaystyle\int_1^{ {{eval:m/10;d}} }\dfrac{2}{x^2}" + DX + r"$.",
     r"Une primitive de $\dfrac{2}{x^2}$ est $-\dfrac{2}{x}$.",
     r"$P(X\leqslant {{eval:m/10;d}})=-\dfrac{2}{ {{eval:m/10;d}} }-\left(-\dfrac{2}{1}\right)"
     r"=2-{{eval:20/m}}=" + P0 + r"{{eval:2-20/m}}}$."],
    r"L'intégrale part de $1$, la plus petite valeur de $X$ ; une primitive de $\dfrac{1}{x^2}$ est"
    r" $-\dfrac{1}{x}$.")

v3 = variation_tiree(
    r"La variable aléatoire $X$ a pour densité la fonction $f$ définie sur $[0\,;1]$ par $f(x)=6x(1-x)$." '\n\n'
    r"Calcule $P\left(X\leqslant\dfrac{1}{ {{q}} }\right)$. Donne la valeur exacte, sous la forme d'une fraction"
    r" irréductible." '\n\n'
    r"$P\left(X\leqslant\dfrac{1}{ {{q}} }\right)=?$",
    [('q', '3..6')],
    [case('{{eval:3/q^2-2/q^3}}', [
        erreur('{{eval:6*(q-1)/q^2}}', M_FT, 'Valeur de la densité au lieu de l\'intégrale'),
        erreur('{{eval:1-3/q^2+2/q^3}}', M_COMP, 'Événement contraire'),
        erreur('{{eval:3*(q-1)/q^3}}', M_V3_PROD, 'Primitive d\'un produit')])],
    [r"On développe : $f(x)=6x-6x^2$, dont une primitive est $F(x)=3x^2-2x^3$.",
     r"$P\left(X\leqslant\dfrac{1}{ {{q}} }\right)=\displaystyle\int_0^{1/ {{q}} }(6x-6x^2)" + DX
     + r"=F\left(\dfrac{1}{ {{q}} }\right)-F(0)$.",
     r"$P\left(X\leqslant\dfrac{1}{ {{q}} }\right)={{eval:3/q^2}}-{{eval:2/q^3}}=" + P0
     + r"{{eval:3/q^2-2/q^3}}}$."],
    r"Développe d'abord $6x(1-x)$ pour trouver une primitive, puis intègre de $0$ au seuil.")

s_w3 = []
# v0, k = 3 : t = 0,3
t = Fr(3, 10)
s_w3 += [spec('Réponse juste (décimale)', 0, dec(t * t), 'correct', {'k': 3}),
         spec('Réponse juste (fraction)', 0, tex(t * t), 'correct', {'k': 3}),
         spec('Valeur de la densité', 0, dec(2 * t), 'incorrect', {'k': 3}, M_FT),
         spec('Événement contraire', 0, dec(1 - t * t), 'incorrect', {'k': 3}, M_COMP),
         spec('Primitive x²/2', 0, dec(t * t / 2), 'incorrect', {'k': 3}, M_V0_PRIM)]
# v1, u = 2, w = 5
a, b = Fr(2, 10), Fr(5, 10)
V1 = {'u': 2, 'w': 5}
s_w3 += [spec('Réponse juste (décimale)', 1, dec(b ** 3 - a ** 3), 'correct', V1),
         spec('Réponse juste (fraction)', 1, tex(b ** 3 - a ** 3), 'correct', V1),
         spec('Différence des valeurs de la densité', 1, dec(3 * b * b - 3 * a * a), 'incorrect', V1, M_V1_DIFF),
         spec('Borne du bas oubliée', 1, dec(b ** 3), 'incorrect', V1, M_V1_BAS),
         spec('Primitive x³/3', 1, tex((b ** 3 - a ** 3) / 3), 'incorrect', V1, M_V1_PRIM)]
# v2, m = 15 : c = 1,5, juste 2/3 ; m = 16 : juste 3/4, décimal possible
c = Fr(15, 10)
s_w3 += [spec('Réponse juste', 2, tex(2 - 2 / c), 'correct', {'m': 15}),
         spec('Valeur de la densité', 2, tex(2 / (c * c)), 'incorrect', {'m': 15}, M_FT),
         spec('Borne du bas oubliée', 2, tex(-2 / c), 'incorrect', {'m': 15}, M_V2_BAS),
         spec('Événement contraire', 2, tex(2 / c - 1), 'incorrect', {'m': 15}, M_COMP),
         spec('Réponse juste (décimale, c = 1,6)', 2, dec(2 - 2 / Fr(16, 10)), 'correct', {'m': 16})]
# v3, q = 3 : 7/27
s = Fr(1, 3)
s_w3 += [spec('Réponse juste', 3, tex(3 * s * s - 2 * s ** 3), 'correct', {'q': 3}),
         spec('Valeur de la densité', 3, tex(6 * s * (1 - s)), 'incorrect', {'q': 3}, M_FT),
         spec('Événement contraire', 3, tex(1 - 3 * s * s + 2 * s ** 3), 'incorrect', {'q': 3}, M_COMP),
         spec('Primitive d\'un produit', 3, tex(3 * s * s * (1 - s)), 'incorrect', {'q': 3}, M_V3_PROD)]
assert tex(3 * s * s - 2 * s ** 3) == r'\frac{7}{27}'

ajouter('w03-loi-a-densite-une-probabilite-par-une-integrale', modele(
    'Loi à densité : une probabilité par une intégrale', N_DENS, 'TCOMP-315', 2, [v0, v1, v2, v3], s_w3,
    "Calculer une probabilité par une intégrale de la densité : 2x sur [0 ; 1], P(X ⩽ t) ; 3x², P(a ⩽ X ⩽ b) ;"
    " 2/x² sur [1 ; 2], P(X ⩽ c) ; 6x(1 − x), P(X ⩽ 1/q) (pièges : valeur de la densité, borne du bas oubliée,"
    " événement contraire, primitive fausse)", delay=120,
    options={'constraints': {'spaces': 'off'}},
    shared={'blankDefaults': {'acceptDecimal': True}}))

# =============================================================================================
# W4 — Carte : la fonction de répartition
# =============================================================================================

VERSO_W4 = [
    r"$X$ a pour densité $f$ sur $[a\,;b]$. Sa **fonction de répartition** est $F(x)=P(X\leqslant x)$ ; pour"
    r" $x$ dans $[a\,;b]$, $F(x)=\displaystyle\int_a^x f(t)\,\mathrm{d}t$, l'aire sous la courbe de $a$ à $x$.",
    r"$F$ est **croissante** : elle part de $0$ (en $a$, et avant) et arrive à $1$ (en $b$, et après).",
    r"Pour $c<d$ : $P(c<X\leqslant d)=F(d)-F(c)$ ; on retranche l'aire à gauche de $c$.",
    r"$P(X>c)=1-F(c)$, par l'événement contraire.",
    r"Comme $P(X=c)=0$, ces formules valent aussi avec des inégalités larges ou strictes.",
    r"Exemple : $f(x)=2x$ sur $[0\,;1]$ : $F(x)=x^2$, donc $P(0{,}5<X\leqslant1)=1-0{,}25=0{,}75$."]
ajouter('w04-cours-carte-la-fonction-de-repartition', modele(
    'Cours : la fonction de répartition (carte)', N_REP, 'TCOMP-309', 1,
    [carte_v(r"$X$ a pour densité $f$ sur $[a\,;b]$. Qu'est-ce que sa fonction de répartition $F$ ? Quelles sont"
             r" ses variations ? Comment s'écrivent $P(c<X\leqslant d)$ et $P(X>c)$ avec $F$ ?", VERSO_W4,
             "F(x) est une probabilité : celle de quel événement ?"),
     carte_v(r"$X$ a pour densité $f(x)=2x$ sur $[0\,;1]$. Que vaut sa fonction de répartition $F$ ? Calcule"
             r" $P(0{,}5<X\leqslant1)$ avec $F$.", VERSO_W4,
             "F(x) est l'aire sous la courbe de 0 à x : intègre 2t de 0 à x.")],
    [], "Carte de cours : F(x) = P(X ⩽ x) = intégrale de a à x ; croissante de 0 à 1 ; P(c < X ⩽ d) = F(d) − F(c) ;"
    " P(X > c) = 1 − F(c) ; exemple 2x sur [0 ; 1]", cours=True, carte=True))

# =============================================================================================
# W5 — Carte : espérance et variance d'une loi à densité
# =============================================================================================

VERSO_W5 = [
    r"$X$ a pour densité $f$ sur $[a\,;b]$. Son **espérance** est"
    r" $E(X)=\displaystyle\int_a^b x\,f(x)" + DX + r"$.",
    r"Sa **variance** est $V(X)=\displaystyle\int_a^b\left(x-E(X)\right)^2f(x)" + DX + r"$, et son **écart"
    r" type** $\sigma(X)=\sqrt{V(X)}$.",
    r"C'est le passage du discret au continu : pour une loi discrète, $E(X)=\sum x_ip_i$ et"
    r" $V(X)=\sum\left(x_i-E(X)\right)^2p_i$ ; la somme devient une intégrale, la probabilité $p_i$ devient"
    r" $f(x)\,\mathrm{d}x$.",
    r"Le piège : $\displaystyle\int_a^b f(x)" + DX + r"$ vaut toujours $1$ ; pour l'espérance, on intègre"
    r" $x\,f(x)$, pas $f(x)$.",
    r"Exemple : $f(x)=2x$ sur $[0\,;1]$ : $E(X)=\displaystyle\int_0^1 2x^2" + DX + r"=\dfrac{2}{3}$."]
ajouter('w05-cours-carte-esperance-et-variance-d-une-loi-a-densite', modele(
    "Cours : espérance et variance d'une loi à densité (carte)", N_EV, 'TCOMP-310', 1,
    [carte_v(r"$X$ a pour densité $f$ sur $[a\,;b]$. Comment s'écrivent son espérance, sa variance et son écart"
             r" type ?", VERSO_W5, "Pense aux formules d'une loi discrète : que devient la somme ?"),
     carte_v(r"Pour une loi discrète, $E(X)=\sum x_ip_i$. Que devient cette formule pour une variable $X$ de"
             r" densité $f$ sur $[a\,;b]$ ? Calcule $E(X)$ pour $f(x)=2x$ sur $[0\,;1]$.", VERSO_W5,
             "La somme devient une intégrale ; p_i devient f(x) dx.")],
    [], "Carte de cours : E(X) = intégrale de x f(x) ; V(X) = intégrale de (x − E(X))² f(x) ; σ = √V ; la somme"
    " Σ xᵢpᵢ devient une intégrale ; exemple 2x sur [0 ; 1]", cours=True, carte=True))

# =============================================================================================
# W6 — Carte : la loi uniforme sur [a ; b]
# =============================================================================================

# Loi uniforme sur [1 ; 5] : densité 0,25, rectangle d'aire 4 × 0,25 = 1 ; P(2 ⩽ X ⩽ 4) = 2/4 = 0,5.
COURBE_W6 = courbe(
    'x: -0.5 ; 6',
    'y: -0.1 ; 0.5',
    'grille: 1 ; 0.25',
    'f(x) = 0.25 sur [1 ; 5]   bleu   nom=C_f',
    'aire: f ; 2 ; 4',
    'taille: moyenne',
    'description: Densité de la loi uniforme sur [1 ; 5], constante égale à 0,25 ; aire coloriée entre 2 et 4.')
VERSO_W6 = [
    r"$X$ suit la **loi uniforme** sur $[a\,;b]$ si sa densité est **constante** sur $[a\,;b]$ :"
    r" $f(x)=\dfrac{1}{b-a}$. Sous sa courbe, un rectangle de base $b-a$ et de hauteur $\dfrac{1}{b-a}$,"
    r" d'aire $1$.",
    r"Pour $[c\,;d]$ inclus dans $[a\,;b]$ : $P(c\leqslant X\leqslant d)=\dfrac{d-c}{b-a}$, le rapport des"
    r" longueurs.",
    r"Exemple : sur $[1\,;5]$, la densité vaut $0{,}25$ et $P(2\leqslant X\leqslant4)=\dfrac{2}{4}=0{,}5$, l'aire"
    r" coloriée." '\n\n' + COURBE_W6,
    r"Fonction de répartition : $F(x)=\dfrac{x-a}{b-a}$ pour $x$ dans $[a\,;b]$.",
    r"$E(X)=\dfrac{a+b}{2}$, le milieu de $[a\,;b]$ ; $V(X)=\dfrac{(b-a)^2}{12}$.",
    r"Cas de $[0\,;1]$ : densité $1$, $F(x)=x$, $E(X)=\dfrac{1}{2}$, $V(X)=\dfrac{1}{12}$ ; c'est la loi de"
    r" `random()` en Python."]
ajouter('w06-cours-carte-la-loi-uniforme', modele(
    'Cours : la loi uniforme sur [a ; b] (carte)', N_UNIF, 'TCOMP-311', 1,
    [carte_v(r"$X$ suit la loi uniforme sur $[a\,;b]$. Quelle est sa densité ? Comment calcule-t-on"
             r" $P(c\leqslant X\leqslant d)$ ? Que valent $F(x)$, $E(X)$ et $V(X)$ ?", VERSO_W6,
             "La densité est constante, et l'aire totale vaut 1 : quelle hauteur ?"),
     carte_v(r"$X$ suit la loi uniforme sur $[0\,;1]$. Quelle est sa densité ? Que valent $F(x)$, $E(X)$ et"
             r" $V(X)$ ?", VERSO_W6, "Ici b − a = 1.")],
    [], "Carte de cours : loi uniforme sur [a ; b] : densité 1/(b − a), rectangle d'aire 1 (courbe) ;"
    " P(c ⩽ X ⩽ d) = (d − c)/(b − a) ; F(x) = (x − a)/(b − a) ; E = (a + b)/2 ; V = (b − a)²/12 ; cas [0 ; 1]",
    cours=True, carte=True))

# =============================================================================================
# W7 — Cours : la loi uniforme sur [a ; b] (choix)
# =============================================================================================

U_AB = r"$X$ suit la loi uniforme sur $[a\,;b]$, avec $a<b$."
H_W7 = r"La densité est constante : une probabilité est l'aire d'un rectangle de hauteur $\dfrac{1}{b-a}$."
ajouter('w07-cours-la-loi-uniforme-choix', modele(
    'Cours : la loi uniforme sur [a ; b] (choix)', N_UNIF, 'TCOMP-373', 1,
    [choix(U_AB + r" Son espérance $E(X)$ vaut :",
           r"$\dfrac{a+b}{2}$",
           [r"$\dfrac{b-a}{2}$", r"$a+b$", r"$\dfrac{(b-a)^2}{12}$"],
           [r"$E(X)=\dfrac{a+b}{2}$ : le **milieu** de $[a\,;b]$, comme la densité est constante.",
            r"Le piège : $\dfrac{b-a}{2}$ est la demi-longueur de l'intervalle, pas son milieu ;"
            r" $\dfrac{(b-a)^2}{12}$ est la variance."], r"Où se trouve le centre de l'intervalle $[a\,;b]$ ?"),
     choix(U_AB + r" Pour $a\leqslant c\leqslant d\leqslant b$, $P(c\leqslant X\leqslant d)$ vaut :",
           r"$\dfrac{d-c}{b-a}$",
           [r"$d-c$", r"$\dfrac{d}{b}$", r"$\dfrac{1}{b-a}$"],
           [r"C'est l'aire du rectangle de base $d-c$ et de hauteur $\dfrac{1}{b-a}$ : le rapport des longueurs"
            r" $\dfrac{d-c}{b-a}$.",
            r"Le piège : $d-c$ oublie la hauteur du rectangle (ce nombre peut dépasser $1$) ; $\dfrac{1}{b-a}$"
            r" est la densité, pas une probabilité."], H_W7),
     choix(U_AB + r" Pour $x$ dans $[a\,;b]$, sa fonction de répartition $F(x)=P(X\leqslant x)$ vaut :",
           r"$\dfrac{x-a}{b-a}$",
           [r"$\dfrac{x}{b-a}$", r"$\dfrac{1}{b-a}$", r"$\dfrac{x-a}{b}$"],
           [r"$F(x)=P(a\leqslant X\leqslant x)=\dfrac{x-a}{b-a}$ : longueur de $[a\,;x]$ sur longueur de"
            r" $[a\,;b]$. On vérifie $F(a)=0$ et $F(b)=1$.",
            r"Le piège : $\dfrac{x}{b-a}$ oublie que l'intervalle part de $a$, et ne vaut pas $0$ en $a$ ;"
            r" $\dfrac{1}{b-a}$ est la densité."], H_W7)],
    specs_choix(0, '(a + b)/2', ['(b − a)/2', 'a + b', 'variance'])
    + specs_choix(1, '(d − c)/(b − a)', ['d − c', 'd/b', '1/(b − a)'])
    + specs_choix(2, '(x − a)/(b − a)', ['x/(b − a)', '1/(b − a)', '(x − a)/b']),
    "Choix : loi uniforme sur [a ; b] : E(X) = (a + b)/2, le milieu ; P(c ⩽ X ⩽ d) = (d − c)/(b − a), rapport"
    " des longueurs ; F(x) = (x − a)/(b − a)", cours=True, delay=30))


def sans_echappement(x):
    """Les chaînes brutes r'…\\'…' gardent la barre oblique devant l'apostrophe : on la retire."""
    if isinstance(x, str):
        return x.replace("\\'", "'")
    if isinstance(x, list):
        return [sans_echappement(v) for v in x]
    if isinstance(x, dict):
        return {k: sans_echappement(v) for k, v in x.items()}
    return x


def ecrire(nom, m):
    m = sans_echappement(m)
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


def chaines(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, list):
        for v in x:
            yield from chaines(v)
    elif isinstance(x, dict):
        for v in x.values():
            yield from chaines(v)


for nom, m in MODELES:
    assert not any('\\n\\n' in v for v in chaines(m)), f'{nom} : saut de ligne littéral'
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
