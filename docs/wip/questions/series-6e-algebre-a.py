"""Écrit les 10 modèles neufs de la partie « Schémas en barre » du chantier series-6e-algebre (6e,
« Trouver le nombre caché : schémas en barre et motifs ») dans scripts/questions/6e-series-algebre/
(préfixe `a-` ; la partie « Motifs » est écrite avec le préfixe `b-`).

Phase 0 validée par David le 2026-12-15 : docs/wip/series-6e-algebre-progress.md, section
« Lot des modèles : phase 0 », partie A (C1, C2, M1 à M5, P1 à P3). Tous au point 6-142, nœud
« nombre inconnu ».

Formes (comme le lot series-6e-perimetres-aires) :
- Cours : carte à retourner (C1 : `courseCard`, modèle à part, non évaluable) et vrai/faux (C2 :
  `melanger: non`, Vrai = 0, Faux = 1), marqueur `courseQuestion`.
- Méthodes : choix SIMPLE de la démarche, sans calcul (case choix mélangée, la bonne proposition
  écrite en premier, index 0) ; le piège de chaque proposition fausse est dit dans la correction.
- Problèmes : phrases à trou (une case par nombre cherché), trois erreurs prévues par case, une spec
  `correct` et une spec `incorrect` par erreur. Messages en mots, sans formule ni variable. Le schéma
  n'est pas donné : la correction le dessine (syntaxe des modèles publiés d79ea0bc, 399342ff…).
Un coup de pouce par variation, qui ne donne jamais la réponse.

Plages des problèmes (aucune erreur prévue n'égale la bonne réponse sur aucun tirage, toutes les
erreurs sont entières : vérifié par `verifier_plages()` en fin de script, sur tous les tirages) :
- P1 : pantalon p 20..80, écart d = 2h (h 3..15, d pair pour que la moitié du total soit entière),
  d < p, 2p ≠ 3d (deux erreurs de la veste égales sinon).
- P2 : n 4..6 (pour n = 3, « total ÷ (n − 1) » = « total ÷ 2 » : écarté, écart à la phase 0), livre
  l = m × n × (n − 1) (m 1..10), l ≤ 90 : total ÷ n, ÷ 2, ÷ (n − 1) entiers.
Aucune paire d'erreurs prévues d'une même case ne coïncide (vérifié aussi).
- P3 : Tom t 8..60, Zoé k = 4j de plus (j 1..5), Léa 2t ; N = 4t + k divisible par 3 ; k < t ;
  t ≠ 2k (sinon « N ÷ 3 » = la part de Zoé) ; 4t ≠ 11k et 2t ≠ 7k (sinon deux erreurs de Zoé
  coïncident).

Usage : python3 docs/wip/questions/series-6e-algebre-a.py scripts/questions/6e-series-algebre
"""
import json
import os
import sys
from fractions import Fraction as F

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-6e-perimetres-aires)
# ---------------------------------------------------------------------------------------------


def spec(desc, vi, answers, status, variables=None, message=None):
    s = {'description': desc, 'variationIndex': vi,
         'variables': {k: str(v) for k, v in (variables or {}).items()},
         'answers': answers if isinstance(answers, list) else [answers],
         'expected': {'status': status}}
    if message:
        s['expected']['expectedErrorMessage'] = message
    return s


def modele(title, variations, specs, description, cours=False, carte=False, delay=30, level=1,
           shared=None):
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': NOEUD, 'point': '6-142'}, 'title': title,
         'description': description, 'grades': ['6'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if options:
        m['options'] = options
    m.update({'shared': shared or {}, 'variations': variations, 'testSpecs': specs})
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
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps},
                   'hint': hint}, variables, conditions)


def vrai_faux(affirmation, vrai, steps, hint, variables=None, conditions=None):
    return tirage({'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
                   'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
                   'hint': hint}, variables, conditions)


def saisies(enonce, cases, steps, hint, variables=None, conditions=None):
    """Plusieurs cases à saisie : `cases` = [(attendue, erreurs)], dans l'ordre de l'énoncé."""
    return tirage({'statement': enonce, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': a, 'expectedErrors': errs} for a, errs in cases],
                   'correction': {'steps': steps}, 'hint': hint}, variables, conditions)


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


def specs_saisies(vi, variables, justes, erreurs_par_case):
    """`justes` = bonnes réponses des cases ; `erreurs_par_case` = [[(valeur, message)]] ;
    une spec `incorrect` par erreur prévue, les autres cases justes."""
    justes = [str(x) for x in justes]
    out = [spec('Réponses justes : ' + ' ; '.join(justes), vi, justes, 'correct', variables)]
    for i, erreurs in enumerate(erreurs_par_case):
        for valeur, message in erreurs:
            reponses = list(justes)
            reponses[i] = str(valeur)
            out.append(spec('Case ' + str(i + 1) + ', erreur prévue : ' + message, vi, reponses,
                            'incorrect', variables, message))
    return out


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


