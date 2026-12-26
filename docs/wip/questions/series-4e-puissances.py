"""Écrit les 9 modèles neufs du chantier series-4e-puissances (4e, « Abréger un produit répété : les
puissances ») dans scripts/questions/4e-series-puissances/.

Phase 0 validée par David le 2026-12-19 : docs/wip/series-4e-puissances-progress.md, section
« Lot des modèles : phase 0 », groupes A à G.

Formes (comme le lot series-4e-inverse) :
- Cours : cartes à retourner (C1, C3, C5 : `courseCard`, modèles à part, non évaluables) et vrai/faux
  (`melanger: non`, Vrai = 0, Faux = 1). Intention `course`.
- Méthodes : choix SIMPLE de la démarche, sans calcul (bonne proposition écrite en premier, index 0,
  options mélangées). Intention `method`.
- Applications (A1, A2) : saisie, erreurs prévues ; `verifier()` parcourt tous les tirages : aucune erreur
  n'égale la bonne réponse, deux erreurs d'une case ne coïncident pas (gardes `{{if}}` sinon).
Un coup de pouce par variation, qui ne donne jamais la réponse. Variables sans `e` ni `i`.

Rangement = nœud du point : 4-015 → « définition » (C3, C4 aussi : la série « Puissances de 10 » garde sa
notion) ; 4-016 → « produit de puissances ».

M1 v0 et v1 : exposant PAIR seulement (2 ou 4) ; avec un exposant impair, l'option-piège « aⁿ puis un signe
moins » (v0) ou « multiplier −a n fois » (v1) donnerait le bon résultat.

Usage : python3 docs/wip/questions/series-4e-puissances.py scripts/questions/4e-series-puissances
"""
import json
import os
import sys
from itertools import product

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'

N_DEF = 'Nombres et calculs > Puissances : sens et écritures > définition'
N_PROD = 'Nombres et calculs > Puissances : calculs > produit de puissances'


# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-4e-inverse)
# ---------------------------------------------------------------------------------------------

def spec(desc, vi, answers, status, variables=None, message=None, violations=None):
    s = {'description': desc, 'variationIndex': vi,
         'variables': {k: str(v) for k, v in (variables or {}).items()},
         'answers': answers if isinstance(answers, list) else [answers],
         'expected': {'status': status}}
    if message:
        s['expected']['expectedErrorMessage'] = message
    if violations:
        s['expected']['constraintViolations'] = violations
    return s


def modele(title, point, noeud, variations, specs, description, intent=None, carte=False,
           delay=20, instruction=None):
    options = {}
    if intent:
        options['intent'] = intent
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['4'], 'level': 1, 'delay': delay,
         'status': 'draft'}
    if instruction:
        m['exerciseInstruction'] = instruction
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


def saisie(enonce, reponse, erreurs, steps, hint, variables, conditions, forme=None):
    b = {'expectedAnswer': reponse,
         'expectedErrors': [{'answer': a, 'message': m, 'label': l} for a, m, l in erreurs]}
    if forme:
        b['requiredForm'] = forme
    return tirage({'statement': enonce, 'variables': [], 'conditions': [], 'blanks': [b],
                   'correction': {'steps': steps}, 'hint': hint}, variables, conditions)


def specs_saisie(vi, t, juste, erreurs):
    """juste : écriture tapée ; erreurs : [(écriture tapée, message résolu, label)]."""
    out = [spec('Réponse juste : ' + juste, vi, juste, 'correct', t)]
    for tap, msg, label in erreurs:
        out.append(spec('Erreur prévue : ' + label, vi, tap, 'incorrect', t, msg))
    return out


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# ---------------------------------------------------------------------------------------------
# Vérification des Applications sur tous les tirages (valeurs entières, ou exposants d'une même base)
# ---------------------------------------------------------------------------------------------

VERIFS = []  # (nom, vi, tirages, juste(t), [erreur(t)])


