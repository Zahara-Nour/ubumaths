"""Écrit les 22 modèles neufs du chantier series-4e-equations (4e, « Trouver l'inconnue : les équations du
premier degré ») dans le dossier donné (scripts/questions/4-series-equations).

Phase 0 validée par David le 2026-12-21 : docs/archive/wip/series-4e-equations-progress.md, section
« Lot des modèles : phase 0 ».

Formes (comme le lot series-4e-statistiques) :
- Cours : cartes à retourner (C1, C3, C5, C7, C9 : `courseCard`, modèles à part, non évaluables) et vrai/faux
  (`melanger: non`, Vrai = 0, Faux = 1). Intention `course`.
- Méthodes : choix SIMPLE de la démarche, sans calcul (bonne proposition écrite en premier, index 0,
  options mélangées) ; M3, M5, M6 : étapes à ranger. Intention `method`.
- A1, T2 : choix simple, sans intention ; T1 : cases à écrire, trois erreurs prévues par case.
- AL1, AL2 : programme en pseudo-code (bloc ``` sans langage, comme a589c237), intention `algorithm`.
Un coup de pouce par variation, qui ne donne jamais la réponse. Variables sans `e` ni `i`.

Rangement = nœud du point (lu en base) : 4-024 « ax + b = c » ; 4-025, 4-071 « ax + b = cx + d » ;
4-026 « Équations : premier degré ».

Usage : python3 docs/wip/questions/series-4e-equations.py scripts/questions/4-series-equations
        python3 docs/wip/questions/series-4e-equations.py --verifier
"""
import json
import os
import sys

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_EQ = 'Algèbre > Équations : premier degré'
N_AXB = 'Algèbre > Équations : premier degré > ax + b = c'
N_AXBC = 'Algèbre > Équations : premier degré > ax + b = cx + d'
PRIM = r'\textcolor{{{color:primary}}}'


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
        v['variables'] = [{'name': n, 'expression': x} for n, x in variables]
    if conditions:
        v['conditions'] = conditions
    return v


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix simple, mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps},
                   'hint': hint}, variables, conditions)


def vrai_faux(affirmation, vrai, steps, hint):
    return {'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]}, 'hint': hint}


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + x + '\n' for x in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, x in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + x, vi, str(k), 'incorrect', variables))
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


def erreur(answer, message, label):
    return {'answer': str(answer), 'message': message, 'label': label}


def specs_cases(vi, justes, i, erreurs):
    out = []
    for x in erreurs:
        reponses = list(justes)
        reponses[i] = x['answer']
        out.append(spec('Erreur : ' + x['label'], vi, reponses, 'incorrect', message=x['message']))
    return out


def m(x):
    """Nombre relatif en LaTeX : -5 → -5 (le signe moins de LaTeX)."""
    return str(x)


MODELES = []


def ajouter(nom, mod):
    MODELES.append((nom, mod))


# =============================================================================================
# 1. Solution d'une équation (4-024)
# =============================================================================================

ajouter('01-C1-carte-equation-et-solution', modele(
    'Cours : équation et solution (carte)', N_AXB, '4-024',
    [carte_v(r"Qu'est-ce qu'une **solution** d'une équation ? Comment tester un nombre ?",
             [r"Une **équation** est une égalité où figure un nombre inconnu, noté $x$ : l'**inconnue**. Elle a deux"
              r" **membres**, de part et d'autre du signe $=$.",
              r"Une **solution** est un nombre qui, mis à la place de $x$, rend l'égalité **vraie**.",
              r"Pour tester un nombre : on le met à la place de $x$ dans **chaque** membre (entre parenthèses"
              r" s'il est négatif), on calcule chaque membre à part, puis on compare.",
              r"Exemple : $2x + 1 = 7$ avec $x = 3$ : $2 \times 3 + 1 = 7$ et le membre de droite vaut $7$."
              r" Les deux membres sont égaux : $3$ est solution."],
             r"Que faut-il calculer pour savoir si un nombre est solution ?")],
    [], "Carte de cours : équation, inconnue, membres, solution ; tester un nombre en calculant chaque membre",
    'course', carte=True, delay=30))

ajouter('02-C2-vrai-faux-solution', modele(
    'Cours : vrai ou faux sur la solution d\'une équation', N_AXB, '4-024',
    [vrai_faux(r"Le nombre $3$ est solution de l'équation $2x + 1 = 7$.", True,
               [r"$2 \times 3 + 1 = 6 + 1 = 7$ : le membre de gauche vaut $7$, comme le membre de droite.",
                r"L'égalité est vraie pour $x = 3$ : $3$ est solution."],
               r"Remplace $x$ par $3$ dans le membre de gauche."),
     vrai_faux(r"Pour savoir si un nombre est solution d'une équation, il suffit de calculer le membre de gauche.",
               False,
               [r"Il faut calculer les **deux** membres, puis les comparer : quand $x$ figure des deux côtés"
                r" ($3x - 4 = 2x + 1$), le membre de droite change aussi avec $x$."],
               r"Que se passe-t-il si $x$ figure aussi dans le membre de droite ?"),
     vrai_faux(r"Le nombre $-2$ est solution de l'équation $x \times x = 4$.", True,
               [r"$(-2) \times (-2) = 4$ : le produit de deux nombres négatifs est positif.",
                r"L'égalité est vraie pour $x = -2$ : $-2$ est solution, comme $2$."],
               r"Remplace $x$ par $(-2)$, avec ses parenthèses.")],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, True),
    "Vrai ou faux : tester un nombre ; calculer les deux membres ; un nombre négatif entre parenthèses",
    'course'))

