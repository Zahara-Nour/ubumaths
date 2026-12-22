"""Écrit les 19 modèles neufs du chantier series-5e-fonctions (5e, « Relier deux grandeurs : la notion de fonction »)
dans le dossier donné (scripts/questions/5e-series-fonctions).

Phase 0 validée par David le 2026-12-22 : docs/archive/wip/series-5e-fonctions-progress.md, section
« Lot des modèles : phase 0 ».

Formes (comme le lot series-5e-equations) :
- Cours : cartes à retourner (C1, C3, C5, C8, C10 : `courseCard`, modèles à part, non évaluables) et vrai/faux
  (`melanger: non`, Vrai = 0, Faux = 1). Intention `course`.
- Méthodes : choix SIMPLE de la démarche, sans calcul ni lecture (bonne proposition écrite en premier, index 0,
  options mélangées) ; M2 v0 : étapes à ranger. Intention `method`.
- P1 : deux formules, deux prix, puis le tarif le moins cher (choix) ; P2 : une lecture, puis un instant ;
  AL1 : bloc ```scratch, trois sorties dans un tableau, intention `algorithm`. Trois erreurs prévues par case à
  écrire, vérifiées sur TOUS les tirages.
Un coup de pouce par variation, qui ne donne jamais la réponse. Variables sans `e` ni `i`.

Rangement : 5-092 à 5-098, 5-142, 5-143 → « Fonctions > Généralités sur les fonctions » ; 5-101 → « Algorithmique >
Variables et instructions ».

Usage : python3 docs/wip/questions/series-5e-fonctions.py scripts/questions/5e-series-fonctions
        python3 docs/wip/questions/series-5e-fonctions.py --verifier
"""
import json
import os
import sys
from fractions import Fraction as Fr

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_GEN = 'Fonctions > Généralités sur les fonctions'
N_VAR = 'Algorithmique > Variables et instructions'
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
           consigne=None, shared=None, options=None):
    opts = dict(options or {})
    if intent:
        opts['intent'] = intent
    if carte:
        opts['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title, 'description': description,
         'grades': ['5'], 'level': 1, 'delay': delay, 'status': 'draft', 'options': opts,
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


def R(a, b):
    return list(range(a, b + 1))


# Cases à écrire : (nom du modèle, variation, index de la case, tirages, expression juste, erreurs
# [(label, expression, message, gabarit de la réponse tapée ou None)]). Une expression peut contenir la lettre `n`
# (formule) : elle est alors comparée en deux valeurs de n. Vérifiées sur TOUS les tirages par verifier_cases().
CASES = []

# =============================================================================================
# 1. En fonction de (5-092)
# =============================================================================================

ajouter('01-C1-carte-en-fonction-de', modele(
    'Cours : « en fonction de » (carte)', N_GEN, '5-092',
    [carte_v(r"Que veut dire « le prix **en fonction du** nombre de places » ?",
             [r"Deux grandeurs sont **liées** : quand le nombre de places change, le prix change.",
              r"« Le prix en fonction du nombre de places » : on **part** du nombre de places, et on **obtient** le"
              r" prix.",
              r"Une place coûte $8$ € : pour $n$ places, le prix est $p = 8n$. Le prix $p$ est exprimé **en"
              r" fonction de** $n$ : $p$ est seul d'un côté du signe $=$, $n$ est dans le calcul.",
              r"Pour $n = 3$ : $p = 8 \times 3 = 24$ €."],
             r"Dans « le prix en fonction du nombre de places », de quelle grandeur part-on ?")],
    [], "Carte de cours : deux grandeurs liées, « en fonction de » (on part de l'une, on obtient l'autre),"
    " p = 8n", 'course', carte=True, delay=30))

ajouter('02-C2-vrai-faux-en-fonction-de', modele(
    'Cours : vrai ou faux sur « en fonction de »', N_GEN, '5-092',
    [vrai_faux(r"Une voiture roule toujours à la même vitesse. La distance qu'elle parcourt peut s'exprimer en"
               r" fonction de la durée du trajet.", True,
               [r"Quand on connaît la durée, on calcule la distance : à $90$ km/h, en $2$ h, elle parcourt"
                r" $180$ km.",
                r"La distance dépend de la durée : on l'exprime en fonction de la durée."],
               r"Si on connaît la durée, peut-on calculer la distance ?"),
     vrai_faux(r"Dans la formule $p = {{k}}n$, c'est $n$ qui est exprimé en fonction de $p$.", False,
               [r"Dans $p = {{k}}n$, on part de $n$ et on obtient $p$ : c'est $p$ qui est exprimé en fonction de"
                r" $n$.",
                r"La grandeur exprimée est seule d'un côté du signe $=$ ; celle dont on part est dans le calcul."],
               r"Laquelle des deux lettres est seule d'un côté du signe $=$ ?",
               [('k', '2..9')]),
     vrai_faux(r"La pointure d'un élève est fonction de son âge : si on connaît l'âge d'un élève, on peut calculer"
               r" sa pointure.", False,
               [r"Deux élèves du même âge n'ont pas forcément la même pointure : l'âge ne permet pas de calculer la"
                r" pointure.",
                r"Pour exprimer une grandeur en fonction d'une autre, il faut qu'à chaque valeur de l'une"
                r" corresponde une seule valeur de l'autre."],
               r"Deux élèves de $12$ ans ont-ils toujours la même pointure ?")],
    specs_vf(0, True) + specs_vf(1, False, {'k': 8}) + specs_vf(2, False),
    "Vrai ou faux : la distance en fonction de la durée ; dans p = kn, c'est p qui est exprimé en fonction de n ;"
    " la pointure n'est pas fonction de l'âge", 'course'))

# =============================================================================================
# 2. Lire un tableau de valeurs (5-094, 5-142)
# =============================================================================================

ajouter('03-C3-carte-lire-un-tableau', modele(
    'Cours : lire un tableau de valeurs (carte)', N_GEN, '5-094',
    [carte_v(r"Comment lire un **tableau de valeurs** ?",
             [r"La première ligne donne des valeurs de la grandeur dont on part ; la seconde, les valeurs qui leur"
              r" correspondent, **dans la même colonne**.",
              "| Nombre de places | $1$ | $2$ | $3$ | $4$ |\n|---|---|---|---|---|\n"
              "| Prix (€) | $8$ | $16$ | $24$ | $32$ |",
              r"« Quelle valeur correspond à $3$ ? » : on cherche $3$ sur la première ligne, on lit en dessous :"
              r" $24$ €. Dans l'autre sens, $16$ € correspond à $2$ places.",
              r"Si les valeurs de la seconde ligne grandissent de gauche à droite, la grandeur **augmente** ;"
              r" si elles diminuent, elle **diminue**."],
             r"Où lit-on la valeur qui correspond à un nombre de la première ligne ?")],
    [], "Carte de cours : lire un tableau de valeurs dans les deux sens ; la grandeur augmente-t-elle ?",
    'course', carte=True, delay=30))

T_SEANCES = ("| Nombre de séances | $1$ | $2$ | $3$ | $4$ |\n|---|---|---|---|---|\n"
             "| Prix (€) | ${{eval:a+b}}$ | ${{eval:2*a+b}}$ | ${{eval:3*a+b}}$ | ${{eval:4*a+b}}$ |")
T_TEMP = ("| Heure (h) | $10$ | $12$ | $14$ | $16$ |\n|---|---|---|---|---|\n"
          "| Température (°C) | ${{t1}}$ | ${{t2}}$ | ${{t3}}$ | ${{t4}}$ |")

ajouter('04-C4-vrai-faux-lire-un-tableau', modele(
    'Cours : vrai ou faux sur la lecture d\'un tableau de valeurs', N_GEN, '5-142',
    [vrai_faux("Le tableau donne le prix payé à la piscine selon le nombre de séances.\n\n" + T_SEANCES
               + "\n\nPour ${{k}}$ séances, on paie ${{eval:k*a+b}}$ €.", True,
               [r"On cherche ${{k}}$ sur la première ligne, puis on lit juste en dessous : ${{eval:k*a+b}}$ €."],
               r"Cherche ${{k}}$ sur la première ligne : que lis-tu en dessous ?",
               [('a', '3..6'), ('b', '2..9'), ('k', '2..4')]),
     vrai_faux("Le tableau donne la température relevée dans un jardin.\n\n" + T_TEMP
               + "\n\nQuand l'heure augmente, la température augmente toujours.", False,
               [r"De gauche à droite : ${{t1}}$, ${{t2}}$, ${{t3}}$, puis ${{t4}}$ : la température monte, puis"
                r" redescend à $16$ h.",
                r"Elle n'augmente donc pas toujours : il faut comparer chaque valeur à la précédente, jusqu'au"
                r" bout."],
               r"Compare chaque température à la précédente, de gauche à droite.",
               [('t1', '8..12'), ('d1', '2..4'), ('d2', '1..3'), ('d3', '2..5'), ('t2', 'eval:t1+d1'),
                ('t3', 'eval:t2+d2'), ('t4', 'eval:t3-d3')]),
     vrai_faux(r"Dans un tableau de valeurs, la valeur qui correspond à $5$ se lit dans la même colonne que $5$.",
               True,
               [r"Chaque colonne associe une valeur de la première ligne et la valeur qui lui correspond : on lit"
                r" juste en dessous de $5$."],
               r"Que relie une colonne d'un tableau de valeurs ?")],
    specs_vf(0, True, {'a': 4, 'b': 5, 'k': 3}) + specs_vf(1, False, {'t1': 10, 'd1': 3, 'd2': 2, 'd3': 4})
    + specs_vf(2, True),
    "Vrai ou faux : lire la valeur qui correspond à k ; une température qui monte puis redescend n'augmente pas"
    " toujours ; une colonne relie deux valeurs", 'course'))

ajouter('05-M1-methode-ou-lire-un-tableau', modele(
    'Méthode : où lire dans un tableau de valeurs ?', N_GEN, '5-094',
    [choix(r"Dans un tableau de valeurs, on cherche la valeur qui correspond à ${{k}}$. On…",
           r"cherche ${{k}}$ sur la première ligne, puis on lit la valeur juste en dessous",
           [r"cherche ${{k}}$ sur la seconde ligne, puis on lit la valeur juste au-dessus",
            r"lit la ${{k}}$e valeur de la seconde ligne, en comptant les colonnes",
            r"multiplie ${{k}}$ par la première valeur de la seconde ligne"],
           [r"${{k}}$ est une valeur de départ : on la cherche sur la première ligne, et la valeur qui lui"
            r" correspond est dans la même colonne, en dessous.",
            r"Compter les colonnes ne marche que si la première ligne est $1$, $2$, $3$… ; multiplier ne marche que"
            r" pour une proportionnalité."],
           r"Sur quelle ligne sont les valeurs de départ ?",
           [('k', '3..9')]),
     choix(r"Dans un tableau de valeurs, on connaît la valeur obtenue, ${{k}}$, et on cherche la valeur de départ"
           r" qui lui correspond. On…",
           r"cherche ${{k}}$ sur la seconde ligne, puis on lit la valeur juste au-dessus",
           [r"cherche ${{k}}$ sur la première ligne, puis on lit la valeur juste en dessous",
            r"lit la ${{k}}$e valeur de la première ligne, en comptant les colonnes",
            r"divise ${{k}}$ par la première valeur de la première ligne"],
           [r"${{k}}$ est une valeur obtenue : on la cherche sur la seconde ligne, et la valeur de départ est"
            r" dans la même colonne, au-dessus."],
           r"Sur quelle ligne sont les valeurs obtenues ?",
           [('k', '12..40')]),
     choix(r"Pour savoir, avec un tableau de valeurs, si une grandeur augmente quand la valeur de départ"
           r" augmente, on…",
           r"compare chaque valeur de la seconde ligne à la précédente, de gauche à droite",
           [r"compare seulement la première et la dernière valeur de la seconde ligne",
            r"regarde si les valeurs de la première ligne augmentent",
            r"cherche la plus grande valeur de la seconde ligne"],
           [r"La grandeur augmente si **chaque** valeur de la seconde ligne est plus grande que la précédente.",
            r"La première et la dernière valeur ne suffisent pas : la grandeur peut monter, puis redescendre"
            r" entre les deux."],
           r"Si la grandeur monte puis redescend, que voit-on sur la seconde ligne ?")],
    specs_choix(0, 'Première ligne, puis en dessous', ['seconde ligne', 'compter les colonnes', 'multiplier'],
                {'k': 5})
    + specs_choix(1, 'Seconde ligne, puis au-dessus', ['première ligne', 'compter les colonnes', 'diviser'],
                  {'k': 20})
    + specs_choix(2, 'Chaque valeur à la précédente', ['les deux bouts', 'la première ligne', 'le maximum']),
    "Choisir sans lire où chercher dans un tableau de valeurs : la valeur qui correspond à k, la valeur de départ"
    " de k, et comment savoir si la grandeur augmente", 'method', delay=30))

# =============================================================================================
# 3. Produire un tableau de valeurs (5-093, 5-097)
# =============================================================================================

ajouter('06-C5-carte-produire-un-tableau', modele(
    'Cours : produire un tableau de valeurs (carte)', N_GEN, '5-093',
    [carte_v(r"Comment **produire** un tableau de valeurs à partir d'une formule ?",
             [r"On choisit des valeurs de départ et on les écrit sur la première ligne.",
              r"Pour chacune, on la met à la place de la lettre dans la formule, on calcule en respectant les"
              r" priorités, et on écrit le résultat **en dessous**.",
              r"Exemple : $p = 3n + 2$. Pour $n = 4$ : $p = 3 \times 4 + 2 = 14$.",
              "| $n$ | $0$ | $1$ | $2$ | $5$ |\n|---|---|---|---|---|\n| $p$ | $2$ | $5$ | $8$ | $17$ |",
              r"Avec un programme de calcul, on fait de même : on applique le programme à chaque nombre de départ."],
             r"Pour $n = 4$, que devient la formule $p = 3n + 2$ ?")],
    [], "Carte de cours : produire un tableau de valeurs à partir d'une formule ou d'un programme ; p = 3n + 2",
    'course', carte=True, delay=30))

ajouter('07-C6-vrai-faux-produire-un-tableau', modele(
    'Cours : vrai ou faux sur la production d\'un tableau de valeurs', N_GEN, '5-097',
    [vrai_faux(r"On produit le tableau de valeurs de la formule $p = {{a}}n + {{b}}$. Sous $n = {{k}}$, on écrit"
               r" ${{eval:a*k+b}}$.", True,
               [r"$p = {{a}} \times {{k}} + {{b}} = {{eval:a*k}} + {{b}} = {{eval:a*k+b}}$ : la multiplication"
                r" d'abord."],
               r"Remplace $n$ par ${{k}}$ et calcule, la multiplication d'abord.",
               [('a', '2..5'), ('b', '1..9'), ('k', '2..6')]),
     vrai_faux(r"Pour produire un tableau de valeurs, on peut choisir soi-même les valeurs de la première ligne.",
               True,
               [r"Les valeurs de départ se choisissent (souvent des nombres simples : $0$, $1$, $2$, $10$…) ; la"
                r" seconde ligne, elle, se calcule."],
               r"Qui décide des valeurs de départ ?"),
     vrai_faux(r"On produit le tableau de valeurs de la formule $A = c \times c$. Sous $c = {{c}}$, on écrit"
               r" ${{eval:2*c}}$.", False,
               [r"$c \times c$ veut dire ${{c}} \times {{c}} = {{eval:c*c}}$.",
                r"${{eval:2*c}}$, c'est ${{c}} + {{c}}$ ou $2 \times {{c}}$ : un autre calcul."],
               r"Que vaut ${{c}} \times {{c}}$ ?",
               [('c', '3..9')])],
    specs_vf(0, True, {'a': 3, 'b': 2, 'k': 4}) + specs_vf(1, True) + specs_vf(2, False, {'c': 5}),
    "Vrai ou faux : la valeur sous k pour p = an + b ; on choisit les valeurs de départ ; c × c n'est pas 2c",
    'course'))

ajouter('08-M2-methode-completer-un-tableau', modele(
    'Méthode : compléter un tableau de valeurs à partir d\'une formule', N_GEN, '5-097',
    [ranger(r"On complète le tableau de valeurs de la formule $p = 3n + 2$, dans la colonne de $n = 4$. Range les"
            r" étapes dans l'ordre.",
            [r"Lire la valeur de départ sur la première ligne : $n = 4$",
             r"Remplacer $n$ par $4$ dans la formule : $p = 3 \times 4 + 2$",
             r"Calculer, la multiplication d'abord : $p = 12 + 2 = 14$",
             r"Écrire $14$ sous $4$, dans la même colonne"],
            [r"On lit la valeur de départ, on la met à la place de la lettre, on calcule avec les priorités, puis"
             r" on écrit le résultat en dessous."],
            r"Que faut-il connaître avant de calculer ?"),
     choix(r"On complète le tableau de valeurs de la formule $p = {{a}}n + {{b}}$. Pour la case sous $n = {{k}}$,"
           r" on calcule…",
           r'${{a}} \times {{k}} + {{b}}$',
           [r'${{a}}{{k}} + {{b}}$, en écrivant ${{k}}$ à côté de ${{a}}$',
            r'${{a}} \times ({{k}} + {{b}})$', r'${{a}} + {{k}} \times {{b}}$'],
           [r"${{a}}n$ veut dire ${{a}} \times n$ : on remplace $n$ par ${{k}}$, ce qui donne"
            r" ${{a}} \times {{k}} + {{b}}$.",
            r"Écrire ${{k}}$ à côté de ${{a}}$ forme un autre nombre ; les parenthèses changeraient l'ordre des"
            r" calculs."],
           r"Que veut dire ${{a}}n$ ?",
           [('a', '2..9'), ('b', '1..9'), ('k', '2..9')], ['a!=k'])],
    specs_choix(1, 'a × k + b', ['a et k côte à côte', 'parenthèses', 'a + k × b'], {'a': 3, 'b': 2, 'k': 4}),
    "Compléter un tableau de valeurs à partir d'une formule : étapes à ranger, puis le calcul de la case sous k"
    " pour p = an + b (pièges : chiffres côte à côte, parenthèses, ordre)", 'method', delay=30))

# =============================================================================================
# 4. Formule d'une dépendance (5-098)
# =============================================================================================

ajouter('09-C7-vrai-faux-formule', modele(
    'Cours : vrai ou faux sur la formule d\'une dépendance', N_GEN, '5-098',
    [vrai_faux(r"« À la médiathèque, l'inscription coûte $4$ €, puis chaque film emprunté coûte $2$ €. » Le prix"
               r" à payer pour $n$ films est $p = 4 + 2n$.", True,
               [r"L'inscription se paie une seule fois : on l'**ajoute**. Les films se répètent : $2$ € multipliés"
                r" par le nombre de films, $2n$.",
                r"Pour $3$ films : $p = 4 + 2 \times 3 = 10$ €."],
               r"Qu'est-ce qui se paie une seule fois ? Qu'est-ce qui se répète ?"),
     vrai_faux(r"« Un cahier coûte $5$ €. » Le prix à payer pour $n$ cahiers est $p = n + 5$.", False,
               [r"Chaque cahier coûte $5$ € : $n$ cahiers coûtent $5$ fois $n$, $p = 5n$.",
                r"Avec $p = n + 5$, $3$ cahiers coûteraient $8$ € au lieu de $15$ €."],
               r"Combien coûtent $3$ cahiers ?"),
     vrai_faux(r"Avec la formule d'une dépendance, on peut calculer la valeur qui correspond à n'importe quelle"
               r" valeur de départ, et donc compléter tout un tableau de valeurs.", True,
               [r"La formule dit comment on passe de la valeur de départ à la valeur obtenue : on l'applique à"
                r" chaque colonne."],
               r"À quoi sert une formule quand on remplit un tableau ?")],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, True),
    "Vrai ou faux : prix fixe ajouté, prix répété multiplié (p = 4 + 2n) ; p = n + 5 au lieu de 5n ; une formule"
    " donne toutes les valeurs d'un tableau", 'course'))

