"""Écrit les 15 modèles neufs du chantier series-5e-equations (5e, « Trouver le nombre inconnu : les équations »)
dans le dossier donné (scripts/questions/5e-series-equations).

Phase 0 validée par David le 2026-12-21 : docs/wip/series-5e-equations-progress.md, section
« Lot des modèles : phase 0 ».

Formes (comme le lot series-4e-equations) :
- Cours : cartes à retourner (C1, C3, C5, C7 : `courseCard`, modèles à part, non évaluables) et vrai/faux
  (`melanger: non`, Vrai = 0, Faux = 1). Intention `course`.
- Méthodes : choix SIMPLE de la démarche, sans calcul (bonne proposition écrite en premier, index 0,
  options mélangées) ; M3 : étapes à ranger. Intention `method`.
- A1 : choix simple ; A2 : une case, consigne commune `Résous.` ; P1, P2 : l'équation (choix) puis la solution
  (case à écrire). Trois erreurs prévues par case à écrire.
Un coup de pouce par variation, qui ne donne jamais la réponse. Variables sans `e` ni `i`.

Rangement : les 5 points sont sur la notion « Équations : premier degré » ; chaque modèle va sur le nœud de son
groupe, enfant de cette notion.

Usage : python3 docs/wip/questions/series-5e-equations.py scripts/questions/5e-series-equations
        python3 docs/wip/questions/series-5e-equations.py --verifier
"""
import json
import os
import sys
from fractions import Fraction as Fr

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_EQ = 'Algèbre > Équations : premier degré'
N_XBC = 'Algèbre > Équations : premier degré > ax + b = c'
N_AX = 'Algèbre > Équations : premier degré > ax = b'
N_MEQ = 'Algèbre > Équations : premier degré'  # sous-nœud « mettre en équation » archivé (2026-10-10)
PRIM = r'\textcolor{{{color:primary}}}'


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if message:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def modele(title, noeud, point, variations, specs, description, intent=None, carte=False, delay=20,
           consigne=None, shared=None):
    options = {}
    if intent:
        options['intent'] = intent
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title, 'description': description,
         'grades': ['5'], 'level': 1, 'delay': delay, 'status': 'draft', 'options': options,
         'shared': shared or {}, 'variations': variations, 'testSpecs': specs}
    if consigne:
        m['exerciseInstruction'] = consigne
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def tirage(v, variables, conditions):
    if variables:
        v['variables'] = [{'name': n, 'expression': x} for n, x in variables]
    if conditions:
        v['conditions'] = conditions
    return v


def bloc_choix(bonne, autres):
    return '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix simple, mélangée : la bonne réponse est écrite en premier (index 0)."""
    return tirage({'statement': enonce + bloc_choix(bonne, autres), 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps},
                   'hint': hint}, variables, conditions)


