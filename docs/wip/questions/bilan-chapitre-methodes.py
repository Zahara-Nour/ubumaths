"""Écrit les modèles « Méthodes », « Problèmes » d'espérance et l'algorithme 1SPE-365 du chantier
bilan-chapitre dans scripts/questions/1spe-bilan-chapitre-methodes/.

Phase 0 : docs/archive/wip/bilan-chapitre-progress.md, section « Lot des modèles : phase 0 », validée par
David le 2026-12-01 (« je valide ») : groupes G, H, I, J, K (17 modèles).

- **Méthodes** (G, H, I) : choisir la démarche SANS faire le calcul. Case choix (la bonne
  proposition est écrite en premier, l'affichage mélange), choix multiple (`plusieurs: oui`,
  indices d'origine triés séparés par `;`) ou étapes à ranger (```ranger, `signe: aucun`,
  étapes écrites dans le bon ordre ; réponses = places dans l'ordre AFFICHÉ, relevées par
  scripts/questions/ranger-attendus.ts sous les variables de la spec). Pas de marqueur
  « question de cours ».
- **Problèmes** (J) : cases, fraction irréductible ou décimal exact, erreurs prévues (de vraies
  erreurs d'élèves) avec leur spec `incorrect` ; messages sans formule `$P(…)$` (la résolution
  les réécrirait).
- **Algorithme** (K1, 1SPE-365) : lire un programme (choix), écrire `est_proche` (bloc
  ```python-a-ecrire, essais fixes : pas de hasard dans la fonction à écrire), interpréter une
  proportion (choix).

Rangement = nœud du point (vérifié en base le 2026-12-01). Un coup de pouce par variation, qui ne
donne jamais la réponse.

Usage : python3 docs/wip/questions/bilan-chapitre-methodes.py scripts/questions/1spe-bilan-chapitre-methodes
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

PC = 'Probabilités > Probabilités conditionnelles'
R_2_390 = {'noeud': PC, 'point': '2-390'}
R_2_395 = {'noeud': PC, 'point': '2-395'}
R_2_396 = {'noeud': PC + ' > tableaux croisés', 'point': '2-396'}
R_2_393 = {'noeud': PC + ' > arbres pondérés', 'point': '2-393'}
R_2_400 = {'noeud': PC + ' > inversion du conditionnement', 'point': '2-400'}
R_340 = {'noeud': PC + ' > probabilités totales', 'point': '1SPE-340'}
R_421 = {'noeud': PC + ' > probabilités totales', 'point': '1SPE-421'}
ESP = 'Probabilités > Variables aléatoires > espérance'
R_351 = {'noeud': ESP, 'point': '1SPE-351'}
R_356 = {'noeud': ESP, 'point': '1SPE-356'}
R_358 = {'noeud': ESP, 'point': '1SPE-358'}
R_365 = {'noeud': 'Statistiques > Échantillonnage > fluctuation', 'point': '1SPE-365'}

REPONSE = 'Réponds par une fraction irréductible ou par un nombre décimal exact.'


# ---------------------------------------------------------------------------------------------
# Briques
# ---------------------------------------------------------------------------------------------


def var(nom, expression):
    return {'name': nom, 'expression': expression}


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


def modele(title, description, level, variations, specs, rangement, delay=60, shared=None,
           options=None):
    m = {'rangement': rangement, 'title': title, 'description': description,
         'grades': ['2'] if rangement['point'].startswith('2-') else ['1_SPE'], 'level': level, 'delay': delay, 'status': 'draft',
         'shared': shared if shared is not None else {},
         'variations': variations, 'testSpecs': specs}
    if options is not None:
        m['options'] = options
    return m


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': variables or [],
            'conditions': conditions or [], 'blanks': [{'expectedAnswer': '0'}],
            'correction': {'steps': steps}, 'hint': hint}


def plusieurs(enonce, propositions, bonnes, steps, hint, variables=None, conditions=None):
    bloc = ('\n\n```choix\nplusieurs: oui\n' + ''.join('- ' + l + '\n' for l in propositions)
            + '```')
    return {'statement': enonce + bloc, 'variables': variables or [],
            'conditions': conditions or [],
            'blanks': [{'expectedAnswer': ';'.join(str(b) for b in bonnes)}],
            'correction': {'steps': steps}, 'hint': hint}


def ranger(enonce, etapes, steps, hint, variables=None, conditions=None):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': variables or [],
            'conditions': conditions or [], 'correction': {'steps': steps}, 'hint': hint}


def variation(statement, variables, blanks, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None):
    c = {'expectedAnswer': attendue}
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def specs_choix(vi, n, variables=None, juste='Bonne démarche'):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k in range(1, n):
        out.append(spec('Erreur : proposition ' + str(k), vi, str(k), 'incorrect', variables))
    return out


def specs_ranger(vi, juste, variables=None):
    """`juste` = places dans l'ordre affiché sous ces variables (ranger-attendus.ts)."""
    faux_un = list(juste)
    faux_un[1], faux_un[2] = faux_un[2], faux_un[1]
    out = [spec('Étapes dans l\'ordre', vi, juste, 'correct', variables),
           spec('Erreur : deuxième et troisième étapes échangées', vi, faux_un, 'incorrect',
                variables)]
    affiche = [str(k) for k in range(len(juste))]
    if affiche != juste:
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect', variables))
    return out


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


# Places des étapes à ranger dans l'ordre AFFICHÉ, relevées sous le tirage fixe des specs
# (variables vides) par scripts/questions/ranger-attendus.ts le 2026-12-01 : les cinq variations
# à ranger donnent ['3', '0', '1', '2'] (comme les cours de suites).
ORDRES = {'H3-0': ['3', '0', '1', '2'], 'H3-1': ['3', '0', '1', '2'],
          'I2-1': ['3', '0', '1', '2'], 'I3-0': ['3', '0', '1', '2'],
          'I3-1': ['3', '0', '1', '2']}


def ordre(cle):
    return ORDRES[cle]


# =============================================================================================
# G. Probabilité conditionnelle · Méthodes
# =============================================================================================

HINT_DEF = ('Écris la définition $P_A(B)=\\dfrac{P(A\\cap B)}{P(A)}$ et repère, dans cette égalité, '
            'les deux quantités que tu connais.')

# G1 — on connaît P(A) et P(A ∩ B) : que peut-on calculer ? (2-390)
g1 = [
    choix('On connaît $P(A)$ et $P(A\\cap B)$, avec $P(A)\\neq0$. Sans faire de calcul : que '
          'peut-on obtenir directement, et comment ?',
          '$P_A(B)$, en divisant $P(A\\cap B)$ par $P(A)$',
          ['$P_B(A)$, en divisant $P(A\\cap B)$ par $P(A)$',
           '$P_A(B)$, en multipliant $P(A\\cap B)$ par $P(A)$',
           '$P(B)$, en divisant $P(A\\cap B)$ par $P(A)$'],
          ['Par définition, $P_A(B)=\\dfrac{P(A\\cap B)}{P(A)}$ : avec $P(A\\cap B)$ et $P(A)$, on '
           'obtient $P_A(B)$ par une division.',
           '$P_B(A)$ demanderait $P(B)$ au dénominateur, et $P(B)$ n\'est pas connue.'],
          HINT_DEF),
    choix('On connaît $P(B)$ et $P(A\\cap B)$, avec $P(B)\\neq0$. Sans faire de calcul : que '
          'peut-on obtenir directement, et comment ?',
          '$P_B(A)$, en divisant $P(A\\cap B)$ par $P(B)$',
          ['$P_A(B)$, en divisant $P(A\\cap B)$ par $P(B)$',
           '$P_B(A)$, en multipliant $P(A\\cap B)$ par $P(B)$',
           '$P(A)$, en divisant $P(A\\cap B)$ par $P(B)$'],
          ['Par définition, $P_B(A)=\\dfrac{P(A\\cap B)}{P(B)}$ : la condition $B$ va au '
           'dénominateur.'],
          'La probabilité conditionnelle « sachant $B$ » a $P(B)$ au dénominateur.'),
    choix('Dans un lycée, ${{x}}\\,\\%$ des élèves sont demi-pensionnaires et ${{y}}\\,\\%$ des élèves '
          'sont demi-pensionnaires **et** pratiquent un sport en club.\n\nOn cherche la proportion '
          'de sportifs **parmi les demi-pensionnaires**. Quel calcul faut-il faire ?',
          '$\\dfrac{ {{eval:y/100;d}} }{ {{eval:x/100;d}} }$',
          ['$\\dfrac{ {{eval:x/100;d}} }{ {{eval:y/100;d}} }$',
           '${{eval:x/100;d}}\\times{{eval:y/100;d}}$',
           '${{eval:x/100;d}}-{{eval:y/100;d}}$'],
          ['On note $D$ « demi-pensionnaire » et $S$ « sportif ». L\'énoncé donne '
           '$P(D)={{eval:x/100;d}}$ et $P(D\\cap S)={{eval:y/100;d}}$.',
           '« Parmi les demi-pensionnaires » : on cherche $P_D(S)=\\dfrac{P(D\\cap S)}{P(D)}'
           '=\\dfrac{ {{eval:y/100;d}} }{ {{eval:x/100;d}} }$.'],
          'Nomme les évènements, puis écris la probabilité cherchée avec la notation $P_D(\\ldots)$.',
          [var('x', '30..60'), var('y', '10..25')]),
]
g1s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4, {'x': 40, 'y': 15})
ecrire('G1-methode-que-calculer-avec-p-a-et-p-a-inter-b', modele(
    'Méthode : que calculer avec P(A) et P(A ∩ B) ?',
    'Choisir la démarche sans calculer : de P(A) et P(A ∩ B), on tire P_A(B) par une division.',
    1, g1, g1s, R_2_390))

