"""Écrit les modèles neufs des objectifs « Signe et inéquations » (23 à 27) du second degré de 1re spé.

Paquets validés par David le 2026-12-27 : docs/wip/objectifs-chapitre-progress.md, « Les deux paquets ».
Les variations viennent de modèles publiés (82e40d16, 33dffa7a, 5397c20f, 9e1d084e, 878d57c5), partagés avec
d'autres niveaux ou séries, qui restent en place.

- Titres « cas 1 » à « cas 4 » (objectif 25) : le titre ne doit pas donner la forme de l'ensemble des solutions.

Usage : python3 docs/wip/questions/objectifs-second-degre-signe.py scripts/questions/1spe-objectifs-second-degre-signe
"""
import sys

from objectifs_second_degre_commun import X, dossier, err, reprendre, spec

SIGNE = 'Fonctions > Second degré > signe'
INEQ = 'Algèbre > Inéquations : second degré'
LECTURE = 'Fonctions > Généralités sur les fonctions > signe'
ecrire = dossier(sys.argv[1], SIGNE)
S = 'scripts/questions/'
FACTORISEE = S + '1gen-series-second-degre-erreurs/82e40d16.json'
LUE = S + '1gen-series-second-degre-erreurs/33dffa7a.json'
TABLEAU = S + '1gen-series-second-degre-erreurs/5397c20f.json'
INEQUATION = S + 'idees-1re-second-degre-publies/9e1d084e.json'
SITUATION = S + 'idees-1re-second-degre-neufs/f7-inequation-en-situation.json'


def modele(nom, titre, description, point, morceaux, **options):
    """`morceaux` : liste de (variation, specs reprises, [(description, réponse, message)…])."""
    variations, specs = [], []
    for i, (v, reprises, ajouts) in enumerate(morceaux):
        variations.append(v)
        specs += [{**s, 'variationIndex': i} for s in reprises]
        specs += [spec(d, i, r, 'incorrect', reprises[0]['variables'], m) for d, r, m in ajouts]
    ecrire(nom, titre, description, point, variations, specs, **options)


def morceau(source, index, ajouts=(), **options):
    v, s = reprendre(source, index, **options)
    return v, s, ajouts


# --- Objectif 23 ------------------------------------------------------------------------------
H23 = "Cherche les racines, puis le signe du coefficient de $x^2$."
modele('O23a-tableau-facteur-u-moins-x', 'Tableau de signes, avec un facteur u − x', 'k(u − x)(x + v) : attention au signe de a.',
       '1SPE-251', [morceau(FACTORISEE, 2, indice='Quel est le coefficient de $x^2$ une fois le produit développé ?')],
       level=2, delay=90)
modele('O23b-tableau-forme-factorisee', 'Tableau de signes, forme factorisée', 'a(x − r)(x − s).', '1SPE-251',
       [morceau(FACTORISEE, 1, indice=H23)], delay=90)
v, s = reprendre(FACTORISEE, 1, indice=H23, variables=[X],
                 remplacer=[('{{if:a==-1|-|}}{{if:a*a>1|{{a}}|}}(x{{eval:-(r);+}})(x{{eval:-(s);+}})',
                             '{{eval:a*x^2-a*(r+s)*x+a*r*s}}')], conditions=['r != 0', 's != 0', 'r != -s'])
v['correction']['steps'][0] = ('$\\Delta={{eval:-a*(r+s);()}}^2-4\\times{{eval:a;()}}\\times{{eval:a*r*s;()}}='
                               '{{eval:a^2*(r-s)^2}}$ : deux racines, ${{r}}$ et ${{s}}$.')
# Les specs reprises qui tirent r = −s ou une racine nulle ne vont plus avec les conditions.
s = [t for t in s if not ({'r', 's'} <= set(t['variables']) and
                          int(t['variables']['r']) in (0, -int(t['variables']['s'])))]
