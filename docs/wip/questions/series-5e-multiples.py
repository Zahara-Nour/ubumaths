"""Écrit les 17 modèles neufs du chantier series-5e-multiples (5e, « Tester une division sans la poser :
multiples et diviseurs ») dans scripts/questions/5e-series-multiples/.

Phase 0 validée par David le 2026-12-19 : docs/wip/series-5e-multiples-progress.md, section « Lot des
modèles : phase 0 », groupes A à D (C1 à C4, M1 à M6, A1 à A5, P1, P2).

Formes (comme les lots series-5e-relatifs, series-5e-relatifs-calculs) :
- Cours : cartes à retourner (C1, C3 : `courseCard`, modèles à part, non évaluables) et vrai/faux
  (C2, C4 : `melanger: non`, Vrai = 0, Faux = 1). Intention `course`.
- Méthodes : choix SIMPLE de la démarche (bonne proposition écrite en premier, index 0), ou étapes à
  ranger (M3, M6 : ordre affiché relevé par scripts/questions/ranger-attendus.ts). Intention `method`.
- Applications (A1 à A4) et Problèmes (P1, P2) : cases à saisie, trois erreurs prévues ; A5 : choix
  multiple (2, 3, 5, 9, 10), sans erreur prévue. Pas d'intention.
Un coup de pouce par variation, qui ne donne jamais la réponse. Jamais `courseQuestion`.

Erreurs prévues : réponses et conditions écrites UNE fois, dans la syntaxe des modèles ; le contrôle
par script les évalue telles quelles sur TOUS les tirages : aucune erreur égale à la bonne réponse,
aucune égale à une autre de sa case.

Rangement : 5-009 → « Arithmétique > Divisibilité > multiples et diviseurs » ; 5-010, 5-119 →
« Arithmétique > Divisibilité > critères de divisibilité ».

Usage : python3 docs/wip/questions/series-5e-multiples.py scripts/questions/5e-series-multiples
"""
import json
import math
import os
import re
import sys
from fractions import Fraction

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_MD = 'Arithmétique > Divisibilité > multiples et diviseurs'
N_CR = 'Arithmétique > Divisibilité > critères de divisibilité'
SOL = r'\textcolor{{{color:primary.0}}}'


# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-5e-relatifs-calculs)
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
           delay=30, instruction=None):
    options = {}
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
    out = [spec("Étapes dans l'ordre", vi, juste, 'correct', variables),
           spec('Erreur : deuxième et troisième étapes échangées', vi, faux_un, 'incorrect',
                variables)]
    affiche = [str(k) for k in range(len(juste))]
    if affiche != juste:
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect', variables))
    return out


def fmt(x):
    x = Fraction(x)
    assert x.denominator == 1, x
    return str(x.numerator)


# ---------------------------------------------------------------------------------------------
# Évaluer réponses, erreurs et conditions TELLES QU'ÉCRITES dans le modèle
# ---------------------------------------------------------------------------------------------

def _mod(a, b):
    return a % b


def _floor(a):
    return math.floor(a)


def _gcd(a, b):
    return math.gcd(int(a), int(b))


GLOBALS = {'mod': _mod, 'abs': abs, 'min': min, 'max': max, 'floor': _floor, 'gcd': _gcd,
           '__builtins__': {}}
_CACHE = {}


def _code(texte):
    if texte not in _CACHE:
        s = re.sub(r'\{\{eval:([^{}]*?)\}\}', r'(\1)', texte)
        s = re.sub(r'\{\{(\w+)\}\}', r'(\1)', s).replace('^', '**').replace('&&', ' and ')
        _CACHE[texte] = compile(s, texte, 'eval')
    return _CACHE[texte]


def valeur(texte, env):
    return Fraction(eval(_code(texte), GLOBALS, env))


def condition(texte, env):
    return bool(eval(_code(texte), GLOBALS, env))


def _plage(expr, env):
    if expr.startswith('eval:'):
        return [valeur(expr[5:], env)]
    if '|' in expr:
        return [Fraction(int(x)) for x in expr.split('|')]
    if '..' in expr:
        lo, hi = expr.split('..')
        return range(int(valeur(lo, env)), int(valeur(hi, env)) + 1)
    return [valeur(expr, env)]


def tirages(variation):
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
    env = {}
    for d in variation.get('variables', []):
        n, expr = d['name'], d['expression']
        env[n] = Fraction(base[n]) if n in base else Fraction(_plage(expr, env)[0])
    for c in variation.get('conditions', []):
        assert condition(c, env), (c, base)
    return env


def texte_reponse(texte, env):
    if '{{' in texte:
        return fmt(valeur(texte, env))
    return texte


def resoudre(texte, env):
    texte = re.sub(r'\{\{eval:([^}]*)\}\}', lambda m: fmt(valeur('{{eval:' + m.group(1) + '}}', env)),
                   texte)
    return re.sub(r'\{\{(\w+)\}\}', lambda m: fmt(env[m.group(1)]), texte)


def specs_saisie(vi, variation, base):
    env = env_spec(variation, base)
    blank = variation['blanks'][0]
    juste = texte_reponse(blank['expectedAnswer'], env)
    out = [spec('Réponse juste : ' + juste, vi, juste, 'correct', base)]
    for err in blank['expectedErrors']:
        out.append(spec('Erreur prévue : ' + err['label'], vi, texte_reponse(err['answer'], env),
                        'incorrect', base, resoudre(err['message'], env)))
    return out


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


def paires(n):
    """Correction : les paires de diviseurs de {{n}} (k de 1 à 10, k × k ≤ n), en {{if}}."""
    out = r'$1 \times {{' + n + '}}$'
    for k in range(2, 11):
        out += (r'{{if:mod(' + n + f',{k})==0 && {k * k}<=' + n + r'| ; $' + str(k)
                + r' \times {{eval:' + n + f'/{k}' + r'}}$|}}')
    return out


# =============================================================================================
# A. Multiple, diviseur, divisible (5-009)
# =============================================================================================

VERSO_C1 = [
    r"Si $a = b \times k$, avec $a$, $b$ et $k$ entiers, on dit que : $a$ est un **multiple** de $b$ ;"
    r" $b$ est un **diviseur** de $a$ ; $b$ **divise** $a$ ; $a$ est **divisible** par $b$.",
    r"C'est la même chose que : le **reste** de la division euclidienne de $a$ par $b$ est $0$.",
    r"Exemple : $42 = 6 \times 7$, donc $42$ est un multiple de $6$, et $6$ divise $42$.",
    r"$0$ est un multiple de tous les nombres ; $1$ divise tous les nombres."]