def verifier():
    total = 0
    for nom, vi, tirages, juste, errs in VERIFS:
        assert tirages, (nom, vi)
        for t in tirages:
            j = juste(t)
            vals = [v for v in (f(t) for f in errs) if v is not None]
            for k, v in enumerate(vals):
                assert v != j, (nom, vi, k, t)
                for k2 in range(k + 1, len(vals)):
                    assert vals[k2] != v, (nom, vi, k, k2, t)
        total += len(tirages)
        print(f'  {nom} v{vi} : {len(tirages)} tirages')
    print('tirages vérifiés :', total)


# =============================================================================================
# A. Définition d'une puissance · Cours (4-015)
# =============================================================================================

ajouter('01-C1-carte-definition', modele(
    "Carte : la définition d'une puissance", '4-015', N_DEF,
    [carte_v(r"Que signifie $a^n$ ? Comment le lit-on, et quel est son signe ?",
             [r"Pour un entier $n \geq 1$, $a^n = a \times a \times \cdots \times a$ : le produit de"
              r" **$n$ facteurs** égaux à $a$. Le nombre $a$ est la **base**, $n$ est l'**exposant**.",
              r"$a^1 = a$ et, par convention, $a^0 = 1$ (pour $a \neq 0$).",
              r"$a^2$ se lit « $a$ au carré », $a^3$ « $a$ au cube », $a^5$ « $a$ exposant $5$ ».",
              r"$a^n$ n'est pas $a \times n$ : $2^5 = 2 \times 2 \times 2 \times 2 \times 2 = 32$, alors que"
              r" $2 \times 5 = 10$.",
              r"Les parenthèses comptent : $(-3)^2 = (-3) \times (-3) = 9$, mais $-3^2 = -(3 \times 3) = -9$.",
              r"Une puissance d'un nombre négatif est **positive** si l'exposant est **pair**, **négative**"
              r" s'il est **impair** : $(-2)^4 = 16$, $(-2)^3 = -8$."],
             r"Écris $2^3$ comme un produit.")],
    [], "Carte de cours : définition de a^n (n facteurs), base et exposant, a^1 et a^0, lecture, a^n ≠ a × n,"
    " (−3)² et −3², signe selon la parité de l'exposant", intent='course', carte=True, delay=30))

ajouter('02-C2-vrai-faux-definition', modele(
    "Cours : la définition d'une puissance, vrai ou faux", '4-015', N_DEF,
    [vrai_faux(r'${{a}}^{ {{n}} } = {{a}} \times {{n}}$', False,
               [r'${{a}}^{ {{n}} }$ est le produit de ${{n}}$ facteurs égaux à ${{a}}$ :'
                r' ${{a}}^{ {{n}} } = {{eval:a^n}}$.',
                r'${{a}} \times {{n}} = {{eval:a*n}}$ : ce n\'est pas le même nombre.'],
               r'Écris ${{a}}^{ {{n}} }$ comme un produit.',
               [('a', '2..9'), ('n', '3..5')]),
     vrai_faux(r'$(-{{a}})^{ {{n}} }$ est un nombre positif.', True,
               [r'$(-{{a}})^{ {{n}} }$ est le produit de ${{n}}$ facteurs égaux à $-{{a}}$.',
                r'L\'exposant ${{n}}$ est pair : les facteurs négatifs se regroupent par deux, et chaque paire'
                r' donne un produit positif. $(-{{a}})^{ {{n}} } = {{eval:a^n}}$.'],
               r'Compte les facteurs négatifs du produit.',
               [('a', '2..9'), ('n', '2|4')]),
     vrai_faux(r'$-{{a}}^2 = {{eval:a*a}}$', False,
               [r'Sans parenthèses, l\'exposant ne porte que sur ${{a}}$ : $-{{a}}^2 = -({{a}} \times {{a}})$.',
                r'Donc $-{{a}}^2 = -{{eval:a*a}}$. C\'est $(-{{a}})^2$ qui vaut ${{eval:a*a}}$.'],
               r'Sur quoi porte l\'exposant quand il n\'y a pas de parenthèses ?',
               [('a', '2..9')]),
     vrai_faux(r'${{a}}^0 = 0$', False,
               [r'Par convention, la puissance d\'exposant $0$ d\'un nombre non nul vaut $1$ :'
                r' ${{a}}^0 = 1$.'],
               r'Que vaut un nombre non nul à la puissance $0$ ?',
               [('a', '2..9')])],
    specs_vf(0, False, {'a': 2, 'n': 5}) + specs_vf(1, True, {'a': 3, 'n': 4})
    + specs_vf(2, False, {'a': 5}) + specs_vf(3, False, {'a': 7}),
    "Vrai ou faux : a^n = a × n (faux) ; (−a)^n, n pair, est positif (vrai) ; −a² = a² (faux) ; a^0 = 0"
    " (faux)", intent='course'))