def vrai_faux(affirmation, vrai, steps, hint, variables=None, conditions=None):
    return tirage({'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
                   'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]}, 'hint': hint},
                  variables, conditions)


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + x + '\n' for x in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, x in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + x, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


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


MODELES = []


def ajouter(nom, mod):
    MODELES.append((nom, mod))


def tape(q):
    q = Fr(q)
    if q.denominator == 1:
        return str(q.numerator)
    return ('-' if q < 0 else '') + r'\frac{' + str(abs(q.numerator)) + '}{' + str(q.denominator) + '}'


# Cases à écrire : (nom du modèle, variation, index de la case, tirages, expression juste, erreurs en expressions)
# vérifiées sur TOUS les tirages par verifier_cases().
CASES = []


def R(a, b):
    return list(range(a, b + 1))


# =============================================================================================
# 1. Inconnue et solution (5-043)
# =============================================================================================

ajouter('01-C1-carte-equation-inconnue-solution', modele(
    'Cours : équation, inconnue et solution (carte)', N_EQ, '5-043',
    [carte_v(r"Qu'est-ce qu'une **équation** ? Et une **solution** ?",
             [r"Une **équation** est une égalité où une lettre, souvent $x$, désigne un nombre qu'on ne connaît pas"
              r" encore : l'**inconnue**.",
              r"De part et d'autre du signe $=$, on lit les deux **membres** de l'équation.",
              r"Une **solution** est un nombre qui, mis à la place de $x$, rend l'égalité **vraie**.",
              r"Exemple : $7$ est solution de $x + 5 = 12$, car $7 + 5 = 12$ ; $6$ ne l'est pas, car"
              r" $6 + 5 = 11$.",
              r"Pour tester un nombre, on le met à la place de $x$, on calcule, puis on compare les deux membres."],
             r"Que représente la lettre $x$ dans $x + 5 = 12$ ?")],
    [], "Carte de cours : équation, inconnue, membres, solution ; tester un nombre", 'course', carte=True,
    delay=30))

ajouter('02-C2-vrai-faux-inconnue-solution', modele(
    'Cours : vrai ou faux sur l\'inconnue et la solution', N_EQ, '5-043',
    [vrai_faux(r"Dans l'équation $x + 5 = 12$, la lettre $x$ désigne un nombre qu'on cherche.", True,
               [r"$x$ est l'**inconnue** : c'est le nombre qui rend l'égalité vraie, ici $7$."],
               r"La lettre $x$ a-t-elle déjà une valeur connue ?"),
     vrai_faux(r"Le nombre ${{s}}$ est solution de l'équation ${{a}}x = {{eval:a*s}}$.", True,
               [r"${{a}} \times {{s}} = {{eval:a*s}}$ : l'égalité est vraie pour $x = {{s}}$.",
                r"${{s}}$ est donc solution."],
               r"Remplace $x$ par ${{s}}$ et calcule ${{a}} \times {{s}}$.",
               [('a', '2..9'), ('s', '2..9')]),
     vrai_faux(r"Le nombre ${{eval:c+b}}$ est solution de l'équation $x + {{b}} = {{c}}$.", False,
               [r"${{eval:c+b}} + {{b}} = {{eval:c+2*b}}$, et non ${{c}}$ : l'égalité est fausse.",
                r"La solution est ${{c}} - {{b}} = {{eval:c-b}}$ : on enlève ${{b}}$, on n'ajoute pas."],
               r"Remplace $x$ par ${{eval:c+b}}$ et calcule le membre de gauche.",
               [('b', '2..9'), ('c', '12..30')]),
     vrai_faux(r"Dans l'équation ${{a}}x = {{eval:a*s}}$, la solution est ${{a}}$.", False,
               [r"${{a}}x$ veut dire ${{a}} \times x$ : ${{a}}$ est le nombre qui multiplie $x$, pas $x$.",
                r"Avec $x = {{a}}$, on obtient ${{a}} \times {{a}} = {{eval:a*a}}$, et non ${{eval:a*s}}$ :"
                r" la solution est ${{eval:a*s}} \div {{a}} = {{s}}$."],
               r"Que veut dire ${{a}}x$ ?",
               [('a', '2..9'), ('s', '2..9!a')])],
    specs_vf(0, True) + specs_vf(1, True, {'a': 4, 's': 3}) + specs_vf(2, False, {'b': 5, 'c': 20})
    + specs_vf(3, False, {'a': 3, 's': 7}),
    "Vrai ou faux : x est un nombre cherché ; tester une solution de ax = c ; c + b n'est pas solution de"
    " x + b = c ; le nombre devant x n'est pas la solution", 'course'))

ajouter('03-A1-trouver-la-solution', modele(
    'Trouver la solution d\'une équation parmi quatre nombres', N_EQ, '5-043',
    [choix("Un seul de ces nombres est solution de cette équation :\n\n$$x + {{b}} = {{eval:s+b}}$$"
           "\n\nLe nombre solution est…",
           r'${{s}}$', [r'${{eval:s+2*b}}$', r'${{eval:s+b}}$', r'${{b}}$'],
           [r"On remplace $x$ par chaque nombre : ${{s}} + {{b}} = {{eval:s+b}}$, le membre de droite.",
            r"${{eval:s+2*b}}$, c'est ${{eval:s+b}} + {{b}}$ : on a ajouté ${{b}}$ au lieu de l'enlever ;"
            r" ${{eval:s+b}}$ et ${{b}}$ sont des nombres de l'équation, pas sa solution."],
           r"Remplace $x$ par chaque nombre, et calcule.",
           [('b', '2..9'), ('s', '2..20')], ['s!=b']),
     choix("Un seul de ces nombres est solution de cette équation :\n\n$$x - {{b}} = {{c}}$$"
           "\n\nLe nombre solution est…",
           r'${{eval:b+c}}$', [r'${{eval:c-b}}$', r'${{c}}$', r'${{eval:b-c}}$'],
           [r"On remplace $x$ par chaque nombre : ${{eval:b+c}} - {{b}} = {{c}}$, le membre de droite.",
            r"${{eval:c-b}}$ et ${{eval:b-c}}$ viennent d'une soustraction : pour défaire « enlever ${{b}}$ », on"
            r" ajoute ${{b}}$."],
           r"Remplace $x$ par chaque nombre, et calcule.",
           [('b', '2..9'), ('c', '2..15')], ['c!=b', 'b!=2*c']),
     choix("Un seul de ces nombres est solution de cette équation :\n\n$${{a}}x = {{eval:a*s}}$$"
           "\n\nLe nombre solution est…",
           r'${{s}}$', [r'${{eval:a*s-a}}$', r'${{eval:a*a*s}}$', r'${{a}}$'],
           [r"On remplace $x$ par chaque nombre : ${{a}} \times {{s}} = {{eval:a*s}}$, le membre de droite.",
            r"${{eval:a*s-a}}$ vient d'une soustraction et ${{eval:a*a*s}}$ d'une multiplication : pour défaire"
            r" « multiplier par ${{a}}$ », on divise par ${{a}}$. ${{a}}$ est le nombre qui multiplie $x$."],
           r"Remplace $x$ par chaque nombre : que vaut ${{a}} \times x$ ?",
           [('a', '2..9'), ('s', '3..9')], ['a!=s'])],
    specs_choix(0, 'La solution', ['c + b', 'le second membre', 'b'], {'b': 4, 's': 9})
    + specs_choix(1, 'La solution', ['c − b', 'le second membre', 'b − c'], {'b': 7, 'c': 5})
    + specs_choix(2, 'La solution', ['c − a', 'c × a', 'a'], {'a': 4, 's': 6}),
    "Choisir parmi quatre nombres la solution de x + b = c, x − b = c, ax = c (pièges : l'opération non inversée,"
    " un nombre de l'équation)", delay=40))

# =============================================================================================
# 2. Résoudre x + b = c (5-045)
# =============================================================================================

ajouter('04-C3-carte-x-plus-b', modele(
    'Cours : résoudre x + b = c (carte)', N_XBC, '5-045',
    [carte_v(r"Comment résoudre une équation comme $x + 7 = 12$ ?",
             [r"On cherche le nombre auquel on ajoute $7$ pour obtenir $12$.",
              r"L'opération inverse de « ajouter $7$ » est « soustraire $7$ » : $x = 12 - 7$, donc $x = 5$.",
              r"De même, $x - 4 = 9$ : l'opération inverse de « soustraire $4$ » est « ajouter $4$ » :"
              r" $x = 9 + 4$, donc $x = 13$.",
              r"On vérifie en remplaçant $x$ : $5 + 7 = 12$."],
             r"Quelle opération défait « ajouter $7$ » ?")],
    [], "Carte de cours : l'opération inverse de l'addition et de la soustraction ; x + 7 = 12, x − 4 = 9 ;"
    " vérifier", 'course', carte=True, delay=30))

ajouter('05-C4-vrai-faux-x-plus-b', modele(
    'Cours : vrai ou faux sur x + b = c', N_XBC, '5-045',
    [vrai_faux(r"$x + 8 = 15$, donc $x = 15 + 8$.", False,
               [r"On défait « ajouter $8$ » en soustrayant $8$ : $x = 15 - 8 = 7$.",
                r"Vérification : $7 + 8 = 15$ ; avec $23$, on aurait $23 + 8 = 31$."],
               r"Quelle opération défait « ajouter $8$ » ?"),
     vrai_faux(r"$x - 6 = 10$, donc $x = 10 + 6$.", True,
               [r"On défait « soustraire $6$ » en ajoutant $6$ : $x = 16$.",
                r"Vérification : $16 - 6 = 10$."],
               r"Quelle opération défait « soustraire $6$ » ?"),
     vrai_faux(r"L'équation $9 + x = 4$ n'a pas de solution.", False,
               [r"$x = 4 - 9 = -5$ : la solution est un nombre négatif.",
                r"Vérification : $9 + (-5) = 4$."],
               r"Pense aux nombres relatifs : que vaut $4 - 9$ ?")],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False),
    "Vrai ou faux : soustraire pour défaire une addition, ajouter pour défaire une soustraction, une solution"
    " négative", 'course'))

