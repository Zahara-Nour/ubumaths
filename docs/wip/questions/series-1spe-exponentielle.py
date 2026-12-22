"""Écrit les modèles neufs du chantier series-1spe-exponentielle dans scripts/questions/1spe-series-exponentielle/.

Phase 0 : docs/archive/wip/series-1spe-exponentielle-progress.md, section « Lot des modèles : phase 0 (validation 3) »,
validée par David le 2026-12-12 (« je valide. go ») : 30 modèles (A à J).

- Marqueur « question de cours » (`options.courseQuestion`) sur les Cours et les Méthodes ; les cartes
  portent en plus `options.courseCard` (non évaluables, modèles à part).
- Case choix mélangée : la bonne proposition écrite en premier (index 0). Vrai/faux en
  `melanger: non` (Vrai = 0, Faux = 1). Étapes à ranger : ```ranger, `signe: aucun`, étapes écrites
  dans le bon ordre ; réponses des specs = places dans l'ordre AFFICHÉ (ranger-attendus.ts).
- Cases des Problèmes : erreurs prévues, chacune avec sa spec `incorrect`.
- Un coup de pouce par variation, qui ne donne jamais la réponse. Aucune variable `e` (Euler).

Usage : python3 docs/wip/questions/series-1spe-exponentielle.py scripts/questions/1spe-series-exponentielle
"""
import json
import re
import os
import sys

DOSSIER = sys.argv[1]

EXP = 'Fonctions > Fonction exponentielle'


def R(sous_notion, code):
    return {'noeud': EXP + (' > ' + sous_notion if sous_notion else ''), 'point': code}


R_289 = R(None, '1SPE-289')
R_290 = R('propriétés algébriques', '1SPE-290')
R_291 = R('propriétés algébriques', '1SPE-291')
R_294 = R('propriétés algébriques', '1SPE-294')
R_405 = R('variations', '1SPE-405')
R_406 = R('courbe', '1SPE-406')
R_407 = R('courbe', '1SPE-407')
R_295 = R('dérivée', '1SPE-295')
R_293 = R('croissance et décroissance exponentielles', '1SPE-293')
R_297 = R('croissance et décroissance exponentielles', '1SPE-297')

E = '\\mathrm{e}'

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


# ---------------------------------------------------------------------------------------------
# Briques
# ---------------------------------------------------------------------------------------------


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if status == 'bad_form':
        expected['constraintViolations'] = ['form']
    if message is not None:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def modele(title, description, variations, specs, rangement, level=1, delay=60, cours=True,
           carte=False):
    m = {'rangement': rangement, 'title': title, 'description': description,
         'grades': ['1_SPE'], 'level': level, 'delay': delay, 'status': 'draft', 'shared': {},
         'variations': variations, 'testSpecs': specs}
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    if options:
        m['options'] = options
    return m


def carte(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': variables or [],
            'conditions': conditions or [], 'blanks': [{'expectedAnswer': '0'}],
            'correction': {'steps': steps}, 'hint': hint}


def vrai_faux(affirmation, vrai, steps, hint, variables=None):
    return {'statement': affirmation + VRAI_FAUX, 'variables': variables or [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]}, 'hint': hint}


def ranger(enonce, etapes, steps, hint, variables=None):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': variables or [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def variation(statement, variables, blanks, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs):
    return {'expectedAnswer': attendue, 'expectedErrors': erreurs}


def specs_choix(vi, n, variables=None, juste='Bonne réponse'):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k in range(1, n):
        out.append(spec('Erreur : proposition ' + str(k), vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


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




def case(attendue, erreurs=None):  # noqa: F811 — redéfinie : erreurs facultatives
    c = {'expectedAnswer': attendue}
    arrondi = re.search(r';a(\d)}}$', attendue)
    if arrondi:
        c['precision'] = {'type': 'decimal', 'digits': int(arrondi.group(1))}
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


# Places des étapes à ranger dans l'ordre AFFICHÉ, sous le tirage fixe des specs, relevées par
# scripts/questions/ranger-attendus.ts.
ORDRES = json.loads('{"C2-0":["3","0","1","2"],"C2-1":["3","0","1","2"],"G2-0":["3","0","1","2"],"G2-1":["3","0","1","2"],"I3-0":["3","0","1","2"],"I3-1":["3","0","1","2"]}')


def ordre(cle, n=4):
    return ORDRES.get(cle, [str(k) for k in range(n)])


# =============================================================================================
# A. Définition et nombre e · Cours
# =============================================================================================

a1 = [
    choix('La fonction exponentielle est l\'unique fonction $f$ dérivable sur $\\mathbb{R}$ telle '
          'que :',
          '$f\'=f$ et $f(0)=1$',
          ['$f\'=f$ et $f(0)=0$', '$f\'=1$ et $f(0)=1$', '$f\'=-f$ et $f(0)=1$'],
          ['La fonction exponentielle est l\'unique fonction $f$ dérivable sur $\\mathbb{R}$ '
           'telle que $f\'=f$ et $f(0)=1$ : elle est égale à sa dérivée et vaut $1$ en $0$.'],
          'Deux conditions : l\'une porte sur la dérivée, l\'autre sur la valeur en $0$.'),
    choix('Pour tout réel $x$, $\\exp\'(x)=$',
          '$\\exp(x)$',
          ['$x\\exp(x)$', '$1$', '$x\\exp(x-1)$'],
          ['Par définition, la fonction exponentielle est égale à sa dérivée : '
           '$\\exp\'(x)=\\exp(x)$.'],
          'Que dit la définition de la fonction exponentielle sur sa dérivée ?'),
    choix('$\\exp(0)=$',
          '$1$',
          ['$0$', '$\\mathrm{e}$', '$-1$'],
          ['Par définition, $\\exp(0)=1$.'],
          'La définition donne la valeur de $\\exp$ en un seul point : lequel ?'),
]
a1s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4)
ecrire('A1-cours-definition-de-l-exponentielle', modele(
    'Cours : définition de la fonction exponentielle',
    'Choix : exp est l\'unique fonction dérivable sur R telle que f\' = f et f(0) = 1.',
    a1, a1s, R_289))

a2 = [
    choix('On note $\\mathrm{e}$ le nombre :',
          '$\\exp(1)$',
          ['$\\exp(0)$', '$2{,}718$', '$\\dfrac{1}{\\exp(1)}$'],
          ['Le nombre $\\mathrm{e}$ est l\'image de $1$ par la fonction exponentielle : '
           '$\\mathrm{e}=\\exp(1)$.',
           '$2{,}718$ n\'en est qu\'une valeur approchée : $\\mathrm{e}\\approx2{,}718$.'],
          'C\'est l\'image d\'un nombre par la fonction exponentielle : lequel ?'),
    choix('Une valeur approchée du nombre $\\mathrm{e}$ est :',
          '$2{,}718$',
          ['$3{,}142$', '$1{,}414$', '$1$'],
          ['$\\mathrm{e}=\\exp(1)\\approx2{,}718$.',
           '$3{,}142$ est une valeur approchée de $\\pi$, $1{,}414$ de $\\sqrt{2}$.'],
          'Le nombre $\\mathrm{e}$ est compris entre $2$ et $3$.'),
    choix('Pour tout réel $x$, $\\exp(x)$ se note aussi :',
          '$\\mathrm{e}^{x}$',
          ['$x^{\\mathrm{e}}$', '$\\mathrm{e}\\times x$', '$\\mathrm{e}^{x-1}$'],
          ['On note $\\exp(x)=\\mathrm{e}^{x}$ : la notation prolonge celle des puissances, avec '
           '$\\mathrm{e}^{0}=1$ et $\\mathrm{e}^{1}=\\mathrm{e}$.'],
          'La notation ressemble à une puissance : quel nombre est à la base, quel nombre à '
          'l\'exposant ?'),
]
a2s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4)
ecrire('A2-cours-nombre-e-et-notation', modele(
    'Cours : le nombre e et la notation e^x',
    'Choix : e = exp(1) ≈ 2,718 ; exp(x) se note e^x.',
    a2, a2s, R_291))

a3 = [
    carte('Définition de la fonction exponentielle ? Le nombre $\\mathrm{e}$ ?',
          ['La fonction exponentielle est l\'unique fonction $f$ dérivable sur $\\mathbb{R}$ telle '
           'que $f\'=f$ et $f(0)=1$. On la note $\\exp$.',
           '$\\mathrm{e}=\\exp(1)\\approx2{,}718$, et on note $\\exp(x)=\\mathrm{e}^{x}$ : '
           '$\\mathrm{e}^{0}=1$, $\\mathrm{e}^{1}=\\mathrm{e}$.'],
          'Une condition sur la dérivée, une condition en $0$.'),
]
ecrire('A3-carte-definition-exponentielle-et-nombre-e', modele(
    'Carte : définition de exp et nombre e',
    'Carte : exp unique fonction dérivable avec f\' = f et f(0) = 1 ; e = exp(1) ; notation e^x.',
    a3, [], R_289, carte=True))

# =============================================================================================
# B. Propriétés algébriques · Cours
# =============================================================================================

b1 = [
    choix('Pour tous réels $a$ et $b$, $\\dfrac{\\mathrm{e}^{a}}{\\mathrm{e}^{b}}=$',
          '$\\mathrm{e}^{a-b}$',
          ['$\\mathrm{e}^{\\frac{a}{b}}$', '$\\mathrm{e}^{a+b}$',
           '$\\mathrm{e}^{a}-\\mathrm{e}^{b}$'],
          ['Pour tous réels $a$ et $b$ : $\\dfrac{\\mathrm{e}^{a}}{\\mathrm{e}^{b}}='
           '\\mathrm{e}^{a-b}$. Un quotient d\'exponentielles devient une différence d\'exposants.'],
          'Comme pour les puissances : diviser, c\'est soustraire les exposants ou les diviser ?'),
    choix('Pour tout réel $a$ et tout entier $n$, $\\left(\\mathrm{e}^{a}\\right)^{n}=$',
          '$\\mathrm{e}^{na}$',
          ['$\\mathrm{e}^{a+n}$', '$\\mathrm{e}^{a^{n}}$', '$n\\,\\mathrm{e}^{a}$'],
          ['Pour tout réel $a$ et tout entier $n$ : $\\left(\\mathrm{e}^{a}\\right)^{n}='
           '\\mathrm{e}^{na}$. Une puissance d\'exponentielle devient un produit d\'exposants.'],
          'Écris $\\left(\\mathrm{e}^{a}\\right)^{3}$ comme un produit de trois facteurs.'),
    choix('Pour tout réel $a$, $\\dfrac{1}{\\mathrm{e}^{a}}=$',
          '$\\mathrm{e}^{-a}$',
          ['$-\\mathrm{e}^{a}$', '$\\mathrm{e}^{\\frac{1}{a}}$', '$\\mathrm{e}^{1-a}$'],
          ['Comme $\\mathrm{e}^{a}\\times\\mathrm{e}^{-a}=\\mathrm{e}^{0}=1$, on a '
           '$\\dfrac{1}{\\mathrm{e}^{a}}=\\mathrm{e}^{-a}$.'],
          'Que vaut $\\mathrm{e}^{a}\\times\\mathrm{e}^{-a}$ ?'),
]
b1s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4)
ecrire('B1-cours-quotient-puissance-inverse-exponentielle', modele(
    'Cours : quotient, puissance et inverse d\'exponentielles',
    'Choix : e^a / e^b = e^(a−b) ; (e^a)^n = e^(na) ; 1 / e^a = e^(−a).',
    b1, b1s, R_290))

