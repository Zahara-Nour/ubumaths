"""Écrit les 15 modèles neufs du chantier series-4e-statistiques (4e, « Comparer des séries : moyenne,
médiane, étendue ») dans le dossier donné (scripts/questions/4-series-statistiques).

Phase 0 validée par David le 2026-12-21 : docs/archive/wip/series-4e-statistiques-progress.md, section
« Lot des modèles : phase 0 ».

Formes (comme le lot series-4e-calcul-litteral) :
- Cours : cartes à retourner (C1, C3, C5, C7 : `courseCard`, modèles à part, non évaluables) et vrai/faux
  (`melanger: non`, Vrai = 0, Faux = 1). Intention `course`.
- Méthodes : choix SIMPLE de la démarche, sans calcul (bonne proposition écrite en premier, index 0,
  options mélangées) ; M2 : étapes à ranger. Intention `method`.
- P1, P2 : données fixées par variation, deux cases, trois erreurs prévues par case, vérifiées par
  `verifier()` (ni la bonne réponse, ni deux erreurs égales dans une case).
Un coup de pouce par variation, qui ne donne jamais la réponse. Variables sans `e` ni `i`.

Rangement = nœud du point (lu en base) : 4-039 « moyenne » ; 4-040 « médiane » ; 4-041, 4-078 « étendue » ;
4-042, 4-043, 4-044 « Indicateurs ».

Usage : python3 docs/wip/questions/series-4e-statistiques.py scripts/questions/4-series-statistiques
        python3 docs/wip/questions/series-4e-statistiques.py --verifier
"""
import json
import os
import sys
from fractions import Fraction

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_IND = 'Statistiques > Indicateurs'
N_MOY = 'Statistiques > Indicateurs > moyenne'
N_MED = 'Statistiques > Indicateurs > médiane'
N_ETE = 'Statistiques > Indicateurs > étendue'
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


def vrai_faux(affirmation, vrai, steps, hint, variables=None, conditions=None):
    return tirage({'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
                   'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
                   'hint': hint}, variables, conditions)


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


def virgule(x):
    """Nombre à la française, en LaTeX : 12.5 → 12{,}5 (au plus deux décimales, sans zéro final)."""
    x = Fraction(x)
    assert (x * 100).denominator == 1, x
    s = ('%.2f' % float(x)).rstrip('0').rstrip('.')
    return s.replace('.', '{,}')


def rep(x):
    """Réponse attendue ou erreur prévue d'une case : {{eval:a/b;d}} (rendu comme celui des publiés)."""
    x = Fraction(x)
    virgule(x)
    return '{{eval:' + str(x.numerator) + ('/' + str(x.denominator) if x.denominator > 1 else '') + ';d}}'


def tape(x):
    """La même valeur, tapée par l'élève : 7,05."""
    return virgule(x).replace('{,}', ',')


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# =============================================================================================
# 1. Moyenne (4-039)
# =============================================================================================

ajouter('01-C1-carte-moyenne-ponderee', modele(
    'Cours : la moyenne pondérée d\'une série (carte)', N_MOY, '4-039',
    [carte_v(r"Comment calcule-t-on la **moyenne** d'une série donnée par un tableau d'effectifs ?",
             [r"**Moyenne** $=$ somme de toutes les valeurs $\div$ effectif total.",
              r"Avec un tableau d'effectifs ou un diagramme en barres, chaque valeur compte autant de fois que"
              r" son effectif : $\text{moyenne} = \dfrac{x_1 \times n_1 + x_2 \times n_2 + \cdots}"
              r"{n_1 + n_2 + \cdots}$.",
              r"Exemple : notes $8$, $12$, $15$ d'effectifs $3$, $5$, $2$ :"
              r" $\dfrac{8 \times 3 + 12 \times 5 + 15 \times 2}{3 + 5 + 2} = \dfrac{114}{10} = 11{,}4$.",
              r"Des **coefficients** jouent le rôle des effectifs : on divise par la somme des coefficients.",
              r"La moyenne est comprise entre la plus petite et la plus grande valeur, mais ce n'est pas"
              r" forcément une valeur de la série."],
             r"Combien de fois une valeur d'effectif $5$ compte-t-elle dans la somme ?")],
    [], "Carte de cours : moyenne = somme ÷ effectif total, formule avec les effectifs, exemple, coefficients,"
    " entre la plus petite et la plus grande valeur", 'course', carte=True, delay=30))