ajouter('06-M1-methode-operation-inverse-x-plus-b', modele(
    'Méthode : l\'opération inverse pour résoudre x + b = c', N_XBC, '5-045',
    [choix(r"Pour résoudre l'équation $x + {{b}} = {{c}}$, on calcule…",
           r'${{c}} - {{b}}$', [r'${{c}} + {{b}}$', r'${{b}} - {{c}}$', r'${{c}} \div {{b}}$'],
           [r"On cherche le nombre auquel on ajoute ${{b}}$ pour obtenir ${{c}}$ : on défait « ajouter ${{b}}$ »"
            r" en soustrayant ${{b}}$, donc $x = {{c}} - {{b}}$."],
           r"Quelle opération défait « ajouter ${{b}}$ » ?",
           [('b', '2..9'), ('c', '12..30')]),
     choix(r"Pour résoudre l'équation $x - {{b}} = {{c}}$, on calcule…",
           r'${{c}} + {{b}}$', [r'${{c}} - {{b}}$', r'${{b}} - {{c}}$', r'${{c}} \times {{b}}$'],
           [r"On cherche le nombre auquel on enlève ${{b}}$ pour obtenir ${{c}}$ : on défait « soustraire ${{b}}$ »"
            r" en ajoutant ${{b}}$, donc $x = {{c}} + {{b}}$."],
           r"Quelle opération défait « soustraire ${{b}}$ » ?",
           [('b', '2..9'), ('c', '10..30')]),
     choix(r"Pour résoudre l'équation ${{b}} + x = {{c}}$, on calcule…",
           r'${{c}} - {{b}}$', [r'${{c}} + {{b}}$', r'${{b}} - {{c}}$', r'${{b}} \times {{c}}$'],
           [r"${{b}} + x$ et $x + {{b}}$ sont égaux : on soustrait encore ${{b}}$, donc $x = {{c}} - {{b}}$.",
            r"Que $x$ soit écrit à gauche ou à droite de ${{b}}$ ne change pas l'opération."],
           r"${{b}} + x$, est-ce la même chose que $x + {{b}}$ ?",
           [('b', '2..9'), ('c', '12..30')])],
    specs_choix(0, 'c − b', ['c + b', 'b − c', 'c ÷ b'], {'b': 5, 'c': 20})
    + specs_choix(1, 'c + b', ['c − b', 'b − c', 'c × b'], {'b': 5, 'c': 20})
    + specs_choix(2, 'c − b', ['c + b', 'b − c', 'b × c'], {'b': 5, 'c': 20}),
    "Choisir sans calculer l'opération inverse qui résout x + b = c, x − b = c, b + x = c", 'method', delay=30))