ajouter('10-M3-methode-forme-formule', modele(
    'Méthode : quelle forme pour la formule d\'une dépendance ?', N_GEN, '5-098',
    [choix(r"Chaque place de concert coûte ${{a}}$ €. On veut écrire le prix $p$, en euros, en fonction du nombre"
           r" $n$ de places. La formule est…",
           r'$p = {{a}}n$', [r'$p = {{a}} + n$', r'$p = n + {{a}}n$', r'$n = {{a}}p$'],
           [r"Le prix se répète pour chaque place : on multiplie ${{a}}$ par le nombre de places, $p = {{a}}n$.",
            r"$n = {{a}}p$ exprime $n$ en fonction de $p$, et donne un faux résultat."],
           r"Qu'est-ce qui se répète pour chaque place ?",
           [('a', '3..9')]),
     choix(r"Un club demande ${{b}}$ € d'adhésion, puis ${{a}}$ € par séance. On veut écrire le prix $p$, en euros,"
           r" en fonction du nombre $n$ de séances. La formule est…",
           r'$p = {{b}} + {{a}}n$',
           [r'$p = ({{b}} + {{a}})n$', r'$p = {{b}}n + {{a}}$', r'$p = {{b}} + {{a}} + n$'],
           [r"L'adhésion se paie une fois : on l'ajoute. La séance se répète : ${{a}}n$. Donc"
            r" $p = {{b}} + {{a}}n$.",
            r"$({{b}} + {{a}})n$ ferait payer l'adhésion à chaque séance ; ${{b}}n + {{a}}$ échange les deux"
            r" prix."],
           r"Qu'est-ce qui se paie une seule fois ?",
           [('a', '2..6'), ('b', '10..30')]),
     choix(r"Un train roule toujours à ${{v}}$ km/h. On veut écrire la distance $d$ parcourue, en km, en fonction"
           r" de la durée $t$, en heures. La formule est…",
           r'$d = {{v}}t$', [r'$d = {{v}} + t$', r'$t = {{v}}d$', r'$d = t \div {{v}}$'],
           [r"Chaque heure, le train parcourt ${{v}}$ km : en $t$ heures, $d = {{v}} \times t = {{v}}t$."],
           r"Combien de kilomètres en $2$ heures ?",
           [('v', '60..120')])],
    specs_choix(0, 'p = an', ['a + n', 'n + an', 'n = ap'], {'a': 5})
    + specs_choix(1, 'p = b + an', ['(b + a)n', 'bn + a', 'b + a + n'], {'a': 3, 'b': 15})
    + specs_choix(2, 'd = vt', ['v + t', 't = vd', 't ÷ v'], {'v': 80}),
    "Choisir sans calculer la forme de la formule d'une dépendance : prix par objet, prix fixe plus prix par"
    " objet, vitesse constante", 'method', delay=30))