ajouter('02-C2-vrai-faux-moyenne-ponderee', modele(
    'Cours : vrai ou faux sur la moyenne pondérée', N_MOY, '4-039',
    [vrai_faux(r"Pour calculer la moyenne d'une série donnée par un tableau d'effectifs, on divise la somme"
               r" des produits « valeur × effectif » par le nombre de valeurs différentes.", False,
               [r"On divise par l'**effectif total**, la somme des effectifs : c'est le nombre de valeurs de la"
                r" série.",
                r"Le nombre de valeurs différentes, c'est le nombre de colonnes du tableau : il ne compte pas"
                r" les valeurs répétées."],
               r"Combien y a-t-il de valeurs en tout dans la série ?"),
     vrai_faux(r"La moyenne d'une série est toujours comprise entre la plus petite et la plus grande valeur"
               r" de la série.", True,
               [r"Chaque valeur est au plus égale à la plus grande : la somme est au plus l'effectif total fois"
                r" la plus grande valeur, donc la moyenne aussi est au plus la plus grande valeur.",
                r"De même, elle est au moins la plus petite valeur."],
               r"La moyenne peut-elle dépasser la meilleure note ?"),
     vrai_faux(r"Dans une moyenne, une note de coefficient $2$ compte comme deux notes de coefficient $1$.",
               True,
               [r"Un coefficient joue le rôle d'un effectif : une note de coefficient $2$ est comptée deux fois"
                r" dans la somme.",
                r"On divise ensuite par la somme des coefficients."],
               r"Un coefficient joue le rôle de quoi dans un tableau d'effectifs ?")],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True),
    "Vrai ou faux : diviser par l'effectif total, la moyenne entre la plus petite et la plus grande valeur, un"
    " coefficient compte comme un effectif", 'course'))

ajouter('03-M1-methode-moyenne-ponderee', modele(
    'Méthode : quel calcul pour une moyenne pondérée ?', N_MOY, '4-039',
    [choix(r"Des notes $8$, $12$ et $15$ ont pour effectifs $3$, $5$ et $2$. Pour calculer la note moyenne,"
           r" on calcule…",
           r"$(8 \times 3 + 12 \times 5 + 15 \times 2) \div 10$",
           [r"$(8 + 12 + 15) \div 3$",
            r"$(8 \times 3 + 12 \times 5 + 15 \times 2) \div 3$",
            r"$(3 + 5 + 2) \div 3$"],
           [r"Chaque note compte autant de fois que son effectif, et on divise par l'effectif total,"
            r" $3 + 5 + 2 = 10$.",
            r"$(8 + 12 + 15) \div 3$ oublie les effectifs ; diviser par $3$ compte les notes différentes, pas"
            r" les élèves ; $(3 + 5 + 2) \div 3$ est la moyenne des effectifs."],
           r"Combien d'élèves y a-t-il en tout ?"),
     choix(r"Une élève a eu ${{p}}$ (coefficient $1$), ${{q}}$ (coefficient $2$) et ${{r}}$"
           r" (coefficient $3$). Pour calculer sa moyenne, on calcule…",
           r"$({{p}} \times 1 + {{q}} \times 2 + {{r}} \times 3) \div 6$",
           [r"$({{p}} \times 1 + {{q}} \times 2 + {{r}} \times 3) \div 3$",
            r"$({{p}} + {{q}} + {{r}}) \div 3$",
            r"$({{p}} + {{q}} + {{r}}) \div 6$"],
           [r"Les coefficients jouent le rôle des effectifs : on divise par leur somme, $1 + 2 + 3 = 6$.",
            r"Diviser par $3$ compte les notes, pas leurs coefficients ; $({{p}} + {{q}} + {{r}})$ oublie les"
            r" coefficients."],
           r"Par quoi divise-t-on : le nombre de notes ou la somme des coefficients ?",
           [('p', '8..18'), ('q', '8..18'), ('r', '8..18')]),
     choix(r"Une série est donnée par un diagramme en barres. La hauteur de la barre placée au-dessus de la"
           r" valeur ${{v}}$ donne…",
           r"l'effectif de la valeur ${{v}}$",
           [r"la valeur ${{v}}$ elle-même",
            r"le rang de la valeur ${{v}}$ dans la série rangée",
            r"l'effectif total de la série"],
           [r"Sous chaque barre est écrite une valeur ; la hauteur de la barre est son effectif.",
            r"Pour la moyenne, on multiplie chaque valeur par la hauteur de sa barre, puis on divise par la"
            r" somme des hauteurs."],
           r"Que lit-on sur l'axe vertical d'un diagramme en barres ?",
           [('v', '5..15')])],
    specs_choix(0, 'Somme pondérée ÷ effectif total', ['sans effectifs', '÷ nombre de notes', 'moyenne des'
                                                         ' effectifs'])
    + specs_choix(1, 'Somme pondérée ÷ 6', ['÷ 3', 'sans coefficients', 'sans coefficients ÷ 6'],
                  {'p': 12, 'q': 9, 'r': 15})
    + specs_choix(2, 'Effectif', ['valeur', 'rang', 'effectif total'], {'v': 11}),
    "Choisir sans calculer : la moyenne d'un tableau d'effectifs, de notes à coefficients, la lecture d'un"
    " diagramme en barres", 'method'))

# =============================================================================================
# 2. Médiane (4-040)
# =============================================================================================