# G2 — on connaît P(A) et P_A(B) : que peut-on calculer ? (2-390)
HINT_PRODUIT = ('Pars de $P_A(B)=\\dfrac{P(A\\cap B)}{P(A)}$ et demande-toi ce que tu peux '
                'isoler.')
g2 = [
    choix('On connaît $P(A)$ et $P_A(B)$. Sans faire de calcul : que peut-on obtenir directement, '
          'et comment ?',
          '$P(A\\cap B)$, en multipliant $P(A)$ par $P_A(B)$',
          ['$P(B)$, en multipliant $P(A)$ par $P_A(B)$',
           '$P(A\\cap B)$, en divisant $P_A(B)$ par $P(A)$',
           '$P_B(A)$, en multipliant $P(A)$ par $P_A(B)$'],
          ['De $P_A(B)=\\dfrac{P(A\\cap B)}{P(A)}$, on tire $P(A\\cap B)=P(A)\\times P_A(B)$.',
           'Ce produit ne donne pas $P(B)$ : il ne compte que le chemin qui passe par $A$.'],
          HINT_PRODUIT),
    choix('On connaît $P(A)$ et $P_A(B)$, et l\'on cherche $P(B)$. Que faut-il en penser ?',
          'Il manque une donnée, par exemple $P_{\\overline{A}}(B)$ : $B$ peut aussi se réaliser '
          'avec $\\overline{A}$.',
          ['C\'est suffisant : $P(B)=P(A)\\times P_A(B)$.',
           'C\'est suffisant : $P(B)=P_A(B)$.',
           'C\'est suffisant : $P(B)=\\dfrac{P_A(B)}{P(A)}$.'],
          ['$P(A)\\times P_A(B)=P(A\\cap B)$ : c\'est seulement la part de $B$ qui passe par $A$.',
           'D\'après la formule des probabilités totales, $P(B)=P(A\\cap B)+P(\\overline{A}\\cap B)$ : '
           'il faut aussi $P(\\overline{A}\\cap B)$, ou $P_{\\overline{A}}(B)$.'],
          'Dessine l\'arbre : combien de chemins mènent à $B$ ?'),
    choix('Dans un restaurant, ${{x}}\\,\\%$ des clients prennent un dessert. Parmi les clients qui '
          'prennent un dessert, ${{y}}\\,\\%$ prennent aussi un café.\n\nOn cherche la proportion '
          'de clients qui prennent un dessert **et** un café. Quel calcul faut-il faire ?',
          '${{eval:x/100;d}}\\times{{eval:y/100;d}}$',
          ['$\\dfrac{ {{eval:y/100;d}} }{ {{eval:x/100;d}} }$',
           '${{eval:x/100;d}}+{{eval:y/100;d}}$',
           'Aucun : la réponse est ${{eval:y/100;d}}$.'],
          ['On note $D$ « dessert » et $C$ « café » : $P(D)={{eval:x/100;d}}$ et, parmi les '
           'clients qui prennent un dessert, $P_D(C)={{eval:y/100;d}}$.',
           'On cherche $P(D\\cap C)=P(D)\\times P_D(C)={{eval:x/100;d}}\\times{{eval:y/100;d}}$.'],
          '« Parmi les clients qui prennent un dessert » donne une probabilité conditionnelle.',
          [var('x', '20..45'), var('y', '50..80')]),
]
g2s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4, {'x': 30, 'y': 60})
ecrire('G2-methode-que-calculer-avec-p-a-et-p-a-de-b', modele(
    'Méthode : que calculer avec P(A) et P_A(B) ?',
    'Choisir la démarche sans calculer : de P(A) et P_A(B), on tire P(A ∩ B) par un produit, '
    'pas P(B).',
    1, g2, g2s, R_2_390))

# G3 — tableau croisé : quelle division ? (2-396)
TABLEAU = ('|  | Externe | Demi-pensionnaire | Total |\n|---|---|---|---|\n'
           '| Fille | ${{a}}$ | ${{b}}$ | ${{eval:a+b}}$ |\n'
           '| Garçon | ${{c}}$ | ${{d}}$ | ${{eval:c+d}}$ |\n'
           '| Total | ${{eval:a+c}}$ | ${{eval:b+d}}$ | ${{eval:a+b+c+d}}$ |')
INTRO_G3 = ('Le tableau donne la répartition des élèves de première d\'un lycée.\n\n' + TABLEAU
            + '\n\nOn choisit un élève de première au hasard. ')
V_G3 = [var('a', '20..60'), var('b', '20..60'), var('c', '20..60'), var('d', '20..60')]
C_G3 = ['a != d']
FB = '$\\dfrac{ {{b}} }{ {{eval:a+b}} }$'
BN = '$\\dfrac{ {{b}} }{ {{eval:a+b+c+d}} }$'
BD = '$\\dfrac{ {{b}} }{ {{eval:b+d}} }$'
FN = '$\\dfrac{ {{eval:a+b}} }{ {{eval:a+b+c+d}} }$'
DN = '$\\dfrac{ {{eval:b+d}} }{ {{eval:a+b+c+d}} }$'
HINT_G3 = ('Repère d\'abord **dans quel groupe** on choisit : c\'est son effectif qui va au '
           'dénominateur.')
g3 = [
    choix(INTRO_G3 + 'Quel calcul donne la probabilité que l\'élève soit demi-pensionnaire '
          '**sachant que** c\'est une fille ?', FB, [BN, BD, FN],
          ['On se place parmi les ${{eval:a+b}}$ filles ; ${{b}}$ d\'entre elles sont '
           'demi-pensionnaires.',
           'La probabilité cherchée est donc $\\dfrac{ {{b}} }{ {{eval:a+b}} }$ (et non sur le '
           'total des élèves, ni sur le total des demi-pensionnaires).'],
          HINT_G3, V_G3, C_G3),
    choix(INTRO_G3 + 'Quel calcul donne la proportion de filles **parmi les** demi-pensionnaires ?',
          BD, [FB, BN, DN],
          ['On se place parmi les ${{eval:b+d}}$ demi-pensionnaires ; ${{b}}$ d\'entre eux sont des '
           'filles.',
           'La probabilité cherchée est donc $\\dfrac{ {{b}} }{ {{eval:b+d}} }$.'],
          HINT_G3, V_G3, C_G3),
    choix(INTRO_G3 + 'Quel calcul donne la probabilité que l\'élève soit une fille **et** soit '
          'demi-pensionnaire ?', BN, [FB, BD, FN],
          ['« Et » : on ne se restreint à aucun groupe, on choisit parmi les ${{eval:a+b+c+d}}$ '
           'élèves.',
           '${{b}}$ élèves sont à la fois des filles et des demi-pensionnaires : la probabilité est '
           '$\\dfrac{ {{b}} }{ {{eval:a+b+c+d}} }$.'],
          'Dans « une fille **et** demi-pensionnaire », on ne se restreint à aucun groupe.',
          V_G3, C_G3),
]
V = {'a': 30, 'b': 45, 'c': 35, 'd': 40}
g3s = specs_choix(0, 4, V) + specs_choix(1, 4, V) + specs_choix(2, 4, V)
ecrire('G3-methode-tableau-croise-quelle-division', modele(
    'Méthode : dans un tableau croisé, quelle division ?',
    'Choisir le quotient d\'effectifs qui donne une probabilité conditionnelle ou une intersection.',
    1, g3, g3s, R_2_396))

# G4 — quelle probabilité est demandée ? (2-400)
INTRO_G4 = ('Un test de dépistage d\'une maladie est proposé à une population. On choisit une '
            'personne au hasard et on note $M$ l\'évènement « la personne est malade » et $T$ '
            'l\'évènement « le test de la personne est positif ».\n\n')
HINT_G4 = ('Cherche le groupe dans lequel on se place (« parmi », « sachant que », « une personne '
           'qui… ») : c\'est la condition, écrite en indice.')
g4 = [
    choix(INTRO_G4 + 'Quelle notation désigne la probabilité qu\'**une personne malade** ait un '
          'test positif ?', '$P_M(T)$', ['$P_T(M)$', '$P(M\\cap T)$', '$P(T)$'],
          ['On se place parmi les personnes malades : la condition est $M$. On cherche la '
           'probabilité de $T$ sachant $M$, notée $P_M(T)$.'],
          HINT_G4),
    choix(INTRO_G4 + 'Quelle notation désigne la probabilité qu\'**une personne dont le test est '
          'positif** soit malade ?', '$P_T(M)$', ['$P_M(T)$', '$P(M\\cap T)$', '$P(M)$'],
          ['On se place parmi les personnes au test positif : la condition est $T$. On cherche '
           '$P_T(M)$.',
           'Ce n\'est pas $P_M(T)$ : les deux nombres sont en général très différents (faux '
           'positifs).'],
          HINT_G4),
    choix(INTRO_G4 + 'Quelle notation désigne la probabilité qu\'une personne soit malade **et** '
          'ait un test positif ?', '$P(M\\cap T)$', ['$P_M(T)$', '$P_T(M)$', '$P(T)$'],
          ['« Et » sans groupe imposé : c\'est l\'intersection, $P(M\\cap T)$.'],
          'Dans cette phrase, se place-t-on dans un groupe particulier ?'),
    choix(INTRO_G4 + 'Quelle notation désigne la proportion de tests négatifs **parmi les '
          'personnes non malades** ?', '$P_{\\overline{M}}(\\overline{T})$',
          ['$P_{\\overline{T}}(\\overline{M})$', '$P(\\overline{M}\\cap\\overline{T})$',
           '$1-P_M(T)$'],
          ['On se place parmi les personnes non malades : la condition est $\\overline{M}$. On '
           'cherche la probabilité de $\\overline{T}$ sachant $\\overline{M}$, notée '
           '$P_{\\overline{M}}(\\overline{T})$.',
           '$1-P_M(T)=P_M(\\overline{T})$ concerne les malades, pas les non-malades.'],
          HINT_G4),
]
g4s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4) + specs_choix(3, 4)
ecrire('G4-methode-quelle-probabilite-est-demandee', modele(
    'Méthode : quelle probabilité est demandée ?',
    'Reconnaître dans une phrase P_M(T), P_T(M) ou P(M ∩ T) (test de dépistage).',
    1, g4, g4s, R_2_400))

