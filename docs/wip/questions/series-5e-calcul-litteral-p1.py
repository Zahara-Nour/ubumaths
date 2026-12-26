"""Écrit les 12 modèles neufs de la partie 1 « Écrire et calculer une expression » du chantier
series-5e-calcul-litteral (5e, chapitre « Calcul littéral ») dans le dossier donné
(scripts/questions/5e-series-calcul-litteral), préfixes 01 à 12.

Phase 0 validée par David le 2026-12-21 : docs/archive/wip/series-5e-calcul-litteral-progress.md, section
« Lot des modèles : phase 0 » (C1, C2, A1, P1, P2, C3, C4, M1, P3, C5, C6, M2). Détail des
variations : docs/wip/questions/series-5e-calcul-litteral-composition.py.

Formes :
- Cours : cartes à retourner (C1, C3, C5 : `courseCard`, modèles à part, non évaluables) et vrai/faux
  (C2, C4, C6 : `melanger: non`, Vrai = 0, Faux = 1). Intention `course`.
- Méthodes (M1, M2) : choix SIMPLE de la démarche, sans calcul (bonne proposition écrite en premier,
  index 0, options mélangées). Intention `method`. Le piège de chaque option est dit dans la correction.
- Applications et Problèmes (A1, P1, P2, P3) : une case à saisie par variation, trois erreurs prévues.
  Chaque réponse (juste ou erreur) est écrite une seule fois, en texte du modèle (`{{v}}`, `{{eval:…}}`,
  `{{if:…}}`), et le même texte sert au contrôle : sur TOUS les tirages, il est résolu puis lu comme un
  polynôme de la lettre de la case (ou comme un nombre) ; aucune erreur n'égale la bonne réponse et deux
  erreurs d'une case ne sont jamais égales (`controles`).
- A1, P1, P2 : une formule juste s'accepte sous toute forme (3(n + 1) ou 3n + 3), d'où
  `options.constraints.form: 'off'`.
Un coup de pouce par variation, qui ne donne jamais la réponse. Jamais `courseQuestion`.
Variables : jamais `e` ni `i`.

Rangement : 5-034 → « Algèbre > Calcul littéral » ; 5-035, 5-036 → « Algèbre > Calcul littéral >
substitution ».

Usage : python3 docs/wip/questions/series-5e-calcul-litteral-p1.py scripts/questions/5e-series-calcul-litteral
"""
import json
import os
import re
import sys
from fractions import Fraction

DOSSIER = sys.argv[1] if __name__ == '__main__' else None

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_CL = 'Algèbre > Calcul littéral'
N_SUB = 'Algèbre > Calcul littéral > substitution'
FORME_LIBRE = {'constraints': {'form': 'off'}}


# ---------------------------------------------------------------------------------------------
# Évaluation des textes du modèle ({{v}}, {{eval:…}}, {{if:cond|oui|non}})
# ---------------------------------------------------------------------------------------------

def _py(expr):
    return expr.replace('^', '**')


def _valeur(expr, env):
    r = eval(_py(expr), {'mod': lambda a, b: a % b},
             {k: Fraction(v) for k, v in env.items() if not isinstance(v, str)})
    return Fraction(r)


def _texte_nombre(x):
    x = Fraction(x)
    return str(x.numerator) if x.denominator == 1 else str(float(x)).replace('.', ',')


def _fin_accolades(s, i):
    prof = 0
    while i < len(s):
        if s.startswith('{{', i):
            prof += 1
            i += 2
        elif s.startswith('}}', i):
            prof -= 1
            i += 2
            if prof == 0:
                return i
        else:
            i += 1
    raise ValueError(s)


def _separer(s):
    morceaux, prof, debut, i = [], 0, 0, 0
    while i < len(s):
        if s.startswith('{{', i):
            prof += 1
            i += 2
        elif s.startswith('}}', i):
            prof -= 1
            i += 2
        elif s[i] == '|' and prof == 0:
            morceaux.append(s[debut:i])
            i += 1
            debut = i
        else:
            i += 1
    morceaux.append(s[debut:])
    assert len(morceaux) == 3, s
    return morceaux


def resoudre(texte, env):
    out, i = '', 0
    while i < len(texte):
        if texte.startswith('{{', i):
            j = _fin_accolades(texte, i)
            corps = texte[i + 2:j - 2]
            if corps.startswith('if:'):
                cond, oui, non = _separer(corps[3:])
                out += resoudre(oui if _valeur(resoudre(cond, env), env) else non, env)
            elif corps.startswith('eval:'):
                out += _texte_nombre(_valeur(resoudre(corps[5:].split(';')[0], env), env))
            else:
                out += str(env[corps])
            i = j
        else:
            out += texte[i]
            i += 1
    return out


# ---------------------------------------------------------------------------------------------
# Lecture d'une réponse tapée comme polynôme d'une lettre (coefficients exacts)
# ---------------------------------------------------------------------------------------------

def _p_add(p, q):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + v
    return {k: v for k, v in r.items() if v != 0}


def _p_mul(p, q):
    r = {}
    for a, x in p.items():
        for b, y in q.items():
            r[a + b] = r.get(a + b, 0) + x * y
    return {k: v for k, v in r.items() if v != 0}


def polynome(texte, lettre):
    """`3(n+1)`, `n+1^2`, `2\\times c`, `(n+1)^2` → {degré: coefficient}."""
    s = texte.replace('\\times', '*').replace('×', '*').replace(' ', '').replace('{', '(') \
        .replace('}', ')').replace(',', '.')
    pos = [0]

    def voir():
        return s[pos[0]] if pos[0] < len(s) else ''

    def somme():
        p = produit()
        while voir() in ('+', '-'):
            op = voir()
            pos[0] += 1
            q = produit()
            p = _p_add(p, q if op == '+' else {k: -v for k, v in q.items()})
        return p

    def produit():
        p = puissance()
        while True:
            c = voir()
            if c == '*':
                pos[0] += 1
                p = _p_mul(p, puissance())
            elif c and (c == '(' or c == lettre or c.isdigit()):
                p = _p_mul(p, puissance())
            else:
                return p

    def puissance():
        b = atome()
        if voir() == '^':
            pos[0] += 1
            m = re.match(r'\d+', s[pos[0]:])
            assert m, texte
            pos[0] += len(m.group())
            r = {0: Fraction(1)}
            for _ in range(int(m.group())):
                r = _p_mul(r, b)
            return r
        return b

    def atome():
        c = voir()
        if c == '-':
            pos[0] += 1
            return {k: -v for k, v in atome().items()}
        if c == '(':
            pos[0] += 1
            p = somme()
            assert voir() == ')', texte
            pos[0] += 1
            return p
        if c == lettre:
            pos[0] += 1
            return {1: Fraction(1)}
        m = re.match(r'\d+(\.\d+)?', s[pos[0]:])
        assert m, (texte, pos[0])
        pos[0] += len(m.group())
        v = Fraction(m.group())
        return {0: v} if v else {}

    p = somme()
    assert pos[0] == len(s), texte
    return tuple(sorted(p.items()))