ajouter('04-C3-carte-mediane-petite-serie', modele(
    'Cours : la médiane d\'une petite série (carte)', N_MED, '4-040',
    [carte_v(r"Qu'est-ce que la **médiane** d'une série ? Comment la trouve-t-on ?",
             [r"On **range** d'abord les valeurs dans l'ordre croissant.",
              r"Effectif **impair** : la médiane est la valeur du milieu ; il y a autant de valeurs avant"
              r" qu'après. Avec $7$ valeurs, c'est la $4^{\text{e}}$.",
              r"Effectif **pair** : on prend la moyenne des deux valeurs du milieu. Avec $8$ valeurs, c'est la"
              r" moyenne de la $4^{\text{e}}$ et de la $5^{\text{e}}$.",
              r"Au moins la moitié des valeurs sont **inférieures ou égales** à la médiane, et au moins la"
              r" moitié sont **supérieures ou égales**."],
             r"Que faut-il faire aux valeurs avant de chercher le milieu ?")],
    [], "Carte de cours : ranger, effectif impair (valeur du milieu) ou pair (moyenne des deux du milieu), ce"
    " que dit la médiane", 'course', carte=True, delay=30))

ajouter('05-C4-vrai-faux-mediane-petite-serie', modele(
    'Cours : vrai ou faux sur la médiane d\'une petite série', N_MED, '4-040',
    [vrai_faux(r"Pour trouver la médiane d'une série, on commence par ranger ses valeurs dans l'ordre"
               r" croissant.", True,
               [r"La médiane est la valeur du milieu de la série **rangée** : sans ranger, le milieu de la liste"
                r" ne veut rien dire.",
                r"On range, on compte, puis on cherche le milieu."],
               r"Le milieu d'une liste en désordre a-t-il un sens ?"),
     vrai_faux(r"La médiane d'une série est toujours une des valeurs de la série.", False,
               [r"Avec un effectif pair, la médiane est la moyenne des deux valeurs du milieu.",
                r"Par exemple, pour $3$ ; $5$ ; $8$ ; $10$, la médiane est $\dfrac{5 + 8}{2} = 6{,}5$, qui"
                r" n'est pas une valeur de la série."],
               r"Que se passe-t-il quand l'effectif est pair ?"),
     vrai_faux(r"La médiane et la moyenne d'une série sont toujours égales.", False,
               [r"Pour $2$ ; $3$ ; $10$, la médiane est $3$ et la moyenne est $\dfrac{2 + 3 + 10}{3} = 5$.",
                r"La médiane est la valeur du milieu ; la moyenne tient compte de la taille de chaque valeur."],
               r"Essaie avec trois nombres dont un très grand.")],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, False),
    "Vrai ou faux : ranger d'abord, la médiane n'est pas toujours une valeur de la série, médiane et moyenne"
    " ne sont pas toujours égales", 'course'))

ETAPES_M2 = [r"Ranger les valeurs dans l'ordre croissant",
             r"Compter les valeurs : l'effectif total"]
ajouter('06-M2-methode-mediane-etapes', modele(
    'Méthode : trouver la médiane d\'une petite série, les étapes', N_MED, '4-040',
    [ranger(r"On veut trouver la médiane d'une série de $9$ valeurs, écrites dans le désordre."
            r"\n\nRange les étapes dans l'ordre.",
            [ETAPES_M2[0], ETAPES_M2[1] + r" ($9$, un nombre impair)",
             r"Repérer la valeur du milieu : la $5^{\text{e}}$, avec $4$ valeurs avant et $4$ après",
             r"Conclure : la médiane est cette $5^{\text{e}}$ valeur"],
            [r"On range d'abord : le milieu n'a de sens que dans une série rangée.",
             r"$9$ est impair : une seule valeur au milieu, la $5^{\text{e}}$."],
            r"Quelle étape faut-il faire avant de chercher le milieu ?"),
     ranger(r"On veut trouver la médiane d'une série de $10$ valeurs, écrites dans le désordre."
            r"\n\nRange les étapes dans l'ordre.",
            [ETAPES_M2[0], ETAPES_M2[1] + r" ($10$, un nombre pair)",
             r"Repérer les deux valeurs du milieu : la $5^{\text{e}}$ et la $6^{\text{e}}$",
             r"Conclure : la médiane est la moyenne de ces deux valeurs"],
            [r"On range d'abord : le milieu n'a de sens que dans une série rangée.",
             r"$10$ est pair : deux valeurs au milieu, la $5^{\text{e}}$ et la $6^{\text{e}}$ ; la médiane est"
             r" leur moyenne."],
            r"Quelle étape faut-il faire avant de chercher le milieu ?")],
    [], "Étapes à ranger pour trouver une médiane : ranger, compter, repérer le milieu, conclure (effectif"
    " impair, puis pair)", 'method', delay=40))

