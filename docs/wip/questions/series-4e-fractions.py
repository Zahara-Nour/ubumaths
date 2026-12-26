"""Écrit les 12 modèles neufs du chantier series-4e-fractions (4e, « Prendre une part d'une part :
multiplier des fractions ») dans scripts/questions/4e-series-fractions/.

Phase 0 validée par David le 2026-12-18 : docs/wip/series-4e-fractions-progress.md, section
« Lot des modèles : phase 0 », groupes A à G.

Formes (comme le lot series-4e-relatifs) :
- Cours : cartes à retourner (C1, C3, C6, C8 : `courseCard`, modèles à part, non évaluables) et vrai/faux
  (`melanger: non`, Vrai = 0, Faux = 1). Intention `course`.
- Méthodes : choix SIMPLE de la démarche, sans calcul (bonne proposition écrite en premier, index 0,
  options mélangées). Intention `method`.
Aucune case à écriture mathématique : pas d'erreur prévue (le piège de chaque option est dans la correction).
Un coup de pouce par variation, qui ne donne jamais la réponse. Variables sans `e` ni `i`.

Rangement = nœud du point : 4-005 → « simplification » ; 4-006, 4-007 → « définition » ; 4-008 →
« multiplication » ; 4-009, 4-074 → « fraction d'une quantité ».

Usage : python3 docs/wip/questions/series-4e-fractions.py scripts/questions/4e-series-fractions
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-4e-relatifs)
# ---------------------------------------------------------------------------------------------

def spec(desc, vi, answers, status, variables=None):
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': {'status': status}}


def modele(title, point, noeud, variations, specs, description, intent=None, carte=False,
           delay=20):
    options = {}
    if intent:
        options['intent'] = intent
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['4'], 'level': 1, 'delay': delay,
         'status': 'draft'}
    if options:
        m['options'] = options
    m.update({'shared': {}, 'variations': variations, 'testSpecs': specs})
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def tirage(v, variables, conditions):
    if variables:
        v['variables'] = [{'name': n, 'expression': e} for n, e in variables]
    if conditions:
        v['conditions'] = conditions
    return v


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix simple, mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps},
                   'hint': hint}, variables, conditions)


def vrai_faux(affirmation, vrai, steps, hint, variables=None, conditions=None):
    return tirage({'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
                   'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
                   'hint': hint}, variables, conditions)


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


N_SIMP = 'Nombres et calculs > Fractions : sens et écritures > simplification'
N_DEF = 'Nombres et calculs > Fractions : sens et écritures > définition'
N_MULT = 'Nombres et calculs > Fractions : calculs > multiplication'
N_FRAC = "Nombres et calculs > Fractions : calculs > fraction d'une quantité"

# Fraction a/b irréductible, plus petite que 1.
FRAC_AB = [('b', '2..9'), ('a', '1..{{eval:b-1}}')]
FRAC_CD = [('d', '2..9'), ('c', '1..{{eval:d-1}}')]


def F(n, d):
    return r'\dfrac{' + n + '}{' + d + '}'


# =============================================================================================
# A. Simplifier une fraction · Cours (4-005)
# =============================================================================================

ajouter('01-C1-carte-simplifier', modele(
    'Carte : simplifier une fraction', '4-005', N_SIMP,
    [carte_v(r'Comment simplifie-t-on une fraction ? Quand est-elle irréductible ?',
             [r'On **divise** le numérateur et le dénominateur par un **même nombre** non nul : la'
              r' fraction garde la même valeur.',
              r'$$\dfrac{12}{18} = \dfrac{12 \div 6}{18 \div 6} = \dfrac{2}{3}$$',
              r'On peut simplifier en plusieurs fois : $\dfrac{24}{36} = \dfrac{12}{18} = \dfrac{2}{3}$.',
              r'Une fraction qu\'on ne peut plus simplifier est **irréductible** : son numérateur et son'
              r' dénominateur n\'ont plus de diviseur commun autre que $1$.',
              r'Pour trouver un diviseur commun : un nombre pair se divise par $2$ ; si la somme de ses'
              r' chiffres est un multiple de $3$ (de $9$), il se divise par $3$ (par $9$) ; s\'il se'
              r' termine par $0$ ou $5$, il se divise par $5$.'],
             r'Pense à $\dfrac{12}{18}$ : quel nombre divise à la fois $12$ et $18$ ?')],
    [], 'Carte de cours : simplifier une fraction en divisant par un diviseur commun, en plusieurs'
    ' fois ; fraction irréductible ; critères de divisibilité par 2, 3, 5, 9', intent='course', carte=True))

ajouter('02-C2-vrai-faux-simplifier', modele(
    'Cours : simplifier une fraction, vrai ou faux', '4-005', N_SIMP,
    [vrai_faux('$$' + F('{{eval:k*a}}', '{{eval:k*b}}') + ' = ' + F('{{a}}', '{{b}}') + '$$', True,
               [r'On divise le numérateur et le dénominateur par ${{k}}$ :'
                r' $\dfrac{{{eval:k*a}} \div {{k}}}{{{eval:k*b}} \div {{k}}} = \dfrac{{{a}}}{{{b}}}$.'],
               r'Cherche un nombre qui divise à la fois le numérateur et le dénominateur.',
               [('k', '3|5|7')] + FRAC_AB, ['gcd(a,b)==1']),
     vrai_faux(r'Pour simplifier $' + F('{{eval:a+k}}', '{{eval:b+k}}') + r'$, on soustrait ${{k}}$ au'
               r' numérateur et au dénominateur : $' + F('{{eval:a+k}}', '{{eval:b+k}}') + ' = '
               + F('{{a}}', '{{b}}') + '$.', False,
               [r'Simplifier, c\'est **diviser** le numérateur et le dénominateur par un même nombre,'
                r' jamais soustraire : soustraire change la valeur de la fraction.',
                r'Par exemple, $\dfrac{3}{4} = 0,75$ mais $\dfrac{3 - 2}{4 - 2} = \dfrac{1}{2} = 0,5$.'],
               r'Simplifier ne doit pas changer la valeur de la fraction. Est-ce le cas ici ?',
               [('k', '2..9')] + FRAC_AB, ['gcd(a,b)==1']),
     vrai_faux(r'La fraction $' + F('{{eval:3*a}}', '{{eval:3*b}}') + r'$ est irréductible.', False,
               [r'${{eval:3*a}}$ et ${{eval:3*b}}$ sont tous les deux divisibles par $3$ (la somme de'
                r' leurs chiffres est un multiple de $3$).',
                r'$\dfrac{{{eval:3*a}}}{{{eval:3*b}}} = \dfrac{{{a}}}{{{b}}}$ : on pouvait encore'
                r' simplifier.'],
               r'Additionne les chiffres du numérateur, puis ceux du dénominateur.',
               [('b', '4..9'), ('a', '2..{{eval:b-1}}')], ['gcd(a,b)==1'])],
    specs_vf(0, True, {'k': 3, 'b': 5, 'a': 2}) + specs_vf(1, False, {'k': 4, 'b': 7, 'a': 3})
    + specs_vf(2, False, {'b': 7, 'a': 4}),
    'Vrai ou faux : ka/kb = a/b ; simplifier en soustrayant (faux) ; 3a/3b irréductible (faux)',
    intent='course'))

# =============================================================================================
# B. Simplifier une fraction · Méthodes (4-005)
# =============================================================================================

ajouter('03-M1-methode-simplifier', modele(
    'Méthode : simplifier une fraction, que faire ?', '4-005', N_SIMP,
    [choix(r'Pour simplifier $' + F('{{eval:7*a}}', '{{eval:7*b}}') + r'$, on divise le numérateur et'
           r' le dénominateur par…',
           r'$7$, qui divise ${{eval:7*a}}$ et ${{eval:7*b}}$.',
           [r'$2$, car ${{eval:7*a}}$ est pair.',
            r'${{eval:7*b-7*a}}$, la différence des deux nombres.',
            r'$10$, pour obtenir des nombres ronds.'],
           [r'Il faut un nombre qui divise **à la fois** le numérateur et le dénominateur.',
            r'${{eval:7*a}} = 7 \times {{a}}$ et ${{eval:7*b}} = 7 \times {{b}}$ : on divise par $7$.',
            r'$2$ ne divise pas ${{eval:7*b}}$, qui est impair ; la différence et $10$ ne divisent pas'
            r' les deux nombres.'],
           r'Cherche dans la table de $7$.',
           [('a', '2|4|8'), ('b', '3|5|9|11')], ['gcd(a,b)==1', 'b-a>1']),
     choix(r'Comment voir que $3$ divise ${{eval:3*x}}$ et ${{eval:3*y}}$ ?',
           r'La somme des chiffres de chacun est un multiple de $3$.',
           [r'Les deux nombres sont impairs.',
            r'Leur dernier chiffre est $3$, $6$ ou $9$.',
            r'Leur somme est un nombre pair.'],
           [r'Un nombre est divisible par $3$ quand la **somme de ses chiffres** est un multiple de $3$.',
            r'Être impair ne dit rien sur $3$ ($25$ est impair) ; le dernier chiffre ne suffit pas'
            r' ($13$ se termine par $3$) ; la parité de la somme n\'y change rien.'],
           r'Quel est le critère de divisibilité par $3$ ?',
           [('x', '11..33'), ('y', '11..33')],
           ['mod(3*x,2)==1', 'mod(3*y,2)==1', 'x<y', 'mod(x,3)!=0', 'mod(y,3)!=0']),
     choix(r'On a écrit $' + F('{{eval:4*a}}', '{{eval:4*b}}') + ' = ' + F('{{eval:2*a}}', '{{eval:2*b}}')
           + r'$. Que faire ensuite ?',
           r'Continuer : ${{eval:2*a}}$ et ${{eval:2*b}}$ sont encore divisibles par $2$.',
           [r'S\'arrêter : on a déjà simplifié une fois.',
            r'S\'arrêter : on ne simplifie jamais deux fois une fraction.',
            r'Diviser seulement le numérateur par $2$.'],
           [r'On simplifie **tant que** le numérateur et le dénominateur ont un diviseur commun.',
            r'$\dfrac{{{eval:2*a}}}{{{eval:2*b}}} = \dfrac{{{a}}}{{{b}}}$, qui est irréductible.',
            r'On divise toujours **les deux** par le même nombre.'],
           r'${{eval:2*a}}$ et ${{eval:2*b}}$ ont-ils encore un diviseur commun ?',
           [('b', '3..9'), ('a', '1..{{eval:b-1}}')], ['gcd(a,b)==1'])],
    specs_choix(0, 'par 7', ['par 2', 'par la différence', 'par 10'], {'a': 2, 'b': 5})
    + specs_choix(1, 'somme des chiffres', ['impairs', 'dernier chiffre', 'somme paire'],
                  {'x': 17, 'y': 19})
    + specs_choix(2, 'continuer', ['déjà simplifié', 'jamais deux fois', 'numérateur seul'],
                  {'b': 5, 'a': 3}),
    'Choix de la démarche : diviser par un diviseur commun ; critère de divisibilité par 3 ; simplifier'
    ' jusqu\'à la fraction irréductible', intent='method'))

# =============================================================================================
# C. Nombre rationnel et opposé · Cours (4-006, 4-007)
# =============================================================================================

ajouter('04-C3-carte-rationnel', modele(
    'Carte : nombre rationnel et opposé', '4-006', N_DEF,
    [carte_v(r'Qu\'est-ce qu\'un nombre rationnel ? Comment écrit-on son opposé ?',
             [r'Un **nombre rationnel** est le quotient de deux entiers relatifs : $\dfrac{a}{b}$, avec'
              r' $b \neq 0$. C\'est le nombre qui, multiplié par $b$, donne $a$ :'
              r' $7 \times \dfrac{3}{7} = 3$.',
              r'Les entiers et les décimaux sont des rationnels : $-6 = \dfrac{-6}{1}$,'
              r' $0,7 = \dfrac{7}{10}$. Mais $\dfrac{1}{3} = 0,333\ldots$ n\'est ni un entier, ni un'
              r' décimal.',
              r'**Opposé** : $-\dfrac{a}{b} = \dfrac{-a}{b} = \dfrac{a}{-b}$, et'
              r' $\dfrac{-a}{-b} = \dfrac{a}{b}$ (règle des signes du quotient).'],
             r'Pense à $\dfrac{3}{7}$ : quel lien avec $7$ et $3$ ?')],
    [], 'Carte de cours : nombre rationnel (quotient de deux entiers relatifs, b × a/b = a), entiers et'
    ' décimaux rationnels, 1/3 ; opposé d\'un rationnel et place du signe', intent='course', carte=True))

ajouter('05-C4-vrai-faux-rationnel', modele(
    'Cours : nombre rationnel, vrai ou faux', '4-006', N_DEF,
    [vrai_faux(r'$-{{x}}$ est un nombre rationnel.', True,
               [r'$-{{x}} = \dfrac{-{{X}}}{10}$ : c\'est le quotient de deux entiers relatifs.',
                r'Tout nombre décimal est un nombre rationnel.'],
               r'Peux-tu écrire $-{{x}}$ comme un quotient de deux entiers ?',
               [('X', '11..99'), ('x', 'eval:X/10;d')], ['mod(X,10)!=0']),
     vrai_faux(r'$' + F('{{a}}', '{{d}}') + r'$ est un nombre décimal.', False,
               [r'${{a}} \div {{d}} = {{eval:floor(10000*a/d)/10000;d}}\ldots$ : la division ne'
                r' s\'arrête jamais.',
                r'$\dfrac{{{a}}}{{{d}}}$ est un nombre rationnel, mais pas un nombre décimal.'],
               r'Pose la division de ${{a}}$ par ${{d}}$.',
               [('d', '3|7|9'), ('a', '1..{{eval:d-1}}')], ['gcd(a,d)==1']),
     vrai_faux(r'$${{b}} \times ' + F('-{{a}}', '{{b}}') + ' = -{{a}}$$', True,
               [r'$\dfrac{-{{a}}}{{{b}}}$ est le nombre qui, multiplié par ${{b}}$, donne $-{{a}}$.'],
               r'Que donne $7 \times \dfrac{3}{7}$ ?',
               [('b', '3..12'), ('a', '1..20')], ['gcd(a,b)==1', 'a!=b'])],
    specs_vf(0, True, {'X': 25, 'x': '2.5'}) + specs_vf(1, False, {'d': 3, 'a': 1})
    + specs_vf(2, True, {'b': 7, 'a': 3}),
    'Vrai ou faux : un décimal relatif est rationnel ; a/3, a/7, a/9 ne sont pas décimaux ; b × (−a)/b = −a',
    intent='course'))

ajouter('06-C5-vrai-faux-oppose', modele(
    'Cours : opposé d\'un nombre rationnel, vrai ou faux', '4-007', N_DEF,
    [vrai_faux('$$' + F('-{{a}}', '{{b}}') + ' = ' + F('{{a}}', '-{{b}}') + '$$', True,
               [r'Dans les deux quotients, un seul des deux nombres est négatif : les deux sont égaux à'
                r' $-\dfrac{{{a}}}{{{b}}}$.'],
               r'Applique la règle des signes à chaque quotient.',
               FRAC_AB, ['gcd(a,b)==1']),
     vrai_faux(r'$' + F('-{{a}}', '-{{b}}') + r'$ est un nombre négatif.', False,
               [r'Le numérateur et le dénominateur sont de **même signe** : le quotient est **positif**.',
                r'$\dfrac{-{{a}}}{-{{b}}} = \dfrac{{{a}}}{{{b}}}$'],
               r'Compte les signes « − » du quotient.',
               FRAC_AB, ['gcd(a,b)==1']),
     vrai_faux(r'L\'opposé de $' + F('{{a}}', '{{b}}') + r'$ est $' + F('{{b}}', '{{a}}') + '$.', False,
               [r'$\dfrac{{{b}}}{{{a}}}$ est l\'**inverse** de $\dfrac{{{a}}}{{{b}}}$, pas son opposé.',
                r'L\'opposé de $\dfrac{{{a}}}{{{b}}}$ est $-\dfrac{{{a}}}{{{b}}}$ : leur somme est nulle.'],
               r'La somme d\'un nombre et de son opposé vaut $0$.',
               [('b', '3..9'), ('a', '2..{{eval:b-1}}')], ['gcd(a,b)==1'])],
    specs_vf(0, True, {'b': 5, 'a': 2}) + specs_vf(1, False, {'b': 5, 'a': 2})
    + specs_vf(2, False, {'b': 5, 'a': 2}),
    'Vrai ou faux : (−a)/b = a/(−b) ; (−a)/(−b) négatif (faux) ; l\'opposé n\'est pas l\'inverse',
    intent='course'))

# =============================================================================================
# D. Multiplier des fractions · Cours (4-008)
# =============================================================================================

ajouter('07-C6-carte-multiplier', modele(
    'Carte : multiplier des fractions', '4-008', N_MULT,
    [carte_v(r'Comment multiplie-t-on deux fractions ?',
             [r'On multiplie les numérateurs entre eux et les dénominateurs entre eux :'
              r' $$\dfrac{a}{b} \times \dfrac{c}{d} = \dfrac{a \times c}{b \times d}$$',
              r'Pas de dénominateur commun à chercher : $\dfrac{2}{3} \times \dfrac{5}{7} = \dfrac{10}{21}$.',
              r'Le signe suit la règle des signes :'
              r' $\left(-\dfrac{3}{4}\right) \times \dfrac{2}{5} = -\dfrac{6}{20} = -\dfrac{3}{10}$.',
              r'On simplifie **avant** de multiplier :'
              r' $\dfrac{6}{35} \times \dfrac{14}{9} = \dfrac{2 \times 3 \times 2 \times 7}{5 \times 7'
              r' \times 3 \times 3} = \dfrac{4}{15}$.',
              r'Un entier $n$ s\'écrit $\dfrac{n}{1}$ : $\dfrac{2}{3} \times 5 = \dfrac{10}{3}$.'],
             r'Pense à $\dfrac{2}{3} \times \dfrac{5}{7}$.')],
    [], 'Carte de cours : produit de deux fractions, signe, simplifier avant de multiplier, produit par'
    ' un entier', intent='course', carte=True))

ajouter('08-C7-vrai-faux-produit', modele(
    'Cours : produit de fractions, vrai ou faux', '4-008', N_MULT,
    [vrai_faux('$$' + F('{{a}}', '{{b}}') + r' \times ' + F('{{c}}', '{{d}}') + ' = '
               + F('{{eval:a*c}}', '{{eval:b*d}}') + '$$', True,
               [r'On multiplie les numérateurs entre eux et les dénominateurs entre eux :'
                r' $\dfrac{{{a}} \times {{c}}}{{{b}} \times {{d}}} = \dfrac{{{eval:a*c}}}{{{eval:b*d}}}$.'],
               r'Que fait-on des numérateurs ? Et des dénominateurs ?',
               FRAC_AB + FRAC_CD, ['gcd(a,b)==1', 'gcd(c,d)==1', 'b!=d']),
     vrai_faux(r'Pour multiplier deux fractions, on les met d\'abord au même dénominateur.', False,
               [r'C\'est pour **additionner** ou **soustraire** qu\'il faut un dénominateur commun.',
                r'Pour multiplier, on multiplie directement les numérateurs et les dénominateurs.'],
               r'Pense à $\dfrac{1}{2} \times \dfrac{1}{3}$ : la moitié d\'un tiers.'),
     vrai_faux('$$' + F('{{a}}', '{{b}}') + r' \times ' + F('{{c}}', '{{b}}') + ' = '
               + F('{{eval:a*c}}', '{{b}}') + '$$', False,
               [r'Les dénominateurs se multiplient aussi :'
                r' $\dfrac{{{a}}}{{{b}}} \times \dfrac{{{c}}}{{{b}}} = \dfrac{{{eval:a*c}}}{{{eval:b*b}}}$.',
                r'On garde le dénominateur pour une **somme**, pas pour un produit.'],
               r'Que fait-on des dénominateurs dans un produit ?',
               [('b', '3..9'), ('a', '1..{{eval:b-1}}'), ('c', '1..{{eval:b-1}}')],
               ['gcd(a,b)==1', 'gcd(c,b)==1']),
     vrai_faux(r'$\left(-' + F('{{a}}', '{{b}}') + r'\right) \times \left(-' + F('{{c}}', '{{d}}')
               + r'\right)$ est un nombre négatif.', False,
               [r'Deux facteurs négatifs : le produit est **positif**.',
                r'$\left(-\dfrac{{{a}}}{{{b}}}\right) \times \left(-\dfrac{{{c}}}{{{d}}}\right) ='
                r' \dfrac{{{eval:a*c}}}{{{eval:b*d}}}$'],
               r'Applique la règle des signes du produit.',
               FRAC_AB + FRAC_CD, ['gcd(a,b)==1', 'gcd(c,d)==1'])],
    specs_vf(0, True, {'b': 3, 'a': 2, 'd': 7, 'c': 5}) + specs_vf(1, False)
    + specs_vf(2, False, {'b': 5, 'a': 2, 'c': 3}) + specs_vf(3, False, {'b': 3, 'a': 2, 'd': 7, 'c': 5}),
    'Vrai ou faux : a/b × c/d = ac/bd ; pas de dénominateur commun ; dénominateur gardé (faux) ; signe'
    ' d\'un produit de deux négatifs', intent='course'))

# =============================================================================================
# E. Multiplier des fractions · Méthodes (4-008)
# =============================================================================================

ajouter('09-M2-methode-produit', modele(
    'Méthode : produit de fractions, par quoi commencer ?', '4-008', N_MULT,
    [choix(r'Pour calculer $' + F('{{eval:2*p}}', '{{eval:5*q}}') + r' \times ' + F('{{eval:2*q}}', '{{eval:3*p}}')
           + r'$ le plus simplement, on…',
           r'simplifie avant de multiplier : ${{p}}$ et ${{q}}$ sont des facteurs communs.',
           [r'met d\'abord les deux fractions au même dénominateur.',
            r'multiplie en croix : ${{eval:2*p}} \times {{eval:3*p}}$ et ${{eval:5*q}} \times {{eval:2*q}}$.',
            r'simplifie chaque fraction séparément, puis multiplie.'],
           [r'${{eval:2*p}} = 2 \times {{p}}$ et ${{eval:3*p}} = 3 \times {{p}}$ ; ${{eval:2*q}} = 2'
            r' \times {{q}}$ et ${{eval:5*q}} = 5 \times {{q}}$.',
            r'On barre ${{p}}$ et ${{q}}$ avant de multiplier : les nombres restent petits.',
            r'Chaque fraction seule est déjà irréductible : c\'est entre les deux qu\'on simplifie.'],
           r'Décompose chaque nombre en produit.',
           [('p', '7|11|13'), ('q', '7|11|13')], ['p!=q']),
     choix(r'Pour calculer $\left(-' + F('{{a}}', '{{b}}') + r'\right) \times ' + F('{{c}}', '-{{d}}')
           + r'$, on commence par…',
           r'trouver le signe du produit.',
           [r'mettre les deux fractions au même dénominateur.',
            r'additionner les signes : « − » et « − » donnent « − ».',
            r'ignorer les signes : un produit de fractions est toujours positif.'],
           [r'Deux nombres négatifs : le produit est **positif**.',
            r'On multiplie ensuite les nombres sans leur signe :'
            r' $\dfrac{{{a}} \times {{c}}}{{{b}} \times {{d}}}$.'],
           r'Combien de signes « − » y a-t-il dans le calcul ?',
           FRAC_AB + FRAC_CD, ['gcd(a,b)==1', 'gcd(c,d)==1']),
     choix(r'Pour calculer $' + F('{{a}}', '{{b}}') + r' \times {{n}}$, on…',
           r'écrit ${{n}} = \dfrac{{{n}}}{1}$ et on multiplie le numérateur par ${{n}}$.',
           [r'multiplie le numérateur et le dénominateur par ${{n}}$.',
            r'multiplie le dénominateur par ${{n}}$.',
            r'met ${{n}}$ au dénominateur ${{b}}$, puis on additionne.'],
           [r'$\dfrac{{{a}}}{{{b}}} \times {{n}} = \dfrac{{{a}}}{{{b}}} \times \dfrac{{{n}}}{1} ='
            r' \dfrac{{{a}} \times {{n}}}{{{b}}}$',
            r'Multiplier le numérateur et le dénominateur par ${{n}}$ ne change pas la valeur : ce'
            r' n\'est pas multiplier par ${{n}}$.'],
           r'Comment s\'écrit ${{n}}$ sous forme de fraction ?',
           FRAC_AB + [('n', '2..9')], ['gcd(a,b)==1', 'gcd(n,b)==1'])],
    specs_choix(0, 'simplifier avant', ['même dénominateur', 'en croix', 'chaque fraction seule'],
                {'p': 7, 'q': 11})
    + specs_choix(1, 'le signe', ['même dénominateur', 'additionner les signes', 'ignorer'],
                  {'b': 4, 'a': 3, 'd': 5, 'c': 2})
    + specs_choix(2, 'n = n/1', ['les deux par n', 'dénominateur', 'additionner'],
                  {'b': 3, 'a': 2, 'n': 5}),
    'Choix de la démarche : simplifier avant de multiplier ; le signe d\'abord ; un entier n = n/1',
    intent='method'))

# =============================================================================================
# F. Fraction d'une fraction · Cours (4-009)
# =============================================================================================

ajouter('10-C8-carte-fraction-fraction', modele(
    'Carte : fraction d\'une fraction', '4-009', N_FRAC,
    [carte_v(r'Comment calcule-t-on $\dfrac{2}{3}$ de $\dfrac{3}{5}$ ?',
             [r'Prendre une fraction d\'un nombre, c\'est **multiplier** par cette fraction : « de »'
              r' se traduit par « $\times$ ».',
              r'$$\dfrac{2}{3} \text{ de } \dfrac{3}{5} = \dfrac{2}{3} \times \dfrac{3}{5} ='
              r' \dfrac{6}{15} = \dfrac{2}{5}$$',
              'Sur un rectangle : on prend $3$ colonnes sur $5$, puis $2$ lignes sur $3$ dans ces'
              ' colonnes, soit $6$ cases sur $15$.\n\n```partage\nforme: grille 3x5\ngris: 1, 2, 3, 6,'
              ' 7, 8\n```\n\n',
              r'Avec une quantité : $\dfrac{3}{4}$ de $20~\unit{€}$, c\'est'
              r' $\dfrac{3}{4} \times 20 = 15~\unit{€}$.'],
             r'Que veut dire « de » dans « la moitié de » ?')],
    [], 'Carte de cours : fraction d\'une fraction = produit ; schéma en grille ; fraction d\'une'
    ' quantité', intent='course', carte=True))

ajouter('11-C9-vrai-faux-fraction-fraction', modele(
    'Cours : fraction d\'une fraction, vrai ou faux', '4-009', N_FRAC,
    [vrai_faux(r'$' + F('1', '{{a}}') + r'$ de $' + F('1', '{{b}}') + r'$, c\'est $'
               + F('1', '{{eval:a*b}}') + '$.', True,
               [r'$\dfrac{1}{{{a}}} \times \dfrac{1}{{{b}}} = \dfrac{1}{{{eval:a*b}}}$ : on partage'
                r' $\dfrac{1}{{{b}}}$ en ${{a}}$ parts égales.'],
               r'« de » se traduit par « $\times$ ».',
               [('a', '2..5'), ('b', '2..6')], ['a!=b']),
     vrai_faux(r'$' + F('{{a}}', '{{b}}') + r'$ de $' + F('{{c}}', '{{d}}') + r'$, c\'est $'
               + F('{{a}}', '{{b}}') + ' + ' + F('{{c}}', '{{d}}') + '$.', False,
               [r'Prendre une fraction **d\'**une fraction, c\'est multiplier :'
                r' $\dfrac{{{a}}}{{{b}}} \times \dfrac{{{c}}}{{{d}}}$.',
                r'La somme serait plus grande que $\dfrac{{{c}}}{{{d}}}$, alors qu\'on en prend une'
                r' partie.'],
               r'Prendre une partie d\'une quantité, est-ce l\'agrandir ?',
               FRAC_AB + FRAC_CD, ['gcd(a,b)==1', 'gcd(c,d)==1']),
     vrai_faux(r'Les $' + F('{{a}}', '{{b}}') + r'$ d\'une quantité sont plus petits que cette'
               r' quantité.', True,
               [r'$\dfrac{{{a}}}{{{b}}}$ est plus petit que $1$ : on en prend seulement une partie.'],
               r'Compare $\dfrac{{{a}}}{{{b}}}$ et $1$.',
               [('b', '3..9'), ('a', '2..{{eval:b-1}}')], ['gcd(a,b)==1'])],
    specs_vf(0, True, {'a': 2, 'b': 3}) + specs_vf(1, False, {'b': 3, 'a': 2, 'd': 5, 'c': 3})
    + specs_vf(2, True, {'b': 4, 'a': 3}),
    'Vrai ou faux : 1/a de 1/b = 1/ab ; a/b de c/d n\'est pas une somme ; une fraction plus petite que 1'
    ' d\'une quantité est plus petite qu\'elle', intent='course'))

# =============================================================================================
# G. Fraction d'une fraction · Méthodes (4-074)
# =============================================================================================

ajouter('12-M3-methode-fraction-fraction', modele(
    'Méthode : fraction d\'une fraction, quel calcul ?', '4-074', N_FRAC,
    [choix(r'Les $' + F('{{a}}', '{{b}}') + r'$ des élèves d\'un collège sont demi-pensionnaires, et les $'
           + F('{{c}}', '{{d}}') + r'$ des demi-pensionnaires mangent du pain. Pour trouver la fraction des'
           r' élèves qui mangent du pain, on calcule…',
           r'$' + F('{{c}}', '{{d}}') + r' \times ' + F('{{a}}', '{{b}}') + '$',
           [r'$' + F('{{c}}', '{{d}}') + ' + ' + F('{{a}}', '{{b}}') + '$',
            r'$' + F('{{a}}', '{{b}}') + ' - ' + F('{{c}}', '{{d}}') + '$',
            r'$' + F('{{a}}', '{{b}}') + r' \div ' + F('{{c}}', '{{d}}') + '$'],
           [r'On prend les $\dfrac{{{c}}}{{{d}}}$ **des** $\dfrac{{{a}}}{{{b}}}$ des élèves : c\'est une'
            r' fraction d\'une fraction, donc un produit.',
            r'Une somme ou un quotient donnerait plus d\'élèves que les demi-pensionnaires.'],
           r'Que veut dire « les $\dfrac{{{c}}}{{{d}}}$ des demi-pensionnaires » ?',
           FRAC_AB + FRAC_CD, ['gcd(a,b)==1', 'gcd(c,d)==1', 'b!=d']),
     choix(r'Pour colorier les $' + F('{{a}}', '{{b}}') + r'$ des $' + F('{{c}}', '{{d}}')
           + r'$ d\'un rectangle, on…',
           r'partage le rectangle en ${{d}}$ colonnes et en prend ${{c}}$, puis partage en ${{b}}$'
           r' lignes et colorie ${{a}}$ lignes dans ces colonnes.',
           [r'colorie les $' + F('{{a}}', '{{b}}') + r'$ du rectangle, puis les $' + F('{{c}}', '{{d}}')
            + r'$ du rectangle.',
            r'colorie ${{eval:a+c}}$ cases sur ${{eval:b*d}}$.',
            r'partage le rectangle en ${{eval:b+d}}$ parts et en colorie ${{eval:a+c}}$.'],
           [r'On prend d\'abord les $\dfrac{{{c}}}{{{d}}}$ du rectangle : ${{c}}$ colonnes sur ${{d}}$.',
            r'Puis les $\dfrac{{{a}}}{{{b}}}$ **de cette partie** : ${{a}}$ lignes sur ${{b}}$ dans ces'
            r' colonnes, soit ${{eval:a*c}}$ cases sur ${{eval:b*d}}$.'],
           r'Quelle partie prend-on en premier ?',
           [('b', '2..5'), ('a', '1..{{eval:b-1}}'), ('d', '2..5'), ('c', '1..{{eval:d-1}}')],
           ['b!=d', 'a*c>1', 'a+c!=a*c'])],
    specs_choix(0, 'produit', ['somme', 'différence', 'quotient'], {'b': 3, 'a': 2, 'd': 4, 'c': 3})
    + specs_choix(1, 'colonnes puis lignes', ['du rectangle entier', 'a + c cases', 'b + d parts'],
                  {'b': 3, 'a': 2, 'd': 5, 'c': 3}),
    'Choix de la démarche : fraction d\'une fraction en contexte = produit ; représenter a/b de c/d'
    ' sur un rectangle', intent='method'))


# =============================================================================================
# Écriture
# =============================================================================================

def sans_barre(x):
    """`\\'` des chaînes brutes → apostrophe simple."""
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
    with open(os.path.join(DOSSIER, nom + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
