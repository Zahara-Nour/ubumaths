"""Écrit les 12 modèles neufs du chantier series-4e-programmes (4e, « Suivre et remonter un calcul : les
programmes de calcul ») dans scripts/questions/4e-series-programmes/.

Phase 0 validée par David le 2026-12-19 : docs/wip/series-4e-programmes-progress.md, section
« Lot des modèles : phase 0 ».

Formes (comme le lot series-4e-puissances) :
- Cours : cartes à retourner (C1, C3, C5, C7 : `courseCard`, modèles à part, non évaluables) et vrai/faux
  (`melanger: non`, Vrai = 0, Faux = 1). Intention `course`.
- Méthodes : choix SIMPLE de la démarche, sans calcul (bonne proposition écrite en premier, index 0,
  options mélangées). Intention `method`.
Aucune case à écriture mathématique : pas d'erreur prévue ; le piège de chaque option va dans la correction.
Un coup de pouce par variation, qui ne donne jamais la réponse. Variables sans `e` ni `i`.

Rangement = nœud du point : 4-060 à 4-064 sont tous sur « Généralités sur les fonctions ».

Usage : python3 docs/wip/questions/series-4e-programmes.py scripts/questions/4e-series-programmes
"""
import json
import os
import sys

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_GF = 'Fonctions > Généralités sur les fonctions'


def spec(desc, vi, answers, status, variables=None):
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': {'status': status}}


