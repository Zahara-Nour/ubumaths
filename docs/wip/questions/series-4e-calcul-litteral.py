"""Écrit les 14 modèles neufs du chantier series-4e-calcul-litteral (4e, « Transformer une expression :
développer et factoriser ») dans le dossier donné (scripts/questions/4e-series-calcul-litteral).

Phase 0 validée par David le 2026-12-20 : docs/wip/series-4e-calcul-litteral-progress.md, section
« Lot des modèles : phase 0 ».

Formes (comme le lot series-4e-pythagore) :
- Cours : cartes à retourner (C1, C3, C5, C6 : `courseCard`, modèles à part, non évaluables) et vrai/faux
  (`melanger: non`, Vrai = 0, Faux = 1). Intention `course`.
- Méthodes : choix SIMPLE de la démarche, sans calcul (bonne proposition écrite en premier, index 0,
  options mélangées). Intention `method`.
- P1, P2 : une case par variation, trois erreurs prévues, vérifiées sur tous les tirages par `verifier()`
  (ni la bonne réponse, ni deux erreurs égales).
- D1 : étapes à ranger, intention `proof` ; specs posées d'après l'ordre affiché (ranger-attendus.ts).
Un coup de pouce par variation, qui ne donne jamais la réponse. Variables sans `e` ni `i`.

Rangement = nœud du point (lu en base) : 4-022 « développement » ; 4-070 « factorisation » ;
4-021, 4-075, 4-023 « Calcul littéral ».

Usage : python3 docs/wip/questions/series-4e-calcul-litteral.py scripts/questions/4e-series-calcul-litteral
        python3 docs/wip/questions/series-4e-calcul-litteral.py --verifier
"""
import json
import math
import os
import sys

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_CL = 'Algèbre > Calcul littéral'
N_DEV = 'Algèbre > Calcul littéral > développement'
N_FAC = 'Algèbre > Calcul littéral > factorisation'


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if message:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def modele(title, noeud, point, variations, specs, description, intent=None, carte=False, delay=20):
    options = {}
    if intent:
        options['intent'] = intent
    if carte:
        options['courseCard'] = True
    return {'rangement': {'noeud': noeud, 'point': point}, 'title': title, 'description': description,
            'grades': ['4'], 'level': 1, 'delay': delay, 'status': 'draft', 'options': options,
            'shared': {}, 'variations': variations, 'testSpecs': specs}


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


def ranger(enonce, etapes, steps, hint, variables=None, conditions=None):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [],
                   'correction': {'steps': steps}, 'hint': hint}, variables, conditions)


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


def specs_ranger(vi, juste, variables=None):
    """`juste` = places dans l'ordre affiché (ranger-attendus.ts)."""
    faux_un = list(juste)
    faux_un[1], faux_un[2] = faux_un[2], faux_un[1]
    out = [spec('Étapes dans l\'ordre', vi, juste, 'correct', variables),
           spec('Erreur : deuxième et troisième étapes échangées', vi, faux_un, 'incorrect', variables)]
    affiche = [str(k) for k in range(len(juste))]
    if affiche != juste:
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect', variables))
    return out


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# =============================================================================================
# 1. Développer (4-022)
# =============================================================================================

ajouter('01-C1-carte-developper', modele(
    'Cours : développer avec la distributivité (carte)', N_DEV, '4-022',
    [carte_v(r"Que veut dire **développer** une expression ? Comment développe-t-on $k(a + b)$ ?",
             [r"**Développer**, c'est transformer un **produit** en **somme** (ou en différence).",
              r"$k(a + b) = ka + kb$ et $k(a - b) = ka - kb$ : on multiplie $k$ par **chaque** terme de la"
              r" parenthèse.",
              r"Avec un facteur négatif, on applique la règle des signes : $-3(x - 5) = -3x + 15$.",
              r"$x \times x = x^2$ et $3x \times 2x = 6x^2$ : par exemple, $x(x + 4) = x^2 + 4x$.",
              r"On réduit ensuite si c'est possible : $5(x + 2) + 3x = 5x + 10 + 3x = 8x + 10$."],
             r"Dans $k(a + b)$, par quoi faut-il multiplier $k$ ?")],
    [], "Carte de cours : développer = produit → somme, k(a + b) = ka + kb, chaque terme multiplié, facteur"
    " négatif, x × x = x², réduire ensuite", 'course', carte=True, delay=30))

