"""Écrit les questions de cours des groupes A, B, C du chantier bilan-chapitre (1re spé,
partie « Probabilités conditionnelles ») dans scripts/questions/1spe-bilan-chapitre-cours-probas/.

Phase 0 validée par David le 2026-12-01 (docs/archive/wip/bilan-chapitre-progress.md, section « Lot des
modèles : phase 0 ») :
- A. Probabilité conditionnelle · Cours : A1 à A6 (points de 2de 2-390, 2-396, 2-400) ;
- B. Arbres pondérés et probabilités totales · Cours : B1 à B5 (2-398, 2-399, 1SPE-337, 2-400) ;
- C. Indépendance · Cours : C1 à C4 (1SPE-336, 1SPE-424).

Écart à la phase 0 : la carte « énonce la définition » prévue dans A1 est un modèle à part (A1b) :
le marqueur « carte de cours » (`options.courseCard`, non évaluable) vaut pour le modèle entier, il
ne peut pas cohabiter avec les variations évaluables de A1.

Toutes portent le marqueur « question de cours » (`options.courseQuestion`). Formes (comme le lot
cours-suites) : case choix mélangée, la bonne proposition écrite en premier (index 0) ; vrai/faux
en `melanger: non` (Vrai = 0, Faux = 1) ; plusieurs réponses (`plusieurs: oui`) : indices d'origine
triés, séparés par `;` ; case d'écriture mathématique avec erreurs prévues (spec `incorrect` qui
nomme chaque message). Un coup de pouce par variation, jamais la réponse.

Rangement : nœud DU point (vérifié en base prod le 2026-12-01).

Pièges : messages d'erreurs prévues sans `P(A)` (la résolution le réécrit en `P \\left( A \\right)`,
la spec comparerait le message réécrit) ; pas de `cleanCoefficients`.

Usage : python3 docs/wip/questions/bilan-chapitre-cours-probas.py scripts/questions/1spe-bilan-chapitre-cours-probas
"""
import json
import os
import sys
from fractions import Fraction as Fr

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
REPONSE = 'Réponds par une fraction irréductible ou par un nombre décimal exact.'

NOEUD_PC = 'Probabilités > Probabilités conditionnelles'
NOEUD_TC = NOEUD_PC + ' > tableaux croisés'
NOEUD_ARBRES = NOEUD_PC + ' > arbres pondérés'
NOEUD_INV = NOEUD_PC + ' > inversion du conditionnement'
NOEUD_TOT = NOEUD_PC + ' > probabilités totales'
NOEUD_IND = NOEUD_PC + ' > indépendance'


# ---------------------------------------------------------------------------------------------
# Briques
# ---------------------------------------------------------------------------------------------


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def modele(title, noeud, point, level, variations, specs, description, carte=False,
           decimaux=False):
    options = {'courseQuestion': True}
    if carte:
        options['courseCard'] = True
    if decimaux:
        options['constraints'] = {'spaces': 'off'}
    shared = {'blankDefaults': {'acceptDecimal': True}} if decimaux else {}
    return {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
            'description': description, 'grades': ['2'] if point.startswith('2-') else ['1_SPE'], 'level': level, 'delay': 30,
            'status': 'draft', 'options': options, 'shared': shared, 'variations': variations,
            'testSpecs': specs}


def carte(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': variables or [],
            'conditions': conditions or [], 'blanks': [{'expectedAnswer': '0'}],
            'correction': {'steps': steps}, 'hint': hint}


def plusieurs(enonce, propositions, bonnes, steps, hint):
    bloc = ('\n\n```choix\nplusieurs: oui\n' + ''.join('- ' + l + '\n' for l in propositions)
            + '```')
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': ';'.join(str(b) for b in bonnes)}],
            'correction': {'steps': steps}, 'hint': hint}


def vrai_faux(affirmation, vrai, steps, hint, variables=None):
    return {'statement': affirmation + VRAI_FAUX, 'variables': variables or [],
            'conditions': [], 'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
            'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(enonce, attendue, erreurs, steps, hint, variables, conditions=None):
    blank = {'expectedAnswer': attendue}
    if erreurs:
        blank['expectedErrors'] = erreurs
    return {'statement': enonce, 'variables': variables, 'conditions': conditions or [],
            'blanks': [blank], 'correction': {'steps': steps}, 'hint': hint}


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct'),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect')]


def dec(x):
    """Décimal exact en LaTeX d'élève (virgule)."""
    x = Fr(x)
    for n in range(0, 9):
        if (x * 10 ** n).denominator == 1:
            s = str(abs((x * 10 ** n).numerator)).rjust(n + 1, '0')
            ent, frac = s[:len(s) - n], s[len(s) - n:]
            return ('-' if x < 0 else '') + ent + ('{,}' + frac if n else '')
    raise ValueError(x)


def fr(x):
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    return '\\frac{' + str(x.numerator) + '}{' + str(x.denominator) + '}'


def arbre(a, b, c, manque=None):
    """Arbre A / Ā puis B / B̄ ; a, b, c = noms des variables (dixièmes) ; `manque` = branche
    remplacée par « ? »."""
    lignes = [('A', '0.{{' + a + '}}'), ('  B', '0.{{' + b + '}}'),
              ('  \\overline{B}', '0.{{eval:10-' + b + '}}'),
              ('\\overline{A}', '0.{{eval:10-' + a + '}}'), ('  B', '0.{{' + c + '}}'),
              ('  \\overline{B}', '0.{{eval:10-' + c + '}}')]
    corps = ''
    for k, (nom, p) in enumerate(lignes):
        corps += nom + ':' + ('?' if k == manque else p) + '\n'
    return '\n\n```probtree\n' + corps + '```\n\n'


ARBRE = arbre('a', 'b', 'c')
V_ABC = [var('a', '2..8'), var('b', '1..9'), var('c', '1..9')]

MODELES = []

# =============================================================================================
# A. Probabilité conditionnelle · Cours
# =============================================================================================