b2 = [
    vrai_faux('Pour tous réels $a$ et $b$, $\\mathrm{e}^{a+b}=\\mathrm{e}^{a}+\\mathrm{e}^{b}$.',
              False,
              ['Faux : $\\mathrm{e}^{a+b}=\\mathrm{e}^{a}\\times\\mathrm{e}^{b}$. Par exemple, '
               'avec $a=b=0$ : $\\mathrm{e}^{0}=1$, alors que $\\mathrm{e}^{0}+\\mathrm{e}^{0}=2$.'],
              'Essaie avec $a=b=0$.'),
    vrai_faux('Pour tout réel $x$, $\\mathrm{e}^{2x}=\\left(\\mathrm{e}^{x}\\right)^{2}$.',
              True,
              ['Vrai : $\\left(\\mathrm{e}^{x}\\right)^{2}=\\mathrm{e}^{x}\\times\\mathrm{e}^{x}='
               '\\mathrm{e}^{x+x}=\\mathrm{e}^{2x}$.'],
              'Écris $\\left(\\mathrm{e}^{x}\\right)^{2}$ comme un produit.'),
    vrai_faux('Pour tout réel $x$, $\\mathrm{e}^{-x}=-\\mathrm{e}^{x}$.',
              False,
              ['Faux : $\\mathrm{e}^{-x}=\\dfrac{1}{\\mathrm{e}^{x}}$, qui est strictement positif, '
               'alors que $-\\mathrm{e}^{x}$ est strictement négatif.'],
              'Quel est le signe de chacun des deux membres ?'),
    vrai_faux('Pour tout réel $x$, $\\mathrm{e}^{x^{2}}=\\left(\\mathrm{e}^{x}\\right)^{2}$.',
              False,
              ['Faux : $\\left(\\mathrm{e}^{x}\\right)^{2}=\\mathrm{e}^{2x}$, et $2x\\neq x^{2}$ en '
               'général. Par exemple, pour $x=1$ : $\\mathrm{e}^{1}\\neq\\mathrm{e}^{2}$.'],
              'Essaie avec $x=1$.'),
]
b2s = specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, False)
ecrire('B2-vrai-faux-proprietes-de-l-exponentielle', modele(
    'Vrai ou faux : propriétés algébriques de l\'exponentielle',
    'Vrai ou faux : e^(a+b) = e^a + e^b ; e^(2x) = (e^x)² ; e^(−x) = −e^x ; e^(x²) = (e^x)².',
    b2, b2s, R_294))

b3 = [
    carte('Propriétés algébriques de l\'exponentielle ?',
          ['Pour tous réels $a$ et $b$ et tout entier $n$ :',
           '$\\mathrm{e}^{a+b}=\\mathrm{e}^{a}\\times\\mathrm{e}^{b}$ ; '
           '$\\mathrm{e}^{a}\\times\\mathrm{e}^{-a}=1$, donc $\\mathrm{e}^{-a}='
           '\\dfrac{1}{\\mathrm{e}^{a}}$ ;',
           '$\\mathrm{e}^{a-b}=\\dfrac{\\mathrm{e}^{a}}{\\mathrm{e}^{b}}$ ; '
           '$\\left(\\mathrm{e}^{a}\\right)^{n}=\\mathrm{e}^{na}$.'],
          'Somme, opposé, différence, puissance.'),
]
ecrire('B3-carte-proprietes-algebriques-exponentielle', modele(
    'Carte : propriétés algébriques de l\'exponentielle',
    'Carte : e^(a+b), e^(−a), e^(a−b), (e^a)^n.',
    b3, [], R_290, carte=True))

# =============================================================================================
# C. Propriétés algébriques · Méthodes
# =============================================================================================

C1_PROD = '$\\mathrm{e}^{a}\\times\\mathrm{e}^{b}=\\mathrm{e}^{a+b}$'
C1_QUOT = '$\\dfrac{\\mathrm{e}^{a}}{\\mathrm{e}^{b}}=\\mathrm{e}^{a-b}$'
C1_PUIS = '$\\left(\\mathrm{e}^{a}\\right)^{n}=\\mathrm{e}^{na}$'
C1_INV = '$\\dfrac{1}{\\mathrm{e}^{a}}=\\mathrm{e}^{-a}$'
C1_TOUTES = [C1_PROD, C1_QUOT, C1_PUIS, C1_INV]
C1_HINT = 'Quelle est l\'opération principale de $A$ : un produit, un quotient, une puissance, un inverse ?'


def c1_var(expression, bonne, resultat):
    return choix('On veut écrire $A=' + expression + '$ sous la forme $\\mathrm{e}^{\\ldots}$. Quelle '
                 'propriété utilise-t-on ?',
                 bonne, [p for p in C1_TOUTES if p != bonne],
                 ['$A$ est ' + resultat], C1_HINT)


c1 = [
    c1_var('\\mathrm{e}^{2x}\\times\\mathrm{e}^{x+1}', C1_PROD,
           'un produit : $A=\\mathrm{e}^{2x+x+1}=\\mathrm{e}^{3x+1}$.'),
    c1_var('\\dfrac{\\mathrm{e}^{3x}}{\\mathrm{e}^{x-2}}', C1_QUOT,
           'un quotient : $A=\\mathrm{e}^{3x-(x-2)}=\\mathrm{e}^{2x+2}$.'),
    c1_var('\\left(\\mathrm{e}^{x}\\right)^{5}', C1_PUIS,
           'une puissance : $A=\\mathrm{e}^{5x}$.'),
    c1_var('\\dfrac{1}{\\mathrm{e}^{2x}}', C1_INV,
           'un inverse : $A=\\mathrm{e}^{-2x}$.'),
]
c1s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4) + specs_choix(3, 4)
ecrire('C1-methode-quelle-propriete-de-l-exponentielle', modele(
    'Méthode : quelle propriété pour écrire sous la forme e^…',
    'Choix : produit → somme des exposants ; quotient → différence ; puissance → produit ; '
    'inverse → opposé.',
    c1, c1s, R_294))

C2_ETAPES = [
    'On écrit la puissance comme une exponentielle : $\\left(\\mathrm{e}^{x}\\right)^{3}='
    '\\mathrm{e}^{3x}$.',
    'On regroupe le produit du numérateur : $\\mathrm{e}^{3x}\\times\\mathrm{e}^{2}='
    '\\mathrm{e}^{3x+2}$.',
    'On écrit le quotient avec une différence d\'exposants : $\\dfrac{\\mathrm{e}^{3x+2}}'
    '{\\mathrm{e}^{x-1}}=\\mathrm{e}^{3x+2-(x-1)}$.',
    'On réduit l\'exposant : $A=\\mathrm{e}^{2x+3}$.']
c2 = [
    ranger('On veut simplifier $A=\\dfrac{\\left(\\mathrm{e}^{x}\\right)^{3}\\times\\mathrm{e}^{2}}'
           '{\\mathrm{e}^{x-1}}$. Remets les étapes dans l\'ordre.',
           C2_ETAPES,
           ['On simplifie de l\'intérieur vers l\'extérieur : puissance, puis produit, puis '
            'quotient, et on réduit l\'exposant.',
            '1. ' + C2_ETAPES[0] + '\n2. ' + C2_ETAPES[1] + '\n3. ' + C2_ETAPES[2] + '\n4. '
            + C2_ETAPES[3]],
           'Commence par ce qui est le plus « à l\'intérieur » du numérateur.'),
    ranger('On veut simplifier $A=\\dfrac{\\left(\\mathrm{e}^{x}\\right)^{ {{n}} }\\times'
           '\\mathrm{e}^{ {{a}} }}{\\mathrm{e}^{x-{{b}}}}$. Remets les étapes dans l\'ordre.',
           ['On écrit la puissance comme une exponentielle : $\\left(\\mathrm{e}^{x}\\right)^{ {{n}} }='
            '\\mathrm{e}^{ {{n}}x }$.',
            'On regroupe le produit du numérateur : $\\mathrm{e}^{ {{n}}x }\\times'
            '\\mathrm{e}^{ {{a}} }=\\mathrm{e}^{ {{n}}x+{{a}} }$.',
            'On écrit le quotient avec une différence d\'exposants : $\\dfrac{\\mathrm{e}^{ {{n}}x'
            '+{{a}} }}{\\mathrm{e}^{x-{{b}}}}=\\mathrm{e}^{ {{n}}x+{{a}}-(x-{{b}}) }$.',
            'On réduit l\'exposant : $A=\\mathrm{e}^{ {{eval:n-1}}x+{{eval:a+b}} }$.'],
           ['Puissance, produit, quotient, puis on réduit l\'exposant.'],
           'Commence par ce qui est le plus « à l\'intérieur » du numérateur.',
           [var('n', '3..5'), var('a', '1..4'), var('b', '1..4')]),
]
c2s = specs_ranger(0, ordre('C2-0')) + specs_ranger(1, ordre('C2-1'), {'n': 4, 'a': 2, 'b': 3})
ecrire('C2-methode-simplifier-un-quotient-d-exponentielles', modele(
    'Méthode : simplifier un quotient d\'exponentielles, étapes',
    'Ranger : puissance → produit d\'exposants, produit du numérateur, quotient, exposant réduit.',
    c2, c2s, R_294))