ajouter('03-A1-choisir-la-solution', modele(
    'Choisir la solution d\'une équation parmi quatre nombres', N_AXB, '4-024',
    [choix(r"Un seul de ces nombres est solution de cette équation :"
           "\n\n$${{a}}x + {{b}} = {{eval:a*s+b}}$$\n\nLe nombre solution est…",
           r'${{s}}$', [r'$-{{s}}$', r'${{eval:s+1}}$', r'${{eval:a*s}}$'],
           [r"On remplace $x$ par chaque nombre et on calcule le membre de gauche :"
            r" ${{a}} \times {{s}} + {{b}} = {{eval:a*s+b}}$, qui est bien le membre de droite.",
            r"${{eval:a*s}}$ est la valeur de ${{a}}x$, pas celle de $x$ ; avec $-{{s}}$ ou ${{eval:s+1}}$,"
            r" le membre de gauche ne vaut pas ${{eval:a*s+b}}$."],
           r"Remplace $x$ par chaque nombre dans le membre de gauche.",
           [('a', '2..5'), ('s', '2..9'), ('b', '1..9')]),
     choix(r"Un seul de ces nombres est solution de cette équation :"
           "\n\n$${{a}}x + {{b}} = {{c}}x + {{eval:(a-c)*s+b}}$$\n\nLe nombre solution est…",
           r'${{s}}$', [r'$-{{s}}$', r'${{eval:s+1}}$', r'${{eval:(a-c)*s}}$'],
           [r"On remplace $x$ par ${{s}}$ dans les **deux** membres : ${{a}} \times {{s}} + {{b}} = {{eval:a*s+b}}$"
            r" et ${{c}} \times {{s}} + {{eval:(a-c)*s+b}} = {{eval:a*s+b}}$. Les deux membres sont égaux.",
            r"${{eval:(a-c)*s}}$ est la valeur de ${{eval:a-c}}x$, pas celle de $x$ ; avec $-{{s}}$ ou"
            r" ${{eval:s+1}}$, les deux membres ne sont pas égaux."],
           r"Calcule les deux membres pour chaque nombre, et compare.",
           [('a', '5..8'), ('c', '2..3'), ('s', '2..9'), ('b', '1..9')])],
    specs_choix(0, 'La solution', ["l'opposé", 'le nombre suivant', 'la valeur de ax'],
                {'a': 3, 's': 4, 'b': 5})
    + specs_choix(1, 'La solution', ["l'opposé", 'le nombre suivant', 'la valeur de (a − c)x'],
                  {'a': 6, 'c': 2, 's': 3, 'b': 7}),
    "Choisir parmi quatre nombres la solution de ax + b = c, puis de ax + b = cx + d (pièges : l'opposé, le"
    " nombre suivant, la valeur de ax)", delay=60))

# =============================================================================================
# 2. Équations en une étape (4-024)
# =============================================================================================

ajouter('04-C3-carte-une-etape', modele(
    'Cours : résoudre une équation en une étape (carte)', N_AXB, '4-024',
    [carte_v(r"Comment résoudre une équation comme $x + 5 = 2$ ou $3x = 7$ ?",
             [r"On fait **la même opération sur les deux membres** : l'égalité reste vraie.",
              r"$x + b = c$ : on soustrait $b$ aux deux membres, $x = c - b$. Exemple : $x + 5 = 2$ donne $x = -3$.",
              r"$x - b = c$ : on ajoute $b$ aux deux membres, $x = c + b$.",
              r"$ax = c$ (avec $a \neq 0$) : on divise les deux membres par $a$, $x = \dfrac{c}{a}$. Exemple :"
              r" $3x = 7$ donne $x = \dfrac{7}{3}$ ; la solution n'est pas toujours un nombre entier.",
              r"$\dfrac{x}{a} = c$ : on multiplie les deux membres par $a$, $x = a \times c$.",
              r"On vérifie en remplaçant $x$ par la solution trouvée."],
             r"Quelle opération défait « ajouter $5$ » ? Et « multiplier par $3$ » ?")],
    [], "Carte de cours : la même opération sur les deux membres ; x + b = c, x − b = c, ax = c, x/a = c ;"
    " vérifier", 'course', carte=True, delay=30))

ajouter('05-C4-vrai-faux-une-etape', modele(
    'Cours : vrai ou faux sur les équations en une étape', N_AXB, '4-024',
    [vrai_faux(r"Pour résoudre l'équation $x + 5 = 2$, on ajoute $5$ aux deux membres.", False,
               [r"On **soustrait** $5$ aux deux membres : $x + 5 - 5 = 2 - 5$, donc $x = -3$.",
                r"Ajouter $5$ donnerait $x + 10 = 7$ : $x$ ne serait toujours pas seul."],
               r"Quelle opération défait « ajouter $5$ » ?"),
     vrai_faux(r"Si on divise les deux membres d'une équation par un même nombre non nul, on obtient une"
               r" équation qui a les mêmes solutions.", True,
               [r"Diviser les deux membres par un même nombre non nul garde l'égalité vraie, et on peut revenir en"
                r" arrière en multipliant : les solutions ne changent pas.",
                r"C'est ce qu'on fait pour résoudre $ax = c$ : on divise par $a$."],
               r"Pourquoi faut-il que le nombre soit non nul ?"),
     vrai_faux(r"L'équation $3x = 7$ n'a pas de solution, car $7$ n'est pas un multiple de $3$.", False,
               [r"On divise les deux membres par $3$ : $x = \dfrac{7}{3}$.",
                r"Une solution n'est pas forcément un nombre entier : $3 \times \dfrac{7}{3} = 7$."],
               r"Une solution doit-elle être un nombre entier ?")],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False),
    "Vrai ou faux : soustraire pour défaire une addition ; diviser par un nombre non nul ; une solution en"
    " fraction", 'course'))