# A1 — définition, 2-390
H_DEF = 'Dans $P_A(B)$, l\'évènement écrit en indice est celui que l\'on sait réalisé.'
MODELES.append(('A1-cours-definition-probabilite-conditionnelle', modele(
    'Cours : définition de la probabilité conditionnelle', NOEUD_PC, '2-390', 1,
    [choix('Soit $A$ et $B$ deux évènements, avec $P(A)\\neq0$. La probabilité de $B$ sachant'
           ' $A$ est :', '$P_A(B)=\\dfrac{P(A\\cap B)}{P(A)}$',
           ['$P_A(B)=\\dfrac{P(A\\cap B)}{P(B)}$', '$P_A(B)=P(A)\\times P(B)$',
            '$P_A(B)=\\dfrac{P(A)}{P(A\\cap B)}$'],
           ['On se place parmi les issues de $A$ : on divise la probabilité de $A\\cap B$ par'
            ' celle de $A$, $P_A(B)=\\dfrac{P(A\\cap B)}{P(A)}$.'],
           H_DEF + ' On divise par la probabilité de cet évènement.'),
     choix('La probabilité conditionnelle $P_A(B)$ n\'est définie que si :', '$P(A)\\neq0$',
           ['$P(B)\\neq0$', '$A$ et $B$ sont indépendants', '$P(A\\cap B)\\neq0$'],
           ['Dans $P_A(B)=\\dfrac{P(A\\cap B)}{P(A)}$, on divise par $P(A)$ : il faut'
            ' $P(A)\\neq0$.'],
           'Regarde le dénominateur de la formule qui définit $P_A(B)$.'),
     choix('Dans la notation $P_A(B)$, l\'évènement que l\'on sait réalisé est :', '$A$',
           ['$B$', '$A\\cap B$', '$\\overline{A}$'],
           ['$P_A(B)$ se lit « probabilité de $B$ sachant $A$ » : $A$ est réalisé, on cherche'
            ' la probabilité de $B$.'],
           'Lis la notation à voix haute : « probabilité de … sachant … ».')],
    specs_choix(0, 'quotient par P(A)', ['quotient par P(B)', 'produit', 'quotient à l\'envers'])
    + specs_choix(1, 'P(A) non nulle', ['P(B) non nulle', 'indépendance', 'intersection'])
    + specs_choix(2, 'A', ['B', 'intersection', 'contraire']),
    'Question de cours : formule de P_A(B), condition P(A) ≠ 0, lecture de la notation')))

# A1b — carte de la définition, 2-390
VERSO_DEF = [
    'Soit $A$ et $B$ deux évènements, avec $P(A)\\neq0$. La **probabilité de $B$ sachant $A$**'
    ' est\n\n$$P_A(B)=\\dfrac{P(A\\cap B)}{P(A)}.$$\n\nC\'est la probabilité que $B$ soit'
    ' réalisé quand on sait que $A$ l\'est.']
MODELES.append(('A1b-cours-carte-definition-probabilite-conditionnelle', modele(
    'Cours : énoncer la définition de la probabilité conditionnelle', NOEUD_PC, '2-390', 1,
    [carte('Énonce la définition de la probabilité de $B$ sachant $A$.', VERSO_DEF,
           'Pense à la condition sur $A$, puis à la formule avec $A\\cap B$.'),
     carte('Que signifie la notation $P_A(B)$, et comment la calcule-t-on ?', VERSO_DEF,
           'Dis d\'abord quel évènement est supposé réalisé.')],
    [], 'Carte de cours : définition de P_A(B)', carte=True)))

# A2 — « et », « parmi », « sachant », 2-400
CTX_FG = ('Dans un lycée, on choisit un élève au hasard. On note $F$ l\'évènement « l\'élève est'
          ' une fille » et $G$ l\'évènement « l\'élève est gaucher ».\n\n')
H_PHRASE = ('« Et » se traduit par une intersection ; « parmi les… » ou « sachant que… » désigne'
            ' l\'évènement que l\'on sait réalisé, écrit en indice.')
MODELES.append(('A2-cours-et-parmi-sachant', modele(
    'Cours : « et », « parmi », « sachant »', NOEUD_INV, '2-400', 2,
    [choix(CTX_FG + 'La probabilité que l\'élève soit une fille gauchère s\'écrit :',
           '$P(F\\cap G)$', ['$P_F(G)$', '$P_G(F)$', '$P(G)$'],
           ['L\'élève est une fille **et** il est gaucher : c\'est $P(F\\cap G)$.'], H_PHRASE),
     choix(CTX_FG + 'La proportion de gauchers **parmi les filles** s\'écrit :', '$P_F(G)$',
           ['$P_G(F)$', '$P(F\\cap G)$', '$P(G)$'],
           ['On se place parmi les filles ($F$ est réalisé) et on cherche la probabilité d\'être'
            ' gaucher : $P_F(G)$.'], H_PHRASE),
     choix(CTX_FG + 'Sachant que l\'élève est gaucher, la probabilité que ce soit une fille'
           ' s\'écrit :', '$P_G(F)$', ['$P_F(G)$', '$P(F\\cap G)$', '$P(F)$'],
           ['On sait que $G$ est réalisé, on cherche la probabilité de $F$ : $P_G(F)$.'],
           H_PHRASE),
     choix('On fait passer un test de dépistage à une personne choisie au hasard. On note $M$'
           ' l\'évènement « la personne est malade » et $T$ l\'évènement « le test est'
           ' positif ».\n\nLa probabilité qu\'une personne dont le test est positif soit malade'
           ' s\'écrit :', '$P_T(M)$', ['$P_M(T)$', '$P(M\\cap T)$', '$P(T)$'],
           ['On sait que le test est positif ($T$ est réalisé), on cherche la probabilité'
            ' d\'être malade : $P_T(M)$. Ne pas confondre avec $P_M(T)$, la probabilité que le'
            ' test soit positif chez un malade.'], H_PHRASE)],
    specs_choix(0, 'intersection', ['F sachant… inversé', 'G sachant', 'G seul'])
    + specs_choix(1, 'P_F(G)', ['inversée', 'intersection', 'G seul'])
    + specs_choix(2, 'P_G(F)', ['inversée', 'intersection', 'F seul'])
    + specs_choix(3, 'P_T(M)', ['inversée (faux positifs)', 'intersection', 'T seul']),
    'Question de cours : traduire « et », « parmi », « sachant » en notations')))

# A3 — tableau croisé, 2-396
H_TC = ('Pour $P_X(Y)$, on se place dans la ligne ou la colonne de $X$ : le total de $X$ va au'
        ' dénominateur.')
TABLEAU = ('| | Demi-pensionnaire ($D$) | Externe ($\\overline{D}$) | Total |\n|---|---|---|---|\n'
           '| Fille ($F$) | ${{a}}$ | ${{b}}$ | ${{eval:a+b}}$ |\n'
           '| Garçon ($\\overline{F}$) | ${{c}}$ | ${{d}}$ | ${{eval:c+d}}$ |\n'
           '| Total | ${{eval:a+c}}$ | ${{eval:b+d}}$ | ${{eval:a+b+c+d}}$ |\n\n')