# ---------------------------------------------------------------------------------------------
# Briques
# ---------------------------------------------------------------------------------------------

def spec(desc, vi, answers, status, variables=None, message=None):
    s = {'description': desc, 'variationIndex': vi,
         'variables': {k: str(v) for k, v in (variables or {}).items()},
         'answers': answers if isinstance(answers, list) else [answers],
         'expected': {'status': status}}
    if message:
        s['expected']['expectedErrorMessage'] = message
    return s


def modele(title, point, noeud, variations, specs, description, intent=None, carte=False,
           delay=30, options=None):
    opts = dict(options or {})
    if intent:
        opts['intent'] = intent
    if carte:
        opts['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['5'], 'level': 1, 'delay': delay,
         'status': 'draft'}
    if opts:
        m['options'] = opts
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


def E(answer, message, label):
    """Erreur prévue : `answer` = texte du modèle (`3n+1`, `{{eval:6*d}}`…)."""
    return {'answer': answer, 'message': message, 'label': label}


def G(cond, sinon, sioui):
    """Erreur gardée : `sioui` quand `cond` est vraie, `sinon` sinon."""
    return {'cond': cond, 'sinon': sinon, 'sioui': sioui}


def _ecrire_erreur(e):
    if 'cond' in e:
        oui, non = _ecrire_erreur(e['sioui']), _ecrire_erreur(e['sinon'])
        return {'answer': '{{if:' + e['cond'] + '|' + oui['answer'] + '|' + non['answer'] + '}}',
                'message': '{{if:' + e['cond'] + '|' + oui['message'] + '|' + non['message'] + '}}',
                'label': non['label'] + ' ; ' + oui['label'] + ' si ' + e['cond']}
    return {'answer': e['answer'], 'message': e['message'], 'label': e['label']}


# Saisies gardées pour les contrôles et les specs :
# nom → (lettre ou None, domaines, conditions, juste, erreurs)
SAISIES = {}


def saisie(nom, lettre, enonce, juste, erreurs, steps, hint, domaines=(), conditions=()):
    """Une case à saisie ; `lettre` = lettre de la formule attendue, None pour un nombre."""
    SAISIES[nom] = (lettre, list(domaines), list(conditions), juste, erreurs)
    b = {'expectedAnswer': juste, 'expectedErrors': [_ecrire_erreur(e) for e in erreurs]}
    return tirage({'statement': enonce, 'variables': [], 'conditions': [], 'blanks': [b],
                   'correction': {'steps': steps}, 'hint': hint}, list(domaines), list(conditions))


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


def tape(texte):
    """Réponse du modèle résolue → réponse tapée (sans espaces)."""
    return texte.replace(' ', '')


def specs_saisie(nom, vi, variables, autres_justes=()):
    """Spec juste (+ autres écritures justes) + une spec par erreur prévue."""
    _, domaines, _, juste, erreurs = SAISIES[nom]
    env = derives(domaines, variables)
    out = [spec('Réponse juste', vi, tape(resoudre(juste, env)), 'correct', variables)]
    for a in autres_justes:
        out.append(spec('Réponse juste, autre écriture', vi, a, 'correct', variables))
    for e in erreurs:
        w = _ecrire_erreur(e)
        message = message_obtenu(resoudre(w['message'], env))
        out.append(spec('Erreur prévue : ' + resoudre(w['label'], env), vi,
                        tape(resoudre(w['answer'], env)), 'incorrect', variables, message))
    return out


def derives(domaines, env):
    env = dict(env)
    for nom, expr in domaines:
        if nom in env:
            continue
        texte = resoudre(expr, env)
        assert '..' not in texte and '|' not in texte, f'variable tirée {nom} absente de la spec'
        env[nom] = Fraction(texte)
    return env


def message_obtenu(message):
    """Message tel que le juge le rend (`question:specs`, « obtenu ») : dans `$…$`, `2n` → `2 n`."""
    morceaux = message.split('$')
    for k in range(1, len(morceaux), 2):
        morceaux[k] = re.sub(r'(\d)([a-zA-Z])', r'\1 \2', morceaux[k])
    return '$'.join(morceaux)

MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# =============================================================================================
# 1. Écrire une formule avec une lettre (5-034)
# =============================================================================================

VERSO_C1 = [
    r'Une lettre désigne un nombre quelconque : $n$ peut valoir $3$, $10$ ou $2{,}5$.',
    r'Le signe $\times$ se sous-entend devant une lettre ou une parenthèse : $3 \times n$ s\'écrit $3n$'
    r' et $3 \times (n + 1)$ s\'écrit $3(n + 1)$.',
    r'$n \times n$ s\'écrit $n^2$ (« $n$ au carré »).',
    r'Le double de $n$ est $2n$, son triple $3n$, sa moitié $\dfrac{n}{2}$ ; le successeur de $n$ est'
    r' $n + 1$, son prédécesseur $n - 1$.',
    r'Formules de grandeurs : l\'aire d\'un rectangle est $L \times l$, le périmètre d\'un carré de côté'
    r' $c$ est $4c$.']
ajouter('01-C1-carte-ecrire-une-formule', modele(
    'Carte : écrire une formule avec une lettre', '5-034', N_CL,
    [carte_v(r'Comment écrit-on une formule avec une lettre ?', VERSO_C1,
             r'Que devient le signe $\times$ devant une lettre ?')],
    [], 'Carte de cours : une lettre désigne un nombre quelconque ; 3 × n s’écrit 3n ; n × n = n² ;'
    ' double, triple, moitié, successeur, prédécesseur ; aire du rectangle L × l, périmètre du carré 4c',
    intent='course', carte=True))

