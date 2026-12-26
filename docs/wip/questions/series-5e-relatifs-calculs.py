"""Écrit les 21 modèles neufs du chantier series-5e-relatifs-calculs (5e, « Calculer sous zéro :
additionner et soustraire des relatifs ») dans scripts/questions/5e-series-relatifs-calculs/.

Phase 0 validée par David le 2026-12-19 : docs/archive/wip/series-5e-relatifs-calculs-progress.md, section
« Lot des modèles : phase 0 », groupes A à F (C1 à C6, M1 à M8, A1 à A5, P1, P2).

Formes (comme le lot series-5e-relatifs) :
- Cours : cartes à retourner (C1, C3, C5 : `courseCard`, modèles à part, non évaluables) et vrai/faux
  (C2, C4, C6 : `melanger: non`, Vrai = 0, Faux = 1). Intention `course`.
- Méthodes : choix SIMPLE de la démarche (bonne proposition écrite en premier, index 0), ou étapes à
  ranger (M2, M5, M8 : ordre affiché relevé par scripts/questions/ranger-attendus.ts). Intention
  `method`.
- Applications (A1 à A5) et Problèmes (P1, P2) : cases à saisie, erreurs prévues. Pas d'intention.
Un coup de pouce par variation, qui ne donne jamais la réponse. Jamais `courseQuestion`.

Erreurs prévues : réponses et conditions écrites UNE fois, dans la syntaxe des modèles ; le contrôle
par script les évalue telles quelles (`valeur`, `condition`) sur TOUS les tirages : aucune erreur
égale à la bonne réponse, aucune égale à une autre de sa case. A2 v1 (cinq variables de 11 à 99) :
réponse, erreurs et conditions ne dépendent que de deux sommes (positifs, négatifs) ; le contrôle
parcourt toutes les paires de sommes atteignables, un tirage représentant par paire.
Messages sans nombre décimal (le juge les écrirait avec un point).

Rendu : le moteur réécrit `$a + -b$` en `$a + (-b)$` dans l'énoncé ; C6 v0 écrit `{-}` (gardé tel quel).

Écarts à la phase 0 (dits dans le rapport) :
- M3 : le piège « les deux plus grands » devient « les deux nombres les plus loin de zéro » (en v1, les
  deux plus grands sont les deux positifs, la bonne réponse) ; conditions pour qu'ils ne soient ni les
  deux opposés (v0) ni deux nombres de même signe (v1).
- M4 v1 ($a - b$, $b > a$) : « enlever les parenthèses » n'a pas de sens sans parenthèses ; piège
  « impossible, $b$ est plus grand que $a$ ».
- M8 : « ajouter les positifs » et « ajouter les négatifs » s'échangent sans faute ; étapes rangées
  « lire la somme ; regrouper positifs et négatifs ; calculer chaque groupe ; additionner les deux ».
- A4 : la forme exigée (une somme, sans calcul) est dite dans l'énoncé ; pas de `Complète.` en tête.

Rangement : 5-018, 5-019 → « Nombres et calculs > Relatifs : calculs > sommes » ; 5-020 → « … >
différences » ; 5-021, 5-022, 5-023 → « … > sommes algébriques » ; 5-024 → « Nombres et calculs >
Relatifs : calculs ».

Usage : python3 docs/wip/questions/series-5e-relatifs-calculs.py scripts/questions/5e-series-relatifs-calculs
"""
import itertools
import json
import os
import re
import sys
from fractions import Fraction

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_CALC = 'Nombres et calculs > Relatifs : calculs'
N_SOM = N_CALC + ' > sommes'
N_DIFF = N_CALC + ' > différences'
N_ALG = N_CALC + ' > sommes algébriques'
SOL = r'\textcolor{{{color:primary.0}}}'


# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-5e-relatifs)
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
           delay=30, instruction=None, shared=None, options=None):
    options = dict(options or {})
    if intent:
        options['intent'] = intent
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['5'], 'level': 1, 'delay': delay,
         'status': 'draft'}
    if instruction:
        m['exerciseInstruction'] = instruction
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
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [],
                   'correction': {'steps': steps}, 'hint': hint}, variables, conditions)