# =============================================================================================
# B. Définition d'une puissance · Méthodes (4-015)
# =============================================================================================

ajouter('03-M1-methode-calculer', modele(
    'Méthode : calculer une puissance, par où commencer ?', '4-015', N_DEF,
    [choix(r'Pour calculer $(-{{a}})^{ {{n}} }$, on…',
           r'multiplie $-{{a}}$ par lui-même : ${{n}}$ facteurs égaux à $-{{a}}$, et le résultat est positif.',
           [r'calcule ${{a}}^{ {{n}} }$, puis on met un signe moins devant.',
            r'calcule $-{{a}} \times {{n}}$.',
            r'multiplie ${{n}}$ par lui-même ${{a}}$ fois.'],
           [r'Les parenthèses disent que la base est $-{{a}}$ : $(-{{a}})^{ {{n}} }$ est le produit de ${{n}}$'
            r' facteurs égaux à $-{{a}}$.',
            r'L\'exposant ${{n}}$ est pair : le résultat est positif. L\'exposant ne multiplie pas la base, et'
            r' base et exposant ne s\'échangent pas.'],
           r'Quelle est la base ? Les parenthèses te le disent.',
           [('a', '2..5'), ('n', '2|4')]),
     choix(r'Pour calculer $-{{a}}^{ {{n}} }$, on…',
           r'calcule ${{a}}^{ {{n}} }$, puis on prend l\'opposé du résultat.',
           [r'multiplie $-{{a}}$ par lui-même : ${{n}}$ facteurs égaux à $-{{a}}$.',
            r'calcule $-{{a}} \times {{n}}$.',
            r'calcule ${{a}} \times {{n}}$, puis on prend l\'opposé.'],
           [r'Sans parenthèses, l\'exposant ne porte que sur ${{a}}$ : $-{{a}}^{ {{n}} }$ est l\'opposé de'
            r' ${{a}}^{ {{n}} }$.',
            r'Multiplier $-{{a}}$ par lui-même, c\'est calculer $(-{{a}})^{ {{n}} }$, un autre nombre ;'
            r' et l\'exposant ne multiplie pas la base.'],
           r'Sur quoi porte l\'exposant quand il n\'y a pas de parenthèses ?',
           [('a', '2..5'), ('n', '2|4')]),
     choix(r'Pour calculer ${{k}} \times {{a}}^{ {{n}} }$, on…',
           r'calcule d\'abord ${{a}}^{ {{n}} }$, puis on multiplie le résultat par ${{k}}$.',
           [r'calcule ${{k}} \times {{a}}$, puis on met le résultat à la puissance ${{n}}$.',
            r'calcule ${{k}} \times {{a}} \times {{n}}$.',
            r'calcule ${{k}} \times {{a}} + {{n}}$.'],
           [r'La puissance est **prioritaire** sur le produit, comme une parenthèse : on calcule d\'abord'
            r' ${{a}}^{ {{n}} }$.',
            r'L\'exposant ne porte que sur ${{a}}$ : ${{k}} \times {{a}}^{ {{n}} }$ n\'est pas'
            r' $({{k}} \times {{a}})^{ {{n}} }$.'],
           r'Sur quel nombre porte l\'exposant ? Qu\'est-ce qui passe en premier ?',
           [('k', '2..9'), ('a', '2..5'), ('n', '2..4')], ['k!=a'])],
    specs_choix(0, 'n facteurs égaux à −a', ['signe moins devant a^n', '−a × n', 'base et exposant échangés'],
                {'a': 3, 'n': 4})
    + specs_choix(1, "a^n puis l'opposé", ['(−a)^n', '−a × n', "a × n puis l'opposé"], {'a': 3, 'n': 2})
    + specs_choix(2, "a^n d'abord", ['(k × a)^n', 'k × a × n', 'k × a + n'], {'k': 2, 'a': 3, 'n': 2}),
    "Choix de la démarche : (−a)^n (n facteurs égaux à −a), −a^n (a^n puis l'opposé), k × a^n (la puissance"
    " d'abord)", intent='method'))