# G5 — « 30 % des A sont B » : c'est P_A(B) (2-395)
INTRO_G5 = ('Dans un club de sport, on choisit un adhérent au hasard. On note $M$ l\'évènement '
            '« l\'adhérent est mineur » et $C$ l\'évènement « l\'adhérent fait de la compétition ».\n\n')
HINT_G5 = ('Dans la phrase, repère le groupe de référence (« des mineurs », « des adhérents », '
           '« parmi… ») : si ce n\'est pas tout le club, c\'est une probabilité conditionnelle.')
OPTIONS_G5 = ['$P_M(C)$', '$P(M\\cap C)$', '$P_C(M)$', '$P(C)$']
g5 = [
    choix(INTRO_G5 + '${{x}}\\,\\%$ des mineurs du club font de la compétition. Le nombre '
          '${{eval:x/100;d}}$ est :', OPTIONS_G5[0], OPTIONS_G5[1:],
          ['« des mineurs » : le groupe de référence est celui des mineurs, la condition est $M$. '
           'C\'est $P_M(C)$.'],
          HINT_G5, [var('x', '20..60')]),
    choix(INTRO_G5 + '${{x}}\\,\\%$ des adhérents du club sont des mineurs qui font de la '
          'compétition. Le nombre ${{eval:x/100;d}}$ est :', '$P(M\\cap C)$',
          ['$P_M(C)$', '$P_C(M)$', '$P(M)$'],
          ['« des adhérents du club » : le groupe de référence est tout le club. L\'adhérent est '
           'mineur **et** fait de la compétition : c\'est $P(M\\cap C)$.'],
          HINT_G5, [var('x', '5..20')]),
    choix(INTRO_G5 + 'Parmi les adhérents qui font de la compétition, ${{x}}\\,\\%$ sont mineurs. '
          'Le nombre ${{eval:x/100;d}}$ est :', '$P_C(M)$',
          ['$P_M(C)$', '$P(M\\cap C)$', '$P(M)$'],
          ['« Parmi les adhérents qui font de la compétition » : la condition est $C$. C\'est '
           '$P_C(M)$.'],
          HINT_G5, [var('x', '20..60')]),
    choix(INTRO_G5 + '${{x}}\\,\\%$ des adultes du club ne font pas de compétition. Le nombre '
          '${{eval:x/100;d}}$ est :', '$P_{\\overline{M}}(\\overline{C})$',
          ['$P(\\overline{M}\\cap\\overline{C})$', '$P_{\\overline{C}}(\\overline{M})$',
           '$P_M(\\overline{C})$'],
          ['Les adultes sont les adhérents non mineurs : la condition est $\\overline{M}$. Ils ne '
           'font pas de compétition : c\'est $P_{\\overline{M}}(\\overline{C})$.'],
          HINT_G5, [var('x', '40..80')]),
]
g5s = (specs_choix(0, 4, {'x': 40}) + specs_choix(1, 4, {'x': 12}) + specs_choix(2, 4, {'x': 25})
       + specs_choix(3, 4, {'x': 70}))
ecrire('G5-methode-pourcentage-et-probabilite-conditionnelle', modele(
    'Méthode : un pourcentage, quelle probabilité ?',
    'Traduire « x % des A sont B », « x % des adhérents sont A et B », « parmi les B » en '
    'P_A(B), P(A ∩ B) ou P_B(A).',
    1, g5, g5s, R_2_395))

# =============================================================================================
# H. Arbres pondérés et probabilités totales · Méthodes
# =============================================================================================

HINT_H1 = ('Au premier niveau, on place l\'évènement dont l\'énoncé donne la probabilité **sans '
           'condition** ; au second, les probabilités « parmi… ».')
h1 = [
    choix('Une usine fabrique des pièces sur deux machines $A$ et $B$. La machine $A$ fabrique '
          '${{x}}\\,\\%$ des pièces. ${{y}}\\,\\%$ des pièces fabriquées par $A$ sont défectueuses, et '
          '${{z}}\\,\\%$ de celles fabriquées par $B$. On note $D$ l\'évènement « la pièce est '
          'défectueuse ».\n\nPour représenter la situation par un arbre pondéré, que place-t-on au '
          'premier niveau ?',
          'La machine ($A$ ou $B$) : l\'énoncé donne $P(A)$ sans condition.',
          ['L\'état de la pièce ($D$ ou $\\overline{D}$) : c\'est ce qui intéresse l\'usine.',
           'Peu importe : les deux arbres se remplissent avec les données de l\'énoncé.',
           'La machine, car l\'énoncé en parle en premier.'],
          ['L\'énoncé donne $P(A)={{eval:x/100;d}}$, puis $P_A(D)$ et $P_B(D)$ : les probabilités '
           'de $D$ sont données **sachant** la machine.',
           'La machine va donc au premier niveau, et $D$ au second. L\'autre arbre demanderait '
           '$P(D)$, que l\'énoncé ne donne pas.'],
          HINT_H1, [var('x', '30..70'), var('y', '2..6'), var('z', '2..6')], ['y != z']),
    choix('Une usine fabrique des pièces sur deux machines $A$ et $B$. ${{x}}\\,\\%$ des pièces '
          'sont défectueuses. Parmi les pièces défectueuses, ${{y}}\\,\\%$ viennent de la machine '
          '$A$ ; parmi les pièces sans défaut, ${{z}}\\,\\%$ viennent de $A$. On note $D$ '
          'l\'évènement « la pièce est défectueuse ».\n\nPour représenter la situation par un arbre '
          'pondéré, que place-t-on au premier niveau ?',
          'L\'état de la pièce ($D$ ou $\\overline{D}$) : l\'énoncé donne $P(D)$ sans condition.',
          ['La machine ($A$ ou $B$) : la pièce est fabriquée avant d\'être contrôlée.',
           'La machine ($A$ ou $B$) : on cherche souvent $P(A)$.',
           'Peu importe : les deux arbres se remplissent avec les données de l\'énoncé.'],
          ['L\'énoncé donne $P(D)={{eval:x/100;d}}$, puis $P_D(A)$ et $P_{\\overline{D}}(A)$ : les '
           'probabilités de $A$ sont données **sachant** l\'état de la pièce.',
           'L\'état de la pièce va donc au premier niveau, même si la fabrication vient avant le '
           'contrôle : l\'arbre suit les données, pas l\'ordre chronologique.'],
          HINT_H1, [var('x', '3..9'), var('y', '55..80'), var('z', '35..50')]),
    choix('Une urne contient ${{r}}$ boules rouges et ${{n}}$ boules noires. On tire une boule au '
          'hasard, on ne la remet pas, puis on tire une deuxième boule.\n\nPour représenter cette '
          'expérience par un arbre pondéré, que place-t-on au premier niveau ?',
          'La couleur de la première boule.',
          ['La couleur de la deuxième boule.',
           'La couleur la plus fréquente dans l\'urne.',
           'Peu importe : les deux tirages ont les mêmes probabilités.'],
          ['On connaît les probabilités du premier tirage sans condition : '
           '$\\dfrac{ {{r}} }{ {{eval:r+n}} }$ pour rouge.',
           'Celles du deuxième tirage dépendent de la première boule (elle n\'est pas remise) : '
           'elles vont au second niveau.'],
          'De quel tirage connaît-on les probabilités sans rien savoir d\'autre ?',
          [var('r', '3..6'), var('n', '2..5')], ['r != n']),
]
h1s = (specs_choix(0, 4, {'x': 60, 'y': 3, 'z': 5}) + specs_choix(1, 4, {'x': 5, 'y': 70, 'z': 40})
       + specs_choix(2, 4, {'r': 4, 'n': 3}))
ecrire('H1-methode-premier-niveau-de-l-arbre', modele(
    'Méthode : d\'un énoncé à l\'arbre, quel premier niveau ?',
    'Choisir l\'évènement du premier niveau d\'un arbre pondéré d\'après les données de l\'énoncé.',
    1, h1, h1s, R_2_393))

# H2 — pour P(B), les probabilités totales (1SPE-340)
INTRO_H2 = ('Une usine fabrique des pièces sur deux machines $A$ et $B$. La machine $A$ fabrique '
            '${{x}}\\,\\%$ des pièces. ${{y}}\\,\\%$ des pièces fabriquées par $A$ sont '
            'défectueuses, et ${{z}}\\,\\%$ de celles fabriquées par $B$. On choisit une pièce au '
            'hasard et on note $D$ l\'évènement « la pièce est défectueuse ».\n\n')