# =============================================================================================
# 3. Résoudre ax = c (5-126)
# =============================================================================================

ajouter('07-C5-carte-ax-egal-c', modele(
    'Cours : résoudre ax = c (carte)', N_AX, '5-126',
    [carte_v(r"Comment résoudre une équation comme $3x = 12$ ?",
             [r"$3x$ veut dire $3 \times x$ : on cherche le nombre qu'on multiplie par $3$ pour obtenir $12$.",
              r"L'opération inverse de « multiplier par $3$ » est « diviser par $3$ » : $x = 12 \div 3$, donc"
              r" $x = 4$.",
              r"De même, $x \div 5 = 2$ : l'opération inverse de « diviser par $5$ » est « multiplier par $5$ » :"
              r" $x = 2 \times 5 = 10$.",
              r"Quand la division ne tombe pas juste, la solution est un quotient : $3x = 7$, donc"
              r" $x = \dfrac{7}{3}$, car $3 \times \dfrac{7}{3} = 7$."],
             r"Quelle opération défait « multiplier par $3$ » ?")],
    [], "Carte de cours : 3x = 3 × x ; l'opération inverse de la multiplication et de la division ; une solution"
    " en fraction", 'course', carte=True, delay=30))

ajouter('08-C6-vrai-faux-ax-egal-c', modele(
    'Cours : vrai ou faux sur ax = c', N_AX, '5-126',
    [vrai_faux(r"$4x = 20$, donc $x = 20 - 4$.", False,
               [r"$4x$ veut dire $4 \times x$ : on défait « multiplier par $4$ » en divisant par $4$,"
                r" $x = 20 \div 4 = 5$.",
                r"Vérification : $4 \times 5 = 20$ ; avec $16$, on aurait $4 \times 16 = 64$."],
               r"Que veut dire $4x$ ?"),
     vrai_faux(r"L'équation $3x = 7$ a pour solution $\dfrac{7}{3}$.", True,
               [r"$x = 7 \div 3 = \dfrac{7}{3}$ : la division ne tombe pas juste, la solution s'écrit en fraction.",
                r"Vérification : $3 \times \dfrac{7}{3} = 7$."],
               r"Par quoi faut-il diviser $7$ ?"),
     vrai_faux(r"$x \div 2 = 6$, donc $x = 3$.", False,
               [r"On défait « diviser par $2$ » en multipliant par $2$ : $x = 6 \times 2 = 12$.",
                r"Vérification : $12 \div 2 = 6$ ; avec $3$, on aurait $3 \div 2 = 1{,}5$."],
               r"Quelle opération défait « diviser par $2$ » ?")],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False),
    "Vrai ou faux : diviser pour défaire une multiplication, une solution en fraction, multiplier pour défaire"
    " une division", 'course'))

ajouter('09-M2-methode-operation-inverse-ax', modele(
    'Méthode : l\'opération inverse pour résoudre ax = c', N_AX, '5-126',
    [choix(r"Pour résoudre l'équation ${{a}}x = {{c}}$, on calcule…",
           r'${{c}} \div {{a}}$', [r'${{c}} - {{a}}$', r'${{c}} \times {{a}}$', r'${{a}} \div {{c}}$'],
           [r"${{a}}x$ veut dire ${{a}} \times x$ : on défait « multiplier par ${{a}}$ » en divisant par ${{a}}$,"
            r" donc $x = {{c}} \div {{a}}$."],
           r"Que veut dire ${{a}}x$ ? Quelle opération la défait ?",
           [('a', '2..9'), ('c', '10..60')]),
     choix(r"Pour résoudre l'équation $x \div {{a}} = {{c}}$, on calcule…",
           r'${{c}} \times {{a}}$', [r'${{c}} \div {{a}}$', r'${{c}} - {{a}}$', r'${{a}} \div {{c}}$'],
           [r"On cherche le nombre qu'on divise par ${{a}}$ pour obtenir ${{c}}$ : on défait « diviser par ${{a}}$ »"
            r" en multipliant par ${{a}}$, donc $x = {{c}} \times {{a}}$."],
           r"Quelle opération défait « diviser par ${{a}}$ » ?",
           [('a', '2..9'), ('c', '2..12')]),
     choix(r"Pour résoudre l'équation $x \times {{a}} = {{c}}$, on calcule…",
           r'${{c}} \div {{a}}$', [r'${{a}} \div {{c}}$', r'${{c}} \times {{a}}$', r'${{c}} - {{a}}$'],
           [r"$x \times {{a}}$ et ${{a}}x$ sont égaux : on divise ${{c}}$ par ${{a}}$, donc $x = {{c}} \div {{a}}$.",
            r"${{a}} \div {{c}}$ est le quotient dans l'autre sens : un autre nombre."],
           r"Quel nombre faut-il diviser, et par quoi ?",
           [('a', '2..9'), ('c', '10..60')])],
    specs_choix(0, 'c ÷ a', ['c − a', 'c × a', 'a ÷ c'], {'a': 4, 'c': 20})
    + specs_choix(1, 'c × a', ['c ÷ a', 'c − a', 'a ÷ c'], {'a': 4, 'c': 5})
    + specs_choix(2, 'c ÷ a', ['a ÷ c', 'c × a', 'c − a'], {'a': 4, 'c': 20}),
    "Choisir sans calculer l'opération inverse qui résout ax = c, x ÷ a = c, x × a = c", 'method', delay=30))