ajouter('06-M1-methode-une-etape', modele(
    'Méthode : quelle opération pour résoudre en une étape ?', N_AXB, '4-024',
    [choix(r"Pour résoudre l'équation $x + {{a}} = {{b}}$, on…",
           r'soustrait ${{a}}$ aux deux membres',
           [r'ajoute ${{a}}$ aux deux membres', r'soustrait ${{b}}$ aux deux membres',
            r'divise les deux membres par ${{a}}$'],
           [r"Pour défaire « ajouter ${{a}}$ », on soustrait ${{a}}$ aux **deux** membres : $x = {{b}} - {{a}}$."],
           r"Quelle opération défait « ajouter ${{a}}$ » ?",
           [('a', '2..9'), ('b', '1..9!a')]),
     choix(r"Pour résoudre l'équation $-{{a}}x = {{eval:a*b}}$, on…",
           r'divise les deux membres par $-{{a}}$',
           [r'multiplie les deux membres par $-{{a}}$', r'ajoute ${{a}}$ aux deux membres',
            r'soustrait ${{eval:a*b}}$ aux deux membres'],
           [r"$-{{a}}x$, c'est $-{{a}}$ multiplié par $x$ : on divise les deux membres par $-{{a}}$, **avec son"
            r" signe**, et $x = \dfrac{{{eval:a*b}}}{-{{a}}}$."],
           r"Par quel nombre $x$ est-il multiplié ?",
           [('a', '2..9'), ('b', '2..9')]),
     choix(r"Pour résoudre l'équation $\dfrac{x}{{{a}}} = {{b}}$, on…",
           r'multiplie les deux membres par ${{a}}$',
           [r'divise les deux membres par ${{a}}$', r'soustrait ${{a}}$ aux deux membres',
            r'multiplie le seul membre de gauche par ${{a}}$'],
           [r"Pour défaire « diviser par ${{a}}$ », on multiplie les **deux** membres par ${{a}}$ :"
            r" $x = {{b}} \times {{a}}$.",
            r"Multiplier un seul membre ne garde pas l'égalité vraie."],
           r"Quelle opération défait « diviser par ${{a}}$ » ?",
           [('a', '2..9'), ('b', '2..9')]),
     choix(r"Pour résoudre l'équation ${{a}} - x = {{b}}$, on…",
           r'soustrait ${{a}}$ aux deux membres, puis on prend les opposés',
           [r'ajoute ${{a}}$ aux deux membres', r'divise les deux membres par ${{a}}$',
            r'soustrait ${{a}}$ au seul membre de gauche'],
           [r"On soustrait ${{a}}$ aux **deux** membres : $-x = {{b}} - {{a}}$, puis on prend les opposés des deux"
            r" membres pour trouver $x$."],
           r"Que reste-t-il à gauche si on enlève ${{a}}$ ?",
           [('a', '5..9'), ('b', '1..9!a')])],
    specs_choix(0, 'Soustraire a', ['ajouter a', 'soustraire b', 'diviser par a'], {'a': 7, 'b': 3})
    + specs_choix(1, 'Diviser par −a', ['multiplier par −a', 'ajouter a', 'soustraire le second membre'],
                  {'a': 4, 'b': 3})
    + specs_choix(2, 'Multiplier par a', ['diviser par a', 'soustraire a', 'un seul membre'], {'a': 5, 'b': 2})
    + specs_choix(3, 'Soustraire a puis opposés', ['ajouter a', 'diviser par a', 'un seul membre'],
                  {'a': 9, 'b': 4}),
    "Choisir sans calculer l'opération qui résout x + a = b, −ax = c, x/a = b, a − x = b", 'method', delay=40))

# =============================================================================================
# 3. Résoudre ax + b = c (4-024)
# =============================================================================================

ajouter('07-C5-carte-ax-plus-b-egal-c', modele(
    'Cours : résoudre ax + b = c (carte)', N_AXB, '4-024',
    [carte_v(r"Comment résoudre une équation comme $3x + 5 = 17$ ?",
             [r"En **deux étapes**, en faisant chaque fois la même opération sur les deux membres.",
              r"1) On enlève $b$ des deux membres : $3x + 5 - 5 = 17 - 5$, donc $3x = 12$.",
              r"2) On divise les deux membres par $a$ : $x = \dfrac{12}{3} = 4$.",
              r"On vérifie : $3 \times 4 + 5 = 17$.",
              r"Avec un $a$ négatif, le signe compte : $-2x = 6$ donne $x = \dfrac{6}{-2} = -3$."],
             r"Quelle opération faut-il défaire en premier : « multiplier par $3$ » ou « ajouter $5$ » ?")],
    [], "Carte de cours : enlever b des deux membres, puis diviser par a ; exemple, vérification, a négatif",
    'course', carte=True, delay=30))

ajouter('08-C6-vrai-faux-ax-plus-b-egal-c', modele(
    'Cours : vrai ou faux sur ax + b = c', N_AXB, '4-024',
    [vrai_faux(r"Pour résoudre $3x + 5 = 17$, on peut soustraire $5$ au seul membre de gauche.", False,
               [r"On soustrait $5$ aux **deux** membres : $3x = 12$.",
                r"Changer un seul membre rend l'égalité fausse."],
               r"Que devient l'égalité si on ne change qu'un membre ?"),
     vrai_faux(r"La solution de l'équation $2x + 3 = 4$ est $\dfrac{1}{2}$.", True,
               [r"$2x = 4 - 3 = 1$, puis $x = \dfrac{1}{2}$.",
                r"Vérification : $2 \times \dfrac{1}{2} + 3 = 1 + 3 = 4$."],
               r"Que vaut $2x$ ?"),
     vrai_faux(r"L'équation $-2x = 6$ a pour solution $3$.", False,
               [r"On divise par $-2$, avec son signe : $x = \dfrac{6}{-2} = -3$.",
                r"Vérification : $-2 \times 3 = -6$, pas $6$."],
               r"Par quel nombre faut-il diviser ?")],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False),
    "Vrai ou faux : les deux membres, une solution en fraction, le signe de a", 'course'))