CTX_TC = ('On choisit un élève au hasard dans le tableau d\'effectifs suivant.\n\n' + TABLEAU)
V_TC = [var('a', '10..30'), var('b', '5..25'), var('c', '5..25'), var('d', '5..25')]
COND_TC = ['b != c', 'a+b != b+d', 'a+c != b+d']
MODELES.append(('A3-cours-probabilite-conditionnelle-tableau-croise', modele(
    'Cours : probabilité conditionnelle dans un tableau croisé', NOEUD_TC, '2-396', 1,
    [choix('Dans un tableau croisé d\'effectifs, on note $n(A)$, $n(B)$ et $n(A\\cap B)$ les'
           ' effectifs de $A$, de $B$ et de $A\\cap B$, et $N$ l\'effectif total. On choisit un'
           ' individu au hasard. Alors $P_A(B)$ est égal à :', '$\\dfrac{n(A\\cap B)}{n(A)}$',
           ['$\\dfrac{n(A\\cap B)}{N}$', '$\\dfrac{n(A\\cap B)}{n(B)}$', '$\\dfrac{n(A)}{N}$'],
           ['On se place parmi les individus de $A$ : $P_A(B)=\\dfrac{n(A\\cap B)}{n(A)}$.'],
           H_TC),
     choix(CTX_TC + '$P_F(D)$ est égal à :', '$\\dfrac{ {{a}} }{ {{eval:a+b}} }$',
           ['$\\dfrac{ {{a}} }{ {{eval:a+b+c+d}} }$', '$\\dfrac{ {{a}} }{ {{eval:a+c}} }$',
            '$\\dfrac{ {{eval:a+c}} }{ {{eval:a+b+c+d}} }$'],
           ['Parmi les ${{eval:a+b}}$ filles, ${{a}}$ sont demi-pensionnaires :'
            ' $P_F(D)=\\dfrac{ {{a}} }{ {{eval:a+b}} }$.'],
           H_TC, V_TC, COND_TC),
     choix(CTX_TC + '$P_D(F)$ est égal à :', '$\\dfrac{ {{a}} }{ {{eval:a+c}} }$',
           ['$\\dfrac{ {{a}} }{ {{eval:a+b+c+d}} }$', '$\\dfrac{ {{a}} }{ {{eval:a+b}} }$',
            '$\\dfrac{ {{eval:a+b}} }{ {{eval:a+b+c+d}} }$'],
           ['Parmi les ${{eval:a+c}}$ demi-pensionnaires, ${{a}}$ sont des filles :'
            ' $P_D(F)=\\dfrac{ {{a}} }{ {{eval:a+c}} }$.'],
           H_TC, V_TC, COND_TC)],
    specs_choix(0, 'n(A∩B)/n(A)', ['sur le total', 'sur n(B)', 'P(A)'])
    + specs_choix(1, 'a/(a+b)', ['sur le total', 'sur la colonne', 'P(D)'],
                  {'a': 12, 'b': 8, 'c': 10, 'd': 15})
    + specs_choix(2, 'a/(a+c)', ['sur le total', 'sur la ligne', 'P(F)'],
                  {'a': 12, 'b': 8, 'c': 10, 'd': 15}),
    'Question de cours : quelle division donne une probabilité conditionnelle dans un tableau')))

# A4 — formule du produit, 2-390
H_PROD = 'Pars de la définition $P_A(B)=\\dfrac{P(A\\cap B)}{P(A)}$ et isole $P(A\\cap B)$.'
MODELES.append(('A4-cours-formule-du-produit', modele(
    'Cours : formule du produit', NOEUD_PC, '2-390', 1,
    [choix('Soit $A$ et $B$ deux évènements, avec $P(A)\\neq0$. Alors $P(A\\cap B)$ est égal'
           ' à :', '$P(A)\\times P_A(B)$',
           ['$P(A)+P_A(B)$', '$\\dfrac{P_A(B)}{P(A)}$', '$P(B)\\times P_A(B)$'],
           ['De $P_A(B)=\\dfrac{P(A\\cap B)}{P(A)}$, on tire $P(A\\cap B)=P(A)\\times P_A(B)$.'],
           H_PROD),
     vrai_faux('Si $P(B)\\neq0$, alors $P(A\\cap B)=P(B)\\times P_B(A)$.', True,
               [' : c\'est la formule du produit, où l\'on conditionne par $B$ au lieu de $A$.'],
               'Écris la définition de $P_B(A)$ et isole $P(A\\cap B)$.'),
     vrai_faux('Pour tous évènements $A$ et $B$, $P(A\\cap B)=P(A)\\times P(B)$.', False,
               [' : cette égalité n\'est vraie que si $A$ et $B$ sont **indépendants**. En'
                ' général, $P(A\\cap B)=P(A)\\times P_A(B)$.'],
               'Pense à deux évènements incompatibles de probabilités non nulles.'),
     vrai_faux('Si $P(A)\\neq0$, alors $P(A\\cap B)=P_A(B)\\times P(B)$.', False,
               [' : on multiplie $P_A(B)$ par la probabilité de l\'évènement **sachant'
                ' lequel** on conditionne : $P(A\\cap B)=P(A)\\times P_A(B)$.'],
               'Avec $P_A(B)$, par quelle probabilité faut-il multiplier ?')],
    specs_choix(0, 'produit', ['somme', 'quotient', 'P(B) au lieu de P(A)'])
    + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, False),
    'Question de cours : P(A∩B) = P(A) × P_A(B), et ses mauvaises versions')))

# A5 — vrai ou faux, 2-390
MODELES.append(('A5-cours-vrai-faux-probabilite-conditionnelle', modele(
    'Cours : vrai ou faux sur la probabilité conditionnelle', NOEUD_PC, '2-390', 2,
    [vrai_faux('Pour tous évènements $A$ et $B$ de probabilités non nulles,'
               ' $P_A(B)=P_B(A)$.', False,
               [' : $P_A(B)=\\dfrac{P(A\\cap B)}{P(A)}$ et $P_B(A)=\\dfrac{P(A\\cap B)}{P(B)}$'
                ' n\'ont pas le même dénominateur. Exemple : parmi les malades, presque tous ont'
                ' un test positif ; parmi les tests positifs, il peut y avoir peu de malades.'],
               'Compare les dénominateurs des deux quotients.'),
     vrai_faux('Si $P(A)\\neq0$, alors $0\\leqslant P_A(B)\\leqslant1$.', True,
               [' : $P_A(B)$ est une probabilité : $A\\cap B$ est inclus dans $A$, donc'
                ' $P(A\\cap B)\\leqslant P(A)$.'],
               'Compare $P(A\\cap B)$ et $P(A)$.'),
     vrai_faux('Si $P(A)\\neq0$, alors $P_A(A)=1$.', True,
               [' : $P_A(A)=\\dfrac{P(A\\cap A)}{P(A)}=\\dfrac{P(A)}{P(A)}=1$. Si l\'on sait'
                ' que $A$ est réalisé, $A$ est certain.'],
               'Que vaut $A\\cap A$ ?'),
     vrai_faux('Si $A$ et $B$ sont incompatibles et $P(A)\\neq0$, alors $P_A(B)=0$.', True,
               [' : $A\\cap B=\\varnothing$, donc $P(A\\cap B)=0$ et $P_A(B)=0$.'],
               'Que vaut $P(A\\cap B)$ quand $A$ et $B$ sont incompatibles ?')],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True) + specs_vf(3, True),
    'Question de cours : propriétés de P_A(B)')))