modele('O23c-tableau-forme-developpee', 'Tableau de signes, forme développée', 'ax² + bx + c, deux racines entières.',
       '1SPE-249', [(v, s, [])], level=2, delay=150)

# --- Objectif 24 ------------------------------------------------------------------------------
H24 = "Compare la position de la courbe à l'axe des abscisses."
modele('O24a-signe-sur-un-intervalle', 'Signe sur un intervalle, lu sur la courbe', 'Positif, négatif ou qui change de signe.',
       '1SPE-432',
       [morceau(LUE, 0, indice=H24, remplacer=[
           ('Quel est le signe de $f(x)$ pour $x\\in\\left]{{u}}\\,;{{v}}\\right[$ ?', 'Pour $x\\in\\left]{{u}}\\,;{{v}}\\right[$, $f(x)$ :'),
           ('- strictement positif\n- strictement négatif\n- il change de signe',
            '- est strictement positif\n- est strictement négatif\n- change de signe')])], noeud=LECTURE, delay=45)
modele('O24b-choisir-le-tableau', 'Choisir le tableau de signes qui va avec la courbe', 'Trois tableaux, une courbe.', '1SPE-432',
       [morceau(LUE, 2, indice=H24, remplacer=[('Quel est le tableau de signes de $f(x)$ ?', 'Le tableau de signes de $f(x)$ est :')])],
       noeud=LECTURE, delay=60)
modele('O24c-tableau-lu-sur-une-droite', 'Tableau de signes lu sur une droite', 'Une seule valeur annule f.', '1SPE-432',
       [morceau(TABLEAU, 2)], noeud=LECTURE, delay=60)
modele('O24d-tableau-lu-sur-une-courbe', 'Tableau de signes lu sur une courbe', 'Deux ou trois zéros.', '1SPE-432',
       [morceau(TABLEAU, 0, indice=H24), morceau(TABLEAU, 1, indice=H24)], noeud=LECTURE, level=2, delay=120)
modele('O24e-ensemble-lu-sur-une-courbe', 'Résoudre f(x) ≥ 0 sur une courbe', 'Réunion de deux intervalles.', '1SPE-432',
       [morceau(LUE, 1, indice=H24)], noeud=LECTURE, level=2, delay=90)

# --- Objectif 25 ------------------------------------------------------------------------------
H25 = "Cherche les racines du trinôme, puis dresse son tableau de signes."
M_SIGNE = "Le trinôme est du signe du coefficient de $x^2$ à l'extérieur des racines, du signe contraire entre elles."
M_STRICT = "L'inégalité est stricte : les racines ne sont pas solutions."
M_LARGE = "L'inégalité est large : les racines sont aussi solutions."
M_RAC = 'Attention au signe des racines.'
M_JAMAIS = "Le discriminant est strictement négatif : le trinôme ne s'annule jamais."
M_POS = 'Ce trinôme garde le signe du coefficient de $x^2$ : il est toujours strictement positif.'
M_NUL = "Le trinôme s'annule en sa racine double."
M_COTES = 'De chaque côté de sa racine double, ce trinôme est strictement positif.'


def dehors(r, s, large=False):
    return (']-\\infty;{{%s}}]\\cup[{{%s}};+\\infty[' if large else ']-\\infty;{{%s}}[\\cup]{{%s}};+\\infty[') % (r, s)


def dedans(r, s, large=False):
    return ('[{{%s}};{{%s}}]' if large else ']{{%s}};{{%s}}[') % (r, s)


EXT = [err(dedans('r', 's'), 'Entre les racines', M_SIGNE), err(dehors('r', 's', True), 'Racines incluses', M_STRICT),
       err(dehors('eval:-s', 'eval:-r'), 'Signes des racines', M_RAC)]
SEXT = [('entre les racines', ']-2;3[', M_SIGNE), ('racines incluses', ']-\\infty;-2]\\cup[3;+\\infty[', M_STRICT),
        ('signes', ']-\\infty;-3[\\cup]2;+\\infty[', M_RAC)]
