"""Écrit les 6 modèles neufs de la partie 3 « Prouver avec des lettres » du chantier
series-5e-calcul-litteral (5e, chapitre « Calcul littéral ») dans le dossier donné
(scripts/questions/5e-series-calcul-litteral), préfixes 28 à 33 : C15, C16, M7, D1, AL1, P7.

Phase 0 validée par David le 2026-12-21 : docs/archive/wip/series-5e-calcul-litteral-progress.md, section
« Lot des modèles : phase 0 » ; détail des variations : series-5e-calcul-litteral-composition.py.

Formes :
- C15 : carte à retourner (`courseCard`, modèle à part, non évaluable), intention `course`.
- C16 : vrai/faux (`melanger: non`, Vrai = 0, Faux = 1), intention `course`.
- M7 : choix SIMPLE de la démarche, sans calcul (bonne proposition écrite en premier, index 0, options
  mélangées), intention `method`.
- D1 : étapes à ranger, intention `proof` ; specs posées d'après l'ordre affiché, relevé par
  scripts/questions/ranger-attendus.ts sous les variables des specs (ORDRES_D1).
- AL1 : choix simple sur un programme (bloc ```scratch), intention `algorithm`. Le bloc ```tableur
  exige une cellule `?` (c'est une question de formule) : les résultats du programme sont donc dans un
  tableau, sous le bloc scratch.
- P7 : saisie, réponses littérales en x, trois erreurs prévues par case, vérifiées sur TOUS les tirages
  (tuples (coefficient de x, constante) : aucune n'égale la bonne réponse, jamais deux égales).
Choix, vrai/faux et étapes à ranger : pas d'erreur prévue, le piège de chaque option va dans la
correction. Un coup de pouce par variation, qui ne donne jamais la réponse. Jamais `courseQuestion`.
Programmes de AL1 et P7 : seulement réduire et développer k(a + b), jamais de produit de relatifs.
Variables sans `e` ni `i`.

Rangement : 5-040, 5-041, 5-042 → nœud « Algèbre > Calcul littéral ».

Usage : python3 docs/wip/questions/series-5e-calcul-litteral-p3.py scripts/questions/5e-series-calcul-litteral
        python3 docs/wip/questions/series-5e-calcul-litteral-p3.py --verifier
"""
import json
import os
import sys

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_CL = 'Algèbre > Calcul littéral'


# ---------------------------------------------------------------------------------------------
# Briques
# ---------------------------------------------------------------------------------------------

def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if message:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def modele(title, point, variations, specs, description, intent=None, carte=False, delay=20):
    options = {}
    if intent:
        options['intent'] = intent
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': N_CL, 'point': point}, 'title': title,
         'description': description, 'grades': ['5'], 'level': 1, 'delay': delay,
         'status': 'draft'}
    if options:
        m['options'] = options
    m.update({'shared': {}, 'variations': variations, 'testSpecs': specs})
    return m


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


def ranger(enonce, etapes, steps, hint, variables=None, conditions=None):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + x + '\n' for x in etapes) + '```'
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [],
                   'correction': {'steps': steps}, 'hint': hint}, variables, conditions)


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, x in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + x, vi, str(k), 'incorrect', variables))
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
           spec('Erreur : deuxième et troisième étapes échangées', vi, faux_un, 'incorrect',
                variables)]
    affiche = [str(k) for k in range(len(juste))]
    if affiche != juste:
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect', variables))
    return out


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# =============================================================================================
# C15 : carte (5-040)
# =============================================================================================

ajouter('28-C15-carte-prouver-ou-refuter', modele(
    'Carte : prouver ou réfuter', '5-040',
    [carte_v(r'Comment prouve-t-on qu\'une affirmation est vraie pour tout nombre ? Comment'
             r' prouve-t-on qu\'elle est fausse ?',
             [r'Des **exemples** ne prouvent pas qu\'une affirmation est toujours vraie, même'
              r' nombreux : on ne peut pas essayer tous les nombres.',
              r'Un seul **contre-exemple** suffit à prouver qu\'une affirmation est fausse.',
              r'Une **conjecture** est une affirmation qu\'on croit vraie, mais qui n\'est pas encore'
              r' prouvée.',
              r'Pour prouver une affirmation « pour tout nombre », on écrit avec une **lettre** et on'
              r' transforme l\'expression (réduire, développer, factoriser).',
              r'Exemple : $n + (n + 1) + (n + 2) = 3n + 3 = 3(n + 1)$, donc la somme de trois entiers'
              r' consécutifs est toujours un multiple de $3$.'],
             r'Peut-on essayer tous les nombres un par un ?')],
    [], 'Carte de cours : des exemples ne prouvent pas, un contre-exemple suffit à réfuter, une'
    ' conjecture n’est pas encore prouvée, prouver « pour tout nombre » avec une lettre (réduire,'
    ' développer, factoriser)', intent='course', carte=True, delay=30))