ajouter('02-C2-vrai-faux-ecrire-une-formule', modele(
    'Cours : vrai ou faux sur l’écriture d’une formule', '5-034', N_CL,
    [vrai_faux(r'$3n$ veut dire $3 + n$.', False,
               [r'$3n$ veut dire $3 \times n$ : le signe $\times$ est sous-entendu devant la lettre.',
                r'Par exemple, pour $n = 5$ : $3n = 3 \times 5 = 15$, alors que $3 + n = 8$.'],
               r'Quel signe est sous-entendu entre $3$ et $n$ ?'),
     vrai_faux(r'$n \times n = 2n$.', False,
               [r'$n \times n$ s\'écrit $n^2$ : c\'est le carré de $n$.',
                r'$2n = n + n$ est le double de $n$. Pour $n = 5$ : $n \times n = 25$, alors que'
                r' $2n = 10$.'],
               r'Essaie avec $n = 5$.'),
     vrai_faux(r'$n + n + n = 3n$.', True,
               [r'Ajouter trois fois $n$, c\'est multiplier $n$ par $3$ : $n + n + n = 3 \times n = 3n$.'],
               r'Ajouter trois fois le même nombre, c\'est le multiplier par combien ?'),
     vrai_faux(r'$5 \times n$ s\'écrit $5n$.', True,
               [r'Le signe $\times$ se sous-entend devant une lettre : $5 \times n = 5n$.'],
               r'Peut-on supprimer le signe $\times$ devant une lettre ?')],
    specs_vf(0, False) + specs_vf(1, False) + specs_vf(2, True) + specs_vf(3, True),
    'Vrai ou faux : 3n = 3 + n (faux) ; n × n = 2n (faux) ; n + n + n = 3n (vrai) ; 5 × n s’écrit 5n'
    ' (vrai)', intent='course', delay=20))

M_A1_PAR = 'Tu as oublié les parenthèses : c\'est tout le successeur $n + 1$ qui est multiplié par $3$.'
M_A1_ADD = 'Tu as ajouté $3$ : le triple, c\'est multiplier par $3$.'
M_A1_N3 = 'Tu as ajouté $3$ à $n$ : le triple, c\'est multiplier par $3$, et le successeur, c\'est ajouter $1$.'
M_A1_DPAR = 'Tu as mis des parenthèses en trop : on double $n$, puis on ajoute $5$ au résultat.'
M_A1_DADD = 'Tu as ajouté $2$ : le double, c\'est multiplier par $2$.'
M_A1_D7 = 'Tu as ajouté $2$ et $5$ : $2n + 5$ ne se regroupe pas en $7n$, car $5$ ne multiplie pas $n$.'
M_A1_C1 = 'Tu as élevé seulement $n$ au carré : c\'est tout le successeur $n + 1$ qui est au carré.'
M_A1_C2 = 'Tu as élevé seulement $1$ au carré : c\'est tout le successeur $n + 1$ qui est au carré.'
M_A1_C3 = 'Tu as doublé : le carré, c\'est multiplier le nombre par lui-même, pas par $2$.'
ajouter('03-A1-ecrire-une-formule-en-deux-temps', modele(
    'Écrire une formule en deux temps', '5-034', N_CL,
    [saisie('A1-v0', 'n', r'Le triple du successeur de $n$ s\'écrit $?$.', '3(n+1)',
            [E('3n+1', M_A1_PAR, 'parenthèses oubliées'), E('3+n+1', M_A1_ADD, 'triple ajouté'),
             E('n+3', M_A1_N3, 'n + 3')],
            [r'Le successeur de $n$ est $n + 1$.',
             r'Son triple est $3 \times (n + 1)$, qui s\'écrit'
             r' $\textcolor{{{color:primary}}}{3(n + 1)}$.'],
            r'Écris d\'abord le successeur de $n$.'),
     saisie('A1-v1', 'n', r'Le double de $n$, augmenté de $5$, s\'écrit $?$.', '2n+5',
            [E('2(n+5)', M_A1_DPAR, 'parenthèses en trop'), E('2+n+5', M_A1_DADD, 'double ajouté'),
             E('7n', M_A1_D7, '7n')],
            [r'Le double de $n$ est $2n$.',
             r'On l\'augmente de $5$ : $\textcolor{{{color:primary}}}{2n + 5}$.'],
            r'Écris d\'abord le double de $n$.'),
     saisie('A1-v2', 'n', r'Le carré du successeur de $n$ s\'écrit $?$.', '(n+1)^2',
            [E('n^2+1', M_A1_C1, 'n² + 1'), E('n+1^2', M_A1_C2, 'n + 1²'),
             E('2(n+1)', M_A1_C3, 'double')],
            [r'Le successeur de $n$ est $n + 1$.',
             r'Son carré est $(n + 1) \times (n + 1)$, qui s\'écrit'
             r' $\textcolor{{{color:primary}}}{(n + 1)^2}$ : les parenthèses sont indispensables.'],
            r'Écris d\'abord le successeur de $n$.')],
    [], 'Écrire une formule en deux temps : le triple du successeur 3(n + 1), le double augmenté de 5'
    ' 2n + 5, le carré du successeur (n + 1)² ; erreurs prévues : parenthèses oubliées ou en trop,'
    ' triple ou double ajouté, n² + 1', delay=30, options=FORME_LIBRE))