PRIM = r'\textcolor{{{color:primary.0}}}'


def P(x):
    """Mise en valeur dans une formule : P('35') → \\textcolor{…}{35}."""
    return PRIM + '{' + x + '}'


def parts(var, lo, hi, etiquette='?'):
    """Barre de `var` parts égales (var tiré de lo à hi) : « ? ; ? ; ?{{if:n>3| ; ?|}}… »."""
    s = ' ; '.join([etiquette] * lo)
    for k in range(lo, hi):
        s += '{{if:' + var + '>' + str(k) + '| ; ' + etiquette + '|}}'
    return s


def schema(*lignes):
    return '\n\n```schema-barres\n' + '\n'.join(lignes) + '\n```\n\n'


NOEUD = 'Algèbre > Premiers pas algébriques > nombre inconnu'


# =============================================================================================
# Lire un schéma en barres · Cours
# =============================================================================================

ajouter('a-C1-cours-carte-schema-en-barres', modele(
    'Cours : le schéma en barres',
    [carte_v("Comment représenter les quantités d'un problème par un schéma en barres ?",
             ["**Une barre par quantité.** Deux barres de **même longueur** représentent la **même"
              " quantité**.",
              "**« n fois plus »** : la barre est faite de **n parts égales** à la barre de"
              " l'autre quantité. **« de plus », « de moins »** : l'**écart** se place au bout de la"
              " barre.",
              "L'**accolade** montre le **total** ; le **« ? »** marque ce qu'on cherche.",
              "**Exemple.** Léa a $3$ fois plus de billes que Tom ; à eux deux, ils en ont $48$."
              + schema('Tom : ?', 'Léa : ? ; ? ; ?', 'total : 48 billes')
              + "Il y a $4$ parts égales : une part vaut $48 \\div 4 = 12$. Tom a $12$ billes, Léa"
              " $3 \\times 12 = 36$ billes.",
              "**Et avec un écart.** Si Léa a $6$ billes **de plus** que Tom, sa barre est celle de"
              " Tom, plus un morceau de $6$ au bout :"
              + schema('Tom : ? (3)', 'Léa : ? (3) ; 6 (1,5)')],
             "Pense à une barre pour chaque personne : que veut dire « deux barres de même"
             " longueur » ?")],
    [], 'Carte de cours : une barre par quantité ; même longueur = même quantité ; « n fois plus » ='
    ' n parts égales ; l’écart au bout de la barre ; accolade = total ; « ? » = ce qu’on'
    ' cherche ; exemple de Léa et Tom', cours=True, carte=True))

ajouter('a-C2-cours-vrai-faux-schema-en-barres', modele(
    'Cours : vrai ou faux sur le schéma en barres',
    [vrai_faux("Dans un schéma en barres, deux barres de même longueur représentent la même"
               " quantité.", True,
               ["La longueur d'une barre représente la quantité : **même longueur, même quantité**."
                + schema('Tom : ?', 'Léa : ?'),
                "C'est ce qui permet, en enlevant les écarts, de se ramener à des parts égales."],
               "Que représente la longueur d'une barre ?"),
     vrai_faux("Léa a ${{d}}$ billes de plus que Tom. Dans le schéma en barres, la barre de Tom est"
               " la plus longue.", False,
               ["Léa a **plus** de billes que Tom : c'est **sa** barre qui est la plus longue. Elle"
                " a la longueur de celle de Tom, plus l'écart de ${{d}}$ billes au bout."
                + schema('Tom : ? (3)', 'Léa : ? (3) ; {{d}} (1,5)'),
                "« De plus » se dessine en **allongeant** la barre de celle qui en a le plus."],
               "Qui a le plus de billes ? Sa barre est-elle plus courte ou plus longue ?",
               [('d', '3..15')]),
     vrai_faux("Léa a ${{n}}$ fois plus de billes que Tom. Dans le schéma en barres, la barre de Léa"
               " est faite de ${{n}}$ parts égales à la barre de Tom.", True,
               ["« ${{n}}$ fois plus » : la barre de Léa est **${{n}}$ fois** celle de Tom, donc"
                " ${{n}}$ parts égales à la barre de Tom."
                + schema('Tom : ?', 'Léa : ' + parts('n', 2, 5))],
               "« Fois plus » : combien de fois la barre de Tom faut-il pour faire celle de Léa ?",
               [('n', '2..5')])],
    specs_vf(0, True) + specs_vf(1, False, {'d': 5}) + specs_vf(2, True, {'n': 3}),
    'Vrai ou faux : même longueur = même quantité (vrai) ; « de plus » allonge la barre de celui qui'
    ' en a plus (faux) ; « n fois plus » = n parts égales (vrai)', cours=True))


# =============================================================================================
# Parts égales · Méthodes
# =============================================================================================