ajouter('07-M3-methode-place-mediane', modele(
    'Méthode : la place de la médiane dans une série rangée', N_MED, '4-040',
    [choix(r"Une série de ${{n}}$ valeurs est rangée dans l'ordre croissant. Sa médiane est…",
           r"la ${{eval:(n+1)/2}}^{\text{e}}$ valeur",
           [r"la ${{eval:(n-1)/2}}^{\text{e}}$ valeur",
            r"la ${{eval:(n-1)/2}}{,}5^{\text{e}}$ valeur",
            r"la moyenne des ${{n}}$ valeurs"],
           [r"${{n}}$ est impair : la médiane est la valeur du milieu, avec ${{eval:(n-1)/2}}$ valeurs avant"
            r" et ${{eval:(n-1)/2}}$ après.",
            r"C'est la ${{eval:(n+1)/2}}^{\text{e}}$ valeur. La moyenne des valeurs est un autre indicateur."],
           r"Combien de valeurs doit-il y avoir avant la médiane, et combien après ?",
           [('n', '5|7|9|11')]),
     choix(r"Une série de ${{n}}$ valeurs est rangée dans l'ordre croissant. Sa médiane est…",
           r"la moyenne de la ${{eval:n/2}}^{\text{e}}$ et de la ${{eval:n/2+1}}^{\text{e}}$ valeur",
           [r"la ${{eval:n/2}}^{\text{e}}$ valeur",
            r"la ${{eval:n/2}}{,}5^{\text{e}}$ valeur",
            r"la moyenne de la première et de la dernière valeur"],
           [r"${{n}}$ est pair : il y a deux valeurs au milieu, la ${{eval:n/2}}^{\text{e}}$ et la"
            r" ${{eval:n/2+1}}^{\text{e}}$.",
            r"La médiane est leur moyenne. La moyenne de la première et de la dernière valeur ne tient compte"
            r" que des extrêmes."],
           r"Avec un effectif pair, combien de valeurs y a-t-il au milieu ?",
           [('n', '6|8|10|12')])],
    specs_choix(0, 'Valeur du milieu', ['une place avant', 'rang en demi', 'moyenne'], {'n': 7})
    + specs_choix(1, 'Moyenne des deux du milieu', ['la première des deux', 'rang en demi', 'extrêmes'],
                  {'n': 10}),
    "Choisir sans calculer : la place de la médiane dans une série rangée d'effectif impair, puis pair",
    'method'))

# =============================================================================================
# 3. Étendue (4-041, 4-078)
# =============================================================================================

ajouter('08-C5-carte-etendue', modele(
    'Cours : l\'étendue d\'une série (carte)', N_ETE, '4-041',
    [carte_v(r"Qu'est-ce que l'**étendue** d'une série ? Que mesure-t-elle ?",
             [r"**Étendue** $=$ plus grande valeur $-$ plus petite valeur.",
              r"Avec un tableau d'effectifs, on prend les **valeurs**, pas les effectifs.",
              r"L'étendue mesure la **dispersion** : plus elle est grande, plus les valeurs sont écartées les"
              r" unes des autres.",
              r"Deux séries de même moyenne peuvent avoir des étendues très différentes : $9$ ; $10$ ; $11$"
              r" (étendue $2$) et $2$ ; $10$ ; $18$ (étendue $16$) ont toutes deux pour moyenne $10$."],
             r"Quelles sont les deux valeurs qui servent à calculer l'étendue ?")],
    [], "Carte de cours : étendue = max − min, valeurs et non effectifs, l'étendue mesure la dispersion, même"
    " moyenne et étendues différentes", 'course', carte=True, delay=30))

ajouter('09-C6-vrai-faux-etendue', modele(
    'Cours : vrai ou faux sur l\'étendue', N_ETE, '4-078',
    [vrai_faux(r"Pour une série donnée par un tableau d'effectifs, l'étendue est le plus grand effectif moins"
               r" le plus petit effectif.", False,
               [r"L'étendue se calcule avec les **valeurs** : la plus grande valeur moins la plus petite.",
                r"Les effectifs disent combien de fois chaque valeur apparaît ; ils ne changent pas l'étendue."],
               r"L'étendue parle-t-elle des valeurs ou du nombre de fois qu'elles apparaissent ?"),
     vrai_faux(r"Deux séries qui ont la même moyenne ont la même étendue.", False,
               [r"$9$ ; $10$ ; $11$ et $2$ ; $10$ ; $18$ ont la même moyenne, $10$.",
                r"Leurs étendues sont $2$ et $16$ : la seconde est bien plus dispersée."],
               r"Cherche deux séries de trois nombres de moyenne $10$."),
     vrai_faux(r"Si l'étendue d'une série vaut $0$, toutes les valeurs de la série sont égales.", True,
               [r"Étendue nulle : la plus grande valeur est égale à la plus petite.",
                r"Toutes les valeurs, comprises entre les deux, sont donc égales."],
               r"Que vaut la plus grande valeur si elle est égale à la plus petite ?")],
    specs_vf(0, False) + specs_vf(1, False) + specs_vf(2, True),
    "Vrai ou faux : l'étendue se calcule avec les valeurs, même moyenne n'implique pas même étendue, étendue"
    " nulle", 'course'))