ajouter('02-C2-vrai-faux-developper', modele(
    'Cours : vrai ou faux sur le développement', N_DEV, '4-022',
    [vrai_faux(r"${{k}}(x + {{a}}) = {{k}}x + {{a}}$.", False,
               [r"On multiplie ${{k}}$ par **chaque** terme de la parenthèse :"
                r" ${{k}}(x + {{a}}) = {{k}}x + {{eval:k*a}}$.",
                r"Le second terme, ${{a}}$, doit lui aussi être multiplié par ${{k}}$."],
               r"Le nombre ${{a}}$ est-il multiplié par ${{k}}$ ?",
               [('k', '2..9'), ('a', '2..9')]),
     vrai_faux(r"Développer un produit, c'est l'écrire sous la forme d'une somme.", True,
               [r"Développer transforme un produit, comme $3(x + 2)$, en une somme, comme $3x + 6$.",
                r"L'opération inverse, d'une somme vers un produit, s'appelle **factoriser**."],
               r"Que devient $3(x + 2)$ quand on le développe ?"),
     vrai_faux(r"$-{{k}}(x - {{a}}) = -{{k}}x - {{eval:k*a}}$.", False,
               [r"Le second produit est $(-{{k}}) \times (-{{a}}) = +{{eval:k*a}}$ : un produit de deux nombres"
                r" négatifs est positif.",
                r"Donc $-{{k}}(x - {{a}}) = -{{k}}x + {{eval:k*a}}$."],
               r"Quel est le signe de $(-{{k}}) \times (-{{a}})$ ?",
               [('k', '2..9'), ('a', '2..9')]),
     vrai_faux(r"$x(x + {{a}}) = x^2 + {{a}}x$.", True,
               [r"$x \times x = x^2$ et $x \times {{a}} = {{a}}x$.",
                r"Donc $x(x + {{a}}) = x^2 + {{a}}x$."],
               r"Combien vaut $x \times x$ ?",
               [('a', '2..9')])],
    specs_vf(0, False, {'k': 3, 'a': 4}) + specs_vf(1, True) + specs_vf(2, False, {'k': 2, 'a': 5})
    + specs_vf(3, True, {'a': 3}),
    "Vrai ou faux : second terme oublié, développer = produit → somme, signe d'un produit de deux négatifs,"
    " x × x = x²", 'course'))

ajouter('03-M1-methode-developper', modele(
    'Méthode : développer une expression', N_DEV, '4-022',
    [choix(r"Pour développer ${{k}}(x + {{a}})$, on…",
           r"multiplie ${{k}}$ par $x$, puis ${{k}}$ par ${{a}}$, et on ajoute les deux produits",
           [r"multiplie ${{k}}$ par $x$ seulement",
            r"ajoute ${{k}}$ à $x$ et à ${{a}}$",
            r"multiplie $x$ par ${{a}}$"],
           [r"$k(a + b) = ka + kb$ : le facteur ${{k}}$ multiplie **chaque** terme de la parenthèse.",
            r"Multiplier $x$ seulement oublie le second terme ; ajouter ${{k}}$ ne développe pas ; $x$ et ${{a}}$"
            r" ne se multiplient pas entre eux."],
           r"Combien de termes la parenthèse contient-elle ?",
           [('k', '2..9'), ('a', '2..9')]),
     choix(r"Quand on développe $-{{k}}(x - {{a}})$, le second produit est…",
           r"$(-{{k}}) \times (-{{a}})$, qui est positif",
           [r"$-{{k}} \times {{a}}$, qui est négatif",
            r"${{k}} \times (-{{a}})$, qui est négatif",
            r"$-{{k}} - {{a}}$"],
           [r"Le facteur est $-{{k}}$ et le second terme de la parenthèse est $-{{a}}$ : le second produit est"
            r" $(-{{k}}) \times (-{{a}})$.",
            r"Un produit de deux nombres négatifs est positif."],
           r"Quel est le second terme de la parenthèse, avec son signe ?",
           [('k', '2..9'), ('a', '2..9')]),
     choix(r"Pour développer et réduire ${{k}}(x + {{a}}) + {{b}}x$, on…",
           r"développe d'abord ${{k}}(x + {{a}})$, puis on regroupe les termes en $x$",
           [r"ajoute d'abord ${{a}}$ et ${{b}}x$",
            r"multiplie ${{k}}$ par ${{b}}x$",
            r"réduit d'abord ${{k}} + {{b}}$"],
           [r"La multiplication passe avant l'addition : on développe d'abord ${{k}}(x + {{a}})$.",
            r"On obtient ${{k}}x + {{eval:k*a}} + {{b}}x$, puis on regroupe les termes en $x$."],
           r"Dans cette expression, quelle opération faut-il faire en premier ?",
           [('k', '2..9'), ('a', '2..9'), ('b', '2..9')])],
    specs_choix(0, 'Chaque terme', ['x seulement', 'addition', 'x × a'], {'k': 3, 'a': 4})
    + specs_choix(1, 'Produit de deux négatifs', ['−k × a', 'k × (−a)', 'différence'], {'k': 4, 'a': 3})
    + specs_choix(2, 'Développer puis réduire', ['a + bx', 'k × bx', 'k + b'], {'k': 5, 'a': 2, 'b': 3}),
    "Choisir sans calculer : multiplier par chaque terme, signe du second produit, développer avant de réduire",
    'method'))

# =============================================================================================
# 2. Factoriser (4-070)
# =============================================================================================

