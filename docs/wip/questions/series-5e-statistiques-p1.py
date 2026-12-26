"""Écrit les 9 modèles neufs de la partie 1 « Effectifs, fréquences et moyenne » du chantier
series-5e-statistiques (5e, « Résumer des données et prévoir le hasard ») dans le dossier donné
(scripts/questions/5e-series-statistiques), préfixes 01 à 09.

Phase 0 validée par David le 2026-12-21 : docs/wip/series-5e-statistiques-progress.md, section
« Lot des modèles : phase 0 » (C1, C2, M1, P1, P2, C3, C4, M2, P3). Détail des variations :
docs/wip/questions/series-5e-statistiques-composition.py.

Formes :
- Cours : cartes à retourner (C1, C3 : `courseCard`, modèles à part, non évaluables) et vrai/faux
  (C2, C4 : `melanger: non`, Vrai = 0, Faux = 1). Intention `course`.
- Méthodes (M1, M2) : choix SIMPLE de la démarche, sans calcul (bonne proposition écrite en premier,
  index 0, options mélangées). Intention `method`. Le piège de chaque option est dit dans la correction.
- Problèmes : P1 (deux pourcentages à saisir, puis un choix nommé, non mélangé), P2 (effectif et
  pourcentage d'une réponse, 20 réponses brutes fixées par variation, la réponse demandée tirée),
  P3 (une case). Trois erreurs prévues par case à saisie ; le choix n'en reçoit pas.
Une erreur prévue est reconnue PAR SA VALEUR : le contrôle compare des valeurs, sur TOUS les tirages
(variables, conditions et `{{if}}` tels qu'écrits dans le modèle) : aucune erreur égale à la bonne
réponse, aucune égale à une autre de sa case ; toutes positives, décimales courtes, < 10 000.
Un coup de pouce par variation, qui ne donne jamais la réponse. Jamais `courseQuestion`.
Variables : jamais `e` ni `i`.

Rangement : 5-134 → « Statistiques > Représenter des données > effectifs et fréquences » ;
5-075 → « Statistiques > Représenter des données » ; 5-080, 5-139 → « Statistiques > Indicateurs > moyenne ».

Usage : python3 docs/wip/questions/series-5e-statistiques-p1.py scripts/questions/5e-series-statistiques
"""
import json
import math
import os
import random
import re
import sys
from fractions import Fraction

DOSSIER = sys.argv[1] if __name__ == '__main__' else None

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_EF = 'Statistiques > Représenter des données > effectifs et fréquences'
N_RD = 'Statistiques > Représenter des données'
N_MOY = 'Statistiques > Indicateurs > moyenne'
SOL = r'\textcolor{{{color:primary}}}'


# ---------------------------------------------------------------------------------------------
# Évaluer les textes du modèle ({{v}}, {{eval:…}}, {{if:cond|oui|non}}) tels qu'écrits
# ---------------------------------------------------------------------------------------------

GLOBALS = {'mod': lambda a, b: a % b, 'abs': abs, 'min': min, 'max': max,
           'floor': lambda a: math.floor(a), '__builtins__': {}}


def _py(expr):
    return expr.replace('^', '**').replace('&&', ' and ')


def valeur_expr(expr, env):
    return Fraction(eval(_py(expr), GLOBALS, dict(env)))


def decimal_fini(x):
    d = Fraction(x).denominator
    for p in (2, 5):
        while d % p == 0:
            d //= p
    return d == 1