V_H2 = [var('x', '30..70'), var('y', '2..6'), var('z', '2..6')]
HINT_H2 = 'Dessine l\'arbre et repère les chemins qui réalisent l\'évènement cherché.'
h2 = [
    choix(INTRO_H2 + 'On cherche la probabilité que la pièce soit défectueuse. Quelle démarche '
          'faut-il suivre ?',
          'Additionner les probabilités des deux chemins qui mènent à $D$ (probabilités totales).',
          ['Additionner ${{eval:y/100;d}}$ et ${{eval:z/100;d}}$.',
           'Prendre la probabilité du seul chemin « $A$ puis $D$ ».',
           'Faire la moyenne de ${{eval:y/100;d}}$ et ${{eval:z/100;d}}$.'],
          ['Une pièce défectueuse vient de $A$ ou de $B$ : deux chemins mènent à $D$.',
           'D\'après la formule des probabilités totales, $P(D)=P(A)\\times P_A(D)+P(B)\\times '
           'P_B(D)$.',
           'La moyenne simple ne tient pas compte de la part de chaque machine.'],
          HINT_H2, V_H2, ['y != z', 'x != 50']),
    choix(INTRO_H2 + 'On cherche la probabilité que la pièce soit défectueuse **et** fabriquée '
          'par $A$. Quelle démarche faut-il suivre ?',
          'Multiplier les probabilités le long du chemin « $A$ puis $D$ ».',
          ['Additionner les probabilités des deux chemins qui mènent à $D$.',
           'Prendre ${{eval:y/100;d}}$, la probabilité écrite sur la branche de $A$ vers $D$.',
           'Additionner ${{eval:x/100;d}}$ et ${{eval:y/100;d}}$.'],
          ['On cherche $P(A\\cap D)$ : un seul chemin, « $A$ puis $D$ ».',
           '$P(A\\cap D)=P(A)\\times P_A(D)$ : on multiplie le long du chemin.',
           '${{eval:y/100;d}}$ est $P_A(D)$, la probabilité de $D$ **parmi** les pièces de $A$.'],
          HINT_H2, V_H2, ['y != z']),
    choix('Une usine fabrique des pièces sur trois machines $A$, $B$ et $C$. On connaît la part de '
          'chaque machine dans la production et, pour chacune, la proportion de pièces '
          'défectueuses. On choisit une pièce au hasard et on note $D$ l\'évènement « la pièce est '
          'défectueuse ».\n\nPour calculer $P(D)$, quelle démarche faut-il suivre ?',
          'Additionner les probabilités des trois chemins qui mènent à $D$.',
          ['Additionner les trois proportions de pièces défectueuses.',
           'Additionner les probabilités de deux chemins seulement : $D$ et $\\overline{D}$ '
           'suffisent.',
           'Multiplier les trois proportions de pièces défectueuses.'],
          ['$A$, $B$ et $C$ forment une partition de l\'univers : trois chemins mènent à $D$.',
           '$P(D)=P(A)\\,P_A(D)+P(B)\\,P_B(D)+P(C)\\,P_C(D)$.'],
          'Combien de chemins de l\'arbre mènent à $D$ ?'),
]
h2s = (specs_choix(0, 4, {'x': 60, 'y': 3, 'z': 5}) + specs_choix(1, 4, {'x': 60, 'y': 3, 'z': 5})
       + specs_choix(2, 4))
ecrire('H2-methode-quand-utiliser-les-probabilites-totales', modele(
    'Méthode : quand utiliser les probabilités totales ?',
    'Choisir entre un chemin (intersection) et la somme des chemins (probabilités totales).',
    2, h2, h2s, R_340))

# H3 — calculer P_B(A) : étapes à ranger (2-400)
HINT_H3 = ('$P_D(A)=\\dfrac{P(A\\cap D)}{P(D)}$ : quelles quantités faut-il obtenir avant de '
           'diviser ?')
h3 = [
    ranger('Sur un arbre pondéré, l\'évènement $A$ est au premier niveau et $D$ au second. On '
           'cherche $P_D(A)$. Remets les étapes dans l\'ordre.',
           ['Lire sur l\'arbre $P(A)$ et $P_A(D)$.',
            'Calculer $P(A\\cap D)=P(A)\\times P_A(D)$.',
            'Ajouter la probabilité de l\'autre chemin qui mène à $D$ : on obtient $P(D)$.',
            'Diviser $P(A\\cap D)$ par $P(D)$.'],
           ['On commence par le chemin « $A$ puis $D$ » : $P(A\\cap D)=P(A)\\times P_A(D)$.',
            'Les probabilités totales donnent $P(D)=P(A\\cap D)+P(\\overline{A}\\cap D)$.',
            'Enfin $P_D(A)=\\dfrac{P(A\\cap D)}{P(D)}$.'],
           HINT_H3),
    ranger('Un test de dépistage : on connaît la proportion de malades $P(M)$, $P_M(T)$ et '
           '$P_{\\overline{M}}(T)$, où $T$ est l\'évènement « le test est positif ». On cherche la '
           'probabilité qu\'une personne au test positif soit malade. Remets les étapes dans '
           'l\'ordre.',
           ['Construire l\'arbre : $M$ au premier niveau, $T$ au second.',
            'Calculer $P(M\\cap T)=P(M)\\times P_M(T)$.',
            'Calculer $P(T)=P(M\\cap T)+P(\\overline{M}\\cap T)$.',
            'Calculer $P_T(M)=\\dfrac{P(M\\cap T)}{P(T)}$.'],
           ['L\'arbre suit les données : $P(M)$ sans condition, puis $T$ sachant $M$ ou '
            '$\\overline{M}$.',
            'On cherche $P_T(M)=\\dfrac{P(M\\cap T)}{P(T)}$ : il faut $P(M\\cap T)$ (un chemin), '
            'puis $P(T)$ (probabilités totales), puis le quotient.'],
           'On cherche $P_T(M)$ : écris sa définition, puis repère ce que l\'arbre ne donne pas '
           'directement.'),
]
h3s = specs_ranger(0, ordre('H3-0')) + specs_ranger(1, ordre('H3-1'))
ecrire('H3-methode-calculer-une-probabilite-inverse-etapes', modele(
    'Méthode : calculer une probabilité « inverse » (étapes)',
    'Remettre dans l\'ordre les étapes du calcul de P_D(A) à partir d\'un arbre où A est au '
    'premier niveau.',
    2, h3, h3s, R_2_400, delay=90))

# H4 — quels chemins additionner ? (1SPE-421)
ARBRE_H4 = ('```probtree\nA:{{eval:a/10;d}}\n  B:{{eval:b/10;d}}\n  \\overline{B}:{{eval:1-b/10;d}}\n'
            '\\overline{A}:{{eval:1-a/10;d}}\n  B:{{eval:c/10;d}}\n  \\overline{B}:{{eval:1-c/10;d}}\n```')
V_H4 = [var('a', '2..8'), var('b', '1..9'), var('c', '1..9')]
CHEMINS_H4 = ['$A$ puis $\\overline{B}$', '$\\overline{A}$ puis $\\overline{B}$', '$A$ puis $B$',
              '$\\overline{A}$ puis $B$']
HINT_H4 = 'Un chemin réalise l\'évènement cherché quand il se termine par cet évènement.'
ARBRE_H4C = ('```probtree\nA_1:{{eval:a/10;d}}\n  B:{{eval:b/10;d}}\n  \\overline{B}:{{eval:1-b/10;d}}\n'
             'A_2:{{eval:c/10;d}}\n  B:{{eval:d/10;d}}\n  \\overline{B}:{{eval:1-d/10;d}}\n'
             'A_3:{{eval:1-a/10-c/10;d}}\n  B:{{eval:f/10;d}}\n  \\overline{B}:{{eval:1-f/10;d}}\n```')
h4 = [
    plusieurs('On considère l\'arbre pondéré ci-dessous.\n\n' + ARBRE_H4 + '\n\nPour calculer '
              '$P(\\overline{B})$ avec la formule des probabilités totales, quels chemins faut-il '
              'additionner ? Coche-les tous.', CHEMINS_H4, [0, 1],
              ['$\\overline{B}$ se réalise avec $A$ ou avec $\\overline{A}$ : les chemins « $A$ puis '
               '$\\overline{B}$ » et « $\\overline{A}$ puis $\\overline{B}$ ».',
               '$P(\\overline{B})=P(A\\cap\\overline{B})+P(\\overline{A}\\cap\\overline{B})$.'],
              HINT_H4, V_H4),
    plusieurs('On considère l\'arbre pondéré ci-dessous.\n\n' + ARBRE_H4 + '\n\nPour calculer '
              '$P(A\\cap\\overline{B})$, quels chemins faut-il prendre ? Coche-les tous.',
              CHEMINS_H4, [0],
              ['$A\\cap\\overline{B}$ : $A$ **et** $\\overline{B}$, un seul chemin, « $A$ puis '
               '$\\overline{B}$ ».',
               'On multiplie le long de ce chemin ; on n\'additionne rien.'],
              'Une intersection correspond à un seul chemin de l\'arbre.', V_H4),
    plusieurs('Les évènements $A_1$, $A_2$ et $A_3$ forment une partition de l\'univers.\n\n'
              + ARBRE_H4C + '\n\nPour calculer $P(B)$, quels chemins faut-il additionner ? '
              'Coche-les tous.',
              ['$A_1$ puis $B$', '$A_2$ puis $B$', '$A_3$ puis $B$', '$A_1$ puis $\\overline{B}$',
               '$A_3$ puis $\\overline{B}$'], [0, 1, 2],
              ['$B$ se réalise avec $A_1$, $A_2$ ou $A_3$ : trois chemins se terminent par $B$.',
               '$P(B)=P(A_1\\cap B)+P(A_2\\cap B)+P(A_3\\cap B)$.'],
              HINT_H4,
              [var('a', '2..5'), var('c', '2..4'), var('b', '1..9'), var('d', '1..9'),
               var('f', '1..9')], ['a + c <= 8']),
]
V4 = {'a': 4, 'b': 3, 'c': 6}
V4C = {'a': 3, 'c': 4, 'b': 2, 'd': 5, 'f': 7}
h4s = [spec('Les deux chemins vers B barre', 0, '0;1', 'correct', V4),
       spec('Incomplet : un seul des deux chemins', 0, '0', 'unoptimal_form', V4),
       spec('Erreur : chemins vers B', 0, '2;3', 'incorrect', V4),
       spec('Erreur : les chemins par A', 0, '0;2', 'incorrect', V4),
       spec('Un seul chemin', 1, '0', 'correct', V4),
       spec('Erreur : les deux chemins vers B barre', 1, '0;1', 'incorrect', V4),
       spec('Erreur : les chemins par A', 1, '0;2', 'incorrect', V4),
       spec('Trois chemins vers B', 2, '0;1;2', 'correct', V4C),
       spec('Incomplet : deux chemins sur trois', 2, '0;1', 'unoptimal_form', V4C),
       spec('Erreur : les chemins par A_1 et A_3', 2, '0;2;3;4', 'incorrect', V4C)]