ajouter('10-M4-methode-etendue', modele(
    'Méthode : calculer et interpréter une étendue', N_ETE, '4-041',
    [choix(r"Une série est donnée par un tableau d'effectifs. Pour calculer son étendue, on soustrait…",
           r"la plus petite valeur de la plus grande valeur",
           [r"le plus petit effectif du plus grand effectif",
            r"la valeur de la première colonne de celle de la dernière, sans regarder si elles sont rangées",
            r"$0$ de la plus grande valeur"],
           [r"L'étendue est la plus grande valeur moins la plus petite : on lit les **valeurs**, pas les"
            r" effectifs.",
            r"Les colonnes ne sont pas toujours rangées : on cherche vraiment la plus grande et la plus petite"
            r" valeur."],
           r"L'étendue parle-t-elle des valeurs ou des effectifs ?"),
     choix(r"Pour savoir laquelle de deux classes a les notes les plus dispersées, on compare…",
           r"leurs étendues",
           [r"leurs moyennes",
            r"leurs médianes",
            r"leurs effectifs"],
           [r"L'étendue mesure l'écart entre la plus haute et la plus basse note : c'est un indicateur de"
            r" dispersion.",
            r"La moyenne et la médiane disent le niveau de la classe, pas l'écart entre les notes."],
           r"Quel indicateur mesure l'écart entre les notes ?")],
    specs_choix(0, 'Valeurs', ['effectifs', 'colonnes', 'zéro'])
    + specs_choix(1, 'Étendues', ['moyennes', 'médianes', 'effectifs']),
    "Choisir sans calculer : l'étendue d'un tableau d'effectifs (valeurs, pas effectifs), l'indicateur de la"
    " dispersion", 'method'))

# =============================================================================================
# 4. Valeur extrême (4-042)
# =============================================================================================

ajouter('11-C7-carte-valeur-extreme', modele(
    'Cours : une valeur extrême dans une série (carte)', N_IND, '4-042',
    [carte_v(r"Que deviennent la **moyenne**, la **médiane** et l'**étendue** quand on ajoute une valeur très"
             r" grande à une série ?",
             [r"La **moyenne** change beaucoup : la valeur extrême s'ajoute à la somme.",
              r"La **médiane** change peu : elle se décale d'au plus une demi-place dans la série rangée.",
              r"L'**étendue** augmente : la plus grande valeur a changé.",
              r"Exemple : $10$ ; $11$ ; $12$ ; $13$ ; $14$ a pour moyenne et médiane $12$. Avec $70$ en plus,"
              r" la moyenne passe à $\dfrac{130}{6} \approx 21{,}7$ et la médiane à $12{,}5$.",
              r"Pour donner une idée de la valeur « habituelle » d'une série qui a une valeur extrême, la"
              r" médiane convient mieux que la moyenne."],
             r"Laquelle des deux utilise la taille de chaque valeur : la moyenne ou la médiane ?")],
    [], "Carte de cours : une valeur extrême change beaucoup la moyenne, peu la médiane, augmente l'étendue ;"
    " la médiane résume mieux une série avec une valeur extrême", 'course', carte=True, delay=30))

ajouter('12-C8-vrai-faux-valeur-extreme', modele(
    'Cours : vrai ou faux sur une valeur extrême', N_IND, '4-042',
    [vrai_faux(r"Ajouter une valeur très grande à une série change beaucoup sa moyenne.", True,
               [r"La valeur très grande s'ajoute à la somme : la moyenne augmente beaucoup.",
                r"Exemple : $10$ ; $11$ ; $12$ a pour moyenne $11$ ; avec $91$ en plus, la moyenne passe à"
                r" $31$."],
               r"Que devient la somme des valeurs ?"),
     vrai_faux(r"Ajouter une valeur très grande à une série change beaucoup sa médiane.", False,
               [r"La médiane est la valeur du milieu de la série rangée : la nouvelle valeur se place à la fin,"
                r" et le milieu se décale d'au plus une demi-place.",
                r"Exemple : $10$ ; $11$ ; $12$ a pour médiane $11$ ; avec $91$ en plus, elle passe à $11{,}5$."],
               r"Où se place la nouvelle valeur dans la série rangée ?"),
     vrai_faux(r"Dans une entreprise où le patron gagne beaucoup plus que les autres salariés, la médiane des"
               r" salaires donne une meilleure idée du salaire habituel que la moyenne.", True,
               [r"Le salaire du patron, très grand, fait monter la moyenne au-dessus de presque tous les"
                r" salaires.",
                r"La médiane, elle, bouge peu : au moins la moitié des salariés gagnent au plus la médiane."],
               r"Lequel des deux indicateurs est tiré vers le haut par le salaire du patron ?")],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, True),
    "Vrai ou faux : une valeur extrême change beaucoup la moyenne, peu la médiane ; la médiane des salaires",
    'course'))

# =============================================================================================
# 5. Comparer deux séries (M5, P1 : 4-044) ; problèmes (P2 : 4-043)
# =============================================================================================