# =============================================================================================
# C16 : vrai ou faux (5-041)
# =============================================================================================

ajouter('29-C16-vrai-faux-exemple-contre-exemple-preuve', modele(
    'Cours : vrai ou faux sur exemple, contre-exemple et preuve', '5-041',
    [vrai_faux(r'Vérifier une affirmation sur trois exemples prouve qu\'elle est toujours vraie.',
               False,
               [r'Trois exemples ne disent rien des autres nombres : une affirmation peut être vraie'
                r' pour trois nombres et fausse pour un quatrième.',
                r'Pour prouver qu\'elle est toujours vraie, on écrit avec une lettre et on'
                r' transforme l\'expression.'],
               r'Peut-on essayer tous les nombres un par un ?'),
     vrai_faux(r'Un seul contre-exemple suffit à prouver qu\'une affirmation est fausse.', True,
               [r'Une affirmation « pour tout nombre » est fausse dès qu\'un seul nombre ne la'
                r' vérifie pas.',
                r'Exemple : « $n + n$ est toujours égal à $n \times n$ » est fausse, car'
                r' $3 + 3 = 6$ et $3 \times 3 = 9$.'],
               r'Que veut dire « pour tout nombre » ?'),
     vrai_faux(r'Une conjecture est une affirmation déjà prouvée.', False,
               [r'Une conjecture est une affirmation qu\'on **croit** vraie, souvent après des'
                r' essais, mais qui n\'est **pas encore** prouvée.',
                r'Une fois prouvée, elle devient une propriété.'],
               r'D\'où vient une conjecture : d\'essais, ou d\'une preuve ?'),
     vrai_faux(r'$n$ désigne un nombre entier. Comme $3n + 3 = 3(n + 1)$, le nombre $3n + 3$ est'
               r' un multiple de $3$, quel que soit $n$.', True,
               [r'$n + 1$ est un nombre entier, donc $3(n + 1)$ est $3 \times (\text{un entier})$.',
                r'L\'égalité est vraie pour tout $n$ : $3n + 3$ est toujours un multiple de $3$.'],
               r'Qu\'est-ce qu\'un multiple de $3$ ?')],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, True),
    'Vrai ou faux : trois exemples ne prouvent pas (faux) ; un contre-exemple suffit (vrai) ; une'
    ' conjecture n’est pas prouvée (faux) ; 3n + 3 = 3(n + 1) prouve un multiple de 3 (vrai)',
    intent='course'))

# =============================================================================================
# M7 : méthode (5-040)
# =============================================================================================

ajouter('30-M7-methode-prouver-ou-refuter', modele(
    'Méthode : prouver ou réfuter', '5-040',
    [choix(r'Pour prouver qu\'une affirmation est fausse, on…',
           r'cherche un contre-exemple : un seul nombre pour lequel elle est fausse',
           [r'l\'essaie sur trois nombres', r'l\'écrit avec une lettre'],
           [r'Une affirmation « pour tout nombre » est fausse dès qu\'un seul nombre ne la vérifie'
            r' pas : un contre-exemple suffit.',
            r'Trois essais où elle marche ne prouvent rien ; écrire avec une lettre sert à prouver'
            r' qu\'une affirmation est **vraie** pour tout nombre.'],
           r'Combien de nombres suffit-il de trouver pour qu\'une affirmation soit fausse ?'),
     choix(r'Pour prouver qu\'une affirmation est vraie pour tout nombre, on…',
           r'l\'écrit avec une lettre et on transforme l\'expression (réduire, développer,'
           r' factoriser)',
           [r'l\'essaie sur dix nombres', r'cherche un contre-exemple'],
           [r'La lettre désigne **n\'importe quel** nombre : ce qu\'on prouve avec elle vaut pour'
            r' tous les nombres.',
            r'Dix essais ne sont que des exemples ; un contre-exemple sert à prouver qu\'une'
            r' affirmation est **fausse**.'],
           r'Comment parler de « n\'importe quel nombre » ?'),
     choix(r'Pour prouver qu\'un programme de calcul donne toujours le double du nombre choisi,'
           r' on…',
           r'écrit le programme avec $x$, le nombre choisi, et on réduit l\'expression obtenue',
           [r'le lance avec $1$, $2$ et $3$', r'dessine un schéma du programme'],
           [r'On appelle $x$ le nombre choisi, on écrit le résultat en fonction de $x$ et on réduit :'
            r' si on obtient $2x$, le programme donne toujours le double.',
            r'Trois essais ne sont que des exemples ; un schéma ne calcule rien.'],
           r'Comment écrire le résultat pour n\'importe quel nombre choisi ?')],
    specs_choix(0, 'Contre-exemple', ['trois essais', 'avec une lettre'])
    + specs_choix(1, 'Lettre et transformation', ['dix essais', 'contre-exemple'])
    + specs_choix(2, 'Programme écrit avec x et réduit', ['essais 1, 2, 3', 'schéma']),
    'Choisir sans calculer : un contre-exemple pour réfuter, une lettre pour prouver « pour tout'
    ' nombre », écrire un programme avec x et réduire', intent='method'))