def saisie(enonce, juste, erreurs, steps, hint, variables=None, conditions=None):
    """Une case à saisie : `erreurs` = [E(réponse, message, label)]."""
    return tirage({'statement': enonce, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': juste, 'expectedErrors': erreurs}],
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


def fmt(x):
    """Nombre (Fraction) → texte de la réponse tapée : entier ou décimal avec une virgule."""
    x = Fraction(x)
    if x.denominator == 1:
        return str(x.numerator)
    d = x.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    assert d == 1, x
    n = 0
    while (x * 10 ** n).denominator != 1:
        n += 1
    return f'{float(x):.{n}f}'.replace('.', ',')


# ---------------------------------------------------------------------------------------------
# Évaluer réponses, erreurs et conditions TELLES QU'ÉCRITES dans le modèle
# ---------------------------------------------------------------------------------------------

def _mod(a, b):
    return a % b


GLOBALS = {'mod': _mod, 'abs': abs, 'min': min, 'max': max, '__builtins__': {}}
_CACHE = {}


def _code(texte):
    if texte not in _CACHE:
        s = re.sub(r'\{\{eval:([^{}]*?)(;d)?\}\}', r'(\1)', texte)
        s = re.sub(r'\{\{(\w+)\}\}', r'(\1)', s).replace('^', '**')
        _CACHE[texte] = compile(s, texte, 'eval')
    return _CACHE[texte]


def valeur(texte, env):
    return Fraction(eval(_code(texte), GLOBALS, env))


def condition(texte, env):
    return bool(eval(_code(texte), GLOBALS, env))


def _plage(expr, env):
    if expr.startswith('eval:'):
        e = expr[5:]
        e = e[:-2] if e.endswith(';d') else e
        return [valeur(e, env)]
    if '..' in expr:
        lo, hi = expr.split('..')
        return range(int(valeur(lo, env)), int(valeur(hi, env)) + 1)
    return [valeur(expr, env)]


def tirages(variation):
    """Tous les tirages d'une variation (variables entières dans l'ordre, puis conditions)."""
    variables = [(d['name'], d['expression']) for d in variation.get('variables', [])]
    conditions = variation.get('conditions', [])

    def suite(k, env):
        if k == len(variables):
            if all(condition(c, env) for c in conditions):
                yield dict(env)
            return
        nom, expr = variables[k]
        for v in _plage(expr, env):
            env[nom] = Fraction(v)
            yield from suite(k + 1, env)
        env.pop(nom, None)
    yield from suite(0, {})


def env_spec(variation, base):
    """Variables d'une spec : les tirées données, les dérivées recalculées."""
    env = {}
    for d in variation.get('variables', []):
        n, expr = d['name'], d['expression']
        env[n] = Fraction(base[n]) if n in base else Fraction(_plage(expr, env)[0])
    for c in variation.get('conditions', []):
        assert condition(c, env), (c, base)
    return env


def texte_reponse(texte, env):
    """Réponse tapée par l'élève : valeur si la réponse est calculée, sinon l'écriture substituée."""
    if '{{eval' in texte:
        return fmt(valeur(texte, env))
    return re.sub(r'\{\{(\w+)\}\}', lambda m: fmt(env[m.group(1)]), texte)


def resoudre(texte, env):
    def ev(m):
        return fmt(valeur('{{eval:' + m.group(1) + '}}', env)).replace(',', '.')
    texte = re.sub(r'\{\{eval:([^}]*)\}\}', ev, texte)
    return re.sub(r'\{\{(\w+)\}\}', lambda m: fmt(env[m.group(1)]), texte)


def specs_saisie(vi, variation, base):
    """Spec juste + une spec `incorrect` par erreur prévue, calculées depuis le modèle même."""
    env = env_spec(variation, base)
    blank = variation['blanks'][0]
    juste = texte_reponse(blank['expectedAnswer'], env)
    out = [spec('Réponse juste : ' + juste, vi, juste, 'correct', base)]
    for err in blank['expectedErrors']:
        message = resoudre(err['message'], env)
        out.append(spec('Erreur prévue : ' + err['label'], vi, texte_reponse(err['answer'], env),
                        'incorrect', base, message))
    return out


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


def dec(nom, entier, div=10):
    """Variable décimale affichée : `nom` = `entier` / div."""
    return (nom, f'eval:{entier}/{div};d')


# =============================================================================================
# A. Additionner deux relatifs (5-018, « sommes »)
# =============================================================================================

VERSO_C1 = [
    r'Deux nombres de **même signe** : on **ajoute** leurs distances à zéro et on garde ce signe.'
    r' $(-3) + (-5) = -8$.',
    r'Deux nombres de **signes contraires** : on **soustrait** leurs distances à zéro (la plus petite de'
    r' la plus grande) et on prend le signe de celui qui a la **plus grande distance à zéro**.'
    r' $(-7{,}5) + 3{,}2 = -4{,}3$.',
    r'Deux nombres **opposés** ont pour somme $0$ : $(-6) + 6 = 0$.']
ajouter('01-C1-cours-carte-additionner-deux-relatifs', modele(
    'Cours : additionner deux nombres relatifs', '5-018', N_SOM,
    [carte_v(r'Comment additionne-t-on deux nombres relatifs ?', VERSO_C1,
             r'Regarde d\'abord les signes des deux nombres : sont-ils les mêmes ?')],
    [], 'Carte de cours : même signe, on ajoute les distances à zéro ; signes contraires, on les'
    ' soustrait et on prend le signe de la plus grande ; somme de deux opposés', intent='course',
    carte=True))

ajouter('02-C2-vrai-faux-somme-deux-relatifs', modele(
    'Cours : vrai ou faux sur la somme de deux relatifs', '5-018', N_SOM,
    [vrai_faux(r'La somme de deux nombres négatifs est négative.', True,
               [r'Deux nombres de même signe : on ajoute leurs distances à zéro et on garde ce signe.',
                r'Par exemple $(-{{a}}) + (-{{b}}) = -{{eval:a+b}}$.'],
               r'Quel signe garde-t-on quand les deux nombres ont le même signe ?',
               [('a', '2..9'), ('b', '2..9')]),
     vrai_faux(r'La somme d\'un nombre positif et d\'un nombre négatif est toujours négative.', False,
               [r'La somme a le signe du nombre qui a la plus grande distance à zéro.',
                r'Par exemple $(-{{a}}) + {{b}} = {{eval:b-a}}$, qui est positif.'],
               r'Le signe de la somme dépend-il des distances à zéro ?',
               [('a', '2..8'), ('b', '{{eval:a+1}}..9')]),
     vrai_faux(r'La somme $(-{{a}}) + {{b}}$ a le signe de celui des deux nombres qui a la plus grande'
               r' distance à zéro.', True,
               [r'$-{{a}}$ et ${{b}}$ sont de signes contraires : la somme prend le signe de celui qui'
                r' est le plus loin de zéro.',
                r'$(-{{a}}) + {{b}} = {{eval:b-a}}$.'],
               r'Les deux nombres ont-ils le même signe ?', [('a', '2..9'), ('b', '2..9')], ['a!=b']),
     vrai_faux(r'$(-{{a}}) + (-{{b}}) = {{a}} + {{b}}$', False,
               [r'Deux nombres négatifs ont une somme négative.',
                r'$(-{{a}}) + (-{{b}}) = -{{eval:a+b}}$, alors que ${{a}} + {{b}} = {{eval:a+b}}$.'],
               r'Quel est le signe de la somme de deux nombres négatifs ?',
               [('a', '2..9'), ('b', '2..9')])],
    specs_vf(0, True, {'a': 4, 'b': 7}) + specs_vf(1, False, {'a': 3, 'b': 8})
    + specs_vf(2, True, {'a': 6, 'b': 2}) + specs_vf(3, False, {'a': 5, 'b': 3}),
    'Vrai ou faux : somme de deux négatifs négative ; positif + négatif toujours négatif (faux) ;'
    ' (−a) + b a le signe du plus éloigné de zéro ; (−a) + (−b) = a + b (faux)', intent='course',
    delay=20))

_M1_VARS = [('A', '11..99'), dec('x', 'A'), ('B', '11..99'), dec('y', 'B')]
_M1_COND = ['mod(A,10)!=0', 'mod(B,10)!=0']
_M1_HINT = r'Les deux nombres ont-ils le même signe ? Lequel est le plus loin de zéro ?'
ajouter('03-M1-methode-additionner-deux-relatifs', modele(
    'Méthode : additionner deux relatifs, que fait-on ?', '5-018', N_SOM,
    [choix(r'Pour calculer $(-{{x}}) + {{y}}$, que fais-tu ?',
           r'Je soustrais les distances à zéro, ${{x}} - {{y}}$, et je mets le signe $-$.',
           [r'J\'ajoute les distances à zéro, ${{x}} + {{y}}$, et je mets le signe $-$.',
            r'Je soustrais les distances à zéro, ${{x}} - {{y}}$, et je mets le signe $+$.',
            r'J\'ajoute les distances à zéro, ${{x}} + {{y}}$, et je mets le signe $+$.'],
           [r'$-{{x}}$ et ${{y}}$ sont de signes contraires : on soustrait leurs distances à zéro.',
            r'$-{{x}}$ est le plus loin de zéro : la somme a son signe, $-$.'],
           _M1_HINT, _M1_VARS, _M1_COND + ['A>B']),
     choix(r'Pour calculer $(-{{x}}) + {{y}}$, que fais-tu ?',
           r'Je soustrais les distances à zéro, ${{y}} - {{x}}$, et je mets le signe $+$.',
           [r'J\'ajoute les distances à zéro, ${{x}} + {{y}}$, et je mets le signe $+$.',
            r'Je soustrais les distances à zéro, ${{y}} - {{x}}$, et je mets le signe $-$ du premier'
            r' nombre.',
            r'J\'ajoute les distances à zéro, ${{x}} + {{y}}$, et je mets le signe $-$.'],
           [r'$-{{x}}$ et ${{y}}$ sont de signes contraires : on soustrait leurs distances à zéro.',
            r'${{y}}$ est le plus loin de zéro : la somme a son signe, $+$. Le premier nombre ne décide'
            r' pas du signe.'],
           _M1_HINT, _M1_VARS, _M1_COND + ['B>A']),
     choix(r'Pour calculer $(-{{x}}) + (-{{y}})$, que fais-tu ?',
           r'J\'ajoute les distances à zéro, ${{x}} + {{y}}$, et je garde le signe $-$.',
           [r'Je soustrais les distances à zéro et je garde le signe $-$.',
            r'J\'ajoute les distances à zéro, ${{x}} + {{y}}$, et je mets le signe $+$.',
            r'Je soustrais les distances à zéro et je mets le signe $+$.'],
           [r'$-{{x}}$ et $-{{y}}$ ont le même signe : on ajoute leurs distances à zéro.',
            r'Ils sont tous les deux négatifs : la somme garde le signe $-$.'],
           r'Les deux nombres ont-ils le même signe ?', _M1_VARS, _M1_COND + ['A!=B'])],
    specs_choix(0, 'soustraire, signe −', ['ajouter, signe −', 'soustraire, signe +', 'ajouter, signe +'],
                {'A': 74, 'B': 23})
    + specs_choix(1, 'soustraire, signe +', ['ajouter, signe +', 'signe du premier', 'ajouter, signe −'],
                  {'A': 26, 'B': 81})
    + specs_choix(2, 'ajouter, signe −', ['soustraire, signe −', 'ajouter, signe +', 'soustraire, signe +'],
                  {'A': 37, 'B': 45}),
    'Choix : la démarche pour (−x) + y (négatif plus loin de 0, positif plus loin) et (−x) + (−y),'
    ' décimaux ; pièges : l\'autre opération sur les distances, le mauvais signe, le signe du premier'
    ' nombre', intent='method', delay=30))

_m2 = modele(
    'Méthode : les étapes pour additionner deux relatifs', '5-018', N_SOM,
    [ranger(r'Pour calculer $(-{{x}}) + {{y}}$, range les étapes dans l\'ordre.',
            [r'Comparer les distances à zéro, ${{x}}$ et ${{y}}$.',
             r'Soustraire la plus petite distance à zéro de la plus grande.',
             r'Écrire le résultat : cette différence, avec le signe du nombre le plus loin de zéro.'],
            [r'$-{{x}}$ et ${{y}}$ sont de signes contraires : on compare d\'abord leurs distances à zéro.',
             r'On soustrait la plus petite de la plus grande, puis on écrit le résultat avec le signe du'
             r' nombre le plus loin de zéro.',
             r'$$(-{{x}}) + {{y}} = ' + SOL + r'{ {{eval:(B-A)/10;d}} }$$'],
            r'Les deux nombres sont de signes contraires : que faut-il savoir avant de calculer ?',
            _M1_VARS, _M1_COND + ['A!=B']),
     ranger(r'Pour calculer ${{x}} + (-{{y}})$, range les étapes dans l\'ordre.',
            [r'Comparer les distances à zéro, ${{x}}$ et ${{y}}$.',
             r'Soustraire la plus petite distance à zéro de la plus grande.',
             r'Écrire le résultat : cette différence, avec le signe du nombre le plus loin de zéro.'],
            [r'${{x}}$ et $-{{y}}$ sont de signes contraires : on compare d\'abord leurs distances à zéro.',
             r'On soustrait la plus petite de la plus grande, puis on écrit le résultat avec le signe du'
             r' nombre le plus loin de zéro.',
             r'$${{x}} + (-{{y}}) = ' + SOL + r'{ {{eval:(A-B)/10;d}} }$$'],
            r'Les deux nombres sont de signes contraires : que faut-il savoir avant de calculer ?',
            _M1_VARS, _M1_COND + ['A!=B'])],
    [], 'Étapes à ranger pour additionner deux décimaux de signes contraires : comparer les distances'
    ' à zéro, soustraire, mettre le signe', intent='method', delay=45)
ajouter('04-M2-methode-etapes-additionner-deux-relatifs', _m2)

M_DIST_AJ = ('Tu as additionné les distances à zéro : les deux nombres sont de signes contraires, il'
             ' faut les soustraire.')
M_SIGNE_LOIN = 'Tu t\'es trompé de signe : le résultat a le signe du nombre le plus éloigné de zéro.'
M_SANS_SIGNE = ('Tu as oublié le signe moins : un des deux nombres est négatif, il faut soustraire les'
                ' distances à zéro.')
M_NEG_SIGNE = 'Tu t\'es trompé de signe : les deux nombres sont négatifs, la somme aussi.'
M_NEG_SOUS = 'Les deux nombres sont négatifs : il faut additionner leurs distances à zéro.'
_A1_HINT = r'Les deux nombres ont-ils le même signe ? Lequel est le plus loin de zéro ?'
_A1_STEPS_CONTRAIRES = [
    r'Deux nombres de signes contraires : on soustrait leurs distances à zéro et on prend le signe de'
    r' celui qui est le plus loin de zéro.']
ajouter('05-A1-additionner-deux-decimaux-relatifs', modele(
    'Additionner deux décimaux relatifs', '5-018', N_SOM,
    [saisie(r'$$(-{{x}}) + {{y}} = ?$$', '{{eval:(B-A)/10;d}}',
            [E('{{eval:-(A+B)/10;d}}', M_DIST_AJ, 'distances ajoutées'),
             E('{{eval:(A-B)/10;d}}', M_SIGNE_LOIN, 'signe du mauvais nombre'),
             E('{{eval:(A+B)/10;d}}', M_SANS_SIGNE, 'signe oublié')],
            _A1_STEPS_CONTRAIRES + [r'$$(-{{x}}) + {{y}} = ' + SOL + r'{ {{eval:(B-A)/10;d}} }$$'],
            _A1_HINT, _M1_VARS, _M1_COND + ['A!=B']),
     saisie(r'$${{x}} + (-{{y}}) = ?$$', '{{eval:(A-10*B)/100;d}}',
            [E('{{eval:-(A+10*B)/100;d}}', M_DIST_AJ, 'distances ajoutées'),
             E('{{eval:(10*B-A)/100;d}}', M_SIGNE_LOIN, 'signe du mauvais nombre'),
             E('{{eval:(A+10*B)/100;d}}', M_SANS_SIGNE, 'signe oublié')],
            _A1_STEPS_CONTRAIRES + [r'$${{x}} + (-{{y}}) = ' + SOL + r'{ {{eval:(A-10*B)/100;d}} }$$'],
            _A1_HINT, [('A', '101..999'), dec('x', 'A', 100), ('B', '11..99'), dec('y', 'B')],
            ['mod(A,10)!=0', 'mod(B,10)!=0']),
     saisie(r'$$(-{{x}}) + (-{{y}}) = ?$$', '{{eval:-(A+B)/10;d}}',
            [E('{{eval:(A+B)/10;d}}', M_NEG_SIGNE, 'signe oublié'),
             E('{{eval:-abs(A-B)/10;d}}', M_NEG_SOUS, 'distances soustraites'),
             E('{{eval:abs(A-B)/10;d}}', M_NEG_SOUS, 'distances soustraites, sans signe')],
            [r'Deux nombres de même signe : on ajoute leurs distances à zéro et on garde ce signe.',
             r'$$(-{{x}}) + (-{{y}}) = ' + SOL + r'{ {{eval:-(A+B)/10;d}} }$$'],
            r'Les deux nombres ont le même signe : que fais-tu de leurs distances à zéro ?',
            _M1_VARS, _M1_COND + ['A!=B'])],
    [], 'Calculer (−x) + y, x + (−y) (deux décimales), (−x) + (−y) ; erreurs prévues : distances'
    ' ajoutées ou soustraites, signe du mauvais nombre, signe oublié', delay=45,
    instruction='Calcule.'))

# =============================================================================================
# B. Additionner plusieurs relatifs (5-019, « sommes »)
# =============================================================================================

ajouter('06-M3-methode-regroupement-plusieurs-relatifs', modele(
    'Méthode : quel regroupement pour additionner plusieurs relatifs ?', '5-019', N_SOM,
    [choix(r'Pour calculer $(-{{a}}) + {{b}} + {{a}} + (-{{c}})$, que regroupes-tu d\'abord ?',
           r'$-{{a}}$ et ${{a}}$ : ils sont opposés, leur somme est nulle.',
           [r'Je calcule de gauche à droite, deux nombres à la fois.',
            r'Les deux premiers nombres, $-{{a}}$ et ${{b}}$.',
            r'${{b}}$ et $-{{c}}$, les deux nombres les plus loin de zéro.'],
           [r'Dans une somme, on peut regrouper les nombres comme on veut.',
            r'$-{{a}}$ et ${{a}}$ sont opposés : leur somme est $0$, il ne reste que ${{b}} + (-{{c}})$.'],
           r'Vois-tu deux nombres dont la somme est facile ?',
           [('a', '2..7'), ('b', '3..9'), ('c', '3..9')], ['b>a', 'c>a', 'b!=c']),
     choix(r'Pour calculer ${{a}} + (-{{b}}) + {{c}} + (-{{d}})$, que regroupes-tu ?',
           r'Les nombres positifs ensemble, et les nombres négatifs ensemble.',
           [r'Je calcule de gauche à droite, deux nombres à la fois.',
            r'Les deux premiers nombres, ${{a}}$ et $-{{b}}$.',
            r'${{a}}$ et $-{{d}}$, les deux nombres les plus loin de zéro.'],
           [r'Dans une somme, on peut regrouper les nombres comme on veut.',
            r'Les positifs ensemble et les négatifs ensemble : chaque groupe s\'additionne sans souci de'
            r' signe, puis il ne reste qu\'une somme de deux nombres.'],
           r'Quels nombres s\'additionnent le plus facilement entre eux ?',
           [('a', '5..9'), ('b', '2..4'), ('c', '2..4'), ('d', '5..9')], ['a!=d', 'b!=c'])],
    specs_choix(0, 'les opposés', ['de gauche à droite', 'les deux premiers', 'les plus loin de zéro'],
                {'a': 4, 'b': 7, 'c': 9})
    + specs_choix(1, 'positifs et négatifs', ['de gauche à droite', 'les deux premiers',
                                               'les plus loin de zéro'], {'a': 8, 'b': 3, 'c': 2, 'd': 6}),
    'Choix : quel regroupement pour (−a) + b + a + (−c) (les opposés) et a + (−b) + c + (−d) (positifs'
    ' et négatifs) ; pièges : de gauche à droite, les deux premiers, les deux plus loin de zéro',
    intent='method', delay=30))

M_A2_DIST = ('Tu as perdu les signes : tu as additionné toutes les distances à zéro, alors que certains'
             ' nombres sont négatifs.')
M_A2_OPP = 'Tu t\'es trompé de signe : compare la somme des positifs à celle des négatifs.'
M_A2_POS = 'Tu n\'as gardé que les nombres positifs : il faut aussi ajouter les nombres négatifs.'
_A2_V1_VARS = [('A', '11..99'), dec('x', 'A'), ('B', '11..99'), dec('y', 'B'), ('C', '11..99'),
               dec('z', 'C'), ('D', '11..99'), dec('u', 'D'), ('G', '11..99'), dec('v', 'G')]
_A2_V1_COND = ['mod(A,10)!=0', 'mod(B,10)!=0', 'mod(C,10)!=0', 'mod(D,10)!=0', 'mod(G,10)!=0',
               'A+C+G!=B+D', 'A+C+G!=2*(B+D)']
ajouter('07-A2-additionner-cinq-relatifs', modele(
    'Additionner cinq relatifs en regroupant', '5-019', N_SOM,
    [saisie(r'$${{b}} + (-{{a}}) + {{c}} + {{a}} + (-{{d}}) = ?$$', '{{eval:b+c-d}}',
            [E('{{eval:2*a+b+c+d}}', M_A2_DIST, 'signes perdus'),
             E('{{eval:d-b-c}}', M_A2_OPP, 'opposé de la réponse'),
             E('{{eval:a+b+c}}', M_A2_POS, 'positifs seulement')],
            [r'On peut regrouper les nombres comme on veut : $-{{a}}$ et ${{a}}$ sont opposés, leur somme'
             r' est $0$.',
             r'Il reste ${{b}} + {{c}} + (-{{d}}) = {{eval:b+c}} + (-{{d}})$.',
             r'$${{b}} + (-{{a}}) + {{c}} + {{a}} + (-{{d}}) = ' + SOL + r'{ {{eval:b+c-d}} }$$'],
            r'Vois-tu deux nombres opposés ?',
            [('a', '2..15'), ('b', '2..15'), ('c', '2..15'), ('d', '2..15')],
            ['a!=b', 'a!=c', 'a!=d', 'b!=c', 'b!=d', 'c!=d', 'b+c!=d', 'd!=a+2*b+2*c']),
     saisie(r'$$(-{{x}}) + {{y}} + (-{{z}}) + {{u}} + (-{{v}}) = ?$$', '{{eval:(B+D-A-C-G)/10;d}}',
            [E('{{eval:(A+B+C+D+G)/10;d}}', M_A2_DIST, 'signes perdus'),
             E('{{eval:(A+C+G-B-D)/10;d}}', M_A2_OPP, 'opposé de la réponse'),
             E('{{eval:(B+D)/10;d}}', M_A2_POS, 'positifs seulement')],
            [r'On regroupe les positifs, puis les négatifs.',
             r'Positifs : ${{y}} + {{u}} = {{eval:(B+D)/10;d}}$. Négatifs : $(-{{x}}) + (-{{z}}) + (-{{v}})'
             r' = -{{eval:(A+C+G)/10;d}}$.',
             r'$${{eval:(B+D)/10;d}} + (-{{eval:(A+C+G)/10;d}}) = ' + SOL
             + r'{ {{eval:(B+D-A-C-G)/10;d}} }$$'],
            r'Regroupe les nombres positifs d\'un côté, les nombres négatifs de l\'autre.',
            _A2_V1_VARS, _A2_V1_COND)],
    [], 'Calculer une somme de cinq relatifs : entiers dont deux opposés ; décimaux à une décimale ;'
    ' erreurs prévues : signes perdus, opposé de la réponse, positifs seulement', delay=60,
    instruction='Calcule.'))

# =============================================================================================
# C. Soustraire un relatif (5-020, « différences »)
# =============================================================================================

VERSO_C3 = [
    r'**Soustraire un nombre, c\'est ajouter son opposé** : $a - b = a + (-b)$.',
    r'$3 - 8 = 3 + (-8) = -5$.',
    r'$(-2) - (-6) = (-2) + 6 = 4$.',
    r'Une fois la soustraction écrite en addition, on applique la règle de l\'addition de deux relatifs.']
ajouter('08-C3-cours-carte-soustraire-relatif', modele(
    'Cours : soustraire un nombre relatif', '5-020', N_DIFF,
    [carte_v(r'Comment soustrait-on un nombre relatif ?', VERSO_C3,
             r'Par quelle opération remplace-t-on une soustraction ?')],
    [], 'Carte de cours : soustraire, c\'est ajouter l\'opposé ; 3 − 8 = 3 + (−8) = −5 ;'
    ' (−2) − (−6) = (−2) + 6 = 4', intent='course', carte=True))

ajouter('09-C4-vrai-faux-soustraction-relatifs', modele(
    'Cours : vrai ou faux sur la soustraction des relatifs', '5-020', N_DIFF,
    [vrai_faux(r'Soustraire $-{{a}}$, c\'est ajouter ${{a}}$.', True,
               [r'Soustraire un nombre, c\'est ajouter son opposé.',
                r'L\'opposé de $-{{a}}$ est ${{a}}$.'],
               r'Quel est l\'opposé de $-{{a}}$ ?', [('a', '2..15')]),
     vrai_faux(r'${{b}} - (-{{a}}) = {{b}} - {{a}}$', False,
               [r'Soustraire $-{{a}}$, c\'est ajouter son opposé ${{a}}$.',
                r'${{b}} - (-{{a}}) = {{b}} + {{a}} = {{eval:b+a}}$, alors que ${{b}} - {{a}} ='
                r' {{eval:b-a}}$.'],
               r'Par quoi remplace-t-on « soustraire $-{{a}}$ » ?', [('a', '2..9'), ('b', '2..9')]),
     vrai_faux(r'${{a}} - {{b}} = {{b}} - {{a}}$', False,
               [r'${{a}} - {{b}} = {{eval:a-b}}$ et ${{b}} - {{a}} = {{eval:b-a}}$ : ce sont deux nombres'
                r' opposés.',
                r'On ne peut pas échanger les deux nombres d\'une soustraction.'],
               r'Calcule les deux membres.', [('a', '2..9'), ('b', '2..9')], ['a!=b']),
     vrai_faux(r'$(-{{a}}) - {{b}}$ est un nombre négatif.', True,
               [r'Soustraire ${{b}}$, c\'est ajouter $-{{b}}$ : $(-{{a}}) - {{b}} = (-{{a}}) + (-{{b}})$.',
                r'La somme de deux nombres négatifs est négative : $-{{eval:a+b}}$.'],
               r'Écris la soustraction comme une addition.', [('a', '2..9'), ('b', '2..9')])],
    specs_vf(0, True, {'a': 6}) + specs_vf(1, False, {'a': 4, 'b': 7})
    + specs_vf(2, False, {'a': 3, 'b': 8}) + specs_vf(3, True, {'a': 5, 'b': 2}),
    'Vrai ou faux : soustraire −a, c\'est ajouter a ; b − (−a) = b − a (faux) ; a − b = b − a (faux) ;'
    ' (−a) − b négatif', intent='course', delay=20))

ajouter('10-M4-methode-soustraire-relatif', modele(
    'Méthode : soustraire un relatif, que fait-on d\'abord ?', '5-020', N_DIFF,
    [choix(r'Pour calculer $(-{{a}}) - (-{{b}})$, que fais-tu d\'abord ?',
           r'Je remplace la soustraction de $-{{b}}$ par l\'addition de son opposé, ${{b}}$.',
           [r'Je soustrais les distances à zéro : ${{a}} - {{b}}$.',
            r'Je change le signe du premier nombre.',
            r'J\'enlève les parenthèses sans rien changer : $-{{a}} - {{b}}$.'],
           [r'Soustraire un nombre, c\'est ajouter son opposé.',
            r'$(-{{a}}) - (-{{b}}) = (-{{a}}) + {{b}}$ : on applique ensuite la règle de l\'addition.'],
           r'Par quelle opération remplace-t-on une soustraction ?',
           [('a', '2..9'), ('b', '2..9')], ['a!=b']),
     choix(r'Pour calculer ${{a}} - {{b}}$, que fais-tu d\'abord ?',
           r'Je remplace la soustraction de ${{b}}$ par l\'addition de son opposé, $-{{b}}$.',
           [r'Je soustrais la plus petite distance à zéro de la plus grande : ${{b}} - {{a}}$.',
            r'Je change le signe du premier nombre.',
            r'Rien : le calcul est impossible, car ${{b}}$ est plus grand que ${{a}}$.'],
           [r'Soustraire un nombre, c\'est ajouter son opposé.',
            r'${{a}} - {{b}} = {{a}} + (-{{b}})$ : on applique ensuite la règle de l\'addition.'],
           r'Par quelle opération remplace-t-on une soustraction ?',
           [('a', '2..8'), ('b', '{{eval:a+1}}..15')])],
    specs_choix(0, 'ajouter l\'opposé', ['distances soustraites', 'signe du premier changé',
                                         'parenthèses enlevées'], {'a': 5, 'b': 8})
    + specs_choix(1, 'ajouter l\'opposé', ['b − a', 'signe du premier changé', 'impossible'],
                  {'a': 4, 'b': 11}),
    'Choix : la première étape pour (−a) − (−b) et a − b (b > a) : ajouter l\'opposé ; pièges :'
    ' soustraire les distances, changer le signe du premier nombre, enlever les parenthèses, impossible',
    intent='method', delay=30))

_m5 = modele(
    'Méthode : les étapes pour soustraire un relatif', '5-020', N_DIFF,
    [ranger(r'Pour calculer $(-{{a}}) - (-{{b}})$, range les étapes dans l\'ordre.',
            [r'Écrire la soustraction comme l\'addition de l\'opposé : $(-{{a}}) + {{b}}$.',
             r'Comparer les distances à zéro des deux nombres de l\'addition.',
             r'Calculer la somme.'],
            [r'Soustraire $-{{b}}$, c\'est ajouter ${{b}}$ : $(-{{a}}) - (-{{b}}) = (-{{a}}) + {{b}}$.',
             r'Les deux nombres sont de signes contraires : on compare leurs distances à zéro, puis on'
             r' calcule.',
             r'$$(-{{a}}) - (-{{b}}) = ' + SOL + r'{ {{eval:b-a}} }$$'],
            r'Par quelle opération remplace-t-on une soustraction ?', [('a', '2..9'), ('b', '2..9')],
            ['a!=b']),
     ranger(r'Pour calculer ${{x}} - {{y}}$, range les étapes dans l\'ordre.',
            [r'Écrire la soustraction comme l\'addition de l\'opposé : ${{x}} + (-{{y}})$.',
             r'Comparer les distances à zéro des deux nombres de l\'addition.',
             r'Calculer la somme.'],
            [r'Soustraire ${{y}}$, c\'est ajouter $-{{y}}$ : ${{x}} - {{y}} = {{x}} + (-{{y}})$.',
             r'Les deux nombres sont de signes contraires : on compare leurs distances à zéro, puis on'
             r' calcule.',
             r'$${{x}} - {{y}} = ' + SOL + r'{ {{eval:(A-B)/10;d}} }$$'],
            r'Par quelle opération remplace-t-on une soustraction ?', _M1_VARS, _M1_COND + ['B>A'])],
    [], 'Étapes à ranger pour soustraire un relatif : écrire l\'addition de l\'opposé, comparer les'
    ' distances à zéro, calculer ; (−a) − (−b) et x − y (décimaux, y > x)', intent='method', delay=45)
ajouter('11-M5-methode-etapes-soustraire-relatif', _m5)

M_A3_GARDE = 'Soustraire un nombre négatif, c\'est ajouter son opposé : « − (−…) » devient « + ».'
M_A3_SIGNE = ('Tu t\'es trompé de signe : soustraire un nombre négatif, c\'est ajouter son opposé, qui'
              ' est positif.')
M_A3_PREMIER = ('Tu as changé le signe du premier nombre : seul le nombre soustrait est remplacé par son'
                ' opposé.')
M_A3_AJOUTE = ('Tu as ajouté le second nombre au lieu de le soustraire : soustraire un nombre positif,'
               ' c\'est ajouter son opposé, qui est négatif.')
M_A3_OUBLI = 'Tu as oublié le signe moins : le premier nombre est négatif.'
M_A3_DIST = ('Tu as soustrait les distances à zéro : en écrivant l\'addition de l\'opposé, tu obtiens'
             ' deux nombres négatifs, dont on ajoute les distances.')
M_A3_ORDRE = ('Tu as inversé l\'ordre de la soustraction : le résultat est négatif, car on enlève le plus'
              ' grand nombre.')
M_A3_PLUS = 'Tu as ajouté au lieu de soustraire : soustraire un nombre, c\'est ajouter son opposé.'
M_A3_MOINS = ('Tu as ajouté les distances à zéro : écrit en addition, le calcul a deux nombres de signes'
              ' contraires, il faut soustraire leurs distances.')
ajouter('12-A3-soustraire-deux-decimaux-relatifs', modele(
    'Soustraire deux décimaux relatifs', '5-020', N_DIFF,
    [saisie(r'$${{x}} - (-{{y}}) = ?$$', '{{eval:(A+B)/10;d}}',
            [E('{{eval:(A-B)/10;d}}', M_A3_GARDE, '« − (−) » gardé en −'),
             E('{{eval:-(A+B)/10;d}}', M_A3_SIGNE, 'signe faux'),
             E('{{eval:(B-A)/10;d}}', M_A3_PREMIER, 'signe du premier nombre changé')],
            [r'Soustraire $-{{y}}$, c\'est ajouter son opposé ${{y}}$.',
             r'$${{x}} - (-{{y}}) = {{x}} + {{y}} = ' + SOL + r'{ {{eval:(A+B)/10;d}} }$$'],
            r'Par quoi remplace-t-on « soustraire un nombre négatif » ?', _M1_VARS,
            _M1_COND + ['A!=B']),
     saisie(r'$$(-{{x}}) - {{y}} = ?$$', '{{eval:-(A+B)/10;d}}',
            [E('{{eval:(B-A)/10;d}}', M_A3_AJOUTE, 'second nombre ajouté'),
             E('{{eval:(A+B)/10;d}}', M_A3_OUBLI, 'signe oublié'),
             E('{{eval:(A-B)/10;d}}', M_A3_DIST, 'distances soustraites')],
            [r'Soustraire ${{y}}$, c\'est ajouter son opposé $-{{y}}$.',
             r'Deux nombres négatifs : on ajoute leurs distances à zéro et on garde le signe $-$.',
             r'$$(-{{x}}) - {{y}} = (-{{x}}) + (-{{y}}) = ' + SOL + r'{ {{eval:-(A+B)/10;d}} }$$'],
            r'Écris la soustraction comme l\'addition de l\'opposé.', _M1_VARS, _M1_COND + ['A!=B']),
     saisie(r'$${{x}} - {{y}} = ?$$', '{{eval:(A-B)/10;d}}',
            [E('{{eval:(B-A)/10;d}}', M_A3_ORDRE, 'ordre inversé'),
             E('{{eval:(A+B)/10;d}}', M_A3_PLUS, 'addition au lieu de soustraction'),
             E('{{eval:-(A+B)/10;d}}', M_A3_MOINS, 'distances ajoutées')],
            [r'Soustraire ${{y}}$, c\'est ajouter son opposé : ${{x}} - {{y}} = {{x}} + (-{{y}})$.',
             r'$-{{y}}$ est le plus loin de zéro : le résultat est négatif.',
             r'$${{x}} - {{y}} = ' + SOL + r'{ {{eval:(A-B)/10;d}} }$$'],
            r'On enlève plus qu\'on n\'a : le résultat sera-t-il positif ou négatif ?', _M1_VARS,
            _M1_COND + ['B>A'])],
    [], 'Calculer x − (−y), (−x) − y, x − y (y > x), décimaux ; erreurs prévues : « − (−) » gardé,'
    ' signe faux, ordre inversé, addition au lieu de soustraction', delay=45, instruction='Calcule.'))

# =============================================================================================
# D. Parenthèses et écriture simplifiée (5-021, 5-022, « sommes algébriques »)
# =============================================================================================

VERSO_C5 = [
    r'Deux signes ne se suivent jamais : on met le nombre négatif **entre parenthèses**, $5 + (-3)$.',
    r'**En tête** d\'un calcul, pas besoin de parenthèses : $(-3) + 5$ s\'écrit $-3 + 5$.',
    r'**Écriture simplifiée** : $5 + (-3) = 5 - 3$ et $5 - (-3) = 5 + 3$.',
    r'Dans l\'autre sens, $5 - 3 + 2$ se lit comme la somme $5 + (-3) + 2$ : chaque nombre garde le signe'
    r' écrit devant lui.']
ajouter('13-C5-cours-carte-parentheses-ecriture-simplifiee', modele(
    'Cours : parenthèses et écriture simplifiée', '5-021', N_ALG,
    [carte_v(r'Quand les parenthèses autour d\'un nombre négatif sont-elles indispensables ? Comment'
             r' simplifier $5 - (-3)$ ?', VERSO_C5, r'Deux signes peuvent-ils se suivre ?')],
    [], 'Carte de cours : parenthèses quand deux signes se suivent ; pas en tête ; 5 + (−3) = 5 − 3 et'
    ' 5 − (−3) = 5 + 3 ; 5 − 3 + 2 se lit 5 + (−3) + 2', intent='course', carte=True))

ajouter('14-C6-vrai-faux-parentheses-doubles-signes', modele(
    'Cours : vrai ou faux sur les parenthèses et les doubles signes', '5-021', N_ALG,
    [vrai_faux(r'On peut écrire ${{a}} + {-}{{b}}$, sans parenthèses.', False,
               [r'Deux signes ne se suivent jamais : on met le nombre négatif entre parenthèses.',
                r'On écrit ${{a}} + (-{{b}})$, ou plus simplement ${{a}} - {{b}}$.'],
               r'Deux signes peuvent-ils se suivre ?', [('a', '2..9'), ('b', '2..9')]),
     vrai_faux(r'${{a}} - (-{{b}}) = {{a}} + {{b}}$', True,
               [r'Soustraire $-{{b}}$, c\'est ajouter son opposé ${{b}}$.',
                r'« $-$ $(-{{b}})$ » s\'écrit donc « $+$ ${{b}}$ ».'],
               r'Quel est l\'opposé de $-{{b}}$ ?', [('a', '2..9'), ('b', '2..9')]),
     vrai_faux(r'${{a}} + (-{{b}}) = {{a}} - {{b}}$', True,
               [r'Ajouter $-{{b}}$, c\'est soustraire ${{b}}$.',
                r'C\'est l\'écriture simplifiée : « $+$ $(-{{b}})$ » s\'écrit « $-$ ${{b}}$ ».'],
               r'Ajouter un nombre négatif, cela revient à quoi ?', [('a', '2..9'), ('b', '2..9')]),
     vrai_faux(r'Dans $(-{{a}}) + {{b}}$, les parenthèses sont indispensables.', False,
               [r'En tête du calcul, $-{{a}}$ n\'est précédé d\'aucun signe.',
                r'On peut écrire $-{{a}} + {{b}}$.'],
               r'Les parenthèses servent-elles à séparer deux signes, ici ?',
               [('a', '2..9'), ('b', '2..9')])],
    specs_vf(0, False, {'a': 7, 'b': 4}) + specs_vf(1, True, {'a': 3, 'b': 6})
    + specs_vf(2, True, {'a': 8, 'b': 5}) + specs_vf(3, False, {'a': 2, 'b': 9}),
    'Vrai ou faux : a + −b sans parenthèses (faux) ; a − (−b) = a + b ; a + (−b) = a − b ;'
    ' parenthèses indispensables dans (−a) + b (faux)', intent='course', delay=20))

ajouter('15-M6-methode-supprimer-doubles-signes', modele(
    'Méthode : supprimer les doubles signes', '5-022', N_ALG,
    [choix(r'Quelle est l\'écriture simplifiée de ${{a}} - (-{{b}}) + (-{{c}})$ ?',
           r'${{a}} + {{b}} - {{c}}$',
           [r'${{a}} - {{b}} + {{c}}$', r'${{a}} - {{b}} - {{c}}$', r'${{a}} + {{b}} + {{c}}$'],
           [r'« $-$ $(-{{b}})$ » devient « $+$ ${{b}}$ », et « $+$ $(-{{c}})$ » devient « $-$ ${{c}}$ ».',
            r'$${{a}} - (-{{b}}) + (-{{c}}) = ' + SOL + r'{ {{a}} + {{b}} - {{c}} }$$'],
           r'Que devient « moins un nombre négatif » ? Et « plus un nombre négatif » ?',
           [('a', '2..9'), ('b', '2..9'), ('c', '2..9')], ['a!=b', 'a!=c', 'b!=c']),
     choix(r'Quelle est l\'écriture simplifiée de $(-{{a}}) + (-{{b}}) - (-{{c}})$ ?',
           r'$-{{a}} - {{b}} + {{c}}$',
           [r'$-{{a}} + {{b}} - {{c}}$', r'$-{{a}} - {{b}} - {{c}}$', r'$-{{a}} + {{b}} + {{c}}$'],
           [r'En tête, $(-{{a}})$ s\'écrit $-{{a}}$.',
            r'« $+$ $(-{{b}})$ » devient « $-$ ${{b}}$ », et « $-$ $(-{{c}})$ » devient « $+$ ${{c}}$ ».',
            r'$$(-{{a}}) + (-{{b}}) - (-{{c}}) = ' + SOL + r'{ -{{a}} - {{b}} + {{c}} }$$'],
           r'Que devient « moins un nombre négatif » ? Et « plus un nombre négatif » ?',
           [('a', '2..9'), ('b', '2..9'), ('c', '2..9')], ['a!=b', 'a!=c', 'b!=c'])],
    specs_choix(0, 'a + b − c', ['signes gardés', 'un seul changé', 'tout en +'], {'a': 7, 'b': 3, 'c': 5})
    + specs_choix(1, '−a − b + c', ['signes gardés', 'un seul changé', 'tout en +'],
                  {'a': 4, 'b': 2, 'c': 8}),
    'Choix : l\'écriture simplifiée de a − (−b) + (−c) et (−a) + (−b) − (−c) ; pièges : les signes'
    ' extérieurs gardés, un seul double signe changé, tout en +', intent='method', delay=30))

M_A4_PERDUS = 'Tu as perdu tous les signes moins : un nombre précédé du signe $-$ est négatif.'
M_A4_OUBLI = 'Tu as oublié un signe moins : chaque nombre garde le signe écrit devant lui.'
M_A4_CHANGE = ('Tu as rendu négatif un nombre positif : seul un nombre précédé du signe $-$ devient'
               ' négatif.')
_A4_STEPS = [r'Chaque nombre garde le signe écrit devant lui : « $-$ $b$ » se lit « $+$ $(-b)$ ».']
_A4_VARS = [('a', '2..9'), ('b', '2..9'), ('c', '2..9'), ('d', '2..9')]
_A4_COND = ['a!=b', 'b!=c', 'c!=d']
_a4 = modele(
    'Écrire une suite de calculs comme une somme de relatifs', '5-022', N_ALG,
    [saisie(r'Écris ce calcul comme une somme de nombres relatifs, sans le calculer.'
            '\n\n' r'$${{a}} - {{b}} + {{c}} - {{d}} = ?$$',
            '{{a}}+(-{{b}})+{{c}}+(-{{d}})',
            [E('{{a}}+{{b}}+{{c}}+{{d}}', M_A4_PERDUS, 'signes perdus'),
             E('{{a}}+(-{{b}})+{{c}}+{{d}}', M_A4_OUBLI, 'un signe moins oublié'),
             E('{{a}}+(-{{b}})+(-{{c}})+(-{{d}})', M_A4_CHANGE, 'signe d\'un positif changé')],
            _A4_STEPS + [r'$${{a}} - {{b}} + {{c}} - {{d}} = ' + SOL
                         + r'{ {{a}} + (-{{b}}) + {{c}} + (-{{d}}) }$$'],
            r'Quel signe est écrit devant chaque nombre ?', _A4_VARS, _A4_COND + ['a+c!=b+d']),
     saisie(r'Écris ce calcul comme une somme de nombres relatifs, sans le calculer.'
            '\n\n' r'$$-{{a}} - {{b}} + {{c}} - {{d}} = ?$$',
            '-{{a}}+(-{{b}})+{{c}}+(-{{d}})',
            [E('-{{a}}+{{b}}+{{c}}+{{d}}', M_A4_PERDUS, 'signes perdus'),
             E('-{{a}}+(-{{b}})+{{c}}+{{d}}', M_A4_OUBLI, 'un signe moins oublié'),
             E('-{{a}}+(-{{b}})+(-{{c}})+(-{{d}})', M_A4_CHANGE, 'signe d\'un positif changé')],
            _A4_STEPS + [r'En tête, $-{{a}}$ reste $-{{a}}$.',
                         r'$$-{{a}} - {{b}} + {{c}} - {{d}} = ' + SOL
                         + r'{ -{{a}} + (-{{b}}) + {{c}} + (-{{d}}) }$$'],
            r'Quel signe est écrit devant chaque nombre ?', _A4_VARS, _A4_COND + ['c!=a+b+d'])],
    [], 'Écrire a − b + c − d et −a − b + c − d comme une somme de relatifs (forme : additions'
    ' seulement) ; erreurs prévues : signes perdus, un signe oublié, signe d\'un positif changé',
    delay=45, shared={'requiredForm': 'additionOnly'}, options={'constraints': {'signs': 'off'}})
ajouter('16-A4-ecrire-somme-de-relatifs', _a4)

# =============================================================================================
# E. Enchaîner additions et soustractions (5-023, « sommes algébriques »)
# =============================================================================================

ajouter('17-M7-methode-reperer-termes-somme-algebrique', modele(
    'Méthode : repérer les termes d\'une somme algébrique', '5-023', N_ALG,
    [choix(r'Dans ${{a}} - {{b}} + {{c}} - {{d}}$, les termes sont :',
           r'${{a}}$, $-{{b}}$, ${{c}}$ et $-{{d}}$',
           [r'${{a}}$, ${{b}}$, ${{c}}$ et ${{d}}$', r'${{a}}$, $-{{b}}$, $-{{c}}$ et $-{{d}}$',
            r'On ne peut pas le dire sans parenthèses.'],
           [r'Chaque nombre garde le signe écrit devant lui.',
            r'${{a}} - {{b}} + {{c}} - {{d}} = {{a}} + (-{{b}}) + {{c}} + (-{{d}})$.'],
           r'Quel signe est écrit devant chaque nombre ?',
           [('a', '2..9'), ('b', '2..9'), ('c', '2..9'), ('d', '2..9')], ['a!=b', 'b!=c', 'c!=d']),
     choix(r'Dans $-{{a}} + {{b}} - {{c}} - {{d}}$, les termes sont :',
           r'$-{{a}}$, ${{b}}$, $-{{c}}$ et $-{{d}}$',
           [r'${{a}}$, ${{b}}$, ${{c}}$ et ${{d}}$', r'$-{{a}}$, $-{{b}}$, $-{{c}}$ et $-{{d}}$',
            r'On ne peut pas le dire sans parenthèses.'],
           [r'Chaque nombre garde le signe écrit devant lui.',
            r'$-{{a}} + {{b}} - {{c}} - {{d}} = (-{{a}}) + {{b}} + (-{{c}}) + (-{{d}})$.'],
           r'Quel signe est écrit devant chaque nombre ?',
           [('a', '2..9'), ('b', '2..9'), ('c', '2..9'), ('d', '2..9')], ['a!=b', 'b!=c', 'c!=d'])],
    specs_choix(0, 'a, −b, c, −d', ['sans signes', 'signes changés après le premier', 'impossible'],
                {'a': 6, 'b': 2, 'c': 9, 'd': 4})
    + specs_choix(1, '−a, b, −c, −d', ['sans signes', 'tous négatifs', 'impossible'],
                  {'a': 3, 'b': 8, 'c': 5, 'd': 7}),
    'Choix : les termes de a − b + c − d et −a + b − c − d ; pièges : sans signes, signes changés,'
    ' impossible sans parenthèses', intent='method', delay=30))

_M8_COND = ['a!=b', 'a!=c', 'a!=d', 'b!=c', 'b!=d', 'c!=d', 'a+c!=b+d']
_m8 = modele(
    'Méthode : les étapes pour enchaîner additions et soustractions', '5-023', N_ALG,
    [ranger(r'Pour calculer ${{a}} - {{b}} + {{c}} - {{d}}$, range les étapes dans l\'ordre.',
            [r'Lire le calcul comme une somme : ${{a}} + (-{{b}}) + {{c}} + (-{{d}})$.',
             r'Regrouper les termes positifs d\'un côté, les termes négatifs de l\'autre.',
             r'Calculer la somme des positifs et la somme des négatifs.',
             r'Additionner les deux résultats.'],
            [r'Chaque nombre garde le signe écrit devant lui : on lit une somme de relatifs.',
             r'On regroupe les positifs, ${{a}} + {{c}} = {{eval:a+c}}$, et les négatifs,'
             r' $(-{{b}}) + (-{{d}}) = -{{eval:b+d}}$.',
             r'$${{eval:a+c}} + (-{{eval:b+d}}) = ' + SOL + r'{ {{eval:a+c-b-d}} }$$'],
            r'Que veut dire le signe écrit devant chaque nombre ?',
            [('a', '2..9'), ('b', '2..9'), ('c', '2..9'), ('d', '2..9')], _M8_COND),
     ranger(r'Pour calculer $-{{a}} + {{b}} - {{c}} + {{d}}$, range les étapes dans l\'ordre.',
            [r'Lire le calcul comme une somme : $(-{{a}}) + {{b}} + (-{{c}}) + {{d}}$.',
             r'Regrouper les termes positifs d\'un côté, les termes négatifs de l\'autre.',
             r'Calculer la somme des positifs et la somme des négatifs.',
             r'Additionner les deux résultats.'],
            [r'Chaque nombre garde le signe écrit devant lui : on lit une somme de relatifs.',
             r'On regroupe les positifs, ${{b}} + {{d}} = {{eval:b+d}}$, et les négatifs,'
             r' $(-{{a}}) + (-{{c}}) = -{{eval:a+c}}$.',
             r'$${{eval:b+d}} + (-{{eval:a+c}}) = ' + SOL + r'{ {{eval:b+d-a-c}} }$$'],
            r'Que veut dire le signe écrit devant chaque nombre ?',
            [('a', '2..9'), ('b', '2..9'), ('c', '2..9'), ('d', '2..9')], _M8_COND)],
    [], 'Étapes à ranger pour enchaîner additions et soustractions : lire la somme, regrouper positifs'
    ' et négatifs, calculer chaque groupe, additionner', intent='method', delay=45)
ajouter('18-M8-methode-etapes-enchainer-calculs', _m8)

M_A5_DROITE = ('Tu as calculé de droite à gauche : on enchaîne les additions et les soustractions de'
               ' gauche à droite.')
M_A5_PERDU = 'Tu as perdu un signe moins : chaque nombre garde le signe écrit devant lui.'
M_A5_OPP = 'Tu as trouvé l\'opposé du résultat : vérifie le signe de chaque terme.'
M_A5_PREMIER = 'Tu as oublié le signe moins du premier nombre : il est négatif.'
M_A5_DERNIER = 'Tu as perdu le dernier signe moins : le dernier nombre est soustrait.'
_A5_STEPS = [r'Chaque nombre garde le signe écrit devant lui : on lit une somme de relatifs, que l\'on'
             r' calcule de gauche à droite ou en regroupant les positifs et les négatifs.']
_A5_HINT = r'Lis le calcul comme une somme : quel signe est écrit devant chaque nombre ?'
ajouter('19-A5-enchainer-additions-soustractions-decimaux', modele(
    'Enchaîner additions et soustractions de décimaux relatifs', '5-023', N_ALG,
    [saisie(r'$${{x}} - {{y}} + {{z}} = ?$$', '{{eval:(A-B+C)/10;d}}',
            [E('{{eval:(A-B-C)/10;d}}', M_A5_DROITE, 'calcul de droite à gauche'),
             E('{{eval:(A+B+C)/10;d}}', M_A5_PERDU, 'signe perdu'),
             E('{{eval:(B-A-C)/10;d}}', M_A5_OPP, 'opposé de la réponse')],
            _A5_STEPS + [r'$${{x}} - {{y}} + {{z}} = {{x}} + (-{{y}}) + {{z}} = ' + SOL
                         + r'{ {{eval:(A-B+C)/10;d}} }$$'],
            _A5_HINT, [('A', '11..99'), dec('x', 'A'), ('B', '11..99'), dec('y', 'B'), ('C', '11..99'),
                       dec('z', 'C')],
            ['mod(A,10)!=0', 'mod(B,10)!=0', 'mod(C,10)!=0', 'A!=B', 'A+C!=B']),
     saisie(r'$$-{{x}} + {{n}} - {{y}} = ?$$', '{{eval:(10*n-A-B)/10;d}}',
            [E('{{eval:(A+10*n-B)/10;d}}', M_A5_PREMIER, 'signe du premier oublié'),
             E('{{eval:(B+10*n-A)/10;d}}', M_A5_DERNIER, 'dernier signe perdu'),
             E('{{eval:(A+B-10*n)/10;d}}', M_A5_OPP, 'opposé de la réponse')],
            _A5_STEPS + [r'$$-{{x}} + {{n}} - {{y}} = (-{{x}}) + {{n}} + (-{{y}}) = ' + SOL
                         + r'{ {{eval:(10*n-A-B)/10;d}} }$$'],
            _A5_HINT, [('A', '11..99'), dec('x', 'A'), ('n', '2..15'), ('B', '11..99'), dec('y', 'B')],
            ['mod(A,10)!=0', 'mod(B,10)!=0', 'A!=B', 'A+B!=10*n']),
     saisie(r'$${{n}} - (-{{x}}) + {{y}} = ?$$', '{{eval:(10*n+A+B)/10;d}}',
            [E('{{eval:(10*n-A+B)/10;d}}', M_A3_GARDE, '« − (−) » gardé en −'),
             E('{{eval:(10*n+A-B)/10;d}}', M_A5_DROITE, 'calcul de droite à gauche'),
             E('{{eval:-(10*n+A+B)/10;d}}', M_A5_OPP, 'opposé de la réponse')],
            [r'Soustraire $-{{x}}$, c\'est ajouter ${{x}}$.',
             r'$${{n}} - (-{{x}}) + {{y}} = {{n}} + {{x}} + {{y}} = ' + SOL
             + r'{ {{eval:(10*n+A+B)/10;d}} }$$'],
            r'Par quoi remplace-t-on « soustraire un nombre négatif » ?',
            [('n', '2..15'), ('A', '11..99'), dec('x', 'A'), ('B', '11..99'), dec('y', 'B')],
            ['mod(A,10)!=0', 'mod(B,10)!=0', 'A!=B'])],
    [], 'Calculer x − y + z, −x + n − y, n − (−x) + y (décimaux) ; erreurs prévues : droite à gauche,'
    ' signe perdu, opposé de la réponse', delay=60, instruction='Calcule.'))

# =============================================================================================
# F. Calculer des écarts et des variations (5-024, « Relatifs : calculs »)
# =============================================================================================

M_P1_DEPART = 'Tu as oublié que le solde de départ est négatif.'
M_P1_DEPENSE = 'Une dépense fait baisser le solde : il faut la soustraire.'
M_P1_DEPOT = 'Un dépôt fait monter le solde : il faut l\'ajouter.'
M_P1_DIST = ('Tu as soustrait les distances à zéro : le solde remonte d\'abord jusqu\'à zéro, puis'
             ' continue au-delà.')
M_P1_ZERO = ('Tu as donné le nouveau solde : l\'augmentation compte aussi la remontée depuis le solde'
             ' négatif jusqu\'à zéro.')
M_P1_NEG = 'Le solde a augmenté : l\'augmentation est un nombre positif.'
ajouter('20-P1-probleme-solde-compte', modele(
    'Problème : le solde d\'un compte', '5-024', N_CALC,
    [saisie(r'Le solde du compte de Léa est de $-{{x}}~\unit{€}$. Elle paie un achat de ${{y}}~\unit{€}$,'
            r' puis dépose ${{z}}~\unit{€}$.' '\n\n' r'Le nouveau solde est de $?~\unit{€}$.',
            '{{eval:z-x-y}}',
            [E('{{eval:x-y+z}}', M_P1_DEPART, 'signe du solde oublié'),
             E('{{eval:y+z-x}}', M_P1_DEPENSE, 'dépense ajoutée'),
             E('{{eval:-x-y-z}}', M_P1_DEPOT, 'dépôt retiré')],
            [r'Une dépense fait baisser le solde, un dépôt le fait monter.',
             r'$$-{{x}} - {{y}} + {{z}} = (-{{x}}) + (-{{y}}) + {{z}} = ' + SOL + r'{ {{eval:z-x-y}} }$$'],
            r'Une dépense fait-elle monter ou baisser le solde ? Et un dépôt ?',
            [('x', '10..90'), ('y', '5..50'), ('z', '20..150')], ['x!=y', 'z!=x+y']),
     saisie(r'Le solde du compte de Hugo passe de $-{{x}}~\unit{€}$ à ${{y}}~\unit{€}$.' '\n\n'
            r'Il a augmenté de $?~\unit{€}$.',
            '{{eval:x+y}}',
            [E('{{eval:y-x}}', M_P1_DIST, 'distances soustraites'),
             E('{{y}}', M_P1_ZERO, 'nouveau solde recopié'),
             E('{{eval:-x-y}}', M_P1_NEG, 'augmentation négative')],
            [r'L\'augmentation, c\'est le nouveau solde moins l\'ancien.',
             r'$${{y}} - (-{{x}}) = {{y}} + {{x}} = ' + SOL + r'{ {{eval:x+y}} }$$'],
            r'De combien remonte-t-il pour revenir à zéro ? Et ensuite ?',
            [('x', '10..90'), ('y', '10..90')], ['x!=y', 'y!=2*x'])],
    [], 'Solde d\'un compte : solde négatif, dépense puis dépôt ; augmentation d\'un solde négatif à un'
    ' solde positif ; erreurs prévues : signe oublié, dépense ajoutée, dépôt retiré, distances'
    ' soustraites', delay=60, instruction='Complète.'))

M_P2_SOMME = ('Tu as additionné les deux dates : elles sont toutes les deux avant notre ère, il faut les'
              ' soustraire.')
M_P2_NEG = ('Ta durée est négative : on enlève la date la plus ancienne de la plus récente, et une durée'
            ' est positive.')
ajouter('21-P2-probleme-dates-avant-notre-ere', modele(
    'Problème : dates avant notre ère', '5-024', N_CALC,
    [saisie(r'Un philosophe grec est né en l\'an $-{{a}}$ et mort en l\'an $-{{b}}$.' '\n\n'
            r'Il a vécu $?$ ans.',
            '{{eval:a-b}}',
            [E('{{eval:a+b}}', M_P2_SOMME, 'dates additionnées'),
             E('{{eval:b-a}}', M_P2_NEG, 'durée négative')],
            [r'Une durée, c\'est la date de fin moins la date de début.',
             r'$$-{{b}} - (-{{a}}) = -{{b}} + {{a}} = ' + SOL + r'{ {{eval:a-b}} }$$'],
            r'Une durée, c\'est la date de fin moins la date de… ?',
            [('a', '300..500'), ('g', '30..90'), ('b', '{{eval:a-g}}')]),
     saisie(r'Un temple a été construit en l\'an $-{{a}}$ et détruit en l\'an $-{{b}}$.' '\n\n'
            r'Il est resté debout $?$ ans.',
            '{{eval:a-b}}',
            [E('{{eval:a+b}}', M_P2_SOMME, 'dates additionnées'),
             E('{{eval:b-a}}', M_P2_NEG, 'durée négative')],
            [r'Une durée, c\'est la date de fin moins la date de début.',
             r'$$-{{b}} - (-{{a}}) = -{{b}} + {{a}} = ' + SOL + r'{ {{eval:a-b}} }$$'],
            r'Une durée, c\'est la date de fin moins la date de… ?',
            [('a', '200..500'), ('g', '50..190'), ('b', '{{eval:a-g}}')])],
    [], 'Durée entre deux dates avant notre ère (âge d\'un philosophe, durée d\'un temple) ; erreurs'
    ' prévues : dates additionnées, durée négative', delay=60, instruction='Complète.'))


# =============================================================================================
# Specs des saisies (calculées depuis le modèle) et des étapes à ranger
# =============================================================================================

SPECS_SAISIES = {
    '05-A1': [{'A': 74, 'B': 23}, {'A': 347, 'B': 52}, {'A': 37, 'B': 45}],
    '07-A2': [{'a': 4, 'b': 7, 'c': 3, 'd': 12}, {'A': 35, 'B': 12, 'C': 24, 'D': 61, 'G': 17}],
    '12-A3': [{'A': 47, 'B': 26}, {'A': 38, 'B': 14}, {'A': 23, 'B': 58}],
    '16-A4': [{'a': 7, 'b': 3, 'c': 5, 'd': 2}, {'a': 4, 'b': 6, 'c': 9, 'd': 3}],
    '19-A5': [{'A': 47, 'B': 26, 'C': 38}, {'A': 23, 'n': 8, 'B': 41}, {'n': 6, 'A': 25, 'B': 37}],
    '20-P1': [{'x': 35, 'y': 18, 'z': 80}, {'x': 25, 'y': 40}],
    '21-P2': [{'a': 427, 'g': 80, 'b': 347}, {'a': 480, 'g': 130, 'b': 350}],
}


def specs_a4_forme():
    """A4 : le résultat calculé et la recopie sont refusés pour la forme (additions seulement)."""
    return [spec('Résultat calculé refusé', 0, '7', 'bad_form', {'a': 7, 'b': 3, 'c': 5, 'd': 2},
                 violations=['form']),
            spec('Recopie refusée', 0, '7-3+5-2', 'bad_form', {'a': 7, 'b': 3, 'c': 5, 'd': 2},
                 violations=['form']),
            spec('Parenthèses en tête : juste, mais écriture perfectible', 1, '(-4)+(-6)+9+(-3)',
                 'unoptimal_form', {'a': 4, 'b': 6, 'c': 9, 'd': 3}, violations=['brackets'])]


def poser_specs_saisies():
    for nom, m in MODELES:
        cle = nom[:5]
        if cle in SPECS_SAISIES:
            m['testSpecs'] = sum((specs_saisie(vi, m['variations'][vi], base)
                                  for vi, base in enumerate(SPECS_SAISIES[cle])), [])
            if cle == '16-A4':
                m['testSpecs'] += specs_a4_forme()


ORDRES = {
    'M2': {0: (['2', '0', '1'], {'A': 74, 'B': 23}), 1: (['2', '0', '1'], {'A': 26, 'B': 81})},
    'M5': {0: (['2', '0', '1'], {'a': 7, 'b': 3}), 1: (['2', '0', '1'], {'A': 23, 'B': 58})},
    'M8': {0: (['3', '0', '1', '2'], {'a': 7, 'b': 3, 'c': 5, 'd': 2}),
           1: (['3', '0', '1', '2'], {'a': 4, 'b': 6, 'c': 9, 'd': 3})},
}


def poser_specs_ranger():
    for nom, m in MODELES:
        for code, prefixe in (('M2', '04-M2'), ('M5', '11-M5'), ('M8', '18-M8')):
            if nom.startswith(prefixe):
                m['testSpecs'] = sum((specs_ranger(vi, o, v) for vi, (o, v) in ORDRES[code].items()
                                      if o), [])


# =============================================================================================
# Contrôles par script : toutes les cases à saisie, tous les tirages
# =============================================================================================

def _classes_a2_v1(variation):
    """A2 v1 : tout ne dépend que de B + D et de A + C + G ; un tirage par paire de sommes."""
    vals = [k for k in range(11, 100) if k % 10]
    deux, trois = {}, {}
    for b, d in itertools.product(vals, vals):
        deux.setdefault(b + d, (b, d))
    for a, c in itertools.product(vals, vals):
        for g in vals:
            trois.setdefault(a + c + g, (a, c, g))
    for (sp, (b, d)), (sn, (a, c, g)) in itertools.product(deux.items(), trois.items()):
        env = {'A': Fraction(a), 'B': Fraction(b), 'C': Fraction(c), 'D': Fraction(d),
               'G': Fraction(g)}
        if all(condition(k, env) for k in variation['conditions']):
            yield env


def controles():
    total = 0
    for nom, m in MODELES:
        for vi, v in enumerate(m['variations']):
            blanks = [b for b in v.get('blanks', []) if 'expectedErrors' in b]
            if not blanks:
                continue
            n_tirages = 0
            source = _classes_a2_v1(v) if (nom.startswith('07-A2') and vi == 1) else tirages(v)
            for env in source:
                n_tirages += 1
                for b in blanks:
                    juste = valeur(b['expectedAnswer'], env)
                    assert juste != 0, (nom, vi, env, 'réponse nulle')
                    assert abs(juste) < 1000, (nom, vi, env, juste)
                    fmt(juste)
                    erreurs = [valeur(e['answer'], env) for e in b['expectedErrors']]
                    assert all(x != juste for x in erreurs), (nom, vi, env, juste, erreurs)
                    assert len(set(erreurs)) == len(erreurs), (nom, vi, env, erreurs)
                    for e in b['expectedErrors']:
                        assert len(e['message']) <= 500, (nom, e['message'])
                    total += 1
            assert n_tirages > 0, (nom, vi, 'aucun tirage')
            print(f'  {nom} v{vi} : {n_tirages} tirages vérifiés')
    print('cases vérifiées (toutes les saisies, tous les tirages) :', total)


def controles_noms():
    for nom, m in MODELES:
        for v in m['variations']:
            for d in v.get('variables', []):
                assert d['name'] not in ('e', 'i'), (nom, d['name'])


def sans_barre(x):
    """`\\'` des chaînes brutes → apostrophe simple."""
    if isinstance(x, str):
        return x.replace("\\'", "'")
    if isinstance(x, list):
        return [sans_barre(y) for y in x]
    if isinstance(x, dict):
        return {k: sans_barre(v) for k, v in x.items()}
    return x


def ecrire(nom, m):
    m = sans_barre(m)
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
    ancien = {}
    if os.path.exists(chemin):
        ancien = json.load(open(chemin, encoding='utf-8'))
    if 'id' in ancien:
        m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


MODELES[:] = [(n, sans_barre(m)) for n, m in MODELES]
controles_noms()
controles()
poser_specs_saisies()
poser_specs_ranger()
assert len(MODELES) == 21, len(MODELES)
for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
