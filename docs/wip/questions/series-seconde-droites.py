"""Écrit les 14 modèles neufs du chantier series-seconde-droites (2de, « Décrire une droite par un
calcul : les équations de droites ») dans scripts/questions/2-series-droites/.

Phase 0 : docs/wip/series-seconde-droites-progress.md, section « Lot des modèles : phase 0 »
(C1 à C6, M1 à M6, P1, P2) ; contenu : la composition validée,
docs/wip/questions/series-seconde-droites-composition.py (champ `ecrire` de chaque série).

Formes : comme le lot series-seconde-variations (cartes `courseCard` ; vrai/faux `melanger: non` ;
choix simple, bonne proposition en premier ; étapes à ranger, places des specs relevées par
scripts/questions/ranger-attendus.ts). P1, P2 : trois erreurs prévues par case d'écriture (deux
sur l'abscisse du carrefour), vérifiées sur les tirages. Aucune variable `e` (Euler).

Usage : python3 docs/wip/questions/series-seconde-droites.py scripts/questions/2-series-droites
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


def pm(x):
    """Formule mise en couleur, DÉJÀ entre dollars."""
    return PRIM + '{' + x + '}'


def PRIM_T(mots):
    """Mots mis en couleur : \\textcolor toujours entre dollars."""
    return '$' + PRIM + r'{\text{' + mots + '}}$'


# ---------------------------------------------------------------------------------------------
# Briques
# ---------------------------------------------------------------------------------------------


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def obtenu(message):
    """Message tel que le juge le rend (question:specs, « obtenu ») : f(x) → f\\left( x \\right)."""
    return (message.replace('f(x)', r'f\left( x \right)')
            .replace('V(x)', r'V \left( x \right)'))


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = obtenu(message)
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def modele(title, noeud, point, level, variations, specs, description, carte=False, delay=30,
           cours=True, options=None):
    opts = {}
    if cours:
        opts['courseQuestion'] = True
    if carte:
        opts['courseCard'] = True
    if options:
        opts.update(options)
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['2'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if opts:
        m['options'] = opts
    m.update({'shared': {}, 'variations': variations, 'testSpecs': specs})
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps}, 'hint': hint}


def vrai_faux(affirmation, vrai, steps, hint):
    return {'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]}, 'hint': hint}


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def variation(statement, variables, blanks, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs, **extra):
    c = {'expectedAnswer': attendue}
    c.update(extra)
    c['expectedErrors'] = erreurs
    return c


def specs_choix(vi, juste, erreurs):
    out = [spec(juste, vi, '0', 'correct')]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect'))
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


def serie_vf(items, hint):
    """items = [(affirmation, vrai, steps)] → (variations, specs)."""
    variations, specs = [], []
    for k, (aff, vrai, steps) in enumerate(items):
        variations.append(vrai_faux(aff, vrai, steps, hint))
        specs += specs_vf(k, vrai)
    return variations, specs


def serie_choix(items, hint):
    """items = [(enonce, bonne, autres, steps, (juste, erreurs))] → (variations, specs)."""
    variations, specs = [], []
    for k, (enonce, bonne, autres, steps, (juste, erreurs)) in enumerate(items):
        variations.append(choix(enonce, bonne, autres, steps, hint))
        specs += specs_choix(k, juste, erreurs)
    return variations, specs


def sauts(x):
    """Les chaînes brutes r"…" gardent « \\n\\n » littéral : on le change en saut de ligne
    (jamais un « \\n » seul, qui commence \\neq)."""
    if isinstance(x, str):
        return x.replace('\\n\\n', '\n\n')
    if isinstance(x, list):
        return [sauts(y) for y in x]
    if isinstance(x, dict):
        return {k: sauts(v) for k, v in x.items()}
    return x


def tableau(lignes, entete=r'| $x$ | $f(x)$ |'):
    """Tableau de valeurs VERTICAL : une ligne par valeur de x."""
    return entete + '\n|---|---|\n' + ''.join('| $' + a + '$ | $' + b + '$ |\n' for a, b in lignes)


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# Places des étapes à ranger dans l'ordre AFFICHÉ, relevées par
# scripts/questions/ranger-attendus.ts (tirage fixe des specs).
ORDRES = json.loads('{"M4-0":["4","0","1","2","3"],"M4-1":["3","0","1","2"]}')


def ordre(cle, n=4):
    return ORDRES.get(cle, [str(k) for k in range(n)])


N_VD = 'Géométrie > Géométrie repérée > vecteur directeur'
N_EQ = 'Géométrie > Géométrie repérée > équations de droites'
N_COL = 'Géométrie > Vecteurs > colinéarité'
N_INT = 'Géométrie > Géométrie repérée > intersection de deux droites'


def vec(a, b):
    return r'\begin{pmatrix}' + a + r'\\' + b + r'\end{pmatrix}'


# =============================================================================================
# Vecteur directeur et pente · Cours (2-311), Méthodes (2-442)
# =============================================================================================

ajouter('C1-cours-carte-vecteur-directeur-et-pente', modele(
    "Cours : vecteur directeur et pente d'une droite", N_VD, '2-311', 1,
    [carte_v(r"Qu'est-ce qu'un vecteur directeur d'une droite $d$ ? Qu'est-ce que sa pente, et"
             r" quand en a-t-elle une ?",
             [r"Un vecteur $\vec{u}$ **non nul** est un " + PRIM_T('vecteur directeur') + r" de $d$"
              r" s'il est colinéaire à $\overrightarrow{AB}$, pour deux points distincts $A$ et $B$"
              r" de $d$. Tout multiple non nul de $\vec{u}$ dirige aussi $d$.",
              r"Si $d$ n'est pas parallèle à l'axe des ordonnées ($x_A\neq x_B$), sa **pente**"
              r" (ou coefficient directeur) est "
              + p(r"m=\dfrac{y_B-y_A}{x_B-x_A}") + r", la même pour tous points $A\neq B$ de $d$.",
              r"Quand $x$ augmente de $1$, $y$ augmente de $m$ : le vecteur "
              + p(vec('1', 'm')) + r" dirige $d$. Pente positive : $d$ monte ; négative : $d$"
              r" descend ; nulle : $d$ est horizontale.",
              r"Si $d$ est parallèle à l'axe des ordonnées, elle n'a **pas de pente** ; le vecteur"
              r" $" + vec('0', '1') + r"$ la dirige."],
             "Pense à deux points A et B de la droite : quel vecteur et quel quotient en tirer ?")],
    [], 'Carte de cours : vecteur directeur (colinéaire à AB, non nul, ses multiples), pente'
    ' (y_B − y_A)/(x_B − x_A), vecteur (1 ; m), droite verticale sans pente', carte=True))

H_C2 = "Reviens aux définitions : un vecteur directeur est colinéaire à AB ; la pente est « montée sur avancée »."
V_C2, S_C2 = serie_vf([
    (r"Les vecteurs $" + vec('2', '-6') + r"$ et $" + vec('-1', '3') + r"$ dirigent une même"
     r" droite", True,
     [r"$" + vec('2', '-6') + r"=-2\times" + vec('-1', '3') + r"$ : les deux vecteurs sont"
      r" " + PRIM_T('colinéaires') + r", donc s'ils dirigent une droite, ils dirigent la même"
      r" direction.",
      r"Un vecteur directeur n'est pas unique : tous ses multiples non nuls conviennent."]),
    (r"La pente de la droite $(AB)$ est $\dfrac{x_B-x_A}{y_B-y_A}$", False,
     [r"C'est l'inverse : " + p(r"m=\dfrac{y_B-y_A}{x_B-x_A}") + r", la variation de $y$ divisée"
      r" par la variation de $x$."]),
    (r"Une droite parallèle à l'axe des ordonnées a pour pente $0$", False,
     [r"Ses points ont tous la même abscisse : $x_B-x_A=0$, on ne peut pas diviser. Elle"
      r" " + PRIM_T("n'a pas de pente") + r".",
      r"C'est une droite parallèle à l'axe des **abscisses** qui a pour pente $0$."]),
    (r"Une droite de pente $-2$ descend quand on la parcourt de gauche à droite",
     True,
     [r"Quand $x$ augmente de $1$, $y$ augmente de $-2$, c'est-à-dire " + PRIM_T('diminue')
      + r" de $2$ : la droite descend."]),
    (r"Si une droite a pour pente $m$, le vecteur $" + vec('1', 'm') + r"$ est un vecteur"
     r" directeur de cette droite", True,
     [r"En avançant de $1$, on monte de $m$ : le déplacement " + p(vec('1', 'm'))
      + r" reste sur la droite, c'est un vecteur directeur."])],
    H_C2)
ajouter('C2-cours-vrai-faux-vecteur-directeur-et-pente', modele(
    'Cours : vecteur directeur et pente, vrai ou faux', N_VD, '2-311', 1, V_C2, S_C2,
    'Vrai ou faux : vecteurs colinéaires qui dirigent la même droite, pente Δy/Δx (pas Δx/Δy),'
    ' droite verticale sans pente, pente négative qui descend, vecteur (1 ; m)'))

H_M1 = "Demande-toi ce que tu connais de la droite : deux points, un dessin, une équation ?"
V_M1, S_M1 = serie_choix([
    (r"On connaît deux points $A$ et $B$ de la droite $d$, avec $x_A\neq x_B$. Pour trouver sa"
     r" pente, on calcule :",
     r"$\dfrac{y_B-y_A}{x_B-x_A}$",
     [r"$\dfrac{x_B-x_A}{y_B-y_A}$", r"$\dfrac{y_B}{x_B}$", r"$(y_B-y_A)\times(x_B-x_A)$"],
     [r"La pente est la variation de $y$ divisée par la variation de $x$ : "
      + p(r"\dfrac{y_B-y_A}{x_B-x_A}") + r".",
      r"Le quotient renversé donne l'inverse de la pente ; $\dfrac{y_B}{x_B}$ ne vaut que pour"
      r" une droite qui passe par l'origine."],
     ('Δy/Δx', ['Δx/Δy', 'y_B/x_B', 'produit'])),
    (r"La droite $d$ est tracée dans un repère. Pour lire sa pente, on part d'un point de la"
     r" droite et on :",
     r"avance de $1$ vers la droite, puis compte de combien il faut monter (ou descendre) pour"
     r" la retrouver",
     [r"monte de $1$, puis compte de combien il faut avancer vers la droite",
      r"lit l'ordonnée du point où la droite coupe l'axe des ordonnées",
      r"lit l'abscisse du point où la droite coupe l'axe des abscisses"],
     [r"La pente est la montée pour une " + PRIM_T('avancée de 1') + r" ; si la droite descend,"
      r" la pente est négative.",
      r"Monter de $1$ donne l'inverse de la pente ; le point sur l'axe des ordonnées donne"
      r" l'ordonnée à l'origine $p$, pas la pente."],
     ('avancer de 1, compter la montée', ['monter de 1', 'ordonnée à l\'origine', 'axe des abscisses'])),
    (r"La droite $d$ a pour équation $y=-3x+5$. Un vecteur directeur de $d$ est :",
     r"$" + vec('1', '-3') + r"$",
     [r"$" + vec('-3', '1') + r"$", r"$" + vec('1', '5') + r"$", r"$" + vec('-3', '5') + r"$"],
     [r"La pente est $m=-3$ : en avançant de $1$, on descend de $3$, donc "
      + p(vec('1', '-3')) + r" dirige $d$.",
      r"$" + vec('-3', '1') + r"$ échange les coordonnées ; $5$ est l'ordonnée à l'origine, il ne"
      r" dit rien de la direction."],
     ('(1 ; m)', ['coordonnées échangées', '(1 ; p)', '(m ; p)'])),
    (r"La droite $d$ a pour équation $2x+5y-1=0$. Un vecteur directeur de $d$ et sa pente sont :",
     r"$" + vec('-5', '2') + r"$ et $m=-\dfrac{2}{5}$",
     [r"$" + vec('2', '5') + r"$ et $m=\dfrac{5}{2}$",
      r"$" + vec('-5', '2') + r"$ et $m=2$",
      r"$" + vec('5', '2') + r"$ et $m=\dfrac{2}{5}$"],
     [r"Pour $ax+by+c=0$, le vecteur " + p(vec('-b', 'a')) + r" dirige la droite : ici"
      r" $" + vec('-5', '2') + r"$. Comme $b\neq 0$, la pente est "
      + p(r"m=\dfrac{2}{-5}=-\dfrac{2}{5}") + r".",
      r"$" + vec('2', '5') + r"$ reprend $(a\,;b)$ tel quel : ce n'est pas un vecteur directeur."
      r" La pente n'est pas le coefficient de $x$ tant que $y$ n'est pas isolé."],
     ('(−b ; a), −a/b', ['(a ; b)', 'm = a', 'signe oublié'])),
    (r"La droite $d$ a pour équation $x=4$. Sa pente et un vecteur directeur :",
     r"$d$ n'a pas de pente ; $" + vec('0', '1') + r"$ la dirige",
     [r"$d$ a pour pente $0$ ; $" + vec('1', '0') + r"$ la dirige",
      r"$d$ a pour pente $4$ ; $" + vec('1', '4') + r"$ la dirige",
      r"$d$ n'a pas de pente ; $" + vec('1', '0') + r"$ la dirige"],
     [r"$x=4$ : tous les points ont l'abscisse $4$, la droite est " + PRIM_T('verticale')
      + r". Elle n'a pas de pente, et $" + vec('0', '1') + r"$ la dirige.",
      r"C'est $y=4$ qui serait horizontale, de pente $0$, dirigée par $" + vec('1', '0') + r"$."],
     ('pas de pente, (0 ; 1)', ['pente 0', 'pente 4', '(1 ; 0)']))],
    H_M1)
ajouter('M1-methode-pente-ou-vecteur-directeur', modele(
    'Méthode : trouver la pente ou un vecteur directeur', N_VD, '2-442', 2, V_M1, S_M1,
    'Choisir la démarche, sans calculer : deux points (Δy/Δx), droite tracée (avancer de 1),'
    ' y = mx + p (1 ; m), ax + by + c = 0 (−b ; a) et −a/b, x = c sans pente (pièges : Δx/Δy,'
    ' (a ; b), p pris pour la pente)', delay=45))

# =============================================================================================
# Équation réduite, équation cartésienne · Cours (2-312, 2-439), Méthodes (2-316)
# =============================================================================================

ajouter('C3-cours-carte-equations-d-une-droite', modele(
    "Cours : équations d'une droite", N_EQ, '2-312', 1,
    [carte_v(r"Quelles équations peut avoir une droite du plan ? Que veut dire « $M$ est sur la"
             r" droite $d$ » ?",
             [r"Toute droite a une **équation cartésienne** " + p(r"ax+by+c=0")
              + r", avec $(a\,;b)\neq(0\,;0)$ ; le vecteur $" + vec('-b', 'a') + r"$ la dirige.",
              r"Elle n'est pas unique : en multipliant tout par un réel non nul, on obtient une"
              r" autre équation de la même droite.",
              r"Une droite **non parallèle** à l'axe des ordonnées a une seule **équation réduite** "
              + p(r"y=mx+p") + r" : $m$ est sa pente, $p$ son ordonnée à l'origine (elle passe"
              r" par $(0\,;p)$).",
              r"Une droite **parallèle** à l'axe des ordonnées a une équation " + p(r"x=c") + r".",
              r"$M(x\,;y)$ est sur $d$ si et seulement si ses coordonnées " + PRIM_T('vérifient')
              + r" l'équation."],
             "Pense aux deux formes, ax + by + c = 0 et y = mx + p : laquelle existe toujours ?")],
    [], 'Carte de cours : équation cartésienne ax + by + c = 0 (non unique, vecteur (−b ; a)),'
    ' équation réduite y = mx + p (unique), x = c, point sur une droite', carte=True))

H_C4 = "Remplace, compare, multiplie : une équation de droite se manipule comme une égalité."
V_C4, S_C4 = serie_vf([
    (r"$2x-y+3=0$ et $-4x+2y-6=0$ sont deux équations de la même droite.", True,
     [r"$-4x+2y-6=-2\times(2x-y+3)$ : les deux équations sont " + PRIM_T('équivalentes')
      + r", elles décrivent la même droite."]),
    (r"Une droite a une seule équation cartésienne.", False,
     [r"En multipliant une équation cartésienne par un réel non nul, on en obtient une autre :"
      r" une droite en a une " + PRIM_T('infinité') + r".",
      r"C'est l'équation **réduite** qui est unique."]),
    (r"La droite d'équation $x=3$ a une équation réduite de la forme $y=mx+p$.", False,
     [r"$x=3$ est " + PRIM_T("parallèle à l'axe des ordonnées") + r" : elle n'a pas de pente,"
      r" son équation réduite est $x=3$ elle-même."]),
    (r"La droite d'équation $y=-2x+5$ coupe l'axe des ordonnées au point $(0\,;5)$.", True,
     [r"Pour $x=0$ : $y=-2\times 0+5=" + pm('5') + r"$. C'est l'ordonnée à l'origine $p$."]),
    (r"Le point $A(1\,;4)$ est sur la droite d'équation $y=3x+1$, car $3\times 1+1=4$.", True,
     [r"On remplace $x$ par $1$ : $y=3\times 1+1=4=y_A$. Les coordonnées de $A$ "
      + PRIM_T("vérifient") + r" l'équation."])],
    H_C4)
ajouter('C4-cours-vrai-faux-equations-d-une-droite', modele(
    "Cours : équations d'une droite, vrai ou faux", N_EQ, '2-439', 1, V_C4, S_C4,
    'Vrai ou faux : équations cartésiennes proportionnelles, infinité de cartésiennes, x = c sans'
    ' réduite y = mx + p, ordonnée à l\'origine, point qui vérifie l\'équation'))

H_M2 = "Une équation de droite est une égalité entre x et y : que faire de chaque côté ?"
V_M2, S_M2 = serie_choix([
    (r"Pour savoir si le point $M(2\,;-1)$ est sur la droite $d$ d'équation $3x+y-5=0$, on :",
     r"remplace $x$ par $2$ et $y$ par $-1$, et regarde si l'égalité est vraie",
     [r"remplace $x$ par $-1$ et $y$ par $2$, et regarde si l'égalité est vraie",
      r"trace la droite et regarde si $M$ semble dessus",
      r"compare $2$ et $-1$ aux coefficients $3$ et $1$"],
     [r"$M\in d$ si et seulement si ses coordonnées " + PRIM_T("vérifient l'équation") + r" :"
      r" $3\times 2+(-1)-5=0$, donc $M$ est sur $d$.",
      r"L'abscisse remplace $x$, l'ordonnée remplace $y$ ; un dessin ne donne qu'une conjecture."],
     ('remplacer', ['x et y échangés', 'dessin', 'coefficients'])),
    (r"Pour tracer la droite d'équation $y=2x-3$, on place le point $(0\,;-3)$, puis on :",
     r"avance de $1$ et monte de $2$ pour placer un second point",
     [r"avance de $2$ et monte de $1$ pour placer un second point",
      r"avance de $1$ et descend de $3$ pour placer un second point",
      r"place le point $(2\,;-3)$"],
     [r"$p=-3$ donne le point $(0\,;-3)$ ; la pente " + PRIM_T('m = 2') + r" : on avance de $1$,"
      r" on monte de $2$, et on arrive en $(1\,;-1)$.",
      r"Avancer de $2$ et monter de $1$ donne la pente $\dfrac{1}{2}$ ; $-3$ n'est pas la"
      r" pente."],
     ('avancer de 1, monter de m', ['avancer de m', 'pente = p', 'point (m ; p)'])),
    (r"Pour tracer la droite d'équation $2x+3y-6=0$, on peut :",
     r"chercher deux points en choisissant $x$ (par exemple $x=0$, puis $x=3$) et en calculant $y$",
     [r"placer le point $(2\,;3)$, puis le relier à l'origine",
      r"placer le point $(0\,;-6)$, puis avancer de $1$ et monter de $2$",
      r"utiliser la pente $2$ et l'ordonnée à l'origine $3$"],
     [r"Avec $x=0$ : $3y=6$, $y=2$ ; avec $x=3$ : $3y=0$, $y=0$. On trace la droite par $(0\,;2)$"
      r" et $(3\,;0)$. On peut aussi " + PRIM_T('isoler y') + r" : $y=-\dfrac{2}{3}x+2$.",
      r"Les coefficients $2$ et $3$ ne sont ni un point, ni la pente, ni l'ordonnée à l'origine,"
      r" tant que $y$ n'est pas isolé."],
     ('deux points calculés', ['point (a ; b)', '(0 ; c)', 'a et b lus'])),
    (r"Pour passer de l'équation $4x-2y+6=0$ à l'équation réduite, on :",
     r"isole $y$ : $-2y=-4x-6$, puis on divise par $-2$",
     [r"isole $y$ : $-2y=-4x-6$, puis on écrit $y=-4x-6$",
      r"isole $x$ : $4x=2y-6$, puis on divise par $4$",
      r"lit $m=4$ et $p=6$"],
     [r"Réduite : $y=\ldots$ ; on fait passer le reste de l'autre côté, puis on "
      + PRIM_T('divise par le coefficient de y') + r" : $y=2x+3$.",
      r"Oublier la division laisse $-2y$ ; isoler $x$ ne donne pas la forme $y=mx+p$."],
     ('isoler y et diviser', ['sans diviser', 'isoler x', 'lire 4 et 6'])),
    (r"Pour passer de l'équation réduite $y=\dfrac{1}{3}x-2$ à une équation cartésienne, on :",
     r"tout passe d'un même côté : $\dfrac{1}{3}x-y-2=0$, ou $x-3y-6=0$ en multipliant par $3$",
     [r"écrit $\dfrac{1}{3}x-2=0$",
      r"écrit $x-3y-2=0$",
      r"écrit $y-\dfrac{1}{3}x-2=0$"],
     [r"On garde l'égalité en faisant passer $y$ de l'autre côté : "
      + p(r"\dfrac{1}{3}x-y-2=0") + r" ; multiplier tous les termes par $3$ donne $x-3y-6=0$.",
      r"Il faut multiplier **tous** les termes ; et un terme qui change de côté change de"
      r" signe."],
     ('tout d\'un côté', ['y oublié', 'un terme non multiplié', 'signe']))],
    H_M2)
ajouter('M2-methode-que-faire-avec-une-equation-de-droite', modele(
    'Méthode : que faire avec une équation de droite ?', N_EQ, '2-316', 2, V_M2, S_M2,
    'Choisir la démarche, sans calculer : point sur une droite (remplacer), tracer y = mx + p,'
    ' tracer ax + by + c = 0, cartésienne → réduite, réduite → cartésienne (pièges : x et y'
    ' échangés, oubli de diviser par b, signe)', delay=45))

# =============================================================================================
# Déterminer une équation de droite · Méthodes (2-314), Problèmes (2-314)
# =============================================================================================

H_M3 = "Regarde ce que l'énoncé donne : deux points, un point et une direction, une droite parallèle ?"
V_M3, S_M3 = serie_choix([
    (r"On veut une équation de la droite passant par $A(1\,;3)$ et $B(4\,;9)$. On commence par :",
     r"calculer la pente $m=\dfrac{9-3}{4-1}$, puis trouver $p$ avec les coordonnées de $A$",
     [r"écrire $y=mx+3$, car la droite passe par $A$ d'ordonnée $3$",
      r"calculer la pente $m=\dfrac{4-1}{9-3}$, puis trouver $p$",
      r"écrire $y=3x+9$ avec les ordonnées de $A$ et $B$"],
     [r"Deux points d'abscisses différentes : la pente " + p(r"m=\dfrac{6}{3}=2")
      + r", puis $3=2\times 1+p$ donne $p=1$.",
      r"$p$ est l'ordonnée du point d'abscisse $0$, pas celle de $A$. On peut aussi écrire"
      r" $\det(\overrightarrow{AM},\overrightarrow{AB})=0$."],
     ('pente puis p', ['p = y_A', 'Δx/Δy', 'ordonnées recopiées'])),
    (r"On veut une équation de la droite $d$ passant par $A(2\,;-1)$, de vecteur directeur"
     r" $\vec{u}" + vec('3', '1') + r"$. On écrit, pour $M(x\,;y)$ :",
     r"$\det(\overrightarrow{AM},\vec{u})=0$, soit $(x-2)\times 1-(y+1)\times 3=0$",
     [r"$3x+y+c=0$, puis on trouve $c$ avec $A$",
      r"$\det(\overrightarrow{OM},\vec{u})=0$",
      r"$y=3x+1$"],
     [r"$M\in d$ si et seulement si $\overrightarrow{AM}$ et $\vec{u}$ sont "
      + PRIM_T('colinéaires') + r", c'est-à-dire $\det(\overrightarrow{AM},\vec{u})=0$.",
      r"Avec $\vec{u}" + vec('3', '1') + r"$, l'équation est de la forme $x-3y+c=0$ (vecteur"
      r" $" + vec('-b', 'a') + r"$), pas $3x+y+c=0$ ; $\overrightarrow{OM}$ oublie le point $A$."],
     ('det(AM, u) = 0', ['(a ; b) = u', 'OM au lieu de AM', 'coordonnées de u'])),
    (r"On veut l'équation réduite de la droite de pente $-2$ passant par $A(3\,;5)$. On écrit"
     r" $y=-2x+p$, puis :",
     r"on remplace par les coordonnées de $A$ : $5=-2\times 3+p$, d'où $p$",
     [r"on prend $p=5$, l'ordonnée de $A$",
      r"on prend $p=3$, l'abscisse de $A$",
      r"on remplace : $3=-2\times 5+p$, d'où $p$"],
     [r"$A$ est sur la droite : ses coordonnées " + PRIM_T("vérifient l'équation") + r", donc"
      r" $5=-6+p$ et $p=11$.",
      r"$p$ est l'ordonnée du point d'abscisse $0$ ; ici $A$ a pour abscisse $3$. Attention à"
      r" ne pas échanger $x$ et $y$."],
     ('remplacer avec A', ['p = y_A', 'p = x_A', 'x et y échangés'])),
    (r"On veut l'équation réduite de la droite $d$ passant par $A(1\,;4)$ et parallèle à la"
     r" droite $d'$ d'équation $y=3x-7$. On sait déjà que :",
     r"$d$ a la même pente que $d'$, $3$ ; il reste à trouver $p$ avec $A$",
     [r"$d$ a la même ordonnée à l'origine que $d'$, $-7$",
      r"$d$ a pour équation $y=3x-7$",
      r"$d$ a pour pente $-\dfrac{1}{3}$"],
     [r"Deux droites non verticales sont parallèles si et seulement si elles ont la "
      + PRIM_T('même pente') + r" : $y=3x+p$, puis $4=3+p$, $p=1$.",
      r"Même ordonnée à l'origine et même pente donneraient la même droite ; $-\dfrac{1}{3}$"
      r" n'a rien à voir avec le parallélisme."],
     ('même pente', ['même p', 'même droite', 'inverse opposé'])),
    (r"On veut une équation de la droite passant par $A(2\,;1)$ et $B(2\,;7)$. On remarque"
     r" que :",
     r"$x_A=x_B$ : la droite est parallèle à l'axe des ordonnées, d'équation $x=2$",
     [r"$x_A=x_B$ : la pente est $0$, l'équation est $y=2$",
      r"la pente est $\dfrac{7-1}{2-2}=6$",
      r"la droite a pour équation $y=2x+1$"],
     [r"Tous les points ont la même abscisse $2$ : c'est la droite " + p('x=2') + r", sans"
      r" pente.",
      r"On ne peut pas diviser par $x_B-x_A=0$ ; $y=2$ serait horizontale."],
     ('x = 2', ['y = 2', 'division par 0', 'y = mx + p forcé']))],
    H_M3)
ajouter('M3-methode-demarche-equation-de-droite', modele(
    'Méthode : quelle démarche pour une équation de droite ?', N_EQ, '2-314', 2, V_M3, S_M3,
    'Choisir la démarche, sans calculer : deux points (pente puis p), point et vecteur directeur'
    ' (det(AM, u) = 0), point et pente (remplacer), parallèle (même pente), même abscisse (x = c)'
    ' (pièges : p = y_A, Δx/Δy, vecteur pris pour (a ; b))', delay=45))

H_M4 = "Commence par ce qu'on calcule avec les deux points, et finis par la conclusion."
V_M4 = [
    ranger(r"On cherche l'équation réduite de la droite $(AB)$, avec $A(1\,;2)$ et $B(3\,;8)$."
           r" Remets les étapes dans l'ordre.",
           [r"$x_A\neq x_B$, donc $(AB)$ a une équation de la forme $y=mx+p$.",
            r"Pente : $m=\dfrac{8-2}{3-1}=3$.",
            r"$A$ est sur la droite : $2=3\times 1+p$, donc $p=-1$.",
            r"Vérification avec $B$ : $3\times 3-1=8$.",
            r"Conclusion : $(AB)$ a pour équation $y=3x-1$."],
           [r"On justifie la forme $y=mx+p$, puis on calcule la " + PRIM_T('pente') + r", puis"
            r" $p$ avec un des points.",
            r"La vérification avec l'autre point vient avant de conclure."],
           H_M4),
    ranger(r"On cherche une équation cartésienne de la droite $(AB)$, avec $A(1\,;2)$ et"
           r" $B(3\,;8)$, à l'aide du déterminant. Remets les étapes dans l'ordre.",
           [r"Soit $M(x\,;y)$ : $\overrightarrow{AM}" + vec('x-1', 'y-2') + r"$ et"
            r" $\overrightarrow{AB}" + vec('2', '6') + r"$.",
            r"$M\in(AB)$ si et seulement si $\overrightarrow{AM}$ et $\overrightarrow{AB}$ sont"
            r" colinéaires.",
            r"Cela s'écrit $\det(\overrightarrow{AM},\overrightarrow{AB})=0$, soit"
            r" $(x-1)\times 6-(y-2)\times 2=0$.",
            r"En développant : $6x-2y-2=0$, une équation cartésienne de $(AB)$."],
           [r"Les coordonnées des vecteurs d'abord, puis la " + PRIM_T('colinéarité') + r","
            r" traduite par le déterminant, et enfin le développement."],
           H_M4),
]
S_M4 = specs_ranger(0, ordre('M4-0', 5)) + specs_ranger(1, ordre('M4-1'))
ajouter('M4-methode-equation-par-deux-points-ranger-les-etapes', modele(
    'Méthode : équation de droite par deux points, les étapes', N_EQ, '2-314', 2, V_M4, S_M4,
    'Ranger : forme y = mx + p, pente, p avec A, vérification avec B, conclusion ; puis'
    ' coordonnées de AM et AB, colinéarité, déterminant nul, développement', delay=60))

# --- P1 : une droite dans une situation (2-314) ----------------------------------------------

M_P1_SIG = (r"La température baisse quand l'altitude augmente : la pente est négative.")
M_P1_DH = (r"La température change de $\Delta T$ en $2$ km : divise par la variation d'altitude"
           r" pour l'avoir par kilomètre.")
M_P1_INV = (r"Tu as divisé la variation d'altitude par la variation de température : la pente est"
            r" $\dfrac{\Delta T}{\Delta h}$.")
M_P1_PYA = (r"$p$ est la température à l'altitude $0$, pas à $1$ km : remplace $h$ et $T$ par un"
            r" relevé pour trouver $p$.")
M_P1_PSIG = (r"Vérifie avec le relevé à $1$ km : $T=m\times 1+p$ ; attention au signe de $m$.")
M_P1_PYB = (r"C'est la température relevée à $3$ km ; $p$ est la température à l'altitude $0$.")

M_P1B_INV = (r"Tu as divisé la variation de $x$ par celle de $y$ : la pente est"
             r" $\dfrac{y_B-y_A}{x_B-x_A}$.")
M_P1B_P = (r"Tu as calculé $m\times x$ sans ordonnée à l'origine : la route ne passe pas par"
           r" l'origine du repère.")
M_P1B_DY = (r"La route monte de $\Delta y$ quand on avance de $2$, pas de $1$ : divise par $2$"
            r" pour avoir la pente.")

M_P1C_PROP = (r"Le prix n'est pas proportionnel à la distance : il y a une prise en charge, payée"
              r" une seule fois.")
M_P1C_PEC = (r"Tu as oublié la prise en charge, comprise dans chaque course.")
M_P1C_INV = (r"Le prix au kilomètre est la variation de prix divisée par la variation de"
             r" distance, pas l'inverse.")

V_P1 = [
    variation(r"Lors d'une randonnée en montagne, on relève la température : à $1$ km d'altitude,"
              r" il fait ${{t1}}$ °C ; à $3$ km, il fait ${{eval:t1-2*d}}$ °C. On admet que la"
              r" température $T$ (en °C) en fonction de l'altitude $h$ (en km) se représente par"
              r" une droite.\n\nComplète son équation réduite.\n\n$T=?\,h+?$",
              [var('t1', '10..20'), var('d', '5..8')],
              [case('{{eval:-d}}', [
                  erreur('{{d}}', M_P1_SIG, 'Signe de la pente'),
                  erreur('{{eval:-2*d}}', M_P1_DH, 'Variation sur 2 km'),
                  erreur('{{eval:-1/d}}', M_P1_INV, 'Pente renversée')]),
               case('{{eval:t1+d}}', [
                  erreur('{{t1}}', M_P1_PYA, 'Relevé à 1 km'),
                  erreur('{{eval:t1-d}}', M_P1_PSIG, 'Signe de m'),
                  erreur('{{eval:t1-2*d}}', M_P1_PYB, 'Relevé à 3 km')])],
              [r"Pente : $m=\dfrac{ {{eval:t1-2*d}}-{{t1}} }{3-1}=\dfrac{ {{eval:-2*d}} }{2}="
               + pm('{{eval:-d}}') + r"$ : la température baisse de ${{d}}$ °C par kilomètre.",
               r"Avec le relevé à $1$ km : ${{t1}}={{eval:-d}}\times 1+p$, donc "
               + p('p={{eval:t1+d}}') + r" (température au niveau $0$).",
               r"$T={{eval:-d}}h+{{eval:t1+d}}$."],
              r"Les deux relevés sont deux points $(h\,;T)$ de la droite : commence par la pente."),
    variation(r"Sur une carte munie d'un repère (unité : $1$ km), un bateau passe en"
              r" $A({{xa}}\,;{{ya}})$, puis en $B({{eval:xa+2}}\,;{{eval:ya+2*m}})$, et garde son"
              r" cap : sa route est la droite $(AB)$. Un phare est sur la droite d'équation"
              r" $x={{xc}}$.\n\nComplète l'ordonnée du point où la route du bateau coupe cette"
              r" droite.\n\n$y=?$",
              [var('xa', '-4..0'), var('ya', '-3..3'), var('m', '2..3;±'), var('xc', '2..4')],
              [case('{{eval:ya+m*(xc-xa)}}', [
                  erreur('{{eval:ya+(xc-xa)/m}}', M_P1B_INV, 'Pente renversée'),
                  erreur('{{eval:m*xc}}', M_P1B_P, 'Ordonnée à l\'origine oubliée'),
                  erreur('{{eval:ya+2*m*(xc-xa)}}', M_P1B_DY, 'Montée pour une avancée de 2')],
                  acceptDecimal=True)],
              [r"Pente de $(AB)$ : $m=\dfrac{ {{eval:2*m}} }{2}=" + pm('{{m}}') + r"$.",
               r"Avec $A$ : ${{ya}}={{m}}\times({{xa}})+p$, donc $p={{eval:ya-m*xa}}$ ; la route a"
               r" pour équation $y={{m}}x{{eval:ya-m*xa;+}}$.",
               r"Pour $x={{xc}}$ : $y={{m}}\times {{xc}}{{eval:ya-m*xa;+}}="
               + pm('{{eval:ya+m*(xc-xa)}}') + r"$."],
              r"Trouve d'abord l'équation réduite de la route, puis remplace $x$.",
              ['ya != m*xa', 'm*ya+(xc-xa) != m*m*xc']),
    variation(r"Un taxi facture une prise en charge fixe, puis un prix par kilomètre. Une course de"
              r" ${{x1}}$ km coûte ${{eval:a*x1+b}}$ €, une course de ${{eval:x1+dx}}$ km coûte"
              r" ${{eval:a*(x1+dx)+b}}$ €. Le point (distance ; prix) décrit une droite.\n\n"
              r"Complète le prix d'une course de ${{eval:4*x1}}$ km.\n\n$?$ €",
              [var('a', '2|3'), var('b', '3..6'), var('x1', '4|5'), var('dx', '3..8')],
              [case('{{eval:4*a*x1+b}}', [
                  erreur('{{eval:4*(a*x1+b)}}', M_P1C_PROP, 'Proportionnalité'),
                  erreur('{{eval:4*a*x1}}', M_P1C_PEC, 'Prise en charge oubliée'),
                  erreur('{{eval:4*x1/a+b}}', M_P1C_INV, 'Prix au km renversé')],
                  acceptDecimal=True)],
              [r"Prix au kilomètre (pente) : $\dfrac{ {{eval:a*(x1+dx)+b}}-{{eval:a*x1+b}} }{ {{dx}} }"
               r"=" + pm('{{a}}') + r"$ €.",
               r"Prise en charge : ${{eval:a*x1+b}}={{a}}\times {{x1}}+p$, donc " + p('p={{b}}')
               + r" €.",
               r"Prix d'une course de ${{eval:4*x1}}$ km : ${{a}}\times {{eval:4*x1}}+{{b}}="
               + pm('{{eval:4*a*x1+b}}') + r"$ €."],
              r"Les deux courses sont deux points de la droite : trouve sa pente, puis la prise en"
              r" charge."),
]
S_P1 = [
    spec('Bonne réponse', 0, ['-6', '16'], 'correct', {'t1': 10, 'd': 6}),
    spec('Erreur : signe de la pente', 0, ['6', '16'], 'incorrect', {'t1': 10, 'd': 6}, M_P1_SIG),
    spec('Erreur : variation sur 2 km', 0, ['-12', '16'], 'incorrect', {'t1': 10, 'd': 6}, M_P1_DH),
    spec('Erreur : pente renversée', 0, ['-1/6', '16'], 'incorrect', {'t1': 10, 'd': 6}, M_P1_INV),
    spec('Erreur : p = relevé à 1 km', 0, ['-6', '10'], 'incorrect', {'t1': 10, 'd': 6}, M_P1_PYA),
    spec('Erreur : signe de m dans p', 0, ['-6', '4'], 'incorrect', {'t1': 10, 'd': 6}, M_P1_PSIG),
    spec('Erreur : relevé à 3 km', 0, ['-6', '-2'], 'incorrect', {'t1': 10, 'd': 6}, M_P1_PYB),
    spec('Bonne réponse', 1, '11', 'correct', {'xa': -2, 'ya': 1, 'm': 2, 'xc': 3}),
    spec('Erreur : pente renversée', 1, '3.5', 'incorrect', {'xa': -2, 'ya': 1, 'm': 2, 'xc': 3},
         M_P1B_INV),
    spec('Erreur : p oublié', 1, '6', 'incorrect', {'xa': -2, 'ya': 1, 'm': 2, 'xc': 3}, M_P1B_P),
    spec('Erreur : montée pour 2', 1, '21', 'incorrect', {'xa': -2, 'ya': 1, 'm': 2, 'xc': 3},
         M_P1B_DY),
    spec('Bonne réponse', 2, '44', 'correct', {'a': 2, 'b': 4, 'x1': 5, 'dx': 3}),
    spec('Erreur : proportionnalité', 2, '56', 'incorrect', {'a': 2, 'b': 4, 'x1': 5, 'dx': 3},
         M_P1C_PROP),
    spec('Erreur : prise en charge oubliée', 2, '40', 'incorrect',
         {'a': 2, 'b': 4, 'x1': 5, 'dx': 3}, M_P1C_PEC),
    spec('Erreur : prix au km renversé', 2, '14', 'incorrect', {'a': 2, 'b': 4, 'x1': 5, 'dx': 3},
         M_P1C_INV),
]
ajouter('P1-probleme-une-droite-dans-une-situation', modele(
    'Problème : une droite dans une situation', N_EQ, '2-314', 2, V_P1, S_P1,
    'Température et altitude (pente et ordonnée à l\'origine par deux relevés), route d\'un bateau'
    ' par deux positions (ordonnée en x = c), taxi (prix d\'une course par deux courses) ;'
    ' pièges : signe de la pente, pente renversée, p = ordonnée d\'un relevé, proportionnalité',
    cours=False, delay=120))

# =============================================================================================
# Points alignés · Méthodes (2-317)
# =============================================================================================

H_M5 = "Trois points sont alignés quand deux vecteurs qui partent du même point sont colinéaires."
V_M5, S_M5 = serie_choix([
    (r"On connaît les coordonnées de $A$, $B$ et $C$. Pour savoir s'ils sont alignés, on"
     r" calcule :",
     r"$\det(\overrightarrow{AB},\overrightarrow{AC})$, et on regarde s'il est nul",
     [r"le « déterminant » des coordonnées de $A$ et de $B$",
      r"les distances $AB$ et $AC$, et on regarde si elles sont égales",
      r"$\det(\overrightarrow{AB},\overrightarrow{AC})$, et on regarde s'il vaut $1$"],
     [r"$A$, $B$, $C$ sont alignés si et seulement si $\overrightarrow{AB}$ et"
      r" $\overrightarrow{AC}$ sont " + PRIM_T('colinéaires') + r", c'est-à-dire de"
      r" déterminant nul.",
      r"Le déterminant se calcule sur des vecteurs, pas sur des points ; deux distances égales"
      r" ne disent rien de l'alignement."],
     ('det(AB, AC) = 0', ['det des points', 'distances', 'det = 1'])),
    (r"On connaît une équation de la droite $(AB)$. Pour savoir si $C$ est aligné avec $A$ et"
     r" $B$, on :",
     r"regarde si les coordonnées de $C$ vérifient l'équation de $(AB)$",
     [r"regarde si $C$ a la même ordonnée que $A$",
      r"regarde si les coordonnées de $C$ vérifient l'équation, en échangeant $x$ et $y$",
      r"regarde si $x_C$ est entre $x_A$ et $x_B$"],
     [r"$C$ est aligné avec $A$ et $B$ si et seulement si $C\in(AB)$ : ses coordonnées "
      + PRIM_T("vérifient l'équation") + r".",
      r"$C$ peut être aligné sans être entre $A$ et $B$ (sur la droite, au-delà de $B$)."],
     ('C vérifie l\'équation', ['même ordonnée', 'x et y échangés', 'entre A et B'])),
    (r"Les droites $(AB)$ et $(AC)$ ne sont pas parallèles à l'axe des ordonnées. Pour savoir si"
     r" $A$, $B$, $C$ sont alignés, on peut comparer :",
     r"les pentes de $(AB)$ et de $(AC)$ : égales, les points sont alignés",
     [r"les pentes de $(AB)$ et de $(BC)$ : différentes, les points sont alignés",
      r"les ordonnées à l'origine de $(AB)$ et de $(AC)$ seulement",
      r"les longueurs $AB$ et $AC$"],
     [r"$(AB)$ et $(AC)$ ont le point $A$ en commun : si elles ont la " + PRIM_T('même pente')
      + r", elles sont parallèles avec un point commun, donc confondues.",
      r"Des pentes différentes donnent des droites sécantes : pas d'alignement."],
     ('même pente', ['pentes différentes', 'ordonnées à l\'origine', 'longueurs'])),
    (r"On trouve $\det(\overrightarrow{AB},\overrightarrow{AC})=-3$. On conclut que :",
     r"$A$, $B$ et $C$ ne sont pas alignés",
     [r"$A$, $B$ et $C$ sont alignés, car le déterminant est négatif",
      r"$A$, $B$ et $C$ sont alignés, car $-3$ est un entier",
      r"on ne peut pas conclure sans un dessin"],
     [r"Le déterminant n'est " + PRIM_T('pas nul') + r" : $\overrightarrow{AB}$ et"
      r" $\overrightarrow{AC}$ ne sont pas colinéaires, les points ne sont pas alignés.",
      r"Seul un déterminant nul donne l'alignement, quel que soit le signe."],
     ('non alignés', ['négatif = alignés', 'entier', 'dessin nécessaire'])),
    (r"Sur une figure, les points $A$, $B$ et $C$ semblent alignés. On peut dire que :",
     r"c'est une conjecture : il faut le démontrer par le calcul",
     [r"ils sont alignés, puisque la figure le montre",
      r"ils sont alignés si la figure est faite à la règle",
      r"ils ne sont pas alignés, sinon l'énoncé le dirait"],
     [r"Un dessin peut tromper : un déterminant de $0{,}01$ ne se voit pas. On "
      + PRIM_T('démontre') + r" avec $\det(\overrightarrow{AB},\overrightarrow{AC})=0$ ou une"
      r" équation de droite."],
     ('conjecture', ['figure = preuve', 'figure à la règle', 'énoncé']))],
    H_M5)
ajouter('M5-methode-trois-points-alignes', modele(
    'Méthode : trois points alignés, comment le savoir ?', N_COL, '2-317', 2, V_M5, S_M5,
    'Choisir la démarche, sans calculer : det(AB, AC) = 0, C vérifie l\'équation de (AB), pentes'
    ' de (AB) et (AC), déterminant non nul, figure = conjecture (pièges : déterminant des points,'
    ' pentes de deux droites sans point commun, « presque aligné »)', delay=45))

# =============================================================================================
# Droites parallèles ou sécantes · Cours (2-318), Méthodes (2-319), Problèmes (2-319)
# =============================================================================================

ajouter('C5-cours-carte-positions-relatives-de-deux-droites', modele(
    'Cours : positions relatives de deux droites', N_INT, '2-318', 1,
    [carte_v(r"Quand deux droites $d$ et $d'$ sont-elles parallèles ? Et sinon, comment trouver"
             r" leur point d'intersection ?",
             [r"$d$ et $d'$ sont **parallèles** si et seulement si leurs vecteurs directeurs sont "
              + PRIM_T('colinéaires') + r" (déterminant nul).",
              r"Si elles ne sont pas parallèles à l'axe des ordonnées : parallèles si et seulement"
              r" si elles ont la " + PRIM_T('même pente') + r". **Confondues** : parallèles avec un"
              r" point commun (même équation réduite).",
              r"Sinon, elles sont **sécantes** en un seul point $I$, dont les coordonnées vérifient"
              r" les deux équations.",
              r"Pour $y=mx+p$ et $y=m'x+p'$ : on résout " + p(r"mx+p=m'x+p'") + r", ce qui donne"
              r" $x_I$, puis on calcule $y_I$ avec l'une des équations."],
             "Pense aux vecteurs directeurs, ou aux pentes : que doit-il se passer pour que les droites ne se coupent pas ?")],
    [], 'Carte de cours : parallèles (vecteurs directeurs colinéaires, même pente), confondues,'
    ' sécantes, point d\'intersection par mx + p = m\'x + p\'', carte=True))

H_C6 = "Pour deux équations réduites, compare d'abord les pentes."
V_C6, S_C6 = serie_vf([
    (r"Les droites d'équations $y=3x+1$ et $y=3x-4$ sont parallèles.", True,
     [r"Même pente, " + p('3') + r", et ordonnées à l'origine différentes : parallèles"
      r" (non confondues)."]),
    (r"Les droites d'équations $y=2x+5$ et $y=-2x+5$ sont parallèles.", False,
     [r"Les pentes $2$ et $-2$ sont " + PRIM_T('différentes') + r" : les droites sont sécantes,"
      r" ici au point $(0\,;5)$."]),
    (r"Deux droites qui ont la même ordonnée à l'origine sont confondues.", False,
     [r"Elles passent par le même point $(0\,;p)$ ; si leurs pentes sont différentes, elles sont"
      r" " + PRIM_T('sécantes') + r" en ce point."]),
    (r"Les droites d'équations $2x-y+1=0$ et $4x-2y+7=0$ sont parallèles.", True,
     [r"Vecteurs directeurs $" + vec('1', '2') + r"$ et $" + vec('2', '4') + r"$ :"
      r" $1\times 4-2\times 2=0$, ils sont " + PRIM_T('colinéaires') + r".",
      r"Les droites sont parallèles, et pas confondues ($2\times(2x-y+1)=4x-2y+2$, pas"
      r" $+7$)."]),
    (r"Pour trouver le point d'intersection des droites $y=x+1$ et $y=2x$, on résout"
     r" $x+1=2x$.", True,
     [r"Au point d'intersection, les deux ordonnées sont égales : " + p('x+1=2x')
      + r", d'où $x=1$, puis $y=2$."])],
    H_C6)
ajouter('C6-cours-vrai-faux-positions-relatives', modele(
    'Cours : positions relatives de deux droites, vrai ou faux', N_INT, '2-318', 1, V_C6, S_C6,
    'Vrai ou faux : même pente donc parallèles, pentes opposées sécantes, même ordonnée à'
    ' l\'origine ≠ confondues, cartésiennes parallèles par le déterminant, intersection par'
    ' mx + p = m\'x + p\''))

H_M6 = "Regarde sous quelle forme sont données les droites : équations réduites, cartésiennes, points ?"
V_M6, S_M6 = serie_choix([
    (r"Les droites $d$ et $d'$ sont données par leurs équations réduites. Pour savoir si elles"
     r" sont parallèles, on compare :",
     r"leurs pentes",
     [r"leurs ordonnées à l'origine", r"leurs pentes et leurs ordonnées à l'origine, qui doivent"
      r" être égales", r"les signes de leurs pentes"],
     [r"Parallèles si et seulement si " + PRIM_T('même pente') + r" ; les ordonnées à"
      r" l'origine disent seulement si elles sont confondues.",
      r"Des pentes de même signe peuvent être différentes : sécantes."],
     ('pentes', ['ordonnées à l\'origine', 'tout égal', 'signes'])),
    (r"Les droites $d$ : $ax+by+c=0$ et $d'$ : $a'x+b'y+c'=0$ sont données. Pour savoir si"
     r" elles sont parallèles, on calcule :",
     r"le déterminant de leurs vecteurs directeurs $" + vec('-b', 'a') + r"$ et $"
     + vec("-b'", "a'") + r"$",
     [r"le déterminant de $" + vec('a', 'c') + r"$ et $" + vec("a'", "c'") + r"$",
      r"la différence $c-c'$",
      r"le produit $a\times a'$"],
     [r"Parallèles si et seulement si les vecteurs directeurs sont " + PRIM_T('colinéaires')
      + r" : $(-b)a'-a(-b')=0$.",
      r"$c$ et $c'$ décalent la droite sans changer sa direction."],
     ('det des vecteurs directeurs', ['avec c', 'c − c\'', 'produit'])),
    (r"On a quatre points $A$, $B$, $C$, $D$. Pour savoir si $(AB)$ et $(CD)$ sont parallèles,"
     r" on calcule :",
     r"$\det(\overrightarrow{AB},\overrightarrow{CD})$",
     [r"$\det(\overrightarrow{AB},\overrightarrow{AC})$",
      r"les longueurs $AB$ et $CD$",
      r"les coordonnées du milieu de $[AD]$"],
     [r"$\overrightarrow{AB}$ et $\overrightarrow{CD}$ dirigent les deux droites : elles sont"
      r" parallèles si et seulement si " + p(r"\det(\overrightarrow{AB},\overrightarrow{CD})=0")
      + r".",
      r"$\det(\overrightarrow{AB},\overrightarrow{AC})$ teste l'alignement de $A$, $B$, $C$ ; des"
      r" longueurs égales ne donnent pas la direction."],
     ('det(AB, CD)', ['det(AB, AC)', 'longueurs', 'milieu'])),
    (r"Pour trouver le point d'intersection des droites $y=2x-1$ et $y=-x+5$, on :",
     r"résout $2x-1=-x+5$, puis calcule $y$ avec l'une des équations",
     [r"résout $2x-1=-x+5$ ; la solution $x=2$ est le point d'intersection",
      r"résout $2x-1=0$ et $-x+5=0$",
      r"compare les ordonnées à l'origine $-1$ et $5$"],
     [r"Le point $I$ est sur les deux droites : " + p('2x-1=-x+5') + r" donne $x_I=2$, puis"
      r" $y_I=2\times 2-1=3$, donc $I(2\,;3)$.",
      r"$x=2$ n'est que l'abscisse de $I$ ; $2x-1=0$ donne où la droite coupe l'axe des"
      r" abscisses."],
     ('égaler, puis y', ['x seul', 'racines', 'ordonnées à l\'origine'])),
    (r"Deux droites tracées se coupent en un point qui ne tombe pas sur un nœud du quadrillage."
     r" Pour ses coordonnées exactes, on :",
     r"lit les équations réduites des deux droites, puis résout le système par le calcul",
     [r"lit les coordonnées sur le graphique en arrondissant",
      r"prend le nœud du quadrillage le plus proche",
      r"ne peut pas les trouver"],
     [r"La lecture ne donne qu'une valeur approchée. On lit la pente et l'ordonnée à l'origine"
      r" de chaque droite, puis on " + PRIM_T('calcule') + r" le point d'intersection."],
     ('calculer par les équations', ['arrondir', 'nœud voisin', 'impossible']))],
    H_M6)
ajouter('M6-methode-paralleles-secantes-intersection', modele(
    "Méthode : parallèles, sécantes, point d'intersection", N_INT, '2-319', 2, V_M6, S_M6,
    'Choisir la démarche, sans calculer : comparer les pentes, déterminant des vecteurs'
    ' directeurs (−b ; a), det(AB, CD), égaler les deux expressions puis calculer y, calculer un'
    ' point non lisible (pièges : comparer les p, s\'arrêter à x, vecteur (a ; c))', delay=45))

# --- P2 : quand deux droites se croisent (2-319) ---------------------------------------------

M_P2A_U2 = (r"Tu as divisé l'abonnement par le prix d'une entrée sans abonnement : compare plutôt"
            r" les deux prix par entrée.")
M_P2A_U1 = (r"Tu as divisé l'abonnement par le prix d'une entrée avec abonnement : c'est l'écart"
            r" entre les deux prix par entrée qui compte.")
M_P2A_PRIX = (r"C'est le prix payé à ce moment-là ; on demande le nombre d'entrées.")

M_P2B_TM = (r"C'est la durée de Malik, parti une heure plus tard : on demande le temps depuis le"
            r" départ de Lucie.")
M_P2B_1D = (r"Dans l'équation de Malik, $d={{v2}}(t-1)$ : le $1$ est multiplié par ${{v2}}$.")
M_P2B_SIG = (r"Un temps négatif ne convient pas : Malik part après Lucie, sa distance est"
             r" ${{v2}}(t-1)$.")
M_P2B_DV2 = (r"Malik n'a pas roulé pendant tout ce temps : il est parti une heure après Lucie.")
M_P2B_DT = (r"C'est la distance parcourue par Lucie au départ de Malik ; ils se rejoignent plus"
            r" loin.")
M_P2B_DTM = (r"Lucie roule depuis le début : sa distance est ${{v1}}\times t$, avec $t$ compté"
             r" depuis son départ.")

M_P2C_ECH = (r"Abscisse et ordonnée sont échangées : $I(x\,;y)$.")
M_P2C_SIG = (r"Vérifie le signe : en égalant les deux équations, fais passer les termes en $x$ du"
             r" même côté.")
M_P2C_P = (r"Calcule $y$ avec l'équation complète d'une route, ordonnée à l'origine comprise.")

V_P2 = [
    variation(r"À la piscine, le tarif A coûte ${{eval:d*n}}$ € d'abonnement par an, puis"
              r" ${{u1}}$ € par entrée ; le tarif B coûte ${{eval:u1+d}}$ € par entrée, sans"
              r" abonnement. Le prix de chaque tarif en fonction du nombre d'entrées se représente"
              r" par une droite.\n\nComplète le nombre d'entrées pour lequel les deux tarifs"
              r" coûtent autant.\n\n$?$ entrées",
              [var('n', '8..15'), var('u1', '4..6'), var('d', '2..3')],
              [case('{{n}}', [
                  erreur('{{eval:d*n/(u1+d)}}', M_P2A_U2, 'Divisé par le prix B'),
                  erreur('{{eval:d*n/u1}}', M_P2A_U1, 'Divisé par le prix A'),
                  erreur('{{eval:(u1+d)*n}}', M_P2A_PRIX, 'Prix au lieu du nombre')],
                  acceptDecimal=True)],
              [r"Pour $x$ entrées : tarif A, $y={{u1}}x+{{eval:d*n}}$ ; tarif B, $y={{eval:u1+d}}x$.",
               r"Même prix : ${{u1}}x+{{eval:d*n}}={{eval:u1+d}}x$, soit ${{d}}x={{eval:d*n}}$,"
               r" donc " + p('x={{n}}') + r".",
               r"Pour ${{n}}$ entrées, les deux tarifs coûtent ${{eval:(u1+d)*n}}$ € : c'est le"
               r" point d'intersection des deux droites."],
              r"Écris le prix de chaque tarif pour $x$ entrées, puis cherche $x$ pour qu'ils soient"
              r" égaux."),
    variation(r"Lucie part de la ville à vélo, à ${{v1}}$ km/h. Une heure plus tard, Malik part du"
              r" même endroit, sur la même route, à ${{v2}}$ km/h. On note $t$ le temps (en h)"
              r" depuis le départ de Lucie : la distance parcourue par chacun est représentée par"
              r" une droite.\n\nComplète : Malik rejoint Lucie au bout de $t=?$ h, à $?$ km de la"
              r" ville.",
              [var('t', '3..4'), var('d', '4..6'), var('v2', 'eval:t*d'), var('v1', 'eval:t*d-d')],
              [case('{{t}}', [
                  erreur('{{eval:t-1}}', M_P2B_TM, 'Temps de Malik'),
                  erreur('{{eval:1/d}}', M_P2B_1D, '1 non multiplié'),
                  erreur('{{eval:-t}}', M_P2B_SIG, 'Signe')], acceptDecimal=True),
               case('{{eval:v1*t}}', [
                  erreur('{{eval:v2*t}}', M_P2B_DV2, 'Malik roule tout le temps'),
                  erreur('{{v1}}', M_P2B_DT, 'Distance au départ de Malik'),
                  erreur('{{eval:v1*(t-1)}}', M_P2B_DTM, 'Temps de Malik pour Lucie')],
                  acceptDecimal=True)],
              [r"Lucie : $d={{v1}}t$. Malik, parti une heure plus tard : $d={{v2}}(t-1)$.",
               r"Ils se rejoignent quand ${{v1}}t={{v2}}(t-1)$, soit ${{v1}}t={{v2}}t-{{v2}}$,"
               r" donc ${{d}}t={{v2}}$ et " + p('t={{t}}') + r" h.",
               r"Distance : ${{v1}}\times {{t}}=" + pm('{{eval:v1*t}}') + r"$ km."],
              r"Écris la distance de chacun en fonction de $t$ ; attention, Malik ne roule que"
              r" depuis $t=1$."),
    variation(r"Sur un plan muni d'un repère, une route droite passe par"
              r" $A({{eval:x0-2}}\,;{{eval:y0-2*m1}})$ et $B({{eval:x0+1}}\,;{{eval:y0+m1}})$, une"
              r" autre par $C({{eval:x0-1}}\,;{{eval:y0-m2}})$ et"
              r" $D({{eval:x0+2}}\,;{{eval:y0+2*m2}})$.\n\nComplète les coordonnées du carrefour"
              r" $I$ des deux routes.\n\n$$I(?\,;\,?)$$",
              [var('x0', '-4..4!0'), var('y0', '-5..5!0'), var('m1', '1..3;±'),
               var('m2', '1..3;±'), var('p1', 'eval:y0-m1*x0'), var('p2', 'eval:y0-m2*x0')],
              [case('{{x0}}', [
                  erreur('{{y0}}', M_P2C_ECH, 'Coordonnées échangées'),
                  erreur('{{eval:-x0}}', M_P2C_SIG, 'Signe')]),
               case('{{y0}}', [
                  erreur('{{x0}}', M_P2C_ECH, 'Coordonnées échangées'),
                  erreur('{{eval:m1*x0}}', M_P2C_P, 'Ordonnée à l\'origine oubliée'),
                  erreur('{{eval:-y0}}', M_P2C_SIG, 'Signe')])],
              [r"$(AB)$ : pente $\dfrac{ {{eval:3*m1}} }{3}={{m1}}$, équation"
               r" $y={{m1}}x{{p1;+}}$.",
               r"$(CD)$ : pente $\dfrac{ {{eval:3*m2}} }{3}={{m2}}$, équation $y={{m2}}x{{p2;+}}$.",
               r"${{m1}}x{{p1;+}}={{m2}}x{{p2;+}}$ donne " + p('x={{x0}}') + r", puis"
               r" $y={{m1}}\times({{x0}}){{p1;+}}=" + pm('{{y0}}') + r"$ : $I({{x0}}\,;{{y0}})$."],
              r"Trouve l'équation réduite de chaque route, puis égale-les.",
              ['m1 != m2', 'm1 != 1', 'x0 != y0', 'p1 != 0', 'x0 != -y0', 'm1*x0 != -y0']),
]
S_P2 = [
    spec('Bonne réponse', 0, '10', 'correct', {'n': 10, 'u1': 4, 'd': 2}),
    spec('Erreur : divisé par le prix B', 0, '10/3', 'incorrect', {'n': 10, 'u1': 4, 'd': 2},
         M_P2A_U2),
    spec('Erreur : divisé par le prix A', 0, '5', 'incorrect', {'n': 10, 'u1': 4, 'd': 2}, M_P2A_U1),
    spec('Erreur : prix', 0, '60', 'incorrect', {'n': 10, 'u1': 4, 'd': 2}, M_P2A_PRIX),
    spec('Bonne réponse', 1, ['3', '30'], 'correct', {'t': 3, 'd': 5, 'v2': 15, 'v1': 10}),
    spec('Erreur : temps de Malik', 1, ['2', '30'], 'incorrect',
         {'t': 3, 'd': 5, 'v2': 15, 'v1': 10}, M_P2B_TM),
    spec('Erreur : distance de Malik sur tout le temps', 1, ['3', '45'], 'incorrect',
         {'t': 3, 'd': 5, 'v2': 15, 'v1': 10}, M_P2B_DV2),
    spec('Bonne réponse', 2, ['2', '-3'], 'correct', {'x0': 2, 'y0': -3, 'm1': 2, 'm2': -1,
                                                      'p1': -7, 'p2': -1}),
    spec('Erreur : coordonnées échangées', 2, ['-3', '-3'], 'incorrect',
         {'x0': 2, 'y0': -3, 'm1': 2, 'm2': -1, 'p1': -7, 'p2': -1}, M_P2C_ECH),
    spec('Erreur : p oublié', 2, ['2', '4'], 'incorrect',
         {'x0': 2, 'y0': -3, 'm1': 2, 'm2': -1, 'p1': -7, 'p2': -1}, M_P2C_P),
]
ajouter('P2-probleme-quand-deux-droites-se-croisent', modele(
    'Problème : quand deux droites se croisent', N_INT, '2-319', 2, V_P2, S_P2,
    'Deux tarifs (nombre d\'entrées où ils coûtent autant), deux cyclistes partis à une heure'
    ' d\'écart (instant et distance de la rencontre), deux routes par deux points (carrefour) ;'
    ' pièges : temps du second, 1 non multiplié, coordonnées échangées, p oublié',
    cours=False, delay=120))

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