ajouter('09-M2-methode-premiere-etape-ax-plus-b', modele(
    'Méthode : la première étape pour résoudre ax + b = c', N_AXB, '4-024',
    [choix(r"Pour résoudre l'équation ${{a}}x - {{b}} = {{c}}$, on commence par…",
           r'ajouter ${{b}}$ aux deux membres',
           [r'soustraire ${{b}}$ aux deux membres', r'diviser le seul membre de gauche par ${{a}}$',
            r'soustraire ${{a}}$ aux deux membres'],
           [r"On défait d'abord « soustraire ${{b}}$ » : on ajoute ${{b}}$ aux deux membres, ${{a}}x = {{c}} + {{b}}$.",
            r"Puis on divisera les deux membres par ${{a}}$. ${{a}}$ multiplie $x$ : on ne le soustrait pas."],
           r"Quelle opération défait « soustraire ${{b}}$ » ?",
           [('a', '2..9'), ('b', '1..9!a'), ('c', '1..20!a,b')]),
     choix(r"Pour résoudre l'équation ${{b}} - {{a}}x = {{c}}$, on commence par…",
           r'soustraire ${{b}}$ aux deux membres',
           [r'ajouter ${{b}}$ aux deux membres', r'diviser le seul membre de gauche par ${{a}}$',
            r'ajouter ${{a}}$ aux deux membres'],
           [r"On enlève ${{b}}$ des deux membres : $-{{a}}x = {{c}} - {{b}}$.",
            r"Puis on divisera les deux membres par $-{{a}}$, avec son signe."],
           r"Quel nombre est ajouté au terme en $x$ ?",
           [('a', '2..9'), ('b', '10..20'), ('c', '1..9!a')]),
     choix(r"Pour résoudre l'équation $\dfrac{x}{{{a}}} + {{b}} = {{c}}$, on commence par…",
           r'soustraire ${{b}}$ aux deux membres',
           [r'ajouter ${{b}}$ aux deux membres', r'multiplier le seul membre de gauche par ${{a}}$',
            r'soustraire ${{a}}$ aux deux membres'],
           [r"On enlève ${{b}}$ des deux membres : $\dfrac{x}{{{a}}} = {{c}} - {{b}}$.",
            r"Puis on multipliera les deux membres par ${{a}}$."],
           r"Quelle opération défait « ajouter ${{b}}$ » ?",
           [('a', '2..9'), ('b', '1..9!a'), ('c', '10..20')])],
    specs_choix(0, 'Ajouter b', ['soustraire b', 'diviser un seul membre', 'soustraire a'],
                {'a': 4, 'b': 3, 'c': 9})
    + specs_choix(1, 'Soustraire b', ['ajouter b', 'diviser un seul membre', 'ajouter a'],
                  {'a': 2, 'b': 15, 'c': 7})
    + specs_choix(2, 'Soustraire b', ['ajouter b', 'multiplier un seul membre', 'soustraire a'],
                  {'a': 3, 'b': 2, 'c': 11}),
    "Choisir sans calculer la première étape de ax − b = c, b − ax = c, x/a + b = c", 'method', delay=40))

ajouter('10-M3-methode-etapes-ax-plus-b', modele(
    'Méthode : résoudre ax + b = c, les étapes', N_AXB, '4-024',
    [ranger(r"On veut résoudre l'équation $3x + 5 = 17$. Range les étapes dans l'ordre.",
            [r"Soustraire $5$ aux deux membres : $3x = 12$",
             r"Diviser les deux membres par $3$ : $x = 4$",
             r"Vérifier : $3 \times 4 + 5 = 17$",
             r"Conclure : la solution est $4$"],
            [r"On défait d'abord l'addition, puis la multiplication : on soustrait $5$, puis on divise par $3$.",
             r"On vérifie en remplaçant $x$ par $4$, puis on conclut."],
            r"Quelle opération faut-il défaire en premier ?"),
     ranger(r"On veut résoudre l'équation $7 - 2x = 1$. Range les étapes dans l'ordre.",
            [r"Soustraire $7$ aux deux membres : $-2x = -6$",
             r"Diviser les deux membres par $-2$ : $x = 3$",
             r"Vérifier : $7 - 2 \times 3 = 1$",
             r"Conclure : la solution est $3$"],
            [r"On enlève d'abord $7$ des deux membres, puis on divise par $-2$, avec son signe.",
             r"On vérifie en remplaçant $x$ par $3$, puis on conclut."],
            r"Quel nombre faut-il enlever en premier ?")],
    [], "Étapes à ranger pour résoudre ax + b = c : enlever b, diviser par a, vérifier, conclure (a positif,"
    " puis négatif)", 'method', delay=40))

# =============================================================================================
# 4. Résoudre ax + b = cx + d (4-025)
# =============================================================================================

ajouter('11-C7-carte-ax-plus-b-egal-cx-plus-d', modele(
    'Cours : résoudre ax + b = cx + d (carte)', N_AXBC, '4-025',
    [carte_v(r"Comment résoudre une équation comme $5x - 2 = 3x + 8$, où $x$ figure dans les deux membres ?",
             [r"On **regroupe les termes en $x$** dans un membre : on soustrait $3x$ aux deux membres,"
              r" $5x - 3x - 2 = 8$, donc $2x - 2 = 8$.",
              r"On se ramène à $ax + b = c$ : on ajoute $2$ aux deux membres, $2x = 10$, puis on divise par $2$,"
              r" $x = 5$.",
              r"Avec des parenthèses ($3(x - 1) = 2x + 4$), on **développe** d'abord.",
              r"On vérifie dans les **deux** membres : $5 \times 5 - 2 = 23$ et $3 \times 5 + 8 = 23$."],
             r"Que faire pour qu'il n'y ait plus de $x$ dans le membre de droite ?")],
    [], "Carte de cours : regrouper les x, se ramener à ax + b = c, développer d'abord, vérifier dans les deux"
    " membres", 'course', carte=True, delay=30))

ajouter('12-C8-vrai-faux-ax-plus-b-egal-cx-plus-d', modele(
    'Cours : vrai ou faux sur ax + b = cx + d', N_AXBC, '4-025',
    [vrai_faux(r"Dans l'équation $5x - 2 = 3x + 8$, soustraire $3x$ aux deux membres donne $2x - 2 = 8$.", True,
               [r"$5x - 3x - 2 = 3x - 3x + 8$, donc $2x - 2 = 8$ : il n'y a plus de $x$ à droite."],
               r"Que vaut $5x - 3x$ ?"),
     vrai_faux(r"Dans $5x - 2 = 3x + 8$, on peut faire passer $3x$ dans le membre de gauche sans changer son"
               r" signe : $5x + 3x - 2 = 8$.", False,
               [r"« Faire passer » $3x$, c'est soustraire $3x$ aux deux membres : à gauche, on obtient $5x - 3x$.",
                r"Le terme change de signe en changeant de membre."],
               r"Quelle opération fait disparaître $3x$ à droite ?"),
     vrai_faux(r"Pour résoudre $2(x + 3) = x + 1$, on commence par développer $2(x + 3)$.", True,
               [r"$2(x + 3) = 2x + 6$ : l'équation devient $2x + 6 = x + 1$, qu'on résout en regroupant les $x$."],
               r"Que faire des parenthèses ?")],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, True),
    "Vrai ou faux : soustraire cx aux deux membres, le signe en changeant de membre, développer d'abord",
    'course'))