M_RENVERSE = ("Tu as renversé le quotient : on divise le second membre par le nombre qui multiplie x, pas"
              " l'inverse.")
M_SOUSTRAIT_A = ("Tu as soustrait le nombre qui multiplie x : pour défaire une multiplication, on divise par ce"
                 " nombre.")
M_QUOTIENT_ENTIER = ("Tu as donné le quotient entier, sans le reste : la solution est le quotient exact, que tu"
                     " peux écrire en fraction.")
A2_ERR = [('Quotient renversé', 'a/c', M_RENVERSE),
          ('c − a', 'c-a', M_SOUSTRAIT_A),
          ('Quotient entier', 'c//a', M_QUOTIENT_ENTIER)]
A2_TIRAGES = [{'a': a, 'c': c} for a in R(2, 9) for c in R(a + 2, 30) if c % a != 0]


def a2_v(eq):
    return tirage({'statement': f'$${eq}$$\n\n$x = ?$', 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '{{eval:c/a}}', 'expectedErrors': 'A2'}],
                   'correction': {'steps': [
                       r"On défait « multiplier par ${{a}}$ » en divisant par ${{a}}$ : $x = {{c}} \div {{a}}$.",
                       r"La division ne tombe pas juste : $x = " + PRIM + r"{\dfrac{{{c}}}{{{a}}}}$."
                       r" On vérifie : ${{a}} \times \dfrac{{{c}}}{{{a}}} = {{c}}$."]},
                   'hint': r"Par quel nombre faut-il diviser ${{c}}$ ?"},
                  [('a', '2..9'), ('c', '3..30')], ['mod(c,a)!=0', 'c>a+1'])


ajouter('10-A2-ax-egal-c-fraction', modele(
    'Résoudre ax = c quand la division ne tombe pas juste', N_AX, '5-126',
    [a2_v('{{a}}x = {{c}}'), a2_v(r'x \times {{a}} = {{c}}')], [],
    "Résoudre ax = c et x × a = c quand c n'est pas un multiple de a (c > a + 1) : la solution en fraction (erreurs : quotient"
    " renversé, c − a, quotient entier)", consigne='Résous.', delay=40,
    shared={'blankDefaults': {'acceptDecimal': True}}))
CASES.append(('10-A2-ax-egal-c-fraction', 0, 0, A2_TIRAGES, 'c/a', A2_ERR))
CASES.append(('10-A2-ax-egal-c-fraction', 1, 0, A2_TIRAGES, 'c/a', A2_ERR))

# =============================================================================================
# 4. Traduire un problème par une équation (5-044, 5-125)
# =============================================================================================

ajouter('11-C7-carte-traduire-un-probleme', modele(
    'Cours : traduire un problème par une équation (carte)', N_MEQ, '5-044',
    [carte_v(r"Comment résoudre un problème avec une équation ?",
             [r"On **choisit l'inconnue** et on dit ce qu'elle représente : « $x$ est le prix d'un cahier ».",
              r"On **écrit l'égalité** que dit l'énoncé : une addition à trou donne $x + b = c$ (« j'avais $x$"
              r" billes, j'en gagne $5$, j'en ai $12$ » : $x + 5 = 12$) ; une multiplication à trou donne"
              r" $ax = c$ (« $4$ cahiers coûtent $10$ € » : $4x = 10$).",
              r"On **résout** l'équation par l'opération inverse.",
              r"On **vérifie** dans l'énoncé, puis on **répond** par une phrase."],
             r"Que faut-il dire de $x$ avant d'écrire l'équation ?")],
    [], "Carte de cours : choisir l'inconnue, addition à trou → x + b = c, multiplication à trou → ax = c,"
    " résoudre, vérifier, répondre", 'course', carte=True, delay=30))