ecrire('H4-methode-quels-chemins-additionner', modele(
    'Méthode : quels chemins additionner ?',
    'Cocher sur un arbre les chemins qui donnent une probabilité totale, ou le seul chemin d\'une '
    'intersection.',
    2, h4, h4s, R_421))

# H5 — ce qu'on peut retrouver (1SPE-340)
HINT_H5 = ('Écris la formule des probabilités totales et regarde quelle quantité y reste '
           'inconnue.')
h5 = [
    choix('On connaît $P(A)$, $P_A(B)$ et $P(B)$, avec $0<P(A)<1$. Que peut-on retrouver, et '
          'comment ?',
          '$P_{\\overline{A}}(B)$, en résolvant $P(B)=P(A)\\,P_A(B)+P(\\overline{A})\\,x$ '
          'd\'inconnue $x$.',
          ['$P_{\\overline{A}}(B)=1-P_A(B)$.',
           '$P_{\\overline{A}}(B)=P(B)-P_A(B)$.',
           'Rien : il manque une donnée.'],
          ['Dans la formule des probabilités totales, $P(B)=P(A)\\,P_A(B)+P(\\overline{A})\\,'
           'P_{\\overline{A}}(B)$, tout est connu sauf $P_{\\overline{A}}(B)$ '
           '($P(\\overline{A})=1-P(A)$).',
           'On résout cette équation du premier degré. Attention : $1-P_A(B)=P_A(\\overline{B})$, '
           'pas $P_{\\overline{A}}(B)$.'],
          HINT_H5),
    choix('On connaît $P_A(B)$, $P_{\\overline{A}}(B)$ et $P(B)$, avec $P_A(B)\\neq '
          'P_{\\overline{A}}(B)$. Que peut-on retrouver, et comment ?',
          '$P(A)$, en résolvant $P(B)=x\\,P_A(B)+(1-x)\\,P_{\\overline{A}}(B)$ d\'inconnue $x$.',
          ['$P(A)=\\dfrac{P(B)}{P_A(B)}$.',
           '$P(A)=P(B)\\times P_A(B)$.',
           'Rien : il manque une donnée.'],
          ['On note $x=P(A)$ ; alors $P(\\overline{A})=1-x$.',
           'La formule des probabilités totales donne $P(B)=x\\,P_A(B)+(1-x)\\,'
           'P_{\\overline{A}}(B)$ : une équation d\'inconnue $x$.',
           '$\\dfrac{P(B)}{P_A(B)}$ oublie le chemin qui passe par $\\overline{A}$.'],
          HINT_H5),
    choix('On connaît $P(A)$, $P_A(B)$ et $P_{\\overline{A}}(\\overline{B})$. Comment obtenir '
          '$P(B)$ ?',
          '$P(B)=P(A)\\,P_A(B)+P(\\overline{A})\\,\\left(1-P_{\\overline{A}}(\\overline{B})\\right)$',
          ['$P(B)=P(A)\\,P_A(B)+P(\\overline{A})\\,P_{\\overline{A}}(\\overline{B})$',
           '$P(B)=P(A)\\,P_A(B)$',
           'On ne peut pas : il manque $P_{\\overline{A}}(B)$.'],
          ['On complète d\'abord l\'arbre : $P_{\\overline{A}}(B)=1-P_{\\overline{A}}(\\overline{B})$ '
           '(branches issues d\'un même nœud).',
           'Puis les probabilités totales : $P(B)=P(A)\\,P_A(B)+P(\\overline{A})\\,'
           'P_{\\overline{A}}(B)$.'],
          'Complète d\'abord l\'arbre : quelle est la somme des probabilités des branches issues '
          'd\'un même nœud ?'),
]
h5s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4)
ecrire('H5-methode-ce-que-l-on-peut-retrouver', modele(
    'Méthode : avec trois probabilités, que peut-on retrouver ?',
    'Utiliser la formule des probabilités totales comme une équation pour retrouver une '
    'probabilité manquante.',
    2, h5, h5s, R_340))

# =============================================================================================
# I. Espérance · Méthodes
# =============================================================================================

DE = ('Un jeu consiste à lancer un dé cubique équilibré. Pour jouer, on paie ${{m}}$ €. Si on '
      'obtient $6$, on reçoit ${{a}}$ € ; sinon, on ne reçoit rien.')
i1 = [
    choix(DE + '\n\nPour savoir si ce jeu est favorable au joueur, que fait-on ?',
          'On calcule l\'espérance du gain algébrique $G$ (somme reçue moins la mise) et on la '
          'compare à $0$.',
          ['On compare la mise au plus gros gain possible.',
           'On calcule la probabilité de gagner quelque chose et on la compare à $\\dfrac12$.',
           'On calcule l\'espérance de la somme reçue et on la compare à $0$.'],
          ['Le jeu est favorable au joueur quand, en moyenne sur un grand nombre de parties, il '
           'gagne de l\'argent : $E(G)>0$.',
           'La somme reçue est toujours positive : il faut retirer la mise.'],
          'Que représente l\'espérance d\'un gain sur un grand nombre de parties ?',
          [var('m', '1..3'), var('a', '4..9')]),
    choix('Dans un jeu, on note $G$ le gain algébrique du joueur (en euros), mise déduite. On a '
          'calculé $E(G)={{eval:-k/10;d}}$. Que peut-on conclure ?',
          'Le jeu est défavorable au joueur : sur un grand nombre de parties, il perd en moyenne '
          '${{eval:k/10;d}}$ € par partie.',
          ['Le joueur perd ${{eval:k/10;d}}$ € à chaque partie.',
           'Le jeu est favorable au joueur, car il peut gagner.',
           'Le jeu est équitable, car $E(G)$ est proche de $0$.'],
          ['$E(G)<0$ : le jeu est défavorable au joueur.',
           'L\'espérance est une moyenne sur un grand nombre de parties : à une partie donnée, le '
           'joueur peut gagner.'],
          'Compare $E(G)$ à $0$, et souviens-toi que l\'espérance est une moyenne.',
          [var('k', '1..9')]),
    choix('Dans un jeu, la mise est de ${{m}}$ €. On note $X$ la somme reçue par le joueur (en '
          'euros) et on a calculé $E(X)$. Pour savoir si le jeu est favorable au joueur, que '
          'fait-on ?',
          'On compare $E(X)$ à la mise, ${{m}}$ €.',
          ['On compare $E(X)$ à $0$.',
           'On compare $E(X)$ à $1$.',
           'On compare $E(X)$ à la plus grande valeur de $X$.'],
          ['Le gain algébrique est $G=X-{{m}}$, donc $E(G)=E(X)-{{m}}$.',
           '$E(G)>0$ revient à $E(X)>{{m}}$ : on compare $E(X)$ à la mise.'],
          'Écris le gain algébrique $G$ à l\'aide de $X$ et de la mise.',
          [var('m', '2..5')]),
]
i1s = (specs_choix(0, 4, {'m': 2, 'a': 9}) + specs_choix(1, 4, {'k': 3})
       + specs_choix(2, 4, {'m': 3}))
ecrire('I1-methode-un-jeu-est-il-favorable', modele(
    'Méthode : un jeu est-il favorable ?',
    'Choisir la démarche (signe de E(G), ou E(X) comparée à la mise) et interpréter le signe de '
    'E(G).',
    1, i1, i1s, R_358))