def fmt(x, virgule=False):
    x = Fraction(x)
    assert decimal_fini(x), x
    signe = '-' if x < 0 else ''
    x = abs(x)
    ent = x.numerator // x.denominator
    reste = x - ent
    if reste == 0:
        return signe + str(ent)
    dec = ''
    while reste:
        reste *= 10
        dec += str(reste.numerator // reste.denominator)
        reste -= reste.numerator // reste.denominator
    return signe + str(ent) + (',' if virgule else '.') + dec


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


def resoudre(texte, env, virgule=False):
    out, i = '', 0
    while i < len(texte):
        if texte.startswith('{{', i):
            j = _fin_accolades(texte, i)
            corps = texte[i + 2:j - 2]
            if corps.startswith('if:'):
                cond, oui, non = _separer(corps[3:])
                vrai = valeur_expr(resoudre(cond, env), env)
                out += resoudre(oui if vrai else non, env, virgule)
            elif corps.startswith('eval:'):
                out += fmt(valeur_expr(resoudre(corps[5:].split(';')[0], env), env), virgule)
            elif corps.startswith('color:') or corps.startswith('solution:'):
                out += texte[i:j]
            else:
                out += fmt(env[corps], virgule)
            i = j
        else:
            out += texte[i]
            i += 1
    return out


def valeur(texte, env):
    return Fraction(resoudre(texte, env))


def _plage(expr, env):
    expr = resoudre(expr, env) if expr.startswith('{{if:') else expr
    if expr.startswith('eval:'):
        return [valeur_expr(resoudre(expr[5:].split(';')[0], env), env)]
    if '|' in expr:
        return [Fraction(x) for x in expr.split('|')]
    if '..' in expr:
        lo, hi = expr.split('..')
        lo, hi = valeur(lo, env), valeur(hi, env)
        assert lo.denominator == 1 and hi.denominator == 1, expr
        return [Fraction(k) for k in range(int(lo), int(hi) + 1)]
    return [valeur(expr, env)]


def tirages(variation):
    variables = [(d['name'], d['expression']) for d in variation.get('variables', [])]
    conditions = variation.get('conditions', [])

    def suite(k, env):
        if k == len(variables):
            if all(valeur_expr(resoudre(c, env), env) for c in conditions):
                yield dict(env)
            return
        nom, expr = variables[k]
        for v in _plage(expr, env):
            env[nom] = v
            yield from suite(k + 1, env)
        env.pop(nom, None)
    yield from suite(0, {})


def env_spec(variation, base):
    env = {}
    for d in variation.get('variables', []):
        n, expr = d['name'], d['expression']
        if n in base:
            env[n] = Fraction(base[n])
        else:
            p = _plage(expr, env)
            assert len(p) == 1, f'variable tirée {n} absente de la spec'
            env[n] = p[0]
    for c in variation.get('conditions', []):
        assert valeur_expr(resoudre(c, env), env), (c, base)
    return env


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


def modele(title, point, noeud, variations, specs, description, intent=None, carte=False, delay=30):
    opts = {}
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
        v['variables'] = [{'name': n, 'expression': x} for n, x in variables]
    if conditions:
        v['conditions'] = list(conditions)
    return v


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix simple, mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + o + '\n' for o in [bonne] + autres) + '```'
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps},
                   'hint': hint}, variables, conditions)


def vrai_faux(affirmation, vrai, steps, hint, variables=None, conditions=None):
    return tirage({'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
                   'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
                   'hint': hint}, variables, conditions)


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def saisie(enonce, cases, steps, hint, variables=None, conditions=None, choix_final=None):
    """`cases` = [(réponse juste, [E(…)])] dans l'ordre des cases ; `choix_final` = (options, réponse)
    pour un choix nommé non mélangé à la fin de l'énoncé."""
    blanks = [{'expectedAnswer': j, 'expectedErrors': errs} for j, errs in cases]
    if choix_final:
        options, rep = choix_final
        enonce += '\n\n```choix\nmelanger: non\n' + ''.join('- ' + o + '\n' for o in options) + '```'
        blanks.append({'expectedAnswer': rep})
    return tirage({'statement': enonce, 'variables': [], 'conditions': [], 'blanks': blanks,
                   'correction': {'steps': steps}, 'hint': hint}, variables, conditions)


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


# Messages tels que le juge les rend (« obtenu » de question:specs), quand il les réécrit
MESSAGES_OBTENUS = {}


def specs_saisie(vi, variation, base):
    """Réponse juste (toutes les cases), chaque erreur prévue dans sa case (les autres justes) ; un
    choix final faux en plus."""
    env = env_spec(variation, base)
    blanks = variation['blanks']
    justes = [resoudre(b['expectedAnswer'], env, True) for b in blanks]
    out = [spec('Réponse juste : ' + ' ; '.join(justes), vi, justes, 'correct', base)]
    for k, b in enumerate(blanks):
        for err in b.get('expectedErrors', []):
            reps = list(justes)
            reps[k] = resoudre(err['answer'], env, True)
            msg = resoudre(err['message'], env, True)
            msg = MESSAGES_OBTENUS.get(msg, msg)
            out.append(spec('Erreur prévue : ' + err['label'], vi, reps, 'incorrect', base, msg))
        if 'expectedErrors' not in b:
            reps = list(justes)
            reps[k] = '1' if justes[k] == '0' else '0'
            out.append(spec('Erreur : autre choix', vi, reps, 'incorrect', base))
    return out


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# =============================================================================================
# 1. Effectifs et fréquences (5-134)
# =============================================================================================

VERSO_C1 = [
    r"L'**effectif** d'une valeur est le nombre de fois où elle apparaît dans la série ; l'**effectif"
    r" total** est le nombre de données.",
    r"La **fréquence** d'une valeur est son effectif divisé par l'effectif total : un nombre compris"
    r" entre $0$ et $1$.",
    r"Elle s'écrit en fraction, en écriture décimale ou en pourcentage : $6$ élèves sur $24$, c'est"
    r" $\frac{6}{24} = \frac{1}{4} = 0{,}25 = 25~\%$.",
    r"La somme des fréquences de toutes les valeurs vaut $1$, c'est-à-dire $100~\%$."]
ajouter('01-C1-carte-effectif-et-frequence', modele(
    'Carte : effectif et fréquence', '5-134', N_EF,
    [carte_v(r"Qu'appelle-t-on l'effectif et la fréquence d'une valeur ?", VERSO_C1,
             r"Par quoi divise-t-on l'effectif d'une valeur pour obtenir sa fréquence ?")],
    [], "Carte de cours : effectif, effectif total ; fréquence = effectif ÷ effectif total, entre 0 et 1 ;"
    " fraction, décimal ou pourcentage (6 sur 24 = 1/4 = 0,25 = 25 %) ; somme des fréquences = 1",
    intent='course', carte=True))