# --- P1 : comparer deux tarifs (5-098, 5-097) -------------------------------------------------

M_SOMME = "Tu as ajouté au lieu de multiplier : le prix se répète pour chaque {u}, il faut le multiplier par $n$."
M_FIXE_MULT = ("Tu as multiplié le prix fixe par $n$ : il ne se paie qu'une fois, on l'ajoute au prix des {u}s.")
M_ECHANGE = "Tu as échangé les deux prix : c'est le prix par {u} qui multiplie $n$, le prix fixe s'ajoute."
M_SANS_PRIX = "Il manque le prix d'une {u} : il multiplie le nombre de {u}s $n$."
M_CONSTANTE = "Ta formule ne contient pas $n$ : le prix dépend du nombre de {u}s."
M_FIXE_A_TORT = "Ce tarif n'a pas de prix fixe : seules les {u}s se paient."
M_PRIX_UNE = "C'est le prix d'une seule {u} : il faut le multiplier par le nombre de {u}s."
M_FIXE_OUBLIE = "Tu as oublié le prix fixe, qui se paie une fois et s'ajoute."
M_FIXE_X = "Tu as fait payer le prix fixe à chaque {u} : il ne se paie qu'une fois."
M_ECHANGE_PRIX = "Tu as échangé les deux prix : on multiplie le prix par {u} par le nombre de {u}s, puis on ajoute le prix fixe."
M_SOMME_PRIX = "Tu as ajouté le nombre de {u}s au lieu de multiplier : chaque {u} coûte le même prix."


