"""Ajoute les erreurs prévues (et leurs specs) à 5 modèles publiés repris dans les séries du
chantier series-3e-equations : 2ab49a6f, 24aff7b0, 320f5ac7, c81c5852, 779ee55a.

Lit l'export de la prod (`pnpm tsx scripts/export-question-templates.ts --dir <export> --ids …`)
et écrit un JSON par modèle dans scripts/questions/3-series-equations-publies/ (lot
`equations-erreurs-3` de scripts/update-published-questions.ts).

Liste des erreurs validée par David (journal docs/wip/series-3e-equations-progress.md). Même
démarche que series-3e-fonctions-lineaires-publies-1.py : seules les cases listées reçoivent des
erreurs ; ni les variables, ni les conditions, ni les specs d'origine ne changent. Le juge compare
la valeur : chaque erreur est vérifiée sur TOUS les tirages par énumération exhaustive des
variables (fonction `verifier`, lancée à chaque exécution : elle refuse d'écrire si une erreur
vaut la bonne réponse sur un seul tirage, SANS exception ; et si elle vaut une erreur écrite avant
elle hors des doublons déclarés ci-dessous). Ensembles comparés comme ensembles (ordre libre),
inégalités « x R borne » comme couple (symbole, borne).

Écarts à la liste validée :
- Ordre des erreurs changé quand une erreur doit basculer sur une autre (la première écrite
  l'emporte) : 2ab49a6f v0 met « {p} seul » d'abord, v1/v2 « coefficient oublié » d'abord.
- 2ab49a6f v4 « second facteur fait par différence » : quand b = d, (b − d)x + (c − f) n'a pas de
  racine (division par 0) → l'erreur vaut {−a} (l'élève ne garde que le premier facteur) ; idem
  quand −(c − f)/(b − d) = −a (ensemble à un seul élément).
- 2ab49a6f v6 : « {b²/a²} » écrit seul, comme dans la liste (la spec d'origine essaie ±b²/a²).

Bascules (la coïncidence tient au tirage, aucune autre vraie erreur distincte : l'erreur prend la
valeur d'une erreur écrite avant elle, doublon déclaré) :
- 2ab49a6f v0 : q = −p → « signes inversés » vaut la bonne réponse, « un signe » vaut {p} →
  toutes deux basculent sur {p} ;
- 2ab49a6f v1 : bc + ad = 0 (racines opposées) → « signe » vaut la bonne réponse ; ac = bd
  (racines inverses) → « quotient renversé » aussi → basculent sur {−b ; −d} ;
- 2ab49a6f v2 : j = −2m (racines opposées) → « signe » vaut la bonne réponse ; n = 1, c = 2,
  j = m → « coefficient oublié » aussi → basculent sur « quotient renversé » (écrit d'abord) ;
- 2ab49a6f v6 : a = b = 1 → « {a/b ; −a/b} » vaut la bonne réponse → bascule sur {b/a} ;
  « {b²/a²} » vaut alors {b/a} (doublon déclaré) ;
- 2ab49a6f v7 : a = 1 → « {−b} » vaut la bonne réponse ; a = 1, |b| = 1 → « {−a/b} » aussi →
  basculent sur {b/a} ;
- 24aff7b0 v0 : a = k = 2 → « ak − a » vaut k → bascule sur « sens inversé » ;
- 779ee55a v0 : c + d = 0 → « (a − b)/(c + d) » divise par 0 → bascule sur « (b − a)/(c − d) ».
- 2ab49a6f v8 : a = b → « signes inversés » vaut la bonne réponse → bascule sur {−a} (écrit
  d'abord, avec {b}).
Doublons déclarés hors bascules (deux vraies erreurs qui tombent sur la même valeur ; la première
écrite l'emporte ; nombre de tirages affiché à chaque exécution) :
- 2ab49a6f v1 : bd = −ac, « signe » et « quotient renversé » donnent le même ensemble ;
- 2ab49a6f v2 : n = 1, c = 2, j = −m, « signe » et « coefficient oublié » aussi ;
- 2ab49a6f v6 : a = b = 1, {b²/a²} = {b/a} = {1} ;
- c81c5852 v0, v1 : coïncidences de valeur entre (c + b)/a, (c − b)a et c/a − b (55 tirages sur
  4352, par exemple a = 2, (b, c) = (3, 5) : (c + b)/a = (c − b)a = 4) ;
- 779ee55a v0 : coïncidences entre (b − a)/(c − d), (a − b)/(c + d) et (a + b)/(c − d) (800
  tirages sur 73 440, hors bascule c + d = 0).
En QCM (choice-from-errors.ts), un doublon de valeur est retiré : moins de choix sur ce tirage.

Contrôle (fait le 2026-12-14) : comparé à l'export, chaque fichier ne diffère que par
`expectedErrors` des cases listées et des specs ajoutées en fin de `testSpecs` ; `pnpm
question:specs` vert sur les 5 fichiers, sans avertissement « aucune erreur prévue ».

Idempotent : relancé, il repart de l'export et réécrit les mêmes fichiers. Indentation : tabulations,
comme l'export.

Usage : python3 docs/wip/questions/series-3e-equations-publies.py <export> scripts/questions/3-series-equations-publies
"""
import json
import os
import sys
from fractions import Fraction as F
from math import gcd