c3 = [
    choix('Pour tout réel $x$, $\\left(\\mathrm{e}^{x}+{{a}}\\right)^{2}=$',
          '$\\mathrm{e}^{2x}+{{eval:2*a}}\\mathrm{e}^{x}+{{eval:a^2}}$',
          ['$\\mathrm{e}^{x^{2}}+{{eval:2*a}}\\mathrm{e}^{x}+{{eval:a^2}}$',
           '$\\mathrm{e}^{2x}+{{eval:a^2}}$',
           '$2\\mathrm{e}^{x}+{{eval:2*a}}\\mathrm{e}^{x}+{{eval:a^2}}$'],
          ['Identité remarquable : $\\left(\\mathrm{e}^{x}+{{a}}\\right)^{2}='
           '\\left(\\mathrm{e}^{x}\\right)^{2}+2\\times{{a}}\\times\\mathrm{e}^{x}+{{a}}^{2}$.',
           'Et $\\left(\\mathrm{e}^{x}\\right)^{2}=\\mathrm{e}^{x}\\times\\mathrm{e}^{x}='
           '\\mathrm{e}^{2x}$ : le résultat est $\\mathrm{e}^{2x}+{{eval:2*a}}\\mathrm{e}^{x}'
           '+{{eval:a^2}}$.'],
          'Utilise $(A+B)^{2}=A^{2}+2AB+B^{2}$ avec $A=\\mathrm{e}^{x}$, puis simplifie '
          '$\\left(\\mathrm{e}^{x}\\right)^{2}$.',
          [var('a', '2..5')]),
    choix('Pour tout réel $x$, $\\left(\\mathrm{e}^{x}-{{a}}\\right)^{2}=$',
          '$\\mathrm{e}^{2x}-{{eval:2*a}}\\mathrm{e}^{x}+{{eval:a^2}}$',
          ['$\\mathrm{e}^{x^{2}}-{{eval:2*a}}\\mathrm{e}^{x}+{{eval:a^2}}$',
           '$\\mathrm{e}^{2x}-{{eval:a^2}}$',
           '$\\mathrm{e}^{2x}+{{eval:2*a}}\\mathrm{e}^{x}+{{eval:a^2}}$'],
          ['Identité remarquable : $\\left(\\mathrm{e}^{x}-{{a}}\\right)^{2}='
           '\\left(\\mathrm{e}^{x}\\right)^{2}-2\\times{{a}}\\times\\mathrm{e}^{x}+{{a}}^{2}$.',
           'Et $\\left(\\mathrm{e}^{x}\\right)^{2}=\\mathrm{e}^{2x}$ : le résultat est '
           '$\\mathrm{e}^{2x}-{{eval:2*a}}\\mathrm{e}^{x}+{{eval:a^2}}$.'],
          'Utilise $(A-B)^{2}=A^{2}-2AB+B^{2}$ avec $A=\\mathrm{e}^{x}$, puis simplifie '
          '$\\left(\\mathrm{e}^{x}\\right)^{2}$.',
          [var('a', '2..5')]),
]
c3s = specs_choix(0, 4, {'a': 3}) + specs_choix(1, 4, {'a': 2})
ecrire('C3-methode-developper-un-carre-d-exponentielle', modele(
    'Méthode : développer (e^x + a)²',
    'Choix : identité remarquable, puis (e^x)² = e^(2x) ; pièges e^(x²) et double produit oublié.',
    c3, c3s, R_294))

# =============================================================================================
# D. Signe et variations · Cours
# =============================================================================================

d1 = [
    choix('Sur $\\mathbb{R}$, la fonction exponentielle est :',
          'strictement croissante',
          ['strictement décroissante', 'croissante, puis décroissante',
           'décroissante, puis croissante'],
          ['La fonction exponentielle est strictement croissante sur $\\mathbb{R}$ : sa dérivée '
           '$\\exp\'=\\exp$ est strictement positive.'],
          'Quel est le signe de sa dérivée, qui est elle-même ?'),
    choix('Pour tout réel $x$, le nombre $\\mathrm{e}^{x}$ est :',
          'strictement positif',
          ['positif ou nul', 'du signe de $x$', 'négatif quand $x<0$'],
          ['Pour tout réel $x$, $\\mathrm{e}^{x}>0$ : même quand $x$ est négatif, '
           '$\\mathrm{e}^{x}=\\dfrac{1}{\\mathrm{e}^{-x}}$ est strictement positif.',
           'Par exemple, $\\mathrm{e}^{-2}\\approx0{,}135$.'],
          'Calcule $\\mathrm{e}^{-2}$ à la calculatrice.'),
]
d1s = specs_choix(0, 4) + specs_choix(1, 4)
ecrire('D1-cours-signe-et-sens-de-variation-de-exp', modele(
    'Cours : signe et sens de variation de exp',
    'Choix : exp strictement croissante sur R ; e^x > 0 pour tout réel x.',
    d1, d1s, R_405))

d2 = [
    vrai_faux('Pour tous réels $a$ et $b$ : $\\mathrm{e}^{a}<\\mathrm{e}^{b}$ équivaut à $a<b$.',
              True,
              ['Vrai : la fonction exponentielle est strictement croissante sur $\\mathbb{R}$, elle '
               'conserve l\'ordre.'],
              'Pense au sens de variation de la fonction exponentielle.'),
    vrai_faux('Pour tous réels $a$ et $b$ : $\\mathrm{e}^{a}=\\mathrm{e}^{b}$ équivaut à $a=b$.',
              True,
              ['Vrai : la fonction exponentielle est strictement croissante, donc deux réels '
               'distincts ont des images distinctes.'],
              'Deux réels différents peuvent-ils avoir la même exponentielle ?'),
    vrai_faux('Pour tous réels $a$ et $b$ : $\\mathrm{e}^{a}<\\mathrm{e}^{b}$ équivaut à $a>b$.',
              False,
              ['Faux : la fonction exponentielle est strictement croissante, donc '
               '$\\mathrm{e}^{a}<\\mathrm{e}^{b}$ équivaut à $a<b$. Par exemple '
               '$\\mathrm{e}^{1}<\\mathrm{e}^{2}$ et $1<2$.'],
              'Essaie avec $a=1$ et $b=2$.'),
]
d2s = specs_vf(0, True) + specs_vf(1, True) + specs_vf(2, False)
ecrire('D2-vrai-faux-comparer-deux-exponentielles', modele(
    'Vrai ou faux : comparer deux exponentielles',
    'Vrai ou faux : e^a < e^b ⟺ a < b ; e^a = e^b ⟺ a = b ; piège e^a < e^b ⟺ a > b.',
    d2, d2s, R_405))

d3 = [
    carte('Signe et variations de la fonction exponentielle ? Conséquences ?',
          ['Pour tout réel $x$, $\\mathrm{e}^{x}>0$.',
           'La fonction exponentielle est strictement croissante sur $\\mathbb{R}$.',
           'Pour tous réels $a$ et $b$ : $\\mathrm{e}^{a}=\\mathrm{e}^{b}\\iff a=b$ et '
           '$\\mathrm{e}^{a}<\\mathrm{e}^{b}\\iff a<b$.'],
          'Le signe, le sens de variation, puis comparer deux exponentielles.'),
]
ecrire('D3-carte-signe-variations-exponentielle', modele(
    'Carte : signe et variations de exp',
    'Carte : e^x > 0 ; exp strictement croissante ; e^a = e^b ⟺ a = b ; e^a < e^b ⟺ a < b.',
    d3, [], R_405, carte=True))

# =============================================================================================
# E. Courbe · Cours
# =============================================================================================

e1 = [
    choix('La courbe de la fonction exponentielle passe par le point :',
          '$(0\\,;1)$',
          ['$(0\\,;0)$', '$(1\\,;0)$', '$(1\\,;1)$'],
          ['$\\mathrm{e}^{0}=1$ : la courbe passe par le point $(0\\,;1)$.'],
          'Calcule l\'image de $0$.'),
    choix('La courbe de la fonction exponentielle est :',
          'entièrement au-dessus de l\'axe des abscisses',
          ['au-dessus de l\'axe des abscisses pour $x>0$ seulement',
           'au-dessous de l\'axe des abscisses pour $x<0$',
           'sécante à l\'axe des abscisses en $x=0$'],
          ['Pour tout réel $x$, $\\mathrm{e}^{x}>0$ : la courbe est entièrement au-dessus de '
           'l\'axe des abscisses, sans jamais le toucher.'],
          'Quel est le signe de $\\mathrm{e}^{x}$ ?'),
    choix('La tangente à la courbe de la fonction exponentielle au point d\'abscisse $0$ a pour '
          'équation :',
          '$y=x+1$',
          ['$y=x$', '$y=1$', '$y=\\mathrm{e}x+1$'],
          ['La tangente en $0$ a pour équation $y=\\exp\'(0)(x-0)+\\exp(0)$.',
           'Or $\\exp\'(0)=\\exp(0)=1$ : $y=x+1$.'],
          'Il te faut $\\exp(0)$ et $\\exp\'(0)$.'),
]
e1s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4)
ecrire('E1-cours-courbe-de-l-exponentielle', modele(
    'Cours : la courbe de la fonction exponentielle',
    'Choix : passe par (0 ; 1), au-dessus de l\'axe des abscisses, tangente y = x + 1 en 0.',
    e1, e1s, R_406))

e2 = [
    choix('Soit $k>0$. La fonction $t\\mapsto\\mathrm{e}^{kt}$ est, sur $\\mathbb{R}$ :',
          'strictement croissante',
          ['strictement décroissante', 'constante', 'négative'],
          ['Sa dérivée $t\\mapsto k\\,\\mathrm{e}^{kt}$ est strictement positive, car $k>0$ : '
           'la fonction est strictement croissante.'],
          'Quel est le signe de sa dérivée $t\\mapsto k\\,\\mathrm{e}^{kt}$ ?'),
    choix('Soit $k>0$. La fonction $t\\mapsto\\mathrm{e}^{-kt}$ est, sur $\\mathbb{R}$ :',
          'strictement décroissante',
          ['strictement croissante', 'constante', 'négative'],
          ['Sa dérivée $t\\mapsto -k\\,\\mathrm{e}^{-kt}$ est strictement négative, car $k>0$ : '
           'la fonction est strictement décroissante.'],
          'Quel est le signe de sa dérivée $t\\mapsto -k\\,\\mathrm{e}^{-kt}$ ?'),
    choix('Pour $t>0$, laquelle de ces fonctions croît le plus vite ?',
          '$t\\mapsto\\mathrm{e}^{2t}$',
          ['$t\\mapsto\\mathrm{e}^{0{,}5t}$', 'elles croissent aussi vite l\'une que l\'autre',
           'aucune des deux n\'est croissante'],
          ['Les deux sont de la forme $t\\mapsto\\mathrm{e}^{kt}$ avec $k>0$, donc croissantes.',
           'Plus $k$ est grand, plus la croissance est rapide : $t\\mapsto\\mathrm{e}^{2t}$ croît '
           'le plus vite.'],
          'Compare les deux exposants pour $t=1$ et pour $t=2$.'),
]
e2s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4)
ecrire('E2-cours-fonctions-e-puissance-kt-et-moins-kt', modele(
    'Cours : les fonctions t ↦ e^(kt) et t ↦ e^(−kt)',
    'Choix : e^(kt) croissante, e^(−kt) décroissante (k > 0) ; plus k est grand, plus c\'est rapide.',
    e2, e2s, R_407))