ajouter('12-C8-vrai-faux-traduire', modele(
    'Cours : vrai ou faux sur la traduction d\'un problème', N_MEQ, '5-125',
    [vrai_faux(r"« $5$ cahiers identiques coûtent $12$ € ; $x$ est le prix d'un cahier. » L'équation est"
               r" $x + 5 = 12$.", False,
               [r"$5$ cahiers coûtent $5$ fois le prix d'un cahier : $5 \times x = 12$, c'est-à-dire $5x = 12$.",
                r"C'est une multiplication à trou, pas une addition."],
               r"Le prix de $5$ cahiers, est-ce $x + 5$ ou $5 \times x$ ?"),
     vrai_faux(r"Quand on met un problème en équation, on dit ce que représente $x$.", True,
               [r"« $x$ est le prix d'un cahier » : sans cette phrase, on ne sait pas ce que veut dire la solution."],
               r"Comment savoir ce que la solution veut dire ?"),
     vrai_faux(r"« Léa avait des billes ; elle en gagne $5$ et en a maintenant $12$. » L'équation qui traduit ce"
               r" problème est $x = 12 - 5$.", False,
               [r"L'équation dit ce qui se passe : $x + 5 = 12$.",
                r"$x = 12 - 5$ est le calcul qui la résout, l'étape suivante."],
               r"Que se passe-t-il dans l'énoncé, dans l'ordre ?")],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False),
    "Vrai ou faux : multiplication à trou et non addition ; dire ce que représente x ; l'équation n'est pas le"
    " calcul qui la résout", 'course'))

ajouter('13-M3-methode-etapes-probleme', modele(
    'Méthode : résoudre un problème par une équation, les étapes', N_MEQ, '5-044',
    [ranger(r"« Dans $6$ ans, Tom aura $19$ ans. Quel âge a-t-il aujourd'hui ? » Range les étapes dans l'ordre.",
            [r"Choisir l'inconnue : $x$ est l'âge de Tom aujourd'hui",
             r"Écrire l'équation : $x + 6 = 19$",
             r"Résoudre : $x = 19 - 6 = 13$",
             r"Vérifier : $13 + 6 = 19$",
             r"Répondre : Tom a $13$ ans aujourd'hui"],
            [r"On choisit l'inconnue, on écrit l'équation, on la résout, on vérifie dans l'énoncé, puis on répond"
             r" par une phrase."],
            r"Que faut-il savoir avant d'écrire l'équation ?"),
     ranger(r"« $4$ places de cinéma coûtent $34$ €. Quel est le prix d'une place ? » Range les étapes dans"
            r" l'ordre.",
            [r"Choisir l'inconnue : $x$ est le prix d'une place, en euros",
             r"Écrire l'équation : $4x = 34$",
             r"Résoudre : $x = 34 \div 4 = 8{,}5$",
             r"Vérifier : $4 \times 8{,}5 = 34$",
             r"Répondre : une place coûte $8{,}50$ €"],
            [r"On choisit l'inconnue, on écrit l'équation, on la résout, on vérifie dans l'énoncé, puis on répond"
             r" par une phrase."],
            r"Que faut-il savoir avant d'écrire l'équation ?")],
    [], "Étapes à ranger pour résoudre un problème par une équation : inconnue, équation, résolution,"
    " vérification, réponse (un âge, un prix)", 'method', delay=40))

M_P_AJOUT = ("Tu as ajouté au lieu de soustraire : pour défaire « ajouter », on soustrait. Vérifie ta réponse"
             " dans l'énoncé.")
M_P_RECOPIE = "C'est le nombre d'arrivée de l'énoncé : il reste à défaire ce qui a été ajouté."
M_P_DONNEE = "C'est le nombre ajouté dans l'énoncé, pas l'inconnue : vérifie ta réponse dans l'énoncé."
P1_ERR = [('c + b', 'c+b', M_P_AJOUT), ('c', 'c', M_P_RECOPIE), ('b', 'b', M_P_DONNEE)]


def p1_v(texte, bonne, autres, question, unite, steps_fin, hint, variables, conditions):
    return tirage({'statement': texte + bloc_choix(bonne, autres) + '\n\n' + question,
                   'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0'},
                              {'expectedAnswer': '{{eval:c-b}}', 'expectedErrors': 'P1'}],
                   'correction': {'steps': [
                       r"Ce qui se passe : on part de $x$, on ajoute ${{b}}$, on obtient ${{c}}$ : $x + {{b}} = {{c}}$.",
                       r"On défait « ajouter ${{b}}$ » : $x = {{c}} - {{b}} = " + PRIM + r"{{{eval:c-b}}}$" + unite
                       + '.', steps_fin]},
                   'hint': hint}, variables, conditions)


P1_OPTIONS = [r'$x = {{c}} + {{b}}$', r'$x - {{b}} = {{c}}$', r'${{b}}x = {{c}}$']
P1_VARS = lambda b, s: [('b', b), ('s', s), ('c', 'eval:s+b')]

