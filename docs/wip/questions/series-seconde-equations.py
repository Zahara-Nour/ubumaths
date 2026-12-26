"""Écrit les 14 modèles neufs du chantier series-seconde-equations (2de, « Trouver toutes les
solutions : équations et inéquations ») dans scripts/questions/2-series-equations/.

Phase 0 validée par David le 2026-12-14 : docs/wip/series-seconde-equations-progress.md, section
« Lot des modèles : phase 0 » (C1 à C10, M1 à M4) ; contenu : la composition validée,
docs/wip/questions/series-seconde-equations-composition.py.

Formes (comme le lot series-seconde-vecteurs) :
- Cours : marqueur « question de cours » (`options.courseQuestion`) ; vrai/faux en `melanger: non`
  (Vrai = 0, Faux = 1). Les cartes à retourner sont des modèles à part (`courseCard`).
- Méthodes : choix simple (bonne proposition écrite en premier, index 0), sans calcul.
Aucune case d'écriture : pas d'erreur prévue, le piège de chaque option va dans la correction.
Un coup de pouce par variation, qui ne donne jamais la réponse.

Rangement = nœud du point (arbre en prod, 2026-12-14).

Usage : python3 docs/wip/questions/series-seconde-equations.py scripts/questions/2-series-equations
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'

N_EQ1_AXB = 'Algèbre > Équations : premier degré > ax + b = c'
N_EQ1_CXD = 'Algèbre > Équations : premier degré > ax + b = cx + d'
N_LOG = 'Logique > Implication et équivalence'
N_PROD = 'Algèbre > Équations : produit et quotient > produit nul'
N_CARRE = 'Algèbre > Équations : produit et quotient > x² = a'
N_INEG = 'Algèbre > Inégalités > règles de calcul'
N_INEQ = 'Algèbre > Inéquations : premier degré'
N_INEQ_AXB = 'Algèbre > Inéquations : premier degré > ax + b < c'
PRIM = r'\textcolor{{{color:primary.0}}}'


def p(x):
    """Formule mise en couleur, entre dollars."""
    return '$' + PRIM + '{' + x + '}$'


def PRIM_T(mots):
    """Mots mis en couleur : \\textcolor toujours entre dollars."""
    return '$' + PRIM + r'{\text{' + mots + '}}$'


# ---------------------------------------------------------------------------------------------
# Briques
# ---------------------------------------------------------------------------------------------


def spec(desc, vi, answers, status):
    return {'description': desc, 'variationIndex': vi, 'variables': {},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': {'status': status}}


def modele(title, noeud, point, level, variations, specs, description, carte=False, delay=30):
    options = {'courseQuestion': True}
    if carte:
        options['courseCard'] = True
    return {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
            'description': description, 'grades': ['2'], 'level': level, 'delay': delay,
            'status': 'draft', 'options': options, 'shared': {}, 'variations': variations,
            'testSpecs': specs}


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


def specs_choix(vi, juste, erreurs):
    out = [spec(juste, vi, '0', 'correct')]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect'))
    return out


def specs_vf(vi, vrai):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct'),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect')]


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


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# =============================================================================================
# Équations du premier degré · Cours (2-265) et Méthodes (2-279)
# =============================================================================================

ajouter('C1-cours-carte-equations-premier-degre', modele(
    'Cours : équations du premier degré', N_EQ1_AXB, '2-265', 1,
    [carte_v(r"Qu'est-ce qu'une solution d'une équation ? Quelles opérations donnent une équation"
             r" équivalente ? Comment résoudre $ax=b$, puis $ax+b=cx+d$ ?",
             [r"Une **solution** est un nombre qui, mis à la place de $x$, rend l'égalité vraie."
              r" **Résoudre**, c'est trouver " + PRIM_T('toutes') + r" les solutions.",
              r"On obtient une **équation équivalente** (mêmes solutions) en ajoutant ou en"
              r" soustrayant un même nombre aux deux membres, ou en les multipliant ou en les divisant"
              r" par un même nombre " + PRIM_T('non nul') + r".",
              r"$ax=b$ avec $a\neq 0$ : une seule solution, " + p(r"x=\frac{b}{a}") + r".",
              r"$ax+b=cx+d$ : on regroupe les termes en $x$ d'un côté, les nombres de l'autre, puis"
              r" on divise par le coefficient de $x$.",
              r"Si les $x$ disparaissent ($0x=b$) : aucune solution quand $b\neq 0$, tous les réels"
              r" quand $b=0$."],
             'Pense à une balance : ce qu\'on fait d\'un côté, on le fait de l\'autre.')],
    [], 'Carte de cours : solution, équations équivalentes, ax = b, ax + b = cx + d, cas 0x = b',
    carte=True))

H_C2 = "Remplace $x$ par un nombre, ou refais une étape de résolution, pour tester l'affirmation."
V_C2, S_C2 = serie_vf([
    (r"Vrai ou faux : $3$ est solution de l'équation $2x+1=7$.", True,
     [r"$2\times 3+1=7$ : l'égalité est vraie, donc $" + PRIM + r"{3}$ est solution."]),
    (r"Vrai ou faux : multiplier les deux membres d'une équation par $0$ donne une équation"
     r" équivalente.", False,
     [r"Multiplier par $0$ donne $0=0$, vrai pour tout $x$ : on gagne des solutions.",
      r"On ne multiplie que par un nombre " + PRIM_T('non nul') + r"."]),
    (r"Vrai ou faux : l'équation $5x=0$ n'a pas de solution.", False,
     [r"$5\times 0=0$ : l'équation a une solution, " + p(r"x=0") + r".",
      r"Ne pas confondre « la solution vaut $0$ » et « il n'y a pas de solution »."]),
    (r"Vrai ou faux : l'ensemble des solutions de l'équation $2x+3=2x+5$ est $\mathbb{R}$.", False,
     [r"En soustrayant $2x$ : $3=5$, qui est toujours faux.",
      r"L'équation n'a " + PRIM_T('aucune solution') + r" : $S=\varnothing$."]),
    (r"Vrai ou faux : résoudre une équation, c'est trouver toutes ses solutions.", True,
     [r"Une solution trouvée ne suffit pas : il faut " + PRIM_T('toutes') + r" les trouver, et"
      r" n'en ajouter aucune. C'est pourquoi on n'écrit que des équations équivalentes."])],
    H_C2)
ajouter('C2-cours-vrai-faux-equations-premier-degre', modele(
    'Cours : équations du premier degré, vrai ou faux', N_EQ1_AXB, '2-265', 1, V_C2, S_C2,
    'Vrai ou faux : tester une solution, multiplier par 0, 5x = 0, 2x + 3 = 2x + 5, toutes les'
    ' solutions'))

H_M1 = "Cherche ce qui empêche d'avoir $x$ seul, et l'opération qui l'enlève des deux côtés."
V_M1, S_M1 = serie_choix([
    (r"On veut résoudre $x+7=3$. Quelle est la première étape ?",
     r"soustraire $7$ aux deux membres",
     [r"ajouter $7$ aux deux membres", r"diviser les deux membres par $7$",
      r"soustraire $3$ aux deux membres"],
     [r"Le $+7$ gêne : on le fait disparaître en " + PRIM_T('soustrayant 7') + r" des deux côtés,"
      r" ce qui donne $x=3-7$.",
      r"Ajouter $7$ donnerait $x+14=10$ : on s'éloigne de $x$ seul."],
     ('soustraire 7', ['ajouter 7', 'diviser par 7', 'soustraire 3'])),
    (r"On veut résoudre $-4x=12$. Quelle est la première étape ?",
     r"diviser les deux membres par $-4$",
     [r"diviser les deux membres par $4$", r"ajouter $4$ aux deux membres",
      r"soustraire $12$ aux deux membres"],
     [r"$x$ est multiplié par $-4$ : on " + PRIM_T('divise par -4') + r", signe compris.",
      r"Diviser par $4$ laisserait $-x=3$ : le signe est resté."],
     ('diviser par −4', ['diviser par 4', 'ajouter 4', 'soustraire 12'])),
    (r"On veut résoudre $5x-2=3x+8$. Quelle est la première étape ?",
     r"soustraire $3x$ aux deux membres, pour regrouper les $x$",
     [r"diviser les deux membres par $5$", r"soustraire $5x$ au membre de gauche seulement",
      r"diviser les deux membres par $3x$"],
     [r"Il y a des $x$ des deux côtés : on les " + PRIM_T('regroupe') + r" d'abord, en soustrayant"
      r" $3x$ : $2x-2=8$.",
      r"Diviser par $5$ maintenant laisserait des $x$ à droite ; une opération se fait toujours sur"
      r" les deux membres."],
     ('regrouper les x', ['diviser par 5 trop tôt', 'un seul membre', 'diviser par 3x'])),
    (r"On veut résoudre $3(x-1)=2x$. Quelle est la première étape ?",
     r"développer $3(x-1)$",
     [r"diviser les deux membres par $2$", r"ajouter $1$ aux deux membres",
      r"soustraire $3$ aux deux membres"],
     [r"Le $x$ est dans une parenthèse : on " + PRIM_T('développe') + r", $3x-3=2x$, puis on"
      r" regroupe les $x$.",
      r"Ajouter $1$ ne retire pas le $-1$ : il est multiplié par $3$."],
     ('développer', ['diviser par 2', 'ajouter 1', 'soustraire 3'])),
    (r"On veut résoudre $\dfrac{x}{5}=2$. Quelle est la première étape ?",
     r"multiplier les deux membres par $5$",
     [r"diviser les deux membres par $5$", r"soustraire $5$ aux deux membres",
      r"multiplier le membre de gauche seulement par $5$"],
     [r"$x$ est divisé par $5$ : on " + PRIM_T('multiplie par 5') + r" les deux membres, et"
      r" $x=10$.",
      r"Diviser par $5$ donnerait $\dfrac{x}{25}=\dfrac{2}{5}$ : on s'éloigne de $x$ seul."],
     ('multiplier par 5', ['diviser par 5', 'soustraire 5', 'un seul membre']))],
    H_M1)
ajouter('M1-methode-equation-premiere-etape', modele(
    'Méthode : équation du premier degré, quelle première étape ?', N_EQ1_CXD, '2-279', 1,
    V_M1, S_M1,
    'Choisir l\'opération qui isole x, sans calculer : soustraire, diviser par −4, regrouper les x,'
    ' développer, multiplier par 5 (pièges : diviser par 4, ajouter 7, diviser par 5 avant de'
    ' regrouper)'))

# =============================================================================================
# Implication et équivalence · Cours (2-409, 2-410)
# =============================================================================================

ajouter('C3-cours-carte-implication-et-equivalence', modele(
    'Cours : implication et équivalence', N_LOG, '2-409', 1,
    [carte_v(r"Que signifient $P\Rightarrow Q$ et $P\Leftrightarrow Q$ ? Pourquoi résout-on une"
             r" équation par équivalences ? Comment montrer qu'une implication est fausse ?",
             [r"$P\Rightarrow Q$ se lit « si $P$, alors $Q$ » : chaque fois que $P$ est vraie, $Q$"
              r" l'est aussi.",
              r"$P\Leftrightarrow Q$ (« $P$ si et seulement si $Q$ ») : " + p(r"P\Rightarrow Q")
              + r" **et** " + p(r"Q\Rightarrow P") + r". $P$ et $Q$ sont vraies ensemble ou"
              r" fausses ensemble.",
              r"$x=3\Rightarrow x^2=9$, mais la réciproque est fausse : $x=-3$ donne aussi $x^2=9$.",
              r"Résoudre une équation, c'est enchaîner des **équivalences** : on ne perd aucune"
              r" solution et on n'en ajoute aucune.",
              r"Pour montrer qu'une implication est fausse, " + PRIM_T('un contre-exemple suffit')
              + r"."],
             'Pense à un exemple : « x = 3 » et « x² = 9 », qui entraîne l\'autre ?')],
    [], 'Carte de cours : implication, équivalence, réciproque fausse (x² = 9), résoudre par'
    ' équivalences, contre-exemple', carte=True))

H_C4 = "Pour une implication, cherche un contre-exemple : un cas où la première est vraie et la seconde fausse."
V_C4, S_C4 = serie_vf([
    (r"Vrai ou faux : $x=2\Rightarrow x^2=4$.", True,
     [r"Si $x=2$, alors $x^2=2^2=" + PRIM + r"{4}$ : l'implication est vraie."]),
    (r"Vrai ou faux : $x^2=4\Rightarrow x=2$.", False,
     [r"Contre-exemple : $x=" + PRIM + r"{-2}$ vérifie $x^2=4$, mais $x\neq 2$."]),
    (r"Vrai ou faux : $2x=6\Leftrightarrow x=3$.", True,
     [r"On passe de l'une à l'autre en divisant par $2$, ou en multipliant par $2$ : les deux"
      r" implications sont vraies, c'est une " + PRIM_T('équivalence') + r"."]),
    (r"Vrai ou faux : $x>3\Rightarrow x>5$.", False,
     [r"Contre-exemple : $x=" + PRIM + r"{4}$ vérifie $x>3$, mais pas $x>5$.",
      r"L'implication inverse, $x>5\Rightarrow x>3$, est vraie."]),
    (r"Vrai ou faux : « $P\Leftrightarrow Q$ » signifie que $P$ et $Q$ sont vraies.", False,
     [r"$P\Leftrightarrow Q$ signifie que $P$ et $Q$ sont " + PRIM_T('vraies ensemble ou fausses'
                                                                     ' ensemble') + r".",
      r"Par exemple $2x=6\Leftrightarrow x=3$ : pour $x=1$, les deux sont fausses."])],
    H_C4)
ajouter('C4-cours-vrai-faux-implication-et-equivalence', modele(
    'Cours : implication et équivalence, vrai ou faux', N_LOG, '2-410', 1, V_C4, S_C4,
    'Vrai ou faux : x = 2 ⇒ x² = 4, réciproque fausse, 2x = 6 ⇔ x = 3, x > 3 ⇒ x > 5,'
    ' sens de ⇔'))

# =============================================================================================
# Produit nul et équation x² = a · Cours (2-281, 2-267) et Méthodes (2-267)
# =============================================================================================

ajouter('C5-cours-carte-produit-nul-et-x2-egal-a', modele(
    'Cours : équation produit nul et équation x² = a', N_CARRE, '2-281', 1,
    [carte_v(r"Quand un produit est-il nul ? Comment s'en sert-on pour résoudre une équation ?"
             r" Combien l'équation $x^2=a$ a-t-elle de solutions ?",
             [r"Un produit est nul " + PRIM_T('si et seulement si') + r" l'un de ses facteurs est"
              r" nul : " + p(r"A(x)\times B(x)=0\Leftrightarrow A(x)=0\text{ ou }B(x)=0") + r".",
              r"Pour s'en servir, il faut un **produit égal à $0$** : on passe tout d'un côté, puis"
              r" on factorise.",
              r"$x^2=a$ avec $a>0$ : deux solutions, " + p(r"\sqrt{a}") + r" et "
              + p(r"-\sqrt{a}") + r".",
              r"$x^2=0$ : une seule solution, $0$. $x^2=a$ avec $a<0$ : aucune solution (un carré"
              r" n'est jamais négatif)."],
             'Pense à 3 × 0 : pour qu\'un produit vaille 0, que faut-il ?')],
    [], 'Carte de cours : produit nul (si et seulement si), produit égal à 0 d\'abord, x² = a selon'
    ' le signe de a', carte=True))

H_C6 = "Un produit nul : un facteur nul. Un carré : il a deux racines carrées, au signe près."
V_C6, S_C6 = serie_vf([
    (r"Vrai ou faux : l'équation $(x-2)(x+5)=0$ a pour solutions $2$ et $-5$.", True,
     [r"$x-2=0$ ou $x+5=0$, donc $x=" + PRIM + r"{2}$ ou $x=" + PRIM + r"{-5}$."]),
    (r"Vrai ou faux : l'équation $x^2=9$ a pour seule solution $3$.", False,
     [r"$(-3)^2=9$ aussi : les solutions sont " + p(r"3") + r" et " + p(r"-3") + r"."]),
    (r"Vrai ou faux : l'équation $x^2=-4$ n'a pas de solution.", True,
     [r"Un carré n'est jamais négatif : $x^2=-4$ n'a " + PRIM_T('aucune solution') + r"."]),
    (r"Vrai ou faux : $(x-1)(x+2)=3\Leftrightarrow x-1=3\text{ ou }x+2=3$.", False,
     [r"La règle ne vaut que pour un produit égal à " + PRIM_T('0') + r".",
      r"Ici, il faut développer : $x^2+x-2=3$."]),
    (r"Vrai ou faux : pour résoudre $x^2=5x$, on divise par $x$, et $x=5$ est la seule"
     r" solution.", False,
     [r"Diviser par $x$, c'est supposer $x\neq 0$ : on perd la solution $" + PRIM + r"{0}$.",
      r"On écrit $x^2-5x=0$, soit $x(x-5)=0$ : $x=0$ ou $x=5$."])],
    H_C6)
ajouter('C6-cours-vrai-faux-produit-nul-et-x2-egal-a', modele(
    'Cours : équation produit nul et équation x² = a, vrai ou faux', N_PROD, '2-267', 1, V_C6,
    S_C6, 'Vrai ou faux : produit nul, x² = 9 (deux solutions), x² = −4, produit égal à 3, diviser'
    ' par x'))

H_M2 = "Regarde la forme de l'équation : un produit égal à 0 ? un carré égal à un nombre ? des x seulement au premier degré ?"
V_M2, S_M2 = serie_choix([
    (r"Comment résoudre $(2x-1)(x+3)=0$ ?",
     r"un produit est nul si et seulement si l'un des facteurs est nul",
     [r"développer, puis isoler $x$", r"diviser les deux membres par $x+3$",
      r"prendre la racine carrée des deux membres"],
     [r"C'est un " + PRIM_T('produit égal à 0') + r" : $2x-1=0$ ou $x+3=0$.",
      r"Développer ferait apparaître $x^2$, qu'on ne saurait plus isoler."],
     ('produit nul', ['développer', 'diviser par x + 3', 'racine carrée'])),
    (r"Comment résoudre $x^2=7$ ?",
     r"$x=\sqrt{7}$ ou $x=-\sqrt{7}$",
     [r"$x=\sqrt{7}$ seulement", r"$x=\dfrac{7}{2}$", r"développer, puis isoler $x$"],
     [r"$x^2=a$ avec $a>0$ : " + PRIM_T('deux solutions') + r", $\sqrt{7}$ et $-\sqrt{7}$.",
      r"$\left(-\sqrt{7}\right)^2=7$ aussi : n'oublie pas la solution négative."],
     ('deux racines', ['√7 seul', '7/2', 'développer'])),
    (r"Comment résoudre $4x-3=2x+1$ ?",
     r"premier degré : regrouper les $x$ d'un côté, puis isoler $x$",
     [r"un produit est nul si et seulement si l'un des facteurs est nul",
      r"prendre la racine carrée des deux membres", r"factoriser par $x$"],
     [r"Pas de $x^2$, pas de produit : c'est une équation du " + PRIM_T('premier degré') + r".",
      r"$2x=4$, donc $x=2$."],
     ('premier degré', ['produit nul', 'racine carrée', 'factoriser par x'])),
    (r"Comment résoudre $x^2=3x$ ?",
     r"tout passer à gauche et factoriser : $x(x-3)=0$",
     [r"diviser les deux membres par $x$", r"$x=\sqrt{3x}$ ou $x=-\sqrt{3x}$",
      r"premier degré : isoler $x$"],
     [r"On écrit $x^2-3x=0$, puis " + p(r"x(x-3)=0") + r" : produit nul.",
      r"Diviser par $x$ ferait perdre la solution $0$."],
     ('factoriser', ['diviser par x', 'racine carrée de 3x', 'premier degré'])),
    (r"Comment résoudre $(x+1)^2-4=0$ ?",
     r"factoriser avec $a^2-b^2=(a-b)(a+b)$, puis produit nul",
     [r"$x+1=4$, donc $x=3$", r"diviser les deux membres par $x+1$",
      r"premier degré : isoler $x$"],
     [r"$(x+1)^2-2^2=" + PRIM + r"{(x+1-2)(x+1+2)}$ : produit nul.",
      r"Autre voie : $(x+1)^2=4$ donne $x+1=2$ ou $x+1=-2$. Écrire $x+1=4$ oublie la racine"
      r" carrée et la solution négative."],
     ('a² − b²', ['x + 1 = 4', 'diviser par x + 1', 'premier degré'])),
    (r"Comment résoudre $(x-1)(x+2)=5$ ?",
     r"ni produit nul ni premier degré : développer et réduire d'abord",
     [r"$x-1=5$ ou $x+2=5$", r"diviser les deux membres par $x+2$",
      r"$x=\sqrt{5}$ ou $x=-\sqrt{5}$"],
     [r"Le produit vaut $5$, pas $0$ : la règle du produit nul " + PRIM_T('ne s\'applique pas')
      + r".",
      r"On développe : $x^2+x-2=5$, puis on regarde la forme obtenue."],
     ('développer', ['produit égal à 5', 'diviser par x + 2', 'racine carrée de 5']))],
    H_M2)
ajouter('M2-methode-quelle-equation-quelle-demarche', modele(
    'Méthode : quelle équation, quelle démarche ?', N_PROD, '2-267', 2, V_M2, S_M2,
    'Reconnaître la forme : produit nul, x² = a, premier degré, x² = 3x, a² − b², produit égal à 5'
    ' (pièges : diviser par x, √a seul, produit nul sur un produit non nul)', delay=45))

# =============================================================================================
# Règles de calcul sur les inégalités · Cours (2-263, 2-424) et Méthodes (2-424)
# =============================================================================================

ajouter('C7-cours-carte-regles-inegalites', modele(
    'Cours : règles de calcul sur les inégalités', N_INEG, '2-263', 1,
    [carte_v(r"Quelles opérations gardent le sens d'une inégalité ? Lesquelles le changent ? Peut-on"
             r" ajouter ou soustraire deux inégalités ?",
             [r"Ajouter ou soustraire un même nombre aux deux membres " + PRIM_T('garde le sens')
              + r" : $a<b\Rightarrow a+c<b+c$.",
              r"Multiplier ou diviser par un nombre " + PRIM_T('strictement positif') + r" garde"
              r" le sens ; par un nombre " + PRIM_T('strictement négatif') + r", il "
              r"**change le sens** : $a<b\Rightarrow -2a>-2b$.",
              r"On peut **ajouter** membre à membre deux inégalités de même sens :"
              r" $a<b$ et $c<d\Rightarrow a+c<b+d$. On ne peut pas les soustraire.",
              r"Lien avec les fonctions affines : $f(x)=mx+p$ est croissante si $m>0$ (l'ordre est"
              r" gardé), décroissante si $m<0$ (l'ordre est inversé)."],
             'Teste avec deux nombres : 2 < 3, puis multiplie par −1.')],
    [], 'Carte de cours : ajouter garde le sens, multiplier par un positif le garde, par un négatif'
    ' le change, somme de deux inégalités, lien avec mx + p', carte=True))

H_C8 = "Teste avec des nombres simples, par exemple a = 1 et b = 2."
V_C8, S_C8 = serie_vf([
    (r"Vrai ou faux : si $a<b$, alors $-3a<-3b$.", False,
     [r"On multiplie par $-3$, négatif : le sens " + PRIM_T('change') + r", $-3a>-3b$.",
      r"Avec $a=1$, $b=2$ : $-3>-6$."]),
    (r"Vrai ou faux : si $a<b$, alors $a-5<b-5$.", True,
     [r"Soustraire un même nombre aux deux membres " + PRIM_T('garde le sens') + r"."]),
    (r"Vrai ou faux : si $a<b$ et $c<d$, alors $a+c<b+d$.", True,
     [r"Deux inégalités de même sens " + PRIM_T('s\'ajoutent') + r" membre à membre."]),
    (r"Vrai ou faux : si $a<b$ et $c<d$, alors $a-c<b-d$.", False,
     [r"On ne soustrait pas deux inégalités. Contre-exemple : $0<1$ et $0<10$ donnent"
      r" $0-0<1-10$, soit $0<" + PRIM + r"{-9}$, faux."]),
    (r"Vrai ou faux : si $a<b$, alors $\dfrac{a}{2}<\dfrac{b}{2}$.", True,
     [r"Diviser par $2$, nombre " + PRIM_T('positif') + r", garde le sens."])],
    H_C8)
ajouter('C8-cours-vrai-faux-regles-inegalites', modele(
    'Cours : règles de calcul sur les inégalités, vrai ou faux', N_INEG, '2-424', 1, V_C8, S_C8,
    'Vrai ou faux : multiplier par −3, soustraire 5, ajouter deux inégalités, les soustraire,'
    ' diviser par 2'))

H_M3 = "Écris l'encadrement de chaque morceau de l'expression, puis demande-toi si une multiplication par un négatif retourne tout."
V_M3, S_M3 = serie_choix([
    (r"On sait que $2\leqslant a\leqslant 5$ et $1\leqslant b\leqslant 3$. Comment encadrer"
     r" $a+b$ ?",
     r"ajouter les bornes : $2+1\leqslant a+b\leqslant 5+3$",
     [r"soustraire les bornes : $2-1\leqslant a+b\leqslant 5-3$",
      r"multiplier les bornes : $2\times 1\leqslant a+b\leqslant 5\times 3$",
      r"on ne peut pas encadrer $a+b$"],
     [r"Deux encadrements de même sens " + PRIM_T('s\'ajoutent') + r" : $3\leqslant a+b\leqslant 8$."],
     ('ajouter les bornes', ['soustraire', 'multiplier', 'impossible'])),
    (r"On sait que $2\leqslant a\leqslant 5$ et $1\leqslant b\leqslant 3$. Comment encadrer"
     r" $a-b$ ?",
     r"encadrer $-b$ ($-3\leqslant -b\leqslant -1$), puis ajouter à l'encadrement de $a$",
     [r"soustraire les bornes dans l'ordre : $2-1\leqslant a-b\leqslant 5-3$",
      r"ajouter les bornes : $2+1\leqslant a-b\leqslant 5+3$",
      r"on ne peut pas encadrer $a-b$"],
     [r"$a-b=a+(-b)$ : on encadre " + PRIM_T('−b') + r" (le sens change), puis on ajoute :"
      r" $-1\leqslant a-b\leqslant 4$.",
      r"Soustraire les bornes dans l'ordre donne $1\leqslant a-b\leqslant 2$, faux pour $a=2$,"
      r" $b=3$."],
     ('encadrer −b', ['bornes soustraites', 'bornes ajoutées', 'impossible'])),
    (r"On sait que $2\leqslant a\leqslant 5$. Comment encadrer $-2a$ ?",
     r"multiplier par $-2$ et changer le sens : $-10\leqslant -2a\leqslant -4$",
     [r"multiplier par $-2$ en gardant le sens : $-4\leqslant -2a\leqslant -10$",
      r"multiplier par $2$ seulement : $4\leqslant -2a\leqslant 10$",
      r"retrancher $2$ : $0\leqslant -2a\leqslant 3$"],
     [r"Multiplier par $-2$, négatif, " + PRIM_T('change le sens') + r" : $-4\geqslant -2a"
      r"\geqslant -10$, soit $-10\leqslant -2a\leqslant -4$."],
     ('changer le sens', ['sens gardé', 'signe oublié', 'retrancher 2'])),
    (r"On sait que $2\leqslant a\leqslant 5$. Comment encadrer $3a+1$ ?",
     r"multiplier par $3$, puis ajouter $1$",
     [r"ajouter $1$, puis multiplier par $3$", r"multiplier par $3$ et changer le sens",
      r"multiplier seulement la borne de gauche par $3$"],
     [r"On suit le calcul de $3a+1$ : d'abord " + PRIM_T('×3') + r" (positif, le sens reste),"
      r" puis " + PRIM_T('+1') + r" : $7\leqslant 3a+1\leqslant 16$.",
      r"Ajouter $1$ d'abord encadrerait $3(a+1)$, pas $3a+1$."],
     ('×3 puis +1', ['+1 puis ×3', 'sens changé', 'une seule borne'])),
    (r"$f(x)=-x+4$ et $1\leqslant x\leqslant 3$. Comment encadrer $f(x)$ ?",
     r"$f$ est décroissante : $f(3)\leqslant f(x)\leqslant f(1)$",
     [r"$f$ est croissante : $f(1)\leqslant f(x)\leqslant f(3)$",
      r"$f(1)\leqslant f(x)\leqslant f(3)$, car $1<3$",
      r"on ne peut pas encadrer $f(x)$"],
     [r"Le coefficient de $x$ est $-1<0$ : $f$ est " + PRIM_T('décroissante') + r", les bornes"
      r" s'échangent, $1\leqslant f(x)\leqslant 3$."],
     ('décroissante, bornes échangées', ['croissante', 'ordre gardé', 'impossible']))],
    H_M3)
ajouter('M3-methode-comment-encadrer', modele(
    'Méthode : comment encadrer une expression ?', N_INEG, '2-424', 2, V_M3, S_M3,
    'Choisir la démarche, sans calculer : a + b, a − b par −b, −2a (sens changé), 3a + 1,'
    ' f décroissante (pièges : bornes soustraites, sens gardé)', delay=45))

# =============================================================================================
# Inéquations du premier degré · Cours (2-280, 2-266) et Méthodes (2-280)
# =============================================================================================

ajouter('C9-cours-carte-inequations-premier-degre', modele(
    'Cours : inéquations du premier degré', N_INEQ, '2-280', 1,
    [carte_v(r"Comment résout-on une inéquation du premier degré ? Quand le sens change-t-il ?"
             r" Comment écrire l'ensemble des solutions ?",
             [r"On résout comme une équation (mêmes opérations sur les deux membres), mais le sens"
              r" " + PRIM_T('change') + r" quand on multiplie ou divise par un nombre "
              r"**négatif**.",
              r"L'ensemble des solutions est un **intervalle** (ou $\varnothing$, ou $\mathbb{R}$) :"
              r" inégalité stricte → crochet ouvert ; inégalité large → crochet fermé ; jamais de"
              r" crochet fermé en $\pm\infty$.",
              r"$ax+b>0$ avec $a>0$ : $x>-\dfrac{b}{a}$, " + p(r"S=\left]-\frac{b}{a}\,;\,+\infty"
                                                               r"\right[") + r".",
              r"En français : « au plus » → $\leqslant$ ; « au moins » → $\geqslant$."],
             'Pense à ce qui change par rapport à une équation : le sens, et la réponse en intervalle.')],
    [], 'Carte de cours : résoudre comme une équation, sens changé par un négatif, intervalle et'
    ' crochets, ax + b > 0, au plus / au moins', carte=True))

H_C10 = "Refais l'étape, ou teste un nombre de l'intervalle proposé."
V_C10, S_C10 = serie_vf([
    (r"Vrai ou faux : $-2x<6\Leftrightarrow x<-3$.", False,
     [r"On divise par $-2$, négatif : le sens " + PRIM_T('change') + r", " + p(r"x>-3") + r".",
      r"Test : $x=0$ vérifie $-2\times 0<6$, mais pas $x<-3$."]),
    (r"Vrai ou faux : l'ensemble des solutions de $x\geqslant 4$ est $\left[4\,;\,+\infty\right[$.",
     True,
     [r"Inégalité large : $4$ est solution, crochet " + PRIM_T('fermé') + r" en $4$ ; toujours"
      r" ouvert en $+\infty$."]),
    (r"Vrai ou faux : l'ensemble des solutions de $3x+1>0$ est"
     r" $\left]-\infty\,;\,-\dfrac{1}{3}\right[$.", False,
     [r"$3x>-1$, puis on divise par $3$, positif : $x>-\dfrac{1}{3}$.",
      r"$S=" + PRIM + r"{\left]-\frac{1}{3}\,;\,+\infty\right[}$."]),
    (r"Vrai ou faux : une inéquation du premier degré a toujours une seule solution.", False,
     [r"Ses solutions forment en général un " + PRIM_T('intervalle') + r" : une infinité de"
      r" nombres. Par exemple $x>2$ : $3$, $4$, $2{,}5$…"]),
    (r"Vrai ou faux : « le prix est au plus $20$ € » se traduit par $p\leqslant 20$.", True,
     [r"« Au plus $20$ » : $20$ ou moins, donc " + p(r"p\leqslant 20") + r"."])],
    H_C10)
ajouter('C10-cours-vrai-faux-inequations-premier-degre', modele(
    'Cours : inéquations du premier degré, vrai ou faux', N_INEQ_AXB, '2-266', 1, V_C10, S_C10,
    'Vrai ou faux : −2x < 6, crochet de [4 ; +∞[, 3x + 1 > 0, une seule solution, « au plus »'))

H_M4 = "Que gêne pour isoler x ? Et l'opération qui l'enlève, est-ce une multiplication ou une division par un négatif ?"
V_M4, S_M4 = serie_choix([
    (r"On veut résoudre $-3x+5>11$. Quelle est la première étape ?",
     r"soustraire $5$ aux deux membres ; le sens ne change pas",
     [r"soustraire $5$ aux deux membres ; le sens change",
      r"diviser par $-3$ ; le sens ne change pas",
      r"ajouter $5$ aux deux membres ; le sens ne change pas"],
     [r"On enlève d'abord le $+5$ : soustraire ne touche " + PRIM_T('pas au sens') + r" : $-3x>6$.",
      r"Le sens ne changera qu'à l'étape suivante, en divisant par $-3$."],
     ('soustraire 5, sens gardé', ['sens changé en soustrayant', 'diviser par −3, sens gardé',
                                    'ajouter 5'])),
    (r"On veut résoudre $-3x>6$. Quelle est l'étape ?",
     r"diviser par $-3$ ; le sens change",
     [r"diviser par $-3$ ; le sens ne change pas", r"diviser par $3$ ; le sens ne change pas",
      r"ajouter $3$ aux deux membres ; le sens ne change pas"],
     [r"On divise par $-3$, " + PRIM_T('négatif') + r" : le sens change, $x<-2$."],
     ('diviser par −3, sens changé', ['sens gardé', 'diviser par 3', 'ajouter 3'])),
    (r"On veut résoudre $2x-1\leqslant 5x+8$. Quelle est la première étape ?",
     r"soustraire $5x$ aux deux membres ; le sens ne change pas",
     [r"soustraire $5x$ aux deux membres ; le sens change",
      r"diviser par $2$ ; le sens ne change pas",
      r"diviser par $5x$ ; le sens ne change pas"],
     [r"On " + PRIM_T('regroupe les x') + r" : $-3x-1\leqslant 8$. Soustraire ne change pas le"
      r" sens, même si $-5x$ est « négatif »."],
     ('regrouper les x, sens gardé', ['sens changé en soustrayant', 'diviser par 2 trop tôt',
                                       'diviser par 5x'])),
    (r"On veut résoudre $\dfrac{x}{4}\geqslant -2$. Quelle est l'étape ?",
     r"multiplier par $4$ ; le sens ne change pas",
     [r"multiplier par $4$ ; le sens change, car $-2$ est négatif",
      r"diviser par $4$ ; le sens ne change pas",
      r"multiplier par $-2$ ; le sens change"],
     [r"On multiplie par $4$, " + PRIM_T('positif') + r" : le sens reste, $x\geqslant -8$.",
      r"Le signe du membre de droite ne compte pas : seul compte le signe du nombre par lequel on"
      r" multiplie."],
     ('multiplier par 4, sens gardé', ['sens changé à cause de −2', 'diviser par 4',
                                        'multiplier par −2'])),
    (r"On veut résoudre $-x<7$. Quelle est l'étape ?",
     r"multiplier par $-1$ ; le sens change",
     [r"multiplier par $-1$ ; le sens ne change pas", r"ajouter $x$ ; le sens change",
      r"soustraire $7$ ; le sens change"],
     [r"$-x=-1\times x$ : on multiplie par $-1$, " + PRIM_T('négatif') + r", le sens change :"
      r" $x>-7$."],
     ('multiplier par −1, sens changé', ['sens gardé', 'ajouter x, sens changé',
                                          'soustraire 7, sens changé']))],
    H_M4)
ajouter('M4-methode-inequation-etape-et-sens', modele(
    'Méthode : inéquation du premier degré, quelle étape et quel sens ?', N_INEQ, '2-280', 2,
    V_M4, S_M4,
    'Choisir l\'étape et dire si le sens change, sans calculer (pièges : changer le sens en'
    ' soustrayant, le garder en divisant par −3, le changer à cause du signe du second membre)',
    delay=45))


def ecrire(nom, m):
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