def p1_err(u):
    f = lambda m: m.format(u=u)
    formule_a = [('b + a + n', 'b+a+n', f(M_SOMME), '{{b}}+{{a}}+n'),
                 ('Prix fixe multiplié', '(a+b)*n', f(M_FIXE_MULT), '({{a}}+{{b}})n'),
                 ('Prix échangés', 'b*n+a', f(M_ECHANGE), '{{b}}n+{{a}}')]
    formule_b = [('c + n', 'c+n', f(M_SOMME), '{{c}}+n'),
                 ('Prix oublié', 'n', f(M_SANS_PRIX), 'n'),
                 ('Sans n', 'c+0*n', f(M_CONSTANTE), '{{c}}')]
    prix_a = [('Prix fixe oublié', 'a*m', M_FIXE_OUBLIE, None),
              ('Prix fixe multiplié', '(a+b)*m', f(M_FIXE_X), None),
              ('Prix échangés', 'b*m+a', f(M_ECHANGE_PRIX), None)]
    prix_b = [('c + m', 'c+m', f(M_SOMME_PRIX), None),
              ('Prix fixe ajouté', 'b+c*m', f(M_FIXE_A_TORT), None),
              ('Une seule', 'c', f(M_PRIX_UNE), None)]
    return formule_a, formule_b, prix_a, prix_b


def p1_v(contexte, tarif_a, tarif_b, u, question_m, variables, tirages):
    enonce = (contexte + '\n\n- ' + tarif_a + '\n- ' + tarif_b + '\n\n'
              r"On note $n$ le nombre de " + u + "s. Écris le prix à payer, en euros, avec chaque tarif."
              '\n\nTarif A : $p = ?$\n\nTarif B : $p = ?$\n\n'
              + question_m + '\n\nTarif A : $?$ €\n\nTarif B : $?$ €\n\nLe tarif le moins cher est…'
              '\n\n```choix\nmelanger: non\n- le tarif A\n- le tarif B\n```')
    v = tirage({'statement': enonce, 'variables': [], 'conditions': [],
                'blanks': [{'expectedAnswer': '{{b}}+{{a}}n'}, {'expectedAnswer': '{{c}}n'},
                           {'expectedAnswer': '{{eval:b+a*m}}'}, {'expectedAnswer': '{{eval:c*m}}'},
                           {'expectedAnswer': '{{r}}'}],
                'correction': {'steps': [
                    r"Tarif A : le prix fixe ${{b}}$ € se paie une fois, et ${{a}}$ € pour chaque " + u
                    + r" : $p = " + PRIM + r"{{{b}} + {{a}}n}$.",
                    r"Tarif B : ${{c}}$ € pour chaque " + u + r" : $p = " + PRIM + r"{{{c}}n}$.",
                    r"Pour $n = {{m}}$ : tarif A, ${{b}} + {{a}} \times {{m}} = " + PRIM + r"{{{eval:b+a*m}}}$ € ;"
                    r" tarif B, ${{c}} \times {{m}} = " + PRIM + r"{{{eval:c*m}}}$ €.",
                    r"Le moins cher est donc {{if:r==0|le tarif A|le tarif B}}."]},
                'hint': r"Qu'est-ce qui se paie une seule fois ? Qu'est-ce qui se répète pour chaque " + u + " ?"},
               variables, ['b+a*m!=c*m', 'a!=b'])
    return v


P1_R = ('r', 'eval:1-min(max(c*m-b-a*m,0),1)')
P1_DEF = [
    (r"Au cinéma du quartier, on peut choisir entre deux tarifs.",
     r"Tarif A : une carte à ${{b}}$ €, puis ${{a}}$ € par séance ;",
     r"Tarif B : ${{c}}$ € par séance, sans carte.",
     'séance', r"Combien paie-t-on pour ${{m}}$ séances ?",
     [('b', '10..20'), ('a', '4..6'), ('c', '7..9'), ('m', '2..9')], (R(10, 20), R(4, 6), R(7, 9), R(2, 9))),
    (r"Un loueur de vélos propose deux tarifs.",
     r"Tarif A : ${{b}}$ € de frais d'inscription, puis ${{a}}$ € par heure ;",
     r"Tarif B : ${{c}}$ € par heure.",
     'heure', r"Combien paie-t-on pour ${{m}}$ heures ?",
     [('b', '5..9'), ('a', '2..3'), ('c', '4..6'), ('m', '2..8')], (R(5, 9), R(2, 3), R(4, 6), R(2, 8))),
    (r"La piscine propose deux tarifs.",
     r"Tarif A : un abonnement à ${{b}}$ €, puis ${{a}}$ € par entrée ;",
     r"Tarif B : ${{c}}$ € par entrée, sans abonnement.",
     'entrée', r"Combien paie-t-on pour ${{m}}$ entrées ?",
     [('b', '20..30'), ('a', '2..3'), ('c', '5..7'), ('m', '3..12')], (R(20, 30), R(2, 3), R(5, 7), R(3, 12))),
]
P1_VARIATIONS = []
for vi, (ctx, ta, tb, u, qm, variables, (Bs, As, Cs, Ms)) in enumerate(P1_DEF):
    P1_VARIATIONS.append(p1_v(ctx, ta, tb, u, qm, variables + [P1_R], None))
    ts = [{'b': b, 'a': a, 'c': c, 'm': m} for b in Bs for a in As for c in Cs for m in Ms
          if b + a * m != c * m and a != b]
    fa, fb, pa, pb = p1_err(u)
    CASES.append(('11-P1-comparer-deux-tarifs', vi, 0, ts, 'b+a*n', fa))
    CASES.append(('11-P1-comparer-deux-tarifs', vi, 1, ts, 'c*n', fb))
    CASES.append(('11-P1-comparer-deux-tarifs', vi, 2, ts, 'b+a*m', pa))
    CASES.append(('11-P1-comparer-deux-tarifs', vi, 3, ts, 'c*m', pb))