M_P1_SOM = 'Tu as ajouté les frais de port au prix d\'un cahier : seul le prix des cahiers est multiplié par $n$.'
M_P1_ADD = 'Tu as ajouté $n$ : $n$ cahiers à ${{a}}$ € coûtent ${{a}} \\times n$ €.'
M_P1_PORT = 'Tu as oublié les frais de port : il faut ajouter ${{b}}$ € au prix des cahiers.'
M_P1_MUL = 'Tu as multiplié : dans ${{k}}$ ans, Léa aura ${{k}}$ ans de plus.'
M_P1_SOUS = 'Tu as soustrait : dans ${{k}}$ ans, Léa sera plus âgée.'
M_P1_K = 'Tu as écrit seulement le nombre d\'années : il faut l\'ajouter à l\'âge de Léa, $n$.'
M_P1_DEMI = 'Tu as ajouté une largeur et une longueur : c\'est le demi-périmètre. Le rectangle a deux largeurs et deux longueurs.'
M_P1_4XA = 'Tu as compté ${{a}}$ une seule fois : les deux longueurs mesurent chacune $x + {{a}}$.'
M_P1_AIRE = 'Tu as calculé l\'aire : le périmètre est la somme des longueurs des quatre côtés.'
ajouter('04-P1-probleme-ecrire-une-formule', modele(
    'Problème : écrire une formule en situation', '5-034', N_CL,
    [saisie('P1-v0', 'n', r'Un cahier coûte ${{a}}$ €. On commande $n$ cahiers, et les frais de port'
            r' coûtent ${{b}}$ €.\n\nLe prix total, en €, est $?$.', '{{a}}n+{{b}}',
            [E('({{a}}+{{b}})n', M_P1_SOM, '(a + b)n'), E('{{a}}+n+{{b}}', M_P1_ADD, 'a + n + b'),
             E('{{a}}n', M_P1_PORT, 'port oublié')],
            [r'$n$ cahiers à ${{a}}$ € coûtent ${{a}} \times n = {{a}}n$ €.',
             r'On ajoute les frais de port : le prix total est'
             r' $\textcolor{{{color:primary}}}{ {{a}}n + {{b}} }$ €.'],
            r'Combien coûtent $n$ cahiers, sans les frais de port ?',
            [('a', '2..9'), ('b', '3..9')], ['a!=b']),
     saisie('P1-v1', 'n', r'Léa a $n$ ans aujourd\'hui.\n\nDans ${{k}}$ ans, elle aura $?$ ans.',
            'n+{{k}}',
            [E('{{k}}n', M_P1_MUL, 'k n'), E('n-{{k}}', M_P1_SOUS, 'n − k'),
             E('{{k}}', M_P1_K, 'k seul')],
            [r'Chaque année, Léa prend un an.',
             r'Dans ${{k}}$ ans, elle aura $\textcolor{{{color:primary}}}{n + {{k}}}$ ans.'],
            r'Si Léa avait $10$ ans aujourd\'hui, quel âge aurait-elle dans ${{k}}$ ans ?',
            [('k', '2..9')]),
     saisie('P1-v2', 'x', r'Un rectangle a pour largeur $x$ et pour longueur $x + {{a}}$.\n\nSon'
            r' périmètre est $?$.', '4x+{{eval:2*a}}',
            [E('2x+{{a}}', M_P1_DEMI, 'demi-périmètre'), E('4x+{{a}}', M_P1_4XA, '4x + a'),
             E('x(x+{{a}})', M_P1_AIRE, 'aire')],
            [r'Le périmètre est la somme des quatre côtés :'
             r' $x + (x + {{a}}) + x + (x + {{a}})$.',
             r'Il y a quatre fois $x$ et deux fois ${{a}}$ : le périmètre est'
             r' $\textcolor{{{color:primary}}}{4x + {{eval:2*a}}}$.'],
            r'Écris la somme des longueurs des quatre côtés.',
            [('a', '2..9')])],
    [], 'Écrire une formule en situation : n cahiers à a € et b € de port (a n + b), l’âge de Léa dans'
    ' k ans (n + k), périmètre d’un rectangle de largeur x et de longueur x + a (4x + 2a) ; erreurs'
    ' prévues : (a + b)n, a + n + b, port oublié, k n, n − k, demi-périmètre, aire', delay=45,
    options=FORME_LIBRE))

FIG_ALLUMETTES = '''```figure
fenetre: -0.5 ; 9.5 ; -1.5 ; 1.5
taille: grande
description: Trois étapes d'un motif d'allumettes : une rangée de 1, 2 puis 3 carrés accolés, qui comptent 4, 7 puis 10 allumettes.
---
Q1 = point(0, 0, visible=faux)
Q2 = point(0, 1, visible=faux)
Q3 = point(1, 0, visible=faux)
Q4 = point(1, 1, visible=faux)
segment(Q1, Q3, couleur="marron", epaisseur=3)
segment(Q2, Q4, couleur="marron", epaisseur=3)
segment(Q1, Q2, couleur="marron", epaisseur=3)
segment(Q3, Q4, couleur="marron", epaisseur=3)
texte(0.5, -0.9, "Étape 1")
Q5 = point(2.5, 0, visible=faux)
Q6 = point(2.5, 1, visible=faux)
Q7 = point(3.5, 0, visible=faux)
Q8 = point(3.5, 1, visible=faux)
Q9 = point(4.5, 0, visible=faux)
Q10 = point(4.5, 1, visible=faux)
segment(Q5, Q7, couleur="marron", epaisseur=3)
segment(Q6, Q8, couleur="marron", epaisseur=3)
segment(Q7, Q9, couleur="marron", epaisseur=3)
segment(Q8, Q10, couleur="marron", epaisseur=3)
segment(Q5, Q6, couleur="marron", epaisseur=3)
segment(Q7, Q8, couleur="marron", epaisseur=3)
segment(Q9, Q10, couleur="marron", epaisseur=3)
texte(3.5, -0.9, "Étape 2")
Q11 = point(6.0, 0, visible=faux)
Q12 = point(6.0, 1, visible=faux)
Q13 = point(7.0, 0, visible=faux)
Q14 = point(7.0, 1, visible=faux)
Q15 = point(8.0, 0, visible=faux)
Q16 = point(8.0, 1, visible=faux)
Q17 = point(9.0, 0, visible=faux)
Q18 = point(9.0, 1, visible=faux)
segment(Q11, Q13, couleur="marron", epaisseur=3)
segment(Q12, Q14, couleur="marron", epaisseur=3)
segment(Q13, Q15, couleur="marron", epaisseur=3)
segment(Q14, Q16, couleur="marron", epaisseur=3)
segment(Q15, Q17, couleur="marron", epaisseur=3)
segment(Q16, Q18, couleur="marron", epaisseur=3)
segment(Q11, Q12, couleur="marron", epaisseur=3)
segment(Q13, Q14, couleur="marron", epaisseur=3)
segment(Q15, Q16, couleur="marron", epaisseur=3)
segment(Q17, Q18, couleur="marron", epaisseur=3)
texte(7.5, -0.9, "Étape 3")
```'''