ajouter('13-M4-methode-premiere-etape-ax-plus-b-cx-plus-d', modele(
    'Méthode : la première étape pour résoudre ax + b = cx + d', N_AXBC, '4-025',
    [choix(r"Pour regrouper les termes en $x$ dans le membre de gauche de l'équation"
           r" ${{a}}x - {{b}} = {{c}}x + {{d}}$, on…",
           r'soustrait ${{c}}x$ aux deux membres',
           [r'ajoute ${{c}}x$ aux deux membres', r'soustrait ${{a}}x$ au seul membre de gauche',
            r'soustrait ${{c}}$ aux deux membres'],
           [r"On soustrait ${{c}}x$ aux deux membres : ${{a}}x - {{c}}x - {{b}} = {{d}}$, et il n'y a plus de $x$"
            r" à droite.",
            r"Soustraire ${{c}}$ n'enlève pas ${{c}}x$ : ${{c}}x$ est ${{c}}$ fois $x$."],
           r"Quel terme en $x$ faut-il faire disparaître à droite ?",
           [('a', '5..9'), ('c', '2..4'), ('b', '1..9'), ('d', '1..9')]),
     choix(r"Pour résoudre l'équation ${{k}}(x - {{b}}) = {{c}}x + {{d}}$, on commence par…",
           r'développer ${{k}}(x - {{b}})$',
           [r'soustraire ${{b}}$ aux deux membres', r'ajouter ${{b}}$ aux deux membres',
            r'soustraire ${{k}}$ aux deux membres'],
           [r"On développe d'abord : ${{k}}(x - {{b}}) = {{k}}x - {{eval:k*b}}$.",
            r"Puis on regroupe les termes en $x$ dans un membre."],
           r"Que faire des parenthèses ?",
           [('k', '2..5'), ('b', '1..9!k'), ('c', '2..9!k'), ('d', '1..9')]),
     choix(r"Pour regrouper les termes en $x$ dans le membre de droite de l'équation"
           r" ${{b}} - x = {{c}}x + {{d}}$, on…",
           r'ajoute $x$ aux deux membres',
           [r'soustrait $x$ aux deux membres', r'ajoute $x$ au seul membre de droite',
            r'soustrait ${{c}}x$ aux deux membres'],
           [r"On ajoute $x$ aux deux membres : ${{b}} = {{c}}x + x + {{d}}$, et il n'y a plus de $x$ à gauche.",
            r"Soustraire ${{c}}x$ regrouperait les $x$ à gauche, pas à droite."],
           r"Quelle opération fait disparaître $-x$ à gauche ?",
           [('b', '10..20'), ('c', '2..9'), ('d', '1..9')])],
    specs_choix(0, 'Soustraire cx', ['ajouter cx', 'un seul membre', 'soustraire c'],
                {'a': 7, 'c': 3, 'b': 2, 'd': 6})
    + specs_choix(1, 'Développer', ['soustraire b', 'ajouter b', 'soustraire k'],
                  {'k': 3, 'b': 1, 'c': 2, 'd': 4})
    + specs_choix(2, 'Ajouter x', ['soustraire x', 'un seul membre', 'soustraire cx'],
                  {'b': 12, 'c': 3, 'd': 4}),
    "Choisir sans calculer la première étape : regrouper les x (soustraire cx, ajouter x), développer d'abord",
    'method', delay=40))

ajouter('14-M5-methode-etapes-ax-plus-b-cx-plus-d', modele(
    'Méthode : résoudre ax + b = cx + d, les étapes', N_AXBC, '4-025',
    [ranger(r"On veut résoudre l'équation $5x - 2 = 3x + 8$. Range les étapes dans l'ordre.",
            [r"Soustraire $3x$ aux deux membres : $2x - 2 = 8$",
             r"Ajouter $2$ aux deux membres : $2x = 10$",
             r"Diviser les deux membres par $2$ : $x = 5$",
             r"Vérifier : $5 \times 5 - 2 = 23$ et $3 \times 5 + 8 = 23$"],
            [r"On regroupe d'abord les termes en $x$ dans un membre, puis les nombres dans l'autre, et on divise"
             r" par le coefficient de $x$.",
             r"On vérifie dans les deux membres."],
            r"Que faut-il faire d'abord quand $x$ figure des deux côtés ?"),
     ranger(r"On veut résoudre l'équation $3(x - 1) = 2x + 4$. Range les étapes dans l'ordre.",
            [r"Développer : $3x - 3 = 2x + 4$",
             r"Soustraire $2x$ aux deux membres : $x - 3 = 4$",
             r"Ajouter $3$ aux deux membres : $x = 7$",
             r"Vérifier : $3 \times (7 - 1) = 18$ et $2 \times 7 + 4 = 18$"],
            [r"On développe d'abord, puis on regroupe les termes en $x$, puis les nombres.",
             r"On vérifie dans les deux membres."],
            r"Que faire des parenthèses ?")],
    [], "Étapes à ranger pour résoudre ax + b = cx + d : (développer), regrouper les x, les nombres, diviser,"
    " vérifier", 'method', delay=40))

# =============================================================================================
# 5. Mettre en équation (4-071)
# =============================================================================================

ajouter('15-C9-carte-mettre-en-equation', modele(
    'Cours : mettre un problème en équation (carte)', N_AXBC, '4-071',
    [carte_v(r"Comment résoudre un problème avec une équation ?",
             [r"1) **Choisir l'inconnue** et dire ce qu'elle représente : « $x$ est le nombre de séances ».",
              r"2) **Exprimer** les quantités de l'énoncé en fonction de $x$ : « le tarif A coûte $8x$ euros ».",
              r"3) **Écrire l'équation** qui traduit l'énoncé : $8x = 24 + 5x$.",
              r"4) **Résoudre** l'équation.",
              r"5) **Vérifier** que la solution convient **au problème** (un nombre de séances est un nombre"
              r" entier positif), et dans l'énoncé.",
              r"6) **Conclure** par une phrase qui répond à la question."],
             r"Par quoi commence-t-on, avant d'écrire une équation ?")],
    [], "Carte de cours : choisir l'inconnue, exprimer, écrire l'équation, résoudre, vérifier dans le problème,"
    " conclure", 'course', carte=True, delay=30))