# I2 — mise équitable (1SPE-358)
i2 = [
    choix('Dans un jeu, on tire une boule au hasard dans une urne ; selon sa couleur, on reçoit une '
          'somme d\'argent. Pour jouer, il faut d\'abord payer une mise de $m$ euros. On cherche la '
          'mise $m$ qui rend le jeu équitable. Que fait-on ?',
          'On exprime l\'espérance du gain algébrique $E(G)$ en fonction de $m$, puis on résout '
          '$E(G)=0$.',
          ['On prend pour $m$ la plus grosse somme que l\'on peut recevoir.',
           'On exprime $E(G)$ en fonction de $m$, puis on résout $E(G)=1$.',
           'On prend pour $m$ la moyenne des sommes que l\'on peut recevoir, sans tenir compte '
           'des probabilités.'],
          ['Équitable signifie $E(G)=0$ : en moyenne, le joueur ne gagne ni ne perd.',
           'Comme $G=X-m$ ($X$ : somme reçue), $E(G)=E(X)-m$, et $E(G)=0$ donne $m=E(X)$ : la '
           'moyenne **pondérée par les probabilités**.'],
          'Que vaut l\'espérance du gain algébrique d\'un jeu équitable ?'),
    ranger('Dans un jeu, on paie une mise de $m$ euros puis on reçoit une somme qui dépend du '
           'hasard. On cherche la mise qui rend le jeu équitable. Remets les étapes dans l\'ordre.',
           ['Écrire les valeurs possibles du gain algébrique $G$ en fonction de $m$.',
            'Donner la probabilité de chacune de ces valeurs : c\'est la loi de $G$.',
            'Calculer $E(G)$ en fonction de $m$.',
            'Résoudre l\'équation $E(G)=0$.'],
           ['Le gain algébrique vaut « somme reçue moins $m$ » : ses valeurs dépendent de $m$.',
            'On en donne la loi, on calcule $E(G)$, qui dépend de $m$, puis on résout $E(G)=0$.'],
           'Pour résoudre $E(G)=0$, il faut d\'abord savoir calculer $E(G)$ : que demande ce '
           'calcul ?'),
]
i2s = specs_choix(0, 4) + specs_ranger(1, ordre('I2-1'))
ecrire('I2-methode-mise-equitable', modele(
    'Méthode : trouver la mise qui rend un jeu équitable',
    'Choisir la démarche (E(G) en fonction de m, puis E(G) = 0) et en remettre les étapes dans '
    'l\'ordre.',
    2, i2, i2s, R_358, delay=90))

# I3 — étapes du calcul d'une espérance (1SPE-356)
i3 = [
    ranger('On veut calculer l\'espérance d\'une variable aléatoire $X$ définie dans une situation. '
           'Remets les étapes dans l\'ordre.',
           ['Repérer les valeurs possibles de $X$.',
            'Calculer la probabilité de chacune de ces valeurs.',
            'Vérifier que la somme de ces probabilités vaut $1$.',
            'Calculer la somme des produits $x_i\\times P(X=x_i)$.'],
           ['On détermine d\'abord la loi de $X$ : ses valeurs, puis leurs probabilités, dont la '
            'somme doit valoir $1$.',
            'Puis $E(X)=\\sum x_i\\,P(X=x_i)$.'],
           'L\'espérance se calcule à partir de la loi de $X$ : que faut-il connaître pour écrire '
           'cette loi ?'),
    ranger('On lance deux fois une pièce équilibrée et on note $X$ le nombre de « Pile » obtenus. '
           'On veut calculer $E(X)$. Remets les étapes dans l\'ordre.',
           ['Construire l\'arbre des deux lancers.',
            'Écrire, au bout de chaque chemin, la valeur de $X$.',
            'Regrouper les chemins qui donnent la même valeur et additionner leurs probabilités.',
            'Calculer $E(X)=\\sum x_i\\,P(X=x_i)$.'],
           ['L\'arbre donne les issues et leurs probabilités ; chaque chemin donne une valeur de '
            '$X$ ($0$, $1$ ou $2$).',
            'En regroupant les chemins, on obtient la loi de $X$, puis son espérance.'],
           'Quel outil donne toutes les issues de deux lancers et leurs probabilités ?'),
]
i3s = specs_ranger(0, ordre('I3-0')) + specs_ranger(1, ordre('I3-1'))
ecrire('I3-methode-calculer-une-esperance-etapes', modele(
    'Méthode : calculer une espérance (étapes)',
    'Remettre dans l\'ordre les étapes du calcul d\'une espérance : valeurs, loi, somme.',
    1, i3, i3s, R_356, delay=90))

# I4 — linéarité plutôt que la loi de Y (1SPE-351)
HINT_I4 = 'Souviens-toi de la linéarité de l\'espérance : $E(aX+b)=\\ldots$'
i4 = [
    choix('Une entreprise note $X$ le nombre de pannes d\'une machine en un mois ; on sait que '
          '$E(X)={{eval:u/10;d}}$. Chaque mois, l\'entretien coûte un forfait de ${{b}}$ €, plus '
          '${{a}}$ € par panne : le coût mensuel est $Y={{a}}X+{{b}}$.\n\nComment obtenir '
          '$E(Y)$ ?',
          'Calculer ${{a}}\\times{{eval:u/10;d}}+{{b}}$.',
          ['Il faut d\'abord déterminer la loi de $Y$.',
           'Calculer ${{a}}\\times{{eval:u/10;d}}$.',
           'Calculer ${{eval:a+b}}\\times{{eval:u/10;d}}$.'],
          ['Par linéarité de l\'espérance, $E({{a}}X+{{b}})={{a}}\\,E(X)+{{b}}$ : la loi de $Y$ '
           'n\'est pas nécessaire.'],
          HINT_I4,
          [var('u', '5..25'), var('a', '100|150|200|250'), var('b', '20|30|40|50')]),
    choix('Dans un jeu, on paie ${{m}}$ € pour jouer ; on note $X$ la somme reçue, avec '
          '$E(X)={{eval:u/10;d}}$. Le gain algébrique est $G=X-{{m}}$.\n\nComment obtenir '
          '$E(G)$ ?',
          'Calculer ${{eval:u/10;d}}-{{m}}$.',
          ['Il faut d\'abord déterminer la loi de $G$.',
           'Calculer ${{m}}-{{eval:u/10;d}}$.',
           'C\'est ${{eval:u/10;d}}$, car la mise ne change pas l\'espérance.'],
          ['Par linéarité, $E(X-{{m}})=E(X)-{{m}}$.'],
          HINT_I4, [var('u', '10..60'), var('m', '2..5')]),
    choix('On note $X$ la note (sur $20$) d\'un élève tiré au hasard, avec $E(X)={{u}}$. Le '
          'professeur transforme chaque note : la nouvelle note est $Y=20-X$.\n\nComment obtenir '
          '$E(Y)$ ?',
          'Calculer $20-{{u}}$.',
          ['Il faut d\'abord déterminer la loi de $Y$.',
           'Calculer ${{u}}-20$.',
           'Calculer $20+{{u}}$.'],
          ['$Y=-X+20$ : par linéarité, $E(Y)=-E(X)+20=20-E(X)$.'],
          HINT_I4, [var('u', '8..14')]),
]
i4s = (specs_choix(0, 4, {'u': 12, 'a': 150, 'b': 30}) + specs_choix(1, 4, {'u': 25, 'm': 3})
       + specs_choix(2, 4, {'u': 11}))
ecrire('I4-methode-linearite-plutot-que-la-loi', modele(
    'Méthode : espérance de aX + b, sans la loi',
    'Choisir la linéarité de l\'espérance plutôt que la loi de Y = aX + b.',
    2, i4, i4s, R_351))

# =============================================================================================
# J. Espérance · Problèmes (1SPE-358)
# =============================================================================================

ERR_J1_PANNE = 'Tu as oublié que le client paie le contrat même quand l\'appareil tombe en panne.'
ERR_J1_PROBA = ('Tu as retiré tout le coût d\'une réparation : il faut le pondérer par la '
                'probabilité de panne.')
ERR_J1_COUT = 'Tu as oublié le coût des réparations.'
HINT_J1 = ('Donne les deux valeurs possibles du bénéfice $B$ du magasin (avec ou sans panne) et '
           'leurs probabilités, puis calcule $E(B)$.')
GARANTIE = ('Un magasin propose, à l\'achat d\'un appareil, une extension de garantie au prix de '
            '${{p}}$ €. Pendant cette garantie, l\'appareil tombe en panne avec une probabilité de '
            '${{eval:q/100;d}}$ ; une panne coûte alors ${{c}}$ € de réparation au magasin. On '
            'admet qu\'un appareil tombe en panne au plus une fois.\n\nOn note $B$ le bénéfice du '
            'magasin (en euros) sur un contrat de garantie vendu.')