# =============================================================================================
# C. Définition d'une puissance · Applications (4-015)
# =============================================================================================

M_AXN = r"Tu as multiplié la base par l'exposant : l'exposant compte les facteurs égaux à la base."
M_MOINS1 = r"Il te manque un facteur : l'exposant donne le nombre de facteurs du produit."
M_ECH = r"Tu as échangé la base et l'exposant : la base est le nombre répété, l'exposant compte ses facteurs."
M_ECH_GARDE = r"Il y a un facteur de trop : l'exposant donne le nombre de facteurs du produit."
M_SIGNE = r"Le signe est faux : avec un exposant pair le résultat est positif, avec un exposant impair il est négatif."
M_MAXN = r"Tu as multiplié la base par l'exposant : l'exposant compte les facteurs égaux à $-a$, pas un produit par lui."

# v0 : a^n, a de 2 à 5, n de 2 à 5, a^n ≤ 625, sans 2² (2 × 2 = 2²) ; garde : n^a = a^n → a^(n+1)
T_A1_0 = [{'a': a, 'n': n} for a, n in product(range(2, 6), range(2, 6)) if a ** n <= 625 and a ** n > 4]
T_A1_1 = [{'a': a, 'n': n} for a, n in product(range(2, 6), range(3, 6))]
G_ECH = 'n^a==a^n'
G_MOINS = 'a*n==a^(n-1)'  # 2 × 4 = 2³, 3 × 3 = 3² : doublon inerte de « base × exposant »
VERIFS += [
    ('A1', 0, T_A1_0, lambda t: t['a'] ** t['n'],
     [lambda t: t['a'] * t['n'],
      lambda t: None if t['a'] * t['n'] == t['a'] ** (t['n'] - 1) else t['a'] ** (t['n'] - 1),
      lambda t: t['a'] ** (t['n'] + 1) if t['n'] ** t['a'] == t['a'] ** t['n'] else t['n'] ** t['a']]),
    ('A1', 1, T_A1_1, lambda t: (-t['a']) ** t['n'],
     [lambda t: -((-t['a']) ** t['n']), lambda t: -t['a'] * t['n'],
      lambda t: None if t['n'] == t['a'] ** 2 else (-t['a']) ** (t['n'] - 1)]),
]