E3_COURBES = ('```courbe\nx: -3 ; 3\ny: 0 ; 6\ngrille: 1 ; 1\n'
              'f(x) = exp(x)   bleu   nom=C_f\n'
              'g(x) = exp(-x)   rouge   nom=C_g\n'
              'points: A(0 ; 1)\ntaille: moyenne\n'
              'description: Courbes de t ↦ e^t, croissante, et de t ↦ e^(−t), décroissante, qui se '
              'coupent au point (0 ; 1).\n```')
e3 = [
    carte('Allure des courbes de $t\\mapsto\\mathrm{e}^{kt}$ et de $t\\mapsto\\mathrm{e}^{-kt}$ '
          '($k>0$) ?',
          ['$t\\mapsto\\mathrm{e}^{kt}$ est strictement croissante, $t\\mapsto\\mathrm{e}^{-kt}$ '
           'strictement décroissante ; les deux courbes passent par $(0\\,;1)$ et restent '
           'au-dessus de l\'axe des abscisses. Ici, $k=1$ : $C_f$ est la courbe de '
           '$t\\mapsto\\mathrm{e}^{t}$, $C_g$ celle de $t\\mapsto\\mathrm{e}^{-t}$.',
           E3_COURBES,
           'Plus $k$ est grand, plus la courbe monte (ou descend) vite.'],
          'Le signe de l\'exposant décide du sens de variation.'),
]
ecrire('E3-carte-courbes-e-puissance-kt', modele(
    'Carte : courbes de t ↦ e^(kt) et t ↦ e^(−kt)',
    'Carte : deux courbes tracées, croissante et décroissante, par (0 ; 1).',
    e3, [], R_406, carte=True))

# =============================================================================================
# F. Dérivée · Cours
# =============================================================================================

f1 = [
    choix('La dérivée de la fonction $t\\mapsto\\mathrm{e}^{3t}$ est :',
          '$t\\mapsto3\\mathrm{e}^{3t}$',
          ['$t\\mapsto\\mathrm{e}^{3t}$', '$t\\mapsto3t\\,\\mathrm{e}^{3t-1}$',
           '$t\\mapsto3\\mathrm{e}^{t}$'],
          ['La dérivée de $t\\mapsto\\mathrm{e}^{at}$ est $t\\mapsto a\\,\\mathrm{e}^{at}$.',
           'Ici $a=3$ : $t\\mapsto3\\mathrm{e}^{3t}$.'],
          'Applique $\\left(\\mathrm{e}^{at}\\right)\'=a\\,\\mathrm{e}^{at}$ : que vaut $a$ ?'),
    choix('La dérivée de la fonction $t\\mapsto\\mathrm{e}^{-t}$ est :',
          '$t\\mapsto-\\mathrm{e}^{-t}$',
          ['$t\\mapsto\\mathrm{e}^{-t}$', '$t\\mapsto-t\\,\\mathrm{e}^{-t-1}$',
           '$t\\mapsto\\mathrm{e}^{t}$'],
          ['La dérivée de $t\\mapsto\\mathrm{e}^{at}$ est $t\\mapsto a\\,\\mathrm{e}^{at}$.',
           'Ici $a=-1$ : $t\\mapsto-\\mathrm{e}^{-t}$.'],
          'Écris $\\mathrm{e}^{-t}=\\mathrm{e}^{at}$ : que vaut $a$ ?'),
    choix('Soit $k$ un réel. La dérivée de la fonction $t\\mapsto\\mathrm{e}^{-kt}$ est :',
          '$t\\mapsto-k\\,\\mathrm{e}^{-kt}$',
          ['$t\\mapsto k\\,\\mathrm{e}^{-kt}$', '$t\\mapsto\\mathrm{e}^{-kt}$',
           '$t\\mapsto-kt\\,\\mathrm{e}^{-kt-1}$'],
          ['La dérivée de $t\\mapsto\\mathrm{e}^{at}$ est $t\\mapsto a\\,\\mathrm{e}^{at}$.',
           'Ici $a=-k$ : $t\\mapsto-k\\,\\mathrm{e}^{-kt}$.'],
          'Écris $\\mathrm{e}^{-kt}=\\mathrm{e}^{at}$ : que vaut $a$ ?'),
]
f1s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4)
ecrire('F1-cours-derivee-de-e-puissance-at', modele(
    'Cours : dérivée de t ↦ e^(at)',
    'Choix : (e^(at))\' = a e^(at), avec a = 3, −1, −k.',
    f1, f1s, R_295))

f2 = [
    vrai_faux('La dérivée de $x\\mapsto\\mathrm{e}^{2x}$ est $x\\mapsto\\mathrm{e}^{2x}$.',
              False,
              ['Faux : la dérivée de $x\\mapsto\\mathrm{e}^{2x}$ est $x\\mapsto2\\mathrm{e}^{2x}$. '
               'Seule $x\\mapsto\\mathrm{e}^{x}$ est égale à sa dérivée.'],
              'Rappelle-toi la dérivée de $x\\mapsto\\mathrm{e}^{ax}$.'),
    vrai_faux('La dérivée de $x\\mapsto\\mathrm{e}^{x}$ est $x\\mapsto x\\,\\mathrm{e}^{x-1}$.',
              False,
              ['Faux : $\\mathrm{e}^{x}$ n\'est pas une puissance $x^{n}$. La dérivée de '
               '$x\\mapsto\\mathrm{e}^{x}$ est $x\\mapsto\\mathrm{e}^{x}$.'],
              'La formule $\\left(x^{n}\\right)\'=nx^{n-1}$ vaut-elle quand $x$ est à l\'exposant ?'),
    vrai_faux('La dérivée de $x\\mapsto\\mathrm{e}^{-x}$ est $x\\mapsto-\\mathrm{e}^{-x}$.',
              True,
              ['Vrai : $\\left(\\mathrm{e}^{ax}\\right)\'=a\\,\\mathrm{e}^{ax}$ avec $a=-1$.'],
              'Écris $\\mathrm{e}^{-x}=\\mathrm{e}^{ax}$ : que vaut $a$ ?'),
]
f2s = specs_vf(0, False) + specs_vf(1, False) + specs_vf(2, True)
ecrire('F2-vrai-faux-deriver-une-exponentielle', modele(
    'Vrai ou faux : dériver une exponentielle',
    'Vrai ou faux : (e^(2x))\' = e^(2x) ; (e^x)\' = x e^(x−1) ; (e^(−x))\' = −e^(−x).',
    f2, f2s, R_295))

f3 = [
    carte('Dérivées de $\\exp$ et de $t\\mapsto\\mathrm{e}^{at}$ ?',
          ['$\\exp\'=\\exp$ : pour tout réel $x$, $\\left(\\mathrm{e}^{x}\\right)\'=\\mathrm{e}^{x}$.',
           'Pour tout réel $a$ : $\\left(\\mathrm{e}^{at}\\right)\'=a\\,\\mathrm{e}^{at}$.'],
          'La première découle de la définition.'),
]
ecrire('F3-carte-derivees-exponentielle', modele(
    'Carte : dérivées de exp et de t ↦ e^(at)',
    'Carte : exp\' = exp ; (e^(at))\' = a e^(at).',
    f3, [], R_295, carte=True))

# =============================================================================================
# G. Dérivée · Méthodes
# =============================================================================================

G1_KU = 'la dérivée de $t\\mapsto\\mathrm{e}^{at}$, multipliée par une constante'
G1_SOMME = 'la dérivée d\'une somme, terme à terme'
G1_PROD = 'la dérivée d\'un produit $uv$'
G1_QUOT = 'la dérivée d\'un quotient $\\dfrac{u}{v}$'
G1_TOUTES = [G1_KU, G1_SOMME, G1_PROD, G1_QUOT]
G1_HINT = 'Quelle est l\'opération principale entre les morceaux de $f(x)$ ?'


def g1_var(expression, bonne, explication):
    return choix('Pour dériver $f(x)=' + expression + '$, on utilise :', bonne,
                 [p for p in G1_TOUTES if p != bonne], [explication], G1_HINT)


g1 = [
    g1_var('5\\mathrm{e}^{-2x}', G1_KU,
           '$f$ est le produit de $t\\mapsto\\mathrm{e}^{-2x}$ par la constante $5$ : '
           '$f\'(x)=5\\times(-2)\\mathrm{e}^{-2x}=-10\\mathrm{e}^{-2x}$.'),
    g1_var('x^{2}+\\mathrm{e}^{3x}', G1_SOMME,
           '$f$ est une somme : on dérive chaque terme, $f\'(x)=2x+3\\mathrm{e}^{3x}$.'),
    g1_var('(2x+1)\\mathrm{e}^{x}', G1_PROD,
           '$f$ est le produit de $u(x)=2x+1$ et $v(x)=\\mathrm{e}^{x}$, deux fonctions de $x$ : '
           '$f\'=u\'v+uv\'$.'),
    g1_var('\\dfrac{\\mathrm{e}^{x}}{x+1}', G1_QUOT,
           '$f$ est le quotient de $u(x)=\\mathrm{e}^{x}$ par $v(x)=x+1$ : '
           '$f\'=\\dfrac{u\'v-uv\'}{v^{2}}$.'),
]
g1s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4) + specs_choix(3, 4)
ecrire('G1-methode-reconnaitre-la-forme-a-deriver', modele(
    'Méthode : quelle formule pour dériver une fonction avec exponentielle',
    'Choix : k e^(at), somme, produit u e^(at), quotient → quelle formule de dérivation.',
    g1, g1s, R_295))

G2_ETAPES = [
    'On dérive le produit : $f\'(x)=a\\,\\mathrm{e}^{x}+(ax+b)\\,\\mathrm{e}^{x}$.',
    'On factorise par $\\mathrm{e}^{x}$ : $f\'(x)=(ax+a+b)\\,\\mathrm{e}^{x}$.',
    'Comme $\\mathrm{e}^{x}>0$, $f\'(x)$ a le signe de $ax+a+b$.',
    'On dresse le tableau de signes de $f\'$, puis le tableau de variations de $f$.']
G2_ETAPES_NUM = [
    'On dérive le produit : $f\'(x)=2\\mathrm{e}^{x}+(2x-5)\\,\\mathrm{e}^{x}$.',
    'On factorise par $\\mathrm{e}^{x}$ : $f\'(x)=(2x-3)\\,\\mathrm{e}^{x}$.',
    'Comme $\\mathrm{e}^{x}>0$, $f\'(x)$ a le signe de $2x-3$.',
    'On en déduit : $f$ est décroissante sur $\\left]-\\infty\\,;\\dfrac{3}{2}\\right]$ et '
    'croissante sur $\\left[\\dfrac{3}{2}\\,;+\\infty\\right[$.']