ajouter('01-C1-cours-carte-multiple-diviseur', modele(
    'Cours : multiple, diviseur, divisible', '5-009', N_MD,
    [carte_v(r"Que veut dire « $a$ est un multiple de $b$ » ? Comment le dire autrement ?", VERSO_C1,
             r"Pense à une égalité avec un produit : $a = b \times \ldots$")],
    [], "Carte de cours : a = b × k ; multiple, diviseur, divise, divisible ; reste nul ; 0 et 1",
    intent='course', carte=True))

ajouter('02-C2-vrai-faux-multiple-ou-diviseur', modele(
    'Cours : vrai ou faux, multiple de ou diviseur de ?', '5-009', N_MD,
    [vrai_faux(r"Dire que ${{d}}$ divise ${{N}}$, c'est dire que ${{N}}$ est divisible par ${{d}}$.", True,
               [r"Les deux phrases disent la même chose : ${{N}} = {{d}} \times {{k}}$."],
               r"Écris ${{N}}$ comme un produit.",
               [('d', '3..9'), ('k', '3..9'), ('N', 'eval:d*k')]),
     vrai_faux(r"${{d}}$ est un multiple de ${{N}}$.", False,
               [r"C'est l'inverse : ${{N}} = {{d}} \times {{k}}$, donc ${{N}}$ est un multiple de ${{d}}$.",
                r"Un multiple de ${{N}}$ est plus grand que ${{N}}$ (sauf $0$)."],
               r"Lequel des deux nombres est dans la table de l'autre ?",
               [('d', '3..9'), ('k', '2..6'), ('N', 'eval:d*k')]),
     vrai_faux(r"$0$ est un multiple de ${{d}}$.", True,
               [r"$0 = {{d}} \times 0$ : $0$ est un multiple de tous les nombres."],
               r"Peux-tu écrire $0 = {{d}} \times \ldots$ ?", [('d', '2..12')]),
     vrai_faux(r"Tout nombre entier plus grand que $1$ a au moins deux diviseurs : $1$ et lui-même.", True,
               [r"$n = 1 \times n$ : $1$ et $n$ divisent $n$."],
               r"Écris $n$ comme le produit de $1$ par un nombre."),
     vrai_faux(r"Le reste de la division euclidienne de ${{N}}$ par ${{d}}$ est ${{r}}$, donc ${{d}}$ divise"
               r" ${{N}}$.", False,
               [r"${{d}}$ divise ${{N}}$ seulement si le reste est $0$.",
                r"Ici ${{N}} = {{d}} \times {{q}} + {{r}}$ : il reste ${{r}}$."],
               r"Quel doit être le reste pour qu'un nombre en divise un autre ?",
               [('d', '3..9'), ('q', '3..12'), ('r', '1..{{eval:d-1}}'), ('N', 'eval:d*q+r')])],
    specs_vf(0, True, {'d': 7, 'k': 5}) + specs_vf(1, False, {'d': 6, 'k': 3})
    + specs_vf(2, True, {'d': 5}) + specs_vf(3, True) + specs_vf(4, False, {'d': 7, 'q': 8, 'r': 3}),
    "Vrai ou faux : divise / divisible ; ordre de « multiple de » ; 0 multiple ; 1 et n diviseurs ;"
    " reste non nul", intent='course'))

M1_BONNE_T = r"Je cherche dans la table de ${{d}}$ un nombre $k$ tel que ${{d}} \times k = {{N}}$."
M1_BONNE_D = (r"Je fais la division euclidienne de ${{N}}$ par ${{d}}$ et je regarde si le reste est"
              r" $0$.")
M1_PIEGES = [r"Je regarde si ${{N}}$ se termine par ${{d}}$.",
             r"Je divise ${{d}}$ par ${{N}}$.",
             r"Je regarde si ${{N}}$ est pair."]
M1_STEPS = [r"${{d}}$ divise ${{N}}$ quand ${{N}} = {{d}} \times k$ avec $k$ entier, c'est-à-dire quand"
            r" le reste de la division de ${{N}}$ par ${{d}}$ est $0$.",
            r"Le dernier chiffre ne suffit pas : $26$ se termine par $6$ mais n'est pas divisible par $6$.",
            r"On divise ${{N}}$ par ${{d}}$, pas l'inverse ; et « pair » ne parle que de la division par $2$."]
ajouter('03-M1-methode-savoir-si-un-nombre-divise', modele(
    'Méthode : savoir si un nombre en divise un autre', '5-009', N_MD,
    [choix(r"Pour savoir si ${{d}}$ divise ${{N}}$, que fais-tu ?", M1_BONNE_T, M1_PIEGES, M1_STEPS,
           r"${{N}}$ est-il dans la table de ${{d}}$ ?", [('d', '3..9'), ('k', '3..9'), ('N', 'eval:d*k')]),
     choix(r"Pour savoir si ${{d}}$ divise ${{N}}$, que fais-tu ?", M1_BONNE_D, M1_PIEGES, M1_STEPS,
           r"${{N}}$ est trop grand pour les tables : quelle division peux-tu poser ?",
           [('d', '3..9'), ('N', '101..999')], ['mod(N,10)!=d']),
     choix(r"Pour savoir si ${{d}}$ divise ${{N}}$, que fais-tu ?", M1_BONNE_D, M1_PIEGES, M1_STEPS,
           r"Quelle division peux-tu poser ?", [('d', '11..19'), ('N', '150..999')])],
    specs_choix(0, 'table', ['dernier chiffre', 'division à l\'envers', 'pair'], {'d': 7, 'k': 6})
    + specs_choix(1, 'division, reste nul', ['dernier chiffre', 'division à l\'envers', 'pair'],
                  {'d': 7, 'N': 343})
    + specs_choix(2, 'division, reste nul', ['dernier chiffre', 'division à l\'envers', 'pair'],
                  {'d': 13, 'N': 221}),
    "Choix : pour savoir si d divise N, chercher dans la table ou faire la division euclidienne (reste"
    " nul) ; pièges : dernier chiffre, division à l'envers, parité", intent='method'))