ajouter('16-C10-vrai-faux-mettre-en-equation', modele(
    'Cours : vrai ou faux sur la mise en équation', N_AXBC, '4-071',
    [vrai_faux(r"Quand on met un problème en équation, il faut dire ce que représente l'inconnue $x$.", True,
               [r"« $x$ est le nombre de séances » : sans cette phrase, on ne sait pas ce que l'équation calcule,"
                r" ni ce que veut dire sa solution."],
               r"Comment savoir ce que la solution veut dire ?"),
     vrai_faux(r"$x$ est un nombre de séances de cinéma. L'équation donne $x = 7{,}5$ : la réponse au problème est"
               r" $7{,}5$ séances.", False,
               [r"Un nombre de séances est un nombre entier : $7{,}5$ ne convient pas au problème.",
                r"Il faut revoir l'équation, ou conclure qu'aucun nombre de séances ne répond à la question."],
               r"Peut-on aller $7{,}5$ fois au cinéma ?"),
     vrai_faux(r"Après avoir résolu l'équation d'un problème, on vérifie la réponse dans l'énoncé.", True,
               [r"On vérifie avec les données de l'énoncé, pas seulement dans l'équation : si l'équation est"
                r" fausse, sa solution l'est aussi pour le problème."],
               r"Que se passe-t-il si l'équation a été mal écrite ?")],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, True),
    "Vrai ou faux : dire ce que représente x ; une solution qui ne convient pas au problème ; vérifier dans"
    " l'énoncé", 'course'))

ajouter('17-M6-methode-etapes-mise-en-equation', modele(
    'Méthode : mettre un problème en équation, les étapes', N_AXBC, '4-071',
    [ranger(r"Au cinéma, le tarif A coûte $8~\unit{€}$ la séance ; le tarif B coûte une carte de $24~\unit{€}$,"
            r" puis $5~\unit{€}$ la séance. On cherche pour combien de séances les deux tarifs coûtent le même prix."
            r" Range les étapes dans l'ordre.",
            [r"Choisir l'inconnue : $x$ est le nombre de séances",
             r"Exprimer chaque prix en fonction de $x$ : $8x$ et $24 + 5x$",
             r"Écrire l'équation : $8x = 24 + 5x$",
             r"Résoudre : $3x = 24$, donc $x = 8$",
             r"Vérifier et conclure : $8 \times 8 = 64$ et $24 + 5 \times 8 = 64$ ; pour $8$ séances, les deux"
             r" tarifs coûtent $64~\unit{€}$"],
            [r"On choisit l'inconnue, on exprime les quantités, on écrit l'équation, on la résout, puis on vérifie"
             r" dans l'énoncé et on conclut."],
            r"Que faut-il connaître avant d'exprimer les prix ?")],
    [], "Étapes à ranger pour mettre un problème de tarifs en équation : inconnue, expressions, équation,"
    " résolution, vérification et conclusion", 'method', delay=40))

ajouter('18-M7-methode-exprimer-en-fonction-de-x', modele(
    'Méthode : exprimer une quantité en fonction de x', N_AXBC, '4-071',
    [choix(r"Un rectangle a une largeur de $x~\unit{cm}$. Sa longueur dépasse sa largeur de ${{n}}~\unit{cm}$."
           r" Sa longueur, en $\unit{cm}$, est…",
           r'$x + {{n}}$', [r'${{n}}x$', r'$x - {{n}}$', r'${{n}}$'],
           [r"« Dépasser de ${{n}}$ », c'est avoir ${{n}}$ de plus : la longueur est $x + {{n}}$.",
            r"${{n}}x$ serait ${{n}}$ fois la largeur ; $x - {{n}}$ serait plus court que la largeur."],
           r"La longueur est-elle plus grande ou plus petite que la largeur ? De combien ?",
           [('n', '2..9')]),
     choix(r"Léa a ${{n}}$ ans aujourd'hui. Dans $x$ ans, elle aura…",
           r'${{n}} + x$ ans', [r'${{n}}x$ ans', r'${{n}} - x$ ans', r'$x$ ans'],
           [r"Dans $x$ ans, son âge aura augmenté de $x$ : ${{n}} + x$ ans.",
            r"${{n}} - x$ était son âge il y a $x$ ans."],
           r"Son âge augmente-t-il ou diminue-t-il ? De combien ?",
           [('n', '10..15')])],
    specs_choix(0, 'x + n', ['n fois x', 'x − n', 'n seul'], {'n': 3})
    + specs_choix(1, 'n + x', ['n fois x', 'n − x', 'x seul'], {'n': 12}),
    "Choisir sans calculer l'expression d'une quantité en fonction de x : longueur qui dépasse la largeur, âge"
    " dans x ans", 'method', delay=40))

# =============================================================================================
# 6. Tableur et programme (4-026)
# =============================================================================================


def feuille(f_b, f_c, b, c):
    """Feuille de calcul verticale : x de 0 à 8 en colonne A, les deux membres en B et C."""
    lignes = ['|   | A | B | C |', '|---|---|---|---|', f'| 1 | $x$ | ${f_b}$ | ${f_c}$ |']
    for x in range(9):
        lignes.append(f'| {x + 2} | ${x}$ | ${b(x)}$ | ${c(x)}$ |')
    return '\n'.join(lignes)


T1_ENONCE = r"On cherche la solution de l'équation ${eq}$ avec un tableur. En colonne B, on calcule le membre" \
            r" de gauche ; en colonne C, le membre de droite."

T1_V0 = {
    'statement': T1_ENONCE.format(eq='2x + 9 = 5x - 3') + '\n\n'
    + feuille('2x + 9', '5x - 3', lambda x: 2 * x + 9, lambda x: 5 * x - 3)
    + "\n\nLa solution de l'équation est $x = ?$.",
    'variables': [], 'conditions': [],
    'blanks': [{'expectedAnswer': '4', 'expectedErrors': [
        erreur(17, "$17$ est la valeur des deux membres : la solution est la valeur de $x$ sur cette ligne.",
               'la valeur commune des deux membres'),
        erreur(6, "$6$ est le numéro de la ligne de la feuille : lis la valeur de $x$ dans la colonne A.",
               'le numéro de la ligne'),
        erreur(5, "Pour cette valeur de $x$, les deux colonnes ne sont pas égales : regarde la ligne où B et C"
                  " donnent le même nombre.", 'la valeur de x suivante')]}],
    'correction': {'steps': [r"Sur la ligne $6$, B et C donnent tous deux $17$ : pour $x = 4$,"
                             r" $2 \times 4 + 9 = 17$ et $5 \times 4 - 3 = 17$.",
                             r"La solution est $x = " + PRIM + '{4}$.']},
    'hint': "Cherche la ligne où les colonnes B et C affichent le même nombre."}