g2 = [
    ranger('Soit $a\\neq0$ et $b$ deux réels. On veut étudier les variations de '
           '$f(x)=(ax+b)\\,\\mathrm{e}^{x}$ sur $\\mathbb{R}$. Remets les étapes dans l\'ordre.',
           G2_ETAPES,
           ['On dérive, on factorise par l\'exponentielle, qui est strictement positive, et on '
            'étudie le signe du facteur affine.',
            '1. ' + G2_ETAPES[0] + '\n2. ' + G2_ETAPES[1] + '\n3. ' + G2_ETAPES[2] + '\n4. '
            + G2_ETAPES[3]],
           'Il faut d\'abord la dérivée. Quel facteur est toujours strictement positif ?'),
    ranger('On veut étudier les variations de $f(x)=(2x-5)\\,\\mathrm{e}^{x}$ sur $\\mathbb{R}$. '
           'Remets les étapes dans l\'ordre.',
           G2_ETAPES_NUM,
           ['1. ' + G2_ETAPES_NUM[0] + '\n2. ' + G2_ETAPES_NUM[1] + '\n3. ' + G2_ETAPES_NUM[2]
            + '\n4. ' + G2_ETAPES_NUM[3]],
           'Il faut d\'abord la dérivée. Quel facteur est toujours strictement positif ?'),
]
g2s = specs_ranger(0, ordre('G2-0')) + specs_ranger(1, ordre('G2-1'))
ecrire('G2-methode-variations-de-ax-plus-b-fois-exp', modele(
    'Méthode : variations de (ax + b)e^x, étapes',
    'Ranger : dériver le produit, factoriser par e^x, e^x > 0, signe du facteur affine, tableau.',
    g2, g2s, R_295))

g3 = [
    choix('On a calculé $f\'(x)=({{a}}x-{{b}})\\,\\mathrm{e}^{ {{k}}x }$. Pour tout réel $x$, le '
          'signe de $f\'(x)$ est celui de :',
          '${{a}}x-{{b}}$',
          ['$\\mathrm{e}^{ {{k}}x }$', '${{k}}x$',
           '$({{a}}x-{{b}})\\times\\mathrm{e}^{ {{k}}x }$, qu\'on ne peut étudier qu\'à la '
           'calculatrice'],
          ['Pour tout réel $x$, $\\mathrm{e}^{ {{k}}x }>0$ : ce facteur ne change pas le signe.',
           '$f\'(x)$ a donc le signe de ${{a}}x-{{b}}$, qui s\'annule en '
           '$x=\\dfrac{ {{b}} }{ {{a}} }$.'],
          'Un des deux facteurs est toujours strictement positif : lequel ?',
          [var('a', '2..5'), var('b', '1..9'), var('k', '2..4')]),
    choix('On a calculé $f\'(x)=(5-2x)\\,\\mathrm{e}^{-3x}$. Pour tout réel $x$, le signe de '
          '$f\'(x)$ est celui de :',
          '$5-2x$',
          ['$\\mathrm{e}^{-3x}$', '$-3x$', '$-(5-2x)$, à cause du signe moins de l\'exposant'],
          ['Pour tout réel $x$, $\\mathrm{e}^{-3x}>0$, même si l\'exposant est négatif : ce facteur '
           'ne change pas le signe.',
           '$f\'(x)$ a donc le signe de $5-2x$.'],
          'Une exponentielle peut-elle être négative ?'),
]
g3s = specs_choix(0, 4, {'a': 3, 'b': 4, 'k': 2}) + specs_choix(1, 4)
ecrire('G3-methode-signe-d-un-produit-par-une-exponentielle', modele(
    'Méthode : signe de f\'(x) = (ax + b)e^(kx)',
    'Choix : e^(kx) > 0, donc f\'(x) a le signe du facteur affine.',
    g3, g3s, R_295))

# =============================================================================================
# H. Croissance et décroissance exponentielles · Cours
# =============================================================================================

h1 = [
    choix('Soit $C>0$ et $k$ un réel non nul. La fonction $t\\mapsto C\\,\\mathrm{e}^{kt}$ est '
          'croissante lorsque :',
          '$k>0$',
          ['$k<0$', '$C>1$', '$k>1$ seulement'],
          ['Sa dérivée est $t\\mapsto Ck\\,\\mathrm{e}^{kt}$, du signe de $k$ car $C>0$ et '
           '$\\mathrm{e}^{kt}>0$.',
           'Elle est croissante si $k>0$, décroissante si $k<0$.'],
          'Quel est le signe de la dérivée $t\\mapsto Ck\\,\\mathrm{e}^{kt}$ ?'),
    choix('La quantité $Q(t)=500\\,\\mathrm{e}^{-0{,}2t}$ modélise :',
          'une décroissance exponentielle',
          ['une croissance exponentielle', 'une décroissance linéaire',
           'une croissance linéaire'],
          ['$Q(t)=C\\,\\mathrm{e}^{kt}$ avec $C=500>0$ et $k=-0{,}2<0$ : c\'est une décroissance '
           'exponentielle.'],
          'Repère le coefficient $k$ de l\'exposant et son signe.'),
    choix('La quantité $Q(t)=200\\,\\mathrm{e}^{0{,}03t}$ modélise :',
          'une croissance exponentielle',
          ['une décroissance exponentielle', 'une croissance linéaire',
           'une décroissance linéaire'],
          ['$Q(t)=C\\,\\mathrm{e}^{kt}$ avec $C=200>0$ et $k=0{,}03>0$ : c\'est une croissance '
           'exponentielle.'],
          'Repère le coefficient $k$ de l\'exposant et son signe.'),
]
h1s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4)
ecrire('H1-cours-croissance-ou-decroissance-exponentielle', modele(
    'Cours : croissance ou décroissance exponentielle selon k',
    'Choix : t ↦ C e^(kt) (C > 0) croissante si k > 0, décroissante si k < 0.',
    h1, h1s, R_297))

h2 = [
    choix('Soit $k$ un réel. La suite $(u_n)$ définie par $u_n=\\mathrm{e}^{kn}$ est :',
          'géométrique de raison $\\mathrm{e}^{k}$',
          ['arithmétique de raison $k$', 'géométrique de raison $k$',
           'arithmétique de raison $\\mathrm{e}^{k}$'],
          ['$u_{n+1}=\\mathrm{e}^{k(n+1)}=\\mathrm{e}^{kn}\\times\\mathrm{e}^{k}=u_n\\times'
           '\\mathrm{e}^{k}$.',
           'La suite est géométrique de raison $\\mathrm{e}^{k}$.'],
          'Écris $u_{n+1}$ en fonction de $u_n$.'),
    choix('La suite $(u_n)$ définie par $u_n=3\\,\\mathrm{e}^{0{,}5n}$ est :',
          'géométrique de raison $\\mathrm{e}^{0{,}5}$',
          ['géométrique de raison $0{,}5$', 'arithmétique de raison $0{,}5$',
           'géométrique de raison $3$'],
          ['$u_{n+1}=3\\,\\mathrm{e}^{0{,}5(n+1)}=3\\,\\mathrm{e}^{0{,}5n}\\times\\mathrm{e}^{0{,}5}'
           '=u_n\\times\\mathrm{e}^{0{,}5}$.',
           'La suite est géométrique de raison $\\mathrm{e}^{0{,}5}$ et de premier terme $u_0=3$.'],
          'Écris $u_{n+1}$ en fonction de $u_n$.'),
]
h2s = specs_choix(0, 4) + specs_choix(1, 4)
ecrire('H2-cours-suite-e-puissance-kn-geometrique', modele(
    'Cours : la suite (e^(kn)) est géométrique',
    'Choix : u_n = e^(kn) est géométrique de raison e^k.',
    h2, h2s, R_293))

h3 = [
    carte('Croissance exponentielle : temps discret ou temps continu ?',
          ['**Temps discret** (une mesure par année, par heure…) : la quantité est multipliée par '
           'le même nombre $q$ à chaque étape. On la modélise par une suite géométrique '
           '$u_n=u_0\\,q^{n}$.',
           '**Temps continu** (à tout instant $t$) : on la modélise par $t\\mapsto C\\,'
           '\\mathrm{e}^{kt}$, croissante si $k>0$, décroissante si $k<0$.',
           'Lien : $\\mathrm{e}^{kn}=\\left(\\mathrm{e}^{k}\\right)^{n}$, la suite $(\\mathrm{e}^{kn})$ '
           'est géométrique de raison $q=\\mathrm{e}^{k}$.'],
          'Une suite pour les instants entiers, une fonction pour tous les instants.'),
]
ecrire('H3-carte-temps-discret-et-temps-continu', modele(
    'Carte : croissance exponentielle, discret et continu',
    'Carte : suite géométrique u0 q^n (temps discret) ↔ t ↦ C e^(kt) (temps continu).',
    h3, [], R_293, carte=True))

# =============================================================================================
# I. Croissance et décroissance exponentielles · Méthodes
# =============================================================================================

I1_SUITE = 'une suite géométrique $(u_n)$'
I1_FONC = 'une fonction $t\\mapsto C\\,\\mathrm{e}^{kt}$'
I1_AUTRES = ['une suite arithmétique $(u_n)$', 'une fonction affine $t\\mapsto at+b$']
I1_HINT = 'La quantité est-elle relevée à des instants entiers, ou à tout instant ?'
i1 = [
    choix('Le nombre d\'abonnés d\'un site est relevé le $1^{\\text{er}}$ janvier de chaque année ; '
          'il augmente de $4~\\%$ par an. Pour modéliser ce nombre, on utilise :',
          I1_SUITE, [I1_FONC] + I1_AUTRES,
          ['La quantité est relevée une fois par an et multipliée à chaque fois par $1{,}04$ : '
           'c\'est une suite géométrique de raison $1{,}04$.'], I1_HINT),
    choix('La masse d\'une substance radioactive diminue à tout instant, et sa vitesse de '
          'diminution est proportionnelle à la masse restante. Pour modéliser la masse à '
          'l\'instant $t$, on utilise :',
          I1_FONC, [I1_SUITE] + I1_AUTRES,
          ['La masse évolue à tout instant $t$, et sa dérivée est proportionnelle à elle-même : '
           'on la modélise par $t\\mapsto C\\,\\mathrm{e}^{kt}$, avec $k<0$.'], I1_HINT),
    choix('Une population de bactéries double toutes les heures ; on la compte au bout de $1$, '
          '$2$, $3$… heures. Pour modéliser l\'effectif au bout de $n$ heures, on utilise :',
          I1_SUITE, [I1_FONC] + I1_AUTRES,
          ['L\'effectif est compté à des instants entiers et multiplié par $2$ à chaque heure : '
           'c\'est une suite géométrique de raison $2$.'], I1_HINT),
]
i1s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4)
ecrire('I1-methode-discret-ou-continu', modele(
    'Méthode : suite géométrique ou fonction exponentielle ?',
    'Choix : mesure à chaque année entière (suite géométrique) ou à tout instant (C e^(kt)).',
    i1, i1s, R_297))