# =============================================================================================
# D1 : étapes à ranger (5-040)
# =============================================================================================

ajouter('31-D1-prouver-avec-des-lettres-etapes', modele(
    'Prouver avec des lettres : étapes à ranger', '5-040',
    [ranger(r'**Programme** : choisir un nombre ; lui ajouter ${{a}}$ ; multiplier le résultat par'
            r' $2$ ; soustraire ${{b}}$.' + '\n\n'
            + r'On veut prouver que ce programme donne toujours le double du nombre choisi. Range'
            r' les étapes de la preuve dans l\'ordre.',
            [r'On appelle $x$ le nombre choisi.',
             r'On lui ajoute ${{a}}$ : on obtient $x + {{a}}$.',
             r'On multiplie par $2$ et on développe : $2(x + {{a}}) = 2x + {{b}}$.',
             r'On soustrait ${{b}}$ : $2x + {{b}} - {{b}} = 2x$, le double du nombre choisi, pour'
             r' tout nombre $x$.'],
            [r'On nomme d\'abord le nombre choisi avec une lettre, puis on suit le programme étape'
             r' par étape.',
             r'On développe $2(x + {{a}})$, puis on réduit : on trouve $2x$, quel que soit $x$.'],
            r'Par quoi commence une preuve avec des lettres ?',
            [('a', '2..9'), ('b', '{{eval:2*a}}')]),
     ranger(r'On veut prouver que la somme de trois entiers consécutifs est un multiple de $3$.'
            r' Range les étapes de la preuve dans l\'ordre.',
            [r'Soit $n$ un nombre entier : trois entiers consécutifs s\'écrivent $n$, $n + 1$ et'
             r' $n + 2$.',
             r'Leur somme vaut $n + (n + 1) + (n + 2)$.',
             r'On réduit : $n + (n + 1) + (n + 2) = 3n + 3$.',
             r'On factorise : $3n + 3 = 3(n + 1)$, donc la somme est un multiple de $3$.'],
            [r'On nomme d\'abord les trois nombres avec une lettre, puis on écrit leur somme.',
             r'On réduit, puis on factorise par $3$ pour faire apparaître'
             r' $3 \times (\text{un entier})$.'],
            r'Comment écrit-on trois entiers qui se suivent ?')],
    [], 'Étapes à ranger : un programme (ajouter a, multiplier par 2, soustraire 2a) donne toujours'
    ' le double ; la somme de trois entiers consécutifs est un multiple de 3', intent='proof',
    delay=60))

# Ordre affiché sous les variables des specs (ranger-attendus.ts), par variation : (variables, places)
ORDRES_D1 = {0: ({'a': 3}, ['3', '0', '1', '2']), 1: ({}, ['3', '0', '1', '2'])}

# =============================================================================================
# AL1 : conjecturer avec un programme (5-042)
# =============================================================================================

TABLE_AL1 = ('| Nombre choisi | Résultat dit |\n| --- | --- |\n| $1$ | ${{r1}}$ |\n| $2$ | ${{r2}}$ |\n'
             '| $3$ | ${{r3}}$ |\n| $4$ | ${{r4}}$ |')


def scratch_al1(lignes):
    return ('```scratch\nquand @greenFlag est cliqué\ndemander [Choisis un nombre.] et attendre\n'
            'mettre [x v] à (réponse)\n' + '\n'.join(lignes) + '\ndire (résultat)\n```')


