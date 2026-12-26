"""Erreurs prévues de 6 modèles publiés repris dans les séries du Logarithme (Tle spé).

Phase 0 validée par David le 2026-12-13 (docs/wip/series-tspe-logarithme-progress.md) : trois vraies
erreurs d'élèves par case sans erreur (deux là où une troisième égalerait la bonne réponse sur un tirage,
ou n'existe pas), et une spec `incorrect` par erreur. Rien d'autre ne change.

Lit l'instantané de prod scripts/questions/tspe-series-logarithme-publies/<id8>.json, écrit
scripts/questions/tspe-series-logarithme-erreurs/<id8>.json. Les messages attendus sont recopiés tels que
le juge les réécrit.

Une entrée : E(id8, variation, variables de la spec, réponses justes sous ces variables,
{case: [(réponse du modèle, réponse sous ces variables, message, libellé), …]}).

Usage : python3 docs/wip/questions/series-tspe-logarithme-erreurs.py
"""
import copy
import json
import os

SOURCE = 'scripts/questions/tspe-series-logarithme-publies'
SORTIE = 'scripts/questions/tspe-series-logarithme-erreurs'

ENTREES = []


def E(id8, vi, variables, justes, cases):
    ENTREES.append((id8, vi, variables, justes, cases))


INF, MINF = '+\\infty', '-\\infty'

# 2cef3442 — croissances comparées
M_PUISS = 'Par croissance comparée, la puissance l\'emporte sur le logarithme.'
E('2cef3442', 0, {'k': 4, 'n': 2}, ['0'], {0: [
    (INF, INF, 'En $+\\infty$, la puissance l\'emporte sur le logarithme : le quotient tend vers $0$.',
     'Le logarithme l\'emporte'),
    ('{{k}}', '4', 'Le coefficient ne change pas la limite : $\\dfrac{\\ln x}{x^n}$ tend vers $0$.',
     'Coefficient gardé'),
    ('1', '1', 'Les deux tendent vers $+\\infty$, mais pas à la même vitesse : ' + M_PUISS[0].lower()
     + M_PUISS[1:], 'Quotient égal à 1')]})
E('2cef3442', 1, {'k': 3, 'n': 1}, ['0'], {0: [
    (MINF, MINF, 'En $0$, la puissance l\'emporte sur le logarithme : le produit tend vers $0$.',
     'Le logarithme l\'emporte'),
    (INF, INF, 'En $0$, $\\ln x$ tend vers $-\\infty$, pas vers $+\\infty$ ; et ici ' + M_PUISS[0].lower()
     + M_PUISS[1:], 'Signe'),
    ('1', '1', 'Ce n\'est pas $1$ : ' + M_PUISS[0].lower() + M_PUISS[1:] + ' La limite est $0$.',
     'Produit égal à 1')]})

# 560effd0 — transformer une écriture exponentielle
M_EXP = 'On a $e^{px}=e^{qx}\\times e^{(p-q)x}$ : les exposants se soustraient.'
E('560effd0', 0, {'a': 3, 'p': 5, 'q': 2}, ['3'], {0: [
    ('{{p}}', '5', M_EXP, 'Exposant recopié'),
    ('{{eval:p+q}}', '7', M_EXP, 'Exposants ajoutés'),
    ('{{eval:q-p}}', '-3', 'Attention à l\'ordre : $e^{px}=e^{qx}\\times e^{(p-q)x}$.', 'Soustraction à l\'envers')]})
M_DIV = 'On divise tout par l\'exponentielle : $\\dfrac{1}{e^{x}}=e^{-x}$.'
E('560effd0', 1, {'a': 3, 'b': 2}, ['-x', '-x'], {
    0: [('x', 'x', M_DIV, 'Signe oublié'), ('1', '1', M_DIV, 'e^x / e^x seul'),
        ('0', '0', 'Diviser $a$ par l\'exponentielle ne donne pas $a$ : $\\dfrac{a}{e^{x}}=a e^{-x}$.', 'Exposant nul')],
    1: [('x', 'x', M_DIV, 'Signe oublié'), ('1', '1', M_DIV, 'e^x / e^x seul'),
        ('0', '0', 'Diviser $b$ par l\'exponentielle ne donne pas $b$ : $\\dfrac{b}{e^{x}}=b e^{-x}$.', 'Exposant nul')]})