def _croix():
    """Croix de jetons du modèle 39bafe0e : un jeton au centre, quatre branches de s jetons."""
    lignes = ['```figure', 'fenetre: -0.7 ; 15.7 ; -1.6 ; 6.7', 'taille: grande',
              'description: Trois étapes d\'un motif de jetons en croix : un jeton au centre et quatre'
              ' branches de 1, 2 puis 3 jetons, soit 5, 9 puis 13 jetons.', '---']
    centres = {1: 1, 2: 5.5, 3: 12}
    for s, cx in centres.items():
        pts = [(cx, 3)]
        for d in range(1, s + 1):
            pts += [(cx - d, 3), (cx + d, 3), (cx, 3 - d), (cx, 3 + d)]
        for k, (x, y) in enumerate(pts):
            xs = str(x) if x != int(x) else str(int(x))
            lignes.append(f'J{s}k{k} = point({xs}, {y}, visible=faux)')
            lignes.append(f'cercle(J{s}k{k}, rayon=0.3, couleur="bleu", remplissage="bleu", opacite_fond=1)')
        cxs = str(cx) if cx != int(cx) else str(int(cx))
        lignes.append(f'texte({cxs}, -1, "Étape {s}")')
    lignes.append('```')
    return '\n'.join(lignes)


FIG_CROIX = _croix()

M_P2_4N = ('Tu as compté quatre allumettes par carré : les carrés accolés partagent un côté, chaque'
           ' nouveau carré n\'en ajoute que trois.')
M_P2_3N = ('Tu as oublié une allumette : le premier carré en compte quatre, puis chaque carré en'
           ' ajoute trois.')
M_P2_N3 = ('Tu as ajouté $3$ une seule fois : à chaque étape, on ajoute $3$ allumettes, donc il y en a'
           ' $3$ fois plus que le numéro de l\'étape, plus une.')
M_P2_5N = ('Tu as compté cinq jetons par étape : le jeton du centre n\'est compté qu\'une fois, chaque'
           ' étape n\'ajoute que quatre jetons.')
M_P2_4NJ = ('Tu as oublié le jeton du centre : les quatre branches comptent $n$ jetons chacune, et il'
            ' reste le centre.')
M_P2_N4 = ('Tu as ajouté $4$ une seule fois : chacune des quatre branches compte $n$ jetons, donc'
           ' $4$ fois $n$, plus le centre.')
ajouter('05-P2-probleme-formule-d-un-motif', modele(
    'Problème : la formule d’un motif', '5-034', N_CL,
    [saisie('P2-v0', 'n', 'Voici les trois premières étapes d\'un motif d\'allumettes.\n\n'
            + FIG_ALLUMETTES + '\n\nÀ l\'étape $n$, il faut $?$ allumettes.', '3n+1',
            [E('4n', M_P2_4N, '4n'), E('3n', M_P2_3N, '3n'), E('n+3', M_P2_N3, 'n + 3')],
            [r'L\'étape $1$ compte $4$ allumettes, puis chaque étape en ajoute $3$ : $4$, $7$, $10$…',
             r'À l\'étape $n$, il y a $n$ carrés : une allumette à gauche, puis $3$ allumettes par carré.',
             r'Il faut $\textcolor{{{color:primary}}}{3n + 1}$ allumettes. Vérification : pour $n = 3$,'
             r' $3 \times 3 + 1 = 10$.'],
            r'Combien d\'allumettes chaque nouveau carré ajoute-t-il ?'),
     saisie('P2-v1', 'n', 'Voici les trois premières étapes d\'un motif de jetons.\n\n' + FIG_CROIX
            + '\n\nÀ l\'étape $n$, il faut $?$ jetons.', '4n+1',
            [E('5n', M_P2_5N, '5n'), E('4n', M_P2_4NJ, '4n'), E('n+4', M_P2_N4, 'n + 4')],
            [r'À l\'étape $n$, la croix a un jeton au centre et quatre branches de $n$ jetons.',
             r'Il faut $4 \times n + 1$, soit $\textcolor{{{color:primary}}}{4n + 1}$ jetons.'
             r' Vérification : pour $n = 3$, $4 \times 3 + 1 = 13$.'],
            r'Combien de jetons compte chaque branche à l\'étape $n$ ?')],
    [], 'Écrire la formule d’un motif dessiné en trois étapes : carrés d’allumettes accolés (3n + 1),'
    ' croix de jetons (4n + 1) ; erreurs prévues : 4n, 3n, n + 3, 5n, 4n, n + 4', delay=60,
    options=FORME_LIBRE))


# =============================================================================================
# 2. Calculer une expression pour une valeur (5-035)
# =============================================================================================

VERSO_C3 = [
    r'On remplace la lettre par le nombre et on rétablit le signe $\times$ : pour $x = 4$,'
    r' $3x = 3 \times 4 = 12$ (et non $34$).',
    r'On respecte les priorités : pour $x = 4$, $2x^2 = 2 \times 4^2 = 2 \times 16 = 32$ (le carré'
    r' d\'abord).',
    r'Avec des parenthèses, on les calcule d\'abord : $(2x)^2 = (2 \times 4)^2 = 8^2 = 64$.']
ajouter('06-C3-carte-calculer-pour-une-valeur', modele(
    'Carte : calculer une expression pour une valeur', '5-035', N_SUB,
    [carte_v(r'Comment calcule-t-on une expression comme $3x$ ou $2x^2$ pour une valeur de $x$ ?',
             VERSO_C3, r'Que devient $3x$ quand on remplace $x$ par un nombre ?')],
    [], 'Carte de cours : remplacer la lettre par le nombre et rétablir le signe × (3x = 3 × 4 = 12,'
    ' pas 34) ; respecter les priorités (2x² = 2 × 4², (2x)² = 8²)', intent='course', carte=True))