ajouter('a-M1-methode-combien-de-parts-egales', modele(
    'Méthode : combien de parts égales dans un schéma en barres ?',
    [choix("Léa a ${{n}}$ fois plus de timbres que Tom. À eux deux, ils ont ${{T}}$ timbres. Pour"
           " trouver le nombre de timbres de Tom, en combien de parts égales faut-il partager le"
           " total ?",
           "En ${{eval:n+1}}$ parts égales",
           ["En ${{n}}$ parts égales", "En ${{eval:n-1}}$ parts égales", "En $2$ parts égales"],
           ["Tom a **une** part, Léa en a **${{n}}$** : le total fait "
            "$" + P(r'{{n}} + 1 = {{eval:n+1}}') + "$ parts égales."
            + schema('Tom : ?', 'Léa : ' + parts('n', 4, 7), 'total : {{T}} timbres'),
            "${{n}}$ parts, c'est seulement la barre de Léa : on oublie celle de Tom."
            " ${{eval:n-1}}$ parts, c'est l'écart entre les deux barres, utile quand on connaît la"
            " différence, pas le total. $2$ parts égales, ce serait si Léa et Tom avaient autant."],
           "Dessine la barre de Tom et celle de Léa. Combien de parts égales comptes-tu en tout ?",
           [('n', '4..7'), ('t', '5..40'), ('T', 'eval:(n+1)*t')]),
     choix("Léa a ${{n}}$ fois plus de timbres que Tom, soit ${{D}}$ timbres de plus que lui. Pour"
           " trouver le nombre de timbres de Tom, en combien de parts égales faut-il partager"
           " l'écart de ${{D}}$ timbres ?",
           "En ${{eval:n-1}}$ parts égales",
           ["En ${{n}}$ parts égales", "En ${{eval:n+1}}$ parts égales", "En $1$ part"],
           ["La barre de Léa a ${{n}}$ parts, celle de Tom une seule : Léa dépasse Tom de "
            "$" + P(r'{{n}} - 1 = {{eval:n-1}}') + "$ parts égales, et ces parts font les ${{D}}$"
            " timbres de l'écart."
            + schema('Tom : ?', 'Léa : ' + parts('n', 3, 6)),
            "${{n}}$ parts, c'est toute la barre de Léa, pas seulement ce qui dépasse."
            " ${{eval:n+1}}$ parts, c'est le total des deux barres, utile quand on connaît le total."
            " Une seule part, ce serait si Léa avait deux fois plus que Tom."],
           "Dessine les deux barres : combien de parts de la barre de Léa dépassent celle de Tom ?",
           [('n', '3..6'), ('t', '5..40'), ('D', 'eval:(n-1)*t')])],
    specs_choix(0, 'n + 1 parts', ['n parts', 'n − 1 parts', '2 parts'], {'n': 5, 't': 12})
    + specs_choix(1, 'n − 1 parts', ['n parts', 'n + 1 parts', '1 part'], {'n': 4, 't': 12}),
    'Choix de la démarche : « n fois plus » avec le total → n + 1 parts égales ; avec l’écart'
    ' → n − 1 parts (valeurs tirées ; pièges : n, n − 1 ou n + 1, 2 ou 1)', delay=45))

ajouter('a-M2-methode-objets-identiques-et-un-en-plus', modele(
    'Méthode : des objets identiques et un objet en plus, par quoi commencer ?',
    [choix("${{a}}$ cahiers identiques et une règle à ${{b}}$ € coûtent ${{c}}$ € en tout. Pour"
           " trouver le prix d'un cahier, par quoi faut-il commencer ?",
           "Retirer ${{b}}$ € du total, puis partager le reste en ${{a}}$",
           ["Diviser ${{c}}$ par ${{a}}$", "Diviser ${{c}}$ par ${{eval:a+1}}$",
            "Ajouter ${{b}}$ € au total, puis partager en ${{a}}$"],
           ["La règle n'est pas un cahier : on l'**enlève d'abord**. Il reste ${{a}}$ parts égales,"
            " qu'on partage : "
            "$" + P(r'({{c}} - {{b}}) \div {{a}}') + "$."
            + schema(': ' + parts('a', 2, 6) + ' ; {{b}} = {{c}} €'),
            "Diviser ${{c}}$ par ${{a}}$ partage aussi le prix de la règle entre les cahiers."
            " Diviser par ${{eval:a+1}}$ fait comme si la règle coûtait le prix d'un cahier."
            " Ajouter ${{b}}$ € compte la règle deux fois au lieu de l'enlever."],
           "Sur le schéma, la règle est-elle une part égale aux autres ?",
           [('a', '2..6'), ('x', '3..20'), ('b', '2..9'), ('c', 'eval:a*x+b')], ['b!=x'])],
    specs_choix(0, 'retirer b puis ÷ a', ['c ÷ a', 'c ÷ (a + 1)', 'ajouter b puis ÷ a'],
                {'a': 4, 'x': 7, 'b': 3}),
    'Choix de la démarche : a objets identiques et un objet à b € pour c € → retirer b, puis'
    ' partager en a (valeurs tirées ; pièges : c ÷ a, c ÷ (a + 1), ajouter b)', delay=45))