i2 = [
    choix('Soit $Q(t)=C\\,\\mathrm{e}^{kt}$ et $d>0$. Entre les instants $t$ et $t+d$, la quantité '
          'est multipliée par :',
          '$\\mathrm{e}^{kd}$',
          ['$kd$', '$\\mathrm{e}^{d}$', '$1+kd$'],
          ['$Q(t+d)=C\\,\\mathrm{e}^{k(t+d)}=C\\,\\mathrm{e}^{kt}\\times\\mathrm{e}^{kd}=Q(t)\\times'
           '\\mathrm{e}^{kd}$.',
           'Le facteur $\\mathrm{e}^{kd}$ ne dépend pas de $t$.'],
          'Écris $Q(t+d)$ et utilise $\\mathrm{e}^{a+b}=\\mathrm{e}^{a}\\times\\mathrm{e}^{b}$.'),
    choix('Un capital vaut $Q(t)=1\\,000\\,\\mathrm{e}^{0{,}05t}$ euros au bout de $t$ années. En '
          '$10$ ans, il est multiplié par :',
          '$\\mathrm{e}^{0{,}5}$',
          ['$\\mathrm{e}^{0{,}05}$', '$0{,}5$', '$10\\,\\mathrm{e}^{0{,}05}$'],
          ['$Q(t+10)=Q(t)\\times\\mathrm{e}^{0{,}05\\times10}=Q(t)\\times\\mathrm{e}^{0{,}5}$.',
           'En $10$ ans, le capital est multiplié par $\\mathrm{e}^{0{,}5}\\approx1{,}65$.'],
          'Écris $Q(t+10)$ et utilise $\\mathrm{e}^{a+b}=\\mathrm{e}^{a}\\times\\mathrm{e}^{b}$.'),
]
i2s = specs_choix(0, 4) + specs_choix(1, 4)
ecrire('I2-methode-facteur-sur-une-duree', modele(
    'Méthode : facteur multiplicatif sur une durée',
    'Choix : sur une durée d, C e^(kt) est multipliée par e^(kd).',
    i2, i2s, R_293))

I3_ETAPES = [
    'On calcule le coefficient multiplicateur : $1+\\dfrac{t}{100}$.',
    'Chaque année, la quantité est multipliée par ce coefficient : $u_{n+1}='
    '\\left(1+\\dfrac{t}{100}\\right)u_n$.',
    'La suite $(u_n)$ est donc géométrique de raison $q=1+\\dfrac{t}{100}$.',
    'On en déduit le terme général : $u_n=u_0\\times q^{n}$.']
i3 = [
    ranger('Une quantité augmente de $t~\\%$ par an. On note $u_n$ sa valeur au bout de $n$ années. '
           'Remets les étapes dans l\'ordre pour obtenir $u_n$.',
           I3_ETAPES,
           ['Taux → coefficient multiplicateur → suite géométrique → terme général.',
            '1. ' + I3_ETAPES[0] + '\n2. ' + I3_ETAPES[1] + '\n3. ' + I3_ETAPES[2] + '\n4. '
            + I3_ETAPES[3]],
           'Augmenter de $t~\\%$, c\'est multiplier par quel nombre ?'),
    ranger('Une population de ${{c}}$ habitants augmente de ${{t}}~\\%$ par an. On note $u_n$ '
           'l\'effectif au bout de $n$ années. Remets les étapes dans l\'ordre pour obtenir $u_n$.',
           ['On calcule le coefficient multiplicateur : $1+\\dfrac{ {{t}} }{100}={{eval:1+t/100;d}}$.',
            'Chaque année, l\'effectif est multiplié par ce coefficient : $u_{n+1}='
            '{{eval:1+t/100;d}}\\,u_n$.',
            'La suite $(u_n)$ est donc géométrique de raison $q={{eval:1+t/100;d}}$.',
            'On en déduit le terme général : $u_n={{c}}\\times{{eval:1+t/100;d}}^{n}$.'],
           ['Taux → coefficient multiplicateur → suite géométrique → terme général.'],
           'Augmenter de ${{t}}~\\%$, c\'est multiplier par quel nombre ?',
           [var('c', '1200|2500|5000|8000'), var('t', '2..8')]),
]
i3s = specs_ranger(0, ordre('I3-0')) + specs_ranger(1, ordre('I3-1'), {'c': 2500, 't': 3})
ecrire('I3-methode-taux-fixe-suite-geometrique', modele(
    'Méthode : évolution à taux fixe, suite géométrique, étapes',
    'Ranger : coefficient multiplicateur 1 + t/100, relation de récurrence, suite géométrique, '
    'terme général.',
    i3, i3s, R_297))

# =============================================================================================
# J. Croissance et décroissance exponentielles · Problèmes
# =============================================================================================

import math  # noqa: E402
from decimal import Decimal, ROUND_HALF_UP  # noqa: E402