ajouter('04-M2-methode-prouver-pas-multiple', modele(
    "Méthode : prouver qu'un nombre n'est pas un multiple", '5-009', N_MD,
    [choix(r"Comment prouver que ${{N}}$ n'est pas un multiple de ${{d}}$ ?",
           r"Je l'encadre entre deux multiples de ${{d}}$ qui se suivent : ${{d}} \times {{k}} < {{N}} <"
           r" {{d}} \times {{eval:k+1}}$.",
           [r"Je dis que ${{N}}$ ne se termine pas par ${{d}}$.",
            r"Je divise ${{d}}$ par ${{N}}$.",
            r"Je regarde si ${{N}}$ est pair."],
           [r"${{d}} \times {{k}} = {{eval:d*k}}$ et ${{d}} \times {{eval:k+1}} = {{eval:d*k+d}}$ : ${{N}}$"
            r" est entre deux multiples de ${{d}}$ qui se suivent, il n'en est donc pas un.",
            r"Le dernier chiffre et la parité ne disent rien de la division par ${{d}}$."],
           r"Quels sont les multiples de ${{d}}$ juste avant et juste après ${{N}}$ ?",
           [('d', '3..9'), ('k', '3..9'), ('r', '1..{{eval:d-1}}'), ('N', 'eval:d*k+r')]),
     choix(r"Comment prouver que ${{N}}$ n'est pas un multiple de ${{d}}$ ?",
           r"Je fais la division euclidienne de ${{N}}$ par ${{d}}$ : le reste n'est pas $0$.",
           [r"Je dis que ${{N}}$ n'est pas dans la table de ${{d}}$, de ${{d}} \times 1$ à ${{d}} \times 10$.",
            r"Je dis que ${{N}}$ ne se termine pas par ${{d}}$.",
            r"Je regarde si ${{N}}$ est pair."],
           [r"${{N}} = {{d}} \times {{k}} + {{r}}$ : le reste vaut ${{r}}$, pas $0$.",
            r"La table s'arrête à ${{d}} \times 10 = {{eval:10*d}}$, mais ${{N}}$ est plus grand : il pourrait"
            r" être ${{d}} \times {{k}}$ ou plus, sans être dans la table apprise."],
           r"Quelle division peux-tu poser ?",
           [('d', '3..9'), ('k', '11..20'), ('r', '1..{{eval:d-1}}'), ('N', 'eval:d*k+r')])],
    specs_choix(0, 'encadrement', ['dernier chiffre', 'division à l\'envers', 'pair'],
                {'d': 7, 'k': 8, 'r': 4})
    + specs_choix(1, 'reste non nul', ['table jusqu\'à 10', 'dernier chiffre', 'pair'],
                  {'d': 6, 'k': 14, 'r': 5}),
    "Choix : prouver que N n'est pas un multiple de d (encadrement entre deux multiples consécutifs, reste"
    " non nul) ; pièges : table jusqu'à 10, dernier chiffre, parité", intent='method'))

M_A1_MOINS = (r"${{d}} \times {{eval:k-1}} = {{eval:d*k-d}}$ : c'est le multiple de ${{d}}$ juste avant"
              r" ${{N}}$.")
M_A1_PLUS = (r"${{d}} \times {{eval:k+1}} = {{eval:d*k+d}}$ : c'est le multiple de ${{d}}$ juste après"
             r" ${{N}}$.")
M_A1_SOUS = (r"Tu as soustrait ${{d}}$ à ${{N}}$ : on cherche par combien multiplier ${{d}}$ pour obtenir"
             r" ${{N}}$.")
ajouter('05-A1-ecrire-un-multiple-comme-produit', modele(
    'Écrire un multiple comme un produit', '5-009', N_MD,
    [saisie(r'$${{N}} = {{d}} \times ?$$', '{{k}}',
            [E('{{eval:k-1}}', M_A1_MOINS, 'k − 1'), E('{{eval:k+1}}', M_A1_PLUS, 'k + 1'),
             E('{{eval:N-d}}', M_A1_SOUS, 'N − d')],
            [r"On cherche dans la table de ${{d}}$ : ${{d}} \times {{k}} = {{N}}$.",
             r"$${{N}} = {{d}} \times " + SOL + r"{ {{k}} }$$",
             r"Donc ${{N}}$ est un multiple de ${{d}}$."],
            r"Récite la table de ${{d}}$ jusqu'à ${{N}}$.",
            [('d', '3..9'), ('k', '3..12'), ('N', 'eval:d*k')]),
     saisie(r'$${{N}} = {{d}} \times ?$$', '{{k}}',
            [E('{{eval:k-1}}', M_A1_MOINS, 'k − 1'), E('{{eval:k+1}}', M_A1_PLUS, 'k + 1'),
             E('{{eval:N-d}}', M_A1_SOUS, 'N − d')],
            [r"On divise ${{N}}$ par ${{d}}$ : le reste est $0$ et le quotient est ${{k}}$.",
             r"$${{N}} = {{d}} \times " + SOL + r"{ {{k}} }$$",
             r"Vérification : ${{d}} \times {{k}} = {{N}}$."],
            r"Pose la division de ${{N}}$ par ${{d}}$.",
            [('d', '11..25'), ('k', '6..19'), ('N', 'eval:d*k')], ['N>=100'])],
    [], "Compléter N = d × ? (N ≤ 100 dans les tables ; N à trois chiffres, d de 11 à 25) ; erreurs"
    " prévues : k − 1, k + 1, N − d", instruction='Complète.'))

M_A2_N = r"${{N}}$ n'est pas un multiple de ${{d}}$ : ${{N}} = {{d}} \times {{q}} + {{r}}$."
M_A2_APRES = r"${{eval:d*q+d}}$ est plus grand que ${{N}}$ : c'est le multiple juste après."
M_A2_AVANT = r"${{eval:d*q}}$ est plus petit que ${{N}}$ : c'est le multiple juste avant."
M_A2_MOINS = (r"Tu as enlevé ${{d}}$ à ${{N}}$ : ${{eval:N-d}}$ n'est pas un multiple de ${{d}}$, il reste"
              r" encore ${{r}}$.")
M_A2_AJOUT = (r"Tu as ajouté ${{d}}$ à ${{N}}$ : ${{eval:N+d}}$ n'est pas un multiple de ${{d}}$, il reste"
              r" encore ${{r}}$.")
A2_VARS = [('d', '3..12'), ('q', '3..16'), ('r', '1..{{eval:d-1}}'), ('N', 'eval:d*q+r')]
ajouter('06-A2-multiple-juste-avant-juste-apres', modele(
    'Le multiple juste avant, le multiple juste après', '5-009', N_MD,
    [saisie(r"Le plus grand multiple de ${{d}}$ inférieur à ${{N}}$ est $?$.", '{{eval:d*q}}',
            [E('{{N}}', M_A2_N, 'N lui-même'), E('{{eval:d*q+d}}', M_A2_APRES, 'multiple juste après'),
             E('{{eval:N-d}}', M_A2_MOINS, 'N − d')],
            [r"${{N}} = {{d}} \times {{q}} + {{r}}$.",
             r"${{d}} \times {{q}} = {{eval:d*q}} < {{N}} < {{d}} \times {{eval:q+1}} = {{eval:d*q+d}}$.",
             r"Le multiple juste avant est $" + SOL + r"{ {{eval:d*q}} }$."],
            r"Fais la division euclidienne de ${{N}}$ par ${{d}}$.", A2_VARS, ['N<=200']),
     saisie(r"Le plus petit multiple de ${{d}}$ supérieur à ${{N}}$ est $?$.", '{{eval:d*q+d}}',
            [E('{{N}}', M_A2_N, 'N lui-même'), E('{{eval:d*q}}', M_A2_AVANT, 'multiple juste avant'),
             E('{{eval:N+d}}', M_A2_AJOUT, 'N + d')],
            [r"${{N}} = {{d}} \times {{q}} + {{r}}$.",
             r"${{d}} \times {{q}} = {{eval:d*q}} < {{N}} < {{d}} \times {{eval:q+1}} = {{eval:d*q+d}}$.",
             r"Le multiple juste après est $" + SOL + r"{ {{eval:d*q+d}} }$."],
            r"Fais la division euclidienne de ${{N}}$ par ${{d}}$.", A2_VARS, ['N<=200'])],
    [], "Le plus grand multiple de d inférieur à N, le plus petit supérieur à N (N non multiple, ≤ 200) ;"
    " erreurs prévues : N, le multiple de l'autre côté, N ∓ d", instruction='Complète.'))