V_J1 = [var('p', '40|45|50|55|60|65|70|75|80|85|90'), var('q', '4..20'), var('c', '150|200|250|300|350|400')]
C_J1 = ['p*100 > q*c']
j1 = [
    variation(GARANTIE + '\n\nCalcule $E(B)$. ' + REPONSE + '\n\n$E(B)=?$', V_J1,
              [case('{{eval:p-q*c/100}}', [
                  erreur('{{eval:p*(1-q/100)-q*c/100}}', ERR_J1_PANNE, 'Contrat non payé en cas de '
                         'panne'),
                  erreur('{{eval:p-c}}', ERR_J1_PROBA, 'Coût non pondéré'),
                  erreur('{{p}}', ERR_J1_COUT, 'Coût oublié'),
              ])],
              ['Sans panne (probabilité ${{eval:1-q/100;d}}$), $B={{p}}$ ; avec une panne '
               '(probabilité ${{eval:q/100;d}}$), $B={{p}}-{{c}}={{eval:p-c}}$.',
               '$E(B)={{p}}\\times{{eval:1-q/100;d}}+({{eval:p-c}})\\times{{eval:q/100;d}}'
               '={{eval:p-q*c/100;d}}$.',
               'En moyenne, le magasin gagne ${{eval:p-q*c/100;d}}$ € par contrat vendu.'],
              HINT_J1, C_J1),
    variation(GARANTIE.replace('au prix de ${{p}}$ €', 'au prix de $p$ euros') + '\n\nQuel est le '
              'prix $p$ minimal pour que le magasin ne perde pas d\'argent en moyenne, '
              'c\'est-à-dire pour que $E(B)\\geqslant 0$ ? ' + REPONSE + '\n\n$p=?$',
              [var('q', '4..20'), var('c', '150|200|250|300|350|400')],
              [case('{{eval:q*c/100}}', [
                  erreur('{{c}}', ERR_J1_PROBA, 'Coût non pondéré'),
                  erreur('{{eval:q*c/(100-q)}}', ERR_J1_PANNE, 'Contrat non payé en cas de panne'),
              ])],
              ['Sans panne, $B=p$ ; avec une panne, $B=p-{{c}}$.',
               '$E(B)=p\\times{{eval:1-q/100;d}}+(p-{{c}})\\times{{eval:q/100;d}}=p-{{eval:q*c/100;d}}$.',
               '$E(B)\\geqslant 0$ équivaut à $p\\geqslant{{eval:q*c/100;d}}$ : le prix minimal est '
               '${{eval:q*c/100;d}}$ €.'],
              'Exprime $E(B)$ en fonction de $p$, puis résous $E(B)\\geqslant 0$.',
              ['q != 10']),
    variation('Un magasin vend une extension de garantie au prix de ${{p}}$ €. Pendant la garantie, '
              'un appareil a une panne légère avec une probabilité de ${{eval:q1/100;d}}$, qui coûte '
              '${{c1}}$ € de réparation au magasin, ou une panne grave avec une probabilité de '
              '${{eval:q2/100;d}}$, qui coûte ${{c2}}$ €. On admet qu\'un appareil a au plus une '
              'panne.\n\nOn note $B$ le bénéfice du magasin (en euros) sur un contrat vendu. Calcule '
              '$E(B)$. ' + REPONSE + '\n\n$E(B)=?$',
              [var('p', '40|45|50|55|60|65|70|75|80|85|90'), var('q1', '5..15'), var('c1', '40|50|60|70|80|90|100'),
               var('q2', '1..5'), var('c2', '200|250|300|350|400|450|500')],
              [case('{{eval:p-(q1*c1+q2*c2)/100}}', [
                  erreur('{{eval:p-c1-c2}}', ERR_J1_PROBA, 'Coûts non pondérés'),
                  erreur('{{eval:p*(1-(q1+q2)/100)-(q1*c1+q2*c2)/100}}', ERR_J1_PANNE,
                         'Contrat non payé en cas de panne'),
                  erreur('{{eval:p-(q1*c1)/100}}',
                         'Tu as oublié la panne grave : chaque issue compte dans l\'espérance.',
                         'Une panne oubliée'),
              ])],
              ['Trois issues : pas de panne ($B={{p}}$, probabilité ${{eval:1-(q1+q2)/100;d}}$), '
               'panne légère ($B={{eval:p-c1}}$, probabilité ${{eval:q1/100;d}}$), panne grave '
               '($B={{eval:p-c2}}$, probabilité ${{eval:q2/100;d}}$).',
               '$E(B)={{p}}-{{eval:q1/100;d}}\\times{{c1}}-{{eval:q2/100;d}}\\times{{c2}}'
               '={{eval:p-(q1*c1+q2*c2)/100;d}}$.'],
              HINT_J1, ['p*100 > q1*c1+q2*c2']),
]
V0 = {'p': 50, 'q': 8, 'c': 250}  # E(B) = 50 − 20 = 30
V1 = {'q': 8, 'c': 250}  # p = 20
V2 = {'p': 60, 'q1': 10, 'c1': 80, 'q2': 2, 'c2': 300}  # 60 − 8 − 6 = 46
j1s = [spec('50 − 0,08 × 250 = 30', 0, '30', 'correct', V0),
       spec('Contrat non payé en cas de panne : 46 − 20 = 26', 0, '26', 'incorrect', V0,
            ERR_J1_PANNE),
       spec('Coût non pondéré : 50 − 250', 0, '-200', 'incorrect', V0, ERR_J1_PROBA),
       spec('Coût oublié : 50', 0, '50', 'incorrect', V0, ERR_J1_COUT),
       spec('Prix minimal 0,08 × 250 = 20', 1, '20', 'correct', V1),
       spec('Coût non pondéré : 250', 1, '250', 'incorrect', V1, ERR_J1_PROBA),
       spec('Contrat non payé : 20/0,92', 1, '\\frac{500}{23}', 'incorrect', V1, ERR_J1_PANNE),
       spec('60 − 8 − 6 = 46', 2, '46', 'correct', V2),
       spec('Coûts non pondérés : 60 − 80 − 300', 2, '-320', 'incorrect', V2, ERR_J1_PROBA),
       spec('Contrat non payé : 60 × 0,88 − 14', 2, '38{,}8', 'incorrect', V2, ERR_J1_PANNE),
       spec('Panne grave oubliée : 60 − 8', 2, '52', 'incorrect', V2,
            'Tu as oublié la panne grave : chaque issue compte dans l\'espérance.')]
ecrire('J1-probleme-extension-de-garantie', modele(
    'Problème : rentabilité d\'une extension de garantie',
    'Espérance du bénéfice d\'un contrat de garantie, prix minimal pour ne pas perdre d\'argent.',
    3, j1, j1s, R_358, delay=240,
    shared={'blankDefaults': {'acceptDecimal': True}},
    options={'constraints': {'spaces': 'off'}}))

# J2 — deux tirages sans remise (1SPE-358)
URNE = ('Une urne contient ${{r}}$ boules rouges et ${{n}}$ boules noires, indiscernables au '
        'toucher. Un joueur tire une boule au hasard, ne la remet pas, puis tire une deuxième '
        'boule. Il reçoit ${{a}}$ € s\'il a tiré deux boules rouges, ${{b}}$ € s\'il a tiré une '
        'seule boule rouge, et rien sinon.')
ARBRE_J2 = ('```probtree\nR:{{r}}/{{eval:r+n}}\n  R:{{eval:r-1}}/{{eval:r+n-1}}\n'
            '  N:{{n}}/{{eval:r+n-1}}\nN:{{n}}/{{eval:r+n}}\n  R:{{r}}/{{eval:r+n-1}}\n'
            '  N:{{eval:n-1}}/{{eval:r+n-1}}\n```')
NN = '(r+n)*(r+n-1)'
EX = '(a*r*(r-1)+2*b*r*n)/(' + NN + ')'
EX_REMISE = '(a*r*r+2*b*r*n)/((r+n)*(r+n))'
EX_SANS2 = '(a*r*(r-1)+b*r*n)/(' + NN + ')'
ERR_J2_REMISE = ('Tu as fait comme si la première boule était remise : au deuxième tirage, il '
                 'reste une boule de moins.')
ERR_J2_DEUX = ('Une seule boule rouge, c\'est deux chemins : rouge puis noire, et noire puis '
               'rouge.')
ERR_J2_MISE = 'Tu as calculé l\'espérance de la somme reçue : retire encore la mise.'
HINT_J2 = ('Fais l\'arbre des deux tirages (sans remise), puis regroupe les chemins selon le '
           'nombre de boules rouges.')
V_J2 = [var('r', '2..4'), var('n', '2..4'), var('a', '6..12'), var('b', '2..4')]
CORR_J2 = ['L\'arbre des deux tirages :\n\n' + ARBRE_J2,
           '$P(\\text{deux rouges})=\\dfrac{ {{r}} }{ {{eval:r+n}} }\\times\\dfrac{ {{eval:r-1}} }'
           '{ {{eval:r+n-1}} }={{eval:r*(r-1)/(' + NN + ')}}$ ; $P(\\text{une rouge})='
           '\\dfrac{ {{r}} }{ {{eval:r+n}} }\\times\\dfrac{ {{n}} }{ {{eval:r+n-1}} }+\\dfrac{ {{n}} }'
           '{ {{eval:r+n}} }\\times\\dfrac{ {{r}} }{ {{eval:r+n-1}} }={{eval:2*r*n/(' + NN + ')}}$.',
           'Espérance de la somme reçue $X$ : $E(X)={{a}}\\times{{eval:r*(r-1)/(' + NN + ')}}+'
           '{{b}}\\times{{eval:2*r*n/(' + NN + ')}}={{eval:' + EX + '}}$.']