ajouter('14-P1-addition-a-trou', modele(
    'Problème : une addition à trou mise en équation', N_MEQ, '5-044',
    [p1_v(r"Léa avait des billes. Elle en gagne ${{b}}$ et en a maintenant ${{c}}$. On note $x$ le nombre de"
          r" billes qu'elle avait au départ. Quelle équation traduit ce problème ?",
          r'$x + {{b}} = {{c}}$', P1_OPTIONS, r"Au départ, Léa avait $?$ billes.", '',
          r"Vérification : ${{eval:c-b}} + {{b}} = {{c}}$.",
          r"Elle avait $x$ billes, puis elle en gagne : quelle opération ?",
          P1_VARS('3..15', '5..30'), ['s!=b']),
     p1_v(r"Dans ${{b}}$ ans, Tom aura ${{c}}$ ans. On note $x$ l'âge de Tom aujourd'hui. Quelle équation traduit"
          r" ce problème ?",
          r'$x + {{b}} = {{c}}$', P1_OPTIONS, r"Aujourd'hui, Tom a $?$ ans.", '',
          r"Vérification : dans ${{b}}$ ans, Tom aura ${{eval:c-b}} + {{b}} = {{c}}$ ans.",
          r"Que devient l'âge de Tom dans ${{b}}$ ans ?",
          P1_VARS('2..9', '10..15'), ['s!=b']),
     p1_v(r"Une planche mesure ${{c}}~\unit{cm}$. On la scie en deux morceaux ; l'un mesure ${{b}}~\unit{cm}$. On"
          r" note $x$ la longueur, en $\unit{cm}$, de l'autre morceau. Quelle équation traduit ce problème ?",
          r'$x + {{b}} = {{c}}$', P1_OPTIONS, r"L'autre morceau mesure $?~\unit{cm}$.", r'~\unit{cm}',
          r"Vérification : les deux morceaux bout à bout, ${{eval:c-b}} + {{b}} = {{c}}$ : la planche entière.",
          r"Que redonnent les deux morceaux mis bout à bout ?",
          P1_VARS('20..60', '30..90'), ['s!=b'])],
    [], "Problème d'addition à trou (billes, âge, planche) : choisir l'équation x + b = c, puis la résoudre"
    " (erreurs : c + b, c, b)", delay=60))
P1_TIRAGES = {0: [{'b': b, 'c': s + b} for b in R(3, 15) for s in R(5, 30) if s != b],
              1: [{'b': b, 'c': s + b} for b in R(2, 9) for s in R(10, 15) if s != b],
              2: [{'b': b, 'c': s + b} for b in R(20, 60) for s in R(30, 90) if s != b]}
for vi in range(3):
    CASES.append(('14-P1-addition-a-trou', vi, 1, P1_TIRAGES[vi], 'c-b', P1_ERR))

M_P_MULT = ("Tu as multiplié au lieu de diviser : pour défaire « multiplier par ce nombre », on divise. Vérifie ta"
            " réponse dans l'énoncé.")
M_P_SOUSTRAIT = ("Tu as soustrait : l'énoncé parle de plusieurs objets identiques, c'est une multiplication à trou,"
                 " qu'on défait par une division.")
M_P_RENVERSE = "Tu as renversé le quotient : on divise le total par le nombre d'objets, pas l'inverse."
P2_ERR = [('c × a', 'c*a', M_P_MULT), ('c − a', 'c-a', M_P_SOUSTRAIT), ('Quotient renversé', 'a/c', M_P_RENVERSE)]


def p2_v(texte, question, unite, steps_fin, hint, variables, conditions):
    return tirage({'statement': texte + bloc_choix(r'${{a}}x = {{c}}$',
                                                   [r'$x + {{a}} = {{c}}$', r'$x = {{a}} \times {{c}}$',
                                                    r'${{c}}x = {{a}}$']) + '\n\n' + question,
                   'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0'},
                              {'expectedAnswer': '{{eval:c/a}}', 'expectedErrors': 'P2'}],
                   'correction': {'steps': [
                       r"Ce qui se passe : ${{a}}$ fois $x$ donne ${{c}}$ : ${{a}}x = {{c}}$.",
                       r"On défait « multiplier par ${{a}}$ » : $x = {{c}} \div {{a}} = " + PRIM
                       + r"{{{eval:c/a}}}$" + unite + '.', steps_fin]},
                   'hint': hint}, variables, conditions)


P2_VARS = lambda a, s: [('a', a), ('s', s), ('c', 'eval:a*s')]

ajouter('15-P2-multiplication-a-trou', modele(
    'Problème : une multiplication à trou mise en équation', N_MEQ, '5-125',
    [p2_v(r"${{a}}$ cahiers identiques coûtent ${{c}}$ € en tout. On note $x$ le prix d'un cahier, en euros."
          r" Quelle équation traduit ce problème ?",
          r"Un cahier coûte $?$ €.", r'~\text{€}',
          r"Vérification : ${{a}} \times {{eval:c/a}} = {{c}}$.",
          r"Combien coûtent ${{a}}$ cahiers à $x$ euros ?",
          P2_VARS('3..8', '2..9'), []),
     p2_v(r"Un rectangle a une largeur de ${{a}}~\unit{cm}$ et une aire de ${{c}}~\unit{cm^2}$. On note $x$ sa"
          r" longueur, en $\unit{cm}$. Quelle équation traduit ce problème ?",
          r"La longueur du rectangle est $?~\unit{cm}$.", r'~\unit{cm}',
          r"Vérification : ${{a}} \times {{eval:c/a}} = {{c}}$, l'aire du rectangle.",
          r"Comment calcule-t-on l'aire d'un rectangle ?",
          P2_VARS('2..9', '3..12'), ['s!=a']),
     p2_v(r"Un paquet de ${{a}}$ sachets identiques pèse ${{c}}~\unit{g}$. On note $x$ la masse d'un sachet, en"
          r" grammes. Quelle équation traduit ce problème ?",
          r"Un sachet pèse $?~\unit{g}$.", r'~\unit{g}',
          r"Vérification : ${{a}} \times {{eval:c/a}} = {{c}}$.",
          r"Que pèsent ${{a}}$ sachets de $x$ grammes ?",
          P2_VARS('4..12', '15..60'), [])],
    [], "Problème de multiplication à trou (cahiers, rectangle, sachets) : choisir l'équation ax = c, puis la"
    " résoudre (erreurs : c × a, c − a, a ÷ c)", delay=60))