# =============================================================================================
# B. Lister des diviseurs et des multiples (5-009)
# =============================================================================================

M3_ETAPES = [r"Tester $1$, $2$, $3$… dans l'ordre : divisent-ils ${{n}}$ ?",
             r"À chaque diviseur $d$ trouvé, écrire la paire $d \times k = {{n}}$.",
             r"S'arrêter quand $d$ dépasse $k$ : les paires suivantes sont déjà écrites.",
             r"Écrire la liste de tous les diviseurs dans l'ordre."]
ajouter('07-M3-methode-etapes-tous-les-diviseurs', modele(
    'Méthode : les étapes pour écrire tous les diviseurs', '5-009', N_MD,
    [ranger(r"Pour écrire tous les diviseurs de ${{n}}$, range les étapes dans l'ordre.", M3_ETAPES,
            [r"On teste les nombres dans l'ordre, et on écrit chaque diviseur avec celui qui lui est"
             r" associé : " + paires('n') + '.',
             r"On s'arrête quand le premier facteur dépasse le second.",
             r"Les diviseurs de ${{n}}$ sont les nombres de ces paires."],
            r"Par quoi commence-t-on : la liste finale ou les essais ?", [('n', '36|48')])],
    [], "Étapes à ranger pour écrire tous les diviseurs (essais dans l'ordre, paires, arrêt, liste)",
    intent='method', delay=45))

ajouter('08-M4-methode-trouver-multiple-commun', modele(
    'Méthode : trouver un multiple commun', '5-009', N_MD,
    [choix(r"Pour trouver un multiple commun à ${{a}}$ et ${{b}}$ (autre que $0$), que fais-tu ?",
           r"J'écris les multiples de ${{b}}$ jusqu'à en trouver un qui est aussi un multiple de ${{a}}$.",
           [r"J'additionne ${{a}}$ et ${{b}}$.",
            r"Je cherche les diviseurs communs à ${{a}}$ et ${{b}}$.",
            r"Je prends le plus grand des deux, ${{b}}$."],
           [r"Un multiple commun est dans la table de ${{a}}$ **et** dans celle de ${{b}}$.",
            r"On parcourt la table du plus grand, ${{b}}$, et on s'arrête au premier nombre qui est aussi"
            r" dans la table de ${{a}}$ : ici ${{eval:b*a/g}}$.",
            r"${{a}} + {{b}}$ n'est en général dans aucune des deux tables ; les diviseurs communs, c'est"
            r" une autre question."],
           r"Un multiple commun doit être dans quelles tables ?",
           [('a', '4..9'), ('b', '6..12'), ('g', 'eval:gcd(a,b)')], ['a<b', 'g>1', 'mod(b,a)!=0']),
     choix(r"Deux feux clignotent, l'un toutes les ${{a}}$ secondes, l'autre toutes les ${{b}}$ secondes."
           r" Pour savoir quand ils clignotent ensemble, que fais-tu ?",
           r"J'écris les multiples de ${{b}}$ jusqu'à en trouver un qui est aussi un multiple de ${{a}}$.",
           [r"J'additionne ${{a}}$ et ${{b}}$.",
            r"Je cherche les diviseurs communs à ${{a}}$ et ${{b}}$.",
            r"Je prends le plus grand des deux, ${{b}}$."],
           [r"Les clignotements du premier feu tombent sur les multiples de ${{a}}$, ceux du second sur"
            r" les multiples de ${{b}}$ : on cherche un multiple commun.",
            r"On parcourt la table de ${{b}}$ : le premier qui est aussi dans celle de ${{a}}$ est"
            r" ${{eval:b*a/g}}$."],
           r"À quels moments clignote le premier feu ?",
           [('a', '4..9'), ('b', '6..12'), ('g', 'eval:gcd(a,b)')], ['a<b', 'mod(b,a)!=0'])],
    specs_choix(0, 'multiples du plus grand', ['somme', 'diviseurs communs', 'le plus grand'],
                {'a': 6, 'b': 8})
    + specs_choix(1, 'multiples du plus grand', ['somme', 'diviseurs communs', 'le plus grand'],
                  {'a': 4, 'b': 6}),
    "Choix : trouver un multiple commun (écrire les multiples du plus grand) ; pièges : somme, diviseurs"
    " communs, le plus grand des deux", intent='method'))

M_A3_DEUX = r"Tu as oublié $1$ et ${{n}}$ : ce sont aussi des diviseurs de ${{n}}$."
M_A3_UN = r"Tu as oublié ${{n}}$ lui-même : ${{n}} = {{n}} \times 1$."
M_A3_MOITIE = (r"Tu as compté les paires : chaque paire $d \times k = {{n}}$ donne **deux** diviseurs,"
               r" $d$ et $k$.")
M_A3_CARRE = (r"${{eval:n/r}}$ est compté deux fois : ${{eval:r}} \times {{eval:r}} = {{n}}$ ne donne qu'un"
              r" diviseur.")
A3_STEPS = [r"On écrit les paires : " + paires('n') + '.',
            r"Chaque paire donne deux diviseurs ; une paire $k \times k$ n'en donne qu'un.",
            r"${{n}}$ a $" + SOL + r"{ {{D}} }$ diviseurs."]