ajouter('04-A1-valeur-signe', modele(
    "Valeur et signe d'une puissance", '4-015', N_DEF,
    [saisie(r'$${{a}}^{ {{n}} } = ?$$', '{{eval:a^n}}',
            [('{{eval:a*n}}', M_AXN, 'base × exposant'),
             ('{{if:' + G_MOINS + '|{{eval:a*n}}|{{eval:a^(n-1)}}}}',
              '{{if:' + G_MOINS + '|' + M_AXN + '|' + M_MOINS1 + '}}', 'un facteur de moins'),
             ('{{if:' + G_ECH + '|{{eval:a^(n+1)}}|{{eval:n^a}}}}',
              '{{if:' + G_ECH + '|' + M_ECH_GARDE + '|' + M_ECH + '}}', 'base et exposant échangés')],
            [r'${{a}}^{ {{n}} }$ est le produit de ${{n}}$ facteurs égaux à ${{a}}$.',
             r'${{a}}^{ {{n}} } = {{a}}{{if:n>=2| \times {{a}}|}}{{if:n>=3| \times {{a}}|}}'
             r'{{if:n>=4| \times {{a}}|}}{{if:n>=5| \times {{a}}|}} = {{eval:a^n}}$'],
            r'Écris ${{a}}^{ {{n}} }$ comme un produit, puis calcule-le de proche en proche.',
            [('a', '2..5'), ('n', '2..5')], ['a^n<=625', 'a^n>4']),
     saisie(r'$$(-{{a}})^{ {{n}} } = ?$$', '{{eval:(-a)^n}}',
            [('{{eval:-((-a)^n)}}', M_SIGNE, 'signe faux'),
             ('{{eval:-a*n}}', M_MAXN, 'base × exposant'),
             ('{{if:n==a^2|{{eval:-a*n}}|{{eval:(-a)^(n-1)}}}}',
              '{{if:n==a^2|' + M_MAXN + '|' + M_MOINS1 + '}}', 'un facteur de moins')],
            [r'$(-{{a}})^{ {{n}} }$ est le produit de ${{n}}$ facteurs égaux à $-{{a}}$ : la valeur'
             r' absolue est ${{a}}^{ {{n}} } = {{eval:a^n}}$.',
             r'L\'exposant ${{n}}$ est {{if:mod(n,2)==0|pair : le résultat est positif|impair : le résultat'
             r' est négatif}}. $(-{{a}})^{ {{n}} } = {{eval:(-a)^n}}$.'],
            r'Calcule d\'abord ${{a}}^{ {{n}} }$, puis cherche le signe : combien y a-t-il de facteurs'
            r' négatifs ?',
            [('a', '2..5'), ('n', '3..5')], [])],
    specs_saisie(0, {'a': 3, 'n': 4}, '81',
                 [('12', M_AXN, 'base × exposant'), ('27', M_MOINS1, 'un facteur de moins'),
                  ('64', M_ECH, 'base et exposant échangés')])
    + specs_saisie(0, {'a': 2, 'n': 4}, '16',
                   [('32', M_ECH_GARDE, 'garde : 4² = 2⁴, un facteur de trop')])
    + specs_saisie(1, {'a': 2, 'n': 5}, '-32',
                   [('32', M_SIGNE, 'signe faux'), ('-10', M_MAXN, 'base × exposant'),
                    ('16', M_MOINS1, 'un facteur de moins')])
    + specs_saisie(1, {'a': 3, 'n': 4}, '81', [('-81', M_SIGNE, 'signe faux')]),
    "Valeur et signe d'une puissance : a^n (a^n ≤ 625) ; (−a)^n, n de 3 à 5 ; erreurs prévues : base ×"
    " exposant, un facteur de moins, base et exposant échangés, signe faux", delay=30, instruction='Calcule.'))

# =============================================================================================
# D. Puissances de 10 · Cours (4-015)
# =============================================================================================

ajouter('05-C3-carte-puissances-de-10', modele(
    'Carte : les puissances de 10', '4-015', N_DEF,
    [carte_v(r'Comment écrire $10^n$ et $k \times 10^n$ en écriture décimale ?',
             [r'Pour un entier $n \geq 1$, $10^n$ s\'écrit **$1$ suivi de $n$ zéros** :'
              r' $10^3 = 1\,000$, $10^6 = 1\,000\,000$ (un million).',
              r'$10^1 = 10$ et $10^0 = 1$.',
              r'$k \times 10^n$ s\'écrit $k$ suivi de $n$ zéros : $7 \times 10^4 = 70\,000$.',
              r'Ne pas confondre $10^n$ et $10 \times n$ : $10^4 = 10\,000$, alors que $10 \times 4 = 40$.'],
             r'Écris $10^3$ comme un produit de facteurs égaux à $10$.')],
    [], "Carte de cours : 10^n = 1 suivi de n zéros, 10^1 et 10^0, k × 10^n, 10^n ≠ 10 × n",
    intent='course', carte=True, delay=30))

