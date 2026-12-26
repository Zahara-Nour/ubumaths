"""Écrit les 26 modèles neufs du chantier series-4e-probabilites (4e, « Calculer ses chances : les
probabilités ») dans scripts/questions/4e-series-probabilites/.

Phase 0 validée par David le 2026-12-23 : docs/archive/wip/series-4e-probabilites-progress.md, section
« Lot des modèles : phase 0 ».

Formes (comme le lot series-4e-pourcentages) :
- Cours : cartes à retourner (`courseCard`, modèles à part, non évaluables) et vrai/faux. Intention `course`.
- Méthodes : choix SIMPLE, sans calcul (bonne proposition écrite en premier, options mélangées), ou étapes à
  ranger. Intention `method`.
- Algorithmes : programmes Scratch affichés, à compléter (choix), à lire (case) ou à ranger. Intention `algorithm`.
- Cases à écrire (P1, P2, A2 v1, ALG2) : trois erreurs prévues, contrôlées sur TOUS les tirages par `verifier()`
  (ni la bonne réponse, ni deux erreurs égales).
Un coup de pouce par variation, qui ne donne jamais la réponse. Variables sans `e` ni `i`.

Usage : python3 docs/wip/questions/series-4e-probabilites.py scripts/questions/4e-series-probabilites [--sans-ordre]
        python3 docs/wip/questions/series-4e-probabilites.py --verifier
"""
import json
import os
import sys
from fractions import Fraction as Fr

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_EV = 'Probabilités > Expériences aléatoires > événements'
N_PS = 'Probabilités > Expériences aléatoires > probabilité simple'
N_EA = 'Probabilités > Expériences aléatoires'
N_FR = 'Probabilités > Expériences aléatoires > fréquences'
N_VI = 'Algorithmique > Variables et instructions'
COUL = r'\textcolor{{{color:primary}}}'


# =============================================================================================
# Briques
# =============================================================================================

def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if message:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers], 'expected': expected}


def modele(title, noeud, point, variations, specs, description, intent=None, carte=False, delay=20):
    options = {}
    if intent:
        options['intent'] = intent
    if carte:
        options['courseCard'] = True
    return {'rangement': {'noeud': noeud, 'point': point}, 'title': title, 'description': description,
            'grades': ['4'], 'level': 1, 'delay': delay, 'status': 'draft', 'options': options, 'shared': {},
            'variations': variations, 'testSpecs': specs}


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def variation(enonce, blanks, steps, hint, variables=None, conditions=None):
    v = {'statement': enonce, 'variables': [{'name': n, 'expression': x} for n, x in variables or []],
         'conditions': conditions or []}
    if blanks:
        v['blanks'] = blanks
    v['correction'] = {'steps': steps}
    v['hint'] = hint
    return v


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Choix simple, mélangé : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + x + '\n' for x in [bonne] + autres) + '```'
    return variation(enonce + bloc, [{'expectedAnswer': '0'}], steps, hint, variables, conditions)


def vrai_faux(affirmation, vrai, steps, hint, variables=None):
    return variation(affirmation + VRAI_FAUX, [{'expectedAnswer': '0' if vrai else '1'}],
                     ['{{solution:html}}. ' + steps[0]] + steps[1:], hint, variables)


def ranger(enonce, etapes, steps, hint, variables=None):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + x + '\n' for x in etapes) + '```'
    return variation(enonce + bloc, None, steps, hint, variables)


def specs_choix(vi, juste, erreurs, variables=None, bonne='0'):
    out = [spec(juste, vi, bonne, 'correct', variables)]
    autres = [str(k) for k in range(len(erreurs) + 1) if str(k) != bonne]
    return out + [spec('Erreur : ' + x, vi, k, 'incorrect', variables) for k, x in zip(autres, erreurs)]