ajouter('04-C3-carte-factoriser', modele(
    'Cours : factoriser avec un facteur commun (carte)', N_FAC, '4-070',
    [carte_v(r"Que veut dire **factoriser** une expression ? Comment factorise-t-on $ka + kb$ ?",
             [r"**Factoriser**, c'est transformer une **somme** (ou une différence) en **produit**.",
              r"$ka + kb = k(a + b)$ et $ka - kb = k(a - b)$ : on repère le **facteur commun** $k$.",
              r"Factoriser **le plus possible** : on met en facteur le plus grand facteur commun."
              r" $12x + 18 = 6(2x + 3)$, et non $2(6x + 9)$.",
              r"Un terme égal au facteur commun laisse $1$ dans la parenthèse : $5x + 5 = 5(x + 1)$.",
              r"On vérifie en développant le résultat : on doit retrouver l'expression de départ."],
             r"Quel facteur trouve-t-on dans les deux termes de $5x + 15$ ?")],
    [], "Carte de cours : factoriser = somme → produit, ka + kb = k(a + b), le plus grand facteur commun, le 1"
    " qui reste, vérifier en développant", 'course', carte=True, delay=30))

ajouter('05-C4-vrai-faux-facteur-commun', modele(
    'Cours : vrai ou faux sur le facteur commun', N_FAC, '4-070',
    [vrai_faux(r"Factoriser une somme, c'est l'écrire sous la forme d'un produit.", True,
               [r"Factoriser transforme une somme, comme $3x + 6$, en un produit, comme $3(x + 2)$.",
                r"L'opération inverse, d'un produit vers une somme, s'appelle **développer**."],
               r"Que devient $3x + 6$ quand on le factorise ?"),
     vrai_faux(r"${{a}}x + {{a}} = {{a}}x$.", False,
               [r"${{a}} = {{a}} \times 1$ : on écrit ${{a}}x + {{a}} = {{a}} \times x + {{a}} \times 1"
                r" = {{a}}(x + 1)$.",
                r"Le $1$ ne disparaît pas : en développant ${{a}}x$, on ne retrouve pas ${{a}}x + {{a}}$."],
               r"Développe ${{a}}x$ : retrouves-tu ${{a}}x + {{a}}$ ?",
               [('a', '2..9')]),
     vrai_faux(r"${{g}}({{eval:m*p}}x + {{eval:m*q}})$ est la factorisation la plus poussée de"
               r" ${{eval:g*m*p}}x + {{eval:g*m*q}}$.", False,
               [r"${{eval:m*p}}$ et ${{eval:m*q}}$ ont encore le facteur commun ${{m}}$ : la factorisation n'est pas"
                r" finie.",
                r"Le plus grand facteur commun est ${{eval:g*m}}$ :"
                r" ${{eval:g*m*p}}x + {{eval:g*m*q}} = {{eval:g*m}}({{p}}x + {{q}})$."],
               r"Les nombres dans la parenthèse ont-ils encore un facteur commun ?",
               [('g', '2|3'), ('m', '2|3'), ('p', '1..5'), ('q', '2..7')], ['gcd(p, q) == 1', 'p != q'])],
    specs_vf(0, True) + specs_vf(1, False, {'a': 7}) + specs_vf(2, False, {'g': 2, 'm': 3, 'p': 2, 'q': 3}),
    "Vrai ou faux : factoriser = somme → produit, le 1 oublié, le plus grand facteur commun", 'course'))

ajouter('06-M2-methode-factoriser', modele(
    'Méthode : factoriser une expression', N_FAC, '4-070',
    [choix(r"Pour factoriser ${{eval:k*a}}x + {{eval:k*b}}$, on cherche d'abord…",
           r"un facteur commun aux deux termes",
           [r"le plus grand des deux nombres", r"la somme des coefficients", r"la lettre seulement"],
           [r"Factoriser, c'est écrire $ka + kb = k(a + b)$ : il faut d'abord repérer le facteur $k$ commun aux"
            r" deux termes.",
            r"Ici, ${{eval:k*a}}x = {{k}} \times {{a}}x$ et ${{eval:k*b}} = {{k}} \times {{b}}$."],
           r"Que doivent avoir en commun les deux termes ?",
           [('k', '2..5'), ('a', '2..7'), ('b', '2..7')], ['gcd(a, b) == 1']),
     choix(r"Pour vérifier qu'une factorisation est juste, on…",
           r"développe le résultat et on le compare à l'expression de départ",
           [r"remplace la lettre par $0$", r"vérifie que le résultat contient une parenthèse",
            r"factorise une seconde fois le résultat"],
           [r"Développer défait la factorisation : si on retrouve l'expression de départ, elle est juste.",
            r"Remplacer la lettre par $0$ ne teste qu'une valeur ; une parenthèse ne prouve rien."],
           r"Quelle opération défait une factorisation ?"),
     choix(r"Pour factoriser ${{eval:g*p}}x + {{eval:g*q}}$ le plus possible, on met en facteur…",
           r"${{g}}$, le plus grand diviseur commun de ${{eval:g*p}}$ et ${{eval:g*q}}$",
           [r"${{eval:g*p}}$", r"$x$", r"${{eval:g*q}}$"],
           [r"${{eval:g*p}} = {{g}} \times {{p}}$ et ${{eval:g*q}} = {{g}} \times {{q}}$ : ${{p}}$ et ${{q}}$"
            r" n'ont plus de facteur commun, donc ${{g}}$ est le plus grand.",
            r"$x$ n'est pas dans le second terme ; ${{eval:g*p}}$ ne divise pas ${{eval:g*q}}$."],
           r"Quel est le plus grand nombre qui divise à la fois ${{eval:g*p}}$ et ${{eval:g*q}}$ ?",
           [('g', '2..6'), ('p', '2..5'), ('q', '2..7')], ['gcd(p, q) == 1', 'p != q'])],
    specs_choix(0, 'Facteur commun', ['plus grand', 'somme', 'lettre'], {'k': 3, 'a': 2, 'b': 5})
    + specs_choix(1, 'Développer pour vérifier', ['0', 'parenthèse', 'refactoriser'])
    + specs_choix(2, 'Plus grand diviseur commun', ['gp', 'x', 'gq'], {'g': 3, 'p': 2, 'q': 5}),
    "Choisir sans calculer : repérer le facteur commun, vérifier en développant, le plus grand facteur commun",
    'method'))