ajouter('11-P1-comparer-deux-tarifs', modele(
    'Problème : une formule pour comparer deux tarifs', N_GEN, '5-098', P1_VARIATIONS, [],
    "Deux tarifs (cinéma, vélo, piscine) : écrire la formule de chacun en fonction de n (prix fixe + prix par"
    " unité, prix par unité seul), calculer les deux prix pour une valeur, choisir le moins cher", delay=90,
    options={'constraints': {'products': 'off'}}))

# =============================================================================================
# 5. Entrées et sorties d'un programme (5-101)
# =============================================================================================

M_ORDRE = "Tu as fait les deux instructions dans l'autre ordre : le programme multiplie d'abord, puis ajoute."
M_ENTREE = "C'est le nombre tapé, l'entrée : la sortie est le nombre que dit le lutin à la fin."
M_OUBLI = "Tu t'es arrêté après la première instruction : le programme ajoute encore {{b}} avant de dire le résultat."
AL1_ERR = lambda x: [('Ordre inversé', f'({x}+b)*a', M_ORDRE, None),
                     ('Entrée recopiée', x, M_ENTREE, None),
                     ('Seconde instruction oubliée', f'a*{x}', M_OUBLI, None)]


def scratch(question, nom, var):
    return ('```scratch\nquand @greenFlag est cliqué\ndemander [' + question + '] et attendre\n'
            'mettre [' + var + ' v] à ((réponse) * ({{a}}))\n'
            'mettre [' + var + ' v] à ((' + var + ') + ({{b}}))\n'
            'dire (' + var + ')\n```')


def al1_v(intro, question, var, ligne1, ligne2, hint, variables):
    tableau = (f"| {ligne1} | ${{{{x1}}}}$ | ${{{{x2}}}}$ | ${{{{x3}}}}$ |\n|---|---|---|---|\n"
               f"| {ligne2} | $?$ | $?$ | $?$ |")
    return tirage({'statement': intro + '\n\n' + scratch(question, var, var) + '\n\n'
                   'On lance le programme trois fois, en tapant chaque fois un des nombres du tableau.'
                   ' Complète le tableau.\n\n' + tableau,
                   'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '{{eval:a*x1+b}}'}, {'expectedAnswer': '{{eval:a*x2+b}}'},
                              {'expectedAnswer': '{{eval:a*x3+b}}'}],
                   'correction': {'steps': [
                       r"L'**entrée** est le nombre tapé ; la **sortie** est le nombre que dit le lutin. Le programme"
                       r" multiplie l'entrée par ${{a}}$, puis ajoute ${{b}}$.",
                       r"${{x1}} \times {{a}} + {{b}} = " + PRIM + r"{{{eval:a*x1+b}}}$ ; ${{x2}} \times {{a}} + {{b}}"
                       r" = " + PRIM + r"{{{eval:a*x2+b}}}$ ; ${{x3}} \times {{a}} + {{b}} = " + PRIM
                       + r"{{{eval:a*x3+b}}}$.",
                       r"La sortie dépend de l'entrée : c'est un tableau de valeurs."]},
                   'hint': hint}, variables, ['x1<x2', 'x2<x3'])


AL1_VARS = [('a', '2..5'), ('b', '1..9'), ('x1', '1..3'), ('x2', '4..6'), ('x3', '7..10')]
ajouter('12-AL1-programme-tableau-de-valeurs', modele(
    'Programme : entrée, sortie et tableau de valeurs', N_VAR, '5-101',
    [al1_v("Voici un programme.", 'Choisis un nombre.', 'résultat', 'Nombre tapé (entrée)',
           'Nombre dit (sortie)', r"Pour l'entrée ${{x1}}$ : que fait la première instruction ? Et la seconde ?",
           AL1_VARS),
     al1_v("Ce programme calcule le prix d'une commande de livres d'occasion, frais de port compris.",
           'Combien de livres ?', 'prix', 'Nombre de livres (entrée)', 'Prix dit (sortie), en €',
           r"Pour ${{x1}}$ livres : que fait la première instruction ? Et la seconde ?", AL1_VARS)],
    [], "Programme Scratch « × a puis + b » (programme de calcul, prix d'une commande) : la sortie pour trois"
    " entrées, dans un tableau (erreurs : ordre inversé, entrée recopiée, seconde instruction oubliée)",
    'algorithm', delay=60))
AL1_TIRAGES = [{'a': a, 'b': b, 'x1': x1, 'x2': x2, 'x3': x3} for a in R(2, 5) for b in R(1, 9)
               for x1 in R(1, 3) for x2 in R(4, 6) for x3 in R(7, 10)]
for vi in range(2):
    for ci, x in enumerate(['x1', 'x2', 'x3']):
        CASES.append(('12-AL1-programme-tableau-de-valeurs', vi, ci, AL1_TIRAGES, f'a*{x}+b', AL1_ERR(x)))

# =============================================================================================
# 6. Lire un graphique cartésien (5-095, 5-096)
# =============================================================================================

ajouter('13-C8-carte-graphique-cartesien', modele(
    'Cours : le graphique cartésien (carte)', N_GEN, '5-096',
    [carte_v(r"Comment lire un **graphique cartésien** ?",
             [r"La grandeur dont on part est sur l'axe **horizontal** (les abscisses) ; celle qui en dépend, sur"
              r" l'axe **vertical** (les ordonnées).",
              r"Chaque colonne d'un tableau de valeurs donne un point : (valeur de départ ; valeur obtenue). La"
              r" colonne $2$ | $16$ donne le point $(2 ; 16)$ : à $2$ sur l'axe horizontal, à $16$ sur l'axe"
              r" vertical.",
              r"« L'ordonnée du point d'abscisse $2$ » : on part de $2$ sur l'axe horizontal, on monte jusqu'à la"
              r" courbe, puis on lit la valeur sur l'axe vertical.",
              r"Dans l'autre sens, on part de l'axe vertical, on va à l'horizontale jusqu'à la courbe, puis on"
              r" descend lire l'abscisse."],
             r"Sur quel axe place-t-on la grandeur dont on part ?")],
    [], "Carte de cours : abscisse, ordonnée ; une colonne d'un tableau = un point ; lire l'ordonnée du point"
    " d'abscisse 2", 'course', carte=True, delay=30))

ajouter('14-C9-vrai-faux-graphique-cartesien', modele(
    'Cours : vrai ou faux sur le graphique cartésien', N_GEN, '5-095',
    [vrai_faux(r"Dans un repère, le point de coordonnées $({{a}} ; {{b}})$ est à ${{a}}$ sur l'axe horizontal.",
               True,
               [r"La première coordonnée, l'abscisse ${{a}}$, se lit sur l'axe horizontal ; la seconde,"
                r" l'ordonnée ${{b}}$, sur l'axe vertical."],
               r"Laquelle des deux coordonnées est l'abscisse ?",
               [('a', '1..9'), ('b', '1..9')], ['a!=b']),
     vrai_faux(r"Sur un graphique cartésien, l'ordonnée d'un point se lit sur l'axe horizontal.", False,
               [r"L'ordonnée se lit sur l'axe **vertical** ; c'est l'abscisse qui se lit sur l'axe horizontal."],
               r"Sur quel axe lit-on l'abscisse ?"),
     vrai_faux("Le tableau donne la hauteur d'une plante selon son âge.\n\n"
               "| Âge (semaines) | ${{a}}$ |\n|---|---|\n| Hauteur (cm) | ${{b}}$ |\n\n"
               r"Cette colonne donne le point de coordonnées $({{b}} ; {{a}})$.", False,
               [r"La valeur de départ, l'âge, est l'abscisse ; la valeur obtenue, la hauteur, est l'ordonnée.",
                r"Le point est $({{a}} ; {{b}})$ : l'ordre compte."],
               r"Quelle grandeur va sur l'axe horizontal ?",
               [('a', '2..6'), ('b', '8..15')])],
    specs_vf(0, True, {'a': 3, 'b': 7}) + specs_vf(1, False) + specs_vf(2, False, {'a': 4, 'b': 10}),
    "Vrai ou faux : l'abscisse sur l'axe horizontal ; l'ordonnée ne se lit pas sur l'axe horizontal ; une colonne"
    " a | b donne le point (a ; b), pas (b ; a)", 'course'))