ajouter('32-AL1-conjecturer-avec-un-programme', modele(
    'Conjecturer avec un programme', '5-042',
    [choix('Voici un programme.\n\n'
           + scratch_al1(['mettre [résultat v] à ((x) + ({{a}}))',
                          'mettre [résultat v] à ((résultat) * (2))',
                          'mettre [résultat v] à ((résultat) - ({{b}}))'])
           + '\n\nOn le lance avec $1$, $2$, $3$ et $4$.\n\n' + TABLE_AL1
           + '\n\nQuelle conjecture permet de prévoir le résultat pour n\'importe quel nombre'
           ' choisi ?',
           r'Le résultat est toujours le double du nombre choisi.',
           [r'Le résultat est toujours un nombre pair.',
            r'Le résultat est toujours le nombre choisi plus $2$.',
            r'Les résultats sont $2$, $4$, $6$ et $8$.'],
           [r'Dans le tableau, chaque résultat est le double du nombre choisi : $2 = 2 \times 1$,'
            r' $4 = 2 \times 2$, $6 = 2 \times 3$, $8 = 2 \times 4$.',
            r'« Toujours pair » est vrai ici, mais ne dit pas quel résultat on obtient (et avec'
            r' $2{,}5$, le résultat $5$ n\'est pas pair) ; « plus $2$ » ne marche que pour $2$ ; la'
            r' liste des résultats n\'est faite que d\'exemples.',
            r'La conjecture se prouve avec une lettre : $2(x + {{a}}) - {{b}} = 2x + {{b}} - {{b}}'
            r' = 2x$.'],
           r'Compare chaque résultat au nombre choisi sur la même ligne.',
           [('a', '2..9'), ('b', '{{eval:2*a}}'), ('r1', '2'), ('r2', '4'), ('r3', '6'),
            ('r4', '8')]),
     choix('Voici un programme.\n\n'
           + scratch_al1(['mettre [résultat v] à ((x) * ({{k}}))',
                          'mettre [résultat v] à ((résultat) + (5))',
                          'mettre [résultat v] à ((résultat) - ((x) * ({{m}})))'])
           + '\n\nOn le lance avec $1$, $2$, $3$ et $4$.\n\n' + TABLE_AL1
           + '\n\nQuelle conjecture permet de prévoir le résultat pour n\'importe quel nombre'
           ' choisi ?',
           r'Le résultat est toujours égal au nombre choisi plus $5$.',
           [r'Le résultat est toujours égal à ${{k}}$ fois le nombre choisi.',
            r'Le résultat est toujours égal au nombre choisi plus $1$.',
            r'Les résultats sont $6$, $7$, $8$ et $9$.'],
           [r'Dans le tableau, chaque résultat est le nombre choisi plus $5$ : $6 = 1 + 5$,'
            r' $7 = 2 + 5$, $8 = 3 + 5$, $9 = 4 + 5$.',
            r'« ${{k}}$ fois le nombre choisi » ne regarde que la première étape du programme ;'
            r' « plus $1$ » confond avec l\'écart entre deux résultats qui se suivent ; la liste des'
            r' résultats n\'est faite que d\'exemples.',
            r'La conjecture se prouve avec une lettre : ${{k}}x + 5 - {{m}}x = x + 5$.'],
           r'Compare chaque résultat au nombre choisi sur la même ligne.',
           [('k', '3..5'), ('m', '{{eval:k-1}}'), ('r1', '6'), ('r2', '7'), ('r3', '8'),
            ('r4', '9')])],
    specs_choix(0, 'Le double', ['toujours pair', 'plus 2', 'liste des résultats'], {'a': 3})
    + specs_choix(1, 'Plus 5', ['k fois', 'plus 1', 'liste des résultats'], {'k': 4}),
    'Choisir la conjecture d’un programme Scratch d’après ses résultats pour 1, 2, 3, 4 : toujours'
    ' le double ; toujours le nombre choisi plus 5 ; pièges : toujours pair, plus 2, k fois, plus 1,'
    ' la liste des résultats', intent='algorithm', delay=45))

# =============================================================================================
# P7 : deux programmes de calcul (5-040), saisie
# =============================================================================================