# =============================================================================================
# Somme et écarts · Méthodes
# =============================================================================================

M3_ETAPES_PIEGES = ("Diviser ${{T}}$ par $2$ fait comme si les deux quantités étaient égales :"
                    " l'écart est partagé à tort. Ajouter l'écart donne deux fois la plus grande"
                    " quantité, pas la plus petite. Retirer l'écart sans partager donne **deux**"
                    " parts égales, pas une.")

ajouter('a-M3-methode-somme-et-ecart', modele(
    'Méthode : une somme et un écart, par quoi commencer ?',
    [choix("Hugo et Nina ont ${{T}}$ cartes à eux deux. Nina en a ${{d}}$ de plus que Hugo. Pour"
           " trouver le nombre de cartes de Hugo, par quoi faut-il commencer ?",
           "Retirer ${{d}}$ du total, puis partager en deux",
           ["Diviser ${{T}}$ par $2$", "Ajouter ${{d}}$ au total, puis partager en deux",
            "Retirer ${{d}}$ du total, et s'arrêter là"],
           ["Sans l'écart de ${{d}}$, il reste **deux barres égales** : "
            "$" + P(r'({{T}} - {{d}}) \div 2') + "$ cartes pour Hugo."
            + schema('Hugo : ? (3)', 'Nina : ? (3) ; {{d}} (1,5)', 'total : {{T}} cartes'),
            M3_ETAPES_PIEGES],
           "Sur le schéma, que reste-t-il si tu enlèves le morceau qui dépasse ?",
           [('h', '10..60'), ('d', '3..25'), ('T', 'eval:2*h+d')]),
     choix("Hugo et Nina ont ${{T}}$ cartes à eux deux. Nina en a ${{d}}$ de moins que Hugo. Pour"
           " trouver le nombre de cartes de Nina, par quoi faut-il commencer ?",
           "Retirer ${{d}}$ du total, puis partager en deux",
           ["Diviser ${{T}}$ par $2$", "Ajouter ${{d}}$ au total, puis partager en deux",
            "Retirer ${{d}}$ du total, et s'arrêter là"],
           ["Hugo a ${{d}}$ cartes de plus que Nina. Sans cet écart, il reste **deux barres"
            " égales** : $" + P(r'({{T}} - {{d}}) \div 2') + "$ cartes pour Nina."
            + schema('Hugo : ? (3) ; {{d}} (1,5)', 'Nina : ? (3)', 'total : {{T}} cartes'),
            M3_ETAPES_PIEGES],
           "Qui a le plus de cartes ? Sur le schéma, que reste-t-il si tu enlèves le morceau qui"
           " dépasse ?",
           [('h', '10..60'), ('d', '3..25'), ('T', 'eval:2*h+d')])],
    specs_choix(0, 'retirer l’écart puis ÷ 2', ['T ÷ 2', 'ajouter l’écart', 'retirer seulement'],
                {'h': 30, 'd': 8})
    + specs_choix(1, 'retirer l’écart puis ÷ 2', ['T ÷ 2', 'ajouter l’écart', 'retirer seulement'],
                  {'h': 30, 'd': 8}),
    'Choix de la démarche : somme et écart de deux quantités → retirer l’écart, puis partager'
    ' en deux (« de plus » et « de moins » ; pièges : T ÷ 2, ajouter l’écart, retirer'
    ' seulement)', delay=45))