ajouter('13-M5-methode-quel-indicateur', modele(
    'Méthode : quel indicateur pour comparer deux séries ?', N_IND, '4-044',
    [choix(r"Pour savoir lequel de deux joueurs de fléchettes est le plus régulier, on compare…",
           r"les étendues de leurs scores",
           [r"les moyennes de leurs scores",
            r"leurs meilleurs scores",
            r"leurs nombres de parties"],
           [r"Être régulier, c'est avoir des scores peu dispersés : on compare les étendues.",
            r"La moyenne dit le niveau, pas la régularité ; un meilleur score ne dit rien des autres."],
           r"Quel indicateur mesure l'écart entre les scores ?"),
     choix(r"Dans deux quartiers, on a relevé le prix des maisons vendues ; une maison de chaque quartier"
           r" est un château, beaucoup plus cher que les autres. Pour comparer le prix habituel des"
           r" maisons, on compare…",
           r"les médianes des prix",
           [r"les moyennes des prix",
            r"les étendues des prix",
            r"les prix les plus élevés"],
           [r"Le château, valeur extrême, fait monter la moyenne ; la médiane bouge peu.",
            r"La médiane donne donc une meilleure idée du prix habituel. L'étendue mesure la dispersion, pas"
            r" le niveau."],
           r"Lequel des deux indicateurs est tiré vers le haut par une valeur extrême ?"),
     choix(r"L'équipe A a joué ${{a}}$ matchs avec une moyenne de ${{m}}$ points, l'équipe B ${{b}}$ matchs avec"
           r" une moyenne de ${{p}}$ points. Pour savoir quelle équipe a marqué le plus de points en tout,"
           r" on…",
           r"calcule pour chacune « moyenne × nombre de matchs » et on compare",
           [r"compare les moyennes",
            r"compare les nombres de matchs",
            r"compare les médianes"],
           [r"Le total des points est la moyenne multipliée par le nombre de matchs.",
            r"Avec des nombres de matchs différents, la meilleure moyenne n'a pas forcément le plus grand"
            r" total."],
           r"Comment retrouve-t-on la somme des valeurs à partir de la moyenne ?",
           [('a', '10..14'), ('b', '16..20'), ('m', '60..70'), ('p', '50..59')])],
    specs_choix(0, 'Étendues', ['moyennes', 'meilleur score', 'nombre de parties'])
    + specs_choix(1, 'Médianes', ['moyennes', 'étendues', 'plus chers'])
    + specs_choix(2, 'Moyenne × nombre', ['moyennes', 'nombres de matchs', 'médianes'],
                  {'a': 12, 'b': 18, 'm': 65, 'p': 55}),
    "Choisir sans calculer : l'étendue pour la régularité, la médiane quand il y a une valeur extrême, la"
    " moyenne × l'effectif pour un total", 'method'))


def effectifs(titre, valeurs, effs):
    return ('```effectifs\ntitre: ' + titre + '\n'
            + ''.join(str(v) + ' = ' + str(n) + '\n' for v, n in zip(valeurs, effs))
            + 'lignes: effectifs\n```')


def barres(titre, axes, valeurs, effs):
    return ('```barres\ntitre: ' + titre + '\naxes: ' + axes + '\naxe: 0 à ' + str(max(effs) + 1)
            + ', de 1 en 1\n'
            + ''.join(str(v) + ' = ' + str(n) + '\n' for v, n in zip(valeurs, effs))
            + 'description: Diagramme en barres des effectifs de chaque note, de '
            + str(valeurs[0]) + ' à ' + str(valeurs[-1]) + '.\n```')


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def valeur(gabarit):
    """{{eval:a/b;d}} -> la valeur tapée par l'élève."""
    corps = gabarit[len('{{eval:'):-len(';d}}')]
    a, _, b = corps.partition('/')
    return tape(Fraction(int(a), int(b or 1)))


def specs_cases(vi, justes, i, erreurs):
    out = []
    for x in erreurs:
        reponses = list(justes)
        reponses[i] = valeur(x['answer'])
        out.append(spec('Erreur : ' + x['label'], vi, reponses, 'incorrect', message=x['message']))
    return out


def moy(valeurs, effs):
    return Fraction(sum(v * n for v, n in zip(valeurs, effs)), sum(effs))


def somme_pond(valeurs, effs):
    return sum(v * n for v, n in zip(valeurs, effs))


def ecriture_somme(valeurs, effs):
    return ' + '.join(str(v) + r' \times ' + str(n) for v, n in zip(valeurs, effs))


M_SANS_EFF = ("Tu as fait la moyenne des notes écrites dans le tableau, sans tenir compte du nombre d'élèves"
              " qui ont eu chacune.")
M_DIV_K = ("Tu as bien multiplié chaque note par son effectif, mais il faut diviser par le nombre total"
           " d'élèves, pas par le nombre de notes différentes.")
M_MOY_EFF = "Tu as fait la moyenne des effectifs : la moyenne cherchée est une note."

# (valeurs, effectifs de A, effectifs de B, A en diagramme)
P1_DONNEES = [([8, 10, 12, 14, 16], [2, 4, 6, 5, 3], [3, 5, 4, 6, 2], False),
              ([5, 6, 7, 8, 9], [2, 4, 7, 5, 2], [4, 3, 3, 5, 5], True)]
P1_SUR = [20, 10]