# =============================================================================================
# 3. Calculer astucieusement (P1 : 4-022 ; P2 : 4-070)
# =============================================================================================

P1_V = [
    tirage({'statement': r"Calcule de tête, en développant.\n\n$${{n}} \times 101 = ?$$",
            'blanks': [{'expectedAnswer': '{{eval:101*n}}', 'expectedErrors': [
                {'label': 'Second produit oublié', 'answer': '{{eval:100*n}}',
                 'message': "Tu as calculé ${{n}} \\times 100$ : il reste à ajouter ${{n}} \\times 1$."},
                {'label': '1 ajouté sans le multiplier', 'answer': '{{eval:100*n+1}}',
                 'message': "Le $1$ aussi est multiplié par ${{n}}$ : on ajoute ${{n}} \\times 1$, pas $1$."},
                {'label': '101 lu comme 11', 'answer': '{{eval:11*n}}',
                 'message': "$101 = 100 + 1$ : le premier produit est ${{n}} \\times 100$, pas"
                            " ${{n}} \\times 10$."}]}],
            'correction': {'steps': [
                r"$101 = 100 + 1$, donc ${{n}} \times 101 = {{n}} \times (100 + 1)$.",
                r"On développe : ${{n}} \times 100 + {{n}} \times 1 = {{eval:100*n}} + {{n}}"
                r" = \textcolor{{{color:primary}}}{ {{eval:101*n}} }$."]},
            'hint': r"Écris $101$ comme une somme de deux nombres faciles."},
           [('n', '12..98')], []),
    tirage({'statement': r"Un rectangle a pour largeur ${{k}}$ et pour longueur $x + {{b}}$. On le partage en deux"
                         r" rectangles, de longueurs $x$ et ${{b}}$."
                         r"\n\nÉcris son aire $\mathcal{A}$ sous forme développée.\n\n$\mathcal{A} = ?$",
            'blanks': [{'expectedAnswer': '{{k}}x+{{eval:k*b}}', 'expectedErrors': [
                {'label': 'Second terme non multiplié', 'answer': '{{k}}x+{{b}}',
                 'message': "L'aire du second petit rectangle est ${{k}} \\times {{b}}$ : le second terme aussi"
                            " est multiplié par ${{k}}$."},
                {'label': 'Somme des côtés', 'answer': 'x+{{eval:k+b}}',
                 'message': "Une aire se calcule en **multipliant** la largeur par la longueur, pas en les"
                            " ajoutant."},
                {'label': 'Premier terme non multiplié', 'answer': 'x+{{eval:k*b}}',
                 'message': "L'aire du premier petit rectangle est ${{k}} \\times x$ : le premier terme aussi"
                            " est multiplié par ${{k}}$."}]}],
            'correction': {'steps': [
                r"$\mathcal{A} = {{k}}(x + {{b}})$ : largeur fois longueur.",
                r"C'est aussi la somme des aires des deux petits rectangles : ${{k}} \times x + {{k}} \times {{b}}$.",
                r"$\mathcal{A} = \textcolor{{{color:primary}}}{ {{k}}x + {{eval:k*b}} }$."]},
            'hint': r"Calcule l'aire de chacun des deux petits rectangles."},
           [('k', '2..9'), ('b', '3..9')], []),
]