ajouter('06-C4-vrai-faux-puissances-de-10', modele(
    'Cours : les puissances de 10, vrai ou faux', '4-015', N_DEF,
    [vrai_faux(r'$10^{ {{n}} } = {{eval:10*n}}$', False,
               [r'$10^{ {{n}} }$ est le produit de ${{n}}$ facteurs égaux à $10$ : $1$ suivi de ${{n}}$ zéros,'
                r' soit ${{eval:10^n}}$.',
                r'${{eval:10*n}}$, c\'est $10 \times {{n}}$.'],
               r'Combien de zéros suivent le $1$ dans $10^{ {{n}} }$ ?',
               [('n', '2..6')]),
     vrai_faux(r'$10^{ {{eval:3*k}} }$ = un {{if:k==1|millier|{{if:k==2|million|milliard}}}}.', True,
               [r'$10^{ {{eval:3*k}} }$ s\'écrit $1$ suivi de ${{eval:3*k}}$ zéros : ${{eval:10^(3*k)}}$.',
                r'C\'est un {{if:k==1|millier|{{if:k==2|million|milliard}}}}.'],
               r'Écris $10^{ {{eval:3*k}} }$ avec des zéros.',
               [('k', '1..3')]),
     vrai_faux(r'$10^0 = 0$', False,
               [r'Par convention, $10^0 = 1$ (comme toute puissance d\'exposant $0$ d\'un nombre non nul).',
                r'On le retrouve : $10^2 = 100$, $10^1 = 10$, $10^0 = 1$ : on divise par $10$ à chaque fois.'],
               r'Que vaut $10^1$ ? Et en divisant encore par $10$ ?')],
    specs_vf(0, False, {'n': 4}) + specs_vf(1, True, {'k': 2}) + specs_vf(2, False),
    "Vrai ou faux : 10^n = 10 × n (faux) ; 10^3, 10^6, 10^9 = un millier, un million, un milliard (vrai) ;"
    " 10^0 = 0 (faux)", intent='course'))

# =============================================================================================
# E. Produit de puissances · Cours (4-016)
# =============================================================================================

ajouter('07-C5-carte-multiplier', modele(
    'Carte : multiplier des puissances', '4-016', N_PROD,
    [carte_v(r'Comment écrire $a^m \times a^n$ et $a^n \times b^n$ sous la forme d\'une seule puissance ?',
             [r'**Même base** : on ajoute les exposants. $a^m \times a^n = a^{m+n}$, car on compte les'
              r' facteurs : $2^3 \times 2^2 = (2 \times 2 \times 2) \times (2 \times 2) = 2^5$.',
              r'Un facteur sans exposant a l\'exposant $1$ : $a \times a^n = a^{n+1}$.',
              r'**Même exposant** : on multiplie les bases. $a^n \times b^n = (a \times b)^n$ :'
              r' $2^3 \times 5^3 = 10^3 = 1\,000$.',
              r'**Aucune règle** pour une somme $a^m + a^n$, ni pour $a^m \times b^n$ quand bases et exposants'
              r' diffèrent : on calcule chaque puissance. $2^3 + 2^4 = 8 + 16 = 24$, ce n\'est pas $2^7$.'],
             r'Écris $2^3 \times 2^2$ comme un produit de $2$ : combien de facteurs ?')],
    [], "Carte de cours : a^m × a^n = a^(m+n), a × a^n, a^n × b^n = (ab)^n, aucune règle pour une somme ni"
    " pour bases et exposants différents", intent='course', carte=True, delay=30))

# =============================================================================================
# F. Produit de puissances · Méthodes (4-016)
# =============================================================================================