ajouter('02-C2-vrai-faux-frequences', modele(
    'Cours : vrai ou faux sur les fréquences', '5-134', N_EF,
    [vrai_faux(r"Une fréquence peut valoir $1{,}5$.", False,
               [r"Une fréquence est l'effectif d'une valeur divisé par l'effectif total.",
                r"L'effectif d'une valeur ne dépasse jamais l'effectif total : une fréquence est comprise"
                r" entre $0$ et $1$."],
               r"L'effectif d'une valeur peut-il dépasser l'effectif total ?"),
     vrai_faux(r"$\frac{1}{4}$, $0{,}25$ et $25~\%$ sont la même fréquence.", True,
               [r"$1 \div 4 = 0{,}25$ et $\frac{1}{4} = \frac{25}{100}$, c'est-à-dire $25~\%$ : ce sont trois"
                r" écritures du même nombre."],
               r"Calcule $1 \div 4$."),
     vrai_faux(r"La somme des fréquences de toutes les valeurs d'une série vaut $1$.", True,
               [r"Les effectifs de toutes les valeurs s'ajoutent en l'effectif total : divisée par l'effectif"
                r" total, leur somme donne $1$, c'est-à-dire $100~\%$.",
                r"Par exemple : $\frac{6}{24} + \frac{10}{24} + \frac{8}{24} = \frac{24}{24} = 1$."],
               r"Que vaut la somme des effectifs de toutes les valeurs ?"),
     vrai_faux(r"En 5e A, $15$ élèves sur $30$ viennent à vélo ; en 5e B, $12$ élèves sur $20$. La fréquence"
               r" des élèves qui viennent à vélo est plus grande en 5e A, puisque $15 > 12$.", False,
               [r"5e A : $\frac{15}{30} = 0{,}5$, soit $50~\%$ ; 5e B : $\frac{12}{20} = 0{,}6$, soit $60~\%$.",
                r"La fréquence est plus grande en 5e B. Les deux classes n'ont pas le même nombre d'élèves : on"
                r" compare les fréquences, pas les effectifs."],
               r"Calcule la fréquence dans chaque classe.")],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True) + specs_vf(3, False),
    "Vrai ou faux : une fréquence peut valoir 1,5 (faux) ; 1/4, 0,25 et 25 % (vrai) ; somme des fréquences"
    " = 1 (vrai) ; plus grand effectif donc plus grande fréquence, classes de tailles différentes (faux)",
    intent='course', delay=20))

ajouter('03-M1-methode-calculer-une-frequence', modele(
    'Méthode : calculer une fréquence', '5-134', N_EF,
    [choix(r"Dans une classe de $25$ élèves, $8$ viennent à pied. Pour calculer la fréquence des élèves qui"
           r" viennent à pied, on divise…",
           r"$8$ par $25$",
           [r"$25$ par $8$", r"$8$ par $100$", r"$8$ par $17$"],
           [r"Fréquence = effectif $\div$ effectif total : $8 \div 25 = \frac{8}{25}$, soit $0{,}32$.",
            r"$25 \div 8$ renverse la division et dépasse $1$ ; diviser par $100$ supposerait $100$ élèves ;"
            r" $17$ est le nombre d'élèves qui ne viennent pas à pied, pas l'effectif total."],
           r"La fréquence est la part de quoi, dans quoi ?"),
     choix(r"Pour écrire la fréquence $\frac{3}{20}$ en pourcentage, on…",
           r"cherche la fraction égale de dénominateur $100$",
           [r"écrit $3~\%$", r"écrit $20~\%$", r"calcule $20 \div 3$"],
           [r"Un pourcentage est une fraction de dénominateur $100$ : $\frac{3}{20} = \frac{3 \times 5}{20"
            r" \times 5} = \frac{15}{100}$, soit $15~\%$.",
            r"$3~\%$ serait $3$ sur $100$, pas $3$ sur $20$ ; $20~\%$ recopie l'effectif total ; $20 \div 3$"
            r" renverse la fraction."],
           r"Que veut dire « pour cent » ?"),
     choix(r"En 5e A, $12$ élèves sur $30$ font du théâtre ; en 5e B, $10$ élèves sur $20$. Pour savoir dans"
           r" quelle classe la part des élèves qui font du théâtre est la plus grande, on compare…",
           r"les fréquences des deux classes",
           [r"les effectifs $12$ et $10$", r"les effectifs totaux $30$ et $20$",
            r"les nombres d'élèves qui ne font pas de théâtre"],
           [r"Les deux classes n'ont pas le même nombre d'élèves : on compare les fréquences."
            r" $\frac{12}{30} = 0{,}4$, soit $40~\%$ ; $\frac{10}{20} = 0{,}5$, soit $50~\%$ : la part est"
            r" la plus grande en 5e B, même si la 5e A compte plus d'élèves qui font du théâtre.",
            r"Les effectifs seuls, les effectifs totaux seuls ou les élèves qui ne font pas de théâtre"
            r" ($18$ et $10$) ne disent rien de la part."],
           r"Les deux classes ont-elles le même nombre d'élèves ?")],
    specs_choix(0, '8 par 25', ['25 par 8', '8 par 100', '8 par 17'])
    + specs_choix(1, 'dénominateur 100', ['3 %', '20 %', '20 ÷ 3'])
    + specs_choix(2, 'les fréquences', ['les effectifs', 'les effectifs totaux', 'les autres']),
    "Choix sans calcul : fréquence = effectif ÷ effectif total (8 par 25) ; 3/20 en pourcentage, fraction de"
    " dénominateur 100 ; comparer deux classes de tailles différentes, par les fréquences",
    intent='method', delay=20))