E('560effd0', 2, {'s': 1}, ['2'], {0: [
    ('0', '0', 'N\'oublie pas le double produit : $\\left( A + B \\right)^2 = A^2 + 2 AB + B^2$.', 'Double produit oublié'),
    ('{{s}}', '1', 'Le double produit vaut $2\\times e^{x}\\times e^{-x}$ : il y a un facteur $2$.', 'Le 2 oublié'),
    ('{{eval:-2*s}}', '-2', 'Regarde le signe entre les deux exponentielles : il donne le signe du double produit.',
     'Signe')]})
M_FACT = 'On multiplie et on divise par l\'exponentielle de $x$ : $e^{x}\\times e^{x}=e^{2x}$ et $e^{-x}\\times e^{x}=1$.'
E('560effd0', 3, {'s': 1}, ['e^{x}'], {0: [
    ('e^{2x}', 'e^{2x}', M_FACT, 'e^2x'),
    ('e^{-x}', 'e^{-x}', M_FACT, 'e^-x'),
    ('e^{-2x}', 'e^{-2x}', M_FACT, 'e^-2x')]})

# 8a28feb1 — (1 + x/n)^n
E('8a28feb1', 0, {'a': -3}, ['-3'], {0: [
    ('{{eval:-a}}', '3', 'Regarde le signe de $h$ : $n\\times h$ vaut ce nombre avec son signe.', 'Signe de h'),
    ('n', 'n', 'Écris $n\\ln(1+h)=n h\\times\\dfrac{\\ln(1+h)}{h}$, puis simplifie $n h$.', 'n gardé'),
    ('\\dfrac{ {{a}} }{n}', '\\frac{-3}{n}', 'C\'est $h$ : il faut encore le multiplier par $n$.', 'h lui-même')]})
E('8a28feb1', 2, {'a': -3, 'b': 2}, ['-6'], {0: [
    ('{{a}}', '-3', 'L\'exposant est $b n$, pas $n$ : $\\left(\\left(1+\\dfrac{a}{n}\\right)^{n}\\right)^{b}$ tend vers $e^{a\\times b}$.',
     'b oublié'),
    ('{{b}}', '2', 'Le nombre $a$ du quotient compte aussi : la limite est $e^{a\\times b}$.', 'a oublié'),
    ('{{eval:-a*b}}', '6', 'Regarde le signe devant la fraction.', 'Signe')]})

# 97309b20 — x^a
E('97309b20', 0, {'m': 2, 'p': 3, 'q': 2}, ['8'], {0: [
    ('{{eval:m^q}}', '4', 'L\'exposant $\\dfrac{p}{q}$ s\'applique : $\\left(m^{q}\\right)^{\\frac{p}{q}}=m^{p}$.',
     'Exposant ignoré'),
    ('{{eval:m^(p*q)}}', '64', 'On multiplie $q$ par $\\dfrac{p}{q}$ : il reste $m^p$, pas $m^{p q}$.',
     'Exposants mal multipliés')]})
M_XA = 'Comme pour $x^n$ : $\\left(x^{a}\\right)\'=a x^{a-1}$.'
E('97309b20', 1, {'p': 3, 'q': 2}, ['\\frac{3}{2}', '\\frac{1}{2}'], {
    0: [('{{p}}', '3', M_XA, 'Numérateur seul'),
        ('{{eval:q/p}}', '\\frac{2}{3}', M_XA, 'Fraction renversée'),
        ('{{eval:(p-q)/q}}', '\\frac{1}{2}', 'Devant, on met l\'exposant de départ $a$, pas $a - 1$.', 'a − 1 devant')],
    1: [('{{eval:p/q}}', '\\frac{3}{2}', 'L\'exposant baisse de $1$ : $a - 1$.', 'Exposant non baissé'),
        ('{{eval:(p+q)/q}}', '\\frac{5}{2}', 'L\'exposant baisse de $1$, il ne monte pas.', 'a + 1'),
        ('{{eval:(p-1)/q}}', '1', 'Soustrais $1$ à toute la fraction : $\\dfrac{p}{q}-1=\\dfrac{p-q}{q}$.',
         '1 ôté au numérateur')]})