ajouter('09-A3-combien-de-diviseurs', modele(
    'Combien de diviseurs ?', '5-009', N_MD,
    [saisie(r"${{n}}$ a $?$ diviseurs.", '{{D}}',
            [E('{{eval:D-2}}', M_A3_DEUX, '1 et n oubliés'), E('{{eval:D-1}}', M_A3_UN, 'n oublié'),
             E('{{eval:D/2}}', M_A3_MOITIE, 'paires comptées')],
            A3_STEPS, r"Cherche les diviseurs par paires : $1 \times {{n}}$, puis $2$, $3$…",
            [('n', '12|18|20|28|44|45|50|52|63|68|75|76|92|98|99'), ('D', '6')]),
     saisie(r"${{n}}$ a $?$ diviseurs.", '{{D}}',
            [E('{{eval:D-2}}', M_A3_DEUX, '1 et n oubliés'), E('{{eval:D-1}}', M_A3_UN, 'n oublié'),
             E('{{eval:D/2}}', M_A3_MOITIE, 'paires comptées')],
            A3_STEPS, r"Cherche les diviseurs par paires : $1 \times {{n}}$, puis $2$, $3$…",
            [('n', '24|30|40|42|54|56|66|70|78|88'), ('D', '8')]),
     saisie(r"${{n}}$ a $?$ diviseurs.", '{{D}}',
            [E('{{eval:D-2}}', M_A3_DEUX, '1 et n oubliés'), E('{{eval:D-1}}', M_A3_UN, 'n oublié'),
             E('{{eval:D+1}}', M_A3_CARRE, 'racine comptée deux fois')],
            A3_STEPS, r"Cherche les diviseurs par paires ; attention à la paire de deux nombres égaux.",
            [('n', '36|100'), ('r', 'eval:6+4*floor(n/100)'), ('D', '9')])],
    [], "Compter les diviseurs de n ≤ 100 (6, 8 ou 9 diviseurs) ; erreurs prévues : 1 et n oubliés, n"
    " oublié, paires comptées (ou racine comptée deux fois pour un carré)", instruction='Complète.'))


# =============================================================================================
# C. Problèmes de multiples et de diviseurs (5-009)
# =============================================================================================

ajouter('10-P1-probleme-partager-sans-reste', modele(
    'Problème : partager sans reste', '5-009', N_MD,
    [saisie(r"Les ${{N}}$ élèves d'un collège forment des équipes de ${{d}}$ élèves, sans qu'il reste"
            r" personne.\n\nIl y a $?$ équipes.", '{{k}}',
            [E('{{eval:N*d}}', r"Tu as multiplié : on répartit ${{N}}$ élèves en groupes de ${{d}}$, on"
               r" divise.", 'N × d'),
             E('{{eval:N-d}}', r"Tu as enlevé une seule équipe : on cherche combien de fois ${{d}}$ entre"
               r" dans ${{N}}$.", 'N − d'),
             E('{{d}}', r"${{d}}$, c'est le nombre d'élèves par équipe, pas le nombre d'équipes.",
               'élèves par équipe')],
            [r"${{N}} = {{d}} \times {{k}}$ : ${{N}}$ est un multiple de ${{d}}$.",
             r"Il y a $" + SOL + r"{ {{k}} }$ équipes."],
            r"Combien de fois ${{d}}$ entre-t-il dans ${{N}}$ ?",
            [('d', '3..8'), ('k', '3..12'), ('N', 'eval:d*k')], ['d!=k']),
     saisie(r"On range ${{n}}$ chaises en rangées qui ont toutes le même nombre de chaises. Il faut au"
            r" moins $2$ rangées et au moins $2$ chaises par rangée. ($3$ rangées de $4$ et $4$ rangées"
            r" de $3$ sont deux façons différentes.)\n\nIl y a $?$ façons de les ranger.", '4',
            [E('6', r"Tu as compté $1$ rangée de ${{n}}$ et ${{n}}$ rangées de $1$ : il faut au moins $2$"
               r" rangées et $2$ chaises par rangée.", 'tous les diviseurs comptés'),
             E('2', r"Tu as compté chaque paire une fois : $3$ rangées de $4$ et $4$ rangées de $3$ sont"
               r" deux façons.", 'paires comptées une fois'),
             E('5', r"Tu as gardé une des deux façons interdites ($1$ rangée ou $1$ chaise par rangée).",
               'une façon interdite gardée')],
            [r"Le nombre de rangées est un diviseur de ${{n}}$ : " + paires('n') + '.',
             r"On enlève $1$ et ${{n}}$ (une seule rangée, ou une chaise par rangée).",
             r"Il y a $" + SOL + r"{4}$ façons."],
            r"Le nombre de rangées doit diviser ${{n}}$.",
            [('n', '12|18|20|28|45|50|63|75')])],
    [], "Partager sans reste : nombre d'équipes ; nombre de façons de ranger N chaises (diviseurs sauf 1"
    " et N) ; erreurs prévues", delay=60))

ajouter('11-P2-probleme-quand-se-retrouvent-ils', modele(
    'Problème : quand se retrouvent-ils ?', '5-009', N_MD,
    [saisie(r"Deux bus partent ensemble de la gare. Le premier repart toutes les ${{a}}$ minutes, le"
            r" second toutes les ${{b}}$ minutes.\n\nIls repartiront ensemble pour la première fois dans"
            r" $?$ minutes.", '{{m}}',
            [E('{{eval:a*b}}', r"${{eval:a*b}}$ est bien un multiple commun, mais pas le premier : ils se"
               r" retrouvent avant.", 'a × b'),
             E('{{eval:a+b}}', r"Tu as additionné les deux durées : cherche un nombre qui est dans la table"
               r" de ${{a}}$ et dans celle de ${{b}}$.", 'a + b'),
             E('{{b}}', r"Au bout de ${{b}}$ minutes, le premier bus n'est pas à la gare : ${{b}}$ n'est pas"
               r" un multiple de ${{a}}$.", 'le plus grand')],
            [r"Le premier bus part aux multiples de ${{a}}$, le second aux multiples de ${{b}}$.",
             r"Multiples de ${{b}}$ : ${{b}}$ ; ${{eval:2*b}}$ ; ${{eval:3*b}}$… Le premier qui est aussi un"
             r" multiple de ${{a}}$ est ${{m}}$.",
             r"Ils repartent ensemble dans $" + SOL + r"{ {{m}} }$ minutes."],
            r"Écris les multiples de ${{b}}$.",
            [('g', '2..5'), ('u', '2..5'), ('v', '3..7'), ('a', 'eval:g*u'), ('b', 'eval:g*v'),
             ('m', 'eval:g*u*v')], ['u<v', 'gcd(u,v)==1', 'b<=15']),
     saisie(r"Léo a ${{x}}$ billes et ${{y}}$ calots. Il veut faire des lots identiques, avec toutes ses"
            r" billes et tous ses calots.\n\nIl peut faire au plus $?$ lots.", '{{g}}',
            [E('{{x}}', r"Avec ${{x}}$ lots, les ${{y}}$ calots ne se partagent pas : ${{x}}$ ne divise pas"
               r" ${{y}}$.", 'le plus petit nombre'),
             E('{{u}}', r"${{u}}$, c'est le nombre de billes dans chaque lot, pas le nombre de lots.",
               'billes par lot'),
             E('{{v}}', r"${{v}}$, c'est le nombre de calots dans chaque lot, pas le nombre de lots.",
               'calots par lot')],
            [r"Le nombre de lots doit diviser ${{x}}$ et ${{y}}$ : c'est un diviseur commun.",
             r"Le plus grand diviseur commun à ${{x}}$ et ${{y}}$ est ${{g}}$ : ${{x}} = {{g}} \times {{u}}$"
             r" et ${{y}} = {{g}} \times {{v}}$.",
             r"Il peut faire $" + SOL + r"{ {{g}} }$ lots de ${{u}}$ billes et ${{v}}$ calots."],
            r"Le nombre de lots doit diviser ${{x}}$ et aussi ${{y}}$.",
            [('g', '2..6'), ('u', '2..6'), ('v', '3..7'), ('x', 'eval:g*u'), ('y', 'eval:g*v')],
            ['u<v', 'gcd(u,v)==1', 'y<=30', 'u!=g', 'v!=g'])],
    [], "Plus petit multiple commun (deux bus) et plus grand diviseur commun (lots identiques) ; erreurs"
    " prévues", delay=60))