# A6 — contraire sous condition, 2-390
H_CONTR = ('Sachant $A$, l\'évènement $B$ est réalisé ou ne l\'est pas : les deux probabilités'
           ' sachant $A$ ont pour somme $1$.')
V_A6 = [var('a', '1..9'), var('b', '1..9')]
COND_A6 = ['a != b', 'b != 5', 'a+b != 10']
MODELES.append(('A6-cours-contraire-sachant-a', modele(
    'Cours : probabilité du contraire sachant A', NOEUD_PC, '2-390', 1,
    [choix('Soit $A$ et $B$ deux évènements, avec $P(A)\\neq0$. Alors $P_A(\\overline{B})$ est'
           ' égal à :', '$1-P_A(B)$',
           ['$1-P(B)$', '$P_{\\overline{A}}(B)$', '$1-P_{\\overline{A}}(B)$'],
           ['Sachant $A$, on a $P_A(B)+P_A(\\overline{B})=1$, donc'
            ' $P_A(\\overline{B})=1-P_A(B)$.'], H_CONTR),
     case('On sait que $P(A)={{eval:a/10;d}}$ et $P_A(B)={{eval:b/10;d}}$.\n\nCalcule'
          ' $P_A(\\overline{B})$. ' + REPONSE + '\n\n$P_A(\\overline{B})=?$',
          '{{eval:1-b/10}}',
          [erreur('{{eval:b/10}}', 'Tu as recopié la probabilité de $B$ sachant $A$ : on'
                  ' demande celle de son contraire.', 'P_A(B) recopiée'),
           erreur('{{eval:1-a/10}}', 'Tu as pris le contraire de $A$ : la condition reste $A$,'
                  ' c\'est $B$ qu\'on remplace par son contraire.', 'Contraire de A'),
           erreur('{{eval:a*(10-b)/100}}', 'Tu as calculé la probabilité de « $A$ et non $B$ »'
                  ' : sachant $A$, on ne multiplie pas par la probabilité de $A$.',
                  'Intersection au lieu du conditionnel')],
          ['Sachant $A$, $P_A(\\overline{B})=1-P_A(B)=1-{{eval:b/10;d}}={{eval:1-b/10;d}}$.'],
          H_CONTR, V_A6, COND_A6)],
    specs_choix(0, '1 − P_A(B)', ['contraire de P(B)', 'condition changée', 'mauvaise formule'])
    + [spec('0,7', 1, '0{,}7', 'correct', {'a': 4, 'b': 3}),
       spec('7/10', 1, '\\frac{7}{10}', 'correct', {'a': 4, 'b': 3}),
       spec('Erreur : P_A(B) recopiée', 1, '0{,}3', 'incorrect', {'a': 4, 'b': 3},
            'Tu as recopié la probabilité de $B$ sachant $A$ : on demande celle de son'
            ' contraire.'),
       spec('Erreur : contraire de A', 1, '0{,}6', 'incorrect', {'a': 4, 'b': 3},
            'Tu as pris le contraire de $A$ : la condition reste $A$, c\'est $B$ qu\'on'
            ' remplace par son contraire.'),
       spec('Erreur : intersection', 1, '0{,}28', 'incorrect', {'a': 4, 'b': 3},
            'Tu as calculé la probabilité de « $A$ et non $B$ » : sachant $A$, on ne multiplie'
            ' pas par la probabilité de $A$.')],
    'Question de cours : P_A(B̄) = 1 − P_A(B)', decimaux=True)))

# =============================================================================================
# B. Arbres pondérés et probabilités totales · Cours
# =============================================================================================

H_BRANCHE = ('Une branche qui part de la racine porte une probabilité « simple » ; une branche'
             ' du deuxième niveau porte une probabilité sachant l\'évènement d\'où elle part.')
MODELES.append(('B1-cours-ce-que-porte-une-branche', modele(
    'Cours : ce que porte une branche d\'un arbre pondéré', NOEUD_ARBRES, '2-398', 1,
    [choix('On considère l\'arbre pondéré ci-dessous.' + ARBRE + 'Le nombre'
           ' ${{eval:b/10;d}}$, porté par la branche qui va de $A$ à $B$, est :', '$P_A(B)$',
           ['$P(A\\cap B)$', '$P(B)$', '$P_B(A)$'],
           ['Une branche du deuxième niveau qui part de $A$ porte une probabilité **sachant'
            ' $A$** : ${{eval:b/10;d}}=P_A(B)$.'], H_BRANCHE, V_ABC),
     choix('On considère l\'arbre pondéré ci-dessous.' + ARBRE + 'Le nombre'
           ' ${{eval:a/10;d}}$, porté par la branche qui va de la racine à $A$, est :',
           '$P(A)$', ['$P_A(B)$', '$P(A\\cap B)$', '$P_B(A)$'],
           ['Une branche qui part de la racine porte la probabilité de l\'évènement auquel elle'
            ' mène : ${{eval:a/10;d}}=P(A)$.'], H_BRANCHE, V_ABC),
     choix('On considère l\'arbre pondéré ci-dessous.' + ARBRE + 'Le nombre'
           ' ${{eval:1-c/10;d}}$, porté par la branche qui va de $\\overline{A}$ à'
           ' $\\overline{B}$, est :', '$P_{\\overline{A}}(\\overline{B})$',
           ['$P(\\overline{A}\\cap\\overline{B})$', '$P(\\overline{B})$',
            '$P_{\\overline{B}}(\\overline{A})$'],
           ['Cette branche part de $\\overline{A}$ : elle porte la probabilité de'
            ' $\\overline{B}$ **sachant $\\overline{A}$**.'], H_BRANCHE, V_ABC)],
    specs_choix(0, 'P_A(B)', ['intersection', 'P(B)', 'inversée'])
    + specs_choix(1, 'P(A)', ['conditionnelle', 'intersection', 'inversée'])
    + specs_choix(2, 'P_Ā(B̄)', ['intersection', 'P(B̄)', 'inversée']),
    'Question de cours : probabilité portée par une branche')))