ajouter('a-M4-methode-trois-primes', modele(
    'Méthode : trois primes et leurs écarts, par quoi commencer ?',
    [choix("Une prime de ${{T}}$ € est partagée entre les trois premiers d'une course. La prime"
           " d'or vaut ${{u}}$ € de plus que la prime d'argent, et la prime de bronze ${{v}}$ € de"
           " moins que la prime d'argent. Pour trouver la prime d'argent, que faut-il faire ?",
           "Calculer ${{T}} - {{u}} + {{v}}$, puis diviser par $3$",
           ["Diviser ${{T}}$ par $3$", "Calculer ${{T}} - {{u}} - {{v}}$, puis diviser par $3$",
            "Calculer ${{T}} + {{u}} - {{v}}$, puis diviser par $3$"],
           ["On se ramène à **trois barres égales** à celle de l'argent : on **enlève** les ${{u}}$ €"
            " de trop de l'or, et on **ajoute** les ${{v}}$ € qui manquent au bronze, puis on"
            " partage : $" + P(r'({{T}} - {{u}} + {{v}}) \div 3') + "$."
            + schema('Or : ? (4) ; {{u}} (2)', 'Argent : ? (4)', 'Bronze : ? (2,5) ; -{{v}} (1,5)',
                     'total : {{T}} €'),
            "Diviser ${{T}}$ par $3$ fait comme si les trois primes étaient égales. Retirer"
            " ${{v}}$ € alors qu'ils **manquent** au bronze creuse encore l'écart. Ajouter ${{u}}$ €"
            " et retirer ${{v}}$ €, c'est faire l'inverse de ce qu'il faut pour égaliser les"
            " barres."],
           "Sur le schéma, que faut-il enlever ou ajouter pour que les trois barres aient la même"
           " longueur que celle de l'argent ?",
           [('a', '40..150'), ('u', '5..40'), ('v', '5..40'), ('T', 'eval:3*a+u-v')],
           ['u!=v', 'a-v>=10'])],
    specs_choix(0, 'T − u + v puis ÷ 3', ['T ÷ 3', 'T − u − v', 'T + u − v'],
                {'a': 100, 'u': 30, 'v': 20}),
    'Choix de la démarche : trois primes, or = argent + u, bronze = argent − v → (T − u + v) ÷ 3'
    ' (exemple du BO, valeurs tirées ; pièges : T ÷ 3, T − u − v, T + u − v)', delay=45))


# =============================================================================================
# Problèmes à deux nombres inconnus · Méthodes
# =============================================================================================

ajouter('a-M5-methode-deux-nombres-inconnus', modele(
    'Méthode : deux nombres inconnus, par quoi commencer ?',
    [choix("$3$ stylos et $1$ cahier coûtent ${{A}}$ €. $1$ stylo et $1$ cahier coûtent ${{B}}$ €."
           " Pour trouver le prix d'un stylo, par quoi faut-il commencer ?",
           "Comparer les deux achats : ${{A}} - {{B}}$ est le prix de $2$ stylos",
           ["Diviser ${{A}}$ par $4$, le nombre d'objets du premier achat",
            "Ajouter les deux totaux, ${{A}}$ et ${{B}}$",
            "Diviser chaque total par $2$"],
           ["Les deux achats ont le **même cahier** : ce qui les sépare, ce sont **$2$ stylos de"
            " plus**. Leur prix est la différence des deux totaux, "
            "$" + P(r'{{A}} - {{B}}') + "$ €."
            + schema('Achat 1 : S ; S ; S ; C (1,5) = {{A}} €', 'Achat 2 : S ; C (1,5) = {{B}} €'),
            "Diviser par $4$ fait comme si le cahier coûtait le prix d'un stylo. Ajouter les deux"
            " totaux mélange les achats sans rien faire disparaître. Diviser chaque total par $2$"
            " suppose que stylo et cahier coûtent pareil."],
           "Place les deux achats l'un sous l'autre : qu'ont-ils en commun, et qu'est-ce qui"
           " les sépare ?",
           [('x', '1..9'), ('y', '2..15'), ('A', 'eval:3*x+y'), ('B', 'eval:x+y')], ['x<y']),
     choix("Léo a ${{n}}$ billets, des billets de $5$ € et des billets de $10$ €, pour ${{S}}$ € en"
           " tout. Pour trouver combien il a de billets de $10$ €, par quoi faut-il commencer ?",
           "Supposer que tous les billets sont des billets de $5$ €, puis comparer avec ${{S}}$ €",
           ["Diviser ${{S}}$ par ${{n}}$, le nombre de billets",
            "Ajouter ${{S}}$ et ${{n}}$",
            "Diviser ${{S}}$ par $2$ : moitié en billets de $5$ €, moitié en billets de $10$ €"],
           ["**Si tous étaient des billets de $5$ €**, Léo aurait ${{n}} \\times 5 = {{eval:5*n}}$ €."
            " Il en a ${{S}}$ : l'écart, $" + P(r'{{S}} - {{eval:5*n}} = {{eval:S-5*n}}') + "$ €,"
            " vient des billets de $10$ €, qui valent chacun $5$ € de plus.",
            "Diviser ${{S}}$ par ${{n}}$ fait comme si tous les billets valaient autant. Ajouter"
            " des euros et un nombre de billets n'a pas de sens. Rien ne dit qu'il y a autant de"
            " billets de chaque sorte : diviser par $2$ l'invente."],
           "Et si tous les billets étaient des billets de $5$ € ? Combien aurait-il ?",
           [('n', '6..15'), ('k', '1..14'), ('S', 'eval:5*n+5*k')], ['k<n'])],
    specs_choix(0, 'comparer les deux achats', ['A ÷ 4', 'ajouter les totaux', 'chaque total ÷ 2'],
                {'x': 4, 'y': 7})
    + specs_choix(1, 'tous des billets de 5 €', ['S ÷ n', 'S + n', 'S ÷ 2'], {'n': 10, 'k': 4}),
    'Choix de la démarche : deux nombres inconnus → comparer les deux achats, ou supposer que tous'
    ' les billets valent 5 € (valeurs tirées ; pièges : diviser par le nombre d’objets, ajouter'
    ' les totaux, diviser par 2)', delay=45))