P2_V = [
    tirage({'statement': r"Calcule de tête, en factorisant.\n\n$${{n}} \times {{a}} + {{n}} \times {{eval:10-a}} = ?$$",
            'blanks': [{'expectedAnswer': '{{eval:10*n}}', 'expectedErrors': [
                {'label': 'Second produit oublié', 'answer': '{{eval:n*a+10-a}}',
                 'message': "Le nombre ${{eval:10-a}}$ est lui aussi multiplié par ${{n}}$ : ne l'ajoute pas"
                            " seul."},
                {'label': 'Facteurs multipliés', 'answer': '{{eval:n*a*(10-a)}}',
                 'message': "Avec le facteur commun ${{n}}$, on **ajoute** ${{a}}$ et ${{eval:10-a}}$ :"
                            " ${{n}} \\times ({{a}} + {{eval:10-a}})$."},
                {'label': 'Facteur ajouté', 'answer': '{{eval:n+10}}',
                 'message': "${{n}}$ multiplie la parenthèse : ${{n}} \\times ({{a}} + {{eval:10-a}})$, pas"
                            " ${{n}} + 10$."}]}],
            'correction': {'steps': [
                r"${{n}}$ est un facteur commun aux deux produits :"
                r" ${{n}} \times {{a}} + {{n}} \times {{eval:10-a}} = {{n}} \times ({{a}} + {{eval:10-a}})$.",
                r"${{n}} \times 10 = \textcolor{{{color:primary}}}{ {{eval:10*n}} }$."]},
            'hint': r"Quel nombre se trouve dans les deux produits ?"},
           [('n', '12..98'), ('a', '2..8')], []),
    tirage({'statement': r"Au marché, on achète ${{k}}$ melons à ${{a}}$ € pièce et ${{k}}$ ananas à ${{b}}$ €"
                         r" pièce.\n\nPrix total : $?$ €",
            'blanks': [{'expectedAnswer': '{{eval:k*(a+b)}}', 'expectedErrors': [
                {'label': 'Second produit oublié', 'answer': '{{eval:k*a+b}}',
                 'message': "On achète ${{k}}$ ananas, pas un seul : le prix des ananas est"
                            " ${{k}} \\times {{b}}$."},
                {'label': 'Tout ajouté', 'answer': '{{eval:k+a+b}}',
                 'message': "${{k}}$ est un nombre d'objets : on **multiplie** le prix d'un objet par ${{k}}$."},
                {'label': "Nombre d'objets oublié", 'answer': '{{eval:a+b}}',
                 'message': "Tu as le prix d'un melon et d'un ananas : on en achète ${{k}}$ de chaque."}]}],
            'correction': {'steps': [
                r"Prix total : ${{k}} \times {{a}} + {{k}} \times {{b}}$.",
                r"${{k}}$ est un facteur commun : ${{k}} \times ({{a}} + {{b}}) = {{k}} \times {{eval:a+b}}"
                r" = \textcolor{{{color:primary}}}{ {{eval:k*(a+b)}} }$ €."]},
            'hint': r"Combien coûtent un melon et un ananas ensemble ?"},
           [('k', '2..9'), ('a', '3..9'), ('b', '2..9')], []),
]

# Valeurs des réponses (juste, erreurs) par variation, pour verifier() et les specs.
SIT = {
    ('P1', 0): dict(dom=dict(n=range(12, 99)), juste=lambda t: 101 * t['n'],
                    errs=[lambda t: 100 * t['n'], lambda t: 100 * t['n'] + 1, lambda t: 11 * t['n']]),
    # expressions en x : (coefficient de x, constante)
    ('P1', 1): dict(dom=dict(k=range(2, 10), b=range(3, 10)), juste=lambda t: (t['k'], t['k'] * t['b']),
                    errs=[lambda t: (t['k'], t['b']), lambda t: (1, t['k'] + t['b']),
                          lambda t: (1, t['k'] * t['b'])]),
    ('P2', 0): dict(dom=dict(n=range(12, 99), a=range(2, 9)), juste=lambda t: 10 * t['n'],
                    errs=[lambda t: t['n'] * t['a'] + 10 - t['a'], lambda t: t['n'] * t['a'] * (10 - t['a']),
                          lambda t: t['n'] + 10]),
    ('P2', 1): dict(dom=dict(k=range(2, 10), a=range(3, 10), b=range(2, 10)),
                    juste=lambda t: t['k'] * (t['a'] + t['b']),
                    errs=[lambda t: t['k'] * t['a'] + t['b'], lambda t: t['k'] + t['a'] + t['b'],
                          lambda t: t['a'] + t['b']]),
}


def poly(c):
    """(coef de x, constante) → réponse tapée."""
    a, b = c
    return ('x' if a == 1 else f'{a}x') + (f'+{b}' if b else '')


def tape_val(v):
    return poly(v) if isinstance(v, tuple) else str(v)


def specs_sit(nom, V, tirs):
    out = []
    for vi, t in tirs:
        S = SIT[(nom, vi)]
        blank = V[vi]['blanks'][0]
        out.append(spec('Juste', vi, tape_val(S['juste'](t)), 'correct', t))
        for f, e in zip(S['errs'], blank['expectedErrors']):
            msg = e['message']
            for k, v in t.items():
                msg = msg.replace('{{' + k + '}}', str(v))
            while '{{eval:10-a}}' in msg:
                msg = msg.replace('{{eval:10-a}}', str(10 - t['a']))
            out.append(spec('Erreur prévue : ' + e['label'].lower(), vi, tape_val(f(t)), 'incorrect', t, msg))
    return out


P1_SPECS = specs_sit('P1', P1_V, [(0, {'n': 23}), (1, {'k': 4, 'b': 5})])
P1_SPECS.append(spec('Forme factorisée refusée', 1, '4(x+5)', 'bad_form', {'k': 4, 'b': 5}))
P1_SPECS[-1]['expected']['constraintViolations'] = ['form']
P2_SPECS = specs_sit('P2', P2_V, [(0, {'n': 37, 'a': 8}), (1, {'k': 3, 'a': 4, 'b': 6})])

ajouter('07-P1-calculer-vite-developpant', modele(
    'Problème : calculer vite en développant', N_DEV, '4-022', P1_V, P1_SPECS,
    "La distributivité pour calculer de tête (n × 101) et pour écrire l'aire d'un rectangle partagé en deux,"
    " sous forme développée", delay=40))