T1_V1 = {
    'statement': T1_ENONCE.format(eq='3x + 4 = 5x - 5') + '\n\n'
    + feuille('3x + 4', '5x - 5', lambda x: 3 * x + 4, lambda x: 5 * x - 5)
    + "\n\nAucune ligne ne donne deux nombres égaux. La solution est comprise entre $?$ et $?$.",
    'variables': [], 'conditions': [],
    'blanks': [
        {'expectedAnswer': '4', 'expectedErrors': [
            erreur(5, "Tu as échangé les deux nombres : écris d'abord le plus petit.", 'les bornes échangées'),
            erreur(3, "Pour $x = 3$, B est encore plus grand que C, comme pour $x = 4$ : cherche les deux lignes"
                      " entre lesquelles l'ordre de B et C change.", "l'encadrement décalé d'une ligne"),
            erreur(16, "$16$ est une valeur de la colonne B : la solution est une valeur de $x$, lue dans la"
                       " colonne A.", 'une valeur de la colonne B')]},
        {'expectedAnswer': '5', 'expectedErrors': [
            erreur(4, "Tu as échangé les deux nombres : écris le plus grand en second.", 'les bornes échangées'),
            erreur(6, "Pour $x = 6$, C est déjà plus grand que B, comme pour $x = 5$ : cherche les deux lignes"
                      " entre lesquelles l'ordre de B et C change.", "l'encadrement décalé d'une ligne"),
            erreur(20, "$20$ est une valeur de la colonne C : la solution est une valeur de $x$, lue dans la"
                       " colonne A.", 'une valeur de la colonne C')]}],
    'correction': {'steps': [r"Pour $x = 4$, B vaut $16$ et C vaut $15$ : le membre de gauche est le plus grand.",
                             r"Pour $x = 5$, B vaut $19$ et C vaut $20$ : c'est le membre de droite.",
                             r"Les deux membres sont égaux entre les deux : la solution est comprise entre "
                             r"$" + PRIM + r"{4}$ et $" + PRIM + r"{5}$."]},
    'hint': "Compare B et C sur chaque ligne : où le plus grand des deux change-t-il ?"}

T1_SPECS = [spec('Juste', 0, ['4'], 'correct')] + specs_cases(0, ['4'], 0, T1_V0['blanks'][0]['expectedErrors'])
T1_SPECS += [spec('Juste', 1, ['4', '5'], 'correct')]
T1_SPECS += specs_cases(1, ['4', '5'], 0, T1_V1['blanks'][0]['expectedErrors'])
T1_SPECS += specs_cases(1, ['4', '5'], 1, T1_V1['blanks'][1]['expectedErrors'])

ajouter('19-T1-tableur-chercher-la-solution', modele(
    'Tableur : chercher la solution d\'une équation', N_EQ, '4-026', [T1_V0, T1_V1], T1_SPECS,
    "Lire une feuille de tableur (x de 0 à 8, les deux membres en colonnes) : la solution entière, puis les deux"
    " entiers qui encadrent une solution non entière (erreurs : valeur des membres, numéro de ligne, ligne"
    " décalée, bornes échangées)", delay=90))

ajouter('20-T2-tableur-la-formule', modele(
    'Tableur : la formule pour tester une équation', N_EQ, '4-026',
    [choix(r"Dans une feuille de calcul, la valeur de $x$ est dans la cellule A2. Pour calculer $3x + 5$ dans la"
           r" cellule B2, on écrit la formule…",
           r'`=3*A2+5`', [r'`=3A2+5`', r'`=3*x+5`', r'`3*A2+5`'],
           [r"Une formule commence par `=`, désigne $x$ par sa cellule `A2`, et écrit la multiplication avec `*`.",
            r"`=3A2+5` oublie le `*` ; `=3*x+5` : le tableur ne connaît pas $x$ ; sans `=`, le tableur affiche le"
            r" texte sans calculer."],
           r"Comment le tableur sait-il où est $x$ ? Par quoi commence une formule ?"),
     choix(r"Dans une feuille de calcul, B2 contient le membre de gauche d'une équation et C2 le membre de droite."
           r" Pour calculer l'écart entre les deux membres dans la cellule D2, on écrit la formule…",
           r'`=B2-C2`', [r'`=B2=C2`', r'`=B-C`', r'`=C2+B2`'],
           [r"L'écart est la différence des deux membres : `=B2-C2`. Il vaut $0$ pour la solution.",
            r"`=B-C` ne désigne aucune cellule ; `=C2+B2` est une somme."],
           r"Quelle opération donne l'écart entre deux nombres ?")],
    specs_choix(0, '=3*A2+5', ['sans *', 'x au lieu de A2', 'sans ='])
    + specs_choix(1, '=B2-C2', ['= au lieu de -', 'sans numéro de ligne', 'une somme']),
    "Choisir la formule de tableur : un membre en fonction de la cellule de x, l'écart entre les deux membres",
    delay=40))

AL_PROGRAMME = ("```\nx prend la valeur 0\ntant que {cond}\n    x prend la valeur x + 1\n"
                "fin tant que\ndire x\n```")

AL1_V0 = {
    'statement': r"Voici un programme :" + '\n\n' + AL_PROGRAMME.format(cond='2 × x + 9 ≠ 5 × x − 3')
    + "\n\nLe programme dit $?$.",
    'variables': [], 'conditions': [],
    'blanks': [{'expectedAnswer': '4', 'expectedErrors': [
        erreur(17, "$17$ est la valeur des deux membres quand ils sont égaux : le programme dit $x$.",
               'la valeur commune des deux membres'),
        erreur(5, "Tu as fait un tour de trop : la boucle s'arrête dès que les deux membres sont égaux, sans ajouter"
                  " $1$ à $x$.", 'un tour de trop'),
        erreur(3, "Pour cette valeur de $x$, l'égalité est encore fausse : le programme fait un tour de plus.",
               'un tour de moins')]}],
    'correction': {'steps': [r"$x = 0$ : $9 \neq -3$ ; $x = 1$ : $11 \neq 2$ ; $x = 2$ : $13 \neq 7$ ;"
                             r" $x = 3$ : $15 \neq 12$.",
                             r"$x = 4$ : $17 = 17$, la boucle s'arrête et le programme dit $" + PRIM + '{4}$.']},
    'hint': "Fais tourner le programme : calcule les deux membres pour x = 0, puis 1, puis 2…"}