ajouter('15-M4-methode-lire-un-graphique', modele(
    'Méthode : lire un graphique cartésien', N_GEN, '5-096',
    [choix(r"Pour lire sur une courbe la valeur qui correspond à l'abscisse ${{a}}$, on…",
           r"part de ${{a}}$ sur l'axe horizontal, monte jusqu'à la courbe, puis lit l'ordonnée sur l'axe vertical",
           [r"part de ${{a}}$ sur l'axe vertical, va jusqu'à la courbe, puis lit la valeur sur l'axe horizontal",
            r"lit l'ordonnée du point le plus haut de la courbe",
            r"compte ${{a}}$ carreaux vers le haut à partir de l'origine"],
           [r"L'abscisse ${{a}}$ est sur l'axe horizontal : on part de là, on monte à la verticale jusqu'à la"
            r" courbe, puis on lit l'ordonnée à l'horizontale."],
           r"Sur quel axe se trouve l'abscisse ${{a}}$ ?",
           [('a', '2..9')]),
     choix(r"Pour trouver les abscisses des points d'une courbe dont l'ordonnée est ${{b}}$, on…",
           r"part de ${{b}}$ sur l'axe vertical, va à l'horizontale jusqu'à la courbe, puis descend lire"
           r" l'abscisse",
           [r"part de ${{b}}$ sur l'axe horizontal, monte jusqu'à la courbe, puis lit l'ordonnée",
            r"lit l'abscisse du point le plus haut de la courbe",
            r"lit l'ordonnée du point d'abscisse ${{b}}$"],
           [r"L'ordonnée ${{b}}$ est sur l'axe vertical : on part de là, à l'horizontale ; à chaque point de la"
            r" courbe rencontré, on descend lire l'abscisse. Il peut y en avoir plusieurs."],
           r"Sur quel axe se trouve l'ordonnée ${{b}}$ ?",
           [('b', '2..9')]),
     choix(r"Une colonne d'un tableau de valeurs donne : temps ${{a}}$ min, hauteur ${{b}}$ cm. Le temps est en"
           r" abscisse. Pour placer ce point, on…",
           r"se place à ${{a}}$ sur l'axe horizontal, puis on monte jusqu'à la hauteur ${{b}}$",
           [r"se place à ${{b}}$ sur l'axe horizontal, puis on monte jusqu'à la hauteur ${{a}}$",
            r"place un point à ${{a}}$ sur l'axe horizontal et un autre à ${{b}}$ sur l'axe vertical",
            r"place le point à ${{eval:a+b}}$ sur l'axe horizontal"],
           [r"Le point a pour coordonnées $({{a}} ; {{b}})$ : l'abscisse ${{a}}$ d'abord, sur l'axe horizontal,"
            r" puis l'ordonnée ${{b}}$, à la verticale."],
           r"Quelles sont les coordonnées du point ?",
           [('a', '2..6'), ('b', '8..15')])],
    specs_choix(0, 'Horizontal, monter, lire à gauche', ['axe vertical', 'point le plus haut', 'carreaux'],
                {'a': 4})
    + specs_choix(1, 'Vertical, horizontale, descendre', ['axe horizontal', 'point le plus haut', 'ordonnée'],
                  {'b': 5})
    + specs_choix(2, '(a ; b)', ['(b ; a)', 'deux points', 'a + b'], {'a': 3, 'b': 10}),
    "Choisir sans lire le chemin de lecture d'un graphique : ordonnée d'une abscisse, abscisses d'une ordonnée,"
    " placer le point d'une colonne", 'method', delay=30))

# =============================================================================================
# 7. Interpréter un graphique cartésien (5-143)
# =============================================================================================

ajouter('16-C10-carte-interpreter-un-graphique', modele(
    'Cours : interpréter un graphique cartésien (carte)', N_GEN, '5-143',
    [carte_v(r"Comment **interpréter** un graphique cartésien ?",
             [r"Quand la courbe **monte** de gauche à droite, la grandeur **augmente** ; quand elle **descend**,"
              r" la grandeur **diminue**.",
              r"Le point le plus haut donne la plus grande valeur, et son abscisse dit **quand** elle est atteinte.",
              r"« Pour quelles valeurs la grandeur dépasse-t-elle $10$ ? » : on trace la droite horizontale"
              r" d'ordonnée $10$, on regarde la partie de la courbe **au-dessus**, et on lit ses abscisses."],
             r"Que fait la courbe quand la grandeur augmente ?")],
    [], "Carte de cours : courbe qui monte ou descend ; le point le plus haut ; dépasser un seuil (droite"
    " horizontale)", 'course', carte=True, delay=30))

COURBE_C11 = ("```courbe\nx: -1 ; 7\ny: -1 ; 16\ngrille: 1 ; 1\naxes: x = Temps (h) ; y = Température (°C)\n"
              "données: (0 ; {{y0}}) ; (1 ; {{y1}}) ; (2 ; {{y2}}) ; (3 ; {{y3}}) ; (4 ; {{y4}}) ; (5 ; {{y5}}) ;"
              " (6 ; {{y6}})\ntaille: moyenne\ndescription: Courbe des températures : elle monte de 0 h à 3 h, puis"
              " redescend jusqu'à 6 h.\n```")
C11_VARS = [('y0', '2..4'), ('d1', '1..3'), ('d2', '1..3'), ('d3', '1..3'), ('d4', '1..2'), ('d5', '1..2'),
            ('d6', '1..2'), ('y1', 'eval:y0+d1'), ('y2', 'eval:y1+d2'), ('y3', 'eval:y2+d3'), ('y4', 'eval:y3-d4'),
            ('y5', 'eval:y4-d5'), ('y6', 'eval:y5-d6')]

ajouter('17-C11-vrai-faux-interpreter-un-graphique', modele(
    'Cours : vrai ou faux sur l\'interprétation d\'un graphique', N_GEN, '5-143',
    [vrai_faux("Le graphique donne la température d'une salle selon le temps écoulé.\n\n" + COURBE_C11
               + "\n\nEntre $0$ h et $3$ h, la température augmente.", True,
               [r"De $0$ h à $3$ h, la courbe monte de gauche à droite : la température passe de ${{y0}}$ °C à"
                r" ${{y3}}$ °C, elle augmente.",
                r"Après $3$ h, la courbe descend : la température diminue."],
               r"Entre $0$ h et $3$ h, la courbe monte-t-elle ou descend-elle ?", C11_VARS),
     vrai_faux(r"Pour savoir quand une grandeur dépasse $10$, on regarde les points de sa courbe situés au-dessus"
               r" de la droite horizontale d'ordonnée $10$.", True,
               [r"Au-dessus de cette droite, les ordonnées sont plus grandes que $10$ : la grandeur dépasse $10$."
                r" On lit alors les abscisses de ces points."],
               r"Que valent les ordonnées des points au-dessus de cette droite ?"),
     vrai_faux(r"Sur un graphique, le point le plus haut de la courbe est toujours celui qui a la plus grande"
               r" abscisse.", False,
               [r"Le point le plus haut a la plus grande **ordonnée** ; il peut être au milieu de la courbe, si la"
                r" grandeur monte puis redescend.",
                r"Le point de plus grande abscisse est le plus à droite, pas forcément le plus haut."],
               r"« Le plus haut », c'est sur quel axe ?")],
    specs_vf(0, True, {'y0': 3, 'd1': 2, 'd2': 2, 'd3': 1, 'd4': 1, 'd5': 2, 'd6': 1}) + specs_vf(1, True)
    + specs_vf(2, False),
    "Vrai ou faux : la courbe monte, la grandeur augmente ; dépasser 10 = au-dessus de la droite d'ordonnée 10 ;"
    " le point le plus haut n'est pas forcément le plus à droite", 'course'))