INT = [err(dehors('r', 's', True), 'Extérieur des racines', M_SIGNE), err(dedans('r', 's'), 'Racines exclues', M_LARGE),
       err(dedans('eval:-s', 'eval:-r', True), 'Signes des racines', M_RAC)]
SINT = [('extérieur', ']-\\infty;-2]\\cup[3;+\\infty[', M_SIGNE), ('racines exclues', ']-2;3[', M_LARGE),
        ('signes', '[-3;2]', M_RAC)]


def ineq(index, signe, erreurs, ajouts, conditions=()):
    v, s = reprendre(INEQUATION, index, enonce='${{eval:a*x^2+b*x+c}}%s0$\n\n$S=?$' % signe, indice=H25,
                     erreurs={0: erreurs}, conditions=conditions)
    etapes = [e.replace('\\le ', '\\leqslant ').replace('\\ge ', '\\geqslant ') for e in v['correction']['steps']]
    etapes[0] = 'On note $P(x)$ le membre de gauche. ' + etapes[0]
    v['correction']['steps'] = etapes
    return v, s, ajouts


def resoudre(nom, titre, description, morceaux, **options):
    modele(nom, titre, description, '1SPE-250', morceaux, consigne='Résous.', noeud=INEQ, **options)


resoudre('O25a-inequation-valeurs-exactes', 'Résoudre une inéquation, valeurs exactes', 'Racines avec une racine carrée.',
         [ineq(8, '<', [err(']-\\infty;{{p}}-\\sqrt{ {{r}} }[\\cup]{{p}}+\\sqrt{ {{r}} };+\\infty[', 'Extérieur des racines', M_SIGNE),
                        err('[{{p}}-\\sqrt{ {{r}} };{{p}}+\\sqrt{ {{r}} }]', 'Racines incluses', M_STRICT),
                        err(']{{eval:-p}}-\\sqrt{ {{r}} };{{eval:-p}}+\\sqrt{ {{r}} }[', 'Signes des racines', M_RAC)],
               [('extérieur', ']-\\infty;1-\\sqrt{3}[\\cup]1+\\sqrt{3};+\\infty[', M_SIGNE),
                ('racines incluses', '[1-\\sqrt{3};1+\\sqrt{3}]', M_STRICT),
                ('signes', ']-1-\\sqrt{3};-1+\\sqrt{3}[', M_RAC)])], level=2, delay=180)
resoudre('O25b-inequation-deux-membres', 'Résoudre une inéquation, termes des deux côtés', 'Tout passer dans un membre.',
         [morceau(INEQUATION, 9, [('racines incluses', ']-\\infty;-1]\\cup[4;+\\infty[', M_STRICT)],
                  enonce='${{eval:p*x^2+m*x+n}}>{{eval:q*x^2+u*x+w}}$\n\n$S=?$',
                  erreurs={0: [err(dehors('r', 's', True), 'Racines incluses', M_STRICT)]}, conditions=['r != -s'])],
         level=2, delay=180)
resoudre('O25c-inequation-cas-1', 'Résoudre une inéquation : cas 1', "Solutions à l'extérieur des racines.",
         [ineq(0, '>', EXT, SEXT, ['r != -s']), ineq(3, '<', EXT, SEXT, ['r != -s'])], level=2, delay=150)
resoudre('O25d-inequation-cas-2', 'Résoudre une inéquation : cas 2', 'Solutions entre les racines.',
         [ineq(1, '\\leqslant', INT, SINT, ['r != -s']), ineq(2, '\\geqslant', INT, SINT, ['r != -s'])], level=2, delay=150)