# B2 — règle du nœud, 2-398
H_NOEUD = 'Les branches issues d\'un même nœud se partagent toutes les issues possibles.'
V_B2 = [var('a', '2..8'), var('b', '1..9'), var('c', '1..9')]
COND_B2 = ['a != b', 'b != 5', 'a*(10-b) != 10*b']
MODELES.append(('B2-cours-regle-du-noeud', modele(
    'Cours : la règle du nœud dans un arbre pondéré', NOEUD_ARBRES, '2-398', 1,
    [vrai_faux('Dans un arbre pondéré, la somme des probabilités portées par les branches'
               ' issues d\'un même nœud vaut $1$.', True,
               [' : ces branches mènent à des évènements qui se partagent toutes les issues'
                ' (une partition), leurs probabilités ont pour somme $1$.'], H_NOEUD),
     vrai_faux('Dans un arbre pondéré à deux niveaux, la somme de toutes les probabilités'
               ' portées par les branches du deuxième niveau vaut $1$.', False,
               [' : la somme vaut $1$ **nœud par nœud**. Avec deux nœuds au deuxième niveau,'
                ' la somme de toutes ces branches vaut $2$.'],
               'Regarde un arbre avec deux nœuds au deuxième niveau.'),
     case('On considère l\'arbre pondéré ci-dessous.' + arbre('a', 'b', 'c', 2)
          + 'Quelle probabilité porte la branche qui va de $A$ à $\\overline{B}$ ? ' + REPONSE
          + '\n\n$?$', '{{eval:1-b/10}}',
          [erreur('{{eval:b/10}}', 'Tu as recopié la branche voisine : les deux branches issues'
                  ' de $A$ ont pour somme $1$.', 'Branche voisine recopiée'),
           erreur('{{eval:1-a/10}}', 'Tu as appliqué la règle au premier nœud : la branche'
                  ' cherchée part de $A$.', 'Mauvais nœud'),
           erreur('{{eval:a*(10-b)/100}}', 'Tu as calculé la probabilité d\'un chemin : on'
                  ' demande seulement ce que porte la branche.', 'Chemin au lieu de branche')],
          ['Les branches issues de $A$ ont pour somme $1$ : la branche cherchée porte'
           ' $1-{{eval:b/10;d}}={{eval:1-b/10;d}}$.'], H_NOEUD, V_B2, COND_B2)],
    specs_vf(0, True) + specs_vf(1, False)
    + [spec('0,7', 2, '0{,}7', 'correct', {'a': 4, 'b': 3, 'c': 6}),
       spec('Erreur : branche voisine', 2, '0{,}3', 'incorrect', {'a': 4, 'b': 3, 'c': 6},
            'Tu as recopié la branche voisine : les deux branches issues de $A$ ont pour somme'
            ' $1$.'),
       spec('Erreur : mauvais nœud', 2, '0{,}6', 'incorrect', {'a': 4, 'b': 3, 'c': 6},
            'Tu as appliqué la règle au premier nœud : la branche cherchée part de $A$.'),
       spec('Erreur : chemin', 2, '0{,}28', 'incorrect', {'a': 4, 'b': 3, 'c': 6},
            'Tu as calculé la probabilité d\'un chemin : on demande seulement ce que porte la'
            ' branche.')],
    'Question de cours : somme des branches issues d\'un nœud', decimaux=True)))

# B3 — probabilité d'un chemin, 2-399
H_CHEMIN = ('Un chemin, c\'est « le premier évènement **et** le second » : on applique'
            ' $P(A\\cap B)=P(A)\\times P_A(B)$.')
V_B3 = [var('a', '2..8'), var('b', '1..9'), var('c', '1..9')]
MODELES.append(('B3-cours-probabilite-d-un-chemin', modele(
    'Cours : probabilité d\'un chemin dans un arbre pondéré', NOEUD_ARBRES, '2-399', 1,
    [choix('Dans un arbre pondéré, la probabilité de l\'évènement $A\\cap B$ s\'obtient :',
           'en multipliant les probabilités portées par le chemin qui passe par $A$ puis $B$',
           ['en additionnant les probabilités portées par le chemin qui passe par $A$ puis $B$',
            'en lisant la probabilité portée par la branche qui mène à $B$',
            'en additionnant les probabilités de tous les chemins qui mènent à $B$'],
           ['Le chemin $A$ puis $B$ donne $P(A)\\times P_A(B)=P(A\\cap B)$.'], H_CHEMIN),
     choix('On considère l\'arbre pondéré ci-dessous.' + ARBRE
           + '$P(\\overline{A}\\cap B)$ est égal à :',
           '${{eval:1-a/10;d}}\\times{{eval:c/10;d}}$',
           ['${{eval:1-a/10;d}}+{{eval:c/10;d}}$', '${{eval:a/10;d}}\\times{{eval:c/10;d}}$',
            '${{eval:c/10;d}}$'],
           ['On suit le chemin $\\overline{A}$ puis $B$ :'
            ' $P(\\overline{A}\\cap B)=P(\\overline{A})\\times P_{\\overline{A}}(B)'
            '={{eval:1-a/10;d}}\\times{{eval:c/10;d}}$.'], H_CHEMIN, V_B3, ['a != 5']),
     case('On considère l\'arbre pondéré ci-dessous.' + ARBRE + 'Calcule $P(A\\cap B)$. '
          + REPONSE + '\n\n$P(A\\cap B)=?$', '{{eval:a*b/100}}',
          [erreur('{{eval:(a+b)/10}}', 'Tu as additionné : le long d\'un chemin, on multiplie'
                  ' les probabilités.', 'Somme au lieu du produit'),
           erreur('{{eval:b/10}}', 'Tu as lu la seule branche qui mène à $B$ : il faut'
                  ' multiplier par la branche qui mène à $A$.', 'Branche seule'),
           erreur('{{eval:(a*b+(10-a)*c)/100}}', 'Tu as additionné les deux chemins qui mènent à'
                  ' $B$ : c\'est la probabilité de $B$, pas celle de « $A$ et $B$ ».',
                  'Probabilité de B')],
          ['On suit le chemin $A$ puis $B$ : $P(A\\cap B)={{eval:a/10;d}}\\times{{eval:b/10;d}}'
           '={{eval:a*b/100;d}}$.'], H_CHEMIN, V_B3,
          ['a+b <= 10', 'a*b != (a*b+(10-a)*c)', 'b != c'])],
    specs_choix(0, 'produit du chemin', ['somme du chemin', 'branche seule', 'tous les chemins'])
    + specs_choix(1, 'produit', ['somme', 'mauvaise première branche', 'branche seule'],
                  {'a': 3, 'b': 4, 'c': 6})
    + [spec('0,12', 2, '0{,}12', 'correct', {'a': 3, 'b': 4, 'c': 6}),
       spec('3/25', 2, '\\frac{3}{25}', 'correct', {'a': 3, 'b': 4, 'c': 6}),
       spec('Erreur : somme', 2, '0{,}7', 'incorrect', {'a': 3, 'b': 4, 'c': 6},
            'Tu as additionné : le long d\'un chemin, on multiplie les probabilités.'),
       spec('Erreur : branche seule', 2, '0{,}4', 'incorrect', {'a': 3, 'b': 4, 'c': 6},
            'Tu as lu la seule branche qui mène à $B$ : il faut multiplier par la branche qui'
            ' mène à $A$.'),
       spec('Erreur : probabilité de B', 2, '0{,}54', 'incorrect', {'a': 3, 'b': 4, 'c': 6},
            'Tu as additionné les deux chemins qui mènent à $B$ : c\'est la probabilité de $B$,'
            ' pas celle de « $A$ et $B$ ».')],
    'Question de cours : un chemin = produit des probabilités = probabilité d\'une intersection',
    decimaux=True)))

