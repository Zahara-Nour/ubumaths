"""Écrit les 21 modèles neufs du chantier series-tspe-denombrement (Terminale spécialité,
« Dénombrement ») dans scripts/questions/tspe-series-denombrement/.

Phase 0 validée par David le 2026-12-12 : docs/archive/wip/series-tspe-denombrement-progress.md, section
« Lot des modèles : phase 0 », groupes A à H.

Formes (comme les lots series-tspe-continuite et series-tspe-suites) :
- Cours (A à E) : marqueur « question de cours » (`options.courseQuestion`) ; case choix mélangée,
  la bonne proposition écrite en premier (index 0) ; vrai/faux en `melanger: non` (Vrai = 0,
  Faux = 1). Les cartes à retourner sont des modèles à part (`courseCard`).
- Démonstration (F) : étapes à compléter (cases) et étapes à ranger (```ranger, `signe: aucun`,
  ordre affiché relevé par scripts/questions/ranger-attendus.ts).
- Méthodes (G) : choix simple de la démarche, jamais de calcul.
- Problèmes (H) : cases, erreurs prévues, spec `incorrect` qui nomme chaque message.
Un coup de pouce par variation, qui ne donne jamais la réponse.

Rangement : nœuds des points relevés dans l'arbre en prod (2026-12-12) ; A3 (TSPE-540) sous
« Ensembles > Cardinal et produit cartésien > produit cartésien ».

Pièges : pas de variable `e` (Euler) ; `\\cdots`, jamais `\\dots` ; messages d'erreurs prévues
recopiés sous la forme que donne `question:specs`.

Usage : python3 docs/wip/questions/series-tspe-denombrement.py scripts/questions/tspe-series-denombrement
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'



# ---------------------------------------------------------------------------------------------
# Briques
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
           carte=False, shared=None, delay=30, sans_espaces=False):
    options = {}
    if sans_espaces:
        options['constraints'] = {'spaces': 'off'}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['T_SPE'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if options:
        m['options'] = options
    m.update({'shared': shared or {}, 'variations': variations, 'testSpecs': specs})
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': variables or [],
            'conditions': conditions or [], 'blanks': [{'expectedAnswer': '0'}],
            'correction': {'steps': steps}, 'hint': hint}


def vrai_faux(affirmation, vrai, steps, hint):
    return {'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
            'hint': hint}


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None):
    c = {'expectedAnswer': attendue}
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def variation(enonce, blanks, steps, hint, variables=None, conditions=None):
    return {'statement': enonce, 'variables': variables or [], 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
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


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


ORDRES = {}

N_PRIN = 'Dénombrement > Principes de dénombrement > principes additif et multiplicatif'
N_PROD = 'Ensembles > Cardinal et produit cartésien > produit cartésien'
N_KUP = 'Dénombrement > Principes de dénombrement > k-uplets'
N_PART = "Dénombrement > Principes de dénombrement > parties d'un ensemble"
N_ARR = 'Dénombrement > Arrangements et permutations > arrangements'
N_PERM = 'Dénombrement > Arrangements et permutations > permutations'
N_COMB = 'Dénombrement > Combinaisons > combinaisons'
N_COEF = 'Dénombrement > Combinaisons > coefficients binomiaux'
N_PASC = 'Dénombrement > Combinaisons > triangle de Pascal'
N_PB = 'Dénombrement > Problèmes de dénombrement'

CARD = r'\mathrm{Card}'
COMBI = {'blankDefaults': {'acceptCombinatorialNotation': True}}


# =============================================================================================
# A. Principes additif et multiplicatif · Cours
# =============================================================================================

# A1 — carte, TSPE-305
VERSO_A1 = [
    r'**Principe additif** : si $A_1$, $A_2$, …, $A_p$ sont des ensembles finis **deux à deux'
    r' disjoints**, alors' '\n\n'
    rf'$${CARD}(A_1\cup A_2\cup\cdots\cup A_p)={CARD}(A_1)+{CARD}(A_2)+\cdots+{CARD}(A_p).$$',
    rf'**Principe multiplicatif** : si $A$ et $B$ sont des ensembles finis, alors'
    rf' ${CARD}(A\times B)={CARD}(A)\times {CARD}(B)$.' '\n\n'
    r'Plus généralement, ' + rf'${CARD}(A_1\times\cdots\times A_p)={CARD}(A_1)\times\cdots\times {CARD}(A_p)$.']
ajouter('A1-cours-carte-principes-additif-multiplicatif', modele(
    'Cours : principe additif et principe multiplicatif', N_PRIN, 'TSPE-305', 1,
    [carte_v('Énonce le principe additif et le principe multiplicatif.', VERSO_A1,
             'L\'un parle d\'une réunion d\'ensembles, l\'autre d\'un produit cartésien.'),
     carte_v(rf'Comment calculer ${CARD}(A\cup B)$ quand $A$ et $B$ sont disjoints ? Et'
             rf' ${CARD}(A\times B)$ ?', VERSO_A1,
             'Réunion : on ajoute ; produit cartésien : on multiplie. Mais à quelle condition ?')],
    [], 'Carte de cours : principe additif (ensembles disjoints) et principe multiplicatif',
    cours=True, carte=True))

# A2 — Card(A ∪ B) = Card A + Card B : quand ?, TSPE-305
H_A2 = 'Un élément qui est à la fois dans $A$ et dans $B$ est-il compté une fois ou deux fois ?'
ajouter('A2-cours-quand-ajouter-les-cardinaux', modele(
    'Cours : quand ajouter les cardinaux de deux ensembles', N_PRIN, 'TSPE-305', 1,
    [choix(rf'$A$ et $B$ sont deux ensembles finis. Dans quel cas a-t-on'
           rf' ${CARD}(A\cup B)={CARD}(A)+{CARD}(B)$ ?',
           r'quand $A$ et $B$ sont disjoints : $A\cap B=\varnothing$',
           [r'toujours', r'quand $A$ et $B$ ont le même nombre d\'éléments',
            r'quand $A$ est inclus dans $B$'],
           [rf'La somme ${CARD}(A)+{CARD}(B)$ compte deux fois les éléments de $A\cap B$.',
            r'Elle est égale à ' + rf'${CARD}(A\cup B)$ seulement s\'il n\'y en a aucun :'
            r' $A$ et $B$ sont **disjoints** (principe additif).'], H_A2),
     choix(r'$A=\{1\,;2\,;3\,;4\}$ et $B=\{3\,;4\,;5\}$, donc'
           rf' ${CARD}(A)+{CARD}(B)=7$. Combien vaut ${CARD}(A\cup B)$ ?',
           r'$5$, car $3$ et $4$ ne se comptent qu\'une fois',
           [r'$7$, par le principe additif', r'$2$, le nombre d\'éléments communs',
            r'$12$, par le principe multiplicatif'],
           [r'$A\cup B=\{1\,;2\,;3\,;4\,;5\}$ : il a $5$ éléments.',
            r'$A$ et $B$ ne sont pas disjoints ($A\cap B=\{3\,;4\}$) : la somme $7$ compte $3$'
            r' et $4$ deux fois. Le principe additif ne s\'applique pas.'], H_A2)],
    specs_choix(0, 'disjoints', ['toujours', 'même nombre', 'inclus'])
    + specs_choix(1, '5', ['7', '2', '12']),
    'Le principe additif demande des ensembles disjoints : énoncé, exemple de deux ensembles qui se'
    ' chevauchent', cours=True, delay=45))

# A3 — produit cartésien, TSPE-540
H_A3 = 'Un élément de $A\\times B$ est un couple : son premier terme vient de $A$, le second de $B$.'
ajouter('A3-cours-elements-du-produit-cartesien', modele(
    'Cours : éléments et cardinal d\'un produit cartésien', N_PROD, 'TSPE-540', 1,
    [choix(r'$A=\{1\,;2\,;3\}$ et $B=\{x\,;y\}$. Lequel de ces objets est un élément de'
           r' $A\times B$ ?',
           r'$(2\,;y)$', [r'$(y\,;2)$', r'$\{2\,;y\}$', r'$(1\,;2)$'],
           [r'$A\times B$ est l\'ensemble des couples $(a\,;b)$ avec $a\in A$ et $b\in B$.',
            r'$(y\,;2)$ est dans le mauvais ordre, $\{2\,;y\}$ est un ensemble et non un couple,'
            r' et dans $(1\,;2)$ le second terme n\'est pas dans $B$.'], H_A3),
     choix(rf'$A$ a ${{{{a}}}}$ éléments et $B$ en a ${{{{b}}}}$. Combien d\'éléments a $A\times B$ ?',
           r'${{eval:a*b}}$', [r'${{eval:a+b}}$', r'${{a}}^{ {{b}} }$', r'${{b}}^{ {{a}} }$'],
           [r'Pour former un couple $(a\,;b)$, on a ${{a}}$ choix pour $a$, puis ${{b}}$ choix'
            r' pour $b$.',
            rf'${CARD}(A\times B)={CARD}(A)\times {CARD}(B)={{{{a}}}}\times{{{{b}}}}'
            r'=\textcolor{{{color:primary.0}}}{ {{eval:a*b}} }$.'], H_A3,
           [var('a', '3..6'), var('b', '{{eval:a+1}}..8')])],
    specs_choix(0, '(2 ; y)', ['ordre inversé', 'ensemble', '2 pas dans B'])
    + specs_choix(1, 'produit', ['somme', 'a puissance b', 'b puissance a'], {'a': 3, 'b': 5}),
    'Produit cartésien : un élément est un couple dans l\'ordre ; cardinal = produit des cardinaux',
    cours=True, delay=45))


# =============================================================================================
# B. k-uplets et parties d'un ensemble · Cours
# =============================================================================================

# B1 — carte, TSPE-307
VERSO_B1 = [
    r'Soit $E$ un ensemble à $n$ éléments et $k$ un entier naturel non nul.',
    r'Un **$k$-uplet** d\'éléments de $E$ est une liste ordonnée $(x_1\,;\ldots\,;x_k)$'
    r' d\'éléments de $E$, distincts ou non. Il y en a $n^k$.',
    r'Une **partie** de $E$ est un ensemble d\'éléments de $E$ (sans ordre). $E$ a $2^n$'
    r' parties, la partie vide et $E$ comprises.']
ajouter('B1-cours-carte-k-uplets-et-parties', modele(
    'Cours : nombre de k-uplets et de parties d\'un ensemble', N_KUP, 'TSPE-307', 1,
    [carte_v('$E$ a $n$ éléments. Combien y a-t-il de $k$-uplets d\'éléments de $E$ ? de parties'
             ' de $E$ ?', VERSO_B1, 'Pour chaque terme du $k$-uplet, combien de choix ? Pour'
             ' chaque élément de $E$, est-il dans la partie ou non ?'),
     carte_v('Qu\'est-ce qu\'un $k$-uplet d\'un ensemble $E$ ? Combien $E$ en a-t-il s\'il a $n$'
             ' éléments ?', VERSO_B1, 'L\'ordre compte, les répétitions sont permises.')],
    [], 'Carte de cours : n puissance k k-uplets, 2 puissance n parties', cours=True, carte=True))

# B2 — parties ↔ mots binaires, chemins, Bernoulli, TSPE-544
H_B2 = 'Pour chacun des $5$ éléments, une partie répond à une seule question : est-il dedans ou non ?'
ajouter('B2-cours-parties-mots-binaires-chemins', modele(
    'Cours : associer les parties d\'un ensemble à des mots binaires', N_PART, 'TSPE-544', 2,
    [choix(r'$E=\{a\,;b\,;c\,;d\,;f\}$ a $5$ éléments. Pour compter ses parties, à quoi peut-on'
           r' associer chaque partie de $E$ ?',
           r'à un mot de $5$ chiffres $0$ ou $1$ : $1$ si l\'élément est dans la partie, $0$ sinon',
           [r'à un mot de $5$ lettres toutes différentes',
            r'à un nombre entier compris entre $1$ et $5$',
            r'à une façon de ranger les $5$ éléments'],
           [r'Par exemple, $\{b\,;d\}$ correspond au mot 01010, et la partie vide au mot 00000.',
            r'Ce lien est une bijection : il y a autant de parties que de mots binaires de'
            r' longueur $5$, soit $2^5=\textcolor{{{color:primary.0}}}{32}$.'], H_B2),
     choix(r'$E=\{a\,;b\,;c\,;d\,;f\}$. On dessine un arbre à $5$ niveaux : au niveau $1$, on'
           r' décide si $a$ est dans la partie ou non, au niveau $2$ si $b$ y est, etc. Combien'
           r' l\'arbre a-t-il de chemins, et que représentent-ils ?',
           r'$2^5=32$ chemins : chacun donne une partie de $E$, et chaque partie a un seul chemin',
           [r'$5\times2=10$ chemins : un par élément et par choix',
            r'$5!\,=120$ chemins : un par façon de ranger les éléments',
            r'$2^5=32$ chemins : certaines parties ont plusieurs chemins'],
           [r'Chaque niveau a $2$ branches (dedans, dehors) : $2\times2\times2\times2\times2=2^5$'
            r' chemins.',
            r'Un chemin dit, pour chaque élément, s\'il est dans la partie : il donne une seule'
            r' partie, et chaque partie a un seul chemin.'], H_B2),
     choix(r'On répète $5$ fois, de façon indépendante, une épreuve de Bernoulli. Une issue est'
           r' une liste de $5$ résultats, succès ($S$) ou échec ($\overline{S}$). À quoi'
           r' correspondent ces issues ?',
           r'aux parties de $\{1\,;2\,;3\,;4\,;5\}$ : l\'ensemble des rangs des succès',
           [r'aux éléments de $\{1\,;2\,;3\,;4\,;5\}$ : le nombre de succès',
            r'aux façons de ranger $\{1\,;2\,;3\,;4\,;5\}$',
            r'aux nombres de succès possibles, de $0$ à $5$'],
           [r'Par exemple, l\'issue $(S\,;\overline{S}\,;\overline{S}\,;S\,;S)$ correspond à la'
            r' partie $\{1\,;4\,;5\}$ : les rangs des succès.',
            r'Il y a donc autant d\'issues que de parties : $2^5=32$.'],
           'Pour chaque rang de $1$ à $5$, l\'issue dit une seule chose : succès ou échec.')],
    specs_choix(0, 'mot binaire', ['lettres différentes', 'entier', 'rangement'])
    + specs_choix(1, '32 chemins, une partie chacun', ['10', '120', 'plusieurs chemins'])
    + specs_choix(2, 'rangs des succès', ['nombre de succès', 'rangements', '0 à 5']),
    'Compter les parties d\'un ensemble à n éléments : mots binaires, chemins d\'un arbre, issues de'
    ' n épreuves de Bernoulli', cours=True, delay=60))


# =============================================================================================
# C. Arrangements et permutations · Cours
# =============================================================================================

# C1 — carte, TSPE-309
VERSO_C1 = [
    r'Pour un entier naturel $n$ : $n!\,=1\times2\times\cdots\times n$ (factorielle), et $0!\,=1$.',
    r'Soit $E$ un ensemble à $n$ éléments et $1\leqslant k\leqslant n$. Le nombre de $k$-uplets'
    r' d\'éléments **distincts** de $E$ est' '\n\n'
    r'$$n\times(n-1)\times\cdots\times(n-k+1)=\dfrac{n!}{(n-k)!}.$$',
    r'Pour $k=n$, ce sont les **permutations** de $E$ : il y en a $n!$.']
ajouter('C1-cours-carte-k-uplets-distincts-permutations', modele(
    'Cours : k-uplets d\'éléments distincts et permutations', N_ARR, 'TSPE-309', 1,
    [carte_v('$E$ a $n$ éléments. Combien y a-t-il de $k$-uplets d\'éléments distincts de $E$ ?'
             ' de permutations de $E$ ?', VERSO_C1,
             'Pour le premier terme, $n$ choix ; pour le deuxième, un de moins…'),
     carte_v('Que vaut $n!$ ? Et $0!$ ?', VERSO_C1, 'C\'est un produit d\'entiers consécutifs.')],
    [], 'Carte de cours : factorielle, k-uplets d\'éléments distincts, permutations',
    cours=True, carte=True))

# C2 — la bonne formule, TSPE-309
H_C2 = ('L\'ordre compte et un élément ne peut pas servir deux fois : à chaque terme, il y a un'
        ' choix de moins.')
ajouter('C2-cours-formule-k-uplets-distincts', modele(
    'Cours : la formule des k-uplets d\'éléments distincts', N_ARR, 'TSPE-309', 1,
    [choix(r'$E$ a ${{n}}$ éléments. Combien y a-t-il de $3$-uplets d\'éléments **distincts** de'
           r' $E$ ?',
           r'${{n}}\times{{eval:n-1}}\times{{eval:n-2}}$',
           [r'${{n}}^3$', r'$\dbinom{ {{n}} }{3}$', r'$3!$'],
           [r'Le premier terme : ${{n}}$ choix ; le deuxième, différent : ${{eval:n-1}}$ ; le'
            r' troisième : ${{eval:n-2}}$.',
            r'${{n}}^3$ compterait les répétitions, $\dbinom{ {{n}} }{3}$ oublie l\'ordre, et $3!$'
            r' range seulement $3$ éléments.'], H_C2, [var('n', '6..9')]),
     choix(r'$E$ a ${{n}}$ éléments. Combien y a-t-il de ${{k}}$-uplets d\'éléments **distincts**'
           r' de $E$ ?',
           r'$\dfrac{ {{n}}! }{ {{eval:n-k}}! }$',
           [r'$\dfrac{ {{n}}! }{ {{k}}! }$', r'$\dfrac{ {{n}}! }{ {{k}}!\,{{eval:n-k}}! }$',
            r'${{n}}!$'],
           [r'Le produit ${{n}}\times{{eval:n-1}}\times\cdots\times{{eval:n-k+1}}$ a ${{k}}$'
            r' facteurs.',
            r'Il vaut $\dfrac{ {{n}}! }{ {{eval:n-k}}! }$ : on retire de ${{n}}!$ les facteurs'
            r' de $1$ à ${{eval:n-k}}$. Diviser aussi par ${{k}}!$ donnerait le nombre de'
            r' combinaisons.'], H_C2, [var('n', '7..10'), var('k', '3..4')])],
    specs_choix(0, 'produit', ['n puissance 3', 'combinaisons', '3!'], {'n': 7})
    + specs_choix(1, 'n!/(n-k)!', ['n!/k!', 'combinaisons', 'n!'], {'n': 8, 'k': 3}),
    'Nombre de k-uplets d\'éléments distincts : forme produit, forme factorielles',
    cours=True, delay=45))

# C3 — permutations, TSPE-311
ajouter('C3-cours-permutations-et-zero-factorielle', modele(
    'Cours : permutations d\'un ensemble et 0!', N_PERM, 'TSPE-311', 1,
    [choix(r'$E$ a $n$ éléments. Qu\'est-ce qu\'une permutation de $E$ ?',
           r'un $n$-uplet d\'éléments distincts de $E$ : une façon de ranger tous ses éléments',
           [r'une partie de $E$', r'un $n$-uplet d\'éléments de $E$, distincts ou non',
            r'un couple d\'éléments de $E$'],
           [r'Une permutation prend **tous** les éléments de $E$, chacun une fois, dans un ordre.',
            r'Par exemple, $(c\,;a\,;b)$ est une permutation de $\{a\,;b\,;c\}$.'],
           'Pense à toutes les façons d\'aligner les éléments de $E$.'),
     choix(r'Combien y a-t-il de permutations d\'un ensemble à ${{n}}$ éléments ?',
           r'${{n}}!$', [r'${{n}}^{ {{n}} }$', r'$2^{ {{n}} }$', r'${{n}}$'],
           [r'Premier rang : ${{n}}$ choix, puis ${{eval:n-1}}$, …, puis $1$.',
            r'Il y en a ${{n}}\times{{eval:n-1}}\times\cdots\times1=\textcolor{{{color:primary.0}}}'
            r'{ {{n}}! }={{eval:n!}}$.'],
           'Un élément déjà placé ne peut plus servir.', [var('n', '4..7')]),
     choix(r'Pourquoi pose-t-on $0!\,=1$ ?',
           r'pour que la formule $\dfrac{n!}{(n-k)!}$ reste vraie pour $k=n$ : elle donne alors'
           r' $n!$ permutations',
           [r'parce que $0\times1=1$', r'parce qu\'un produit sans facteur vaut $0$',
            r'on ne le pose pas : $0!$ vaut $0$'],
           [r'Pour $k=n$, la formule donne $\dfrac{n!}{0!}$, qui doit valoir $n!$ : il faut'
            r' $0!\,=1$.',
            r'De même, un produit sans facteur vaut $1$ (comme une somme sans terme vaut $0$).'],
           'Remplace $k$ par $n$ dans la formule des $k$-uplets d\'éléments distincts.')],
    specs_choix(0, 'n-uplet distinct', ['partie', 'distincts ou non', 'couple'])
    + specs_choix(1, 'n!', ['n puissance n', '2 puissance n', 'n'], {'n': 5})
    + specs_choix(2, 'formule pour k = n', ['0 × 1', 'produit vide vaut 0', '0! = 0']),
    'Permutation : définition, nombre n!, pourquoi 0! = 1', cours=True, delay=45))


# =============================================================================================
# D. Combinaisons · Cours
# =============================================================================================

# D1 — carte, TSPE-312
VERSO_D1 = [
    r'Soit $E$ un ensemble à $n$ éléments et $0\leqslant k\leqslant n$. Une **combinaison** de'
    r' $k$ éléments de $E$ est une **partie** de $E$ à $k$ éléments (l\'ordre ne compte pas).',
    r'Leur nombre est' '\n\n'
    r'$$\binom{n}{k}=\dfrac{n\times(n-1)\times\cdots\times(n-k+1)}{k!}=\dfrac{n!}{k!\,(n-k)!}.$$']
ajouter('D1-cours-carte-combinaisons', modele(
    'Cours : combinaisons et formule du coefficient binomial', N_COMB, 'TSPE-312', 1,
    [carte_v('Qu\'est-ce qu\'une combinaison de $k$ éléments d\'un ensemble à $n$ éléments ?'
             ' Combien y en a-t-il ?', VERSO_D1,
             'C\'est une partie : on compte les $k$-uplets d\'éléments distincts, puis on oublie'
             ' l\'ordre.'),
     carte_v(r'Donne deux écritures de $\dbinom{n}{k}$.', VERSO_D1,
             'L\'une avec un produit de $k$ facteurs, l\'autre avec des factorielles.')],
    [], 'Carte de cours : combinaison = partie à k éléments, formules de n parmi k',
    cours=True, carte=True))

# D2 — l'ordre compte-t-il ?, TSPE-312
ajouter('D2-cours-vrai-faux-ordre-et-combinaisons', modele(
    'Cours : combinaison ou liste ordonnée (vrai ou faux)', N_COMB, 'TSPE-312', 1,
    [vrai_faux(r'Pour deux éléments $a$ et $b$ : $\{a\,;b\}=\{b\,;a\}$.', True,
               [r' : un ensemble ne tient pas compte de l\'ordre. $\{a\,;b\}$ est **une seule**'
                r' combinaison de $2$ éléments.'],
               'Les accolades désignent un ensemble.'),
     vrai_faux(r'Pour deux éléments distincts $a$ et $b$ : $(a\,;b)=(b\,;a)$.', False,
               [r' : dans un couple, l\'ordre compte. $(a\,;b)$ et $(b\,;a)$ sont deux couples'
                r' différents, mais une seule partie $\{a\,;b\}$.'],
               'Les parenthèses désignent une liste ordonnée.'),
     vrai_faux(r'On tire simultanément $5$ cartes d\'un jeu de $32$. Une main ainsi obtenue est'
               r' une combinaison de $5$ éléments de l\'ensemble des $32$ cartes.', True,
               [r' : dans une main, les cartes sont distinctes et leur ordre ne compte pas : c\'est'
                r' une partie à $5$ éléments. Il y en a $\dbinom{32}{5}$.'],
               'Une main change-t-elle si on la tient dans un autre ordre ?')],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, True),
    'L\'ordre compte-t-il ? Ensemble, couple, main de cartes', cours=True, delay=30))

# D3 — représenter une combinaison, TSPE-545
ajouter('D3-cours-combinaison-mot-ou-chemin', modele(
    'Cours : représenter une combinaison par un mot ou un chemin', N_COMB, 'TSPE-545', 2,
    [choix(r'$E=\{1\,;2\,;3\,;4\,;5\,;6\}$. À chaque partie de $E$ à $2$ éléments, on associe un'
           r' mot de $6$ lettres : la lettre de rang $i$ est $A$ si $i$ est dans la partie, $B$'
           r' sinon. Quel mot correspond à la partie $\{2\,;5\}$ ?',
           r'$BABBAB$', [r'$ABBABB$', r'$AABBBB$', r'$BBABBA$'],
           [r'Les rangs $2$ et $5$ portent $A$, les autres $B$ : $BABBAB$.',
            r'Les mots de $6$ lettres qui ont deux $A$ correspondent ainsi aux parties à $2$'
            r' éléments : il y en a $\dbinom{6}{2}=15$.'],
           'Écris les rangs de $1$ à $6$, puis mets $A$ sous ceux de la partie.'),
     choix(r'On va du point $(0\,;0)$ au point $(4\,;2)$ d\'un quadrillage, par des pas d\'une'
           r' unité vers la droite ou vers le haut. Combien y a-t-il de chemins, et pourquoi ?',
           r'$\dbinom{6}{2}$ : on choisit les rangs des $2$ pas vers le haut parmi les $6$ pas',
           [r'$6!$ : on range les $6$ pas', r'$2^6$ : chaque pas a $2$ directions possibles',
            r'$4\times2$ : $4$ pas à droite, $2$ vers le haut'],
           [r'Tout chemin a $6$ pas, dont $2$ vers le haut. Il est connu dès qu\'on sait **à quels'
            r' rangs** sont les pas vers le haut : une partie à $2$ éléments de $\{1\,;\ldots\,;6\}$.',
            r'Il y a donc $\dbinom{6}{2}=15$ chemins. $2^6$ compterait des chemins qui n\'arrivent'
            r' pas en $(4\,;2)$.'],
           'Combien de pas compte chaque chemin, et combien d\'entre eux vont vers le haut ?')],
    specs_choix(0, 'BABBAB', ['rangs décalés', 'deux premiers', 'autre partie'])
    + specs_choix(1, '6 parmi 2', ['6!', '2 puissance 6', '4 × 2']),
    'Une combinaison représentée par un mot de deux lettres ou un chemin dans un quadrillage',
    cours=True, delay=60))


# =============================================================================================
# E. Coefficients binomiaux et triangle de Pascal · Cours
# =============================================================================================

# E1 — carte, TSPE-547
VERSO_E1 = [
    r'$\dbinom{n}{0}=\dbinom{n}{n}=1$, $\quad\dbinom{n}{1}=n$, $\quad\dbinom{n}{2}=\dfrac{n(n-1)}{2}$.',
    r'**Symétrie** : $\dbinom{n}{k}=\dbinom{n}{n-k}$.',
    r'**Relation de Pascal** : $\dbinom{n}{k}+\dbinom{n}{k+1}=\dbinom{n+1}{k+1}$.',
    r'**Triangle de Pascal** : la ligne $n$ donne $\dbinom{n}{0},\ldots,\dbinom{n}{n}$ ; chaque'
    r' case est la somme de la case au-dessus et de celle au-dessus à gauche. Lignes $0$ à $4$ :'
    r' $1$ ; $1\ 1$ ; $1\ 2\ 1$ ; $1\ 3\ 3\ 1$ ; $1\ 4\ 6\ 4\ 1$.']
ajouter('E1-cours-carte-coefficients-binomiaux-pascal', modele(
    'Cours : valeurs, symétrie et relation de Pascal des coefficients binomiaux', N_PASC,
    'TSPE-547', 1,
    [carte_v(r'Que valent $\dbinom{n}{0}$, $\dbinom{n}{1}$ et $\dbinom{n}{2}$ ? Énonce la symétrie'
             ' et la relation de Pascal.', VERSO_E1,
             'Combien de parties à $0$, $1$ ou $2$ éléments ? Choisir ce qu\'on prend, c\'est'
             ' choisir ce qu\'on laisse.'),
     carte_v('Comment construit-on le triangle de Pascal ?', VERSO_E1,
             'Chaque case se calcule avec deux cases de la ligne du dessus.')],
    [], 'Carte de cours : n parmi 0, 1, 2, symétrie, relation et triangle de Pascal',
    cours=True, carte=True))

# E2 — relation de Pascal, TSPE-316
H_E2 = 'On ajoute deux coefficients voisins d\'une même ligne : le résultat est sur la ligne suivante.'
ajouter('E2-cours-relation-de-pascal', modele(
    'Cours : reconnaître la relation de Pascal', N_PASC, 'TSPE-316', 1,
    [choix(r'Pour $0\leqslant k\leqslant n-1$, laquelle de ces égalités est la relation de Pascal ?',
           r'$\dbinom{n}{k}+\dbinom{n}{k+1}=\dbinom{n+1}{k+1}$',
           [r'$\dbinom{n}{k}\times\dbinom{n}{k+1}=\dbinom{n+1}{k+1}$',
            r'$\dbinom{n}{k}+\dbinom{n}{k+1}=\dbinom{n+1}{k}$',
            r'$\dbinom{n}{k}+\dbinom{n+1}{k}=\dbinom{n+1}{k+1}$'],
           [r'Exemple : $\dbinom{3}{1}+\dbinom{3}{2}=3+3=6=\dbinom{4}{2}$.',
            r'Deux coefficients voisins de la ligne $n$, d\'indices $k$ et $k+1$, donnent celui'
            r' d\'indice $k+1$ de la ligne $n+1$.'], H_E2),
     choix(r'Dans le triangle de Pascal, on ajoute $\dbinom{ {{n}} }{ {{k}} }$ et'
           r' $\dbinom{ {{n}} }{ {{eval:k+1}} }$. Quel coefficient obtient-on ?',
           r'$\dbinom{ {{eval:n+1}} }{ {{eval:k+1}} }$',
           [r'$\dbinom{ {{eval:n+1}} }{ {{k}} }$',
            r'$\dbinom{ {{eval:2*n}} }{ {{eval:2*k+1}} }$',
            r'$\dbinom{ {{n}} }{ {{eval:k+2}} }$'],
           [r'Relation de Pascal : $\dbinom{ {{n}} }{ {{k}} }+\dbinom{ {{n}} }{ {{eval:k+1}} }'
            r'=\textcolor{{{color:primary.0}}}{\dbinom{ {{eval:n+1}} }{ {{eval:k+1}} } }$.',
            r'Dans le triangle, c\'est la case de la ligne ${{eval:n+1}}$ sous'
            r' $\dbinom{ {{n}} }{ {{eval:k+1}} }$.'], H_E2,
           [var('n', '5..9'), var('k', '1..{{eval:n-3}}')])],
    specs_choix(0, 'Pascal', ['produit', 'indice du bas k', 'lignes mélangées'])
    + specs_choix(1, 'n+1 parmi k+1', ['n+1 parmi k', 'sommes des indices', 'même ligne'],
                  {'n': 6, 'k': 2}),
    'Relation de Pascal : la bonne égalité, la case du triangle qu\'elle donne',
    cours=True, delay=45))

# E3 — symétrie, TSPE-315
ajouter('E3-cours-symetrie-coefficients-binomiaux', modele(
    'Cours : symétrie des coefficients binomiaux', N_COEF, 'TSPE-315', 1,
    [choix(r'Pour $0\leqslant k\leqslant n$, à quoi est égal $\dbinom{n}{k}$ ?',
           r'$\dbinom{n}{n-k}$',
           [r'$\dbinom{k}{n}$', r'$\dbinom{n-k}{k}$', r'$\dbinom{n}{k-1}$'],
           [r'Exemple : $\dbinom{5}{2}=10=\dbinom{5}{3}$.',
            r'C\'est la symétrie : chaque ligne du triangle de Pascal se lit dans les deux sens.'],
           'Dans une ligne du triangle de Pascal, compare le début et la fin.'),
     choix(r'Pourquoi a-t-on $\dbinom{ {{n}} }{ {{k}} }=\dbinom{ {{n}} }{ {{eval:n-k}} }$ ?',
           r'choisir les ${{k}}$ éléments que l\'on prend, c\'est choisir les ${{eval:n-k}}$ que'
           r' l\'on laisse',
           [r'parce que ${{k}}+{{eval:n-k}}={{n}}$ et que l\'ordre ne compte pas',
            r'par la relation de Pascal',
            r'parce que ${{k}}!\,={{eval:n-k}}!$'],
           [r'À chaque partie à ${{k}}$ éléments correspond une seule partie à ${{eval:n-k}}$'
            r' éléments : son complémentaire.',
            r'Il y a donc autant des unes que des autres.'],
           'Quand on choisit une partie, que reste-t-il ?',
           [var('n', '8..12'), var('k', '2..3')])],
    specs_choix(0, 'n parmi n-k', ['indices inversés', 'n-k en haut', 'k-1'])
    + specs_choix(1, 'complémentaire', ['somme', 'Pascal', 'factorielles'], {'n': 10, 'k': 3}),
    'Symétrie des coefficients binomiaux : la formule et sa raison (complémentaire)',
    cours=True, delay=45))


# =============================================================================================
# F. Démonstration : somme des coefficients binomiaux, TSPE-320
# =============================================================================================

CONTEXTE_F1 = (r'Soit $n$ un entier naturel et $E$ un ensemble à $n$ éléments. On démontre par'
               r' dénombrement que $\displaystyle\sum_{k=0}^{n}\binom{n}{k}=2^n$, en comptant les'
               r' parties de $E$ de deux façons.')
M_F1_FACT = ('$n!$ compte les façons de ranger les éléments de $E$, pas ses parties.')
M_F1_CARRE = ('Pour chaque élément, deux possibilités : dans la partie ou non. Multiplie ces'
              ' possibilités.')
M_F1_TOUT = ('Une partie de $E$ peut avoir $n$ éléments : c\'est $E$ lui-même, qu\'il faut'
             ' compter aussi.')
M_F1_INDICE = '$k$ est l\'indice de la somme : la borne est le plus grand nombre d\'éléments possible.'
M_F1_VIDE = 'N\'oublie pas la partie vide, qui a $0$ élément.'
ORDRES['F1-3'] = ['3', '0', '1', '2']
ajouter('F1-demonstration-somme-des-coefficients-binomiaux', modele(
    'Démontrer que la somme des coefficients binomiaux vaut 2 puissance n', N_PART, 'TSPE-320', 2,
    [variation(CONTEXTE_F1 + '\n\nPremière façon : $E$ a $\\binom{n}{k}$ parties à $k$'
               ' éléments, et on regroupe les parties selon leur nombre $k$ d\'éléments.'
               ' Complète.\n\n'
               r'Nombre de parties de $E$ : $\displaystyle\sum_{k=0}^{?}\binom{n}{k}$',
               [case('n',
                     [erreur('n-1', M_F1_TOUT, 'E oublié'),
                      erreur('k', M_F1_INDICE, 'Indice de sommation')])],
               [r'Une partie de $E$ a au moins $0$ élément (la partie vide) et au plus $n$'
                r' (l\'ensemble $E$ lui-même) : $k$ va de $0$ à $\textcolor{{{color:primary.0}}}{n}$.',
                r'Ces groupes sont disjoints : par le principe additif, $E$ a'
                r' $\displaystyle\sum_{k=0}^{n}\binom{n}{k}$ parties.'],
               'Combien d\'éléments peut avoir, au plus, une partie de $E$ ?'),
     variation(CONTEXTE_F1 + '\n\nSeconde façon : on compte toutes les parties de $E$ d\'un'
               ' coup. Complète.\n\nNombre de parties de $E$ : $?$',
               [case('2^n',
                     [erreur('n!', M_F1_FACT, 'Permutations'),
                      erreur('n^2', M_F1_CARRE, 'n au carré'),
                      erreur('2n', M_F1_CARRE, 'Double')])],
               [r'Une partie est connue dès que l\'on sait, pour chacun des $n$ éléments, s\'il en'
                r' fait partie ou non : $2$ choix, $n$ fois.',
                r'$E$ a donc $2\times2\times\cdots\times2=\textcolor{{{color:primary.0}}}{2^n}$'
                r' parties. Avec la première façon : $\displaystyle\sum_{k=0}^{n}\binom{n}{k}=2^n$.'],
               'Pour chaque élément de $E$, combien de possibilités : dedans ou dehors ?'),
     variation(CONTEXTE_F1 + '\n\nOn vérifie sur $n=4$. Complète.\n\n'
               r'$\binom{4}{0}+\binom{4}{1}+\binom{4}{2}+\binom{4}{3}+\binom{4}{4}=?$',
               [case('16',
                     [erreur('15', M_F1_VIDE, 'Partie vide oubliée'),
                      erreur('8', M_F1_CARRE, 'Double')])],
               [r'Ligne $4$ du triangle de Pascal : $1+4+6+4+1=16$.',
                r'Et $2^4=\textcolor{{{color:primary.0}}}{16}$ : $\{a\,;b\,;c\,;d\}$ a bien $16$'
                r' parties, de la partie vide à l\'ensemble entier.'],
               'Lis la ligne $4$ du triangle de Pascal ; $\binom{4}{0}$ compte la partie vide.'),
     ranger(CONTEXTE_F1 + ' Remets les étapes de la démonstration dans l\'ordre.',
            [r'Pour $0\leqslant k\leqslant n$, $E$ a $\binom{n}{k}$ parties à $k$ éléments.',
             r'Toute partie de $E$ a entre $0$ et $n$ éléments, et ces groupes sont disjoints :'
             r' par le principe additif, $E$ a $\displaystyle\sum_{k=0}^{n}\binom{n}{k}$ parties.',
             r'D\'autre part, une partie de $E$ correspond à un mot binaire de longueur $n$ : $E$ a'
             r' $2^n$ parties.',
             r'On a compté le même ensemble de deux façons : $\displaystyle\sum_{k=0}^{n}'
             r'\binom{n}{k}=2^n$.'],
            ['On compte d\'abord les parties groupe par groupe, puis toutes d\'un coup.',
             'La conclusion égale les deux comptes.'],
            'Commence par les parties à $k$ éléments, finis par l\'égalité des deux comptes.')],
    [spec('Borne n', 0, 'n', 'correct'),
     spec('Erreur : n - 1', 0, 'n-1', 'incorrect', message=M_F1_TOUT),
     spec('Erreur : k', 0, 'k', 'incorrect', message=M_F1_INDICE),
     spec('2 puissance n', 1, '2^n', 'correct'),
     spec('Erreur : n!', 1, 'n!', 'incorrect', message=M_F1_FACT),
     spec('Erreur : n au carré', 1, 'n^2', 'incorrect', message=M_F1_CARRE),
     spec('Erreur : 2n', 1, '2n', 'incorrect', message=M_F1_CARRE),
     spec('16', 2, '16', 'correct'),
     spec('Puissance non calculée', 2, '2^4', 'bad_form', violations=['form']),
     spec('Erreur : partie vide oubliée', 2, '15', 'incorrect', message=M_F1_VIDE)]
    + specs_ranger(3, ORDRES['F1-3']),
    'Démonstration du cours : somme des n parmi k égale à 2 puissance n, en comptant les parties'
    ' de deux façons (étapes à compléter, étapes à ranger)', shared=COMBI, delay=90,
    sans_espaces=True))


# =============================================================================================
# G. Reconnaître les objets à dénombrer · Méthodes
# =============================================================================================

# G1 — « au moins un », TSPE-318
H_G1 = ('« Au moins un » réunit beaucoup de cas (un, deux, trois…). Son contraire, lui, n\'en a'
        ' qu\'un.')
CONTRAIRE = 'compter tous les {o}, puis retirer ceux qui n\'ont aucun {x}'
ajouter('G1-methode-au-moins-un', modele(
    'Méthode : dénombrer avec « au moins un »', N_PB, 'TSPE-318', 2,
    [choix(r'Une classe compte $12$ filles et $10$ garçons. On veut compter les comités de $4$'
           r' élèves qui comptent **au moins un garçon**. Sans calculer : quelle démarche suivre ?',
           CONTRAIRE.format(o='comités', x='garçon'),
           ['compter seulement les comités qui n\'ont aucun garçon',
            'choisir d\'abord un garçon, puis les $3$ autres élèves parmi les $21$ restants',
            'multiplier le nombre de garçons par le nombre de comités'],
           ['Le contraire de « au moins un garçon » est « aucun garçon » : des comités de $4$'
            ' filles.',
            r'Nombre cherché : $\dbinom{22}{4}-\dbinom{12}{4}$.',
            'Choisir d\'abord un garçon compte plusieurs fois un comité qui a deux garçons ou plus.'],
           H_G1),
     choix(r'Un code est formé de $4$ chiffres de $0$ à $9$, répétitions permises. On veut compter'
           r' les codes qui contiennent **au moins un $7$**. Sans calculer : quelle démarche'
           r' suivre ?',
           CONTRAIRE.format(o='codes', x='$7$'),
           ['compter seulement les codes qui n\'ont aucun $7$',
            'placer d\'abord un $7$ à l\'un des $4$ rangs, puis compléter avec $3$ chiffres'
            ' quelconques',
            'retirer $1$ au nombre total de codes'],
           ['Le contraire de « au moins un $7$ » est « aucun $7$ » : $9$ choix par chiffre.',
            r'Nombre cherché : $10^4-9^4$.',
            'Placer d\'abord un $7$ compte plusieurs fois le code $7777$, ou $7177$.'], H_G1),
     choix(r'On tire simultanément $5$ cartes d\'un jeu de $32$ cartes. On veut compter les mains'
           r' qui contiennent **au moins un as**. Sans calculer : quelle démarche suivre ?',
           CONTRAIRE.format(o='mains', x='as'),
           ['compter seulement les mains qui n\'ont aucun as',
            'choisir d\'abord un as, puis les $4$ autres cartes parmi les $31$ restantes',
            'compter les mains qui ont exactement un as'],
           ['Le contraire de « au moins un as » est « aucun as » : $5$ cartes parmi les $28$'
            ' autres.',
            r'Nombre cherché : $\dbinom{32}{5}-\dbinom{28}{5}$.',
            'Choisir d\'abord un as compte plusieurs fois les mains à deux as ou plus.'], H_G1)],
    specs_choix(0, 'contraire', ['aucun seulement', 'un garçon d\'abord', 'produit'])
    + specs_choix(1, 'contraire', ['aucun seulement', 'un 7 d\'abord', 'moins 1'])
    + specs_choix(2, 'contraire', ['aucun seulement', 'un as d\'abord', 'exactement un']),
    'Choisir la démarche sans calculer : « au moins un » se compte par le contraire',
    delay=60))

# G2 — « exactement », TSPE-318
H_G2 = ('On choisit séparément dans chaque groupe, et chaque choix d\'un groupe va avec chaque choix'
        ' de l\'autre.')
ajouter('G2-methode-exactement-k-produit-de-combinaisons', modele(
    'Méthode : dénombrer avec « exactement » dans deux groupes', N_PB, 'TSPE-318', 2,
    [choix(r'Un sac contient $6$ boules rouges et $4$ vertes. On tire simultanément $3$ boules.'
           r' Quel calcul donne le nombre de tirages avec **exactement $2$ rouges** ?',
           r'$\dbinom{6}{2}\times\dbinom{4}{1}$',
           [r'$\dbinom{6}{2}+\dbinom{4}{1}$', r'$\dbinom{10}{3}$', r'$\dbinom{6}{2}$'],
           [r'Exactement $2$ rouges parmi $3$ boules : $2$ rouges parmi $6$, et $1$ verte parmi $4$.',
            r'Chaque paire de rouges va avec chaque verte : principe multiplicatif,'
            r' $\dbinom{6}{2}\times\dbinom{4}{1}$.'], H_G2),
     choix(r'Un club compte $8$ filles et $7$ garçons. On forme un bureau de $5$ membres. Quel'
           r' calcul donne le nombre de bureaux avec **exactement $3$ filles** ?',
           r'$\dbinom{8}{3}\times\dbinom{7}{2}$',
           [r'$\dbinom{8}{3}+\dbinom{7}{2}$', r'$\dbinom{15}{5}$',
            r'$\dbinom{8}{3}\times\dbinom{7}{5}$'],
           [r'$3$ filles parmi $8$, et donc $5-3=2$ garçons parmi $7$.',
            r'Principe multiplicatif : $\dbinom{8}{3}\times\dbinom{7}{2}$.'], H_G2)],
    specs_choix(0, 'produit', ['somme', 'tous les tirages', 'rouges seules'])
    + specs_choix(1, 'produit', ['somme', 'tous les bureaux', '5 garçons']),
    'Choisir le calcul sans le faire : exactement k dans un groupe = produit de deux combinaisons',
    delay=60))

# G3 — quelle représentation, TSPE-317
ARBRE = 'un arbre'
TABLEAU = 'un tableau à double entrée'
DIAGRAMME = 'un diagramme de deux ensembles qui se chevauchent'
LISTE = 'une liste de tous les cas, sans organisation'
ajouter('G3-methode-arbre-tableau-ou-diagramme', modele(
    'Méthode : choisir un arbre, un tableau ou un diagramme', N_PB, 'TSPE-317', 1,
    [choix(r'Un menu propose $3$ entrées, $4$ plats et $2$ desserts. On veut représenter tous les'
           r' repas possibles (une entrée, puis un plat, puis un dessert). Quelle représentation'
           r' choisir ?', ARBRE, [TABLEAU, DIAGRAMME, LISTE],
           ['Trois choix **successifs** : un arbre à trois niveaux.',
            r'Il a $3\times4\times2=24$ chemins, un par repas.'],
           'Combien de choix fait-on, et l\'un après l\'autre ?'),
     choix(r'On répartit les $200$ élèves d\'un lycée selon leur niveau (seconde, première,'
           r' terminale) et selon qu\'ils sont demi-pensionnaires ou non. Quelle représentation'
           r' choisir ?', TABLEAU, [ARBRE, DIAGRAMME, LISTE],
           ['Deux **critères** croisés, chacun avec ses modalités : un tableau à double entrée,'
            ' une ligne par niveau, une colonne par régime.',
            'Les totaux des lignes et des colonnes s\'y lisent.'],
           'Combien de critères classent chaque élève ?'),
     choix(r'Dans un club, $30$ membres font du tennis, $20$ de la natation, et $8$ font les deux.'
           r' Quelle représentation choisir pour compter les membres ?', DIAGRAMME,
           [ARBRE, TABLEAU, LISTE],
           ['Deux ensembles qui **se chevauchent** : un diagramme, avec la zone commune de $8$.',
            r'On y lit $30+20-8=42$ membres qui font au moins un des deux sports.'],
           'Certains membres sont-ils dans les deux groupes ?')],
    specs_choix(0, 'arbre', ['tableau', 'diagramme', 'liste'])
    + specs_choix(1, 'tableau', ['arbre', 'diagramme', 'liste'])
    + specs_choix(2, 'diagramme', ['arbre', 'tableau', 'liste']),
    'Choisir la représentation : arbre (choix successifs), tableau (deux critères), diagramme'
    ' (ensembles qui se chevauchent)', delay=45))


# =============================================================================================
# H. Dénombrer en situation · Problèmes, TSPE-319
# =============================================================================================

# H1 — informatique
M_H1_DOUBLE = ('Chaque bit a $2$ valeurs, et ces choix se multiplient : $2\\times2\\times\\cdots$,'
               ' pas $2+2+\\cdots$.')
M_H1_CARRE = 'Ce n\'est pas le nombre de bits qui est élevé au carré : $2$ choix, autant de fois que de bits.'
M_H1_FOIS = ('Les choix de chaque caractère se multiplient : $36\\times36\\times\\cdots$, pas'
             ' $36+36+\\cdots$.')
M_H1_COMB = ('L\'ordre des caractères compte et un caractère peut revenir : ce sont des'
             ' $k$-uplets, pas des combinaisons.')
M_H1_SANS = 'Tu as compté les mots de passe sans aucun chiffre : retire-les du total.'
M_H1_PLACE = ('Placer d\'abord un chiffre compte plusieurs fois les mots de passe à plusieurs'
              ' chiffres : passe par le contraire.')
M_H1_CHIF = 'Il suffit d\'un chiffre : les autres caractères peuvent être des lettres.'
ajouter('H1-probleme-denombrer-en-informatique', modele(
    'Dénombrer en informatique : mots binaires et mots de passe', N_PB, 'TSPE-319', 2,
    [variation(r'Un mot binaire est une suite de ${{n}}$ bits, chacun égal à $0$ ou à $1$.'
               '\n\nCombien y a-t-il de mots binaires de ${{n}}$ bits ?\n\n$?$',
               [case('{{eval:2^n}}',
                     [erreur('{{eval:2*n}}', M_H1_DOUBLE, 'Addition'),
                      erreur('{{eval:n^2}}', M_H1_CARRE, 'n au carré')])],
               [r'Un mot binaire est un ${{n}}$-uplet de l\'ensemble $\{0\,;1\}$.',
                r'Il y en a $2^{ {{n}} }=\textcolor{{{color:primary.0}}}{ {{eval:2^n}} }$.'],
               'Pour chaque bit, combien de valeurs possibles ?', [var('n', '6..10')]),
     variation(r'Un mot de passe est formé de ${{k}}$ caractères, chacun choisi parmi les $26$'
               r' lettres minuscules et les $10$ chiffres ; un caractère peut revenir.'
               '\n\nCombien y a-t-il de mots de passe ?\n\n$?$',
               [case('{{eval:36^k}}',
                     [erreur('{{eval:36*k}}', M_H1_FOIS, 'Addition'),
                      erreur('{{eval:binom(36,k)}}', M_H1_COMB, 'Combinaisons')])],
               [r'$26+10=36$ caractères possibles pour chaque rang (principe additif).',
                r'Un mot de passe est un ${{k}}$-uplet : $36^{ {{k}} }'
                r'=\textcolor{{{color:primary.0}}}{ {{eval:36^k}} }$.'],
               'Combien de caractères possibles à chaque rang ?', [var('k', '3..4')]),
     variation(r'Un mot de passe est formé de ${{k}}$ caractères, chacun choisi parmi les $26$'
               r' lettres minuscules et les $10$ chiffres ; un caractère peut revenir.'
               '\n\nCombien de mots de passe contiennent **au moins un chiffre** ?\n\n$?$',
               [case('{{eval:36^k-26^k}}',
                     [erreur('{{eval:26^k}}', M_H1_SANS, 'Sans chiffre'),
                      erreur('{{eval:k*10*36^(k-1)}}', M_H1_PLACE, 'Chiffre placé d\'abord'),
                      erreur('{{eval:10^k}}', M_H1_CHIF, 'Que des chiffres')])],
               [r'Il y a $36^{ {{k}} }$ mots de passe, dont $26^{ {{k}} }$ sans aucun chiffre.',
                r'Au moins un chiffre : $36^{ {{k}} }-26^{ {{k}} }'
                r'=\textcolor{{{color:primary.0}}}{ {{eval:36^k-26^k}} }$.'],
               'Quel est le contraire de « au moins un chiffre » ?', [var('k', '3..4')])],
    [spec('v0 : n = 8 → 256', 0, '256', 'correct', {'n': 8}),
     spec('Non calculé : 2^8', 0, '2^8', 'bad_form', {'n': 8}, violations=['form']),
     spec('Erreur : 2 × 8', 0, '16', 'incorrect', {'n': 8}, M_H1_DOUBLE),
     spec('Erreur : 8²', 0, '64', 'incorrect', {'n': 8}, M_H1_CARRE),
     spec('v1 : k = 3 → 46656', 1, '46656', 'correct', {'k': 3}),
     spec('Non calculé : 36^3', 1, '36^3', 'bad_form', {'k': 3}, violations=['form']),
     spec('Erreur : 36 × 3', 1, '108', 'incorrect', {'k': 3}, M_H1_FOIS),
     spec('Erreur : combinaisons', 1, '7140', 'incorrect', {'k': 3}, M_H1_COMB),
     spec('v2 : k = 3 → 29080', 2, '29080', 'correct', {'k': 3}),
     spec('Non calculé : 36^3 - 26^3', 2, '36^3-26^3', 'bad_form', {'k': 3}, violations=['form']),
     spec('Erreur : sans chiffre', 2, '17576', 'incorrect', {'k': 3}, M_H1_SANS),
     spec('Erreur : chiffre placé d\'abord', 2, '38880', 'incorrect', {'k': 3}, M_H1_PLACE),
     spec('Erreur : que des chiffres', 2, '1000', 'incorrect', {'k': 3}, M_H1_CHIF)],
    'Dénombrer en informatique : mots binaires, mots de passe, mots de passe avec au moins un'
    ' chiffre', shared=COMBI, delay=90, sans_espaces=True))

# H2 — génétique
M_H2_FOIS = ('Les choix des bases se multiplient : $4\\times4\\times\\cdots$, pas'
             ' $4+4+\\cdots$.')
M_H2_INV = 'C\'est $4$ choix par base, autant de fois qu\'il y a de bases : $4$ est la base de la puissance.'
M_H2_LIBRE = 'La première base est imposée : il ne reste à choisir que les autres.'
M_H2_SANSA = 'Les autres bases peuvent elles aussi être $A$ : $4$ choix pour chacune.'
ajouter('H2-probleme-denombrer-en-genetique', modele(
    'Dénombrer en génétique : séquences de bases', N_PB, 'TSPE-319', 2,
    [variation(r'Un brin d\'ADN est une suite de bases, chacune choisie parmi $A$, $C$, $G$ et $T$.'
               '\n\nCombien y a-t-il de séquences de ${{k}}$ bases ?\n\n$?$',
               [case('{{eval:4^k}}',
                     [erreur('{{eval:4*k}}', M_H2_FOIS, 'Addition'),
                      erreur('{{eval:k^4}}', M_H2_INV, 'Puissance inversée')])],
               [r'Une séquence est un ${{k}}$-uplet de $\{A\,;C\,;G\,;T\}$.',
                r'Il y en a $4^{ {{k}} }=\textcolor{{{color:primary.0}}}{ {{eval:4^k}} }$.'],
               'Pour chaque base de la séquence, combien de choix ?', [var('k', '3|5|6')]),
     variation(r'Un brin d\'ADN est une suite de bases, chacune choisie parmi $A$, $C$, $G$ et $T$.'
               '\n\nCombien de séquences de ${{k}}$ bases commencent par $A$ ?\n\n$?$',
               [case('{{eval:4^(k-1)}}',
                     [erreur('{{eval:4^k}}', M_H2_LIBRE, 'Première base libre'),
                      erreur('{{eval:3^(k-1)}}', M_H2_SANSA, 'A interdit ensuite')])],
               [r'La première base est $A$ : $1$ choix. Les ${{eval:k-1}}$ suivantes : $4$ choix'
                r' chacune.',
                r'$1\times4^{ {{eval:k-1}} }=\textcolor{{{color:primary.0}}}{ {{eval:4^(k-1)}} }$.'],
               'Combien de choix pour la première base ? et pour chacune des suivantes ?',
               [var('k', '4..7')])],
    [spec('v0 : k = 3 → 64', 0, '64', 'correct', {'k': 3}),
     spec('Non calculé : 4^3', 0, '4^3', 'bad_form', {'k': 3}, violations=['form']),
     spec('Erreur : 4 × 3', 0, '12', 'incorrect', {'k': 3}, M_H2_FOIS),
     spec('Erreur : 3⁴', 0, '81', 'incorrect', {'k': 3}, M_H2_INV),
     spec('v1 : k = 5 → 256', 1, '256', 'correct', {'k': 5}),
     spec('Erreur : première base libre', 1, '1024', 'incorrect', {'k': 5}, M_H2_LIBRE),
     spec('Erreur : A interdit ensuite', 1, '81', 'incorrect', {'k': 5}, M_H2_SANSA)],
    'Dénombrer en génétique : séquences de bases, séquences qui commencent par une base imposée',
    delay=60, sans_espaces=True))

# H3 — jeux
M_H3_ORDRE = 'En aller simple, le match entre deux équipes se joue une fois : l\'ordre ne compte pas.'
M_H3_SOI = 'Une équipe ne joue pas contre elle-même.'
M_H3_RETOUR = ('En aller-retour, chaque paire d\'équipes joue deux matchs : l\'ordre (qui reçoit)'
               ' compte.')
M_H3_SOMME = ('Chaque paire de rois va avec chaque choix des $3$ autres cartes : on multiplie, on'
              ' n\'ajoute pas.')
M_H3_ROIS = ('Exactement deux rois : les $3$ autres cartes ne doivent pas être des rois, il faut'
             ' les prendre parmi les cartes qui ne sont pas des rois.')
M_H3_TOUT = 'Tu as compté toutes les mains : garde seulement celles qui ont exactement deux rois.'
ajouter('H3-probleme-denombrer-dans-les-jeux', modele(
    'Dénombrer dans les jeux : tournois et mains de cartes', N_PB, 'TSPE-319', 2,
    [variation(r'${{n}}$ équipes disputent un tournoi : chaque équipe rencontre une fois chacune'
               r' des autres (aller simple).'
               '\n\nCombien de matchs sont joués ?\n\n$?$',
               [case('{{eval:binom(n,2)}}',
                     [erreur('{{eval:n*(n-1)}}', M_H3_ORDRE, 'Ordre compté'),
                      erreur('{{eval:n^2}}', M_H3_SOI, 'n au carré')])],
               [r'Un match est une paire d\'équipes : une partie à $2$ éléments.',
                r'Il y en a $\dbinom{ {{n}} }{2}=\dfrac{ {{n}}\times{{eval:n-1}} }{2}'
                r'=\textcolor{{{color:primary.0}}}{ {{eval:binom(n,2)}} }$.'],
               'Le match « A contre B » et le match « B contre A » sont-ils différents ici ?',
               [var('n', '6..12')]),
     variation(r'${{n}}$ équipes disputent un championnat en aller-retour : chaque équipe reçoit'
               r' une fois chacune des autres.'
               '\n\nCombien de matchs sont joués ?\n\n$?$',
               [case('{{eval:n*(n-1)}}',
                     [erreur('{{eval:binom(n,2)}}', M_H3_RETOUR, 'Aller simple'),
                      erreur('{{eval:n^2}}', M_H3_SOI, 'n au carré')])],
               [r'Un match est un couple (équipe qui reçoit ; équipe reçue) de deux équipes'
                r' distinctes.',
                r'Il y en a ${{n}}\times{{eval:n-1}}=\textcolor{{{color:primary.0}}}'
                r'{ {{eval:n*(n-1)}} }$.'],
               'Ici, « A reçoit B » et « B reçoit A » sont deux matchs différents.',
               [var('n', '6..12')]),
     variation(r'On tire simultanément $5$ cartes d\'un jeu de ${{N}}$ cartes, qui contient $4$'
               r' rois.'
               '\n\nCombien de mains contiennent **exactement deux rois** ?\n\n$?$',
               [case('{{eval:6*binom(N-4,3)}}',
                     [erreur('{{eval:6+binom(N-4,3)}}', M_H3_SOMME, 'Somme'),
                      erreur('{{eval:6*binom(N-2,3)}}', M_H3_ROIS, 'Rois parmi les autres'),
                      erreur('{{eval:binom(N,5)}}', M_H3_TOUT, 'Toutes les mains')])],
               [r'Deux rois parmi $4$ : $\dbinom{4}{2}=6$. Trois autres cartes parmi les'
                r' ${{eval:N-4}}$ qui ne sont pas des rois : $\dbinom{ {{eval:N-4}} }{3}'
                r'={{eval:binom(N-4,3)}}$.',
                r'Principe multiplicatif : $6\times{{eval:binom(N-4,3)}}'
                r'=\textcolor{{{color:primary.0}}}{ {{eval:6*binom(N-4,3)}} }$.'],
               'Choisis séparément les rois, puis les cartes qui ne sont pas des rois.',
               [var('N', '32|52')])],
    [spec('v0 : n = 8 → 28', 0, '28', 'correct', {'n': 8}),
     spec('Notation combinatoire', 0, r'\binom{8}{2}', 'correct', {'n': 8}),
     spec('Erreur : ordre compté', 0, '56', 'incorrect', {'n': 8}, M_H3_ORDRE),
     spec('Erreur : n²', 0, '64', 'incorrect', {'n': 8}, M_H3_SOI),
     spec('v1 : n = 8 → 56', 1, '56', 'correct', {'n': 8}),
     spec('Erreur : aller simple', 1, '28', 'incorrect', {'n': 8}, M_H3_RETOUR),
     spec('Erreur : n²', 1, '64', 'incorrect', {'n': 8}, M_H3_SOI),
     spec('v2 : N = 32 → 19656', 2, '19656', 'correct', {'N': 32}),
     spec('Notation combinatoire', 2, r'\binom{4}{2}\times\binom{28}{3}', 'correct', {'N': 32}),
     spec('Erreur : somme', 2, '3282', 'incorrect', {'N': 32}, M_H3_SOMME),
     spec('Erreur : autres cartes parmi 30', 2, '24360', 'incorrect', {'N': 32}, M_H3_ROIS),
     spec('Erreur : toutes les mains', 2, '201376', 'incorrect', {'N': 32}, M_H3_TOUT)],
    'Dénombrer dans les jeux : matchs aller simple et aller-retour, mains avec exactement deux'
    ' rois', shared=COMBI, delay=90, sans_espaces=True))


def sans_barre(x):
    """`\\'` des chaînes brutes → apostrophe simple (la page de relecture montrait la barre)."""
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