# =============================================================================================
# D. Critères de divisibilité par 3 et par 9 (5-010, 5-119)
# =============================================================================================

VERSO_C3 = [
    r"Par $2$ : le chiffre des unités est $0$, $2$, $4$, $6$ ou $8$. Par $5$ : $0$ ou $5$. Par $10$ : $0$.",
    r"Par $3$ : la **somme des chiffres** est divisible par $3$.",
    r"Par $9$ : la **somme des chiffres** est divisible par $9$.",
    r"Exemple : $4\,518$ ; $4 + 5 + 1 + 8 = 18$, divisible par $3$ et par $9$, donc $4\,518$ aussi."]
ajouter('12-C3-cours-carte-criteres-3-et-9', modele(
    'Cours : critères de divisibilité par 3 et par 9', '5-010', N_CR,
    [carte_v(r"Comment savoir, sans poser la division, si un nombre est divisible par $3$ ? par $9$ ?",
             VERSO_C3, r"Pour $2$, $5$ et $10$, on regarde le dernier chiffre. Et pour $3$ et $9$ ?")],
    [], "Carte de cours : critères par 2, 5, 10 (chiffre des unités), par 3 et par 9 (somme des chiffres)",
    intent='course', carte=True))

ajouter('13-C4-vrai-faux-criteres-3-et-9', modele(
    'Cours : vrai ou faux sur les critères par 3 et par 9', '5-119', N_CR,
    [vrai_faux(r"Un nombre divisible par $9$ est toujours divisible par $3$.", True,
               [r"$9 = 3 \times 3$ : un multiple de $9$ est aussi un multiple de $3$.",
                r"Par exemple ${{eval:9*k}} = 9 \times {{k}} = 3 \times {{eval:3*k}}$."],
               r"$9$ est-il un multiple de $3$ ?", [('k', '3..30')]),
     vrai_faux(r"${{N}}$ est divisible par $3$, donc ${{N}}$ est divisible par $9$.", False,
               [r"La somme des chiffres de ${{N}}$ est divisible par $3$, mais pas par $9$.",
                r"${{N}} = 3 \times {{k}}$ n'est pas un multiple de $9$."],
               r"Calcule la somme des chiffres de ${{N}}$.",
               [('k', '34..300'), ('N', 'eval:3*k')], ['mod(k,3)!=0']),
     vrai_faux(r"${{N}}$ se termine par $3$, donc ${{N}}$ est divisible par $3$.", False,
               [r"Pour $3$, on ne regarde pas le dernier chiffre mais la somme des chiffres.",
                r"La somme des chiffres de ${{N}}$ n'est pas divisible par $3$ : ${{N}}$ ne l'est pas."],
               r"Quel critère sert pour la division par $3$ ?",
               [('q', '2..99'), ('N', 'eval:10*q+3')], ['mod(N,3)!=0']),
     vrai_faux(r"La somme des chiffres d'un nombre est $27$, donc ce nombre est divisible par $9$.", True,
               [r"$27 = 9 \times 3$ : la somme des chiffres est divisible par $9$, le nombre aussi.",
                r"Par exemple $999$ : $9 + 9 + 9 = 27$ et $999 = 9 \times 111$."],
               r"$27$ est-il divisible par $9$ ?")],
    specs_vf(0, True, {'k': 12}) + specs_vf(1, False, {'k': 50}) + specs_vf(2, False, {'q': 4})
    + specs_vf(3, True),
    "Vrai ou faux : par 9 ⇒ par 3 ; par 3 ⇏ par 9 ; dernier chiffre 3 ; somme des chiffres 27",
    intent='course'))

M5_STEPS_S = [r"Pour $3$ et pour $9$, on additionne les chiffres du nombre et on regarde si la somme est"
              r" divisible.",
              r"Le dernier chiffre ne suffit que pour $2$, $5$ et $10$."]
M5_STEPS_U = [r"Pour $5$, on regarde le chiffre des unités : $0$ ou $5$.",
              r"La somme des chiffres sert pour $3$ et pour $9$."]
M5_PIEGES = [r"Son premier chiffre.", r"Son nombre de chiffres."]
ajouter('14-M5-methode-quel-critere-regarder', modele(
    'Méthode : quel critère de divisibilité regarder ?', '5-010', N_CR,
    [choix(r"Pour savoir si ${{N}}$ est divisible par $3$, que regardes-tu ?", r"La somme de ses chiffres.",
           [r"Son chiffre des unités."] + M5_PIEGES, M5_STEPS_S, r"Le critère par $3$ porte sur tous les"
           r" chiffres.", [('N', '1000..9999')]),
     choix(r"Pour savoir si ${{N}}$ est divisible par $9$, que regardes-tu ?", r"La somme de ses chiffres.",
           [r"Son chiffre des unités."] + M5_PIEGES, M5_STEPS_S, r"Le critère par $9$ porte sur tous les"
           r" chiffres.", [('N', '1000..9999')]),
     choix(r"Pour savoir si ${{N}}$ est divisible par $5$, que regardes-tu ?", r"Son chiffre des unités.",
           [r"La somme de ses chiffres."] + M5_PIEGES, M5_STEPS_U, r"Comment se terminent les nombres de"
           r" la table de $5$ ?", [('N', '1000..9999')])],
    specs_choix(0, 'somme des chiffres', ['unités', 'premier chiffre', 'nombre de chiffres'], {'N': 4518})
    + specs_choix(1, 'somme des chiffres', ['unités', 'premier chiffre', 'nombre de chiffres'],
                  {'N': 7281})
    + specs_choix(2, 'chiffre des unités', ['somme', 'premier chiffre', 'nombre de chiffres'],
                  {'N': 3475}),
    "Choix : quel critère regarder pour 3, 9 (somme des chiffres) et 5 (chiffre des unités)",
    intent='method'))