ajouter('08-M2-methode-multiplier', modele(
    'Méthode : multiplier des puissances, que faire ?', '4-016', N_PROD,
    [choix(r'Pour écrire ${{a}}^{ {{m}} } \times {{a}}^{ {{n}} }$ sous la forme d\'une seule puissance,'
           r' on…',
           r'ajoute les exposants.',
           [r'multiplie les exposants.',
            r'multiplie les bases et on ajoute les exposants.',
            r'ne peut pas : les exposants sont différents.'],
           [r'Les deux puissances ont la même base, ${{a}}$ : on compte tous les facteurs, ${{m}}$ puis'
            r' ${{n}}$.',
            r'${{a}}^{ {{m}} } \times {{a}}^{ {{n}} } = {{a}}^{ {{m}} + {{n}} } = {{a}}^{ {{eval:m+n}} }$ ;'
            r' la base ne change pas.'],
           r'Écris chaque puissance comme un produit, puis compte les facteurs.',
           [('a', '2..9'), ('m', '2..6'), ('n', '2..6')], ['m!=n']),
     choix(r'Pour écrire ${{a}} \times {{a}}^{ {{n}} }$ sous la forme d\'une seule puissance, on…',
           r'écrit ${{a}} = {{a}}^1$, puis on ajoute les exposants.',
           [r'garde ${{a}}^{ {{n}} }$ : le facteur ${{a}}$ ne compte pas.',
            r'écrit ${{n}} \times {{a}}$.',
            r'multiplie les exposants $1$ et ${{n}}$.'],
           [r'Le facteur ${{a}}$ compte : c\'est ${{a}}^1$.',
            r'${{a}} \times {{a}}^{ {{n}} } = {{a}}^{1 + {{n}}} = {{a}}^{ {{eval:n+1}} }$.'],
           r'Quel est l\'exposant d\'un nombre écrit sans exposant ?',
           [('a', '2..9'), ('n', '2..6')]),
     choix(r'Pour calculer $({{p}} \times {{q}})^{ {{n}} }$, on…',
           r'calcule ${{p}} \times {{q}} = {{eval:p*q}}$, puis on élève le résultat à la puissance ${{n}}$.',
           [r'calcule ${{p}} \times {{q}}^{ {{n}} }$.',
            r'calcule ${{p}}^{ {{n}} } \times {{q}}$.',
            r'calcule ${{p}} \times {{q}} \times {{n}}$.'],
           [r'La parenthèse est la base : on la calcule d\'abord, $({{p}} \times {{q}})^{ {{n}} } ='
            r' {{eval:p*q}}^{ {{n}} }$.',
            r'On peut aussi élever chaque facteur : ${{p}}^{ {{n}} } \times {{q}}^{ {{n}} }$ ; mais jamais un'
            r' seul des deux.'],
           r'Sur quoi porte l\'exposant ? Regarde la parenthèse.',
           [('p', '4|5|20|25'), ('q', 'eval:100/p'), ('n', '2..4')])],
    specs_choix(0, 'ajouter les exposants', ['les multiplier', 'bases multipliées', 'impossible'],
                {'a': 3, 'm': 4, 'n': 5})
    + specs_choix(1, 'a = a^1 puis ajouter', ['garder a^n', 'n × a', 'exposants multipliés'], {'a': 5, 'n': 3})
    + specs_choix(2, 'p × q puis la puissance', ['p × q^n', 'p^n × q', 'p × q × n'], {'p': 4, 'q': 25, 'n': 3}),
    "Choix de la démarche : a^m × a^n (ajouter les exposants), a × a^n (a = a^1), (p × q)^n (le produit"
    " d'abord)", intent='method'))

# =============================================================================================
# G. Produit de puissances · Applications (4-016)
# =============================================================================================

M_OUBLI1 = r"Le facteur sans exposant compte aussi : il a l'exposant $1$, à ajouter aux autres."
M_BASES = r"Tu as multiplié les bases : quand la base est la même, elle ne change pas ; on ajoute les exposants."
M_EXPMUL = r"Tu as multiplié les exposants : pour des puissances de même base, on ajoute les exposants."
M_OUBLI3 = r"Il manque un facteur : il y a trois puissances, il faut ajouter les trois exposants."

BASES = 'a|x|y|2|3|5|7'
# Les erreurs sont des puissances de la MÊME base : on compare les exposants (base ≥ 2 ou lettre).
T_A2_0 = [{'n': n} for n in range(2, 7)]
T_A2_1 = [{'m': m, 'n': n, 'p': p} for m, n, p in product(range(2, 5), repeat=3) if m * n * p != 3 * (m + n + p)]
VERIFS += [
    ('A2', 0, T_A2_0, lambda t: t['n'] + 1, [lambda t: t['n'], lambda t: 2 * t['n']]),
    ('A2', 1, T_A2_1, lambda t: t['m'] + t['n'] + t['p'],
     [lambda t: t['m'] * t['n'] * t['p'], lambda t: t['m'] + t['n'],
      lambda t: 3 * (t['m'] + t['n'] + t['p'])]),
]