M_P1_EFF = (r"Tu as écrit l'effectif comme un pourcentage : ${{X}}$ élèves sur ${{T}}$, ce n'est pas ${{X}}$"
            r" sur $100$.")
M_P1_DEC = (r"Tu as calculé la fréquence en écriture décimale : multiplie-la par $100$ pour l'écrire en"
            r" pourcentage.")


def p1_case(x, t, autres):
    m_eff = M_P1_EFF.replace('{{X}}', '{{' + x + '}}').replace('{{T}}', '{{' + t + '}}')
    return ('{{eval:100*' + x + '/' + t + '}}',
            [E('{{' + x + '}}', m_eff, 'effectif pris pour un pourcentage'),
             E('{{eval:' + x + '/' + t + ';d}}', M_P1_DEC, 'fréquence décimale sans × 100'),
             E('{{eval:100-100*' + x + '/' + t + '}}', r"Tu as calculé le pourcentage des élèves qui " + autres
               + '.', 'part des autres')])


P1_CHOIX_V0 = (['en 5e A', 'en 5e B', 'autant dans les deux classes'], '{{if:a*B>b*A|0|1}}')
P1_CHOIX_V1 = (['au collège Nord', 'au collège Sud', 'autant dans les deux collèges'], '{{if:a*B>b*A|0|1}}')
ajouter('04-P1-probleme-comparer-deux-groupes', modele(
    'Problème : comparer deux groupes avec les fréquences', '5-134', N_EF,
    [saisie(r"En 5e A, ${{a}}$ élèves sur ${{A}}$ font du sport en club. En 5e B, ${{b}}$ élèves sur ${{B}}$."
            r"\n\nEn 5e A, $?~\%$ des élèves font du sport en club.\n\nEn 5e B, $?~\%$ des élèves font du"
            r" sport en club.\n\nLa part des élèves qui font du sport en club est la plus grande…",
            [p1_case('a', 'A', 'ne font pas de sport en club'),
             p1_case('b', 'B', 'ne font pas de sport en club')],
            [r"5e A : $\frac{{{a}}}{{{A}}} = \frac{{{eval:100*a/A}}}{100}$, soit $" + SOL
             + r"{ {{eval:100*a/A}}~\% }$.",
             r"5e B : $\frac{{{b}}}{{{B}}} = \frac{{{eval:100*b/B}}}{100}$, soit $" + SOL
             + r"{ {{eval:100*b/B}}~\% }$.",
             r"La part est la plus grande $" + SOL
             + r"{\text{en 5e {{if:a*B>b*A|A|B}}}}$. Les classes n'ont pas le même nombre d'élèves : on compare"
             r" les pourcentages, pas les effectifs."],
            r"Écris chaque part comme une fraction de dénominateur $100$.",
            [('A', '20|25'), ('B', 'eval:45-A'), ('a', '3..9'), ('b', '3..12')],
            ['2*b<B', 'a*B!=b*A'], P1_CHOIX_V0),
     saisie(r"Au collège Nord, ${{a}}$ élèves sur ${{A}}$ sont demi-pensionnaires. Au collège Sud, ${{b}}$"
            r" élèves sur ${{B}}$.\n\nAu collège Nord, $?~\%$ des élèves sont demi-pensionnaires.\n\nAu"
            r" collège Sud, $?~\%$ des élèves sont demi-pensionnaires.\n\nLa part des élèves"
            r" demi-pensionnaires est la plus grande…",
            [p1_case('a', 'A', 'ne sont pas demi-pensionnaires'),
             p1_case('b', 'B', 'ne sont pas demi-pensionnaires')],
            [r"Nord : $\frac{{{a}}}{{{A}}} = \frac{{{pa}}}{100}$, soit $" + SOL + r"{ {{pa}}~\% }$.",
             r"Sud : $\frac{{{b}}}{{{B}}} = \frac{{{pb}}}{100}$, soit $" + SOL + r"{ {{pb}}~\% }$.",
             r"La part est la plus grande $" + SOL + r"{\text{au collège {{if:a*B>b*A|Nord|Sud}}}}$."
             r" {{if:a*B>b*A|Le collège Sud compte pourtant plus de demi-pensionnaires : les deux collèges n'ont"
             r" pas le même nombre d'élèves, on compare les pourcentages, pas les effectifs.|Les deux collèges"
             r" n'ont pas le même nombre d'élèves : on compare les pourcentages, pas les effectifs.}}"],
            r"Écris chaque part comme une fraction de dénominateur $100$.",
            [('A', '200|300|400|500'), ('B', '200|300|400|500'), ('pa', '30..80'), ('pb', '30..80'),
             ('a', 'eval:pa*A/100'), ('b', 'eval:pb*B/100')],
            ['A!=B', 'pa!=pb', 'pa!=50', 'pb!=50', 'b>a'], P1_CHOIX_V1)],
    [], "Comparer deux groupes de tailles différentes : sport en club en 5e A et 5e B (20 et 25 élèves),"
    " demi-pensionnaires de deux collèges (200 à 500 élèves) ; deux pourcentages puis la plus grande part ;"
    " erreurs prévues : effectif pris pour un pourcentage, fréquence décimale sans × 100, part des autres",
    delay=60))