P2_TIRAGES = {0: [{'a': a, 'c': a * s} for a in R(3, 8) for s in R(2, 9)],
              1: [{'a': a, 'c': a * s} for a in R(2, 9) for s in R(3, 12) if s != a],
              2: [{'a': a, 'c': a * s} for a in R(4, 12) for s in R(15, 60)]}
for vi in range(3):
    CASES.append(('15-P2-multiplication-a-trou', vi, 1, P2_TIRAGES[vi], 'c/a', P2_ERR))

ERREURS = {'A2': A2_ERR, 'P1': P1_ERR, 'P2': P2_ERR}

# Ordre affiché des étapes à ranger sous le tirage des specs (ranger-attendus.ts), par variation.
ORDRES = {'M3': {0: ['4', '0', '1', '2', '3'], 1: ['4', '0', '1', '2', '3']}}


# =============================================================================================
# Vérification sur tous les tirages, puis écriture des erreurs et de leurs specs
# =============================================================================================

def ev(expr, t):
    return Fr(eval(expr, {'__builtins__': {}}, {k: Fr(v) for k, v in t.items()}))


def ev_int(expr, t):
    """`//` (quotient entier) se calcule sur des entiers."""
    if '//' in expr:
        return Fr(eval(expr, {'__builtins__': {}}, dict(t)))
    return ev(expr, t)


def verifier_cases():
    soucis = 0
    for nom, vi, ci, ts, juste, errs in CASES:
        for t in ts:
            j = ev(juste, t)
            vals = [ev_int(x[1], t) for x in errs]
            if j in vals or len(set(vals)) < len(vals):
                soucis += 1
                if soucis < 20:
                    print('SOUCI', nom, vi, ci, t, j, vals)
        print(f'  {nom} v{vi} case {ci} : {len(ts)} tirages')
    print('soucis :', soucis)
    return soucis


def gabarit(expr):
    if '//' in expr:
        return '{{eval:floor(' + expr.replace('//', '/') + ')}}'
    return '{{eval:' + expr + '}}'


def poser_erreurs():
    for nom, mod in MODELES:
        specs = []
        cle = nom.split('-')[1]
        for vi, v in enumerate(mod['variations']):
            cas = [c for c in CASES if c[0] == nom and c[1] == vi]
            for (_, _, ci, ts, juste, errs) in cas:
                b = v['blanks'][ci]
                b['expectedErrors'] = [erreur(gabarit(x[1]), x[2], x[0]) for x in errs]
                t = ts[len(ts) // 2]
                justes = ['0'] * len(v['blanks'])
                justes[ci] = tape(ev(juste, t))
                var = dict(t)
                if cle in ('P1', 'P2'):
                    var = {'b': t['b'], 's': t['c'] - t['b']} if cle == 'P1' else {'a': t['a'], 's': t['c'] // t['a']}
                specs.append(spec('Juste', vi, justes, 'correct', var))
                for x in errs:
                    rep = list(justes)
                    rep[ci] = tape(ev_int(x[1], t))
                    specs.append(spec('Erreur : ' + x[0], vi, rep, 'incorrect', var, MESSAGES.get((nom, vi, x[0]), x[2])))
        if any(c[0] == nom for c in CASES):
            mod['testSpecs'] = specs + mod['testSpecs']


MESSAGES = {}   # (nom, vi, label) -> message « obtenu » du juge, s'il réécrit le message


def poser_specs_ranger():
    for nom, mod in MODELES:
        cle = nom.split('-')[1]
        if cle in ORDRES and ORDRES[cle]:
            mod['testSpecs'] = []
            for vi, ordre in sorted(ORDRES[cle].items()):
                mod['testSpecs'] += specs_ranger(vi, ordre)


def sans_barre(x):
    """`\\'` des chaînes brutes → apostrophe simple."""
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
    if verifier_cases():
        sys.exit(1)
    if '--verifier' in sys.argv:
        sys.exit(0)
    poser_erreurs()
    poser_specs_ranger()
    for nom, mod in MODELES:
        ecrire(sys.argv[1], nom, mod)
    print(len(MODELES), 'modèles écrits dans', sys.argv[1])