ajouter('09-A2-une-seule-puissance', modele(
    'Écrire un produit de puissances sous une seule puissance', '4-016', N_PROD,
    [saisie(r'$${{B}} \times {{B}}^{ {{n}} } = ?$$', '{{B}}^{ {{eval:n+1}} }',
            [('{{B}}^{ {{n}} }', M_OUBLI1, 'facteur sans exposant oublié'),
             ('{{B}}^{ {{eval:2*n}} }', M_BASES, 'bases multipliées')],
            [r'${{B}} = {{B}}^1$ : on ajoute les exposants.',
             r'${{B}} \times {{B}}^{ {{n}} } = {{B}}^{1 + {{n}}} = {{B}}^{ {{eval:n+1}} }$'],
            r'Quel est l\'exposant de ${{B}}$ écrit seul ?',
            [('B', BASES), ('n', '2..6')], [], forme='power'),
     saisie(r'$${{B}}^{ {{m}} } \times {{B}}^{ {{n}} } \times {{B}}^{ {{p}} } = ?$$',
            '{{B}}^{ {{eval:m+n+p}} }',
            [('{{B}}^{ {{eval:m*n*p}} }', M_EXPMUL, 'exposants multipliés'),
             ('{{B}}^{ {{eval:m+n}} }', M_OUBLI3, 'un facteur oublié'),
             ('{{B}}^{ {{eval:3*(m+n+p)}} }', M_BASES, 'bases multipliées')],
            [r'Les trois puissances ont la même base, ${{B}}$ : on ajoute les trois exposants.',
             r'${{B}}^{ {{m}} } \times {{B}}^{ {{n}} } \times {{B}}^{ {{p}} } = {{B}}^{ {{m}} + {{n}} + {{p}} }'
             r' = {{B}}^{ {{eval:m+n+p}} }$'],
            r'Combien de facteurs égaux à ${{B}}$ y a-t-il en tout ?',
            [('B', BASES), ('m', '2..4'), ('n', '2..4'), ('p', '2..4')], ['m*n*p!=3*(m+n+p)'], forme='power')],
    specs_saisie(0, {'B': 3, 'n': 4}, '3^{5}',
                 [('3^{4}', M_OUBLI1, 'facteur sans exposant oublié'), ('9^{4}', M_BASES, 'bases multipliées')])
    + [spec('La valeur, pas une puissance : 243', 0, '243', 'bad_form', {'B': 3, 'n': 4}, violations=['form'])]
    + specs_saisie(0, {'B': 'x|x', 'n': 3}, 'x^{4}', [('x^{3}', M_OUBLI1, 'facteur sans exposant oublié')])
    + specs_saisie(1, {'B': 2, 'm': 2, 'n': 3, 'p': 4}, '2^{9}',
                   [('2^{24}', M_EXPMUL, 'exposants multipliés'), ('2^{5}', M_OUBLI3, 'un facteur oublié'),
                    ('8^{9}', M_BASES, 'bases multipliées')])
    + specs_saisie(1, {'B': 'a|a', 'm': 3, 'n': 2, 'p': 2}, 'a^{7}', [('a^{12}', M_EXPMUL, 'exposants multipliés')]),
    "Écrire sous une seule puissance : a × a^n ; a^m × a^n × a^p (base nombre ou lettre) ; erreurs prévues :"
    " facteur sans exposant oublié, bases multipliées, exposants multipliés, un facteur oublié",
    delay=30, instruction="Écris sous la forme d'une seule puissance."))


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
    if os.path.exists(chemin):
        ancien = json.load(open(chemin, encoding='utf-8'))
        if 'id' in ancien:
            m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


if __name__ == '__main__':
    verifier()
    for nom, m in MODELES:
        ecrire(sys.argv[1], nom, m)
    print(len(MODELES), 'modèles écrits dans', sys.argv[1])