# P2 : 20 réponses brutes fixées par variation ; la réponse demandée est tirée (k)
def _liste(comptes, graine):
    mots = [m for m, n in comptes for _ in range(n)]
    assert len(mots) == 20
    random.Random(graine).shuffle(mots)
    return mots


P2_COULEURS = [('rouge', 7), ('bleu', 5), ('vert', 6), ('jaune', 2)]
P2_FRUITS = [('pomme', 4), ('banane', 7), ('fraise', 6), ('orange', 3)]
LISTES_P2 = {0: (P2_COULEURS, _liste(P2_COULEURS, 51)), 1: (P2_FRUITS, _liste(P2_FRUITS, 52))}


def _selon_k(valeurs):
    """`{{if:k==1|v1|{{if:k==2|v2|…}}}}`."""
    s = valeurs[-1]
    for j in range(len(valeurs) - 1, 0, -1):
        s = '{{if:k==' + str(j) + '|' + valeurs[j - 1] + '|' + s + '}}'
    return s


def p2_var(comptes, mots, contexte):
    nom = _selon_k([m for m, _ in comptes])
    return saisie(contexte + r"\n\n" + ', '.join(mots) + r".\n\nL'effectif de la réponse « " + nom
                  + r" » est $?$.\n\nSa fréquence est $?~\%$.",
                  [('{{n}}',
                    [E('{{eval:n-1}}', r"Il en manque une : recompte les réponses « " + nom + r" » en les barrant"
                       r" une à une.", 'une réponse oubliée'),
                     E('{{eval:n+1}}', r"Tu en as une de trop : une réponse a été comptée deux fois. Barre chaque"
                       r" réponse déjà comptée.", 'une réponse comptée deux fois'),
                     E('{{eval:20-n}}', r"${{eval:20-n}}$, c'est le nombre de réponses qui ne sont pas « " + nom
                       + r" ».", '20 − effectif')]),
                   ('{{eval:5*n}}',
                    [E('{{n}}', r"Tu as écrit l'effectif comme un pourcentage : ${{n}}$ réponses sur $20$, ce n'est"
                       r" pas ${{n}}$ sur $100$.", 'effectif écrit en %'),
                     E('{{eval:n/20;d}}', M_P1_DEC, 'fréquence décimale sans × 100'),
                     E('{{eval:100-5*n}}', r"C'est le pourcentage des réponses qui ne sont pas « " + nom + r" ».",
                       'part des autres')])],
                  [r"On compte les réponses « " + nom + r" » en les barrant une à une : il y en a $" + SOL
                   + r"{ {{n}} }$.",
                   r"Il y a $20$ réponses en tout : la fréquence est $\frac{{{n}}}{20} = \frac{{{eval:5*n}}}{100}$,"
                   r" soit $" + SOL + r"{ {{eval:5*n}}~\% }$."],
                  r"Barre les réponses « " + nom + r" » une à une en les comptant.",
                  [('k', '1..4'), ('n', _selon_k([str(c) for _, c in comptes]))])


ajouter('05-P2-probleme-depouiller-une-enquete', modele(
    'Problème : dépouiller une enquête', '5-075', N_RD,
    [p2_var(P2_COULEURS, LISTES_P2[0][1], r"On a demandé à $20$ élèves leur couleur préférée. Voici leurs"
            r" réponses :"),
     p2_var(P2_FRUITS, LISTES_P2[1][1], r"On a demandé à $20$ élèves leur fruit préféré. Voici leurs"
            r" réponses :")],
    [], "Dépouiller une enquête : 20 réponses brutes (couleur préférée, fruit préféré), effectif d'une réponse"
    " tirée puis sa fréquence en pourcentage ; erreurs prévues : une réponse oubliée, comptée deux fois,"
    " 20 − effectif ; effectif écrit en %, fréquence décimale sans × 100, part des autres", delay=60))


# =============================================================================================
# 2. Moyenne (5-080, 5-139)
# =============================================================================================