AL1_V1 = choix(r"Voici un programme :" + '\n\n' + AL_PROGRAMME.format(cond='3 × x + 4 ≠ x + 10')
               + "\n\nCe programme cherche…",
               r"la solution de l'équation $3x + 4 = x + 10$, en essayant $0$, $1$, $2$…",
               [r"la valeur des deux membres de l'équation $3x + 4 = x + 10$",
                r"le nombre de solutions de l'équation $3x + 4 = x + 10$",
                r"la plus grande valeur de $3x + 4$"],
               [r"Le programme essaie $x = 0$, $1$, $2$… et s'arrête dès que $3x + 4 = x + 10$ : il dit"
                r" alors $x$, une solution de l'équation ($3$ ici).",
                r"Il dit $x$, pas la valeur des membres ; il s'arrête à la première solution trouvée."],
               r"Que vaut $x$ quand la boucle s'arrête ?")

ajouter('21-AL1-programme-cherche-solution', modele(
    'Algorithme : un programme qui cherche la solution d\'une équation', N_EQ, '4-026', [AL1_V0, AL1_V1],
    [spec('Juste', 0, ['4'], 'correct')] + specs_cases(0, ['4'], 0, AL1_V0['blanks'][0]['expectedErrors'])
    + specs_choix(1, 'La solution', ['la valeur des membres', 'le nombre de solutions', 'la plus grande valeur']),
    "Faire tourner un programme qui essaie x = 0, 1, 2… jusqu'à l'égalité (erreurs : valeur des membres, un tour"
    " de trop, un de moins), puis dire ce qu'il cherche", 'algorithm', delay=90))

ajouter('22-AL2-programme-a-completer', modele(
    'Algorithme : compléter un programme qui cherche une solution', N_EQ, '4-026',
    [choix(r"Ce programme doit chercher la solution de l'équation $2x + 9 = 5x$ :" + '\n\n'
           + AL_PROGRAMME.format(cond='…') + "\n\nOn remplace « … » par…",
           r'`2 × x + 9 ≠ 5 × x`', [r'`2 × x + 9 ≠ 0`', r'`x ≠ 5 × x`', r'`2 × x + 9 < 5 × x`'],
           [r"La boucle doit tourner tant que les deux membres sont différents : `2 × x + 9 ≠ 5 × x`. Elle s'arrête"
            r" dès qu'ils sont égaux.",
            r"Avec `<`, elle s'arrêterait dès $x = 0$, car $9 < 0$ est faux."],
           r"Quand le programme doit-il s'arrêter ?"),
     choix(r"La solution de l'équation $2x + 1 = 4x - 6$ est $3{,}5$. Ce programme ne la trouve pas :" + '\n\n'
           + AL_PROGRAMME.format(cond='2 × x + 1 ≠ 4 × x − 6')
           + "\n\nPour qu'il la trouve, on remplace « x prend la valeur x + 1 » par…",
           r'`x prend la valeur x + 0,1`',
           [r'`x prend la valeur x × 0,1`', r'`x prend la valeur 0,1`', r'`x prend la valeur x + 10`'],
           [r"Avec un pas de $1$, $x$ prend les valeurs $0$, $1$, $2$… et passe de $3$ à $4$ sans s'arrêter à"
            r" $3{,}5$.",
            r"Avec un pas de $0{,}1$, $x$ prend aussi les valeurs $3{,}4$ puis $3{,}5$, où la boucle s'arrête."],
           r"Quelles valeurs $x$ prend-il avec un pas de $1$ ?")],
    specs_choix(0, 'La condition d\'égalité', ['second membre nul', 'x à gauche', 'une inégalité'])
    + specs_choix(1, 'Pas de 0,1', ['multiplier', 'valeur fixe', 'pas de 10']),
    "Compléter un programme qui cherche une solution : la condition d'arrêt, le pas pour une solution non"
    " entière", 'algorithm', delay=60))

# Ordre affiché des étapes à ranger sous le tirage des specs (ranger-attendus.ts), par modèle et variation.
ORDRES = {'M3': {0: ['3', '0', '1', '2'], 1: ['3', '0', '1', '2']},
          'M5': {0: ['3', '0', '1', '2'], 1: ['3', '0', '1', '2']},
          'M6': {0: ['4', '0', '1', '2', '3']}}


def poser_specs_ranger():
    for nom, mod in MODELES:
        cle = nom.split('-')[1]
        if cle in ORDRES:
            mod['testSpecs'] = []
            for vi, ordre in sorted(ORDRES[cle].items()):
                mod['testSpecs'] += specs_ranger(vi, ordre)


def verifier():
    soucis = 0
    for nom, mod in MODELES:
        for vi, v in enumerate(mod['variations']):
            for ci, b in enumerate(v.get('blanks', [])):
                vals = [x['answer'] for x in b.get('expectedErrors', [])]
                if b['expectedAnswer'] in vals or len(set(vals)) < len(vals):
                    soucis += 1
                    print('SOUCI', nom, vi, ci, b['expectedAnswer'], vals)
    print('soucis :', soucis)
    return soucis


def sans_barre(x):
    """`\\'` des chaînes brutes → apostrophe simple ; `\\n` littéral des chaînes brutes → saut de ligne."""
    if isinstance(x, str):
        return x.replace("\\'", "'")
    if isinstance(x, list):
        return [sans_barre(y) for y in x]
    if isinstance(x, dict):
        return {k: sans_barre(v) for k, v in x.items()}
    return x


def ecrire(dossier, nom, mod):
    mod = sans_barre(mod)
    os.makedirs(dossier, exist_ok=True)
    chemin = os.path.join(dossier, nom + '.json')
    if os.path.exists(chemin):
        ancien = json.load(open(chemin, encoding='utf-8'))
        if 'id' in ancien:
            mod = {'id': ancien['id'], **mod}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(mod, f, ensure_ascii=False, indent=2)
        f.write('\n')


if __name__ == '__main__':
    if verifier():
        sys.exit(1)
    if '--verifier' in sys.argv:
        sys.exit(0)
    poser_specs_ranger()
    for nom, mod in MODELES:
        ecrire(sys.argv[1], nom, mod)
    print(len(MODELES), 'modèles écrits dans', sys.argv[1])