def p1_errs(valeurs, effs):
    k = len(valeurs)
    return [erreur(rep(Fraction(sum(valeurs), k)), M_SANS_EFF, 'moyenne des notes sans les effectifs'),
            erreur(rep(Fraction(somme_pond(valeurs, effs), k)), M_DIV_K,
                   'somme pondérée divisée par le nombre de notes différentes'),
            erreur(rep(Fraction(sum(effs), k)), M_MOY_EFF, 'moyenne des effectifs')]


def p1(vi):
    valeurs, a, b, a_diag = P1_DONNEES[vi]
    sur = P1_SUR[vi]
    tab = lambda effs: effectifs('Note sur ' + str(sur), valeurs, effs)
    dia = lambda nom, effs: barres('Notes de la classe ' + nom, 'Note ; Nombre d\'élèves', valeurs, effs)
    if a_diag:
        bloc_a = 'Le diagramme donne les notes de la classe A :\n\n' + dia('A', a)
        bloc_b = 'Voici les notes de la classe B :\n\n' + tab(b)
    else:
        bloc_a = 'Voici les notes de la classe A :\n\n' + tab(a)
        bloc_b = 'Voici les notes de la classe B :\n\n' + tab(b)
    ma, mb = moy(valeurs, a), moy(valeurs, b)
    meilleure = 'A' if ma > mb else 'B'
    enonce = ('Deux classes de 4e ont passé le même contrôle, noté sur $' + str(sur) + '$.\n\n'
              + bloc_a + '\n\n' + bloc_b + '\n\nLa moyenne de la classe A est $?$.\n\n'
              'La moyenne de la classe B est $?$.')

    def etape(nom, effs, m):
        return ('Classe ' + nom + ' : $\\dfrac{' + ecriture_somme(valeurs, effs) + '}{' + str(sum(effs))
                + '} = \\dfrac{' + str(somme_pond(valeurs, effs)) + '}{' + str(sum(effs)) + '} = '
                + PRIM + '{' + virgule(m) + '}$.')
    steps = [r"Chaque note compte autant de fois que son effectif ; on divise par le nombre d'élèves de la"
             r" classe.", etape('A', a, ma), etape('B', b, mb),
             'La classe ' + meilleure + ' a la meilleure moyenne.']
    blanks = [{'expectedAnswer': rep(ma), 'expectedErrors': p1_errs(valeurs, a)},
              {'expectedAnswer': rep(mb), 'expectedErrors': p1_errs(valeurs, b)}]
    return {'statement': enonce, 'variables': [], 'conditions': [], 'blanks': blanks,
            'correction': {'steps': steps},
            'hint': "Pour chaque classe : multiplie chaque note par son effectif, ajoute, puis divise par le"
                    " nombre d'élèves."}


P1_V = [p1(0), p1(1)]
P1_SPECS = []
for _vi, _v in enumerate(P1_V):
    _j = [valeur(b['expectedAnswer']) for b in _v['blanks']]
    P1_SPECS.append(spec('Juste', _vi, _j, 'correct'))
    P1_SPECS += specs_cases(_vi, _j, 0, _v['blanks'][0]['expectedErrors'])
    P1_SPECS += specs_cases(_vi, _j, 1, _v['blanks'][1]['expectedErrors'])

ajouter('14-P1-moyennes-de-deux-classes', modele(
    'Problème : comparer les moyennes de deux classes', N_IND, '4-044', P1_V, P1_SPECS,
    "Deux classes, deux tableaux d'effectifs (ou un tableau et un diagramme en barres) : la moyenne de chacune"
    " (erreurs : sans les effectifs, divisée par le nombre de notes, moyenne des effectifs)", delay=120))

# (contexte, titre de la ligne des valeurs, valeurs, effectifs, rang effacé, effectif total)
P2_DONNEES = [
    ("On a demandé aux élèves d'une classe de $25$ élèves combien ils ont de frères et sœurs.",
     'Frères et sœurs', [0, 1, 2, 3, 4], [4, 9, 7, 3, 2], 2, 'élèves'),
    ("Une équipe de handball a joué $20$ matchs. On a relevé le nombre de buts encaissés à chaque match.",
     'Buts encaissés', [18, 20, 22, 24, 26], [3, 5, 6, 4, 2], 2, 'matchs'),
]
M_TOTAL = ("C'est l'effectif total : il faut lui retirer les effectifs connus.")
M_CONNUS = ("C'est la somme des effectifs connus : l'effectif manquant est ce qu'il faut ajouter pour"
            " atteindre l'effectif total.")
M_PARTAGE = ("Tu as partagé l'effectif total entre les colonnes : les effectifs ne sont pas égaux, il faut"
             " retirer les effectifs connus du total.")
M_SANS_EFF2 = "Tu as fait la moyenne des valeurs du tableau, sans tenir compte de leurs effectifs."
M_DIV_K2 = ("Tu as bien multiplié chaque valeur par son effectif, mais il faut diviser par l'effectif total,"
            " pas par le nombre de valeurs différentes.")
M_OUBLI = ("Tu as oublié la colonne de l'effectif effacé dans la somme des produits : remplace $n$ par"
           " l'effectif que tu as trouvé.")