P7_V = [
    tirage({'statement': r'**Programme A** : choisir un nombre ; lui ajouter ${{a}}$ ; multiplier le'
                         r' résultat par ${{k}}$ ; soustraire ${{eval:k*a}}$.' + '\n\n'
                         + r'**Programme B** : choisir un nombre ; le multiplier par ${{k}}$.'
                         + '\n\n' + r'Avec le nombre choisi $x$, le programme A donne, sous forme'
                         r' réduite, $?$.',
            'blanks': [{'expectedAnswer': '{{k}}x', 'expectedErrors': [
                {'label': 'Soustraction oubliée', 'answer': '{{k}}x+{{eval:k*a}}',
                 'message': 'Tu as oublié la dernière étape : il faut encore soustraire'
                            ' ${{eval:k*a}}$.'},
                {'label': 'x non multiplié', 'answer': 'x',
                 'message': 'Le programme multiplie tout le résultat $x + {{a}}$ par ${{k}}$ :'
                            ' $x$ aussi est multiplié.'},
                {'label': 'a non multiplié', 'answer': '{{k}}x-{{a}}',
                 'message': 'Le nombre ${{a}}$ ajouté est lui aussi multiplié par ${{k}}$ : on'
                            ' développe avant de soustraire.'}]}],
            'correction': {'steps': [
                r'On suit le programme A avec $x$ : $x + {{a}}$, puis ${{k}}(x + {{a}})$, puis'
                r' ${{k}}(x + {{a}}) - {{eval:k*a}}$.',
                r'On développe et on réduit : ${{k}}(x + {{a}}) - {{eval:k*a}} = {{k}}x +'
                r' {{eval:k*a}} - {{eval:k*a}} = \textcolor{{{color:primary}}}{ {{k}}x }$.',
                r'Le programme B donne aussi ${{k}}x$ : pour tout nombre choisi, les deux'
                r' programmes donnent le même résultat.']},
            'hint': r'Écris chaque étape du programme A avec $x$, puis développe.'},
           [('k', '2..9'), ('a', '2..9')], []),
    tirage({'statement': r'**Programme B** : choisir un nombre ; lui ajouter ${{a}}$ ; multiplier le'
                         r' résultat par $3$.' + '\n\n'
                         + r'**Programme C** : choisir un nombre ; le multiplier par $3$ ; ajouter'
                         r' ${{eval:3*a}}$.' + '\n\n'
                         + r'Avec le nombre choisi $x$, le programme B donne, sous forme'
                         r' développée, $?$.',
            'blanks': [{'expectedAnswer': '3x+{{eval:3*a}}', 'expectedErrors': [
                {'label': 'Second terme non multiplié', 'answer': '3x+{{a}}',
                 'message': 'Le nombre ${{a}}$ aussi est multiplié par $3$ : on multiplie chaque'
                            ' terme de la parenthèse.'},
                {'label': 'x non multiplié', 'answer': 'x+{{eval:3*a}}',
                 'message': '$x$ aussi est multiplié par $3$ : on multiplie chaque terme de la'
                            ' parenthèse.'},
                {'label': '3 ajouté', 'answer': 'x+{{eval:a+3}}',
                 'message': 'Le programme multiplie par $3$, il n’ajoute pas $3$ : écris le'
                            ' produit, puis développe.'}]}],
            'correction': {'steps': [
                r'On suit le programme B avec $x$ : $x + {{a}}$, puis $3(x + {{a}})$.',
                r'On développe : $3(x + {{a}}) = 3 \times x + 3 \times {{a}} ='
                r' \textcolor{{{color:primary}}}{ 3x + {{eval:3*a}} }$.',
                r'Le programme C donne aussi $3x + {{eval:3*a}}$ : pour tout nombre choisi, les deux'
                r' programmes donnent le même résultat.']},
            'hint': r'Écris le résultat du programme B avec des parenthèses, puis développe.'},
           [('a', '2..9')], []),
]

# Valeurs des réponses (coefficient de x, constante) par variation : juste et erreurs, dans
# l'ordre des expectedErrors. Le même texte est relu par controles() sur tous les tirages.
SIT = {
    0: dict(dom=dict(k=range(2, 10), a=range(2, 10)),
            juste=lambda t: (t['k'], 0),
            errs=[lambda t: (t['k'], t['k'] * t['a']), lambda t: (1, 0),
                  lambda t: (t['k'], -t['a'])]),
    1: dict(dom=dict(a=range(2, 10)),
            juste=lambda t: (3, 3 * t['a']),
            errs=[lambda t: (3, t['a']), lambda t: (1, 3 * t['a']), lambda t: (1, t['a'] + 3)]),
}