VERSO_C3 = [
    r"La **moyenne** d'une série est la somme des valeurs divisée par le nombre de valeurs.",
    r"Notes $12$ ; $15$ ; $9$ ; $14$ : $12 + 15 + 9 + 14 = 50$, puis $50 \div 4 = 12{,}5$. La moyenne est"
    r" $12{,}5$.",
    r"La moyenne est comprise entre la plus petite et la plus grande valeur ; elle n'est pas forcément"
    r" l'une des valeurs.",
    r"Une moyenne de $12$ ne veut pas dire que chacun a $12$, mais que le total est le même que si chacun"
    r" avait $12$."]
ajouter('06-C3-carte-la-moyenne', modele(
    "Carte : la moyenne d'une série", '5-080', N_MOY,
    [carte_v(r"Comment calcule-t-on la moyenne d'une série de valeurs ?", VERSO_C3,
             r"Que fait-on de toutes les valeurs, puis par quoi divise-t-on ?")],
    [], "Carte de cours : moyenne = somme des valeurs ÷ nombre de valeurs (12 ; 15 ; 9 ; 14 → 12,5) ; entre"
    " la plus petite et la plus grande valeur ; pas forcément une des valeurs ; même total que si chacun"
    " avait la moyenne", intent='course', carte=True))

ajouter('07-C4-vrai-faux-moyenne', modele(
    'Cours : vrai ou faux sur la moyenne', '5-139', N_MOY,
    [vrai_faux(r"La moyenne de $8$ ; $10$ ; $15$ est la valeur du milieu, $10$.", False,
               [r"$8 + 10 + 15 = 33$, puis $33 \div 3 = 11$ : la moyenne est $11$, pas $10$.",
                r"La valeur du milieu n'est pas la moyenne : on additionne toutes les valeurs, puis on divise"
                r" par leur nombre."],
               r"Additionne les trois valeurs, puis divise."),
     vrai_faux(r"La moyenne de cinq notes peut être plus grande que la plus grande des cinq notes.", False,
               [r"La moyenne est toujours comprise entre la plus petite et la plus grande valeur.",
                r"Par exemple, $8$ ; $10$ ; $11$ ; $13$ ; $18$ : $60 \div 5 = 12$, entre $8$ et $18$. Même si"
                r" les cinq notes valaient $18$, la moyenne serait $18$, pas plus."],
               r"Essaie avec cinq notes de ton choix."),
     vrai_faux(r"Si chaque note d'une série augmente de $1$ point, la moyenne augmente de $1$ point.", True,
               [r"La somme gagne $1$ point par note, et on la divise par le nombre de notes : la moyenne gagne"
                r" $1$ point.",
                r"Par exemple, $8$ ; $10$ ; $15$ ont pour moyenne $33 \div 3 = 11$ ; $9$ ; $11$ ; $16$ ont pour"
                r" moyenne $36 \div 3 = 12$."],
               r"Essaie avec $8$ ; $10$ ; $15$, puis avec $9$ ; $11$ ; $16$.")],
    specs_vf(0, False) + specs_vf(1, False) + specs_vf(2, True),
    "Vrai ou faux : la moyenne de 8 ; 10 ; 15 est la valeur du milieu (faux) ; moyenne plus grande que le"
    " maximum (faux) ; + 1 à chaque note, + 1 à la moyenne (vrai)", intent='course', delay=20))

ajouter('08-M2-methode-calculer-une-moyenne', modele(
    'Méthode : calculer une moyenne', '5-080', N_MOY,
    [choix(r"Pour calculer la moyenne des notes $12$ ; $15$ ; $9$ ; $14$, on…",
           r"additionne les quatre notes, puis on divise la somme par $4$",
           [r"prend la note du milieu",
            r"ajoute la plus petite et la plus grande note, puis on divise par $2$",
            r"additionne les quatre notes, puis on divise la somme par $2$"],
           [r"On additionne toutes les notes, puis on divise par leur nombre : $12 + 15 + 9 + 14 = 50$, et"
            r" $50 \div 4 = 12{,}5$.",
            r"La note du milieu n'est pas la moyenne ; la plus petite et la plus grande seules oublient les"
            r" autres notes ; diviser par $2$ quand il y a quatre notes donne $25$, plus que la plus grande"
            r" note."],
           r"Combien y a-t-il de notes ?"),
     choix(r"Sami a $11$ de moyenne sur trois notes. Il a $15$ à la quatrième note. Sa moyenne…",
           r"augmente",
           [r"baisse", r"ne change pas", r"devient $13$"],
           [r"$15$ est plus grande que la moyenne $11$ : cette note fait monter la moyenne.",
            r"Les trois notes font $3 \times 11 = 33$ points ; avec $15$, $48$ points, et $48 \div 4 = 12$."
            r" Elle ne devient pas $13$ : $\frac{11 + 15}{2} = 13$ oublie que $11$ compte pour trois notes."],
           r"La nouvelle note est-elle au-dessus ou au-dessous de la moyenne ?")],
    specs_choix(0, 'somme ÷ 4', ['note du milieu', '(min + max) ÷ 2', 'somme ÷ 2'])
    + specs_choix(1, 'augmente', ['baisse', 'ne change pas', 'devient 13']),
    "Choix sans calcul : moyenne de 12 ; 15 ; 9 ; 14 = somme ÷ 4 ; une note au-dessus de la moyenne la fait"
    " augmenter (11 de moyenne, puis 15)", intent='method', delay=20))