# f68e6a98 — limite de x ln x
M_X = 'Comme $X=\\ln x$, $x$ est l\'exponentielle de $X$ : remplace $x$ par l\'exponentielle de $X$.'
E('f68e6a98', 0, {}, ['e^{X}'], {0: [
    ('X', 'X', M_X, 'x = X'),
    ('e^{-X}', 'e^{-X}', M_X, 'Signe'),
    ('\\ln(X)', '\\ln(X)', M_X, 'ln X')]})

# 043436d5 — raisonner par équivalence
E('043436d5', 1, {'a': 5, 'k': 0}, ['0'], {0: [
    ('{{a}}', '5', '{{if:k==0|Lina a trouvé $x = {{a}}$ : cherche celle qu\'elle a perdue en divisant par $x$.}}'
     '{{if:k==1|Lina a trouvé $x = {{a}}$ : cherche celle qu\'elle a perdue.}}', 'Solution trouvée',
     'Lina a trouvé $x = 5$ : cherche celle qu\'elle a perdue en divisant par $x$.'),
    ('{{if:k==0|-{{a}}}}{{if:k==1|0}}', '-5', '{{if:k==0|$-{{a}}$ n\'est pas solution de $x^2 = {{a}} x$ :'
     ' Lina a divisé par $x$, qui peut valoir $0$.}}{{if:k==1|$0$ n\'est pas solution : $x^2 = {{eval:a*a}}$ a pour'
     ' solutions ${{a}}$ et $-{{a}}$.}}', 'Autre cas',
     '$-5$ n\'est pas solution de $x^2 = 5 x$ : Lina a divisé par $x$, qui peut valoir $0$.')]})
# Mêmes erreurs, l'autre cas (k = 1) : spec seulement (None = l'erreur est déjà posée par l'entrée précédente)
E('043436d5', 1, {'a': 5, 'k': 1}, ['-5'], {0: [
    (None, '5', 'Lina a trouvé $x = 5$ : cherche celle qu\'elle a perdue.', 'Solution trouvée'),
    (None, '0', '$0$ n\'est pas solution : $x^2 = 25$ a pour solutions $5$ et $-5$.', 'Autre cas')]})

# ---------------------------------------------------------------------------------------------

def main():
    os.makedirs(SORTIE, exist_ok=True)
    par_id = {}
    for e in ENTREES:
        par_id.setdefault(e[0], []).append(e)
    total = 0
    for id8, entrees in sorted(par_id.items()):
        with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
            m = json.load(f)
        source = copy.deepcopy(m)
        for _, vi, variables, justes, cases in entrees:
            blanks = m['variations'][vi]['blanks']
            for ci, erreurs in cases.items():
                if source['variations'][vi]['blanks'][ci].get('expectedErrors'):
                    raise SystemExit(f'{id8} v{vi} case {ci} : erreurs déjà prévues')
                deja = blanks[ci].setdefault('expectedErrors', [])
                for tmpl, conc, msg, label, *rendu in erreurs:
                    if tmpl is not None:
                        deja.append({'answer': tmpl, 'message': msg, 'label': label})
                    answers = list(justes)
                    answers[ci] = conc
                    m['testSpecs'].append({
                        'description': f'v{vi} : erreur prévue « {label} »' + (f' ({variables})' if variables else ''), 'variationIndex': vi,
                        'variables': {k: str(v) for k, v in variables.items()}, 'answers': answers,
                        'expected': {'status': 'incorrect', 'expectedErrorMessage': rendu[0] if rendu else msg}})
                    total += 1
            m['testSpecs'].append({
                'description': f'v{vi} : réponse juste sous les variables des erreurs', 'variationIndex': vi,
                'variables': {k: str(v) for k, v in variables.items()}, 'answers': list(justes),
                'expected': {'status': 'correct'}})
        with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
            json.dump(m, f, ensure_ascii=False, indent=2)
            f.write('\n')
    print(len(par_id), 'modèles,', total, 'erreurs prévues →', SORTIE)


main()