def poly(c):
    """(coefficient de x, constante) → réponse tapée."""
    a, b = c
    s = 'x' if a == 1 else f'{a}x'
    if b > 0:
        s += f'+{b}'
    elif b < 0:
        s += f'-{-b}'
    return s


def resoudre_simple(texte, t):
    """{{v}} et {{eval:…}} (sans if) du modèle, sous le tirage t."""
    out, i = '', 0
    while i < len(texte):
        if texte.startswith('{{', i):
            j = texte.index('}}', i)
            corps = texte[i + 2:j]
            if corps.startswith('eval:'):
                out += str(eval(corps[5:], {}, dict(t)))
            else:
                out += str(t[corps])
            i = j + 2
        else:
            out += texte[i]
            i += 1
    return out


def specs_p7(tirs):
    out = []
    for vi, t in tirs:
        S = SIT[vi]
        blank = P7_V[vi]['blanks'][0]
        assert poly(S['juste'](t)) == resoudre_simple(blank['expectedAnswer'], t)
        out.append(spec('Juste', vi, poly(S['juste'](t)), 'correct', t))
        for f, err in zip(S['errs'], blank['expectedErrors']):
            # la valeur du contrôle et la réponse écrite dans le modèle doivent coïncider
            assert poly(f(t)) == resoudre_simple(err['answer'], t), (vi, t, err['answer'])
            out.append(spec('Erreur prévue : ' + err['label'].lower(), vi, poly(f(t)), 'incorrect',
                            t, resoudre_simple(err['message'], t)))
    return out


P7_SPECS = specs_p7([(0, {'k': 4, 'a': 3}), (1, {'a': 5})])
P7_SPECS.append(spec('Forme factorisée refusée', 1, '3(x+5)', 'bad_form', {'a': 5}))
P7_SPECS[-1]['expected']['constraintViolations'] = ['form']

ajouter('33-P7-probleme-deux-programmes-de-calcul', modele(
    'Problème : deux programmes de calcul', '5-040', P7_V, P7_SPECS,
    'Écrire avec x et réduire un programme (ajouter a, multiplier par k, soustraire ka → kx), écrire'
    ' avec x et développer un programme (ajouter a, multiplier par 3 → 3x + 3a) pour le comparer à'
    ' un autre ; erreurs prévues : soustraction oubliée, x ou a non multiplié, 3 ajouté', delay=60))


# =============================================================================================
# Contrôles par script
# =============================================================================================

def tirages(dom):
    out = [{}]
    for k, vals in dom.items():
        out = [{**t, k: v} for t in out for v in vals]
    return out


def controles():
    """Sur tous les tirages de P7 : aucune erreur n'égale la bonne réponse, jamais deux égales,
    et le texte du modèle (réponse, erreurs) rend les mêmes tuples que le contrôle."""
    soucis, total = 0, 0
    for vi, S in SIT.items():
        blank = P7_V[vi]['blanks'][0]
        for t in tirages(S['dom']):
            total += 1
            j = S['juste'](t)
            vals = [f(t) for f in S['errs']]
            assert poly(j) == resoudre_simple(blank['expectedAnswer'], t)
            for v, err in zip(vals, blank['expectedErrors']):
                assert poly(v) == resoudre_simple(err['answer'], t), (vi, t, err['answer'])
            if j in vals or len(set(vals)) < len(vals):
                soucis += 1
                print('SOUCI P7', vi, t, j, vals)
    print('tirages vérifiés (P7) :', total, '; soucis :', soucis)
    return soucis


def poser_specs_d1():
    for nom, m in MODELES:
        if nom.startswith('31-D1'):
            m['testSpecs'] = []
            for vi, (var, ordre) in sorted(ORDRES_D1.items()):
                m['testSpecs'] += specs_ranger(vi, ordre, var)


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


def ecrire(dossier, nom, m):
    m = sans_barre(m)
    os.makedirs(dossier, exist_ok=True)
    chemin = os.path.join(dossier, nom + '.json')
    # garder l'id d'un fichier déjà créé en prod (create-questions l'écrit)
    if os.path.exists(chemin):
        with open(chemin, encoding='utf-8') as f:
            ancien = json.load(f)
        if 'id' in ancien:
            m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


if __name__ == '__main__':
    if controles():
        sys.exit(1)
    if '--verifier' in sys.argv:
        sys.exit(0)
    poser_specs_d1()
    for nom, m in MODELES:
        ecrire(sys.argv[1], nom, m)
    print(len(MODELES), 'modèles écrits dans', sys.argv[1])