M6_ETAPES = [r"Additionner les chiffres du nombre.",
             r"Regarder si la somme est divisible par ${{p}}$ ; si elle est grande, recommencer avec ses"
             r" chiffres.",
             r"Conclure : le nombre est divisible par ${{p}}$ si, et seulement si, la somme l'est."]
ajouter('15-M6-methode-etapes-critere-3-ou-9', modele(
    'Méthode : les étapes du critère par 3 ou par 9', '5-119', N_CR,
    [ranger(r"Pour savoir si ${{N}}$ est divisible par ${{p}}$, range les étapes dans l'ordre.",
            M6_ETAPES,
            [r"On additionne les chiffres de ${{N}}$.",
             r"On regarde si cette somme est divisible par ${{p}}$.",
             r"On conclut pour ${{N}}$ : même réponse que pour la somme."],
            r"Que fait-on avec les chiffres du nombre ?", [('p', '3'), ('N', '10000..99999')]),
     ranger(r"Pour savoir si ${{N}}$ est divisible par ${{p}}$, range les étapes dans l'ordre.",
            M6_ETAPES,
            [r"On additionne les chiffres de ${{N}}$.",
             r"On regarde si cette somme est divisible par ${{p}}$.",
             r"On conclut pour ${{N}}$ : même réponse que pour la somme."],
            r"Que fait-on avec les chiffres du nombre ?", [('p', '9'), ('N', '10000..99999')])],
    [], "Étapes à ranger du critère par 3 ou par 9 : additionner les chiffres, tester la somme, conclure",
    intent='method', delay=45))

# A4 : c = chiffre caché. Erreurs v0 (par 9) : les deux chiffres qui donnent une somme multiple de 3
# mais pas de 9 (c + 3 et c + 6, ramenés entre 0 et 9) ; la somme des chiffres connus.
C3P = '{{eval:c+3-9*floor((c+3)/10)}}'
C6P = '{{eval:c+6-9*floor((c+6)/10)}}'
ajouter('16-A4-chiffre-manquant-divisible', modele(
    'Le chiffre manquant pour être divisible', '5-119', N_CR,
    [saisie(r"Pour que ${{a}}\square{{b}}$ soit divisible par $9$, le chiffre caché $\square$ est $?$.",
            '{{c}}',
            [E(C3P, r"Avec ce chiffre, la somme des chiffres est divisible par $3$, mais pas par $9$.",
               'divisible par 3 seulement (+3)'),
             E(C6P, r"Avec ce chiffre, la somme des chiffres est divisible par $3$, mais pas par $9$.",
               'divisible par 3 seulement (+6)'),
             E('{{eval:a+b}}', r"${{eval:a+b}}$ est la somme des chiffres connus ; on cherche le chiffre"
               r" à ajouter pour que la somme soit dans la table de $9$.", 'somme des chiffres connus')],
            [r"Somme des chiffres : ${{a}} + \square + {{b}} = {{eval:a+b}} + \square$.",
             r"Elle doit être dans la table de $9$ : ${{eval:a+b}} + {{c}} = {{eval:a+b+c}}$.",
             r"Le chiffre caché est $" + SOL + r"{ {{c}} }$ : ${{a}}{{c}}{{b}}$ est divisible par $9$."],
            r"Additionne les chiffres connus : que faut-il ajouter pour arriver dans la table de $9$ ?",
            [('a', '1..9'), ('b', '0..9'), ('c', 'eval:mod(18-a-b,9)')],
            ['c>=1', 'c<=8', 'a+b!=c', 'a+b!=' + C3P[7:-2], 'a+b!=' + C6P[7:-2]]),
     saisie(r"Le plus petit chiffre $\square$ pour que ${{a}}\square{{b}}$ soit divisible par $3$ est $?$.",
            '{{c}}',
            [E('{{eval:c+3}}', r"Ce chiffre convient aussi, mais il y en a un plus petit.",
               'un autre chiffre qui convient (+3)'),
             E('{{eval:c+6}}', r"Ce chiffre convient aussi, mais il y en a de plus petits.",
               'un autre chiffre qui convient (+6)'),
             E('{{eval:a+b}}', r"${{eval:a+b}}$ est la somme des chiffres connus ; on cherche le chiffre"
               r" à ajouter pour que la somme soit dans la table de $3$.", 'somme des chiffres connus')],
            [r"Somme des chiffres : ${{a}} + \square + {{b}} = {{eval:a+b}} + \square$.",
             r"Chiffres qui conviennent : ${{c}}$, ${{eval:c+3}}$, ${{eval:c+6}}${{if:c==0| et $9$|}}.",
             r"Le plus petit est $" + SOL + r"{ {{c}} }$."],
            r"Additionne les chiffres connus : que faut-il ajouter pour arriver dans la table de $3$ ?",
            [('a', '1..9'), ('b', '0..9'), ('c', 'eval:mod(9-a-b,3)')],
            ['a+b!=c+3', 'a+b!=c+6'])],
    [], "Chiffre caché pour être divisible par 9 (unique), plus petit chiffre pour être divisible par 3 ;"
    " erreurs prévues : autres chiffres, somme des chiffres connus", instruction='Complète.'))