SOURCE = sys.argv[1]
DOSSIER = sys.argv[2]
PREFIXE = 'Erreur prévue : '

# Messages réécrits à la résolution : la spec les nomme sous leur forme réécrite.
REECRITURES = []


def rw(texte):
    for avant, apres in REECRITURES:
        texte = texte.replace(avant, apres)
    return texte


def e(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def s(vi, variables, answers, message, desc):
    return {'description': PREFIXE + desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': {'status': 'incorrect', 'expectedErrorMessage': rw(message)}}


def pm(a, b):
    """Tirage « a..b;± »."""
    return [x for x in range(a, b + 1)] + [-x for x in range(a, b + 1)]


def ens(*xs):
    """Ensemble « \\{ x ; y \\} » (expressions déjà écrites)."""
    return '\\{ ' + ' ; '.join(xs) + ' \\}'


def fs(*xs):
    return frozenset(F(x) for x in xs)


LOT = {}   # id8 → [(variation, case, [erreurs], [specs])]
VERIF = {}  # id8 → [(variation, tirages, bonne réponse, erreurs, doublons permis)]

# --- 2ab49a6f : équation produit nul (réponse : ensemble) -----------------------------------------
M_UNE = 'Il manque une solution : un produit est nul si **l\'un ou l\'autre** de ses facteurs est nul.'
M_SIGNES = 'Attention aux signes : chaque solution est le nombre qui **annule** un facteur.'
M_UN_SIGNE = ('Une de tes deux solutions a le mauvais signe : vérifie qu\'elle annule bien son'
              ' facteur.')
M_SIGNE_MEMBRE = 'Attention au signe : quand un nombre change de membre, il change de signe.'
M_RENV = 'Tu as renversé le quotient : on divise par le coefficient de $x$, pas l\'inverse.'
M_COEF = 'Tu as oublié de diviser par le coefficient de $x$.'
M_ZERO = 'Il manque une solution : le facteur $x$ peut lui aussi être nul.'
M_DIFF = ('Tu as soustrait les deux facteurs : en factorisant par le facteur commun, on'
          ' **additionne** ce qui reste.')
M_COMMUN = 'Il manque une solution : le facteur commun peut lui aussi être nul.'
M_OPPOSE = 'Il manque une solution : un nombre et son opposé ont le même carré.'
M_CARRE = 'Tu t\'es arrêté au carré : on cherche $x$, pas $x^2$.'
M_RENV_F = 'Tu as renversé la fraction : vérifie en remplaçant $x$ par ta solution.'
M_PROG_SIGNES = ('Attention aux signes : chaque solution est le nombre de départ qui **annule** un'
                 ' des deux résultats.')
M_PROG_UNE = ('Il manque un nombre : le produit est nul si **l\'un ou l\'autre** des deux résultats'
              ' est nul.')

P_SEUL = ens('{{p}}')
LOT['2ab49a6f'] = [
    (0, 0, [e(P_SEUL, M_UNE, 'Une seule solution'),
            e('{{if:p+q==0|' + P_SEUL + '|' + ens('{{eval:-(p)}}', '{{eval:-(q)}}') + '}}',
              M_SIGNES, 'Signes inversés'),
            e('{{if:p+q==0|' + P_SEUL + '|' + ens('{{p}}', '{{eval:-(q)}}') + '}}',
              M_UN_SIGNE, 'Un seul signe inversé')],
     [s(0, {'p': 3, 'q': -5}, '\\{3\\}', M_UNE, 'v0 une seule solution'),
      s(0, {'p': 3, 'q': -5}, '\\{-3;5\\}', M_SIGNES, 'v0 signes inversés'),
      s(0, {'p': 3, 'q': -5}, '\\{3;5\\}', M_UN_SIGNE, 'v0 un signe'),
      s(0, {'p': 4, 'q': -4}, '\\{4\\}', M_UNE, 'v0 q = −p : une seule solution')]),
]
COEF_V1 = ens('{{eval:-(b)}}', '{{eval:-(d)}}')
LOT['2ab49a6f'] += [
    (1, 0, [e(COEF_V1, M_COEF, 'Coefficient de x oublié'),
            e('{{if:(b)*(c)+(a)*(d)==0|' + COEF_V1 + '|'
              + ens('{{eval:(b)/(a)}}', '{{eval:(d)/(c)}}') + '}}', M_SIGNE_MEMBRE, 'Signe'),
            e('{{if:(a)*(c)==(b)*(d)|' + COEF_V1 + '|'
              + ens('{{eval:-(a)/(b)}}', '{{eval:-(c)/(d)}}') + '}}', M_RENV, 'Quotient renversé')],
     [s(1, {'a': 2, 'b': -3, 'c': 5, 'd': 7}, '\\{3;-7\\}', M_COEF, 'v1 coefficient oublié'),
      s(1, {'a': 2, 'b': -3, 'c': 5, 'd': 7}, '\\{-\\frac{3}{2};\\frac{7}{5}\\}', M_SIGNE_MEMBRE,
        'v1 signe'),
      s(1, {'a': 2, 'b': -3, 'c': 5, 'd': 7}, '\\{\\frac{2}{3};-\\frac{5}{7}\\}', M_RENV,
        'v1 quotient renversé'),
      s(1, {'a': 2, 'b': 1, 'c': 2, 'd': -1}, '\\{-1;1\\}', M_COEF,
        'v1 racines opposées : signe → coefficient oublié')]),
]
# v2 : premier facteur (n/2) x − n m/10, second c x − c j/10 ; racines m/5 et j/10
RENV_V2 = ens('{{eval:5/(m)}}', '{{eval:10/(j)}}')
LOT['2ab49a6f'] += [
    (2, 0, [e(RENV_V2, M_RENV, 'Quotient renversé'),
            e('{{if:(j)+2*(m)==0|' + RENV_V2 + '|' + ens('{{eval:-(m)/5}}', '{{eval:-(j)/10}}')
              + '}}', M_SIGNE_MEMBRE, 'Signe'),
            e('{{if:n==1 && c==2 && j==m|' + RENV_V2 + '|'
              + ens('{{eval:(n)*(m)/10}}', '{{eval:(c)*(j)/10}}') + '}}', M_COEF,
              'Coefficient de x oublié')],
     [s(2, {'c': 8, 'j': 12, 'm': 14, 'n': 5}, '\\{\\frac{5}{14};\\frac{5}{6}\\}', M_RENV,
        'v2 quotient renversé'),
      s(2, {'c': 8, 'j': 12, 'm': 14, 'n': 5}, '\\{-2{,}8;-1{,}2\\}', M_SIGNE_MEMBRE, 'v2 signe'),
      s(2, {'c': 8, 'j': 12, 'm': 14, 'n': 5}, '\\{7;9{,}6\\}', M_COEF, 'v2 coefficient oublié'),
      s(2, {'c': 3, 'j': -12, 'm': 6, 'n': 3}, '\\{\\frac{5}{6};-\\frac{5}{6}\\}', M_RENV,
        'v2 racines opposées : signe → quotient renversé')]),
]
ERR_ZERO = [e(ens('{{eval:-(b)/(a)}}'), M_ZERO, 'La solution 0 perdue'),
            e(ens('0', '{{eval:(b)/(a)}}'), M_SIGNE_MEMBRE, 'Signe'),
            e(ens('0', '{{eval:-(a)/(b)}}'), M_RENV, 'Quotient renversé')]
LOT['2ab49a6f'] += [
    (vi, 0, ERR_ZERO,
     [s(vi, {'a': 3, 'b': -5}, '\\{\\frac{5}{3}\\}', M_ZERO, 'v%d 0 perdu' % vi),
      s(vi, {'a': 3, 'b': -5}, '\\{0;-\\frac{5}{3}\\}', M_SIGNE_MEMBRE, 'v%d signe' % vi),
      s(vi, {'a': 3, 'b': -5}, '\\{0;\\frac{3}{5}\\}', M_RENV, 'v%d quotient renversé' % vi)])
    for vi in (3, 5)
]
# v4 : (x + a)((b + d) x + c + f) = 0
# b = d ou −(c − f)/(b − d) = −a, en une condition sans « || » (« | » sépare les branches du if)
DIFF_V4 = ('{{if:((b)-(d))*((c)-(f)-(a)*((b)-(d)))==0|' + ens('{{eval:-(a)}}') + '|'
           + ens('{{eval:-(a)}}', '{{eval:-((c)-(f))/((b)-(d))}}') + '}}')
LOT['2ab49a6f'] += [
    (4, 0, [e(ens('{{a}}', '{{eval:((c)+(f))/((b)+(d))}}'), M_SIGNES, 'Signes inversés'),
            e(DIFF_V4, M_DIFF, 'Second facteur fait par différence'),
            e(ens('{{eval:-((c)+(f))/((b)+(d))}}'), M_COMMUN, 'Facteur commun perdu')],
     [s(4, {'a': 2, 'b': 3, 'c': -1, 'd': 1, 'f': 4}, '\\{2;\\frac{3}{4}\\}', M_SIGNES,
        'v4 signes inversés'),
      s(4, {'a': 2, 'b': 3, 'c': -1, 'd': 1, 'f': 4}, '\\{-2;\\frac{5}{2}\\}', M_DIFF,
        'v4 différence'),
      s(4, {'a': 2, 'b': 3, 'c': -1, 'd': 1, 'f': 4}, '\\{-\\frac{3}{4}\\}', M_COMMUN,
        'v4 facteur commun perdu'),
      s(4, {'a': 2, 'b': 2, 'c': -1, 'd': 2, 'f': 4}, '\\{-2\\}', M_DIFF, 'v4 b = d : différence')]),
]
LOT['2ab49a6f'] += [
    (6, 0, [e(ens('{{eval:(b)/(a)}}'), M_OPPOSE, 'Solution opposée oubliée'),
            e(ens('{{eval:(b)^2/(a)^2}}'), M_CARRE, 'Racine carrée oubliée'),
            e('{{if:a==1 && b==1|' + ens('{{eval:(b)/(a)}}') + '|'
              + ens('{{eval:(a)/(b)}}', '{{eval:-(a)/(b)}}') + '}}', M_RENV_F,
              'Fraction renversée')],
     [s(6, {'a': 2, 'b': 3}, '\\{\\frac{3}{2}\\}', M_OPPOSE, 'v6 opposé oublié'),
      s(6, {'a': 2, 'b': 3}, '\\{\\frac{9}{4}\\}', M_CARRE, 'v6 carré'),
      s(6, {'a': 2, 'b': 3}, '\\{\\frac{2}{3};-\\frac{2}{3}\\}', M_RENV_F, 'v6 renversé'),
      s(6, {'a': 1, 'b': 1}, '\\{1\\}', M_OPPOSE, 'v6 a = b = 1 : opposé oublié')]),
    (7, 0, [e(ens('{{eval:(b)/(a)}}'), M_SIGNE_MEMBRE, 'Signe'),
            e('{{if:a==1 && b*b==1|' + ens('{{eval:(b)/(a)}}') + '|' + ens('{{eval:-(a)/(b)}}')
              + '}}', M_RENV, 'Quotient renversé'),
            e('{{if:a==1|' + ens('{{eval:(b)/(a)}}') + '|' + ens('{{eval:-(b)}}') + '}}', M_COEF,
              'Coefficient de x oublié')],
     [s(7, {'a': 2, 'b': -3}, '\\{-\\frac{3}{2}\\}', M_SIGNE_MEMBRE, 'v7 signe'),
      s(7, {'a': 2, 'b': -3}, '\\{\\frac{2}{3}\\}', M_RENV, 'v7 renversé'),
      s(7, {'a': 2, 'b': -3}, '\\{3\\}', M_COEF, 'v7 coefficient oublié'),
      s(7, {'a': 1, 'b': 4}, '\\{4\\}', M_SIGNE_MEMBRE, 'v7 a = 1 : coefficient → signe')]),
    (8, 0, [e(ens('{{eval:-(a)}}'), M_PROG_UNE, 'Seulement −a'),
            e(ens('{{b}}'), M_PROG_UNE, 'Seulement b'),
            e('{{if:a==b|' + ens('{{eval:-(a)}}') + '|' + ens('{{a}}', '{{eval:-(b)}}') + '}}',
              M_PROG_SIGNES, 'Signes inversés')],
     [s(8, {'a': 4, 'b': 7}, '\\{4;-7\\}', M_PROG_SIGNES, 'v8 signes inversés'),
      s(8, {'a': 4, 'b': 7}, '\\{-4\\}', M_PROG_UNE, 'v8 seulement −a'),
      s(8, {'a': 4, 'b': 7}, '\\{7\\}', M_PROG_UNE, 'v8 seulement b'),
      s(8, {'a': 3, 'b': 3}, '\\{-3\\}', M_PROG_UNE, 'v8 a = b : seulement −a')]),
]


def _v4_diff(a, b, c, d, f):
    if b == d or c - f == a * (b - d):
        return fs(-a)
    return fs(-a, F(-(c - f), b - d))


VERIF['2ab49a6f'] = [
    (0, [(p, q) for p in pm(1, 9) for q in pm(1, 9) if p != q], lambda p, q: fs(p, q),
     lambda p, q: [fs(p), fs(p) if p + q == 0 else fs(-p, -q), fs(p) if p + q == 0 else fs(p, -q)],
     lambda t, i: t[0] + t[1] == 0),
    (1, [(a, b, c, d) for a in range(2, 6) for b in pm(1, 9) for c in range(2, 6) for d in pm(1, 9)
         if gcd(a, abs(b)) == 1 and gcd(c, abs(d)) == 1 and b * c != a * d],
     lambda a, b, c, d: fs(F(-b, a), F(-d, c)),
     lambda a, b, c, d: [fs(-b, -d),
                         fs(-b, -d) if b * c + a * d == 0 else fs(F(b, a), F(d, c)),
                         fs(-b, -d) if a * c == b * d else fs(F(-a, b), F(-c, d))],
     # outre les bascules : bd = −ac, « signe » et « renversé » valent le même ensemble
     lambda t, i: (i == 1 and t[1] * t[2] + t[0] * t[3] == 0)
     or (i == 2 and (t[0] * t[2] == t[1] * t[3] or t[1] * t[3] == -t[0] * t[2]))),
    (2, [(n, m, c, j) for n in (1, 3, 5, 7, 9) for m in range(6, 25) for c in range(2, 10)
         for j in pm(11, 49) if m % 5 != 0 and j % 10 != 0 and 2 * j != 4 * m],
     lambda n, m, c, j: fs(F(m, 5), F(j, 10)),
     lambda n, m, c, j: [fs(F(5, m), F(10, j)),
                         fs(F(5, m), F(10, j)) if j + 2 * m == 0 else fs(F(-m, 5), F(-j, 10)),
                         fs(F(5, m), F(10, j)) if (n, c) == (1, 2) and j == m
                         else fs(F(n * m, 10), F(c * j, 10))],
     # outre les bascules : n = 1, c = 2, j = −m, « signe » et « coefficient oublié » coïncident
     lambda t, i: (i == 1 and t[3] + 2 * t[1] == 0)
     or (i == 2 and t[0] == 1 and t[2] == 2 and abs(t[3]) == t[1])),
]
for vi in (3, 5):
    VERIF['2ab49a6f'].append(
        (vi, [(a, b) for a in range(2, 10) for b in pm(1, 20) if gcd(a, abs(b)) == 1],
         lambda a, b: fs(0, F(-b, a)),
         lambda a, b: [fs(F(-b, a)), fs(0, F(b, a)), fs(0, F(-a, b))],
         lambda t, i: False))
VERIF['2ab49a6f'] += [
    (4, [(a, b, c, d, f) for a in pm(1, 9) for b in range(1, 6) for c in pm(1, 9)
         for d in range(1, 6) for f in pm(1, 9)
         if c + f != 0 and gcd(b + d, abs(c + f)) == 1 and a * (b + d) != c + f],
     lambda a, b, c, d, f: fs(-a, F(-(c + f), b + d)),
     lambda a, b, c, d, f: [fs(a, F(c + f, b + d)), _v4_diff(a, b, c, d, f),
                            fs(F(-(c + f), b + d))],
     lambda t, i: False),
    (6, [(a, b) for a in range(1, 10) for b in range(1, 13) if gcd(a, b) == 1],
     lambda a, b: fs(F(-b, a), F(b, a)),
     lambda a, b: [fs(F(b, a)), fs(F(b * b, a * a)),
                   fs(F(b, a)) if (a, b) == (1, 1) else fs(F(a, b), F(-a, b))],
     lambda t, i: t == (1, 1)),
    (7, [(a, b) for a in range(1, 10) for b in pm(1, 9) if gcd(a, abs(b)) == 1],
     lambda a, b: fs(F(-b, a)),
     lambda a, b: [fs(F(b, a)), fs(F(b, a)) if a == 1 and b * b == 1 else fs(F(-a, b)),
                   fs(F(b, a)) if a == 1 else fs(-b)],
     lambda t, i: t[0] == 1),
    (8, [(a, b) for a in range(1, 10) for b in range(1, 10)], lambda a, b: fs(-a, b),
     lambda a, b: [fs(-a), fs(b), fs(-a) if a == b else fs(a, -b)], lambda t, i: t[0] == t[1]),
]

# --- inégalités « x R borne » ------------------------------------------------------------------
SYMB = ['<', '\\leqslant ', '>', '\\geqslant ']
MEME, OPPOSE, BASCULE = (0, 1, 2, 3), (2, 3, 0, 1), (1, 0, 3, 2)
OPP_BASC = (3, 2, 1, 0)  # sens changé puis strict ↔ large


def rel(perm, var='s'):
    """Symbole d'indice perm[var] (var = 0..3), écrit en {{if:var==…}} comme le modèle."""
    a, b, c, d = (SYMB[i] for i in perm)
    return ('{{if:%s==0|' % var + a + '|{{if:%s==1|' % var + b + '|{{if:%s==2|' % var + c + '|'
            + d + '}}}}}}')


M_LARGE = ('Inégalité stricte et large confondues : relis le symbole de l\'inéquation, la borne'
           ' est-elle comprise ?')

# --- 24aff7b0 : résoudre a x R b --------------------------------------------------------------
M_24_SENS0 = ('Tu as changé le sens : on divise par un nombre **positif**, le sens de l\'inégalité'
              ' ne change pas.')
M_24_SENS1 = ('Tu as gardé le sens : on divise par un nombre **négatif**, le sens de l\'inégalité'
              ' change.')
M_24_SENS2 = ('Attention au sens de l\'inégalité : il change seulement quand on divise par un nombre'
              ' **négatif**.')
M_24_SOUS = ('Tu as soustrait le coefficient de $x$ : $x$ est multiplié par ce nombre, on'
             ' **divise** donc les deux membres par lui.')
M_24_QUOT = ('Attention au signe de la borne : le quotient de deux nombres de même signe est'
             ' positif, de signes contraires il est négatif.')
M_24_RENV = ('Tu as renversé le quotient : on divise le second membre par le coefficient de $x$,'
             ' pas l\'inverse.')
SENS0 = 'x' + rel(OPPOSE) + '{{k}}'
LOT['24aff7b0'] = [
    (0, 0, [e(SENS0, M_24_SENS0, 'Sens de l\'inégalité changé'),
            e('{{if:a==2 && k==2|' + SENS0 + '|x' + rel(MEME) + '{{eval:(a)*(k)-(a)}}}}',
              M_24_SOUS, 'Soustraction au lieu de division'),
            e('x' + rel(BASCULE) + '{{k}}', M_LARGE, 'Stricte et large confondues')],
     [s(0, {'a': 3, 'k': 4, 's': 2}, 'x<4', M_24_SENS0, 'v0 sens changé'),
      s(0, {'a': 3, 'k': 4, 's': 2}, 'x>9', M_24_SOUS, 'v0 soustraction'),
      s(0, {'a': 3, 'k': 4, 's': 2}, 'x\\geqslant 4', M_LARGE, 'v0 large au lieu de stricte'),
      s(0, {'a': 2, 'k': 2, 's': 1}, 'x\\geqslant 2', M_24_SENS0, 'v0 a = k = 2 : sens changé')]),
    (1, 0, [e('x' + rel(MEME) + '{{k}}', M_24_SENS1, 'Sens de l\'inégalité gardé'),
            e('x' + rel(OPPOSE) + '{{eval:-(k)}}', M_24_QUOT, 'Signe de la borne'),
            e('x' + rel(OPP_BASC) + '{{k}}', M_LARGE, 'Stricte et large confondues')],
     [s(1, {'a': -2, 'k': -3, 's': 0}, 'x<-3', M_24_SENS1, 'v1 sens gardé'),
      s(1, {'a': -2, 'k': -3, 's': 0}, 'x>3', M_24_QUOT, 'v1 signe de la borne'),
      s(1, {'a': -2, 'k': -3, 's': 0}, 'x\\geqslant -3', M_LARGE, 'v1 large au lieu de stricte')]),
    (2, 0, [e('x' + rel(OPPOSE, 'r') + '{{eval:(b)/(a)}}', M_24_SENS2, 'Sens de l\'inégalité'),
            e('x' + rel(MEME, 'r') + '{{eval:(a)/(b)}}', M_24_RENV, 'Quotient renversé'),
            e('x' + rel(MEME, 'r') + '{{eval:(b)-(a)}}', M_24_SOUS,
              'Soustraction au lieu de division')],
     [s(2, {'a': -7, 'b': 3, 'r': 2, 's': 0}, 'x<-\\frac{3}{7}', M_24_SENS2, 'v2 sens gardé (a < 0)'),
      s(2, {'a': 3, 'b': 2, 'r': 3, 's': 3}, 'x\\leqslant \\frac{2}{3}', M_24_SENS2,
        'v2 sens changé (a > 0)'),
      s(2, {'a': -7, 'b': 3, 'r': 2, 's': 0}, 'x>-\\frac{7}{3}', M_24_RENV, 'v2 quotient renversé'),
      s(2, {'a': -7, 'b': 3, 'r': 2, 's': 0}, 'x>10', M_24_SOUS, 'v2 soustraction')]),
]
VERIF['24aff7b0'] = [
    (0, [(a, k, s_) for a in range(2, 10) for k in pm(1, 10) for s_ in range(4)],
     lambda a, k, s_: (MEME[s_], k),
     lambda a, k, s_: [(OPPOSE[s_], k), (OPPOSE[s_], k) if (a, k) == (2, 2)
                       else (MEME[s_], a * k - a), (BASCULE[s_], k)],
     lambda t, i: i == 1 and t[:2] == (2, 2)),
    (1, [(a, k, s_) for a in range(-9, -1) for k in pm(1, 10) for s_ in range(4)],
     lambda a, k, s_: (OPPOSE[s_], k),
     lambda a, k, s_: [(MEME[s_], k), (OPPOSE[s_], -k), (OPP_BASC[s_], k)],
     lambda t, i: False),
]
_r24 = lambda a, s_: s_ if a > 0 else (s_ + 2) % 4
VERIF['24aff7b0'].append(
    (2, [(a, b, s_) for a in (-9, -7, -6, -3, 3, 6, 7, 9) for b in pm(1, 20) for s_ in range(4)
         if gcd(abs(a), abs(b)) == 1],
     lambda a, b, s_: (_r24(a, s_), F(b, a)),
     lambda a, b, s_: [(OPPOSE[_r24(a, s_)], F(b, a)), (_r24(a, s_), F(a, b)),
                       (_r24(a, s_), F(b - a))],
     lambda t, i: False))

# --- 320f5ac7 : résoudre m x R m z graphiquement ---------------------------------------------
M_32_ORD = 'Tu as lu l\'ordonnée du point d\'intersection : la borne cherchée est son **abscisse**.'
M_32_SENS0 = ('Tu as inversé le sens : la droite monte, les plus grands nombres $x$ ont les plus'
              ' grandes images.')
M_32_SENS1 = ('Tu as gardé le sens de l\'inégalité : la droite descend, les plus grands nombres $x$'
              ' ont les plus petites images.')
LOT['320f5ac7'] = [
    (0, 0, [e('x' + rel(MEME) + '{{eval:(m)*(z)}}', M_32_ORD, 'Ordonnée au lieu de l\'abscisse'),
            e('x' + rel(OPPOSE) + '{{z}}', M_32_SENS0, 'Sens de l\'inégalité inversé'),
            e('x' + rel(BASCULE) + '{{z}}', M_LARGE, 'Stricte et large confondues')],
     [s(0, {'m': 3, 's': 3, 'z': 2}, 'x\\geqslant 6', M_32_ORD, 'v0 ordonnée'),
      s(0, {'m': 3, 's': 3, 'z': 2}, 'x\\leqslant 2', M_32_SENS0, 'v0 sens inversé'),
      s(0, {'m': 3, 's': 3, 'z': 2}, 'x>2', M_LARGE, 'v0 stricte au lieu de large')]),
    (1, 0, [e('x' + rel(OPPOSE) + '{{eval:(m)*(z)}}', M_32_ORD, 'Ordonnée au lieu de l\'abscisse'),
            e('x' + rel(MEME) + '{{z}}', M_32_SENS1, 'Sens de l\'inégalité recopié'),
            e('x' + rel(OPP_BASC) + '{{z}}', M_LARGE, 'Stricte et large confondues')],
     [s(1, {'m': -2, 's': 0, 'z': -2}, 'x>4', M_32_ORD, 'v1 ordonnée'),
      s(1, {'m': -2, 's': 0, 'z': -2}, 'x<-2', M_32_SENS1, 'v1 sens recopié'),
      s(1, {'m': -2, 's': 0, 'z': -2}, 'x\\geqslant -2', M_LARGE, 'v1 large au lieu de stricte')]),
]
VERIF['320f5ac7'] = [
    (0, [(m, z, s_) for m in (2, 3, 4) for z in pm(1, 3) for s_ in range(4)],
     lambda m, z, s_: (MEME[s_], z),
     lambda m, z, s_: [(MEME[s_], m * z), (OPPOSE[s_], z), (BASCULE[s_], z)], lambda t, i: False),
    (1, [(m, z, s_) for m in (-2, -3, -4) for z in pm(1, 3) for s_ in range(4)],
     lambda m, z, s_: (OPPOSE[s_], z),
     lambda m, z, s_: [(OPPOSE[s_], m * z), (MEME[s_], z), (OPP_BASC[s_], z)], lambda t, i: False),
]

# --- c81c5852 : a x + b = c (v0), b + a x = c (v1) -------------------------------------------
M_C8_SIGNE = ('Quand un terme change de membre, il change de signe : vérifie le nombre que tu as'
              ' fait passer à droite.')
M_C8_MULT = 'Tu as multiplié par le coefficient de $x$ : pour isoler $x$, on **divise** par lui.'
M_C8_DIV = ('Tu as divisé avant de faire passer le nombre de l\'autre côté : divise **tout** le'
            ' second membre par le coefficient de $x$.')
ERR_C8 = [e('{{eval:((c)+(b))/(a)}}', M_C8_SIGNE, 'Signe en changeant de membre'),
          e('{{eval:((c)-(b))*(a)}}', M_C8_MULT, 'Multiplication au lieu de division'),
          e('{{eval:(c)/(a)-(b)}}', M_C8_DIV, 'Division du seul c')]
LOT['c81c5852'] = [
    (vi, 0, ERR_C8,
     [s(vi, {'a': 7, 'b': 8, 'c': -9}, '-\\frac{1}{7}', M_C8_SIGNE, 'v%d signe' % vi),
      s(vi, {'a': 7, 'b': 8, 'c': -9}, '-119', M_C8_MULT, 'v%d multiplication' % vi),
      s(vi, {'a': 7, 'b': 8, 'c': -9}, '-\\frac{65}{7}', M_C8_DIV, 'v%d division de c seul' % vi)])
    for vi in (0, 1)
]
_t_c8 = [(a, b, c) for a in pm(2, 9) for b in pm(1, 9) for c in pm(1, 9)
         if b != a and c != b and c != -b]
_doublons_c8 = set()


def _e_c8(a, b, c):
    return [F(c + b, a), F((c - b) * a), F(c, a) - b]


VERIF['c81c5852'] = [
    (vi, _t_c8, lambda a, b, c: F(c - b, a), _e_c8,
     lambda t, i: True)  # doublons entre erreurs : coïncidences de valeur, comptées à l'exécution
    for vi in (0, 1)
]

# --- 779ee55a v0 : c x + b = d x + a ------------------------------------------------------------
M_77_DEUX = 'Revois les signes des nombres : seul celui qui change de membre change de signe.'
M_77_X = ('Le terme en $x$ que tu as fait passer à gauche n\'a pas changé de signe : un terme qui'
          ' change de membre change de signe.')
M_77_NB = ('Le nombre que tu as fait passer à droite n\'a pas changé de signe : un terme qui change'
           ' de membre change de signe.')
E1_77 = '{{eval:((b)-(a))/((c)-(d))}}'
LOT['779ee55a'] = [
    (0, 0, [e(E1_77, M_77_DEUX, 'Signes des nombres'),
            e('{{if:(c)+(d)==0|' + E1_77 + '|{{eval:((a)-(b))/((c)+(d))}}}}', M_77_X,
              'Terme en x sans changer de signe'),
            e('{{eval:((a)+(b))/((c)-(d))}}', M_77_NB, 'Nombre sans changer de signe')],
     [s(0, {'a': 5, 'b': -2, 'c': 3, 'd': -4}, '-1', M_77_DEUX, 'v0 signes des nombres'),
      s(0, {'a': 5, 'b': -2, 'c': 3, 'd': -4}, '-7', M_77_X, 'v0 terme en x'),
      s(0, {'a': 5, 'b': -2, 'c': 3, 'd': -4}, '\\frac{3}{7}', M_77_NB, 'v0 nombre'),
      s(0, {'a': 5, 'b': -2, 'c': 3, 'd': -3}, '-\\frac{7}{6}', M_77_DEUX,
        'v0 c + d = 0 : terme en x → signes des nombres')]),
]


def _e_77(a, b, c, d):
    return [F(b - a, c - d), F(b - a, c - d) if c + d == 0 else F(a - b, c + d), F(a + b, c - d)]


VERIF['779ee55a'] = [
    (0, [(a, b, c, d) for a in pm(1, 9) for b in pm(1, 9) for c in pm(2, 9) for d in pm(2, 9)
         if b != a and d != c],
     lambda a, b, c, d: F(a - b, c - d), _e_77,
     lambda t, i: True),  # bascule c + d = 0, et coïncidences de valeur comptées à l'exécution
]


def verifier():
    """Énumère tous les tirages : une erreur ne vaut JAMAIS la bonne réponse, ni une erreur écrite
    avant elle hors des doublons déclarés."""
    problemes = []
    for id8, cas in VERIF.items():
        for vi, tirages, bonne, erreurs, permis in cas:
            vues = {}  # erreur → nombre de tirages où elle vaut une erreur écrite avant elle
            for t in tirages:
                juste, errs = bonne(*t), erreurs(*t)
                for i, x in enumerate(errs):
                    if x == juste:
                        problemes.append('%s v%d %s erreur %d = bonne réponse' % (id8, vi, t, i + 1))
                    elif x in errs[:i]:
                        if permis(t, i):
                            vues[i + 1] = vues.get(i + 1, 0) + 1
                        else:
                            problemes.append('%s v%d %s erreur %d' % (id8, vi, t, i + 1))
            print('%s v%d : %d tirages énumérés, doublons déclarés (erreur : tirages) : %s'
                  % (id8, vi, len(tirages), dict(sorted(vues.items())) or 'aucun'))
    if problemes:
        print('\n'.join(problemes[:40]))
        sys.exit('%d erreurs qui valent la bonne réponse ou une autre erreur' % len(problemes))


def appliquer(id8, travaux):
    with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
        m = json.load(f)
    specs = [x for x in m['testSpecs'] if not x['description'].startswith(PREFIXE)]
    for vi, ci, erreurs, nouvelles in travaux:
        m['variations'][vi]['blanks'][ci]['expectedErrors'] = erreurs
        specs += nouvelles
    m['testSpecs'] = specs
    with open(os.path.join(DOSSIER, id8 + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')


verifier()
os.makedirs(DOSSIER, exist_ok=True)
for id8, travaux in LOT.items():
    appliquer(id8, travaux)
print(len(LOT), 'modèles complétés dans', DOSSIER)