ajouter('07-C4-vrai-faux-calculer-pour-une-valeur', modele(
    'Cours : vrai ou faux sur le calcul d’une expression pour une valeur', '5-035', N_SUB,
    [vrai_faux(r'Pour $x = {{a}}$, ${{k}}x = {{k}}{{a}}$.', False,
               [r'${{k}}x$ veut dire ${{k}} \times x$ : on rétablit le signe $\times$, on n\'écrit pas les'
                r' chiffres côte à côte.',
                r'Pour $x = {{a}}$ : ${{k}}x = {{k}} \times {{a}} = {{eval:k*a}}$.'],
               r'Quel signe est caché entre ${{k}}$ et $x$ ?',
               [('k', '2..9'), ('a', '2..9')]),
     vrai_faux(r'Pour $x = {{a}}$, $x^2 = {{eval:2*a}}$.', False,
               [r'$x^2 = x \times x$ : c\'est le carré de $x$, pas son double.',
                r'Pour $x = {{a}}$ : $x^2 = {{a}} \times {{a}} = {{eval:a*a}}$.'],
               r'Que veut dire l\'exposant $2$ ?',
               [('a', '3..9')]),
     vrai_faux(r'Pour $x = {{a}}$, $2x + 1 = {{eval:2*a+1}}$.', True,
               [r'On remplace $x$ par ${{a}}$ et on calcule d\'abord le produit :'
                r' $2 \times {{a}} + 1 = {{eval:2*a}} + 1 = {{eval:2*a+1}}$.'],
               r'Remplace $x$ par ${{a}}$, puis respecte les priorités.',
               [('a', '2..9')]),
     vrai_faux(r'Pour $x = {{a}}$, ${{k}}x^2 = {{eval:(k*a)^2}}$.', False,
               [r'Le carré passe avant la multiplication : ${{k}}x^2 = {{k}} \times x^2$.',
                r'Pour $x = {{a}}$ : ${{k}} \times {{a}}^2 = {{k}} \times {{eval:a*a}} = {{eval:k*a*a}}$.'
                r' ${{eval:(k*a)^2}}$ serait $({{k}} \times {{a}})^2$, qui vient de $({{k}}x)^2$.'],
               r'Dans ${{k}}x^2$, qu\'est-ce qui est au carré : $x$ ou ${{k}}x$ ?',
               [('k', '2..5'), ('a', '2..5')])],
    specs_vf(0, False, {'k': 3, 'a': 4}) + specs_vf(1, False, {'a': 5}) + specs_vf(2, True, {'a': 5})
    + specs_vf(3, False, {'k': 4, 'a': 3}),
    'Vrai ou faux, nombres tirés : k x = « k a » accolés (faux) ; x² = 2a (faux) ; 2x + 1 = 2a + 1 (vrai) ;'
    ' k x² = (k a)² (faux)', intent='course', delay=20))

ajouter('08-M1-methode-calculer-pour-une-valeur', modele(
    'Méthode : calculer une expression pour une valeur', '5-035', N_SUB,
    [choix(r'Pour calculer $5x$ pour $x = 3$, on écrit…',
           r'$5 \times 3$', [r'$53$', r'$5 + 3$', r'$5^3$'],
           [r'$5x$ veut dire $5 \times x$ : on remplace $x$ par $3$ et on rétablit le signe $\times$.',
            r'$53$ colle les chiffres sans le signe $\times$ ; $5 + 3$ ajoute au lieu de multiplier ;'
            r' $5^3$ est une puissance, $5 \times 5 \times 5$.'],
           r'Quel signe est caché entre $5$ et $x$ ?'),
     choix(r'Pour calculer $2x^2$ pour $x = 3$, on commence par calculer…',
           r'$3^2$', [r'$2 \times 3$', r'$23$', r'$6^2$'],
           [r'Le carré passe avant la multiplication : $2x^2 = 2 \times 3^2$, on calcule d\'abord'
            r' $3^2 = 9$, puis $2 \times 9 = 18$.',
            r'Commencer par $2 \times 3$ conduit à $6^2$, qui serait $(2x)^2$ ; $23$ colle les'
            r' chiffres sans le signe $\times$.'],
           r'Dans $2x^2$, qu\'est-ce qui est au carré ?'),
     choix(r'Pour calculer $4 + 3x$ pour $x = 5$, on commence par calculer…',
           r'$3 \times 5$', [r'$4 + 3$', r'$4 + 5$', r'$3 + 5$'],
           [r'La multiplication passe avant l\'addition : on calcule d\'abord $3x = 3 \times 5 = 15$,'
            r' puis $4 + 15 = 19$.',
            r'$4 + 3$ calcule de gauche à droite sans respecter les priorités ; $4 + 5$ oublie le'
            r' facteur $3$ ; $3 + 5$ ajoute au lieu de multiplier.'],
           r'Quelle opération passe avant l\'addition ?')],
    specs_choix(0, '5 × 3', ['53', '5 + 3', '5³'])
    + specs_choix(1, '3²', ['2 × 3', '23', '6²'])
    + specs_choix(2, '3 × 5', ['4 + 3', '4 + 5', '3 + 5']),
    'Choix sans calcul : 5x pour x = 3 s’écrit 5 × 3 ; dans 2x² on calcule d’abord 3² ; dans 4 + 3x on'
    ' calcule d’abord 3 × 5 ; pièges : 53, 5 + 3, 5³, 2 × 3, 6², 4 + 3', intent='method', delay=20))