A5_CHOIX = '\n\n```choix\nplusieurs: oui\nmelanger: non\n- $2$\n- $3$\n- $5$\n- $9$\n- $10$\n```'
ajouter('17-A5-par-quels-nombres-divisible', modele(
    'Par quels nombres est-il divisible ?', '5-010', N_CR,
    [tirage({'statement': r"Coche les nombres par lesquels ${{N}}$ est divisible." + A5_CHOIX,
             'blanks': [{'expectedAnswer': '1'}],
             'correction': {'steps': [
                 r"${{N}}$ se termine par ${{eval:mod(N,10)}}$ : pas divisible par $2$, ni par $5$, ni par $10$.",
                 r"Somme des chiffres : ${{s}}$, divisible par $3$ mais pas par $9$.",
                 r"${{N}}$ est divisible par $" + SOL + r"{3}$ seulement."]},
             'hint': r"Regarde le chiffre des unités, puis la somme des chiffres."},
            [('k', '34..3333'), ('N', 'eval:3*k'),
             ('s', 'eval:mod(N,10)+mod(floor(N/10),10)+mod(floor(N/100),10)+floor(N/1000)')],
            ['mod(N,2)!=0', 'mod(N,5)!=0', 'mod(N,9)!=0']),
     tirage({'statement': r"Coche les nombres par lesquels ${{N}}$ est divisible." + A5_CHOIX,
             'blanks': [{'expectedAnswer': '0;1;3'}],
             'correction': {'steps': [
                 r"${{N}}$ se termine par ${{eval:mod(N,10)}}$ : divisible par $2$, pas par $5$ ni par $10$.",
                 r"Somme des chiffres : ${{s}}$, divisible par $9$, donc aussi par $3$.",
                 r"${{N}}$ est divisible par $" + SOL + r"{2}$, $" + SOL + r"{3}$ et $" + SOL + r"{9}$."]},
             'hint': r"Regarde le chiffre des unités, puis la somme des chiffres."},
            [('k', '6..555'), ('N', 'eval:18*k'),
             ('s', 'eval:mod(N,10)+mod(floor(N/10),10)+mod(floor(N/100),10)+floor(N/1000)')],
            ['mod(N,5)!=0'])],
    [spec('Par 3 seulement', 0, '1', 'correct', {'k': 41}),
     spec('Erreur : 9 coché en plus', 0, '1;3', 'incorrect', {'k': 41}),
     spec('Erreur : 3 non coché', 0, '0', 'incorrect', {'k': 41}),
     spec('Par 2, 3 et 9', 1, '0;1;3', 'correct', {'k': 7}),
     spec('Erreur : 9 oublié', 1, '0;1', 'unoptimal_form', {'k': 7})],
    "Choix multiple parmi 2, 3, 5, 9, 10 : nombre divisible par 3 seulement, puis par 2, 3 et 9",
    delay=45))


# =============================================================================================
# Specs des saisies et des étapes à ranger ; contrôles ; écriture
# =============================================================================================

SPECS_SAISIES = {
    '05-A1': [{'d': 7, 'k': 8}, {'d': 13, 'k': 12}],
    '06-A2': [{'d': 7, 'q': 8, 'r': 4}, {'d': 9, 'q': 11, 'r': 2}],
    '09-A3': [{'n': 28}, {'n': 42}, {'n': 36}],
    '10-P1': [{'d': 6, 'k': 4}, {'n': 18}],
    '11-P2': [{'g': 2, 'u': 3, 'v': 5}, {'g': 4, 'u': 2, 'v': 5}],
    '16-A4': [{'a': 4, 'b': 8}, {'a': 5, 'b': 7}],
}

ORDRES = {'07-M3': {0: (['3', '0', '1', '2'], {'n': 36})},
          '15-M6': {0: (['2', '0', '1'], {'N': 78921}), 1: (['2', '0', '1'], {'N': 78921})}}


def poser_specs():
    for nom, m in MODELES:
        cle = nom[:5]
        if cle in SPECS_SAISIES:
            m['testSpecs'] = sum((specs_saisie(vi, m['variations'][vi], base)
                                  for vi, base in enumerate(SPECS_SAISIES[cle])), [])
        if cle in ORDRES:
            m['testSpecs'] = sum((specs_ranger(vi, o, v) for vi, (o, v) in ORDRES[cle].items() if o), [])


def controles():
    total = 0
    for nom, m in MODELES:
        for vi, v in enumerate(m['variations']):
            for d in v.get('variables', []):
                assert d['name'] not in ('e', 'i'), (nom, d['name'])
            n_tirages = 0
            for env in tirages(v):
                n_tirages += 1
                for b in v.get('blanks', []):
                    if 'expectedErrors' not in b:
                        continue
                    juste = valeur(b['expectedAnswer'], env)
                    assert 0 <= juste < 1000, (nom, vi, env, juste)
                    fmt(juste)
                    erreurs = [valeur(e['answer'], env) for e in b['expectedErrors']]
                    for x in erreurs:
                        fmt(x)
                    assert all(x != juste for x in erreurs), (nom, vi, env, juste, erreurs)
                    assert len(set(erreurs)) == len(erreurs), (nom, vi, env, erreurs)
                    total += 1
            assert n_tirages > 0, (nom, vi, 'aucun tirage')
            if any('expectedErrors' in b for b in v.get('blanks', [])):
                print(f'  {nom} v{vi} : {n_tirages} tirages vérifiés')
    print('cases vérifiées (toutes les saisies, tous les tirages) :', total)


def controles_metier():
    """Vérités mathématiques des tirages (diviseurs comptés, chiffre caché, A5)."""
    def nb_div(n):
        return sum(1 for k in range(1, n + 1) if n % k == 0)
    for nom, m in MODELES:
        for vi, v in enumerate(m['variations']):
            for env in tirages(v):
                if nom.startswith('09-A3'):
                    assert nb_div(int(env['n'])) == int(env['D']), (nom, env)
                    if vi == 2:
                        assert env['r'] * env['r'] == env['n'], env
                if nom.startswith('10-P1') and vi == 1:
                    assert nb_div(int(env['n'])) == 6, env
                if nom.startswith('16-A4'):
                    a, b, c = int(env['a']), int(env['b']), int(env['c'])
                    p = 9 if vi == 0 else 3
                    ok = [x for x in range(10) if (a + x + b) % p == 0]
                    assert (ok == [c]) if vi == 0 else (min(ok) == c), (nom, env, ok)
                if nom.startswith('17-A5'):
                    n = int(env['N'])
                    attendu = ';'.join(str(i) for i, p in enumerate([2, 3, 5, 9, 10]) if n % p == 0)
                    assert attendu == v['blanks'][0]['expectedAnswer'], (env, attendu)
                    assert env['s'] == sum(int(ch) for ch in str(n)), env
                if nom.startswith('11-P2'):
                    if vi == 0:
                        a, b = int(env['a']), int(env['b'])
                        assert int(env['m']) == a * b // math.gcd(a, b), env
                    else:
                        assert int(env['g']) == math.gcd(int(env['x']), int(env['y'])), env
    print('contrôles métier : OK')


def sans_barre(x):
    if isinstance(x, str):
        return x.replace("\\'", "'").replace('\\n', '\n')
    if isinstance(x, list):
        return [sans_barre(y) for y in x]
    if isinstance(x, dict):
        return {k: sans_barre(v) for k, v in x.items()}
    return x


def ecrire(nom, m):
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
    ancien = json.load(open(chemin, encoding='utf-8')) if os.path.exists(chemin) else {}
    if 'id' in ancien:
        m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


if __name__ == '__main__':
    MODELES[:] = [(n, sans_barre(m)) for n, m in MODELES]
    controles()
    controles_metier()
    poser_specs()
    assert len(MODELES) == 17, len(MODELES)
    for nom, m in MODELES:
        ecrire(nom, m)
    print(len(MODELES), 'modèles écrits dans', DOSSIER)