# =============================================================================================
# Problèmes à deux nombres inconnus · Problèmes
# =============================================================================================

P1_MOITIE = ("Tu as partagé le total en deux parts égales, mais la veste coûte plus cher que le"
             " pantalon : retire d'abord l'écart du total.")
P1_AJOUT = ("Tu as ajouté l'écart au lieu de le retirer : ce calcul donne le prix de la veste, pas"
            " celui du pantalon.")
P1_DEUX = ("Tu as bien retiré l'écart du total, mais il reste le prix de deux pantalons : partage"
           " encore en deux.")
P1_V_MOITIE = ("Tu as partagé le total en deux avant de t'occuper de l'écart : retire d'abord"
               " l'écart, partage en deux, puis ajoute l'écart pour la veste.")
P1_V_PANTALON = "Tu as trouvé le prix du pantalon : la veste coûte l'écart de plus."
P1_V_DEUX = ("Tu as retiré l'écart du total, mais il reste deux parts égales : partage en deux,"
             " puis ajoute l'écart pour la veste.")

ajouter('a-P1-probleme-veste-et-pantalon', modele(
    'Problème : la veste et le pantalon',
    [saisies("Une veste et un pantalon coûtent ${{T}}$ € ensemble. La veste coûte ${{d}}$ € de plus"
             " que le pantalon.\n\nLe pantalon coûte $?$ €.\n\nLa veste coûte $?$ €.",
             [('{{p}}', [E('{{eval:T/2}}', P1_MOITIE, 'Total ÷ 2'),
                         E('{{eval:(T+d)/2}}', P1_AJOUT, 'Écart ajouté'),
                         E('{{eval:T-d}}', P1_DEUX, 'Pas partagé en deux')]),
              ('{{eval:p+d}}', [E('{{eval:T/2+d}}', P1_V_MOITIE, 'Total ÷ 2 puis + écart'),
                                E('{{eval:(T-d)/2}}', P1_V_PANTALON, 'Prix du pantalon'),
                                E('{{eval:T-d}}', P1_V_DEUX, 'Pas partagé en deux')])],
             ["**Le schéma.** Une barre pour le pantalon ; celle de la veste est aussi longue, plus"
              " l'écart de ${{d}}$ € au bout."
              + schema('Pantalon : ? (3)', 'Veste : ? (3) ; {{d}} (1,5)', 'total : {{T}} €'),
              "**Deux parts égales.** On enlève l'écart du total : ${{T}} - {{d}} = {{eval:T-d}}$."
              " Il reste deux barres égales.",
              "**Le pantalon.** ${{eval:T-d}} \\div 2 = " + P('{{p}}') + "$ €.",
              "**La veste.** ${{p}} + {{d}} = " + P('{{eval:p+d}}') + "$ €."],
             "Dessine une barre pour chaque vêtement. Que reste-t-il si tu enlèves du total le"
             " morceau qui dépasse ?",
             [('p', '20..80'), ('h', '3..15'), ('d', 'eval:2*h'), ('T', 'eval:2*p+d')],
             ['d<p', '2*p!=3*d'])],
    specs_saisies(0, {'p': 45, 'h': 6}, [45, 57],
                  [[(51, P1_MOITIE), (57, P1_AJOUT), (90, P1_DEUX)],
                   [(63, P1_V_MOITIE), (45, P1_V_PANTALON), (90, P1_V_DEUX)]]),
    'Problème sans schéma donné : un ensemble à T €, la veste coûte d € de plus que le pantalon,'
    ' trouver les deux prix (valeurs tirées ; erreurs prévues : T ÷ 2, écart ajouté, pas partagé en'
    ' deux)', delay=120))

P2_N = ("Tu as oublié une part : l'album compte autant de parts que le nombre de fois, et le livre"
        " une part de plus. Partage le total entre toutes ces parts.")
P2_MOITIE = ("Tu as partagé le total en deux parts égales, mais l'album coûte plusieurs fois plus"
             " cher que le livre : les deux prix ne sont pas égaux.")
P2_ECART = ("Tu as partagé comme pour un écart : ici, on connaît le total, et il contient la part du"
            " livre et toutes celles de l'album.")
P2_TOTAL = ("Tu as donné le prix des deux objets ensemble : l'album seul coûte moins que le"
            " total.")
P2_LIVRE = "Tu as donné le prix du livre, une seule part : l'album en compte plusieurs."