ajouter('09-P3-probleme-raisonner-avec-une-moyenne', modele(
    'Problème : raisonner avec une moyenne', '5-080', N_MOY,
    [saisie(r"Sami a eu ${{a}}$, ${{b}}$ et ${{c}}$ à ses trois premiers contrôles. Il veut ${{m}}$ de moyenne"
            r" sur les quatre contrôles.\n\nAu quatrième contrôle, il doit avoir $?$.",
            [('{{eval:4*m-a-b-c}}',
              [E('{{q}}', r"Tu as calculé la moyenne des trois premières notes : cherche la note qui donne"
                 r" ${{m}}$ de moyenne sur quatre contrôles.", 'moyenne des trois notes'),
               E('{{m}}', r"Avoir ${{m}}$ au quatrième contrôle ne suffit pas : les trois premières notes ont"
                 r" une moyenne plus basse.", 'la moyenne visée'),
               E('{{eval:4*m}}', r"${{eval:4*m}}$ est le total des quatre notes : enlève encore les trois notes"
                 r" déjà obtenues.", 'total visé sans soustraire')])],
            [r"Pour ${{m}}$ de moyenne sur quatre contrôles, il faut $4 \times {{m}} = {{eval:4*m}}$ points en"
             r" tout.",
             r"Il a déjà ${{a}} + {{b}} + {{c}} = {{eval:a+b+c}}$ points.",
             r"Il lui manque ${{eval:4*m}} - {{eval:a+b+c}} = " + SOL + r"{ {{eval:4*m-a-b-c}} }$ points."],
            r"Combien de points faut-il en tout pour avoir ${{m}}$ de moyenne sur quatre contrôles ?",
            [('q', '9..12'), ('a', '8..16'), ('b', '8..16'), ('c', 'eval:3*q-a-b'),
             ('m', '{{eval:q+1}}..{{eval:q+2}}')],
            ['c>=6', 'c<=18', '4*m-3*q<=20']),
     saisie(r"Les ${{n}}$ joueurs d'une équipe ont marqué en moyenne ${{m}}$ points chacun.\n\nL'équipe a"
            r" marqué $?$ points en tout.",
            [('{{eval:m*n}}',
              [E('{{eval:m+n}}', r"Tu as ajouté le nombre de joueurs : la moyenne est le total divisé par le"
                 r" nombre de joueurs, alors pour retrouver le total, fais l'inverse.", 'm + n'),
               E('{{m}}', r"${{m}}$, c'est la moyenne par joueur : l'équipe compte ${{n}}$ joueurs.", 'm seul'),
               E('{{eval:m*(n-1)}}', r"Tu as compté un joueur de moins : l'équipe en compte ${{n}}$.",
                 'm × (n − 1)')])],
            [r"La moyenne est le total divisé par le nombre de joueurs : le total est la moyenne multipliée"
             r" par le nombre de joueurs.",
             r"${{m}} \times {{n}} = " + SOL + r"{ {{eval:m*n}} }$ points."],
            r"Si chaque joueur avait marqué exactement ${{m}}$ points, combien l'équipe en aurait-elle ?",
            [('n', '4..8'), ('m', '6..15')]),
     saisie(r"Dans une classe, les ${{n}}$ filles ont ${{f}}$ de moyenne en maths, et les ${{n}}$ garçons"
            r" ${{g}}$.\n\nLa moyenne de la classe est $?$.",
            [('{{eval:(f+g)/2;d}}',
              [E('{{eval:f+g}}', r"Tu as ajouté les deux moyennes sans diviser : la moyenne de la classe est"
                 r" comprise entre ${{f}}$ et ${{g}}$.", 'm₁ + m₂'),
               E('{{eval:n*(f+g)}}', r"${{eval:n*(f+g)}}$ est le total des notes de la classe : divise-le par le"
                 r" nombre d'élèves, ${{eval:2*n}}$.", 'total des deux groupes'),
               E('{{eval:g-f}}', r"Tu as calculé l'écart entre les deux moyennes : la moyenne de la classe est"
                 r" comprise entre ${{f}}$ et ${{g}}$.", 'écart m₂ − m₁')])],
            [r"Total des filles : ${{n}} \times {{f}} = {{eval:n*f}}$ ; total des garçons : ${{n}} \times {{g}} ="
             r" {{eval:n*g}}$.",
             r"La classe compte ${{eval:2*n}}$ élèves : $({{eval:n*f}} + {{eval:n*g}}) \div {{eval:2*n}} = "
             + SOL + r"{ {{eval:(f+g)/2;d}} }$.",
             r"Les deux groupes ont la même taille : c'est aussi la moyenne de ${{f}}$ et ${{g}}$."],
            r"Calcule le total des notes de chaque groupe.",
            [('n', '10..15'), ('f', '8..13'), ('g', '{{eval:f+1}}..16')])],
    [], "Raisonner avec une moyenne : note manquante pour une moyenne visée (4m − somme), total d'une équipe"
    " (m × n), moyenne de deux groupes de même taille ; erreurs prévues : moyenne des trois notes, moyenne"
    " visée, total visé ; m + n, m, m × (n − 1) ; m₁ + m₂, total des deux groupes, écart", delay=60))