ajouter('08-P2-calculer-vite-factorisant', modele(
    'Problème : calculer vite en factorisant', N_FAC, '4-070', P2_V, P2_SPECS,
    "La factorisation pour calculer de tête (n × a + n × b, a + b = 10) et pour un prix total"
    " (k objets à a € et k objets à b €)", delay=40))

# =============================================================================================
# 4. Pairs, impairs et aires (C5 : 4-021 ; M3 : 4-075)
# =============================================================================================

ajouter('09-C5-carte-formules', modele(
    'Cours : écrire une formule avec des lettres (carte)', N_CL, '4-021',
    [carte_v(r"Comment écrit-on avec une lettre un nombre pair, un nombre impair, deux entiers consécutifs ?"
             r" Comment teste-t-on une formule ?",
             [r"$n$ désigne un nombre entier : $2n$ est **pair**, $2n + 1$ est **impair**.",
              r"$n$ et $n + 1$ sont deux entiers **consécutifs** ; $3n$ est un **multiple de 3**.",
              r"L'aire d'un triangle de base $b$ et de hauteur $h$ est $\mathcal{A} = \dfrac{b \times h}{2}$.",
              r"Pour **tester** une formule, on la calcule pour des valeurs simples dont on connaît le résultat.",
              r"On vérifie aussi l'unité : une aire est le produit de **deux** longueurs ($\unit{cm^2}$)."],
             r"Par quel nombre est divisible un nombre pair ?")],
    [], "Carte de cours : 2n pair, 2n + 1 impair, n et n + 1 consécutifs, 3n multiple de 3, aire du triangle,"
    " tester une formule, unité d'une aire", 'course', carte=True, delay=30))

ajouter('10-M3-methode-formule', modele(
    'Méthode : écrire et tester une formule', N_CL, '4-075',
    [choix(r"Pour tester une formule d'aire qu'on te propose, tu…",
           r"la calcules pour des valeurs dont tu connais déjà l'aire",
           [r"vérifies qu'elle contient toutes les lettres", r"la développes", r"comptes ses termes"],
           [r"Si la formule donne le bon résultat sur un cas connu (un carré de côté $1$, un rectangle de"
            r" $2$ sur $3$), elle est vraisemblable ; sinon, elle est fausse.",
            r"Contenir toutes les lettres, être développée ou avoir peu de termes ne dit rien sur sa justesse."],
           r"Connais-tu l'aire d'une figure simple, pour comparer ?"),
     choix(r"Pour l'aire d'un rectangle de côtés $a$ et $b$, Zoé propose $a + b$. Sa formule est fausse,"
           r" car…",
           r"une aire est le produit de deux longueurs",
           [r"elle est trop courte", r"elle n'a pas de parenthèse", r"$a$ et $b$ sont des lettres"],
           [r"Une aire s'obtient en **multipliant** deux longueurs : $\unit{cm} \times \unit{cm} = \unit{cm^2}$."
            r" Une somme de longueurs est une longueur.",
            r"Pour $a = 2$ et $b = 3$, $a + b = 5$, alors que le rectangle a une aire de $6$."],
           r"Quelle est l'unité de $a + b$ si $a$ et $b$ sont en centimètres ?"),
     choix(r"$n$ désigne un nombre entier. Pour écrire un nombre impair quelconque, on écrit…",
           r"$2n + 1$",
           [r"$n + 1$", r"$3n$", r"$2n - 2$"],
           [r"$2n$ est pair ; le nombre qui le suit, $2n + 1$, est impair, quel que soit l'entier $n$.",
            r"$n + 1$ et $3n$ sont pairs pour certains $n$ ($n = 1$, $n = 2$) ; $2n - 2 = 2(n - 1)$ est"
            r" toujours pair."],
           r"Comment écrit-on un nombre pair ? Et celui qui le suit ?")],
    specs_choix(0, 'Valeurs connues', ['lettres', 'développer', 'termes'])
    + specs_choix(1, 'Produit de deux longueurs', ['courte', 'parenthèse', 'lettres'])
    + specs_choix(2, '2n + 1', ['n + 1', '3n', '2n − 2']),
    "Choisir sans calculer : tester une formule d'aire sur un cas connu, une aire est un produit, écrire un"
    " nombre impair", 'method'))

# =============================================================================================
# 5. Démontrer avec des lettres (4-023)
# =============================================================================================

ajouter('11-C6-carte-demontrer', modele(
    'Cours : démontrer avec des lettres (carte)', N_CL, '4-023',
    [carte_v(r"Des exemples suffisent-ils à prouver une propriété ? Comment démontre-t-on avec des lettres ?",
             [r"Des **exemples** ne prouvent pas une propriété générale, même nombreux.",
              r"Un seul **contre-exemple** suffit à prouver qu'une affirmation est fausse.",
              r"Pour **démontrer** : on nomme le nombre quelconque ($n$ entier), on écrit l'expression, on la"
              r" transforme (développer, réduire, factoriser) et on conclut.",
              r"Exemple : $n + (n + 1) + (n + 2) = 3n + 3 = 3(n + 1)$, donc la somme de trois entiers consécutifs"
              r" est un multiple de $3$.",
              r"$2 \times (\text{un entier})$ est pair ; $3 \times (\text{un entier})$ est un multiple de $3$."],
             r"Peut-on essayer tous les nombres entiers ?")],
    [], "Carte de cours : exemples ≠ preuve, un contre-exemple suffit, nommer n, écrire, transformer, conclure",
    'course', carte=True, delay=30))