j2 = [
    variation(URNE + ' Pour jouer, il paie ${{m}}$ €.\n\nOn note $G$ le gain algébrique du joueur '
              '(en euros, mise déduite). Calcule $E(G)$. ' + REPONSE + '\n\n$E(G)=?$',
              V_J2 + [var('m', '2..5')],
              [case('{{eval:' + EX + '-m}}', [
                  erreur('{{eval:' + EX_REMISE + '-m}}', ERR_J2_REMISE, 'Tirages avec remise'),
                  erreur('{{eval:' + EX_SANS2 + '-m}}', ERR_J2_DEUX, 'Un seul chemin pour une '
                         'rouge'),
                  erreur('{{eval:' + EX + '}}', ERR_J2_MISE, 'Mise oubliée'),
              ])],
              CORR_J2 + ['$G=X-{{m}}$, donc $E(G)=E(X)-{{m}}={{eval:' + EX + '-m}}$.'],
              HINT_J2),
    variation(URNE + ' Pour jouer, il faut d\'abord payer une mise de $m$ euros.\n\nQuelle mise '
              '$m$ rend le jeu équitable ? ' + REPONSE + '\n\n$m=?$', V_J2,
              [case('{{eval:' + EX + '}}', [
                  erreur('{{eval:' + EX_REMISE + '}}', ERR_J2_REMISE, 'Tirages avec remise'),
                  erreur('{{eval:' + EX_SANS2 + '}}', ERR_J2_DEUX, 'Un seul chemin pour une rouge'),
                  erreur('{{eval:(a+b)/2}}',
                         'Tu as fait la moyenne des sommes sans tenir compte de leurs '
                         'probabilités.', 'Moyenne non pondérée'),
              ])],
              CORR_J2 + ['$G=X-m$ : le jeu est équitable quand $E(G)=E(X)-m=0$, soit '
                         '$m=E(X)={{eval:' + EX + '}}$.'],
              HINT_J2),
]
VJ = {'r': 3, 'n': 2, 'a': 10, 'b': 3, 'm': 4}
# P(RR) = 6/20 = 3/10, P(une R) = 12/20 = 3/5 ; E(X) = 3 + 9/5 = 24/5 ; E(G) = 4/5
# avec remise : (90 + 36)/25 = 126/25 ; un seul chemin : (60 + 18)/20 = 39/10
VJ1 = {k: v for k, v in VJ.items() if k != 'm'}
j2s = [spec('E(G) = 24/5 − 4 = 4/5', 0, '\\frac{4}{5}', 'correct', VJ),
       spec('Décimal 0,8', 0, '0{,}8', 'correct', VJ),
       spec('Avec remise : 126/25 − 4', 0, '\\frac{26}{25}', 'incorrect', VJ, ERR_J2_REMISE),
       spec('Un seul chemin : 39/10 − 4', 0, '-\\frac{1}{10}', 'incorrect', VJ, ERR_J2_DEUX),
       spec('Mise oubliée : 24/5', 0, '\\frac{24}{5}', 'incorrect', VJ, ERR_J2_MISE),
       spec('Mise équitable 24/5', 1, '\\frac{24}{5}', 'correct', VJ1),
       spec('Décimal 4,8', 1, '4{,}8', 'correct', VJ1),
       spec('Avec remise : 126/25', 1, '\\frac{126}{25}', 'incorrect', VJ1, ERR_J2_REMISE),
       spec('Un seul chemin : 39/10', 1, '\\frac{39}{10}', 'incorrect', VJ1, ERR_J2_DEUX),
       spec('Moyenne non pondérée : 13/2', 1, '\\frac{13}{2}', 'incorrect', VJ1,
            'Tu as fait la moyenne des sommes sans tenir compte de leurs probabilités.')]
ecrire('J2-probleme-jeu-en-deux-tirages-sans-remise', modele(
    'Problème : jeu en deux tirages sans remise',
    'Loi du gain à l\'aide d\'un arbre (tirages sans remise), espérance du gain, mise équitable.',
    3, j2, j2s, R_358, delay=300,
    shared={'blankDefaults': {'acceptDecimal': True}},
    options={'constraints': {'spaces': 'off'}}))

# =============================================================================================
# K. Python et simulation · Algorithmes (1SPE-365)
# =============================================================================================

PROGRAMME_K = ('```python\nfrom random import random\nfrom math import sqrt\n\n'
               'def X():\n    if random() < 0.{{p}}:\n        return 1\n    return 0\n\n'
               'def proportion_proches(N, n, mu, sigma):\n    compte = 0\n'
               '    for i in range(N):\n        s = 0\n        for j in range(n):\n'
               '            s = s + X()\n        m = s / n\n'
               '        if abs(m - mu) <= 2 * sigma / sqrt(n):\n'
               '            compte = compte + 1\n    return compte / N\n```')
k1 = [
    choix('La fonction `X()` ci-dessous simule une variable aléatoire $X$ qui vaut $1$ avec la '
          'probabilité ${{eval:p/10;d}}$ et $0$ sinon : son espérance est '
          '$\\mu={{eval:p/10;d}}$ et son écart type $\\sigma$.\n\n' + PROGRAMME_K
          + '\n\nQue renvoie l\'appel `proportion_proches(N, n, mu, sigma)` ?',
          'La proportion des $N$ échantillons de taille $n$ dont la moyenne $m$ vérifie '
          '$|m-\\mu|\\leqslant\\dfrac{2\\sigma}{\\sqrt n}$.',
          ['Le nombre des $N$ échantillons dont la moyenne $m$ vérifie '
           '$|m-\\mu|\\leqslant\\dfrac{2\\sigma}{\\sqrt n}$.',
           'La moyenne d\'un échantillon de taille $n$.',
           'La proportion des valeurs simulées de $X$ égales à $\\mu$.'],
          ['La boucle sur `i` simule $N$ échantillons ; pour chacun, la boucle sur `j` additionne '
           '$n$ valeurs de $X$ et `m = s / n` est la moyenne de l\'échantillon.',
           '`compte` compte les échantillons où $|m-\\mu|\\leqslant\\dfrac{2\\sigma}{\\sqrt n}$, '
           'et `compte / N` en est la **proportion**.'],
          'Suis les deux boucles : que représente `m` ? que compte `compte` ? par quoi est-il '
          'divisé ?',
          [var('p', '2..8')], ['p != 5']),
    {'statement': 'On simule des échantillons de taille $n$ d\'une variable aléatoire d\'espérance '
                  '$\\mu$ et d\'écart type $\\sigma$, et l\'on note $m$ la moyenne d\'un '
                  'échantillon.\n\nÉcris la fonction `est_proche(m, mu, sigma, n)` qui renvoie '
                  '`True` si $|m-\\mu|\\leqslant\\dfrac{2\\sigma}{\\sqrt n}$, et `False` sinon.\n\n'
                  '```python-a-ecrire\nfonction: est_proche\ndepart: |\n  from math import sqrt\n\n'
                  '  def est_proche(m, mu, sigma, n):\n      ...\n'
                  'solution: |\n  from math import sqrt\n\n'
                  '  def est_proche(m, mu, sigma, n):\n'
                  '      return abs(m - mu) <= 2 * sigma / sqrt(n)\n'
                  'essais: est_proche(0.52, 0.5, 0.5, 100) ; est_proche(0.62, 0.5, 0.5, 100) ; '
                  'est_proche(3.4, 3.5, 1.7, 400) ; est_proche(-1, 0, 2, 16) ; '
                  'est_proche(1.2, 0, 2, 16) ; est_proche(0.3, 0.5, 0.5, 100)\n```',
     'variables': [], 'conditions': [],
     'correction': {'steps': [
         'La distance entre $m$ et $\\mu$ s\'écrit `abs(m - mu)`, et $\\dfrac{2\\sigma}{\\sqrt n}$ '
         's\'écrit `2 * sigma / sqrt(n)`.',
         'La comparaison `abs(m - mu) <= 2 * sigma / sqrt(n)` vaut déjà `True` ou `False` : on la '
         'renvoie directement. Attention à l\'inégalité **large** : avec `<`, '
         '`est_proche(-1, 0, 2, 16)` renverrait `False`.']},
     'hint': 'La distance entre deux nombres $a$ et $b$ est $|a-b|$, qui s\'écrit `abs(a - b)` en '
             'Python.'},
    choix('On a lancé `proportion_proches(1000, 100, mu, sigma)` pour une variable aléatoire '
          'd\'espérance $\\mu$ et d\'écart type $\\sigma$ : on a obtenu ${{eval:k/1000;d}}$.\n\n'
          'Comment interpréter ce résultat ?',
          'Sur les $1\\,000$ échantillons de taille $100$, environ ${{eval:k/10;d}}\\,\\%$ ont une '
          'moyenne $m$ telle que $|m-\\mu|\\leqslant\\dfrac{2\\sigma}{\\sqrt{100}}$ : c\'est proche '
          'de $95\\,\\%$, comme attendu.',
          ['La moyenne de chaque échantillon vaut environ ${{eval:k/1000;d}}$.',
           'L\'espérance $\\mu$ vaut environ ${{eval:k/1000;d}}$.',
           'Environ ${{eval:k/10;d}}\\,\\%$ des valeurs simulées de $X$ sont égales à $\\mu$.'],
          ['La fonction renvoie la proportion des échantillons dont la moyenne est à une distance '
           'de $\\mu$ au plus égale à $\\dfrac{2\\sigma}{\\sqrt n}$.',
           'Pour des échantillons assez grands, cette proportion est en général proche de '
           '$0{,}95$.'],
          'Que compte la fonction, et par quoi divise-t-elle ?',
          [var('k', '938..962')]),
]
# Case Python : jugée seulement dans le navigateur ; réponse vide = comptée juste d'office par le
# lanceur de specs (test-spec-runner.ts), spec exigée parce que le modèle a des cases ordinaires.
k1s = (specs_choix(0, 4, {'p': 3})
       + [spec('Programme Python (compté juste d\'office)', 1,
               '', 'correct')]
       + specs_choix(2, 4, {'k': 951}))
ecrire('K1-algorithme-n-echantillons-et-ecart-2-sigma', modele(
    'Simuler N échantillons : moyenne à moins de 2σ/√n de l\'espérance',
    'Lire un programme qui simule N échantillons de taille n, écrire le test '
    '|m − μ| ⩽ 2σ/√n en Python, interpréter la proportion obtenue (≈ 0,95).',
    2, k1, k1s, R_365, delay=240))