ajouter('a-P2-probleme-album-et-livre', modele(
    "Problème : l'album et le livre",
    [saisies("Un album et un livre coûtent ${{T}}$ € ensemble. L'album coûte ${{n}}$ fois plus cher"
             " que le livre.\n\nLe livre coûte $?$ €.\n\nL'album coûte $?$ €.",
             [('{{l}}', [E('{{eval:T/n}}', P2_N, 'Total ÷ n'),
                         E('{{eval:T/2}}', P2_MOITIE, 'Total ÷ 2'),
                         E('{{eval:T/(n-1)}}', P2_ECART, 'Total ÷ (n − 1)')]),
              ('{{eval:n*l}}', [E('{{eval:T/2}}', P2_MOITIE, 'Total ÷ 2'),
                                E('{{T}}', P2_TOTAL, 'Le total'),
                                E('{{l}}', P2_LIVRE, 'Prix du livre')])],
             ["**Le schéma.** Une part pour le livre ; ${{n}}$ parts égales pour l'album."
              + schema('Livre : ?', 'Album : ' + parts('n', 3, 6), 'total : {{T}} €'),
              "**Les parts.** $1 + {{n}} = {{eval:n+1}}$ parts égales en tout.",
              "**Le livre.** ${{T}} \\div {{eval:n+1}} = " + P('{{l}}') + "$ €.",
              "**L'album.** ${{n}} \\times {{l}} = " + P('{{eval:n*l}}') + "$ €."],
             "Dessine la barre du livre, puis celle de l'album avec la barre du livre. Combien de"
             " parts égales comptes-tu en tout ?",
             [('n', '4..6'), ('m', '1..10'), ('l', 'eval:m*n*(n-1)'), ('T', 'eval:(n+1)*l')],
             ['l<=90'])],
    specs_saisies(0, {'n': 4, 'm': 2}, [24, 96],
                  [[(30, P2_N), (60, P2_MOITIE), (40, P2_ECART)],
                   [(60, P2_MOITIE), (120, P2_TOTAL), (24, P2_LIVRE)]]),
    'Problème sans schéma donné : deux objets à T € ensemble, l’un n fois plus cher (n de 4 à'
    ' 6), trouver les deux prix (valeurs tirées ; erreurs prévues : T ÷ n, T ÷ 2, T ÷ (n − 1) ;'
    ' total, prix du livre)', delay=120))

P3_TROIS = ("Tu as partagé les billes en trois parts égales, mais Léa en a deux fois plus que Tom"
            " et Zoé quelques-unes de plus : les trois parts ne sont pas égales.")
P3_OUBLI = ("Tu as oublié les billes que Zoé a de plus : retire-les du total avant de partager en"
            " quatre parts égales.")
P3_AJOUT = ("Tu as ajouté au total les billes que Zoé a de plus : il faut les retirer, pour qu'il"
            " ne reste que des parts égales.")

ajouter('a-P3-probleme-partage-de-billes-en-trois', modele(
    'Problème : un partage de billes en trois',
    [saisies("Tom, Léa et Zoé se partagent ${{N}}$ billes. Léa en a $2$ fois plus que Tom, et Zoé"
             " en a ${{k}}$ de plus que Tom.\n\nTom a $?$ billes.\n\nLéa a $?$ billes.\n\nZoé a $?$"
             " billes.",
             [('{{t}}', [E('{{eval:N/3}}', P3_TROIS, 'Total ÷ 3'),
                         E('{{eval:N/4}}', P3_OUBLI, 'Écart oublié'),
                         E('{{eval:(N+k)/4}}', P3_AJOUT, 'Écart ajouté')]),
              ('{{eval:2*t}}', [E('{{eval:N/3}}', P3_TROIS, 'Total ÷ 3'),
                                E('{{eval:N/2}}', P3_OUBLI, 'Écart oublié'),
                                E('{{eval:(N+k)/2}}', P3_AJOUT, 'Écart ajouté')]),
              ('{{eval:t+k}}', [E('{{eval:N/3}}', P3_TROIS, 'Total ÷ 3'),
                                E('{{eval:N/4+k}}', P3_OUBLI, 'Écart oublié'),
                                E('{{eval:(N+k)/4+k}}', P3_AJOUT, 'Écart ajouté')])],
             ["**Le schéma.** Une part pour Tom ; deux parts pour Léa ; une part et ${{k}}$ billes"
              " pour Zoé."
              + schema('Tom : ? (3)', 'Léa : ? (3) ; ? (3)', 'Zoé : ? (3) ; {{k}} (1,5)',
                       'total : {{N}} billes'),
              "**Quatre parts égales.** On enlève les ${{k}}$ billes de Zoé : ${{N}} - {{k}} ="
              " {{eval:N-k}}$. Il reste $4$ parts égales.",
              "**Tom.** ${{eval:N-k}} \\div 4 = " + P('{{t}}') + "$ billes.",
              "**Léa et Zoé.** $2 \\times {{t}} = " + P('{{eval:2*t}}') + "$ billes et ${{t}} + {{k}}"
              " = " + P('{{eval:t+k}}') + "$ billes."],
             "Dessine la barre de Tom, puis celles de Léa et de Zoé à partir d'elle. Que faut-il"
             " enlever du total pour n'avoir que des parts égales ?",
             [('t', '8..60'), ('j', '1..5'), ('k', 'eval:4*j'), ('N', 'eval:4*t+k')],
             ['k<t', 't!=2*k', '4*t!=11*k', '2*t!=7*k', 'mod((t+k),3)=0'])],
    specs_saisies(0, {'t': 25, 'j': 2}, [25, 50, 33],
                  [[(36, P3_TROIS), (27, P3_OUBLI), (29, P3_AJOUT)],
                   [(36, P3_TROIS), (54, P3_OUBLI), (58, P3_AJOUT)],
                   [(36, P3_TROIS), (35, P3_OUBLI), (37, P3_AJOUT)]]),
    'Problème sans schéma donné : N billes partagées en trois, Léa 2 fois plus que Tom, Zoé k de'
    ' plus que Tom (valeurs tirées ; erreurs prévues : N ÷ 3, écart oublié, écart ajouté)',
    delay=120, level=2))