def modele(title, point, variations, specs, description, intent, carte=False, delay=20):
    options = {'intent': intent}
    if carte:
        options['courseCard'] = True
    return {'rangement': {'noeud': N_GF, 'point': point}, 'title': title, 'description': description,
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


PROG = r"""Voici un programme de calcul :

- choisir un nombre $x$ ;
- le multiplier par ${{a}}$ ;
- ajouter ${{b}}$ ;
- multiplier le résultat par ${{c}}$."""

# =============================================================================================
# A. Appliquer un programme de calcul · Cours (4-060, 4-081)
# =============================================================================================

ajouter('01-C1-carte-appliquer', modele(
    'Cours : appliquer un programme de calcul (carte)', '4-060',
    [carte_v(r"Comment applique-t-on un programme de calcul à un nombre, ou à une lettre $x$ ?",
             [r"On fait les étapes **dans l'ordre**, chacune sur le **résultat** de l'étape précédente.",
              r"Une étape comme « multiplier le résultat par $3$ » porte sur **tout** le résultat : on l'écrit"
              r" entre parenthèses.",
              r"Avec $x$ : « multiplier par $2$, ajouter $5$, multiplier le résultat par $3$ » donne"
              r" $(2x + 5) \times 3$, et non $2x + 5 \times 3$.",
              r"Un nombre négatif s'écrit entre parenthèses : $(-4) \times 2$, $(-3)^2$.",
              r"Appliqué à un nombre, le programme donne un nombre ; appliqué à une lettre, il donne une"
              r" **expression**, qui donne le résultat pour n'importe quel nombre de départ."],
             r"Applique « multiplier par $2$, ajouter $5$ » au nombre $4$.")],
    [], "Carte de cours : étapes dans l'ordre, sur le résultat précédent ; parenthèses quand une étape porte sur"
    " tout le résultat ; nombre négatif entre parenthèses ; lettre → expression", 'course', carte=True, delay=30))

ajouter('02-C2-vrai-faux-appliquer', modele(
    "Cours : vrai ou faux sur l'application d'un programme de calcul", '4-081',
    [vrai_faux(r"On choisit un nombre $x$, on lui ajoute ${{a}}$, puis on multiplie le résultat par ${{b}}$."
               r" Le résultat s'écrit $x + {{a}} \times {{b}}$.", False,
               [r"La multiplication porte sur tout le résultat $x + {{a}}$ : il faut des parenthèses.",
                r"Le résultat s'écrit $(x + {{a}}) \times {{b}}$. Sans parenthèses, on ne multiplierait que"
                r" ${{a}}$."],
               r"Sur quoi porte la multiplication par ${{b}}$ ?",
               [('a', '2..9'), ('b', '2..9')]),
     vrai_faux(r"On choisit un nombre $x$, on lui ajoute ${{a}}$, puis on élève le résultat au carré."
               r" Le résultat s'écrit $(x + {{a}})^2$.", True,
               [r"On élève au carré tout le résultat $x + {{a}}$ : les parenthèses le disent.",
                r"$x + {{a}}^2$ n'élèverait au carré que ${{a}}$."],
               r"Qu'est-ce qui est élevé au carré ?",
               [('a', '2..9')]),
     vrai_faux(r"On applique le programme « multiplier par $2$, puis ajouter $1$ » au nombre $-{{k}}$."
               r" Le calcul à faire est $2 \times (-{{k}}) + 1$.", True,
               [r"On multiplie d'abord $-{{k}}$ par $2$, puis on ajoute $1$ : $2 \times (-{{k}}) + 1"
                r" = -{{eval:2*k}} + 1 = {{eval:1-2*k}}$.",
                r"Le nombre négatif s'écrit entre parenthèses."],
               r"Dans quel ordre fait-on les deux étapes ?",
               [('k', '2..9')]),
     vrai_faux(r"Les programmes « ajouter ${{a}}$, puis multiplier par ${{b}}$ » et « multiplier par ${{b}}$,"
               r" puis ajouter ${{a}}$ » donnent toujours le même résultat.", False,
               [r"Essaie avec le nombre $0$ : le premier donne $(0 + {{a}}) \times {{b}} = {{eval:a*b}}$, le"
                r" second $0 \times {{b}} + {{a}} = {{a}}$.",
                r"L'ordre des étapes compte : les deux programmes ne donnent pas le même résultat."],
               r"Applique les deux programmes au nombre $0$.",
               [('a', '2..9'), ('b', '2..9')])],
    specs_vf(0, False, {'a': 3, 'b': 4}) + specs_vf(1, True, {'a': 5}) + specs_vf(2, True, {'k': 3})
    + specs_vf(3, False, {'a': 3, 'b': 4}),
    "Vrai ou faux : parenthèses quand une étape porte sur tout le résultat, carré d'une somme, nombre négatif,"
    " ordre des étapes", 'course'))

# =============================================================================================
# A. Appliquer un programme de calcul · Méthodes (4-060)
# =============================================================================================

ajouter('03-M1-methode-appliquer', modele(
    'Méthode : traduire un programme de calcul', '4-060',
    [choix(PROG + "\n\nPour écrire le résultat en fonction de $x$, on écrit…",
           r'$({{a}}x + {{b}}) \times {{c}}$',
           [r'${{a}}x + {{b}} \times {{c}}$', r'${{a}}x + {{b}} + {{c}}$', r'${{a}} \times {{b}} \times {{c}} \times x$'],
           [r"La dernière étape multiplie tout le résultat ${{a}}x + {{b}}$ : on l'écrit entre parenthèses,"
            r" $({{a}}x + {{b}}) \times {{c}}$.",
            r"${{a}}x + {{b}} \times {{c}}$ ne multiplierait que ${{b}}$ ; ${{a}}x + {{b}} + {{c}}$ ajoute au lieu"
            r" de multiplier ; ${{a}} \times {{b}} \times {{c}} \times x$ multiplie à l'étape où il faut ajouter."],
           r"Sur quoi porte la dernière étape ?",
           [('a', '2..6'), ('b', '1..9'), ('c', '2..6')]),
     choix(r"""Voici un programme de calcul :

- choisir un nombre ;
- ajouter ${{a}}$ ;
- élever le résultat au carré.

Pour l'appliquer au nombre $-{{k}}$, on calcule…""",
           r'$(-{{k}} + {{a}})^2$',
           [r'$-{{k}} + {{a}}^2$', r'$(-{{k}})^2 + {{a}}$', r'$-({{k}} + {{a}})^2$'],
           [r"On ajoute d'abord ${{a}}$ au nombre $-{{k}}$, puis on élève tout le résultat au carré :"
            r" $(-{{k}} + {{a}})^2$.",
            r"$-{{k}} + {{a}}^2$ n'élève au carré que ${{a}}$ ; $(-{{k}})^2 + {{a}}$ fait les étapes dans le"
            r" désordre ; $-({{k}} + {{a}})^2$ change le nombre de départ."],
           r"Quelle étape vient en premier ?",
           [('k', '2..9'), ('a', '1..9')], ['a!=k']),
     choix(r"""**Programme A** : choisir un nombre ; le multiplier par ${{a}}$ ; ajouter ${{b}}$.

**Programme B** : choisir un nombre ; ajouter ${{c}}$ ; multiplier le résultat par ${{d}}$.

Pour savoir lequel donne le plus grand résultat quand on choisit ${{n}}$, on…""",
           r'applique chacun des deux programmes à ${{n}}$, puis on compare les deux résultats',
           [r'compare les nombres écrits dans les étapes des deux programmes',
            r'choisit le programme qui a la plus grande multiplication',
            r'applique le programme A à ${{n}}$, puis le programme B au résultat de A'],
           [r"Chaque programme s'applique au nombre choisi, ${{n}}$ : on calcule les deux résultats, puis on les"
            r" compare.",
            r"Les nombres des étapes ne suffisent pas : le résultat dépend aussi du nombre choisi et de l'ordre"
            r" des étapes. Enchaîner A puis B, c'est un autre programme."],
           r"À quel nombre applique-t-on chaque programme ?",
           [('a', '2..6'), ('b', '1..9'), ('c', '1..9'), ('d', '2..6'), ('n', '2..9')])],
    specs_choix(0, 'Parenthèses', ['parenthèses oubliées', 'addition au lieu de produit', 'tout multiplié'],
                {'a': 2, 'b': 5, 'c': 3})
    + specs_choix(1, 'Somme puis carré', ['seul a au carré', 'étapes dans le désordre', 'nombre changé'],
                  {'k': 3, 'a': 5})
    + specs_choix(2, 'Appliquer les deux', ['nombres des étapes', 'plus grande multiplication', 'programmes enchaînés'],
                  {'a': 3, 'b': 4, 'c': 2, 'd': 5, 'n': 4}),
    "Choisir sans calculer : écrire le résultat avec parenthèses, l'ordre des étapes sur un nombre négatif,"
    " comparer deux programmes", 'method'))

# =============================================================================================
# B. Remonter un programme de calcul · Cours et Méthodes (4-061)
# =============================================================================================

ajouter('04-C3-carte-remonter', modele(
    'Cours : remonter un programme de calcul (carte)', '4-061',
    [carte_v(r"Comment retrouve-t-on le nombre de départ d'un programme de calcul, quand on connaît le résultat ?",
             [r"On part du résultat et on **défait les étapes dans l'ordre inverse** : la dernière d'abord.",
              r"Chaque étape se défait par l'**opération réciproque** : ajouter $5$ se défait en soustrayant"
              r" $5$ ; multiplier par $3$ se défait en divisant par $3$ (et inversement).",
              r"Exemple : « multiplier par $3$, puis ajouter $5$ » donne $26$. On soustrait $5$ : $21$ ; on"
              r" divise par $3$ : $7$. Le nombre de départ est $7$.",
              r"On vérifie en appliquant le programme au nombre trouvé : $7 \times 3 + 5 = 26$."],
             r"Quelle est la dernière étape du programme ?")],
    [], "Carte de cours : remonter un programme, ordre inverse, opération réciproque, vérification",
    'course', carte=True, delay=30))

ajouter('05-C4-vrai-faux-remonter', modele(
    'Cours : vrai ou faux pour remonter un programme de calcul', '4-061',
    [vrai_faux(r"Pour défaire l'étape « multiplier par ${{a}}$ », on soustrait ${{a}}$.", False,
               [r"Le contraire de « multiplier par ${{a}}$ », c'est « diviser par ${{a}}$ ».",
                r"Soustraire ${{a}}$ défait l'étape « ajouter ${{a}}$ »."],
               r"Quelle opération défait une multiplication ?",
               [('a', '2..9')]),
     vrai_faux(r"Pour remonter un programme de calcul, on défait d'abord sa première étape.", False,
               [r"On part du résultat : la dernière étape faite est la première à défaire.",
                r"On remonte les étapes dans l'ordre inverse, de la dernière à la première."],
               r"Par quel bout part-on quand on connaît le résultat ?"),
     vrai_faux(r"Pour défaire l'étape « soustraire ${{a}}$ », on ajoute ${{a}}$.", True,
               [r"Ajouter ${{a}}$ annule une soustraction de ${{a}}$ : c'est l'opération réciproque."],
               r"Que faut-il faire pour revenir au nombre d'avant ?",
               [('a', '2..9')])],
    specs_vf(0, False, {'a': 4}) + specs_vf(1, False) + specs_vf(2, True, {'a': 6}),
    "Vrai ou faux : opération réciproque d'une multiplication, d'une soustraction ; ordre inverse des étapes",
    'course'))

ajouter('06-M2-methode-remonter', modele(
    'Méthode : quel calcul pour remonter un programme ?', '4-061',
    [choix(r"Un programme multiplie le nombre choisi par ${{a}}$, puis ajoute ${{b}}$. On obtient ${{r}}$."
           r"\n\nLe nombre choisi s'obtient par le calcul…",
           r'$({{r}} - {{b}}) \div {{a}}$',
           [r'${{r}} \div {{a}} - {{b}}$', r'$({{r}} + {{b}}) \div {{a}}$', r'$({{r}} - {{b}}) \times {{a}}$'],
           [r"On défait d'abord la dernière étape : on soustrait ${{b}}$. Puis on défait la multiplication :"
            r" on divise par ${{a}}$. Le calcul est $({{r}} - {{b}}) \div {{a}}$.",
            r"${{r}} \div {{a}} - {{b}}$ défait les étapes dans l'ordre ; $({{r}} + {{b}}) \div {{a}}$ ajoute au"
            r" lieu de soustraire ; $({{r}} - {{b}}) \times {{a}}$ multiplie au lieu de diviser."],
           r"Quelle étape défait-on en premier ?",
           [('s', '1..9'), ('a', '2..9'), ('b', '1..20'), ('r', 'eval:a*s+b')]),
     choix(r"Un programme ajoute ${{a}}$ au nombre choisi, multiplie le résultat par ${{b}}$, puis soustrait"
           r" ${{c}}$. On obtient ${{r}}$.\n\nLe nombre choisi s'obtient par le calcul…",
           r'$({{r}} + {{c}}) \div {{b}} - {{a}}$',
           [r'$({{r}} - {{c}}) \div {{b}} - {{a}}$', r'$({{r}} + {{c}}) \times {{b}} - {{a}}$',
            r'${{r}} \div {{b}} + {{c}} - {{a}}$'],
           [r"On défait les étapes de la dernière à la première : on ajoute ${{c}}$, on divise par ${{b}}$,"
            r" puis on soustrait ${{a}}$.",
            r"$({{r}} - {{c}}) \div {{b}} - {{a}}$ soustrait ${{c}}$ au lieu de l'ajouter ;"
            r" $({{r}} + {{c}}) \times {{b}} - {{a}}$ multiplie au lieu de diviser ; ${{r}} \div {{b}} + {{c}}"
            r" - {{a}}$ défait la multiplication avant la soustraction."],
           r"Quelle est la dernière étape du programme ?",
           [('s', '1..9'), ('a', '1..9'), ('b', '2..5'), ('c', '1..20'), ('r', 'eval:b*(s+a)-c')]),
     choix(r"Un programme divise le nombre choisi par ${{a}}$, puis soustrait ${{b}}$. On obtient ${{r}}$."
           r"\n\nLe nombre choisi s'obtient par le calcul…",
           r'$({{r}} + {{b}}) \times {{a}}$',
           [r'${{r}} \times {{a}} + {{b}}$', r'$({{r}} - {{b}}) \times {{a}}$', r'$({{r}} + {{b}}) \div {{a}}$'],
           [r"On défait d'abord la soustraction : on ajoute ${{b}}$. Puis on défait la division : on"
            r" multiplie par ${{a}}$. Le calcul est $({{r}} + {{b}}) \times {{a}}$.",
            r"${{r}} \times {{a}} + {{b}}$ défait les étapes dans l'ordre ; $({{r}} - {{b}}) \times {{a}}$"
            r" soustrait au lieu d'ajouter ; $({{r}} + {{b}}) \div {{a}}$ divise au lieu de multiplier."],
           r"Quelle opération défait une division ?",
           [('a', '2..6'), ('b', '1..9'), ('r', '1..9')])],
    specs_choix(0, '(r − b) ÷ a', ["étapes dans l'ordre", 'addition au lieu de soustraction',
                                   'multiplication au lieu de division'], {'s': 3, 'a': 4, 'b': 5})
    + specs_choix(1, '(r + c) ÷ b − a', ['soustraction au lieu d\'addition', 'multiplication au lieu de division',
                                         'ordre des étapes'], {'s': 2, 'a': 3, 'b': 4, 'c': 6})
    + specs_choix(2, '(r + b) × a', ["étapes dans l'ordre", 'soustraction au lieu d\'addition',
                                     'division au lieu de multiplication'], {'a': 3, 'b': 2, 'r': 5}),
    "Choisir sans calculer le calcul qui remonte un programme à deux ou trois étapes", 'method'))

# =============================================================================================
# C. Écrire une formule · Cours et Méthodes (4-062)
# =============================================================================================

ajouter('07-C5-carte-formule', modele(
    'Cours : une formule qui relie deux grandeurs (carte)', '4-062',
    [carte_v(r"Qu'est-ce qu'une formule comme $P(n) = 8n + 2$, et comment l'écrit-on ?",
             [r"Quand une grandeur dépend d'une autre, une **formule** donne l'une **en fonction** de l'autre.",
              r"$P(n)$ se lit « $P$ de $n$ » : c'est la valeur de $P$ pour $n$. $P(3)$ est le prix de $3$"
              r" places ; ce n'est pas $P \times 3$.",
              r"Une somme payée **une seule fois** s'ajoute ; une somme payée **pour chaque** unité se"
              r" multiplie par le nombre d'unités : $8~\unit{€}$ la place et $2~\unit{€}$ de frais donnent"
              r" $P(n) = 8n + 2$.",
              r"Une quantité qui **diminue** se soustrait : une cuve de $200$ litres qui perd $5$ litres par"
              r" minute contient $V(t) = 200 - 5t$ litres.",
              r"Pour trouver la formule, on écrit le calcul pour un nombre précis ($10$ places :"
              r" $8 \times 10 + 2$), puis on remplace ce nombre par la lettre."],
             r"Que coûtent $10$ places à $8~\unit{€}$, avec $2~\unit{€}$ de frais ?")],
    [], "Carte de cours : formule, notation P(n), part fixe ajoutée, part par unité multipliée, diminution"
    " soustraite, passer par un exemple", 'course', carte=True, delay=30))

ajouter('08-C6-vrai-faux-formule', modele(
    'Cours : vrai ou faux sur une formule P(n)', '4-062',
    [vrai_faux(r"$P(n)$ est le prix, en euros, de $n$ places de cinéma. Alors $P({{k}})$ est le prix de ${{k}}$"
               r" places.", True,
               [r"$P({{k}})$ est la valeur de $P$ quand $n = {{k}}$ : c'est le prix de ${{k}}$ places."],
               r"Comment se lit $P({{k}})$ ?",
               [('k', '2..9')]),
     vrai_faux(r"$P(n)$ est le prix, en euros, de $n$ places de cinéma. Alors $P({{k}})$ veut dire"
               r" $P \times {{k}}$.", False,
               [r"$P({{k}})$ se lit « $P$ de ${{k}}$ » : c'est le prix de ${{k}}$ places, la valeur de $P$ pour"
                r" $n = {{k}}$.",
                r"Ce n'est pas une multiplication : $P$ n'est pas un nombre."],
               r"Comment se lit $P({{k}})$ ?",
               [('k', '2..9')]),
     vrai_faux(r"Une place coûte ${{a}}~\unit{€}$, et on paie ${{b}}~\unit{€}$ de frais une seule fois. Le prix"
               r" de $n$ places est $P(n) = {{eval:a+b}}n$.", False,
               [r"Les frais se paient une seule fois : ils s'ajoutent, sans être multipliés par $n$.",
                r"Le prix est $P(n) = {{a}}n + {{b}}$. Avec $P(n) = {{eval:a+b}}n$, on paierait les frais à chaque"
                r" place."],
               r"Combien de fois paie-t-on les frais ?",
               [('a', '6..12'), ('b', '1..4')])],
    specs_vf(0, True, {'k': 3}) + specs_vf(1, False, {'k': 4}) + specs_vf(2, False, {'a': 8, 'b': 2}),
    "Vrai ou faux : sens de P(k), P(k) n'est pas un produit, frais payés une fois", 'course'))

ajouter('09-M3-methode-formule', modele(
    "Méthode : écrire une formule à partir d'une situation", '4-062',
    [choix(r"Une place de concert coûte ${{a}}~\unit{€}$, et on paie ${{b}}~\unit{€}$ de frais une seule fois."
           r"\n\nPour trouver la formule du prix $P(n)$ de $n$ places, on peut d'abord…",
           r'calculer le prix de $10$ places, puis remplacer $10$ par $n$ dans le calcul',
           [r"additionner tous les nombres de l'énoncé", r"multiplier chaque nombre de l'énoncé par $n$",
            r'essayer des formules au hasard'],
           [r"Le calcul pour $10$ places est ${{a}} \times 10 + {{b}}$ : en remplaçant $10$ par $n$, on obtient"
            r" $P(n) = {{a}}n + {{b}}$.",
            r"Additionner ou tout multiplier par $n$ ne tient pas compte de ce qui est payé une fois ou par"
            r" place ; essayer au hasard ne dit pas pourquoi la formule est juste."],
           r"Que coûteraient $10$ places ?",
           [('a', '20..45'), ('b', '2..6')]),
     choix(r"Une place de concert coûte ${{a}}~\unit{€}$, et on paie ${{b}}~\unit{€}$ de frais une seule fois."
           r"\n\nDans la formule du prix $P(n)$ de $n$ places, les ${{b}}~\unit{€}$ de frais…",
           r"s'ajoutent une seule fois, sans être multipliés par $n$",
           [r'sont multipliés par $n$', r'se soustraient', r'ne comptent pas'],
           [r"Les frais se paient une fois, quel que soit le nombre de places : $P(n) = {{a}}n + {{b}}$.",
            r"Multipliés par $n$, on les paierait à chaque place ; ils s'ajoutent au prix, ils ne s'en"
            r" soustraient pas."],
           r"Combien de fois paie-t-on les frais ?",
           [('a', '20..45'), ('b', '2..6')]),
     choix(r"Une cuve contient ${{v}}$ litres d'eau et perd ${{a}}$ litres par minute.\n\nDans la formule du"
           r" volume $V(t)$ d'eau au bout de $t$ minutes, ${{a}}t$…",
           r'se soustrait du volume de départ : $V(t) = {{v}} - {{a}}t$',
           [r's\'ajoute au volume de départ', r'multiplie le volume de départ', r'remplace le volume de départ'],
           [r"Au bout de $t$ minutes, la cuve a perdu ${{a}}t$ litres : on les retire des ${{v}}$ litres du"
            r" départ.",
            r"Ajouter ferait monter le volume ; multiplier ou remplacer le volume de départ ne tient pas compte"
            r" de ce qui reste."],
           r"Le volume augmente-t-il ou diminue-t-il ?",
           [('k', '10..30'), ('v', 'eval:10*k'), ('a', '2..9')])],
    specs_choix(0, 'Passer par 10 places', ['tout additionner', 'tout multiplier par n', 'au hasard'],
                {'a': 30, 'b': 4})
    + specs_choix(1, 'Frais ajoutés une fois', ['frais multipliés', 'frais soustraits', 'frais oubliés'],
                  {'a': 30, 'b': 4})
    + specs_choix(2, 'Soustrait du volume', ['ajouté', 'multiplie', 'remplace'], {'k': 20, 'a': 5}),
    "Choisir sans calculer : passer par un exemple, frais ajoutés une fois, quantité qui diminue soustraite",
    'method'))

# =============================================================================================
# D. Formule, tableau et graphique · Cours (4-064) et Méthodes (4-063)
# =============================================================================================

ajouter('10-C7-carte-formule-tableau-graphique', modele(
    'Cours : formule, tableau et graphique (carte)', '4-064',
    [carte_v(r"Comment une formule, un tableau de valeurs et un graphique décrivent-ils une grandeur qui dépend"
             r" d'une autre ?",
             [r"Ce sont trois façons de dire comment une grandeur dépend d'une autre, par exemple le prix $P(n)$"
              r" en fonction du nombre $n$ de places.",
              r"La **formule** permet de calculer la valeur pour n'importe quel $n$ ; le **tableau** donne"
              r" quelques valeurs calculées.",
              r"Sur le **graphique**, la grandeur de départ ($n$) se lit sur l'axe **horizontal**, la grandeur"
              r" qui en dépend ($P(n)$) sur l'axe **vertical**.",
              r"Le point de coordonnées $(3 ; P(3))$ veut dire « pour $3$ places, le prix est $P(3)$ ».",
              r"Pour placer un point, on calcule d'abord la valeur avec la formule ; pour lire une valeur, on"
              r" part de l'axe horizontal, on monte jusqu'à la courbe, puis on lit sur l'axe vertical."],
             r"Sur quel axe se lit le nombre de places ?")],
    [], "Carte de cours : formule, tableau et graphique, axes, sens d'un point, placer et lire",
    'course', carte=True, delay=30))

ajouter('11-C8-vrai-faux-formule-tableau-graphique', modele(
    'Cours : vrai ou faux sur formule, tableau et graphique', '4-064',
    [vrai_faux(r"Sur le graphique qui représente le prix en fonction du nombre de places, le nombre de places se"
               r" lit sur l'axe horizontal.", True,
               [r"La grandeur de départ, ici le nombre de places, se lit sur l'axe horizontal ; le prix, qui en"
                r" dépend, sur l'axe vertical."],
               r"Quelle grandeur dépend de l'autre ?"),
     vrai_faux(r"Sur le graphique qui représente le prix, en euros, en fonction du nombre de places, le point de"
               r" coordonnées $(2 ; {{k}})$ veut dire que ${{k}}$ places coûtent $2~\unit{€}$.", False,
               [r"La première coordonnée se lit sur l'axe horizontal : c'est le nombre de places, $2$.",
                r"Le point veut dire que $2$ places coûtent ${{k}}~\unit{€}$."],
               r"Quelle coordonnée donne le nombre de places ?",
               [('k', '10..30')]),
     vrai_faux(r"Le prix, en euros, de $n$ places est $P(n) = {{a}}n + {{b}}$. Un tableau de valeurs donne"
               r" ${{eval:2*a+b}}$ pour $n = 2$ : le tableau et la formule sont d'accord pour $n = 2$.", True,
               [r"$P(2) = {{a}} \times 2 + {{b}} = {{eval:2*a+b}}$ : c'est la valeur du tableau."],
               r"Calcule $P(2)$ avec la formule.",
               [('a', '2..9'), ('b', '1..9')])],
    specs_vf(0, True) + specs_vf(1, False, {'k': 15}) + specs_vf(2, True, {'a': 4, 'b': 3}),
    "Vrai ou faux : axe de la grandeur de départ, sens d'un point, accord de la formule et du tableau",
    'course'))

ajouter('12-M4-methode-tableau-graphique', modele(
    "Méthode : passer d'une formule à un tableau ou un graphique", '4-063',
    [choix(r"Le prix, en euros, de $n$ places est $P(n) = {{a}}n + {{b}}$.\n\nPour placer sur le graphique le"
           r" point qui correspond à ${{k}}$ places, on…",
           r"calcule $P({{k}})$, puis on place le point d'abscisse ${{k}}$ et d'ordonnée $P({{k}})$",
           [r"calcule $P({{k}})$, puis on place le point d'abscisse $P({{k}})$ et d'ordonnée ${{k}}$",
            r'place le point de coordonnées $({{k}} ; {{k}})$',
            r"calcule $P({{k}})$, puis on le place sur l'axe vertical, en face de $0$"],
           [r"Le nombre de places se lit sur l'axe horizontal (abscisse ${{k}}$), le prix sur l'axe vertical"
            r" (ordonnée $P({{k}})$, calculé par la formule).",
            r"Échanger les coordonnées, ou ne pas calculer le prix, place un autre point ; en face de $0$, le"
            r" point dirait le prix de $0$ place."],
           r"Sur quel axe se lit le nombre de places ?",
           [('a', '2..9'), ('b', '1..9'), ('k', '2..6')]),
     choix(r"Un graphique représente le volume d'eau d'une cuve, en litres, en fonction du temps, en minutes."
           r"\n\nPour lire le volume au bout de ${{k}}$ minutes, on…",
           r"part de ${{k}}$ sur l'axe horizontal, on monte jusqu'à la courbe, puis on lit sur l'axe vertical",
           [r"part de ${{k}}$ sur l'axe vertical, puis on lit sur l'axe horizontal",
            r'lit le volume au départ, sur l\'axe vertical', r'lit la plus grande valeur de la courbe'],
           [r"Le temps se lit sur l'axe horizontal : on part de ${{k}}$, on rejoint la courbe, et on lit le"
            r" volume en face, sur l'axe vertical.",
            r"Partir de l'axe vertical échange les grandeurs ; le volume au départ et la plus grande valeur ne"
            r" sont pas le volume au bout de ${{k}}$ minutes."],
           r"Sur quel axe se lit le temps ?",
           [('k', '2..9')]),
     choix(r"La location d'un vélo coûte $P(h) = {{a}}h + {{b}}$ euros pour $h$ heures.\n\nPour compléter le"
           r" tableau de valeurs pour $h = 1$, $3$ et $6$, on…",
           r'remplace $h$ par chaque valeur du tableau dans la formule',
           [r'ajoute ${{a}}$ d\'une case à l\'autre, en partant de ${{eval:a+b}}$',
            r'multiplie la première valeur, ${{eval:a+b}}$, par $h$', r'écrit ${{a}}$ et ${{b}}$ dans les cases'],
           [r"Chaque case se calcule par la formule : $P(1) = {{eval:a+b}}$, $P(3) = {{eval:3*a+b}}$,"
            r" $P(6) = {{eval:6*a+b}}$.",
            r"Ajouter ${{a}}$ d'une case à l'autre ne marche que si $h$ augmente de $1$ ; ici il saute de $1$ à"
            r" $3$, puis à $6$. Multiplier la première valeur oublie que ${{b}}$ ne se paie qu'une fois."],
           r"Que vaut $P(3)$ ?",
           [('a', '2..5'), ('b', '2..9')])],
    specs_choix(0, 'Calculer, puis (k ; P(k))', ['coordonnées échangées', '(k ; k)', 'en face de 0'],
                {'a': 3, 'b': 2, 'k': 4})
    + specs_choix(1, "Depuis l'axe horizontal", ['depuis l\'axe vertical', 'volume au départ', 'plus grande valeur'],
                  {'k': 3})
    + specs_choix(2, 'Remplacer h', ['ajouter a', 'multiplier la première valeur', 'recopier a et b'],
                  {'a': 3, 'b': 4}),
    "Choisir sans calculer : placer un point, lire une valeur, remplir un tableau de valeurs", 'method'))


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
    for nom, m in MODELES:
        ecrire(sys.argv[1], nom, m)
    print(len(MODELES), 'modèles écrits dans', sys.argv[1])