ajouter('18-M5-methode-question-sur-un-graphique', modele(
    'Méthode : répondre à une question sur un graphique', N_GEN, '5-143',
    [choix(r"Sur le graphique d'une grandeur, pour savoir à partir de quand elle dépasse ${{k}}$, on regarde…",
           r"la partie de la courbe au-dessus de la droite horizontale d'ordonnée ${{k}}$, et ses abscisses",
           [r"le point de la courbe d'abscisse ${{k}}$",
            r"la partie de la courbe à droite de la droite verticale d'abscisse ${{k}}$",
            r"le point le plus haut de la courbe"],
           [r"${{k}}$ est une valeur de la grandeur, donc une ordonnée : on trace la droite horizontale"
            r" d'ordonnée ${{k}}$, et la partie de la courbe au-dessus montre quand la grandeur dépasse ${{k}}$."],
           r"${{k}}$ est-il une valeur de la grandeur ou une valeur de départ ?",
           [('k', '5..15')]),
     choix(r"Sur le graphique d'une grandeur, pour savoir **quand** elle est la plus grande, on regarde…",
           r"le point le plus haut de la courbe, et on lit son abscisse",
           [r"le point le plus haut de la courbe, et on lit son ordonnée",
            r"le point le plus à droite de la courbe",
            r"le point où la courbe coupe l'axe vertical"],
           [r"La plus grande valeur est l'ordonnée du point le plus haut ; « quand » demande l'instant, qui se lit"
            r" en abscisse."],
           r"« Quand » : sur quel axe lit-on la réponse ?"),
     choix(r"Sur le graphique d'une grandeur, pour savoir si elle augmente entre les abscisses ${{a}}$ et"
           r" ${{eval:a+2}}$, on regarde…",
           r"si la courbe monte de gauche à droite entre les abscisses ${{a}}$ et ${{eval:a+2}}$",
           [r"si la courbe est au-dessus de l'axe horizontal entre ${{a}}$ et ${{eval:a+2}}$",
            r"si ${{eval:a+2}}$ est plus grand que ${{a}}$",
            r"si l'ordonnée du point d'abscisse ${{eval:a+2}}$ est plus grande que ${{eval:a+2}}$"],
           [r"Une grandeur augmente quand sa courbe monte de gauche à droite : on suit la courbe de l'abscisse"
            r" ${{a}}$ à l'abscisse ${{eval:a+2}}$."],
           r"À quoi ressemble la courbe d'une grandeur qui augmente ?",
           [('a', '1..5')])],
    specs_choix(0, 'Droite horizontale', ['abscisse k', 'droite verticale', 'point le plus haut'], {'k': 10})
    + specs_choix(1, 'Plus haut, abscisse', ['plus haut, ordonnée', 'plus à droite', 'axe vertical'])
    + specs_choix(2, 'La courbe monte', ['au-dessus de l\'axe', 'b > a', 'ordonnée > abscisse'], {'a': 2}),
    "Choisir sans lire quelle partie d'un graphique regarder : dépasser k, le moment du maximum, augmenter entre"
    " deux abscisses", 'method', delay=30))

# --- P2 : lire et interpréter une courbe en situation (5-096, 5-143) -------------------------------

def indic(nom, idx):
    return '+'.join(f'{nom}{j}*(1-min(abs({idx}-{j}),1))' for j in range(7))


M_ABSCISSE = "Tu as recopié {x} : la valeur demandée se lit sur l'axe vertical."
M_PLUS = "Lecture décalée d'une graduation vers le haut : suis bien l'horizontale du point jusqu'à l'axe vertical."
M_MOINS = "Lecture décalée d'une graduation vers le bas : suis bien l'horizontale du point jusqu'à l'axe vertical."
M_SEUIL = "Tu as recopié la valeur {k} : l'instant demandé se lit sur l'axe horizontal."
M_TOT = "Une graduation trop tôt : à cet instant, la courbe est encore sous la droite d'ordonnée {k}."
M_TARD = "Une graduation trop tard : la courbe atteint déjà {k} un peu avant."
P2_LECT = lambda x: [('Abscisse recopiée', 't', M_ABSCISSE.format(x=x), None),
                     ('Graduation au-dessus', 'v+1', M_PLUS, None),
                     ('Graduation au-dessous', 'v-1', M_MOINS, None)]
P2_INST = lambda k: [('Seuil recopié', 'k', M_SEUIL.format(k=k), None),
                     ('Trop tôt', 'm-1', M_TOT.format(k=k), None),
                     ('Trop tard', 'm+1', M_TARD.format(k=k), None)]
P2_VARS = ([('y0', '2..4')] + [(f'd{j}', '1..2') for j in range(1, 7)]
           + [(f'y{j}', f'eval:y{j - 1}+d{j}') for j in range(1, 7)]
           + [('t', '1..6'), ('m', '2..5'), ('v', 'eval:' + indic('y', 't')), ('k', 'eval:' + indic('y', 'm'))])


def p2_v(intro, axes, xu, yu, q1, q2, unite_x, unite_y, hint):
    courbe = ("```courbe\nx: -1 ; 7\ny: -1 ; 17\ngrille: 1 ; 1\naxes: " + axes + "\n"
              "données: (0 ; {{y0}}) ; (1 ; {{y1}}) ; (2 ; {{y2}}) ; (3 ; {{y3}}) ; (4 ; {{y4}}) ; (5 ; {{y5}}) ;"
              " (6 ; {{y6}})\ntaille: moyenne\ndescription: Courbe qui monte de 0 à 6.\n```")
    return tirage({'statement': intro + '\n\n' + courbe + '\n\n' + q1 + '\n\n' + q2,
                   'variables': [], 'conditions': ['t!=m'],
                   'blanks': [{'expectedAnswer': '{{v}}'}, {'expectedAnswer': '{{m}}'}],
                   'correction': {'steps': [
                       r"On part de ${{t}}$ sur l'axe horizontal, on monte jusqu'à la courbe, puis on lit sur l'axe"
                       r" vertical : $" + PRIM + r"{{{v}}}$" + unite_y + ".",
                       r"On part de ${{k}}$ sur l'axe vertical, à l'horizontale jusqu'à la courbe, puis on descend"
                       r" lire l'abscisse : la grandeur atteint ${{k}}$ au bout de $" + PRIM + r"{{{m}}}$" + unite_x
                       + ".",
                       r"Comme la courbe monte, elle reste ensuite au-dessus de ${{k}}$."]},
                   'hint': hint}, P2_VARS, None)