# ---------------------------------------------------------------------------------------------
# Vérification des plages : sur tous les tirages, aucune erreur prévue n'égale la bonne réponse ;
# les erreurs sont entières ; les réponses entières et < 10 000 ; les choix tous différents.
# ---------------------------------------------------------------------------------------------


def controle(nom, justes, erreurs):
    for i, (juste, errs) in enumerate(zip(justes, erreurs)):
        assert F(juste).denominator == 1 and 0 < juste < 10000, (nom, 'réponse', justes)
        for err in errs:
            assert F(err).denominator == 1, (nom, 'erreur non entière', i, justes, errs)
            assert err != juste, (nom, 'erreur = réponse', i, justes, errs)
        assert len(set(errs)) == len(errs), (nom, 'deux erreurs prévues égales', i, justes, errs)


def verifier_plages():
    compte = {}
    # P1
    for p in range(20, 81):
        for h in range(3, 16):
            d = 2 * h
            if not (d < p and 2 * p != 3 * d):
                continue
            T = 2 * p + d
            controle('P1', [p, p + d],
                     [[F(T, 2), F(T + d, 2), T - d], [F(T, 2) + d, F(T - d, 2), T - d]])
            compte['P1'] = compte.get('P1', 0) + 1
    # P2
    for n in range(4, 7):
        for m in range(1, 11):
            l = m * n * (n - 1)
            if l > 90:
                continue
            T = (n + 1) * l
            controle('P2', [l, n * l], [[F(T, n), F(T, 2), F(T, n - 1)], [F(T, 2), T, l]])
            compte['P2'] = compte.get('P2', 0) + 1
    # P3
    for t in range(8, 61):
        for j in range(1, 6):
            k = 4 * j
            if not (k < t and t != 2 * k and 4 * t != 11 * k and 2 * t != 7 * k
                    and (t + k) % 3 == 0):
                continue
            N = 4 * t + k
            controle('P3', [t, 2 * t, t + k],
                     [[F(N, 3), F(N, 4), F(N + k, 4)], [F(N, 3), F(N, 2), F(N + k, 2)],
                      [F(N, 3), F(N, 4) + k, F(N + k, 4) + k]])
            compte['P3'] = compte.get('P3', 0) + 1
    # Méthodes : les propositions affichées sont deux à deux différentes
    for n in range(4, 8):
        assert len({n + 1, n, n - 1, 2}) == 4, ('M1 v1', n)
    for n in range(3, 7):
        assert len({n - 1, n, n + 1, 1}) == 4, ('M1 v2', n)
    for a in range(40, 151):
        for u in range(5, 41):
            for v in range(5, 41):
                if u == v or a - v < 10:
                    continue
                T = 3 * a + u - v
                assert len({T - u + v, T - u - v, T + u - v}) == 3, ('M4', a, u, v)
    return compte


def verifier_texte(x, chemin=''):
    """Ni `\\'` (barre oblique visible), ni « \\n » littéral (chaîne brute), ni variable `e`."""
    if isinstance(x, str):
        assert "\\'" not in x, ('barre oblique devant une apostrophe', chemin)
        assert '\\n\\n' not in x, ('saut de ligne littéral', chemin)
    elif isinstance(x, list):
        for i, y in enumerate(x):
            verifier_texte(y, chemin + '[' + str(i) + ']')
    elif isinstance(x, dict):
        for k, y in x.items():
            if k == 'variables' and isinstance(y, list):
                assert all(v['name'] != 'e' for v in y), ('variable e', chemin)
            verifier_texte(y, chemin + '.' + k)


def ecrire(nom, m):
    verifier_texte(m, nom)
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


COMPTE = verifier_plages()
print('Tirages des problèmes vérifiés (aucune erreur prévue = bonne réponse) :', COMPTE)
for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