ajouter('12-C7-vrai-faux-demonstration', modele(
    'Cours : vrai ou faux sur exemple et démonstration', N_CL, '4-023',
    [vrai_faux(r"Si une propriété est vraie pour trois exemples, elle est démontrée.", False,
               [r"Trois exemples ne disent rien des autres nombres : une propriété peut être vraie pour trois"
                r" nombres et fausse pour un quatrième.",
                r"Pour démontrer, on raisonne sur un nombre quelconque, désigné par une lettre."],
               r"Peut-on vérifier une propriété sur tous les nombres entiers, un par un ?"),
     vrai_faux(r"Un seul contre-exemple suffit pour prouver qu'une affirmation est fausse.", True,
               [r"Une affirmation « pour tout nombre » est fausse dès qu'un seul nombre ne la vérifie pas.",
                r"Exemple : « $n^2 > n$ pour tout entier $n$ » est fausse, car $1^2 = 1$."],
               r"Que veut dire « pour tout nombre » ?"),
     vrai_faux(r"Pour tout nombre entier $n$, le nombre $2(n + {{k}})$ est pair.", True,
               [r"$n + {{k}}$ est un nombre entier.",
                r"$2(n + {{k}})$ est donc $2 \times (\text{un entier})$ : il est pair, quel que soit $n$."],
               r"Le nombre $n + {{k}}$ est-il entier ?",
               [('k', '1..9')])],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True, {'k': 3}),
    "Vrai ou faux : des exemples ne prouvent pas, un contre-exemple suffit, 2 × (entier) est pair", 'course'))

ajouter('13-M4-methode-demontrer', modele(
    "Méthode : écrire ce qu'on veut démontrer", N_CL, '4-023',
    [choix(r"Pour prouver qu'un nombre $N$ est un multiple de ${{k}}$, on cherche à l'écrire…",
           r"${{k}} \times (\text{un entier})$",
           [r"${{k}} + (\text{un entier})$", r"avec $n = {{k}}$", r"$N \div {{k}}$ pour une valeur de $n$"],
           [r"Un multiple de ${{k}}$ est un nombre de la forme ${{k}} \times (\text{un entier})$ : on transforme"
            r" $N$ jusqu'à faire apparaître ce produit.",
            r"Une somme ne suffit pas, et un calcul pour une seule valeur n'est qu'un exemple."],
           r"Qu'est-ce qu'un multiple de ${{k}}$ ?",
           [('k', '3..9')]),
     choix(r"Pour prouver que la somme de deux nombres impairs est paire, on écrit ces deux nombres…",
           r"$2n + 1$ et $2m + 1$, avec $n$ et $m$ entiers",
           [r"$3$ et $5$", r"$n$ et $n + 1$", r"$2n$ et $2m$"],
           [r"Deux nombres impairs **quelconques** s'écrivent $2n + 1$ et $2m + 1$, avec deux lettres : ils ne"
            r" sont pas forcément consécutifs.",
            r"$3$ et $5$ ne sont qu'un exemple ; $n$ et $n + 1$ sont consécutifs ; $2n$ et $2m$ sont pairs."],
           r"Comment écrit-on un nombre impair quelconque ?"),
     choix(r"Pour prouver que deux programmes de calcul donnent toujours le même résultat, on…",
           r"écrit chacun en fonction de $x$ et on compare les expressions réduites",
           [r"les essaie avec $1$, $2$ et $3$", r"compare leurs nombres d'étapes", r"les essaie avec $0$"],
           [r"On appelle $x$ le nombre choisi, on écrit le résultat de chaque programme en fonction de $x$ et on"
            r" réduit : si les deux expressions sont égales, les programmes donnent toujours le même résultat.",
            r"Des essais ne sont que des exemples ; le nombre d'étapes ne dit rien du résultat."],
           r"Comment parler de « n'importe quel nombre de départ » ?")],
    specs_choix(0, 'k × entier', ['somme', 'n = k', 'une valeur'], {'k': 5})
    + specs_choix(1, '2n + 1 et 2m + 1', ['exemple', 'consécutifs', 'pairs'])
    + specs_choix(2, 'Expressions réduites', ['essais', 'étapes', 'zéro']),
    "Choisir sans calculer : écrire un multiple de k, deux impairs quelconques, comparer deux programmes en"
    " fonction de x", 'method'))

PROG = (r"**Programme A** : choisir un nombre ; lui ajouter ${{a}}$ ; multiplier le résultat par ${{k}}$ ;"
        r" soustraire ${{eval:k*a}}$.\n\n**Programme B** : choisir un nombre ; le multiplier par ${{k}}$.")