# =============================================================================================
# Specs des saisies (variables tirées fixées)
# =============================================================================================

SPECS_SAISIES = {
    # v0 : la 5e A a plus d'élèves au club (9 > 8) mais la plus petite part (36 % < 40 %)
    '04-P1': [{'A': 25, 'a': 9, 'b': 8}, {'A': 300, 'B': 500, 'pa': 60, 'pb': 40}],
    '05-P2': [{'k': 1}, {'k': 2}],
    '09-P3': [{'q': 10, 'a': 12, 'b': 8, 'm': 12}, {'n': 5, 'm': 13}, {'n': 12, 'f': 11, 'g': 14}],
}


# =============================================================================================
# Contrôles par script
# =============================================================================================

def controles():
    total = 0
    for nom, m in MODELES:
        for vi, v in enumerate(m['variations']):
            for d in v.get('variables', []):
                assert d['name'] not in ('e', 'i'), (nom, d['name'])
            if not any('expectedErrors' in b for b in v.get('blanks', [])):
                continue
            n_tirages = 0
            for env in tirages(v):
                n_tirages += 1
                for b in v['blanks']:
                    if 'expectedErrors' not in b:
                        assert resoudre(b['expectedAnswer'], env) in ('0', '1', '2'), (nom, vi)
                        continue
                    assert len(b['expectedErrors']) == 3, (nom, vi)
                    juste = valeur(b['expectedAnswer'], env)
                    assert 0 < juste < 10000 and decimal_fini(juste), (nom, vi, env, juste)
                    erreurs = [valeur(e['answer'], env) for e in b['expectedErrors']]
                    for e, x in zip(b['expectedErrors'], erreurs):
                        assert 0 < x < 10000 and decimal_fini(x), (nom, vi, env, e['label'], x)
                        assert len(fmt(x).split('.')[-1]) <= 2 or x.denominator == 1, (nom, vi, x)
                    assert all(x != juste for x in erreurs), (nom, vi, env, juste, erreurs)
                    assert len(set(erreurs)) == len(erreurs), (nom, vi, env, erreurs)
                    total += 1
            assert n_tirages > 0, (nom, vi, 'aucun tirage')
            print(f'  {nom} v{vi} : {n_tirages} tirages')
    print('cases à saisie vérifiées (tous les tirages) :', total)
    return total


def controles_metier():
    """Vérités des tirages et des listes."""
    for nom, m in MODELES:
        cle = nom[:5]
        for vi, v in enumerate(m['variations']):
            for g in tirages(v):
                if cle == '04-P1':
                    for x, t in (('a', 'A'), ('b', 'B')):
                        assert (100 * g[x] / g[t]).denominator == 1 and 0 < g[x] < g[t], g
                    assert g['a'] * g['B'] != g['b'] * g['A'], g
                if cle == '09-P3' and vi == 0:
                    x = 4 * g['m'] - g['a'] - g['b'] - g['c']
                    assert 0 < x <= 20 and 6 <= g['c'] <= 18 and g['q'] < g['m'], g
                    assert (g['a'] + g['b'] + g['c']) / 3 == g['q'], g
                if cle == '09-P3' and vi == 2:
                    assert g['f'] < g['g'], g
    # P2 : l'effectif tiré est celui qu'on compte dans la liste écrite dans l'énoncé, sur chaque tirage
    for vi, (comptes, mots) in LISTES_P2.items():
        v = dict(MODELES)['05-P2-probleme-depouiller-une-enquete']['variations'][vi]
        for g in tirages(v):
            nom = comptes[int(g['k']) - 1][0]
            enonce = resoudre(v['statement'], g)
            liste = enonce.split('\n\n')[1].rstrip('.').split(', ')
            assert len(liste) == 20 and liste == mots, (vi, liste)
            assert liste.count(nom) == g['n'], (vi, nom, g)
            assert '« ' + nom + ' »' in enonce, (vi, nom)
    print('contrôles métier : OK')


def sans_barre(x):
    """`\\n\\n` littéral des chaînes brutes → saut de paragraphe (pas `\\n` seul : il casserait `\\neq`)."""
    if isinstance(x, str):
        assert "\\'" not in x, x
        return x.replace('\\n\\n', '\n\n')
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
    for nom, m in MODELES:
        cle = nom[:5]
        if cle in SPECS_SAISIES:
            m['testSpecs'] = sum((specs_saisie(vi, m['variations'][vi], base)
                                  for vi, base in enumerate(SPECS_SAISIES[cle])), [])
    assert len(MODELES) == 9, len(MODELES)
    for nom, m in MODELES:
        ecrire(nom, m)
    print(len(MODELES), 'modèles écrits dans', DOSSIER)