M_P3_TAXI_TOUT = 'Tu as ajouté $2$ et $4$ avant de multiplier : la multiplication $2 \\times {{d}}$ passe avant l\'addition.'
M_P3_TAXI_ADD = 'Tu as ajouté ${{d}}$ : $2x$ veut dire $2 \\times x$, il faut multiplier.'
M_P3_TAXI_PAR = 'Tu as multiplié $2$ par ${{d}} + 4$ : seul $x$ est multiplié par $2$, puis on ajoute $4$.'
M_P3_AIRE_2 = 'Tu as doublé le côté : $c^2 = c \\times c$, le côté multiplié par lui-même.'
M_P3_AIRE_4 = 'Tu as calculé le périmètre : l\'aire est $c^2 = c \\times c$.'
M_P3_AIRE_PLUS = 'Tu as ajouté $2$ : $c^2 = c \\times c$, le côté multiplié par lui-même.'
M_P3_ALL_PAR = 'Tu as multiplié $3$ par ${{s}} + 1$ : seul $n$ est multiplié par $3$, puis on ajoute $1$.'
M_P3_ALL_4 = 'Tu as multiplié par $4$ : la formule est $3n + 1$, on multiplie par $3$ puis on ajoute $1$.'
M_P3_ALL_3 = 'Tu as oublié d\'ajouter $1$ : la formule est $3n + 1$.'
ajouter('09-P3-probleme-utiliser-une-formule', modele(
    'Problème : utiliser une formule', '5-035', N_SUB,
    [saisie('P3-v0', None, r'Le prix d\'une course de taxi, en €, est donné par la formule $2x + 4$, où'
            r' $x$ est le nombre de kilomètres parcourus.\n\nUne course de ${{d}}~\text{km}$ coûte $?$ €.',
            '{{eval:2*d+4}}',
            [E('{{eval:6*d}}', M_P3_TAXI_TOUT, '(2 + 4) × x'), E('{{eval:d+6}}', M_P3_TAXI_ADD, '2 + x + 4'),
             E('{{eval:2*(d+4)}}', M_P3_TAXI_PAR, '2 × (x + 4)')],
            [r'On remplace $x$ par ${{d}}$ : $2 \times {{d}} + 4$.',
             r'La multiplication d\'abord : ${{eval:2*d}} + 4 ='
             r' \textcolor{{{color:primary}}}{ {{eval:2*d+4}} }$ €.'],
            r'Remplace $x$ par ${{d}}$, puis respecte les priorités.', [('d', '3..30')]),
     saisie('P3-v1', None, r'L\'aire d\'un carré de côté $c$ est donnée par la formule $c^2$.\n\nUn carré'
            r' de ${{s}}~\text{cm}$ de côté a une aire de $?~\text{cm}^2$.', '{{eval:s^2}}',
            [E('{{eval:2*s}}', M_P3_AIRE_2, '2 × c'), E('{{eval:4*s}}', M_P3_AIRE_4, '4 × c'),
             E('{{eval:s+2}}', M_P3_AIRE_PLUS, 'c + 2')],
            [r'On remplace $c$ par ${{s}}$ : $c^2 = {{s}}^2 = {{s}} \times {{s}}$.',
             r'L\'aire est $\textcolor{{{color:primary}}}{ {{eval:s^2}} }~\text{cm}^2$.'],
            r'Que veut dire $c^2$ ?', [('s', '5..12')]),
     saisie('P3-v2', None, r'Pour construire l\'étape $n$ d\'un motif, il faut $3n + 1$ allumettes.'
            r'\n\nÀ l\'étape ${{s}}$, il faut $?$ allumettes.', '{{eval:3*s+1}}',
            [E('{{eval:3*(s+1)}}', M_P3_ALL_PAR, '3 × (n + 1)'), E('{{eval:4*s}}', M_P3_ALL_4, '4 × n'),
             E('{{eval:3*s}}', M_P3_ALL_3, '3 × n')],
            [r'On remplace $n$ par ${{s}}$ : $3 \times {{s}} + 1$.',
             r'La multiplication d\'abord : ${{eval:3*s}} + 1 ='
             r' \textcolor{{{color:primary}}}{ {{eval:3*s+1}} }$ allumettes.'],
            r'Remplace $n$ par ${{s}}$, puis respecte les priorités.', [('s', '20..50')])],
    [], 'Utiliser une formule : prix d’un taxi 2x + 4 (x de 3 à 30 km), aire d’un carré c² (c de 5 à'
    ' 12 cm), allumettes 3n + 1 (n de 20 à 50) ; erreurs prévues : (2 + 4) × x, 2 + x + 4, 2 × (x + 4),'
    ' 2c, 4c, c + 2, 3(n + 1), 4n, 3n', delay=45))


# =============================================================================================
# 3. Tester une égalité (5-036)
# =============================================================================================

VERSO_C5 = [
    r'Une égalité qui contient une lettre peut être vraie pour une valeur et fausse pour une autre.',
    r'Pour la tester, on calcule **chaque membre séparément** avec la valeur, puis on compare.',
    r'$3x + 2 = 5x - 4$ est vraie pour $x = 3$ : $3 \times 3 + 2 = 11$ et $5 \times 3 - 4 = 11$.',
    r'Elle est fausse pour $x = 1$ : $3 \times 1 + 2 = 5$ et $5 \times 1 - 4 = 1$, or $5 \neq 1$.']
ajouter('10-C5-carte-tester-une-egalite', modele(
    'Carte : tester une égalité', '5-036', N_SUB,
    [carte_v(r'Comment teste-t-on si une égalité comme $3x + 2 = 5x - 4$ est vraie pour une valeur de'
             r' $x$ ?', VERSO_C5, r'Que calcule-t-on de chaque côté du signe $=$ ?')],
    [], 'Carte de cours : une égalité avec une lettre peut être vraie pour une valeur, fausse pour une'
    ' autre ; on calcule chaque membre puis on compare (3x + 2 = 5x − 4 : vraie pour x = 3, fausse pour'
    ' x = 1)', intent='course', carte=True))

ajouter('11-C6-vrai-faux-tester-une-egalite', modele(
    'Cours : vrai ou faux sur le test d’une égalité', '5-036', N_SUB,
    [vrai_faux(r'Si une égalité est vraie pour $x = 2$, elle est vraie pour tout nombre $x$.', False,
               [r'Une égalité peut être vraie pour une valeur et fausse pour une autre.',
                r'Exemple : $x + x = x \times x$ est vraie pour $x = 2$ ($4 = 4$), mais fausse pour'
                r' $x = 3$ ($6 \neq 9$).'],
               r'Essaie $x + x = x \times x$ avec $x = 2$, puis avec $x = 3$.'),
     vrai_faux(r'L\'égalité ${{k}}x + {{b}} = {{eval:k*a+b}}$ est vraie pour $x = {{a}}$.', True,
               [r'Membre de gauche : ${{k}} \times {{a}} + {{b}} = {{eval:k*a}} + {{b}} = {{eval:k*a+b}}$.',
                r'Membre de droite : ${{eval:k*a+b}}$. Les deux membres sont égaux : l\'égalité est vraie'
                r' pour $x = {{a}}$.'],
               r'Remplace $x$ par ${{a}}$ dans le membre de gauche.',
               [('k', '2..6'), ('a', '2..9'), ('b', '1..9')]),
     vrai_faux(r'Pour tester une égalité, on calcule seulement le membre de gauche.', False,
               [r'On calcule **les deux membres** avec la même valeur, puis on les compare.',
                r'Si les deux résultats sont égaux, l\'égalité est vraie pour cette valeur ; sinon, elle est'
                r' fausse.'],
               r'Que faut-il comparer pour savoir si une égalité est vraie ?')],
    specs_vf(0, False) + specs_vf(1, True, {'k': 2, 'a': 4, 'b': 3}) + specs_vf(2, False),
    'Vrai ou faux : vraie pour x = 2 donc pour tout x (faux) ; k x + b = k a + b vraie pour x = a (vrai,'
    ' nombres tirés) ; on calcule seulement le membre de gauche (faux)', intent='course', delay=20))