def p2(vi):
    contexte, titre, valeurs, effs, r, unite = P2_DONNEES[vi]
    total = sum(effs)
    k = len(valeurs)
    n = effs[r]
    connus = total - n
    tete = '| ' + titre + ' | ' + ' | '.join(f'${v}$' for v in valeurs) + ' |'
    ligne = '| Effectif | ' + ' | '.join('$n$' if j == r else f'${x}$' for j, x in enumerate(effs)) + ' |'
    tableau = tete + '\n|' + '---|' * (k + 1) + '\n' + ligne
    m = moy(valeurs, effs)
    sp_sans = somme_pond(valeurs, effs) - valeurs[r] * n
    enonce = (contexte + " Un effectif du tableau a été effacé : on l'a remplacé par $n$.\n\n" + tableau
              + "\n\nL'effectif effacé est $n = ?$.\n\nLa moyenne de la série est $?$.")
    steps = [r"L'effectif total est $" + str(total) + r"$ : $n = " + str(total) + ' - ('
             + ' + '.join(str(x) for j, x in enumerate(effs) if j != r) + ') = ' + PRIM + '{' + str(n) + '}$.',
             r"Moyenne : $\dfrac{" + ecriture_somme(valeurs, effs) + '}{' + str(total) + r'} = \dfrac{'
             + str(somme_pond(valeurs, effs)) + '}{' + str(total) + '} = ' + PRIM + '{' + virgule(m) + '}$.']
    blanks = [{'expectedAnswer': rep(n), 'expectedErrors': [
                  erreur(rep(total), M_TOTAL, "l'effectif total"),
                  erreur(rep(connus), M_CONNUS, 'la somme des effectifs connus'),
                  erreur(rep(Fraction(total, k)), M_PARTAGE, "l'effectif total partagé entre les colonnes")]},
              {'expectedAnswer': rep(m), 'expectedErrors': [
                  erreur(rep(Fraction(sum(valeurs), k)), M_SANS_EFF2, 'moyenne des valeurs sans les effectifs'),
                  erreur(rep(Fraction(somme_pond(valeurs, effs), k)), M_DIV_K2,
                         'somme pondérée divisée par le nombre de valeurs'),
                  erreur(rep(Fraction(sp_sans, total)), M_OUBLI, "l'effectif effacé oublié dans la somme")]}]
    return {'statement': enonce, 'variables': [], 'conditions': [], 'blanks': blanks,
            'correction': {'steps': steps},
            'hint': "La somme de tous les effectifs est l'effectif total. Trouve d'abord $n$, puis calcule la"
                    " moyenne."}


P2_V = [p2(0), p2(1)]
P2_SPECS = []
for _vi, _v in enumerate(P2_V):
    _j = [valeur(b['expectedAnswer']) for b in _v['blanks']]
    P2_SPECS.append(spec('Juste', _vi, _j, 'correct'))
    P2_SPECS += specs_cases(_vi, _j, 0, _v['blanks'][0]['expectedErrors'])
    P2_SPECS += specs_cases(_vi, _j, 1, _v['blanks'][1]['expectedErrors'])

ajouter('15-P2-effectif-efface-puis-moyenne', modele(
    'Problème : un effectif effacé, puis la moyenne', N_IND, '4-043', P2_V, P2_SPECS,
    "Un tableau d'effectifs dont un effectif est effacé, l'effectif total donné : l'effectif manquant, puis la"
    " moyenne (erreurs : le total, les effectifs connus, le total partagé ; sans effectifs, divisée par le"
    " nombre de valeurs, effectif effacé oublié)", delay=120))

# Ordre affiché des étapes de M2 sous le tirage des specs (ranger-attendus.ts), par variation.
ORDRES_M2 = {0: ['3', '0', '1', '2'], 1: ['3', '0', '1', '2']}


def poser_specs_m2():
    for nom, m in MODELES:
        if nom.startswith('06-M2'):
            m['testSpecs'] = []
            for vi, ordre in sorted(ORDRES_M2.items()):
                m['testSpecs'] += specs_ranger(vi, ordre)


# =============================================================================================
# Vérification des erreurs prévues (P1, P2 : données fixées)
# =============================================================================================

def verifier():
    soucis = 0
    for nom, V in (('P1', P1_V), ('P2', P2_V)):
        for vi, v in enumerate(V):
            for ci, b in enumerate(v['blanks']):
                vals = [x['answer'] for x in b['expectedErrors']]
                if b['expectedAnswer'] in vals or len(set(vals)) < len(vals):
                    soucis += 1
                    print('SOUCI', nom, vi, ci, b['expectedAnswer'], vals)
                print(f'  {nom} v{vi} case {ci + 1} : juste {b["expectedAnswer"]}, erreurs {vals}')
    print('soucis :', soucis)
    return soucis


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
    poser_specs_m2()
    for nom, m in MODELES:
        ecrire(sys.argv[1], nom, m)
    print(len(MODELES), 'modèles écrits dans', sys.argv[1])