def specs_vf(valeurs, variables=None):
    out = []
    for vi, vrai in enumerate(valeurs):
        bonne, fausse = ('0', '1') if vrai else ('1', '0')
        t = (variables or {}).get(vi)
        out += [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', t),
                spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', t)]
    return out


def specs_ranger(vi, juste, variables=None):
    """`juste` = places dans l'ordre affiché (relevé par ranger-attendus.ts)."""
    faux_un = list(juste)
    faux_un[1], faux_un[2] = faux_un[2], faux_un[1]
    out = [spec("Étapes dans l'ordre", vi, juste, 'correct', variables),
           spec('Erreur : deuxième et troisième étapes échangées', vi, faux_un, 'incorrect', variables)]
    affiche = [str(k) for k in range(len(juste))]
    if affiche not in (juste, faux_un):
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect', variables))
    return out


def si(v, xs):
    """Texte choisi par la variable `v` (0, 1, 2…)."""
    r = xs[-1]
    for k in reversed(range(len(xs) - 1)):
        r = '{{if:%s==%d|%s|%s}}' % (v, k, xs[k], r)
    return r


def ens(xs):
    """Ensemble affiché dans une formule."""
    return r'\{' + ' ; '.join(map(str, xs)) + r'\}'


def ens_r(xs):
    """Ensemble attendu ou tapé (espaces : jamais `}}` collé à une fin de `{{if}}`)."""
    return r'\{ ' + ';'.join(map(str, sorted(xs))) + r' \}'


def liste(xs):
    xs = [f'${x}$' for x in xs]
    return ', '.join(xs[:-1]) + ' et ' + xs[-1]


def tape(x):
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    return ('%.4f' % float(x)).rstrip('0').rstrip('.').replace('.', '{,}')


def scratch(lignes):
    return '\n\n```scratch\n' + '\n'.join(lignes) + '\n```'


def barres(titre, valeurs, axes='Couleur ; Fréquence (%)'):
    lignes = ['```barres', 'titre: ' + titre, 'axes: ' + axes, 'axe: 0 à 50, de 5 en 5', 'taille: petite']
    lignes += [f'{c} = {v} %' for c, v in zip(COULEURS, valeurs)] + ['```']
    return '\n'.join(lignes)


COULEURS = ['Rouge', 'Bleu', 'Vert', 'Jaune']
MODELES = []
NUM = []  # (nom, vi, tirages, juste(t), [erreurs(t)])


def ajouter(nom, m):
    MODELES.append((nom, m))


def resoudre(msg, t):
    for k, v in t.items():
        msg = msg.replace('{{' + k + '}}', str(v))
    assert '{{' not in msg, msg
    return msg


def case_num(nom, vi, tirs, spec_t, attendu, juste, errs, accept_decimal=False, ecrit=tape, derive=()):
    """Case et ses specs. errs = [(label, gabarit, message, valeur(t))]."""
    NUM.append((nom, vi, tirs, juste, [x[3] for x in errs]))
    assert spec_t in tirs, (nom, vi, spec_t)
    b = {'expectedAnswer': attendu,
         'expectedErrors': [{'label': l, 'answer': a, 'message': m} for l, a, m, _ in errs]}
    if accept_decimal:
        b['acceptDecimal'] = True
    libres = {k: v for k, v in spec_t.items() if k not in derive}
    specs = [spec('Juste : ' + ecrit(juste(spec_t)), vi, ecrit(juste(spec_t)), 'correct', libres)]
    specs += [spec('Erreur prévue : ' + l[0].lower() + l[1:], vi, ecrit(f(spec_t)), 'incorrect', libres,
                   resoudre(m, spec_t)) for l, _, m, f in errs]
    return b, specs


# =============================================================================================
# Partie 1 : décrire le hasard
# =============================================================================================

ajouter('01-C1-carte-univers-evenements', modele(
    "Cours : l'univers et les évènements", N_EV, '4-046',
    [carte_v("Qu'est-ce que l'**univers** d'une expérience aléatoire ? Qu'est-ce qu'un **évènement** ?",
             ["Une **issue** est un résultat possible. L'**univers** est l'ensemble de toutes les issues, écrit entre"
              r" accolades : pour un dé à six faces, $\{1 ; 2 ; 3 ; 4 ; 5 ; 6\}$.",
              "Un **évènement** est un ensemble d'issues : « obtenir un nombre pair », c'est"
              r" $\{2 ; 4 ; 6\}$.",
              "Un évènement est **réalisé** quand l'issue obtenue est dedans : si on obtient $4$,"
              r" $\{2 ; 4 ; 6\}$ est réalisé ; si on obtient $5$, il ne l'est pas."],
             "Pense aux résultats possibles d'un dé.")],
    [], "Carte de cours : issue, univers, évènement écrit entre accolades, évènement réalisé ; exemple du dé",
    'course', carte=True, delay=30))

ajouter('02-C2-vrai-faux-univers-evenements', modele(
    "Cours : vrai ou faux sur l'univers et les évènements", N_EV, '4-046',
    [vrai_faux("Un évènement est un ensemble d'issues.", True,
               ["Par exemple, avec un dé, « obtenir un nombre pair » est l'ensemble"
                r" $\{2 ; 4 ; 6\}$."],
               "Comment écrit-on « obtenir un nombre pair » avec un dé ?"),
     vrai_faux("On lance un dé à six faces et on note le nombre obtenu.\n\n"
               r"L'univers de cette expérience est $\{6\}$.", False,
               ["L'univers contient **toutes** les issues :"
                r" $\{1 ; 2 ; 3 ; 4 ; 5 ; 6\}$.",
                r"$\{6\}$ est seulement l'évènement « obtenir $6$ »."],
               "L'univers contient tous les résultats possibles."),
     vrai_faux("On lance un dé à six faces et on obtient ${{r}}$.\n\n"
               r"L'évènement $\{4 ; 5 ; 6\}$ est réalisé.", True,
               [r"${{r}}$ est dans l'ensemble $\{4 ; 5 ; 6\}$ : l'évènement est réalisé.",
                "Il suffit que l'issue obtenue soit dedans : on n'obtient jamais les trois nombres à la fois."],
               "Quand dit-on qu'un évènement est réalisé ?", [('r', '4..6')]),
     vrai_faux(r"On lance un dé à six faces. $\{ {{r}} \}$ n'est pas un évènement, car il n'a qu'une issue.", False,
               [r"$\{ {{r}} \}$ est l'évènement « obtenir ${{r}}$ ». Un évènement peut n'avoir qu'une seule issue."],
               "Combien d'issues un évènement doit-il avoir ?", [('r', '1..6')])],
    specs_vf([True, False, True, False], {2: {'r': 5}, 3: {'r': 3}}),
    "Vrai ou faux : un évènement est un ensemble d'issues, univers d'un dé, évènement réalisé, évènement à une seule"
    " issue", 'course'))

ajouter('03-A1-choisir-l-univers', modele(
    "Choisir l'univers d'une expérience", N_EV, '4-046',
    [choix("Une urne contient ${{a}}$ boules rouges et ${{b}}$ boules vertes. On tire une boule au hasard et on note sa"
           " **couleur**.\n\nL'univers de cette expérience est…",
           r"$\{\text{rouge} ; \text{verte}\}$",
           [r"$\{ {{a}} ; {{b}} \}$", r"$\{\text{rouge}\}$", r"$\{\text{rouge et verte}\}$"],
           [r"On note une couleur. Les issues sont « rouge » et « verte » : l'univers est $" + COUL
            + r"{\{\text{rouge} ; \text{verte}\}}$.",
            r"${{a}}$ et ${{b}}$ sont des nombres de boules, pas des issues. Une boule tirée n'est pas rouge et verte à"
            " la fois."],
           "Que peut-on écrire après avoir regardé la boule ?", [('a', '3..6'), ('b', '2..5')], ['a!=b']),
     choix("On lance deux pièces et on note le **nombre de Pile** obtenus.\n\nL'univers de cette expérience est…",
           r"$\{0 ; 1 ; 2\}$",
           [r"$\{1 ; 2\}$", r"$\{\text{Pile} ; \text{Face}\}$", r"$\{2\}$"],
           ["On peut obtenir aucun Pile, un seul ou deux : l'univers est $" + COUL + r"{\{0 ; 1 ; 2\}}$.",
            r"$\{1 ; 2\}$ oublie le cas où les deux pièces donnent Face. On note un nombre, pas « Pile » ou « Face »."],
           "Imagine que les deux pièces tombent sur Face : que note-t-on ?"),
     choix("On lance deux dés à six faces et on note la **somme** des deux nombres.\n\nL'univers de cette expérience"
           " est l'ensemble des nombres entiers…",
           "de $2$ à $12$", ["de $1$ à $12$", "de $1$ à $6$", "de $0$ à $12$"],
           ["La plus petite somme est $1 + 1 = 2$, la plus grande est $6 + 6 = 12$ : les issues sont les entiers de $"
            + COUL + r"{2}$ à $" + COUL + "{12}$.",
            "Une somme de deux dés ne vaut jamais $0$ ni $1$, et elle peut dépasser $6$."],
           "Quelle est la plus petite somme possible ?")],
    specs_choix(0, '{rouge ; verte}', ['les nombres de boules', 'rouge seul', 'rouge et verte à la fois'],
                {'a': 3, 'b': 2})
    + specs_choix(1, '{0 ; 1 ; 2}', ['aucun Pile oublié', 'Pile ou Face', 'deux Pile seulement'])
    + specs_choix(2, 'de 2 à 12', ['de 1 à 12', 'un seul dé', 'de 0 à 12']),
    "Choisir l'univers selon ce qu'on note : une couleur, un nombre de Pile, la somme de deux dés"))

ajouter('04-C3-carte-contraire-reunion-intersection', modele(
    'Cours : contraire, réunion, intersection', N_EV, '4-047',
    [carte_v(r"Que contiennent $\overline{A}$, $A \cap B$ et $A \cup B$ ?",
             [r"$\overline{A}$ (« non $A$ »), le **contraire** de $A$ : les issues qui ne sont **pas** dans $A$.",
              r"$A \cap B$ (« $A$ **et** $B$ »), l'**intersection** : les issues qui sont dans les deux.",
              r"$A \cup B$ (« $A$ **ou** $B$ »), la **réunion** : les issues qui sont dans l'un au moins des deux.",
              r"Avec un dé, $A = \{2 ; 4 ; 6\}$ et $B = \{3 ; 6\}$ : $\overline{A} = \{1 ; 3 ; 5\}$ ;"
              r" $A \cap B = \{6\}$ ; $A \cup B = \{2 ; 3 ; 4 ; 6\}$.",
              r"L'ensemble vide $\varnothing$ ne contient aucune issue : c'est l'**évènement impossible**."],
             "« non », « et », « ou » : quel mot va avec quelle notation ?")],
    [], "Carte de cours : contraire, intersection, réunion, ensemble vide ; exemple du dé", 'course', carte=True,
    delay=30))

ajouter('05-C4-vrai-faux-contraire-et-ou', modele(
    'Cours : vrai ou faux sur le contraire, « et », « ou »', N_EV, '4-047',
    [vrai_faux(r"On lance un dé à six faces. $A = \{2 ; 4 ; 6\}$ et $B = \{3 ; 6\}$." "\n\n" r"$A \cup B = \{6\}$.", False,
               [r"$A \cup B$ contient les issues de $A$ **ou** de $B$ : $A \cup B = \{2 ; 3 ; 4 ; 6\}$.",
                r"$\{6\}$, c'est $A \cap B$ : les issues qui sont dans les deux."],
               r"$\cup$ se lit-il « et » ou « ou » ?"),
     vrai_faux(r"$A$ et $\overline{A}$ n'ont aucune issue commune.", True,
               [r"$\overline{A}$ contient justement les issues qui ne sont pas dans $A$ : $A \cap \overline{A} ="
                r" \varnothing$."],
               r"Que contient $\overline{A}$ ?"),
     vrai_faux(r"$A \cap B = \varnothing$." "\n\n$A$ et $B$ ne peuvent pas se réaliser en même temps.", True,
               [r"$A \cap B = \varnothing$ veut dire qu'aucune issue n'est à la fois dans $A$ et dans $B$.",
                r"Par exemple, avec un dé : $A = \{2 ; 4 ; 6\}$ et $B = \{1 ; 3\}$."],
               r"Quelles issues sont dans $A \cap B$ ?"),
     vrai_faux(r"Pour écrire $A \cup B$, on écrit deux fois les issues qui sont dans $A$ et dans $B$.", False,
               ["Dans un ensemble, chaque issue s'écrit **une seule fois**.",
                r"Avec $A = \{2 ; 4 ; 6\}$ et $B = \{3 ; 6\}$ : $A \cup B = \{2 ; 3 ; 4 ; 6\}$, le $6$ n'est écrit"
                " qu'une fois."],
               "Combien de fois une issue apparaît-elle dans un ensemble ?")],
    specs_vf([False, True, True, False]),
    "Vrai ou faux : réunion confondue avec l'intersection, A et son contraire, intersection vide, issue commune écrite"
    " une fois", 'course'))

NOTE = [r"$A \cup B$", r"$A \cap B$", r"$\overline{A}$", r"$\varnothing$"]
ajouter('06-M1-methode-traduire-une-phrase', modele(
    r'Méthode : traduire une phrase avec ∩, ∪ ou la barre', N_EV, '4-047',
    [choix("$A$ et $B$ sont deux évènements d'une même expérience.\n\n« L'un au moins des deux évènements se réalise »"
           " s'écrit…", NOTE[0], [NOTE[1], NOTE[2], NOTE[3]],
           [r"« L'un au moins », c'est $A$ **ou** $B$ (peut-être les deux) : $" + COUL + r"{A \cup B}$.",
            r"$A \cap B$ demande que les deux se réalisent ; $\overline{A}$ ne parle que de $A$ ; $\varnothing$ ne se"
            " réalise jamais."],
           "« L'un au moins » : est-ce « et » ou « ou » ?"),
     choix("$A$ et $B$ sont deux évènements d'une même expérience.\n\n« Les deux évènements se réalisent » s'écrit…",
           NOTE[1], [NOTE[0], NOTE[2], NOTE[3]],
           [r"« Les deux », c'est $A$ **et** $B$ à la fois : $" + COUL + r"{A \cap B}$.",
            r"$A \cup B$ se réalise aussi quand un seul des deux se réalise ; $\overline{A}$ dit que $A$ ne se réalise"
            r" pas ; $\varnothing$ ne se réalise jamais."],
           "« Les deux » : est-ce « et » ou « ou » ?"),
     choix("$A$ et $B$ sont deux évènements d'une même expérience.\n\n« $A$ ne se réalise pas » s'écrit…",
           NOTE[2], [NOTE[0], NOTE[1], NOTE[3]],
           [r"« $A$ ne se réalise pas », c'est le contraire de $A$ : $" + COUL + r"{\overline{A}}$.",
            r"$A \cup B$ et $A \cap B$ peuvent se réaliser avec $A$ ; $\varnothing$ ne se réalise jamais, alors que"
            r" $\overline{A}$ le peut."],
           "Quel est l'évènement qui se réalise quand $A$ ne se réalise pas ?")],
    specs_choix(0, 'A ∪ B', ['A ∩ B', 'non A', '∅']) + specs_choix(1, 'A ∩ B', ['A ∪ B', 'non A', '∅'])
    + specs_choix(2, 'non A', ['A ∪ B', 'A ∩ B', '∅']),
    "Choisir la notation : l'un au moins, les deux, ne se réalise pas", 'method'))

P1 = '07-P1-probleme-dossards'
GC = [({2, 5, 9}, {5, 7}), ({1, 4, 6, 8}, {4, 8, 10}), ({3, 7, 10}, {1, 3})]
DIX = set(range(1, 11))


def p1(vi, demande, f, errs, steps, hint):
    def gab(g):
        return si('j', [ens_r(g(*x)) for x in GC])
    tirs = [{'j': j} for j in range(3)]
    errs = [(l, gab(g), m, lambda t, g=g: ens_r(g(*GC[t['j']]))) for l, g, m in errs]
    b, sp = case_num(P1, vi, tirs, {'j': vi}, gab(f), lambda t: ens_r(f(*GC[t['j']])), errs, ecrit=lambda x: x)
    b['answerKind'] = 'intervalles'
    enonce = ("Dix joueurs portent les dossards $1$ à $10$. Les gauchers ont les dossards "
              + si('j', [liste(sorted(g)) for g, _ in GC]) + " ; les capitaines d'équipe, les dossards "
              + si('j', [liste(sorted(c)) for _, c in GC]) + ".\n\nOn tire un dossard au hasard. Écris l'évènement"
              f" « {demande} » entre accolades, avec des points-virgules (par exemple" r" $\{1 ; 3 ; 5\}$)." "\n\n$$?$$")
    final = steps[1] + ' $' + COUL + '{' + si('j', [ens(sorted(f(*x))) for x in GC]) + '}$.'
    return variation(enonce, [b], [steps[0], final], hint, [('j', '0..2')]), sp


p1v = [
    p1(0, 'le joueur est gaucher ou capitaine', lambda g, c: g | c, [
        ('« et » au lieu de « ou »', lambda g, c: g & c,
         "Tu as gardé les joueurs qui sont gauchers **et** capitaines : « ou » réunit les deux listes."),
        ('Gauchers seuls', lambda g, c: g, "Tu as écrit les gauchers : ajoute les capitaines qui ne sont pas gauchers."),
        ('Capitaines seuls', lambda g, c: c,
         "Tu as écrit les capitaines : ajoute les gauchers qui ne sont pas capitaines.")],
       ["« Gaucher **ou** capitaine » : on réunit les deux listes, et chaque dossard s'écrit une seule fois.",
        "On obtient"],
       "Un joueur à la fois gaucher et capitaine compte aussi, une seule fois."),
    p1(1, "le joueur est gaucher, mais pas capitaine", lambda g, c: g - c, [
        ('Tous les gauchers', lambda g, c: g, "Tu as écrit tous les gauchers : enlève ceux qui sont aussi capitaines."),
        ('Gauchers et capitaines', lambda g, c: g & c,
         "Tu as gardé les gauchers qui **sont** capitaines : on veut ceux qui ne le sont pas."),
        ('Capitaines non gauchers', lambda g, c: c - g,
         "Tu as écrit les capitaines qui ne sont pas gauchers : c'est l'inverse qui est demandé.")],
       ["On part de la liste des gauchers, et on enlève ceux qui sont aussi dans la liste des capitaines.",
        "Il reste"],
       "Pars de la liste des gauchers : lesquels faut-il enlever ?"),
    p1(2, "le joueur n'est ni gaucher ni capitaine", lambda g, c: DIX - (g | c), [
        ('Gaucher ou capitaine', lambda g, c: g | c,
         "Tu as écrit les joueurs gauchers ou capitaines : on demande tous **les autres**."),
        ('Non gauchers', lambda g, c: DIX - g,
         "Tu as enlevé les gauchers : enlève aussi les capitaines."),
        ('Non capitaines', lambda g, c: DIX - c,
         "Tu as enlevé les capitaines : enlève aussi les gauchers.")],
       ["« Ni gaucher ni capitaine » est le contraire de « gaucher ou capitaine » : on enlève des dix dossards ceux des"
        " deux listes.", "Il reste"],
       "Barre, parmi les dix dossards, ceux des deux listes."),
]
ajouter(P1, modele('Problème : les dossards des joueurs', N_EV, '4-047', [x[0] for x in p1v],
                   [s for x in p1v for s in x[1]],
                   "Écrire un évènement à partir de deux listes : l'un ou l'autre, l'un mais pas l'autre, ni l'un ni"
                   " l'autre", delay=60))

# =============================================================================================
# Partie 2 : calculer une probabilité
# =============================================================================================

ajouter('08-C5-carte-probabilite-d-un-evenement', modele(
    "Cours : la probabilité d'un évènement", N_PS, '4-048',
    [carte_v("Comment calculer la probabilité $P(A)$ d'un évènement $A$ ?",
             ["Quand toutes les issues ont la **même probabilité** :\n\n"
              r"$$P(A) = \dfrac{\text{nombre d'issues de } A}{\text{nombre total d'issues}}$$",
              r"Avec un dé équilibré, la probabilité d'obtenir un multiple de $3$ est"
              r" $\dfrac{2}{6} = \dfrac{1}{3}$.",
              "Dans tous les cas, $P(A)$ est la **somme** des probabilités des issues de $A$.",
              r"Une probabilité est toujours comprise entre $0$ et $1$. Celle de l'évènement impossible $\varnothing$ est"
              " $0$ ; celle de l'univers est $1$."],
             "Que compte-t-on, et par quoi divise-t-on ?")],
    [], "Carte de cours : favorables sur total quand les issues ont la même probabilité, somme des issues, entre 0 et 1",
    'course', carte=True, delay=30))

ajouter('09-C6-vrai-faux-probabilite-d-un-evenement', modele(
    "Cours : vrai ou faux sur la probabilité d'un évènement", N_PS, '4-048',
    [vrai_faux("La probabilité d'un évènement impossible est $0$.", True,
               [r"Aucune issue ne le réalise : $P(\varnothing) = 0$.",
                "À l'opposé, un évènement certain a pour probabilité $1$."],
               "Combien d'issues réalisent un évènement impossible ?"),
     vrai_faux("On peut trouver un évènement $A$ tel que $P(A) = 1{,}{{d}}$.", False,
               ["Une probabilité est toujours comprise entre $0$ et $1$.",
                "Une probabilité plus grande que $1$ signale une erreur de calcul."],
               "Quelle est la plus grande probabilité possible ?", [('d', '1..9')]),
     vrai_faux("Une expérience a deux issues.\n\nChacune a donc une probabilité de $\\dfrac{1}{2}$.", False,
               ["Il faut que les deux issues aient la **même** probabilité, et rien ne le dit.",
                "Une punaise qui tombe sur la pointe ou sur la tête a deux issues, mais pas une chance sur deux pour"
                " chacune."],
               "Pense à une punaise lancée en l'air."),
     vrai_faux("La somme des probabilités de toutes les issues d'une expérience est égale à $1$.", True,
               ["Toutes les issues réunies forment l'univers, dont la probabilité est $1$.",
                r"Avec un dé équilibré : $\dfrac{1}{6} \times 6 = 1$."],
               "Essaie avec les six faces d'un dé équilibré.")],
    specs_vf([True, False, False, True], {1: {'d': 2}}),
    "Vrai ou faux : évènement impossible, probabilité plus grande que 1, deux issues sans la même chance, somme égale"
    " à 1", 'course'))

ajouter('10-M2-methode-favorables-sur-total', modele(
    'Méthode : favorables ÷ total, quand et comment ?', N_PS, '4-048',
    [choix("On lance un dé équilibré à six faces. On cherche la probabilité d'obtenir un nombre pair.\n\nPeut-on"
           " calculer « nombre d'issues favorables ÷ nombre total d'issues » ?",
           "Oui, car les six faces ont la même probabilité.",
           ["Oui, car on peut toujours le faire.", "Non, car il y a plus de deux issues.",
            "Non, car un dé donne un résultat au hasard."],
           ["Le dé est **équilibré** : les six faces ont la même probabilité. " + COUL.join(['$', r"{\text{Oui}}$"])
            + ", on peut compter les issues.",
            "La formule ne marche pas toujours : c'est cette condition qui la permet, pas le nombre d'issues."],
           "Que veut dire « équilibré » ?"),
     choix("On lance une punaise. Elle tombe sur la pointe ou sur la tête.\n\nPeut-on dire que la probabilité de"
           r" « pointe » est $\dfrac{1}{2}$, en calculant « favorables ÷ total » ?",
           "Non, car rien ne dit que les deux issues ont la même probabilité.",
           ["Oui, car il y a une issue favorable sur deux.", "Oui, car la punaise tombe au hasard.",
            "Non, car une punaise n'a pas d'issues."],
           ["Une punaise n'est pas symétrique : ses deux issues n'ont pas forcément la même probabilité. "
            + COUL.join(['$', r"{\text{Non}}$"]) + ", on ne peut pas utiliser la formule.",
            "« Au hasard » ne veut pas dire « avec la même probabilité »."],
           "Les deux côtés d'une punaise se ressemblent-ils ?"),
     choix("On écrit chaque lettre du mot ALEATOIRE sur un carton, puis on tire un carton au hasard. On cherche la"
           " probabilité de tirer un A.\n\nLe nombre total d'issues, au dénominateur, est le nombre…",
           "de cartons",
           ["de lettres différentes du mot", "de voyelles du mot", "de lettres de l'alphabet"],
           ["Ce sont les **cartons** qui ont tous la même probabilité d'être tirés : on compte les $" + COUL
            + r"{9}$ cartons.",
            "Le A est écrit sur deux cartons : il a plus de chances que le L. Les lettres différentes n'ont donc pas"
            " toutes la même probabilité."],
           "Qu'est-ce qui a la même probabilité d'être tiré : une lettre ou un carton ?")],
    specs_choix(0, 'oui, même probabilité', ['toujours', 'plus de deux issues', 'au hasard'])
    + specs_choix(1, 'non, rien ne le dit', ['une sur deux', 'au hasard', "pas d'issues"])
    + specs_choix(2, 'les cartons', ['lettres différentes', 'voyelles', 'alphabet']),
    "Savoir quand la formule s'applique (dé équilibré, punaise) et ce qu'on compte au dénominateur", 'method'))

P2 = '11-P2-probleme-contenu-d-une-urne'
AB = [(a, b) for b in (5, 7, 8) for a in (2, 3, 5) if b - a >= 2 and a * b != 16]
T_AB = [{'a': a, 'b': b, 'm': m} for a, b in AB for m in range(3, 10) if m != a]
V_AB = [('b', '5|7|8'), ('a', '2|3|5'), ('m', '3..9')]
C_AB = ['b-a>=2', 'a*b!=16', 'm!=a']
b0, s0 = case_num(P2, 0, [{**t, 'n': t['m'] * t['b']} for t in T_AB], dict(a=2, b=5, m=6, n=30), '{{eval:m*a}}',
                  lambda t: t['m'] * t['a'], [
    ('Une seule part', '{{m}}',
     "Tu as trouvé une part, ${{n}} \\div {{b}}$ : il faut en prendre ${{a}}$.", lambda t: t['m']),
    ('Le numérateur', '{{a}}',
     "${{a}}$ est le numérateur de la probabilité : l'urne contient ${{n}}$ boules, pas ${{b}}$.", lambda t: t['a']),
    ('Les autres boules', '{{eval:n-m*a}}',
     "C'est le nombre de boules qui ne sont **pas** rouges.", lambda t: t['n'] - t['m'] * t['a'])], derive=('n',))
b1, s1 = case_num(P2, 1, [{**t, 'r': t['m'] * t['a']} for t in T_AB], dict(a=3, b=8, m=4, r=12), '{{eval:m*b}}',
                  lambda t: t['m'] * t['b'], [
    ('Pas divisé par le numérateur', '{{eval:r*b}}',
     "Tu as multiplié par ${{b}}$ sans diviser par ${{a}}$ : les ${{r}}$ boules rouges font ${{a}}$ parts, pas une"
     " seule.", lambda t: t['r'] * t['b']),
    ('Le dénominateur', '{{b}}',
     "${{b}}$ est le dénominateur de la probabilité : l'urne contient déjà ${{r}}$ boules rouges, pas ${{a}}$.",
     lambda t: t['b']),
    ('Les autres boules', '{{eval:m*b-r}}',
     "C'est le nombre de boules qui ne sont **pas** rouges : ajoute les rouges.",
     lambda t: t['m'] * t['b'] - t['r'])], derive=('r',))
T_R = [{'r': r, 'd': d, 'n': r + d} for r in range(2, 10) for d in (2, 4, 6, 8) if d != 2 * r]
b2, s2 = case_num(P2, 2, T_R, dict(r=5, d=4, n=9), '{{d}}', lambda t: t['d'], [
    ('Nombre final de rouges', '{{n}}',
     "C'est le nombre de boules rouges **à la fin** : il y en a déjà ${{r}}$.", lambda t: t['n']),
    ('Total resté fixe', '{{eval:d/2}}',
     "En ajoutant des boules, le **total** augmente aussi : compare le nombre de rouges au nombre de vertes.",
     lambda t: Fr(t['d'], 2)),
    ('Moitié du total', '{{eval:(n+r)/2}}',
     "C'est la moitié du nombre de boules de départ. À la fin, il faut autant de rouges que de vertes.",
     lambda t: Fr(t['n'] + t['r'], 2))], derive=('n',))
ajouter(P2, modele("Problème : retrouver le contenu d'une urne", N_PS, '4-048', [
    variation("Une urne contient ${{n}}$ boules. On tire une boule au hasard : la probabilité qu'elle soit rouge est"
              r" $\dfrac{ {{a}} }{ {{b}} }$." "\n\nL'urne contient $?$ boules rouges.", [b0],
              [r"Une fraction $\dfrac{ {{a}} }{ {{b}} }$ des boules sont rouges : on partage les ${{n}}$ boules en ${{b}}$"
               r" parts égales, ${{n}} \div {{b}} = {{m}}$.",
               r"On en prend ${{a}}$ : ${{m}} \times {{a}} = " + COUL + r"{ {{eval:m*a}} }$ boules rouges."],
              r"Quelle fraction des boules est rouge ?", V_AB + [('n', 'eval:m*b')], C_AB),
    variation("Une urne contient ${{r}}$ boules rouges et d'autres boules. On tire une boule au hasard : la probabilité"
              r" qu'elle soit rouge est $\dfrac{ {{a}} }{ {{b}} }$." "\n\nL'urne contient $?$ boules en tout.", [b1],
              [r"Les ${{r}}$ boules rouges font ${{a}}$ parts sur ${{b}}$ : une part, c'est"
               r" ${{r}} \div {{a}} = {{m}}$ boules.",
               r"Il y a ${{b}}$ parts en tout : ${{m}} \times {{b}} = " + COUL + r"{ {{eval:m*b}} }$ boules."],
              r"Les boules rouges font ${{a}}$ parts sur ${{b}}$ : combien de boules dans une part ?",
              V_AB + [('r', 'eval:m*a')], C_AB),
    variation("Une urne contient ${{r}}$ boules rouges et ${{n}}$ boules vertes. On veut que la probabilité de tirer une"
              r" boule rouge soit $\dfrac{1}{2}$, en ajoutant seulement des boules rouges." "\n\nOn ajoute $?$ boules"
              " rouges.", [b2],
              [r"La probabilité est $\dfrac{1}{2}$ quand il y a **autant** de boules rouges que de vertes : il faut"
               r" ${{n}}$ boules rouges.",
               r"Il y en a déjà ${{r}}$ : on ajoute ${{n}} - {{r}} = " + COUL + "{ {{d}} }$ boules rouges."],
              "Une chance sur deux : que peut-on dire du nombre de rouges et du nombre de vertes ?",
              [('r', '2..9'), ('d', '2|4|6|8'), ('n', 'eval:r+d')], ['d!=2*r'])],
    s0 + s1 + s2,
    "Remonter de la probabilité à l'urne : nombre de rouges, nombre total de boules, rouges à ajouter pour une chance sur"
    " deux", delay=60))

ajouter('12-C7-carte-evenement-contraire', modele(
    "Cours : la probabilité de l'évènement contraire", N_PS, '4-079',
    [carte_v(r"Comment calculer $P(\overline{A})$ quand on connaît $P(A)$ ?",
             [r"$\overline{A}$ se réalise quand $A$ ne se réalise pas, et"
              "\n\n" r"$$P(\overline{A}) = 1 - P(A)$$",
              "Avec un dé équilibré, la probabilité de **ne pas** obtenir $6$ est"
              r" $1 - \dfrac{1}{6} = \dfrac{5}{6}$.",
              "Le contraire de « **au moins un** » est « **aucun** » : le contraire d'« obtenir au moins un Pile » est"
              " « n'obtenir aucun Pile »."],
             r"Combien font $P(A)$ et $P(\overline{A})$ ensemble ?")],
    [], "Carte de cours : P(non A) = 1 − P(A), exemple du dé, contraire de « au moins un »", 'course', carte=True,
    delay=30))

ajouter('13-C8-vrai-faux-evenement-contraire', modele(
    "Cours : vrai ou faux sur l'évènement contraire", N_PS, '4-079',
    [vrai_faux(r"$P(A) + P(\overline{A}) = 1$.", True,
               [r"Chaque issue est soit dans $A$, soit dans $\overline{A}$ : à eux deux, ils contiennent tout l'univers,"
                " de probabilité $1$."],
               r"Que forment $A$ et $\overline{A}$ réunis ?"),
     vrai_faux("On lance un dé à six faces.\n\nLe contraire de « obtenir $6$ » est « obtenir $1$ ».", False,
               ["Le contraire de « obtenir $6$ » est « **ne pas** obtenir $6$ » :"
                r" $\{1 ; 2 ; 3 ; 4 ; 5\}$.",
                "Si on obtient $3$, aucun des deux évènements « obtenir $6$ » et « obtenir $1$ » n'est réalisé."],
               "Si on obtient $3$, lequel des deux évènements est réalisé ?"),
     vrai_faux("On lance plusieurs fois une pièce.\n\nLe contraire de « obtenir au moins un Pile » est « n'obtenir aucun"
               " Pile ».", True,
               ["« Au moins un Pile », c'est un Pile ou plus. Si ce n'est pas le cas, il n'y a **aucun** Pile."],
               "Quand « au moins un Pile » n'est-il pas réalisé ?"),
     vrai_faux(r"Si $P(A) = 0{,}{{d}}$, alors $P(\overline{A}) = 0{,}{{d}}$.", False,
               [r"$P(\overline{A}) = 1 - P(A) = 1 - 0{,}{{d}} = 0{,}{{eval:10-d}}$.",
                "Les deux probabilités ne sont égales que si $P(A) = 0{,}5$."],
               r"Combien doivent faire $P(A)$ et $P(\overline{A})$ ensemble ?", [('d', '1|2|3|4|6|7|8|9')])],
    specs_vf([True, False, True, False], {3: {'d': 3}}),
    "Vrai ou faux : somme égale à 1, contraire de « obtenir 6 », contraire de « au moins un », probabilités égales",
    'course'))

ajouter('14-M3-methode-dire-le-contraire', modele(
    "Méthode : dire le contraire et s'en servir", N_PS, '4-079',
    [choix("On tire au hasard un nombre entier entre $1$ et $20$.\n\nLe contraire de « obtenir un nombre supérieur ou égal"
           " à ${{k}}$ » est…",
           "« obtenir un nombre strictement inférieur à ${{k}}$ »",
           ["« obtenir un nombre inférieur ou égal à ${{k}}$ »", "« obtenir ${{k}}$ »",
            "« obtenir un nombre strictement supérieur à ${{k}}$ »"],
           [r"« Supérieur ou égal à ${{k}}$ » contient ${{k}}$ : son contraire ne le contient pas. C'est « $" + COUL
            + r"{\text{strictement inférieur}}$ à ${{k}}$ ».",
            "Avec « inférieur ou égal », le nombre ${{k}}$ serait dans les deux évènements à la fois."],
           "Dans lequel des deux évènements se trouve le nombre ${{k}}$ ?", [('k', '5..16')]),
     choix("On tire trois boules dans une urne qui contient des boules rouges et des boules vertes.\n\nLe contraire de"
           " « les trois boules sont rouges » est…",
           "« l'une au moins n'est pas rouge »",
           ["« aucune n'est rouge »", "« une seule est rouge »", "« deux boules sont rouges »"],
           [r"« Les trois boules sont rouges » est faux dès qu'il y a une boule verte : le contraire est « $" + COUL
            + r"{\text{l'une au moins n'est pas rouge}}$ ».",
            "« Aucune n'est rouge » oublie les tirages mélangés, comme deux rouges et une verte."],
           "Que se passe-t-il avec deux boules rouges et une verte ?"),
     choix("On tire un jeton au hasard parmi $50$ jetons numérotés de $1$ à $50$. On cherche la probabilité de **ne pas**"
           " tirer le ${{k}}$.\n\nLe plus rapide est de calculer…",
           "$1$ moins la probabilité de tirer le ${{k}}$",
           ["la somme des probabilités des $49$ autres jetons", "la probabilité de tirer le ${{k}}$",
            "$50$ moins la probabilité de tirer le ${{k}}$"],
           [r"« Ne pas tirer le ${{k}}$ » est le contraire de « tirer le ${{k}}$ » : on calcule $" + COUL
            + r"{1 - \dfrac{1}{50}}$.",
            "Ajouter $49$ probabilités donne le même résultat, en bien plus long. $50$ est un nombre de jetons, pas une"
            " probabilité."],
           "De quel évènement très simple est-ce le contraire ?", [('k', '3..48')])],
    specs_choix(0, '< k', ['≤ k', '= k', '> k'], {'k': 12})
    + specs_choix(1, "l'une au moins n'est pas rouge", ['aucune', 'une seule', 'deux'])
    + specs_choix(2, '1 − P(tirer le 7)', ['somme de 49 probabilités', 'P(tirer le 7)', '50 − P'], {'k': 7}),
    "Dire le contraire de « supérieur ou égal », de « toutes », et passer par le contraire pour aller plus vite",
    'method'))

ajouter('15-C9-carte-deux-epreuves', modele(
    'Cours : une expérience à deux épreuves', N_EA, '4-049',
    [carte_v("On lance une pièce, puis un dé. Comment trouver toutes les issues ?",
             ["On les écrit dans un **tableau** (ou un arbre) :\n\n"
              "| | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |\n|---|---|---|---|---|---|---|\n"
              "| **P** | P1 | P2 | P3 | P4 | P5 | P6 |\n| **F** | F1 | F2 | F3 | F4 | F5 | F6 |",
              r"Il y a $2 \times 6 = 12$ issues : on **multiplie** les nombres d'issues des deux épreuves.",
              r"Elles ont toutes la même probabilité : on compte celles qui conviennent. « Pile et un nombre pair » :"
              r" P2, P4, P6, donc $\dfrac{3}{12} = \dfrac{1}{4}$.",
              "Chaque issue est un couple, **dans l'ordre** : avec deux pièces, Pile puis Face n'est pas Face puis Pile."],
             "Écris, pour Pile, tous les résultats possibles du dé.")],
    [], "Carte de cours : tableau des issues d'une pièce et d'un dé, 2 × 6 issues, couple dans l'ordre", 'course',
    carte=True, delay=30))

ajouter('16-C10-vrai-faux-deux-epreuves', modele(
    'Cours : vrai ou faux sur deux épreuves', N_EA, '4-049',
    [vrai_faux("On lance deux pièces équilibrées.\n\n« Deux Pile », « deux Face » et « un Pile et un Face » ont la même"
               " probabilité.", False,
               ["Il y a quatre issues de même probabilité : PP, PF, FP, FF.",
                "« Un Pile et un Face » s'obtient de deux façons, PF et FP :"
                r" sa probabilité est $\dfrac{1}{2}$, celle des deux autres $\dfrac{1}{4}$."],
               "Écris les issues dans l'ordre : première pièce, puis deuxième pièce."),
     vrai_faux("On lance un dé rouge et un dé bleu, à six faces.\n\nIl y a $36$ issues.", True,
               [r"Pour chacune des $6$ faces du dé rouge, il y a $6$ faces possibles du dé bleu : $6 \times 6 = 36$."],
               "Combien de cases a le tableau des issues ?"),
     vrai_faux("On lance deux dés équilibrés à six faces.\n\nLa somme $7$ a plus de chances que la somme $12$.", True,
               ["La somme $7$ s'obtient avec six couples : $(1 ; 6)$, $(2 ; 5)$, $(3 ; 4)$, $(4 ; 3)$, $(5 ; 2)$,"
                " $(6 ; 1)$.",
                "La somme $12$ s'obtient avec un seul : $(6 ; 6)$."],
               "De combien de façons obtient-on $12$ ?"),
     vrai_faux("On lance une pièce, puis un dé à six faces.\n\nIl y a $2 + 6 = 8$ issues.", False,
               [r"On **multiplie** : $2 \times 6 = 12$ issues, de P1 à P6 et de F1 à F6."],
               "Écris toutes les issues qui commencent par Pile.")],
    specs_vf([False, True, True, False]),
    "Vrai ou faux : deux pièces, 36 issues avec deux dés, somme 7 et somme 12, on multiplie les nombres d'issues",
    'course'))

M4 = '17-M4-methode-organiser-les-issues'
ajouter(M4, modele(
    'Méthode : organiser les issues de deux épreuves', N_EA, '4-049',
    [ranger("On lance deux dés équilibrés à six faces. Range les étapes pour trouver la probabilité que la somme soit"
            " égale à ${{s}}$.",
            ["Je fais un tableau : les $6$ faces d'un dé en lignes, celles de l'autre en colonnes.",
             "J'écris la somme dans chaque case du tableau.",
             "Je compte les cases où la somme est ${{s}}$.",
             "Je divise le nombre trouvé par $36$, le nombre total de cases."],
            ["Le tableau montre toutes les issues ; on y écrit les sommes **avant** de pouvoir compter celles qui"
             " conviennent.",
             "On divise à la fin, quand on sait combien de cases conviennent."],
            "Peut-on compter les bonnes cases avant de les avoir remplies ?", [('s', '4..10')]),
     choix("On lance une pièce, puis un dé à six faces. On range les issues dans un tableau : la pièce en lignes, le dé en"
           " colonnes.\n\nSans compter les titres, ce tableau a…",
           "$2$ lignes et $6$ colonnes",
           ["$6$ lignes et $6$ colonnes", "$2$ lignes et $2$ colonnes", "$1$ ligne et $8$ colonnes"],
           ["Une ligne par résultat de la pièce, une colonne par face du dé : $" + COUL + r"{2}$ lignes et $" + COUL
            + r"{6}$ colonnes, soit $12$ issues.",
            r"$6 \times 6$ conviendrait pour deux dés, $2 \times 2$ pour deux pièces ; $8 = 2 + 6$ ajoute au lieu de"
            " multiplier."],
           "Combien de résultats a chaque épreuve ?"),
     choix("Une urne contient $2$ boules rouges et $1$ boule verte. On tire une boule, on la remet, puis on en tire une"
           " autre.\n\nPour que toutes les cases du tableau aient la même probabilité, on…",
           "numérote les boules : R1, R2 et V",
           ["écrit seulement les couleurs : R et V", "écrit seulement les tirages de deux couleurs différentes",
            "écrit une seule fois « R et V » et « V et R »"],
           ["Chaque **boule** a la même probabilité d'être tirée : on les $" + COUL
            + r"{\text{numérote}}$ (R1, R2 et V), et le tableau a $9$ cases de même probabilité.",
            "Avec seulement R et V, la case « R » compterait autant que la case « V », alors qu'il y a deux boules"
            " rouges."],
           "Une boule rouge et une boule verte : quelle couleur a le plus de chances de sortir ?")],
    specs_choix(1, '2 lignes, 6 colonnes', ['deux dés', 'deux pièces', '2 + 6'])
    + specs_choix(2, 'boules numérotées', ['couleurs seules', 'couleurs différentes', 'ordre oublié']),
    "Ranger les étapes pour la somme de deux dés ; taille du tableau d'une pièce et d'un dé ; numéroter les boules",
    'method', delay=30))

# =============================================================================================
# Partie 3 : répéter l'expérience
# =============================================================================================

ROUE = [40, 30, 20, 10]
ajouter('18-C11-carte-deux-distributions', modele(
    'Cours : distribution des fréquences et des probabilités', N_FR, '4-050',
    [carte_v("Quelle différence y a-t-il entre la distribution des **fréquences** et la distribution des"
             " **probabilités** ?",
             ["Les **fréquences** viennent de l'expérience : on **observe**. Fréquence d'une issue = son effectif ÷ le"
              " nombre de répétitions.",
              "Les **probabilités** viennent du raisonnement : on **calcule**, sans faire l'expérience.",
              "On les compare avec deux diagrammes en barres **de même échelle**. Voici une roue de quatre couleurs :"
              "\n\n" + barres('Calculé : probabilités', ROUE, axes='Couleur ; Probabilité (%)')
              + "\n\n" + barres('Observé : fréquences', [45, 25, 20, 10]),
              "Sur un grand nombre de répétitions, les deux diagrammes se ressemblent, sans être égaux."],
             "Laquelle des deux change si on recommence l'expérience ?")],
    [], "Carte de cours : les fréquences s'observent, les probabilités se calculent ; deux diagrammes de même échelle",
    'course', carte=True, delay=30))

ajouter('19-C12-vrai-faux-frequences-probabilites', modele(
    'Cours : vrai ou faux sur les fréquences et les probabilités', N_FR, '4-050',
    [vrai_faux("Si on recommence une expérience, les fréquences peuvent changer, mais pas les probabilités.", True,
               ["Les fréquences dépendent des résultats obtenus ; les probabilités se calculent sans faire"
                " l'expérience."],
               "Lesquelles dépendent des résultats obtenus ?"),
     vrai_faux("La somme des fréquences de toutes les issues est égale à $1$.", True,
               ["La somme des effectifs est le nombre de répétitions : divisée par ce nombre, elle donne $1$.",
                "C'est vrai aussi pour les probabilités."],
               "Que donne la somme de tous les effectifs ?"),
     vrai_faux("On lance $50$ fois un dé équilibré.\n\nLa probabilité d'obtenir $6$ se calcule avec les résultats de ces"
               " $50$ lancers.", False,
               ["Les résultats donnent la **fréquence** du $6$.",
                r"La probabilité se calcule sans lancer le dé : six faces de même chance, donc $\dfrac{1}{6}$."],
               "Faut-il lancer un dé équilibré pour connaître la probabilité du $6$ ?"),
     vrai_faux("On lance $1\\,000$ fois un dé équilibré.\n\nLes fréquences des faces sont toutes égales à leurs"
               " probabilités.", False,
               ["Elles en sont **proches**, mais presque jamais égales.",
                r"Ici, c'est même impossible : il faudrait $1\,000 \div 6$ lancers pour chaque face, et ce n'est pas un"
                " nombre entier."],
               r"$1\,000$ est-il divisible par $6$ ?")],
    specs_vf([True, True, False, False]),
    "Vrai ou faux : ce qui change quand on recommence, somme égale à 1, observer ou calculer, proche n'est pas égal",
    'course'))

ajouter('20-M5-methode-comparer-frequences-probabilites', modele(
    'Méthode : comparer des fréquences à des probabilités', N_FR, '4-050',
    [choix("On a lancé un dé ${{n}}$ fois et noté l'**effectif** de chaque face. On veut comparer ces résultats aux"
           " probabilités.\n\nOn commence par…",
           "diviser chaque effectif par ${{n}}$",
           ["diviser chaque effectif par $6$", "multiplier chaque probabilité par $6$",
            "comparer directement les effectifs aux probabilités"],
           [r"Il faut comparer des nombres de même nature : on transforme les effectifs en fréquences, en les divisant par"
            r" le nombre de lancers, $" + COUL + "{ {{n}} }$.",
            "$6$ est le nombre de faces, pas le nombre de lancers. Un effectif comme $35$ ne se compare pas à une"
            " probabilité, qui est plus petite que $1$."],
           "Comment calcule-t-on une fréquence ?", [('n', '200|300|400|500')]),
     choix("On a lancé un dé à six faces un grand nombre de fois et tracé le diagramme en barres des **fréquences**. On se"
           " demande si le dé est équilibré.\n\nOn compare la hauteur de chaque barre à…",
           r"$\dfrac{1}{6}$", [r"$\dfrac{1}{2}$", "$1$", "$6$"],
           [r"Pour un dé équilibré, chaque face a pour probabilité $" + COUL + r"{\dfrac{1}{6}}$ : les barres doivent en être"
            " toutes proches.",
            r"$\dfrac{1}{2}$ conviendrait pour une pièce ; $1$ est la somme de toutes les fréquences ; $6$ est le nombre de"
            " faces."],
           "Quelle est la probabilité de chaque face d'un dé équilibré ?")],
    specs_choix(0, '÷ 200', ['÷ 6', '× 6', 'effectifs comparés'], {'n': 200})
    + specs_choix(1, '1/6', ['1/2', '1', '6']),
    "Passer des effectifs aux fréquences avant de comparer ; comparer chaque barre à 1/6", 'method'))

A2 = '21-A2-comparer-deux-diagrammes'
# Une roue (40 %, 30 %, 20 %, 10 %) ; la couleur k a le plus grand écart (15), les autres 5.
ECARTS = [[25, 35, 25, 15], [45, 15, 25, 15], [35, 25, 35, 5], [35, 25, 15, 25]]
for k, f in enumerate(ECARTS):
    g = [abs(x - y) for x, y in zip(f, ROUE)]
    assert sum(f) == 100 and g[k] == 15 and sorted(g) == [5, 5, 5, 15]
# v1 : (couleur, fréquences) ; f != p, f != 2p, p != 2f
LU = [(0, [50, 20, 25, 5]), (1, [50, 20, 25, 5]), (2, [50, 20, 25, 5]), (0, [25, 35, 25, 15]), (3, [35, 25, 15, 25]),
      (1, [35, 45, 15, 5])]
assert all(sum(f) == 100 for _, f in LU)
T_LU = [{'t': t} for t in range(len(LU))]
F_ = lambda t: LU[t['t']][1][LU[t['t']][0]]
P_ = lambda t: ROUE[LU[t['t']][0]]
lu = lambda g: si('t', [str(g({'t': t})) for t in range(len(LU))])
bA, sA = case_num(A2, 1, T_LU, dict(t=3), lu(lambda t: abs(F_(t) - P_(t))), lambda t: abs(F_(t) - P_(t)), [
    ('Fréquence seule', lu(F_), "C'est la fréquence observée : compare-la à la probabilité.", F_),
    ('Probabilité seule', lu(P_), "C'est la probabilité : compare-la à la fréquence observée.", P_),
    ('Somme', lu(lambda t: F_(t) + P_(t)),
     "Tu as ajouté les deux pourcentages : l'écart est leur **différence**.", lambda t: F_(t) + P_(t))])
DEUX = lambda v, fs: ("\n\n" + barres('Calculé : probabilités', ROUE, axes='Couleur ; Probabilité (%)') + "\n\n"
                      + barres('Observé : fréquences', [si(v, [str(f[c]) for f in fs]) for c in range(4)]))
# v2 : trois diagrammes dans l'énoncé (dans une option de choix, un diagramme est coupé) ; k = place du bon
TROIS = [[45, 25, 20, 10], [25, 25, 25, 25], [10, 20, 30, 40]]
PLACES = [[0, 1, 2], [2, 0, 1], [1, 2, 0]]  # PLACES[k][place] : le bon (0) est en place k
assert all(pl[k] == 0 for k, pl in enumerate(PLACES))
v2 = ("On fait tourner de nombreuses fois une roue de quatre couleurs. Voici les probabilités, puis trois diagrammes de"
      " fréquences.\n\n" + barres('Calculé : probabilités', ROUE, axes='Couleur ; Probabilité (%)') + "\n\n"
      + "\n\n".join(barres('Diagramme ' + 'ABC'[q], [si('k', [str(TROIS[pl[q]][c]) for pl in PLACES])
                                                    for c in range(4)]) for q in range(3))
      + "\n\nQuel diagramme des fréquences ressemble le plus à celui des probabilités ?\n\n```choix\nmelanger: non\n"
      + ''.join(f'- Le diagramme {x}.\n' for x in 'ABC') + '```')
ajouter(A2, modele(
    'Comparer deux diagrammes : observé et calculé', N_FR, '4-050',
    [variation("On a fait tourner $40$ fois une roue de quatre couleurs." + DEUX('k', ECARTS)
               + "\n\nPour quelle couleur l'écart entre la fréquence et la probabilité est-il le plus grand ?"
               "\n\n```choix\nmelanger: non\n" + ''.join(f'- {c}\n' for c in COULEURS) + '```',
               [{'expectedAnswer': '{{k}}'}],
               ["On compare, couleur par couleur, les hauteurs des deux barres.",
                "Pour le " + si('k', [c.lower() for c in COULEURS]) + ", l'écart est de $" + COUL + r"{15~\%}$ ("
                + si('k', [rf'${f[k]}~\%$ observés, ${ROUE[k]}~\%$ calculés' for k, f in enumerate(ECARTS)])
                + r"). Pour les trois autres couleurs, il est de $5~\%$.",
                "La plus haute barre n'est pas forcément celle où l'écart est le plus grand."],
               "Compare les deux barres de la même couleur, une couleur après l'autre.", [('k', '0..3')]),
     variation("On a fait tourner $40$ fois une roue de quatre couleurs." + DEUX('t', [f for _, f in LU])
               + "\n\nPour le " + si('t', [COULEURS[c].lower() for c, _ in LU])
               + r", l'écart entre la fréquence et la probabilité est de $?~\%$.", [bA],
               ["On lit la hauteur des deux barres du " + si('t', [COULEURS[c].lower() for c, _ in LU]) + " : $"
                + lu(F_) + r"~\%$ observés et $" + lu(P_) + r"~\%$ calculés.",
                "L'écart est la différence : $" + lu(lambda t: max(F_(t), P_(t))) + " - " + lu(lambda t: min(F_(t), P_(t)))
                + " = " + COUL + "{ " + lu(lambda t: abs(F_(t) - P_(t))) + r" }$, soit $"
                + lu(lambda t: abs(F_(t) - P_(t))) + r"~\%$."],
               "Lis la hauteur de la barre de cette couleur sur chaque diagramme.", [('t', f'0..{len(LU) - 1}')]),
     variation(v2, [{'expectedAnswer': '{{k}}'}],
               ["Dans les probabilités, les barres descendent du rouge ($40~\\%$) au jaune ($10~\\%$).",
                "C'est le diagramme $" + COUL + r"{\text{" + si('k', list('ABC')) + r"}}$ : le rouge a $45~\%$, le bleu $25~\%$, le vert $20~\%$ et le jaune $10~\%$ ;"
                r" l'écart ne dépasse pas $5~\%$.",
                "Quatre barres égales iraient avec une roue à secteurs égaux ; dans l'autre diagramme, l'ordre des"
                " couleurs est renversé."],
               "Repère d'abord la couleur la plus probable et la moins probable.", [('k', '0..2')])],
    [s for k in range(4) for s in specs_choix(0, COULEURS[k], [c for c in COULEURS if c != COULEURS[k]], {'k': k},
                                              str(k))]
    + sA + [s for k in range(3) for s in specs_choix(2, 'le diagramme ' + 'ABC'[k],
                                                     ['le diagramme ' + x for x in 'ABC' if x != 'ABC'[k]], {'k': k}, str(k))],
    "Comparer le diagramme des fréquences à celui des probabilités : plus grand écart, écart d'une couleur, diagramme le"
    " plus ressemblant", delay=45))

ajouter('22-C13-carte-fluctuation', modele(
    'Cours : la fluctuation des fréquences', N_FR, '4-051',
    [carte_v("On refait plusieurs fois la même série de $50$ lancers d'une pièce. Que deviennent les fréquences de Pile ?",
             ["Elles **changent** d'une série à l'autre : c'est la **fluctuation**. Par exemple :\n\n"
              "| Série | Fréquence de Pile |\n|---|---|\n| 1 | $0{,}46$ |\n| 2 | $0{,}54$ |\n| 3 | $0{,}5$ |\n"
              "| 4 | $0{,}42$ |",
              "Elles tournent autour de la probabilité, ici $0{,}5$, sans lui être égales en général.",
              "Un petit écart avec la probabilité **ne prouve pas** que la pièce est truquée : le hasard suffit à"
              " l'expliquer."],
             "Deux élèves qui font $50$ lancers obtiennent-ils le même nombre de Pile ?")],
    [], "Carte de cours : les fréquences changent d'une série à l'autre, un écart ne prouve pas un truquage", 'course',
    carte=True, delay=30))

ajouter('23-C14-vrai-faux-fluctuation', modele(
    'Cours : vrai ou faux sur la fluctuation des fréquences', N_FR, '4-051',
    [vrai_faux("On lance $50$ fois une pièce, puis encore $50$ fois.\n\nLes deux séries donnent toujours la même fréquence"
               " de Pile.", False,
               ["D'une série à l'autre, les résultats changent, donc la fréquence aussi : c'est la **fluctuation**.",
                "Les deux fréquences peuvent être égales par hasard, mais pas toujours."],
               "Le nombre de Pile est-il le même à chaque série ?"),
     vrai_faux("Sur $50$ lancers d'une pièce, la fréquence de Pile est $0{,}46$.\n\nCela prouve que la pièce est truquée.",
               False,
               ["$0{,}46$ correspond à $23$ Pile au lieu de $25$ : avec une pièce équilibrée, un tel écart est courant."],
               "Combien de Pile cela fait-il ? Combien en attendait-on ?"),
     vrai_faux("Deux groupes lancent chacun $50$ fois le même dé et trouvent des fréquences différentes pour le $6$.\n\nIls"
               " peuvent avoir raison tous les deux.", True,
               ["Chaque groupe a sa propre série de lancers : les fréquences **fluctuent**, sans que personne se soit"
                " trompé."],
               "Les deux groupes ont-ils obtenu les mêmes lancers ?"),
     vrai_faux("Une pièce équilibrée vient de donner cinq fois Face de suite.\n\nAu lancer suivant, Pile a plus de chances"
               " que Face.", False,
               [r"La pièce n'a pas de mémoire : à chaque lancer, la probabilité de Pile reste $\dfrac{1}{2}$."],
               "La pièce se souvient-elle des lancers précédents ?")],
    specs_vf([False, False, True, False]),
    "Vrai ou faux : deux séries, écart et truquage, deux groupes, le hasard n'a pas de mémoire", 'course'))

# =============================================================================================
# Partie 4 : programmer une simulation
# =============================================================================================

def compteur(tirage, condition, fin='dire (compteur)', n='1000'):
    return scratch(['quand @greenFlag est cliqué', 'mettre [compteur v] à (0)', f'répéter ({n}) fois',
                    f'mettre [résultat v] à (nombre aléatoire entre ({tirage[0]}) et ({tirage[1]}))',
                    f'si <{condition}> alors', 'ajouter (1) à [compteur v]', 'fin', 'fin', fin])


ajouter('24-ALG1-scratch-completer-une-simulation', modele(
    'Scratch : compléter une simulation', N_VI, '4-068',
    [choix(r"Ce programme simule $1\,000$ lancers d'un dé. Il doit compter les nombres **supérieurs ou égaux à $5$**."
           + compteur(('1', '6'), '') + "\n\nLa condition à écrire après « si » est…",
           "résultat $> 4$", ["résultat $> 5$", "résultat $= 5$", "compteur $> 4$"],
           [r"Les nombres supérieurs ou égaux à $5$ sont $5$ et $6$ : ce sont les nombres entiers plus grands que $4$, donc"
            r" « résultat $" + COUL + "{> 4}$ ».",
            "« résultat $> 5$ » oublie le $5$ ; « résultat $= 5$ » oublie le $6$ ; « compteur » est le nombre de réussites,"
            " pas le nombre tiré."],
           "Quelles faces du dé doivent faire monter le compteur ?"),
     choix("On veut simuler une roue équilibrée partagée en $8$ secteurs, numérotés de $1$ à $8$."
           + scratch(['quand @greenFlag est cliqué', 'mettre [résultat v] à (nombre aléatoire entre () et ())',
                      'dire (résultat)'])
           + "\n\nLes deux nombres à écrire dans le bloc « nombre aléatoire » sont…",
           "$1$ et $8$", ["$0$ et $8$", "$1$ et $7$", "$1$ et $6$"],
           [r"Le bloc tire un nombre entier entre les deux nombres écrits, **compris** tous les deux : il faut $" + COUL
            + r"{1}$ et $" + COUL + "{8}$.",
            "De $0$ à $8$, il y aurait neuf résultats ; de $1$ à $7$, le secteur $8$ ne sortirait jamais ; de $1$ à $6$,"
            " c'est un dé."],
           "Quel est le plus petit numéro de la roue ? Et le plus grand ?")],
    specs_choix(0, 'résultat > 4', ['> 5', '= 5', 'compteur > 4']) + specs_choix(1, '1 et 8', ['0 et 8', '1 et 7', 'un dé']),
    "Compléter un programme Scratch : la condition « supérieur ou égal à 5 », les bornes du nombre aléatoire",
    'algorithm', delay=45))

ALG2 = '25-ALG2-scratch-prevoir-le-resultat'
T_S = [{'s': s} for s in (3, 4, 5, 7, 8)]
bC, sC = case_num(ALG2, 0, T_S, dict(s=4), '{{eval:100*(s-1)}}', lambda t: 100 * (t['s'] - 1), [
    ('s compris', '{{eval:100*s}}',
     "Tu as compté ${{s}}$ avec les autres : « inférieur à ${{s}}$ » ne contient pas ${{s}}$.", lambda t: 100 * t['s']),
    ('Nombres favorables', '{{eval:s-1}}',
     "C'est le nombre de résultats qui conviennent, sur $10$ : le programme recommence $1\\,000$ fois.",
     lambda t: t['s'] - 1),
    ('Contraire', '{{eval:1000-100*(s-1)}}',
     "Tu as compté les nombres qui ne sont **pas** inférieurs à ${{s}}$ : pour eux, le compteur ne bouge pas.",
     lambda t: 1000 - 100 * (t['s'] - 1))])
bF, sF = case_num(ALG2, 1, T_S, dict(s=5), '{{eval:(s-1)/10;d}}', lambda t: Fr(t['s'] - 1, 10), [
    ('s compris', '{{eval:s/10}}',
     "Tu as compté ${{s}}$ avec les autres : « inférieur à ${{s}}$ » ne contient pas ${{s}}$.", lambda t: Fr(t['s'], 10)),
    ('Compteur', '{{eval:100*(s-1)}}',
     "C'est la valeur du compteur : le programme le divise par $1\\,000$ avant de l'afficher.",
     lambda t: 100 * (t['s'] - 1)),
    ('Contraire', '{{eval:1-(s-1)/10}}',
     "C'est la fréquence des nombres qui ne sont **pas** inférieurs à ${{s}}$.", lambda t: 1 - Fr(t['s'] - 1, 10))])
E1 = [r"Sur $10$ nombres de même probabilité, ${{eval:s-1}}$ sont inférieurs à ${{s}}$ (de $1$ à ${{eval:s-1}}$) : la"
      r" probabilité est $\dfrac{ {{eval:s-1}} }{10}$."]
ajouter(ALG2, modele(
    "Scratch : prévoir le résultat d'une simulation", N_VI, '4-068',
    [variation("Voici un programme." + compteur(('1', '10'), '(résultat) < ({{s}})')
               + "\n\nOn s'attend à un compteur proche de $?$.", [bC],
               E1 + [r"Sur $1\,000$ tirages, on s'attend à environ $1\,000 \times \dfrac{ {{eval:s-1}} }{10} = " + COUL
                     + "{ {{eval:100*(s-1)}} }$. Le hasard fait varier un peu ce nombre."],
               "Parmi les nombres de $1$ à $10$, lesquels font monter le compteur ?", [('s', '3|4|5|7|8')]),
     variation("Voici un programme." + compteur(('1', '10'), '(résultat) < ({{s}})', 'dire ((compteur) / (1000))')
               + "\n\nOn s'attend à ce qu'il affiche un nombre proche de $?$ (en écriture décimale).", [bF],
               E1 + [r"Le programme divise le compteur par le nombre de tirages : il affiche une **fréquence**, proche de"
                     r" cette probabilité, $" + COUL + r"{ {{eval:(s-1)/10;d}} }$."],
               "Le nombre affiché est-il un effectif ou une fréquence ?", [('s', '3|4|5|7|8')])],
    sC + sF,
    "Lire une simulation de 1 000 tirages : le compteur attendu, puis la fréquence attendue", 'algorithm', delay=60))

ALG3 = '26-ALG3-scratch-ranger-les-lignes'


def rang_prog(but, de, gagne):
    return ranger(but,
                  ["mettre **compteur** à $0$", "répéter $100$ fois :",
                   f"dans la boucle : mettre **résultat** à un nombre aléatoire entre $1$ et ${de}$",
                   f"dans la boucle : si **résultat** $= {gagne}$, ajouter $1$ à **compteur**",
                   "après la boucle : dire **compteur**"],
                  ["Le compteur est remis à $0$ **avant** la boucle : dedans, il repartirait de $0$ à chaque lancer.",
                   "Dans la boucle, on tire le nombre, **puis** on le teste. On dit le compteur une seule fois, à la fin."],
                  "Peut-on tester le résultat avant d'avoir tiré le nombre ?")


ajouter(ALG3, modele(
    "Scratch : ranger les lignes d'une simulation", N_VI, '4-068',
    [rang_prog("Range les lignes du programme qui simule $100$ lancers d'une pièce et dit le nombre de Pile (Pile est codé"
               " par $1$, Face par $2$).", 2, 1),
     rang_prog("Range les lignes du programme qui simule $100$ lancers d'un dé à six faces et dit combien de fois le $6$"
               " est sorti.", 6, 6)],
    [], "Ranger les lignes d'un programme : 100 lancers d'une pièce et le nombre de Pile, 100 lancers d'un dé et le"
    " nombre de 6", 'algorithm', delay=60))

# =============================================================================================
# Étapes à ranger : ordre affiché (relevé par ranger-attendus.ts, sous les variables des specs)
# =============================================================================================

ORDRE_5 = ['4', '0', '1', '2', '3']
ORDRES = {(M4, 0): ({'s': 8}, ['3', '0', '1', '2']), (ALG3, 0): ({}, ORDRE_5), (ALG3, 1): ({}, ORDRE_5)}


def poser_specs_ranger():
    d = dict(MODELES)
    for (nom, vi), (var, ordre) in ORDRES.items():
        assert ordre, (nom, vi, 'ordre à relever par ranger-attendus.ts')
        d[nom]['testSpecs'] = sorted(d[nom]['testSpecs'] + specs_ranger(vi, ordre, var),
                                     key=lambda s: s['variationIndex'])


def verifier():
    soucis = 0
    for nom, vi, tirs, juste, errs in NUM:
        for t in tirs:
            vals = [juste(t)] + [f(t) for f in errs]
            if len(set(vals)) < len(vals) or any(not isinstance(v, str) and v <= 0 for v in vals):
                soucis += 1
                print('SOUCI', nom, vi, t, vals)
        print(f'  {nom} v{vi} : {len(tirs)} tirages')
    print('soucis :', soucis)
    return soucis


def insecables(x):
    """Guillemets jamais seuls en bout de ligne."""
    if isinstance(x, str):
        return x.replace('« ', '«\u00a0').replace(' »', '\u00a0»')
    if isinstance(x, list):
        return [insecables(y) for y in x]
    return {k: insecables(v) for k, v in x.items()} if isinstance(x, dict) else x


def ecrire(dossier, nom, m):
    m = {**m, **{c: insecables(m[c]) for c in ('variations', 'testSpecs')}}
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
    if '--sans-ordre' not in sys.argv:
        poser_specs_ranger()
    for nom, m in MODELES:
        ecrire(sys.argv[1], nom, m)
    print(len(MODELES), 'modèles écrits dans', sys.argv[1])