ajouter('12-M2-methode-tester-une-egalite', modele(
    'Méthode : tester une égalité', '5-036', N_SUB,
    [choix(r'Pour savoir si l\'égalité $3x + 2 = 5x - 4$ est vraie pour $x = 3$, on…',
           r'calcule chaque membre avec $x = 3$, puis on compare les deux résultats',
           [r'cherche la valeur de $x$ qui rend l\'égalité vraie',
            r'calcule seulement le membre de gauche avec $x = 3$',
            r'remplace $x$ par $3$ seulement dans le membre de gauche, puis on compare'],
           [r'On remplace $x$ par $3$ des deux côtés : $3 \times 3 + 2 = 11$ et $5 \times 3 - 4 = 11$.'
            r' Les deux membres sont égaux : l\'égalité est vraie pour $x = 3$.',
            r'Chercher la valeur de $x$ n\'est pas demandé ; un seul membre ne suffit pas ; et $x$ doit'
            r' être remplacé partout par la même valeur.'],
           r'Que doit-on comparer pour savoir si une égalité est vraie ?'),
     choix(r'L\'égalité $3x + 2 = 5x - 4$ est vraie pour $x = 3$. Pour savoir si elle est vraie pour'
           r' tout nombre $x$, on…',
           r'la teste avec d\'autres valeurs de $x$',
           [r'conclut qu\'elle est vraie pour tout nombre $x$, puisqu\'elle l\'est pour $x = 3$',
            r'conclut qu\'elle n\'est jamais vraie',
            r'refait le calcul avec $x = 3$'],
           [r'Une égalité vraie pour une valeur n\'est pas forcément vraie pour toutes : on ne sait pas'
            r' encore, il faut tester d\'autres valeurs.',
            r'Avec $x = 1$ : $3 \times 1 + 2 = 5$ et $5 \times 1 - 4 = 1$, or $5 \neq 1$. Elle n\'est donc'
            r' pas vraie pour tout $x$ ; elle n\'est pas « jamais vraie » non plus, puisqu\'elle l\'est pour'
            r' $x = 3$ ; refaire le même calcul n\'apprend rien de neuf.'],
           r'Une seule valeur suffit-elle à savoir ce qui se passe pour toutes les autres ?')],
    specs_choix(0, 'Chaque membre', ['résoudre', 'membre de gauche seul', 'x remplacé à gauche seul'])
    + specs_choix(1, 'Tester d\'autres valeurs', ['toujours vraie', 'jamais vraie', 'refaire x = 3']),
    'Choix sans calcul : pour tester 3x + 2 = 5x − 4 pour x = 3, calculer chaque membre et comparer ;'
    ' vraie pour x = 3 ne dit pas vraie pour tout x, il faut tester d’autres valeurs', intent='method',
    delay=20))


# =============================================================================================
# Specs des saisies (variables fixes) ; autres écritures justes, acceptées sous toute forme
# =============================================================================================

SPECS_SAISIES = {
    # `3\\times(n+1)` : « forme non optimale » (signe × superflu, règle du cours), pas une spec juste
    '03-A1': [('A1-v0', 0, {}, ['3n+3']), ('A1-v1', 1, {}, ['5+2n']), ('A1-v2', 2, {}, [])],
    '04-P1': [('P1-v0', 0, {'a': 3, 'b': 5}, ['5+3n']), ('P1-v1', 1, {'k': 4}, ['4+n']),
              ('P1-v2', 2, {'a': 3}, ['2(2x+3)'])],
    '05-P2': [('P2-v0', 0, {}, ['1+3n']), ('P2-v1', 1, {}, ['1+4n'])],
    '09-P3': [('P3-v0', 0, {'d': 12}, []), ('P3-v1', 1, {'s': 7}, []), ('P3-v2', 2, {'s': 25}, [])],
}


# =============================================================================================
# Contrôles par script
# =============================================================================================

def enumerer(domaines, conditions):
    def rec(i, env):
        if i == len(domaines):
            if all(_valeur(resoudre(c, env), env) for c in conditions):
                yield dict(env)
            return
        nom, expr = domaines[i]
        texte = resoudre(expr, env)
        if '..' in texte:
            lo, hi = texte.split('..')
            valeurs = range(int(lo), int(hi) + 1)
        elif '|' in texte:
            valeurs = [Fraction(v) for v in texte.split('|')]
        else:
            valeurs = [Fraction(texte)]
        for v in valeurs:
            env[nom] = v
            yield from rec(i + 1, env)
        del env[nom]
    return rec(0, {})


def lire(texte, lettre):
    if lettre is None:
        return Fraction(texte.replace(',', '.').replace(' ', ''))
    return polynome(texte, lettre)


def controles():
    total = 0
    for nom, (lettre, domaines, conditions, juste, erreurs) in SAISIES.items():
        n = 0
        for env in enumerer(domaines, conditions):
            j = lire(resoudre(juste, env), lettre)
            errs = [lire(resoudre(_ecrire_erreur(e)['answer'], env), lettre) for e in erreurs]
            assert all(x != j for x in errs), (nom, env, j, errs)
            assert len(set(errs)) == len(errs), (nom, env, j, errs)
            if lettre is None:
                assert 0 < j < 10000 and all(0 < x < 10000 for x in errs), (nom, env, j, errs)
            n += 1
        assert n, nom
        total += n
        print(f'  {nom} : {n} tirage(s)')
    print('tirages vérifiés (saisies) :', total)
    return total


def sans_barre(x):
    """`\\'` des chaînes brutes → apostrophe ; `\\n\\n` littéral → saut de paragraphe (pas `\\n` seul :
    il casserait `\\neq`)."""
    if isinstance(x, str):
        return x.replace("\\'", "'").replace('\\n\\n', '\n\n')
    if isinstance(x, list):
        return [sans_barre(y) for y in x]
    if isinstance(x, dict):
        return {k: sans_barre(v) for k, v in x.items()}
    return x


def ecrire(nom, m):
    m = sans_barre(m)
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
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
    controles()
    for nom, m in MODELES:
        cle = nom[:5]
        if cle in SPECS_SAISIES:
            m['testSpecs'] = [s for (n_, vi, var, autres) in SPECS_SAISIES[cle]
                              for s in specs_saisie(n_, vi, var, autres)]
        ecrire(nom, m)
    print(len(MODELES), 'modèles écrits dans', DOSSIER)