resoudre('O25e-inequation-cas-3', 'Résoudre une inéquation : cas 3', 'Δ < 0 : aucun réel ou tous les réels.',
         [ineq(4, '\\leqslant', [err('\\mathbb{R}', 'Tous les réels', M_POS), err('\\{ {{h}} \\}', 'Sommet pris pour une racine', M_JAMAIS)],
               [('tous les réels', '\\mathbb{R}', M_POS), ('sommet', '\\{1\\}', M_JAMAIS)]),
          ineq(5, '>', [err('\\varnothing', 'Aucun réel', M_POS),
                        err('\\mathbb{R}\\setminus\\{ {{h}} \\}', 'Sommet pris pour une racine', M_JAMAIS)],
               [('aucun réel', '\\varnothing', M_POS), ('sommet', '\\mathbb{R}\\setminus\\{1\\}', M_JAMAIS)])],
         level=2, delay=120)
resoudre('O25f-inequation-cas-4', 'Résoudre une inéquation : cas 4', 'Δ = 0 : racine double.',
         [ineq(6, '>', [err('\\mathbb{R}', 'Racine double oubliée', M_NUL), err('\\varnothing', 'Aucun réel', M_COTES),
                        err(']{{h}};+\\infty[', "Un seul côté", M_COTES)],
               [('racine double oubliée', '\\mathbb{R}', M_NUL), ('aucun réel', '\\varnothing', M_COTES),
                ('un seul côté', ']2;+\\infty[', M_COTES)]),
          ineq(7, '\\leqslant', [err('\\varnothing', 'Racine double oubliée', M_NUL), err('\\mathbb{R}', 'Tous les réels', M_COTES),
                                 err(']-\\infty;{{h}}]', 'Un seul côté', M_COTES)],
               [('racine double oubliée', '\\varnothing', M_NUL), ('tous les réels', '\\mathbb{R}', M_COTES),
                ('un seul côté', ']-\\infty;2]', M_COTES)])], level=2, delay=120)

# --- Objectifs 26 et 27 -----------------------------------------------------------------------
modele('O26-parabole-et-droite', "Parabole au-dessus d'une droite", 'Comparer deux courbes par une inéquation.', '1SPE-250',
       [morceau(SITUATION, 0, [('signes', ']-\\infty;-3[\\cup]1;+\\infty[', M_RAC)],
                remplacer=[('Sur quel ensemble la parabole est-elle strictement au-dessus de la droite ?\n\n$?$',
                            "La parabole est strictement au-dessus de la droite sur l'ensemble $?$.")],
                erreurs={0: [err(dehors('eval:-s', 'eval:-r'), 'Signes des racines', M_RAC)]}, conditions=['r != -s'])],
       noeud=INEQ, level=2, delay=180)
modele('O27a-ensemble-de-definition-racine', "Ensemble de définition d'une racine carrée", '√ d’un trinôme.', '1SPE-250',
       [morceau(SITUATION, 1, remplacer=[('Donne son ensemble de définition (intervalles).\n\n$?$', 'Son ensemble de définition est $?$.')],
                erreurs={0: [err('{{if:a>0|%s|%s}}' % (dehors('eval:-s', 'eval:-r', True), dedans('eval:-s', 'eval:-r', True)),
                                 'Signes des racines', M_RAC)]}, conditions=['r != -s'])],
       noeud=INEQ, level=2, delay=180)
M_INT = "Ce sont les valeurs interdites : l'ensemble de définition est formé de tous les autres réels."
modele('O27b-ensemble-de-definition-quotient', "Ensemble de définition d'un quotient", 'Un trinôme au dénominateur.', '1SPE-250',
       [morceau(SITUATION, 2, [('valeurs interdites données', '\\{-1;3\\}', M_INT)],
                remplacer=[('Donne son ensemble de définition (intervalles, ou $\\mathbb{R}$ privé de valeurs).\n\n$?$',
                            'Son ensemble de définition est $?$.')],
                erreurs={0: [err('\\{ {{r}} ; {{s}} \\}', 'Valeurs interdites données', M_INT)]})],
       noeud=INEQ, level=2, delay=150)