# B4 — partition de l'univers, 1SPE-337
H_PART = ('Une partition découpe l\'univers en morceaux : aucune issue dans deux morceaux à la'
          ' fois, aucune issue oubliée.')
MODELES.append(('B4-cours-partition-de-l-univers', modele(
    'Cours : partition de l\'univers', NOEUD_TOT, '1SPE-337', 1,
    [choix('Des évènements $A_1$, $A_2$, …, $A_n$ forment une **partition** de l\'univers'
           ' $\\Omega$ lorsque :',
           'ils sont non vides, deux à deux incompatibles, et leur réunion est $\\Omega$',
           ['ils sont deux à deux incompatibles',
            'leur réunion est $\\Omega$',
            'ils sont deux à deux indépendants et leur réunion est $\\Omega$'],
           ['Il faut les deux conditions : pas d\'issue commune à deux d\'entre eux (deux à deux'
            ' incompatibles), et toutes les issues couvertes (réunion égale à $\\Omega$).'],
           H_PART),
     plusieurs('On lance un dé cubique : $\\Omega=\\{1;2;3;4;5;6\\}$. Coche chaque liste'
               ' d\'évènements qui forme une partition de $\\Omega$.',
               ['$\\{1;2\\}$, $\\{3;4\\}$ et $\\{5;6\\}$',
                '$\\{1;2;3\\}$ et $\\{3;4;5;6\\}$',
                '« obtenir un nombre pair » et « obtenir un nombre impair »',
                '$\\{1\\}$, $\\{2;3\\}$ et $\\{4;5\\}$',
                '$\\{6\\}$ et son contraire'],
               [0, 2, 4],
               ['$\\{1;2;3\\}$ et $\\{3;4;5;6\\}$ ont l\'issue $3$ en commun : ils ne sont pas'
                ' incompatibles. $\\{1\\}$, $\\{2;3\\}$, $\\{4;5\\}$ oublient l\'issue $6$. Les'
                ' trois autres listes sont des partitions.'], H_PART),
     vrai_faux('Si $A$ est un évènement différent de $\\varnothing$ et de $\\Omega$, alors $A$'
               ' et $\\overline{A}$ forment une partition de $\\Omega$.', True,
               [' : $A$ et $\\overline{A}$ sont incompatibles, non vides, et leur réunion est'
                ' $\\Omega$. C\'est la partition utilisée dans un arbre à deux branches.'],
               H_PART)],
    specs_choix(0, 'définition complète', ['incompatibles seulement', 'réunion seulement',
                                            'indépendants'])
    + [spec('trois partitions', 1, '0;2;4', 'correct'),
       spec('Erreur : issue commune acceptée', 1, '0;1;2;4', 'incorrect'),
       spec('Erreur : issue oubliée acceptée', 1, '0;2;3;4', 'incorrect'),
       spec('Erreur : tout coché', 1, '0;1;2;3;4', 'incorrect')]
    + specs_vf(2, True),
    'Question de cours : définition d\'une partition, reconnaître une partition')))

# B5 — inversion du conditionnement, 2-400
H_INV = ('Dans l\'arbre, on conditionne par $A$ ; pour conditionner par $B$, on revient à la'
         ' définition : intersection divisée par la probabilité de la condition.')
V_B5 = [var('s', '5..40'), var('t', '41..90')]
MODELES.append(('B5-cours-inverser-le-conditionnement', modele(
    'Cours : inverser le conditionnement', NOEUD_INV, '2-400', 2,
    [choix('Un arbre pondéré a pour premier niveau $A$ et $\\overline{A}$, et pour deuxième'
           ' niveau $B$ et $\\overline{B}$. La probabilité $P_B(A)$ :',
           'n\'est portée par aucune branche : on la calcule par'
           ' $\\dfrac{P(A\\cap B)}{P(B)}$',
           ['est portée par la branche qui va de $A$ à $B$', 'est égale à $P_A(B)$',
            'se calcule par $\\dfrac{P(A\\cap B)}{P(A)}$'],
           ['Les branches de cet arbre portent $P(A)$, $P_A(B)$, $P_{\\overline{A}}(B)$… mais'
            ' jamais une probabilité sachant $B$. On calcule $P(A\\cap B)$ (un chemin) et $P(B)$'
            ' (probabilités totales), puis le quotient.'], H_INV),
     choix('Soit $A$ et $B$ deux évènements, avec $P(B)\\neq0$. Alors $P_B(A)$ est égal à :',
           '$\\dfrac{P(A\\cap B)}{P(B)}$',
           ['$\\dfrac{P(A\\cap B)}{P(A)}$', '$\\dfrac{P(B)}{P(A\\cap B)}$',
            '$P(A)\\times P_A(B)$'],
           ['Par définition, $P_B(A)=\\dfrac{P(A\\cap B)}{P(B)}$ : on divise par la probabilité'
            ' de la condition, $B$.'], H_INV),
     case('On sait que $P(A\\cap B)={{eval:s/100;d}}$ et $P(B)={{eval:t/100;d}}$.\n\nCalcule'
          ' $P_B(A)$. Réponds par une fraction irréductible.\n\n$P_B(A)=?$', '{{eval:s/t}}',
          [erreur('{{eval:t/s}}', 'Ton quotient est à l\'envers : la probabilité de « $A$ et'
                  ' $B$ » va au numérateur.', 'Quotient à l\'envers'),
           erreur('{{eval:s/100}}', 'Tu as donné la probabilité de « $A$ et $B$ » : il reste à'
                  ' diviser par la probabilité de $B$.', 'Intersection recopiée'),
           erreur('{{eval:s*t/10000}}', 'Tu as multiplié : sachant $B$, on divise par la'
                  ' probabilité de $B$.', 'Produit au lieu du quotient')],
          ['$P_B(A)=\\dfrac{P(A\\cap B)}{P(B)}=\\dfrac{ {{eval:s/100;d}} }{ {{eval:t/100;d}} }'
           '={{eval:s/t}}$.'], H_INV, V_B5, ['gcd(s, t) < s'])],
    specs_choix(0, 'aucune branche, quotient', ['branche de A à B', 'égale à P_A(B)',
                                                 'mauvais dénominateur'])
    + specs_choix(1, 'quotient par P(B)', ['quotient par P(A)', 'à l\'envers', 'produit'])
    + [spec('12/60 = 1/5', 2, '\\frac{1}{5}', 'correct', {'s': 12, 't': 60}),
       spec('0,2', 2, '0{,}2', 'correct', {'s': 12, 't': 60}),
       spec('Erreur : à l\'envers', 2, '5', 'incorrect', {'s': 12, 't': 60},
            'Ton quotient est à l\'envers : la probabilité de « $A$ et $B$ » va au'
            ' numérateur.'),
       spec('Erreur : intersection', 2, '0{,}12', 'incorrect', {'s': 12, 't': 60},
            'Tu as donné la probabilité de « $A$ et $B$ » : il reste à diviser par la'
            ' probabilité de $B$.'),
       spec('Erreur : produit', 2, '0{,}072', 'incorrect', {'s': 12, 't': 60},
            'Tu as multiplié : sachant $B$, on divise par la probabilité de $B$.')],
    'Question de cours : P_B(A) n\'est pas sur l\'arbre, on la calcule par un quotient',
    decimaux=True)))