P2_DEF = [
    ("On remplit une cuve. Le graphique donne la hauteur d'eau, en dm, selon le temps écoulé, en minutes.",
     'x = Temps (min) ; y = Hauteur (dm)', 'le temps', 'la hauteur',
     r"Quelle est la hauteur d'eau au bout de ${{t}}$ min ? $?~\unit{dm}$",
     r"Au bout de combien de minutes la hauteur d'eau atteint-elle ${{k}}~\unit{dm}$ ? $?~\unit{min}$",
     r'~\unit{min}', r'~\unit{dm}', r"Quelle grandeur est sur l'axe horizontal ? Et sur l'axe vertical ?"),
    ("Lina fait une randonnée. Le graphique donne la distance parcourue, en km, selon la durée de marche, en"
     " heures.",
     'x = Durée (h) ; y = Distance (km)', 'la durée', 'la distance',
     r"Quelle distance Lina a-t-elle parcourue au bout de ${{t}}$ h ? $?~\unit{km}$",
     r"Au bout de combien d'heures Lina a-t-elle parcouru ${{k}}~\unit{km}$ ? $?~\unit{h}$",
     r'~\unit{h}', r'~\unit{km}', r"Quelle grandeur est sur l'axe horizontal ? Et sur l'axe vertical ?"),
    ("Le graphique donne la hauteur d'une plante, en cm, selon son âge, en semaines.",
     'x = Âge (semaines) ; y = Hauteur (cm)', "l'âge", 'la hauteur',
     r"Quelle est la hauteur de la plante à ${{t}}$ semaines ? $?~\unit{cm}$",
     r"À quel âge, en semaines, la plante atteint-elle ${{k}}~\unit{cm}$ ? $?$ semaines",
     r' semaines', r'~\unit{cm}', r"Quelle grandeur est sur l'axe horizontal ? Et sur l'axe vertical ?"),
]
X_RECOPIE = ['le temps', 'la durée', "l'âge"]
P2_VARIATIONS = [p2_v(*d) for d in P2_DEF]
ajouter('19-P2-lire-et-interpreter-une-courbe', modele(
    'Problème : lire et interpréter une courbe en situation', N_GEN, '5-143', P2_VARIATIONS, [],
    "Courbe croissante en situation (cuve, randonnée, plante) : lire une valeur, puis l'instant où la grandeur"
    " atteint k (erreurs : abscisse recopiée, graduation voisine ; seuil recopié, une graduation trop tôt ou trop"
    " tard)", delay=60))


def p2_tirages():
    out = []
    import itertools
    for y0 in R(2, 4):
        for ds in itertools.product([1, 2], repeat=6):
            ys = [y0]
            for d in ds:
                ys.append(ys[-1] + d)
            for t in R(1, 6):
                for m in R(2, 5):
                    if t != m:
                        out.append({'y0': y0, **{f'd{j + 1}': ds[j] for j in range(6)}, 't': t, 'm': m,
                                    'v': ys[t], 'k': ys[m]})
    return out


P2_TIRAGES = p2_tirages()
for vi in range(3):
    CASES.append(('19-P2-lire-et-interpreter-une-courbe', vi, 0, P2_TIRAGES, 'v', P2_LECT(X_RECOPIE[vi])))
    CASES.append(('19-P2-lire-et-interpreter-une-courbe', vi, 1, P2_TIRAGES, 'm', P2_INST('{{k}}')))

# Ordre affiché des étapes à ranger sous le tirage des specs (ranger-attendus.ts), par variation.
ORDRES = {'M2': {0: ['3', '0', '1', '2']}}


# =============================================================================================
# Vérification sur tous les tirages, puis écriture des erreurs et de leurs specs
# =============================================================================================

def ev(expr, t, n=None):
    env = {k: Fr(v) for k, v in t.items()}
    if n is not None:
        env['n'] = Fr(n)
    return Fr(eval(expr, {'__builtins__': {}, 'min': min, 'max': max, 'abs': abs}, env))


def valeur(expr, t):
    """Formule en n : comparée en deux valeurs de n ; sinon un nombre."""
    if 'n' in expr:
        return (ev(expr, t, Fr(7, 3)), ev(expr, t, Fr(-11, 5)))
    return ev(expr, t)


def verifier_cases():
    soucis = 0
    for nom, vi, ci, ts, juste, errs in CASES:
        for t in ts:
            j = valeur(juste, t)
            vals = [valeur(x[1], t) for x in errs]
            if j in vals or len(set(vals)) < len(vals):
                soucis += 1
                if soucis < 20:
                    print('SOUCI', nom, vi, ci, t, j, vals)
        print(f'  {nom} v{vi} case {ci} : {len(ts)} tirages')
    print('soucis :', soucis)
    return soucis


def gabarit(x):
    label, expr, message, tape = x
    if tape:
        return tape
    return '{{eval:' + expr + '}}'


def tape_val(expr, t):
    q = ev(expr, t)
    assert q.denominator == 1
    return str(q.numerator)


def tape_formule(gab, t):
    out = gab
    for k, v in t.items():
        out = out.replace('{{' + k + '}}', str(v))
    return out


def poser_erreurs():
    for nom, mod in MODELES:
        specs = []
        for vi, v in enumerate(mod['variations']):
            cas = [c for c in CASES if c[0] == nom and c[1] == vi]
            if not cas:
                continue
            t = cas[0][3][len(cas[0][3]) // 2]
            justes = []
            for ci, b in enumerate(v['blanks']):
                e = b['expectedAnswer']
                c = [x for x in cas if x[2] == ci]
                if c:
                    justes.append(tape_formule(e, t) if 'n' in c[0][4] else tape_val(c[0][4], t))
                elif e == '{{r}}':
                    justes.append('0' if t['b'] + t['a'] * t['m'] < t['c'] * t['m'] else '1')
                else:
                    justes.append(e)
            var = {k: t[k] for k in t if k in {x['name'] for x in v.get('variables', [])} and not
                   next(x for x in v['variables'] if x['name'] == k)['expression'].startswith('eval:')}
            specs.append(spec('Juste', vi, justes, 'correct', var))
            for (_, _, ci, _, juste, errs) in cas:
                b = v['blanks'][ci]
                b['expectedErrors'] = [erreur(gabarit(x), x[2], x[0]) for x in errs]
                for x in errs:
                    rep = list(justes)
                    rep[ci] = tape_formule(x[3], t) if x[3] else tape_val(x[1], t)
                    specs.append(spec('Erreur : ' + x[0] + f' (case {ci + 1})', vi, rep, 'incorrect', var,
                                      MESSAGES.get((nom, vi, ci, x[0]), resoudre(x[2], t))))
        if specs:
            mod['testSpecs'] = specs + mod['testSpecs']


def resoudre(message, t):
    out = message
    for k, v in t.items():
        out = out.replace('{{' + k + '}}', str(v))
    return out


MESSAGES = {}   # (nom, vi, case, label) -> message « obtenu » du juge, s'il réécrit le message


def poser_specs_ranger():
    for nom, mod in MODELES:
        cle = nom.split('-')[1]
        if cle in ORDRES:
            for vi, ordre in sorted(ORDRES[cle].items()):
                if ordre:
                    mod['testSpecs'] = specs_ranger(vi, ordre) + mod['testSpecs']


def autres_formes():
    """P1 : la formule du tarif A écrite « an + b » est juste aussi."""
    for nom, mod in MODELES:
        if nom.startswith('11-P1'):
            ajout = []
            for s in mod['testSpecs']:
                if s['description'] == 'Juste':
                    v = s['variables']
                    rep = list(s['answers'])
                    rep[0] = f"{v['a']}n+{v['b']}"
                    ajout.append(spec('Juste : an + b, dans l\'autre ordre', s['variationIndex'], rep, 'correct', v))
            mod['testSpecs'] += ajout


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
    autres_formes()
    for nom, mod in MODELES:
        ecrire(sys.argv[1], nom, mod)
    print(len(MODELES), 'modèles écrits dans', sys.argv[1])