ajouter('14-D1-demontrer-etapes', modele(
    'Démontrer avec des lettres : étapes à ranger', N_CL, '4-023',
    [ranger(r"On veut démontrer que la somme de deux entiers consécutifs est impaire."
            r"\n\nRange les étapes de la démonstration dans l'ordre.",
            [r"Soit $n$ un nombre entier : deux entiers consécutifs s'écrivent $n$ et $n + 1$.",
             r"Leur somme vaut $n + (n + 1)$.",
             r"On réduit : $n + (n + 1) = 2n + 1$.",
             r"$2n$ est pair, donc $2n + 1$ est impair : la somme de deux entiers consécutifs est impaire."],
            [r"On nomme d'abord les nombres avec une lettre, puis on écrit leur somme.",
             r"On transforme l'expression (ici, on réduit), puis on conclut."],
            r"Par quoi commence une démonstration avec des lettres ?"),
     ranger(r"On veut démontrer que la somme de deux nombres impairs est paire."
            r"\n\nRange les étapes de la démonstration dans l'ordre.",
            [r"Soit $n$ et $m$ deux nombres entiers : deux nombres impairs s'écrivent $2n + 1$ et $2m + 1$.",
             r"Leur somme vaut $(2n + 1) + (2m + 1) = 2n + 2m + 2$.",
             r"On factorise par $2$ : $2n + 2m + 2 = 2(n + m + 1)$.",
             r"$n + m + 1$ est un entier, donc la somme est un multiple de $2$ : elle est paire."],
            [r"On nomme d'abord les deux nombres impairs, puis on écrit leur somme.",
             r"On factorise par $2$ pour faire apparaître $2 \times (\text{un entier})$, puis on conclut."],
            r"Quel facteur faut-il faire apparaître pour prouver qu'un nombre est pair ?"),
     ranger(PROG + r"\n\nOn veut démontrer que les deux programmes donnent toujours le même résultat."
            r"\n\nRange les étapes de la démonstration dans l'ordre.",
            [r"On appelle $x$ le nombre choisi au départ.",
             r"Le programme A donne ${{k}}(x + {{a}}) - {{eval:k*a}}$.",
             r"On développe : ${{k}}(x + {{a}}) - {{eval:k*a}} = {{k}}x + {{eval:k*a}} - {{eval:k*a}} = {{k}}x$.",
             r"Le programme B donne aussi ${{k}}x$ : pour tout nombre $x$, les deux programmes donnent le même"
             r" résultat."],
            [r"On nomme le nombre de départ, puis on écrit le résultat du programme A en fonction de $x$.",
             r"On développe et on réduit, puis on compare avec le programme B."],
            r"Comment parler de « n'importe quel nombre de départ » ?",
            [('a', '2..9'), ('k', '2..9')])],
    [], "Étapes à ranger : deux consécutifs (somme impaire), deux impairs (somme paire), deux programmes de calcul"
    " égaux (k(x + a) − ka = kx)", 'proof', delay=60))

# Ordre affiché sous les variables des specs (ranger-attendus.ts), par variation : (variables, places)
ORDRES_D1 = {0: ({}, ['3', '0', '1', '2']), 1: ({}, ['3', '0', '1', '2']),
             2: ({'a': 3, 'k': 4}, ['3', '0', '1', '2'])}


def poser_specs_d1():
    for nom, m in MODELES:
        if nom.startswith('14-D1'):
            m['testSpecs'] = []
            for vi, (var, ordre) in sorted(ORDRES_D1.items()):
                m['testSpecs'] += specs_ranger(vi, ordre, var)


# =============================================================================================
# Vérification des erreurs prévues sur tous les tirages
# =============================================================================================

def tirages(dom):
    out = [{}]
    for k, vals in dom.items():
        out = [{**t, k: v} for t in out for v in vals]
    return out


def verifier():
    soucis = 0
    for (nom, vi), S in SIT.items():
        ts = tirages(S['dom'])
        for t in ts:
            j = S['juste'](t)
            vals = [f(t) for f in S['errs']]
            if j in vals or len(set(vals)) < len(vals):
                soucis += 1
                print('SOUCI', nom, vi, t, j, vals)
        print(f'  {nom} v{vi} : {len(ts)} tirages')
    print('soucis :', soucis)
    return soucis


# =============================================================================================
# Écriture
# =============================================================================================

def sans_barre(x):
    """`\\'` des chaînes brutes → apostrophe simple ; `\\n` littéral des chaînes brutes → saut de ligne."""
    if isinstance(x, str):
        return x.replace("\\'", "'").replace('\\n', '\n')
    if isinstance(x, list):
        return [sans_barre(y) for y in x]
    if isinstance(x, dict):
        return {k: sans_barre(v) for k, v in x.items()}
    return x


def ecrire(dossier, nom, m):
    m = sans_barre(m)
    os.makedirs(dossier, exist_ok=True)
    chemin = os.path.join(dossier, nom + '.json')
    if os.path.exists(chemin):
        ancien = json.load(open(chemin, encoding='utf-8'))
        if 'id' in ancien:
            m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


if __name__ == '__main__':
    if verifier():
        sys.exit(1)
    if '--verifier' in sys.argv:
        sys.exit(0)
    poser_specs_d1()
    for nom, m in MODELES:
        ecrire(sys.argv[1], nom, m)
    print(len(MODELES), 'modèles écrits dans', sys.argv[1])