# =============================================================================================
# C. Indépendance · Cours
# =============================================================================================

H_IND = ('Indépendants : $P(A\\cap B)=P(A)\\times P(B)$. Incompatibles : $A\\cap B=\\varnothing$,'
         ' donc $P(A\\cap B)=0$.')
MODELES.append(('C1-cours-independants-ou-incompatibles', modele(
    'Cours : indépendants ou incompatibles ?', NOEUD_IND, '1SPE-336', 2,
    [vrai_faux('Si $A$ et $B$ sont incompatibles, avec $P(A)\\neq0$ et $P(B)\\neq0$, alors $A$'
               ' et $B$ sont indépendants.', False,
               [' : $P(A\\cap B)=0$ alors que $P(A)\\times P(B)\\neq0$. Savoir que $A$ est'
                ' réalisé rend $B$ impossible : la probabilité de $B$ change.'], H_IND),
     vrai_faux('Si $A$ et $B$ sont indépendants, avec $P(A)\\neq0$ et $P(B)\\neq0$, alors $A$ et'
               ' $B$ ne sont pas incompatibles.', True,
               [' : $P(A\\cap B)=P(A)\\times P(B)\\neq0$, donc $A\\cap B$ n\'est pas vide.'],
               H_IND),
     choix('On lance un dé cubique équilibré. $A$ est l\'évènement « obtenir $1$ » et $B$'
           ' l\'évènement « obtenir $2$ ». Les évènements $A$ et $B$ sont :',
           'incompatibles, et pas indépendants',
           ['indépendants, et pas incompatibles', 'incompatibles et indépendants',
            'ni incompatibles, ni indépendants'],
           ['$A\\cap B=\\varnothing$ : ils sont incompatibles. $P(A\\cap B)=0$ et'
            ' $P(A)\\times P(B)=\\dfrac{1}{36}$ : ils ne sont pas indépendants.'], H_IND),
     choix('On lance un dé cubique équilibré. $A$ est l\'évènement « obtenir un nombre pair »'
           ' et $B$ l\'évènement « obtenir $1$ ou $2$ ». Les évènements $A$ et $B$ sont :',
           'indépendants, et pas incompatibles',
           ['incompatibles, et pas indépendants', 'incompatibles et indépendants',
            'ni incompatibles, ni indépendants'],
           ['$A\\cap B=\\{2\\}$ n\'est pas vide : ils ne sont pas incompatibles.'
            ' $P(A\\cap B)=\\dfrac{1}{6}$ et $P(A)\\times P(B)=\\dfrac{1}{2}\\times\\dfrac{1}{3}'
            '=\\dfrac{1}{6}$ : ils sont indépendants.'], H_IND)],
    specs_vf(0, False) + specs_vf(1, True)
    + specs_choix(2, 'incompatibles', ['indépendants', 'les deux', 'aucun'])
    + specs_choix(3, 'indépendants', ['incompatibles', 'les deux', 'aucun']),
    'Question de cours : ne pas confondre indépendance et incompatibilité')))

# C2 — en mots, 1SPE-336
H_MOTS = 'Compare la probabilité de $B$ quand on sait que $A$ est réalisé et sans rien savoir.'
MODELES.append(('C2-cours-independance-en-mots', modele(
    'Cours : l\'indépendance en mots', NOEUD_IND, '1SPE-336', 1,
    [choix('Soit $A$ et $B$ deux évènements, avec $P(A)\\neq0$. Dire que $A$ et $B$ sont'
           ' indépendants signifie que :',
           'savoir que $A$ est réalisé ne change pas la probabilité de $B$',
           ['$A$ et $B$ ne peuvent pas être réalisés en même temps',
            'si $A$ est réalisé, alors $B$ est réalisé', '$A$ et $B$ ont la même probabilité'],
           ['Indépendants : $P_A(B)=P(B)$, l\'information « $A$ est réalisé » ne change rien à'
            ' la probabilité de $B$.'], H_MOTS),
     choix('Soit $A$ et $B$ deux évènements, avec $P(A)\\neq0$. $A$ et $B$ sont indépendants si'
           ' et seulement si :', '$P_A(B)=P(B)$',
           ['$P_A(B)=P(A)$', '$P_A(B)=0$', '$P(A)=P(B)$'],
           ['$P_A(B)=\\dfrac{P(A\\cap B)}{P(A)}$ est égal à $P(B)$ exactement quand'
            ' $P(A\\cap B)=P(A)\\times P(B)$.'], H_MOTS),
     choix('Dans un lycée, ${{p}}0\\,\\%$ des élèves sont demi-pensionnaires, et ${{p}}0\\,\\%$'
           ' des filles sont demi-pensionnaires. On choisit un élève au hasard ; $F$ est'
           ' l\'évènement « c\'est une fille », $D$ « il est demi-pensionnaire ». Que peut-on'
           ' dire de $F$ et $D$ ?', '$F$ et $D$ sont indépendants, car $P_F(D)=P(D)$',
           ['$F$ et $D$ sont incompatibles',
            'on ne peut rien dire sans connaître la proportion de filles',
            '$F$ et $D$ sont indépendants, car $P(F)=P(D)$'],
           ['$P(D)={{eval:p/10;d}}$ et $P_F(D)={{eval:p/10;d}}$ : savoir que l\'élève est une'
            ' fille ne change pas la probabilité d\'être demi-pensionnaire.'], H_MOTS,
           [var('p', '2..8')])],
    specs_choix(0, 'en mots', ['incompatibles', 'implication', 'même probabilité'])
    + specs_choix(1, 'P_A(B) = P(B)', ['P(A)', 'nulle', 'mêmes probabilités'])
    + specs_choix(2, 'indépendants', ['incompatibles', 'rien', 'mauvaise raison'], {'p': 4}),
    'Question de cours : P_A(B) = P(B), dire l\'indépendance en mots')))