def ar(x, n):
    """Arrondi « 5 vers l'extérieur » à n décimales, écrit avec un point, sans zéro final inutile."""
    q = Decimal(repr(x)).quantize(Decimal(1).scaleb(-n), rounding=ROUND_HALF_UP)
    s = format(q, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s


def lignes(f_t, debut, fin):
    """Tableau de valeurs vertical, lignes de t = début à t = fin (expressions de tirage)."""
    out = ''
    for d in range(debut, fin + 1):
        t = '{{eval:j' + ('+' + str(d) if d > 0 else ('-' + str(-d) if d < 0 else '')) + '}}'
        tt = 'j' + ('+' + str(d) if d > 0 else ('-' + str(-d) if d < 0 else ''))
        out += '| $' + t + '$ | $' + f_t(tt) + '$ |\n'
    return out


# --- J1. Radioactivité ----------------------------------------------------------------------

def masse(tt):
    return '{{eval:m0*exp(-r*(' + tt + ')/100);a1}}'


M_J1_INIT_1 = 'Tu as calculé la masse au bout d\'une année : la masse initiale est celle de l\'instant $0$.'
M_J1_INIT_0 = 'Pour $t = 0$, $\\mathrm{e}^{0}=1$, pas $0$.'
M_J1_SIGNE = ('L\'exposant est négatif : la masse diminue, elle ne peut pas dépasser la masse '
              'initiale.')
M_J1_UN_AN = 'Tu as calculé la masse au bout d\'une seule unité de temps : remplace $t$ par ${{t1}}$.'
M_J1_DECALE = ('À cet instant, la masse est déjà sous la moitié : l\'encadrement commence une unité '
               'plus tôt.')
M_J1_DROITE = 'La borne de droite est le premier instant du tableau où la masse est sous la moitié.'
M_J1_RESTE = 'C\'est le pourcentage de la masse qui reste : on demande celui qui a disparu.'
M_J1_LIN = ('La décroissance n\'est pas linéaire : calcule $m({{t1}})$, puis compare-la à la masse '
            'initiale.')

CTX_J1_ANS = ('Un échantillon contient ${{m0}}$ g d\'une substance radioactive. Sa masse, en grammes, '
              'au bout de $t$ années est $m(t)={{m0}}\\,\\mathrm{e}^{-{{kd}}t}$.\n\n')
CTX_J1_JOURS = ('Un laboratoire reçoit ${{m0}}$ mg d\'un produit radioactif utilisé en médecine. Sa '
                'masse, en milligrammes, au bout de $t$ jours est $m(t)={{m0}}\\,'
                '\\mathrm{e}^{-{{kd}}t}$.\n\n')
TAB_J1 = ('Voici quelques valeurs de $m(t)$, arrondies au dixième.\n\n| $t$ | $m(t)$ |\n|---|---|\n'
          + lignes(masse, -2, 2))
VARS_J1 = [var('kd', '{{eval:r/100;d}}'), var('j', '{{eval:floor(ln(2)*100/r)}}')]

j1 = [
    variation(CTX_J1_ANS + '1. Quelle est la masse initiale de l\'échantillon ?\n\n'
              '$m(0)=?~\\unit{g}$\n\n2. Quelle est sa masse au bout de ${{t1}}$ ans, arrondie au '
              'dixième de gramme ?\n\n$m({{t1}})\\approx?~\\unit{g}$',
              [var('m0', '100|200|500'), var('r', '2..8'), var('t1', '5|10|15|20')] + VARS_J1[:1],
              [case('{{m0}}', [erreur('{{eval:m0*exp(-r/100);a1}}', M_J1_INIT_1, 'Masse en t = 1'),
                               erreur('0', M_J1_INIT_0, 'e^0 = 0')]),
               case('{{eval:m0*exp(-r*t1/100);a1}}', [
                   erreur('{{eval:m0*exp(r*t1/100);a1}}', M_J1_SIGNE, 'Signe oublié'),
                   erreur('{{eval:m0*exp(-r/100);a1}}', M_J1_UN_AN, 'Une seule année')])],
              ['$m(0)={{m0}}\\,\\mathrm{e}^{0}={{m0}}$ : la masse initiale est '
               '$\\mathbf{ {{m0}} }$ g.',
               '$m({{t1}})={{m0}}\\,\\mathrm{e}^{-{{kd}}\\times{{t1}}}\\approx'
               '\\mathbf{ {{eval:m0*exp(-r*t1/100);a1}} }$ g.'],
              'Remplace $t$ par la valeur demandée ; souviens-toi que $\\mathrm{e}^{0}=1$.'),
    variation(CTX_J1_JOURS + TAB_J1 + '\n1. Quelle est la masse au bout de ${{t1}}$ jours, arrondie '
              'au dixième de milligramme ?\n\n$m({{t1}})\\approx?~\\unit{mg}$\n\n2. On note $T$ '
              'l\'instant où la masse devient égale à la moitié de la masse initiale. Encadre $T$ '
              'entre deux nombres entiers consécutifs de jours.\n\n$?<T<?$',
              [var('m0', '100|200|400'), var('r', '8|9|10|12'), var('t1', '2..5')] + VARS_J1,
              [case('{{eval:m0*exp(-r*t1/100);a1}}', [
                  erreur('{{eval:m0*exp(r*t1/100);a1}}', M_J1_SIGNE, 'Signe oublié'),
                  erreur('{{eval:m0*exp(-r/100);a1}}', M_J1_UN_AN, 'Un seul jour')]),
               case('{{j}}', [erreur('{{eval:j+1}}', M_J1_DECALE, 'Encadrement décalé')]),
               case('{{eval:j+1}}', [erreur('{{eval:j+2}}', M_J1_DROITE, 'Encadrement décalé')])],
              ['$m({{t1}})={{m0}}\\,\\mathrm{e}^{-{{kd}}\\times{{t1}}}\\approx'
               '\\mathbf{ {{eval:m0*exp(-r*t1/100);a1}} }$ mg.',
               'La moitié de la masse initiale est ${{eval:m0/2}}$ mg. $m$ est strictement '
               'décroissante, et d\'après le tableau $m({{j}})>{{eval:m0/2}}>m({{eval:j+1}})$ : '
               '$\\mathbf{ {{j}}<T<{{eval:j+1}} }$.'],
              'Pour l\'encadrement, cherche dans le tableau les deux jours entre lesquels la masse '
              'passe sous la moitié de la masse initiale.'),
    variation(CTX_J1_ANS + TAB_J1 + '\n1. Quel pourcentage de la masse initiale a disparu au bout de '
              '${{t1}}$ ans ? Arrondis au dixième.\n\n$?~\\%$\n\n2. On note $T$ l\'instant où la '
              'masse devient égale à la moitié de la masse initiale. Encadre $T$ entre deux '
              'nombres entiers consécutifs d\'années.\n\n$?<T<?$',
              [var('m0', '100|200|500'), var('r', '4|5'), var('t1', '5|10|15')] + VARS_J1,
              [case('{{eval:(1-exp(-r*t1/100))*100;a1}}', [
                  erreur('{{eval:exp(-r*t1/100)*100;a1}}', M_J1_RESTE, 'Pourcentage restant'),
                  erreur('{{eval:r*t1}}', M_J1_LIN, 'Baisse linéaire')]),
               case('{{j}}', [erreur('{{eval:j+1}}', M_J1_DECALE, 'Encadrement décalé')]),
               case('{{eval:j+1}}', [erreur('{{eval:j+2}}', M_J1_DROITE, 'Encadrement décalé')])],
              ['$\\dfrac{m({{t1}})}{m(0)}=\\mathrm{e}^{-{{kd}}\\times{{t1}}}\\approx'
               '{{eval:exp(-r*t1/100);a3}}$ : il reste environ ${{eval:exp(-r*t1/100)*100;a1}}~\\%$ '
               'de la masse, donc $\\mathbf{ {{eval:(1-exp(-r*t1/100))*100;a1}} }~\\%$ a disparu.',
               'La moitié de la masse initiale est ${{eval:m0/2}}$ g. $m$ est strictement '
               'décroissante, et d\'après le tableau $m({{j}})>{{eval:m0/2}}>m({{eval:j+1}})$ : '
               '$\\mathbf{ {{j}}<T<{{eval:j+1}} }$.'],
              'La proportion qui reste est $\\dfrac{m({{t1}})}{m(0)}$. Pour l\'encadrement, cherche '
              'dans le tableau où la masse passe sous la moitié.'),
]


def m_(m0, r, t):
    return m0 * math.exp(-r * t / 100)


V0 = {'m0': 200, 'r': 5, 't1': 10}
V1 = {'m0': 100, 'r': 10, 't1': 2}   # T = 6,93 → j = 6
V2 = {'m0': 500, 'r': 4, 't1': 15}   # T = 17,33 → j = 17
j1s = [
    spec('m0 200, r 5, t1 10', 0, ['200', ar(m_(200, 5, 10), 1)], 'correct', V0),
    spec('Masse en t = 1', 0, [ar(m_(200, 5, 1), 1), ar(m_(200, 5, 10), 1)], 'incorrect', V0,
         M_J1_INIT_1),
    spec('e^0 = 0', 0, ['0', ar(m_(200, 5, 10), 1)], 'incorrect', V0, M_J1_INIT_0),
    spec('Signe oublié', 0, ['200', ar(m_(200, -5, 10), 1)], 'incorrect', V0, M_J1_SIGNE),
    spec('Une seule année', 0, ['200', ar(m_(200, 5, 1), 1)], 'incorrect', V0),
    spec('m0 100, r 10, t1 2 : 6 < T < 7', 1, [ar(m_(100, 10, 2), 1), '6', '7'], 'correct', V1),
    spec('Signe oublié', 1, [ar(m_(100, -10, 2), 1), '6', '7'], 'incorrect', V1, M_J1_SIGNE),
    spec('Un seul jour', 1, [ar(m_(100, 10, 1), 1), '6', '7'], 'incorrect', V1),
    spec('Encadrement décalé', 1, [ar(m_(100, 10, 2), 1), '7', '8'], 'incorrect', V1,
         M_J1_DECALE),
    spec('m0 500, r 4, t1 15 : 17 < T < 18', 2,
         [ar((1 - math.exp(-0.6)) * 100, 1), '17', '18'], 'correct', V2),
    spec('Pourcentage restant', 2, [ar(math.exp(-0.6) * 100, 1), '17', '18'], 'incorrect', V2,
         M_J1_RESTE),
    spec('Baisse linéaire', 2, ['60', '17', '18'], 'incorrect', V2),
    spec('Encadrement décalé', 2, [ar((1 - math.exp(-0.6)) * 100, 1), '18', '19'], 'incorrect',
         V2, M_J1_DECALE),
]
ecrire('J1-probleme-decroissance-radioactive', modele(
    'Problème : décroissance radioactive m0 e^(−kt)',
    'Masse m(t) = m0 e^(−kt) : masse initiale, masse au bout de t, pourcentage disparu, instant où '
    'la masse passe sous la moitié (tableau de valeurs vertical).',
    j1, j1s, R_297, level=3, delay=240, cours=False))

# --- J2. Capital ----------------------------------------------------------------------------

M_J2_SIMPLE = ('Ce sont des intérêts simples : à intérêts composés, le capital est multiplié par '
               '${{eval:1+tx/100;d}}$ chaque année, donc par ${{eval:1+tx/100;d}}^{ {{n}} }$.')
M_J2_UN_AN = 'Tu as calculé le capital au bout d\'une année : remplace $t$ par ${{n}}$.'
M_J2_DISCRET = ('C\'est le capital du premier placement : le second est $C(t)={{c0}}\\,'
                '\\mathrm{e}^{ {{kd}}t }$.')
M_J2_K = ('C\'est le coefficient $k$ écrit en pourcentage : en un an, le capital est multiplié par '
          '$\\mathrm{e}^{ {{kd}} }$.')
M_J2_COEF = ('C\'est le coefficient multiplicateur, en pourcentage : le taux d\'évolution est '
             '$\\mathrm{e}^{ {{kd}} }-1$.')
M_J2_PAS_PC = 'Le taux est demandé en pourcentage : multiplie par $100$.'

VARS_J2 = [var('c0', '1000|2000|5000'), var('tx', '2..5'), var('kd', '{{eval:tx/100;d}}'),
           var('n', '5|8|10|12')]
j2 = [
    variation('On place ${{c0}}$ € à intérêts composés, au taux de ${{tx}}~\\%$ par an. On note '
              '$u_n$ le capital, en euros, au bout de $n$ années.\n\n1. Quel est le capital au bout '
              'de ${{n}}$ ans, arrondi au centime ?\n\n$u_{ {{n}} }\\approx?$\n\nUn second '
              'placement est modélisé en temps continu : son capital au bout de $t$ années est '
              '$C(t)={{c0}}\\,\\mathrm{e}^{ {{kd}}t }$.\n\n2. Quel est ce capital au bout de '
              '${{n}}$ ans, arrondi au centime ?\n\n$C({{n}})\\approx?$',
              VARS_J2,
              [case('{{eval:c0*(1+tx/100)^n;a2}}', [
                  erreur('{{eval:c0*(1+tx*n/100);a2}}', M_J2_SIMPLE, 'Intérêts simples')]),
               case('{{eval:c0*exp(tx*n/100);a2}}', [
                   erreur('{{eval:c0*(1+tx/100)^n;a2}}', M_J2_DISCRET, 'Placement discret'),
                   erreur('{{eval:c0*exp(tx/100);a2}}', M_J2_UN_AN, 'Une seule année')])],
              ['Chaque année, le capital est multiplié par $1+\\dfrac{ {{tx}} }{100}='
               '{{eval:1+tx/100;d}}$ : $(u_n)$ est géométrique de raison ${{eval:1+tx/100;d}}$, '
               'et $u_n={{c0}}\\times{{eval:1+tx/100;d}}^{n}$.',
               '$u_{ {{n}} }={{c0}}\\times{{eval:1+tx/100;d}}^{ {{n}} }\\approx'
               '\\mathbf{ {{eval:c0*(1+tx/100)^n;a2}} }$ €.',
               '$C({{n}})={{c0}}\\,\\mathrm{e}^{ {{kd}}\\times{{n}} }\\approx'
               '\\mathbf{ {{eval:c0*exp(tx*n/100);a2}} }$ €.'],
              'Augmenter de ${{tx}}~\\%$ par an, c\'est multiplier par quel nombre chaque année ?'),
    variation('Un capital placé en temps continu vaut $C(t)={{c0}}\\,\\mathrm{e}^{ {{kd}}t }$ euros '
              'au bout de $t$ années.\n\n1. Quel est le capital au bout de ${{n}}$ ans, arrondi au '
              'centime ?\n\n$C({{n}})\\approx?$\n\n2. D\'une année à la suivante, le capital est '
              'multiplié par $\\mathrm{e}^{ {{kd}} }$. Quel est le taux annuel d\'évolution '
              'équivalent, en pourcentage, arrondi au centième ?\n\n$?~\\%$',
              VARS_J2,
              [case('{{eval:c0*exp(tx*n/100);a2}}', [
                  erreur('{{eval:c0*exp(tx/100);a2}}', M_J2_UN_AN, 'Une seule année'),
                  erreur('{{eval:c0*(1+tx/100)^n;a2}}',
                         'C\'est un placement à intérêts composés : ici, calcule '
                         '${{c0}}\\,\\mathrm{e}^{ {{kd}}\\times{{n}} }$.', 'Placement discret')]),
               case('{{eval:(exp(tx/100)-1)*100;a2}}', [
                   erreur('{{tx}}', M_J2_K, 'k en pourcentage'),
                   erreur('{{eval:exp(tx/100)*100;a2}}', M_J2_COEF, 'Coefficient'),
                   erreur('{{eval:exp(tx/100)-1;a2}}', M_J2_PAS_PC, 'Pas en pourcentage')])],
              ['$C({{n}})={{c0}}\\,\\mathrm{e}^{ {{kd}}\\times{{n}} }\\approx'
               '\\mathbf{ {{eval:c0*exp(tx*n/100);a2}} }$ €.',
               'Le coefficient multiplicateur annuel est $\\mathrm{e}^{ {{kd}} }\\approx'
               '{{eval:exp(tx/100);a4}}$ : le taux d\'évolution est $\\mathrm{e}^{ {{kd}} }-1\\approx'
               '{{eval:exp(tx/100)-1;a4}}$, soit $\\mathbf{ {{eval:(exp(tx/100)-1)*100;a2}} }~\\%$.'],
              'Un coefficient multiplicateur $q$ correspond à un taux d\'évolution $q-1$.'),
]


def cap(c0, tx, n):
    return c0 * (1 + tx / 100) ** n


def cont(c0, tx, n):
    return c0 * math.exp(tx * n / 100)


W0 = {'c0': 2000, 'tx': 3, 'n': 10}
W1 = {'c0': 1000, 'tx': 4, 'n': 8}
j2s = [
    spec('c0 2000, 3 %, 10 ans', 0, [ar(cap(2000, 3, 10), 2), ar(cont(2000, 3, 10), 2)],
         'correct', W0),
    spec('Intérêts simples', 0, ['2600', ar(cont(2000, 3, 10), 2)], 'incorrect', W0,
         'Ce sont des intérêts simples : à intérêts composés, le capital est multiplié par $1.03$ '
         'chaque année, donc par $1.03^{10}$.'),
    spec('Placement discret', 0, [ar(cap(2000, 3, 10), 2), ar(cap(2000, 3, 10), 2)], 'incorrect',
         W0, 'C\'est le capital du premier placement : le second est $C(t)=2000\\,'
         '\\mathrm{e}^{ 0.03t }$.'),
    spec('Une seule année', 0, [ar(cap(2000, 3, 10), 2), ar(cont(2000, 3, 1), 2)], 'incorrect',
         W0, 'Tu as calculé le capital au bout d\'une année : remplace $t$ par $10$.'),
    spec('c0 1000, 4 %, 8 ans', 1, [ar(cont(1000, 4, 8), 2), ar((math.exp(0.04) - 1) * 100, 2)],
         'correct', W1),
    spec('Une seule année', 1, [ar(cont(1000, 4, 1), 2), ar((math.exp(0.04) - 1) * 100, 2)],
         'incorrect', W1, 'Tu as calculé le capital au bout d\'une année : remplace $t$ par $8$.'),
    spec('k en pourcentage', 1, [ar(cont(1000, 4, 8), 2), '4'], 'incorrect', W1,
         'C\'est le coefficient $k$ écrit en pourcentage : en un an, le capital est multiplié par '
         '$\\mathrm{e}^{ 0.04 }$.'),
    spec('Coefficient', 1, [ar(cont(1000, 4, 8), 2), ar(math.exp(0.04) * 100, 2)], 'incorrect',
         W1, 'C\'est le coefficient multiplicateur, en pourcentage : le taux d\'évolution est '
         '$\\mathrm{e}^{ 0.04 }-1$.'),
    spec('Pas en pourcentage', 1, [ar(cont(1000, 4, 8), 2), ar(math.exp(0.04) - 1, 2)],
         'incorrect', W1, M_J2_PAS_PC),
]
ecrire('J2-probleme-capital-discret-et-continu', modele(
    'Problème : capital à intérêts composés et modèle continu',
    'Capital à t % (suite géométrique) et modèle continu C0 e^(kt) : capital au bout de n ans, taux '
    'annuel équivalent e^k − 1.',
    j2, j2s, R_297, level=3, delay=240, cours=False))

# --- J3. Dilution ---------------------------------------------------------------------------


def conc(tt):
    return '{{eval:c0*exp(-r*(' + tt + ')/100);a2}}'


M_J3_SIGNE = 'L\'exposant est négatif : la concentration diminue.'
M_J3_UNE_H = 'Tu as calculé la concentration au bout d\'une heure : remplace $t$ par ${{t1}}$.'
M_J3_DECALE = ('À cette heure-là, la concentration est déjà sous le seuil : l\'encadrement commence '
               'une heure plus tôt.')
M_J3_DROITE = 'La borne de droite est la première heure du tableau où la concentration est sous le seuil.'
M_J3_K = ('$k$ n\'est pas le taux d\'évolution : en une heure, la concentration est multipliée par '
          '$\\mathrm{e}^{-{{kd}}}$.')
M_J3_RESTE = 'C\'est le pourcentage qui reste au bout d\'une heure : on demande la baisse.'
M_J3_INIT = 'Pour $t = 0$, $\\mathrm{e}^{0}=1$ : la concentration initiale est celle de l\'instant $0$.'

CTX_J3 = ('On injecte un médicament dans le sang d\'un patient. Sa concentration, en mg/L, '
          '$t$ heures après l\'injection, est $C(t)={{c0}}\\,\\mathrm{e}^{-{{kd}}t}$.\n\n')
j3 = [
    variation(CTX_J3 + 'Voici quelques valeurs de $C(t)$, arrondies au centième.\n\n'
              '| $t$ | $C(t)$ |\n|---|---|\n' + lignes(conc, -2, 2)
              + '\n1. Quelle est la concentration au bout de ${{t1}}$ heures, arrondie au '
              'centième ?\n\n$C({{t1}})\\approx?~\\unit{mg/L}$\n\n2. Le médicament n\'agit plus '
              'quand la concentration passe sous ${{s}}$ mg/L. On note $T$ cet instant. Encadre '
              '$T$ entre deux nombres entiers consécutifs d\'heures.\n\n$?<T<?$',
              [var('c0', '20|40|60'), var('r', '15|20|25|30'), var('kd', '{{eval:r/100;d}}'),
               var('s', '{{eval:c0/4}}'), var('t1', '2..4'),
               var('j', '{{eval:floor(ln(4)*100/r)}}')],
              [case('{{eval:c0*exp(-r*t1/100);a2}}', [
                  erreur('{{eval:c0*exp(r*t1/100);a2}}', M_J3_SIGNE, 'Signe oublié'),
                  erreur('{{eval:c0*exp(-r/100);a2}}', M_J3_UNE_H, 'Une seule heure')]),
               case('{{j}}', [erreur('{{eval:j+1}}', M_J3_DECALE, 'Encadrement décalé')]),
               case('{{eval:j+1}}', [erreur('{{eval:j+2}}', M_J3_DROITE, 'Encadrement décalé')])],
              ['$C({{t1}})={{c0}}\\,\\mathrm{e}^{-{{kd}}\\times{{t1}}}\\approx'
               '\\mathbf{ {{eval:c0*exp(-r*t1/100);a2}} }$ mg/L.',
               '$C$ est strictement décroissante, et d\'après le tableau '
               '$C({{j}})>{{s}}>C({{eval:j+1}})$ : $\\mathbf{ {{j}}<T<{{eval:j+1}} }$.'],
              'Pour l\'encadrement, cherche dans le tableau les deux heures entre lesquelles la '
              'concentration passe sous ${{s}}$ mg/L.'),
    variation(CTX_J3 + '1. Quelle est la concentration juste après l\'injection ?\n\n'
              '$C(0)=?~\\unit{mg/L}$\n\n2. En une heure, la concentration est multipliée par '
              '$\\mathrm{e}^{-{{kd}}}$. De quel pourcentage baisse-t-elle chaque heure ? Arrondis au '
              'dixième.\n\n$?~\\%$',
              [var('c0', '20|40|60'), var('r', '15|20|25|30'), var('kd', '{{eval:r/100;d}}')],
              [case('{{c0}}', [erreur('0', M_J3_INIT, 'e^0 = 0'),
                               erreur('{{eval:c0*exp(-r/100);a2}}', M_J3_INIT, 'C(1)')]),
               case('{{eval:(1-exp(-r/100))*100;a1}}', [
                   erreur('{{r}}', M_J3_K, 'k en pourcentage'),
                   erreur('{{eval:exp(-r/100)*100;a1}}', M_J3_RESTE, 'Pourcentage restant')])],
              ['$C(0)={{c0}}\\,\\mathrm{e}^{0}=\\mathbf{ {{c0}} }$ mg/L.',
               '$\\mathrm{e}^{-{{kd}}}\\approx{{eval:exp(-r/100);a4}}$ : chaque heure, il reste '
               'environ ${{eval:exp(-r/100)*100;a1}}~\\%$ de la concentration, elle baisse donc de '
               '$\\mathbf{ {{eval:(1-exp(-r/100))*100;a1}} }~\\%$.'],
              'Un coefficient multiplicateur $q<1$ correspond à une baisse de $(1-q)\\times100~\\%$.'),
]


def c_(c0, r, t):
    return c0 * math.exp(-r * t / 100)


X0 = {'c0': 40, 'r': 20, 't1': 3}   # s = 10, T = 6,93 → j = 6
X1 = {'c0': 60, 'r': 25}
j3s = [
    spec('c0 40, r 20, t1 3 : 6 < T < 7', 0, [ar(c_(40, 20, 3), 2), '6', '7'], 'correct', X0),
    spec('Signe oublié', 0, [ar(c_(40, -20, 3), 2), '6', '7'], 'incorrect', X0, M_J3_SIGNE),
    spec('Une seule heure', 0, [ar(c_(40, 20, 1), 2), '6', '7'], 'incorrect', X0),
    spec('Encadrement décalé', 0, [ar(c_(40, 20, 3), 2), '7', '8'], 'incorrect', X0, M_J3_DECALE),
    spec('c0 60, r 25', 1, ['60', ar((1 - math.exp(-0.25)) * 100, 1)], 'correct', X1),
    spec('e^0 = 0', 1, ['0', ar((1 - math.exp(-0.25)) * 100, 1)], 'incorrect', X1, M_J3_INIT),
    spec('k en pourcentage', 1, ['60', '25'], 'incorrect', X1),
    spec('Pourcentage restant', 1, ['60', ar(math.exp(-0.25) * 100, 1)], 'incorrect', X1,
         M_J3_RESTE),
]
ecrire('J3-probleme-dilution-d-un-medicament', modele(
    'Problème : concentration d\'un médicament C0 e^(−kt)',
    'Concentration C(t) = C0 e^(−kt) : valeur au bout de t heures, seuil franchi entre deux heures '
    '(tableau de valeurs vertical), baisse horaire en pourcentage.',
    j3, j3s, R_297, level=3, delay=240, cours=False))