# C3 — contraires, 1SPE-336
H_C3 = ('Si $A$ et $B$ sont indépendants, leurs contraires le sont aussi : on peut remplacer'
        ' $A$ par $\\overline{A}$ dans $P(A\\cap B)=P(A)\\times P(B)$.')
MODELES.append(('C3-cours-independance-et-contraires', modele(
    'Cours : indépendance et évènements contraires', NOEUD_IND, '1SPE-336', 2,
    [vrai_faux('Si $A$ et $B$ sont indépendants, alors $\\overline{A}$ et $B$ sont'
               ' indépendants.', True,
               [' : $P(\\overline{A}\\cap B)=P(B)-P(A\\cap B)=P(B)-P(A)P(B)'
                '=(1-P(A))P(B)=P(\\overline{A})\\times P(B)$.'],
               'Écris $P(B)=P(A\\cap B)+P(\\overline{A}\\cap B)$.'),
     vrai_faux('Si $A$ et $B$ sont indépendants, alors $\\overline{A}$ et $\\overline{B}$ sont'
               ' indépendants.', True,
               [' : $\\overline{A}$ et $B$ sont indépendants, puis on applique la même propriété'
                ' en remplaçant $B$ par $\\overline{B}$.'],
               'Applique deux fois la propriété : d\'abord à $A$, puis à $B$.'),
     choix('$A$ et $B$ sont indépendants, avec $P(A)={{eval:a/10;d}}$ et'
           ' $P(B)={{eval:b/10;d}}$. Alors $P(\\overline{A}\\cap B)$ est égal à :',
           '$(1-{{eval:a/10;d}})\\times{{eval:b/10;d}}$',
           ['${{eval:a/10;d}}\\times{{eval:b/10;d}}$', '$1-{{eval:a/10;d}}\\times{{eval:b/10;d}}$',
            '$(1-{{eval:a/10;d}})\\times(1-{{eval:b/10;d}})$'],
           ['$\\overline{A}$ et $B$ sont indépendants :'
            ' $P(\\overline{A}\\cap B)=P(\\overline{A})\\times P(B)'
            '=(1-{{eval:a/10;d}})\\times{{eval:b/10;d}}$.'], H_C3,
           [var('a', '1..9'), var('b', '1..9')])],
    specs_vf(0, True) + specs_vf(1, True)
    + specs_choix(2, 'P(Ā) × P(B)', ['P(A) × P(B)', 'contraire du produit', 'deux contraires'],
                  {'a': 3, 'b': 4}),
    'Question de cours : si A et B sont indépendants, Ā et B aussi')))

# C4 — justifier l'indépendance, 1SPE-424
H_JUST = 'Reviens à la définition : $P(A\\cap B)=P(A)\\times P(B)$, ou $P_A(B)=P(B)$.'
MODELES.append(('C4-cours-justifier-l-independance', modele(
    'Cours : comment justifier que deux évènements sont indépendants', NOEUD_IND, '1SPE-424', 2,
    [choix('Pour justifier que deux évènements $A$ et $B$ sont indépendants, on peut :',
           'calculer $P(A\\cap B)$ et $P(A)\\times P(B)$, et vérifier qu\'ils sont égaux',
           ['vérifier que $P(A\\cap B)=0$', 'vérifier que $P(A)+P(B)=1$',
            'vérifier que $P(A)=P(B)$'],
           ['C\'est la définition : $A$ et $B$ sont indépendants quand'
            ' $P(A\\cap B)=P(A)\\times P(B)$.'], H_JUST),
     choix('On considère l\'arbre pondéré ci-dessous.' + arbre('a', 'b', 'b')
           + 'Que peut-on dire des évènements $A$ et $B$ ?',
           'ils sont indépendants : $B$ a la même probabilité sachant $A$ et sachant'
           ' $\\overline{A}$',
           ['ils sont incompatibles',
            'on ne peut rien dire sans calculer $P(A\\cap B)$',
            'ils ne sont pas indépendants, car $P(A)\\neq P(B)$'],
           ['$P_A(B)=P_{\\overline{A}}(B)={{eval:b/10;d}}$, donc'
            ' $P(B)={{eval:a/10;d}}\\times{{eval:b/10;d}}+{{eval:1-a/10;d}}\\times{{eval:b/10;d}}'
            '={{eval:b/10;d}}=P_A(B)$ : $A$ et $B$ sont indépendants.'], H_JUST,
           [var('a', '2..8'), var('b', '1..9')], ['a != b']),
     plusieurs('Soit $A$ et $B$ deux évènements de probabilités non nulles. Coche chaque égalité'
               ' qui suffit à prouver que $A$ et $B$ sont indépendants.',
               ['$P(A\\cap B)=P(A)\\times P(B)$', '$P_A(B)=P(B)$', '$P_B(A)=P(A)$',
                '$P(A\\cap B)=0$', '$P_A(B)=P_B(A)$'],
               [0, 1, 2],
               ['Les trois premières égalités sont équivalentes (c\'est la définition, écrite'
                ' avec ou sans conditionnement). $P(A\\cap B)=0$ dit que $A$ et $B$ sont'
                ' incompatibles ; $P_A(B)=P_B(A)$ dit seulement que $P(A)=P(B)$ quand'
                ' $P(A\\cap B)\\neq0$.'], H_JUST)],
    specs_choix(0, 'définition', ['incompatibles', 'somme 1', 'mêmes probabilités'])
    + specs_choix(1, 'indépendants', ['incompatibles', 'rien', 'mauvaise raison'],
                  {'a': 3, 'b': 6})
    + [spec('trois égalités', 2, '0;1;2', 'correct'),
       spec('Erreur : incompatibles cochés', 2, '0;1;2;3', 'incorrect'),
       spec('Erreur : incompatibles seuls', 2, '3', 'incorrect'),
       spec('Erreur : égalité des conditionnelles', 2, '0;1;2;4', 'incorrect')],
    'Question de cours : justifier l\'indépendance (définition, arbre, conditionnelle)')))


def ecrire(nom, m):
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
