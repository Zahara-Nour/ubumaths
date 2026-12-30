"""Écrit les 16 modèles neufs du groupe « Produit nul et carrés » (objectifs 6 à 10).

Usage : python3 docs/wip/questions/objectifs-2de-equations/g2.py scripts/questions/2de-objectifs-equations-produit-carres
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], PRODUIT, N)

# --- 6. Produit nul -----------------------------------------------------------------------------------------------------
H6 = 'Un produit est nul quand l\'un de ses facteurs est nul.'
SIGNES_SOL = 'Vérifie les signes : remplace $x$ par chacune de tes valeurs, l\'un des facteurs doit s\'annuler.'
OUBLI = 'Un produit est nul si l\'un ou l\'autre de ses facteurs est nul : chaque facteur donne une solution.'
COEF = 'Tu as écrit que chaque facteur vaut $0$ : il reste à diviser par le nombre qui multiplie $x$.'
A, C = '{{eval:-b/a}}', '{{eval:-d/c}}'
modele('O6a-produit-nul', 'Résoudre une équation produit nul : cas 1', 'Deux facteurs du premier degré.', '2-267',
       [resoudre('({{a}}x{{b;+}})(x{{d;+}})=0', [A, '{{eval:-d}}'], [(['{{eval:b/a}}', '{{d}}'], 'Signes', SIGNES_SOL), ([A], 'Un facteur oublié', OUBLI), (['{{eval:-b}}', '{{eval:-d}}'], 'Division oubliée', COEF)],
                 [var('a', '2..6'), var('b', '1..9;±'), var('d', '1..9;±')], ['${{a}}x{{b;+}}=0$ ou $x{{d;+}}=0$.', 'Donc $x=%s$ ou $x={{eval:-d}}$.' % A], H6, ['b-a*d != 0', 'b != d', 'b+a*d != 0', 'b/a+d != 0']),
        resoudre('({{a}}x{{b;+}})({{c}}x{{d;+}})=0', [A, C], [(['{{eval:b/a}}', '{{eval:d/c}}'], 'Signes', SIGNES_SOL), ([A], 'Un facteur oublié', OUBLI), (['{{eval:-b}}', '{{eval:-d}}'], 'Division oubliée', COEF)],
                 [var('a', '2..6'), var('b', '1..9;±'), var('c', '2..6;±'), var('d', '1..9;±')], ['${{a}}x{{b;+}}=0$ ou ${{c}}x{{d;+}}=0$.', 'Donc $x=%s$ ou $x=%s$.' % (A, C)], H6, ['b*c-a*d != 0', 'b != d', 'b*c+a*d != 0'])],
       [{'a': 2, 'b': -1, 'd': 3}, {'a': 3, 'b': 5, 'c': -2, 'd': 7}], consigne=RESOUS, delay=60)
ZERO = 'Le facteur $x$ peut valoir $0$, et alors le produit est nul : il manque une solution.'
PRIS = 'Le nombre ${{a}}$ n\'est pas une solution : c\'est $x$ qui doit valoir $0$ dans le premier facteur.'
modele('O6b-facteur-x', 'Résoudre une équation produit nul : cas 2', 'L\'un des facteurs est un multiple de x.', '2-267',
       [resoudre('{{a}}x(x{{d;+}})=0', ['0', '{{eval:-d}}'], [(['{{eval:-d}}'], 'Solution 0 oubliée', ZERO), (['0', '{{d}}'], 'Signe', SIGNES_SOL), (['{{a}}', '{{eval:-d}}'], 'Coefficient pris pour solution', PRIS)],
                 [var('a', '2..9;±'), var('d', '1..9;±')], ['${{a}}x=0$ ou $x{{d;+}}=0$.', 'Donc $x=0$ ou $x={{eval:-d}}$.'], H6, ['a+d != 0']),
        resoudre('{{a}}x({{c}}x{{d;+}})=0', ['0', C], [([C], 'Solution 0 oubliée', ZERO), (['0', '{{eval:d/c}}'], 'Signe', SIGNES_SOL), (['{{a}}', C], 'Coefficient pris pour solution', PRIS)],
                 [var('a', '2..9;±'), var('c', '2..6;±'), var('d', '1..9;±')], ['${{a}}x=0$ ou ${{c}}x{{d;+}}=0$.', 'Donc $x=0$ ou $x=%s$.' % C], H6, ['a*c+d != 0'])],
       [{'a': 3, 'd': 5}, {'a': 3, 'c': 2, 'd': 5}], consigne=RESOUS, delay=60)
UNE = 'Les deux facteurs du carré sont les mêmes : ils s\'annulent pour la même valeur de $x$.'
modele('O6c-facteur-carre', 'Résoudre une équation produit nul : cas 3', 'Un facteur au carré : une seule solution.', '2-267',
       [resoudre('({{a}}x{{b;+}})^2=0', [A], [([A, '{{eval:b/a}}'], 'Deux solutions', UNE), (['{{eval:b/a}}'], 'Signe', SIGNES_SOL), (['{{eval:-b}}'], 'Division oubliée', COEF)],
                 [var('a', '2..6'), var('b', '1..9;±')], ['Un carré est nul quand le nombre élevé au carré est nul : ${{a}}x{{b;+}}=0$.', 'Donc $x=%s$.' % A], H6),
        resoudre('{{k}}(x{{b;+}})^2=0', ['{{eval:-b}}'], [(['{{eval:-b}}', '{{b}}'], 'Deux solutions', UNE), (['{{b}}'], 'Signe', SIGNES_SOL), (['0', '{{eval:-b}}'], 'Solution 0 en trop', 'Le premier facteur est un nombre non nul : il ne donne pas de solution.')],
                 [var('k', '2..9;±'), var('b', '1..9;±')], ['${{k}}$ n\'est pas nul, donc $x{{b;+}}=0$.', 'Donc $x={{eval:-b}}$.'], H6)],
       [{'a': 2, 'b': -3}, {'k': 5, 'b': -4}], consigne=RESOUS, delay=60)

# --- 7. x² = a ----------------------------------------------------------------------------------------------------------
H7 = 'Combien de nombres ont ce carré ? Pense au signe.'
NEG = 'Deux nombres opposés ont le même carré : il manque une solution.'
MOITIE = '$x^2$ n\'est pas le double de $x$ : cherche les nombres dont le carré est le membre de droite.'
RACINE = 'Tu as gardé le nombre tel quel : cherche les nombres dont il est le carré.'
AUCUN = 'Un carré n\'est jamais négatif : regarde le signe du membre de droite.'
modele('O7a-carre-parfait', 'Résoudre une équation x² = a : cas 1', 'a est le carré d\'un entier ou d\'une fraction.', '2-281',
       [resoudre('x^2={{eval:n^2}}', ['{{eval:-n}}', '{{n}}'], [(['{{n}}'], 'Solution négative oubliée', NEG), (['{{eval:n^2/2}}'], 'Moitié', MOITIE), (['{{eval:-n^2}}', '{{eval:n^2}}'], 'Racine oubliée', RACINE)],
                 [var('n', '3..12')], ['${{n}}$ et $-{{n}}$ ont pour carré ${{eval:n^2}}$.'], H7, vide=True),
        resoudre('x^2=\\dfrac{ {{eval:p^2}} }{ {{eval:q^2}} }', ['{{eval:-p/q}}', '{{eval:p/q}}'], [(['{{eval:p/q}}'], 'Solution négative oubliée', NEG), (['{{eval:p^2/(2*q^2)}}'], 'Moitié', MOITIE)],
                 [var('p', '1..9'), var('q', '2..9')], ['$\\dfrac{ {{p}} }{ {{q}} }$ et $-\\dfrac{ {{p}} }{ {{q}} }$ ont pour carré $\\dfrac{ {{eval:p^2}} }{ {{eval:q^2}} }$.'], H7, ['gcd(p,q) == 1', 'p-2*q != 0'], True)],
       [{'n': 7}, {'p': 3, 'q': 2}], noeud=CARRE, consigne=RESOUS, delay=45)
RA = '\\sqrt{ {{a}} }'
modele('O7b-carre-non-parfait', 'Résoudre une équation x² = a : cas 2', 'a n\'est pas le carré d\'un entier : valeurs exactes.', '2-281',
       [resoudre('x^2={{a}}', ['-' + RA, RA], [([RA], 'Solution négative oubliée', NEG), (['{{eval:a/2}}'], 'Moitié', MOITIE), (['{{eval:-a}}', '{{a}}'], 'Racine oubliée', RACINE)],
                 [var('a', '2|3|5|6|7|10|11|13|14|15|17|19|21|22|23')], ['$%s$ et $-%s$ ont pour carré ${{a}}$.' % (RA, RA)], H7, vide=True)],
       [{'a': 7}], noeud=CARRE, consigne=RESOUS, delay=45)
modele('O7c-negatif-ou-nul', 'Résoudre une équation x² = a : cas 3', 'a est négatif ou nul.', '2-281',
       [resoudre('x^2={{eval:-n^2}}', VIDE, [(['{{eval:-n}}', '{{n}}'], 'Signe ignoré', AUCUN), (['{{eval:-n}}'], 'Signe ignoré', AUCUN)], [var('n', '2..10')], ['Un carré n\'est jamais négatif : aucun nombre n\'a pour carré ${{eval:-n^2}}$.'], H7, vide=True),
        resoudre('x^2=-{{a}}', VIDE, [(['-' + RA, RA], 'Signe ignoré', AUCUN), (['-' + RA], 'Signe ignoré', AUCUN)], [var('a', '2|3|5|6|7|10|11|13')], ['Un carré n\'est jamais négatif : aucun nombre n\'a pour carré $-{{a}}$.'], H7, vide=True),
        resoudre('x^2=0', ['0'], [(VIDE, 'Aucune solution', '$0$ est le carré d\'un nombre : lequel ?')], [], ['Le seul nombre dont le carré est $0$ est $0$.'], H7, vide=True)],
       [{'n': 4}, {'a': 5}, {}], noeud=CARRE, consigne=RESOUS, delay=45)

# --- 8. 3x² − 12 = 0 ou (x − 1)² = 5 --------------------------------------------------------------------------------------
H8 = 'Ramène-toi à un carré égal à un nombre. Combien de nombres ont ce carré ?'
RM = '\\sqrt{ {{m}} }'
DIV8 = 'Il reste à diviser les deux membres par ${{a}}$ avant de chercher $x$.'
modele('O8a-deux-solutions', 'Se ramener à x² = a : cas 1', 'ax² − b = 0, deux solutions.', '2-281',
       [resoudre('{{a}}x^2-{{b}}=0', ['{{eval:-n}}', '{{n}}'], [(['{{n}}'], 'Solution négative oubliée', NEG), (['-\\sqrt{ {{b}} }', '\\sqrt{ {{b}} }'], 'Division oubliée', DIV8), (VIDE, 'Signe', 'En passant à droite, le nombre change de signe : il devient positif.')],
                 [var('a', '2..6'), var('n', '2..9'), var('b', 'eval:a*n^2')], ['${{a}}x^2={{b}}$, donc $x^2={{eval:n^2}}$.', '${{n}}$ et $-{{n}}$ ont pour carré ${{eval:n^2}}$.'], H8, vide=True),
        resoudre('{{a}}x^2-{{b}}=0', ['-' + RM, RM], [([RM], 'Solution négative oubliée', NEG), (['{{eval:-m}}', '{{m}}'], 'Racine oubliée', RACINE.replace('le nombre tel quel', 'la valeur de $x^2$')), (VIDE, 'Signe', 'En passant à droite, le nombre change de signe : il devient positif.')],
                 [var('a', '2..6'), var('m', '2|3|5|6|7|10|11|13'), var('b', 'eval:a*m')], ['${{a}}x^2={{b}}$, donc $x^2={{m}}$.', '$%s$ et $-%s$ ont pour carré ${{m}}$.' % (RM, RM)], H8, vide=True),
        resoudre('{{eval:q^2}}x^2-{{eval:p^2}}=0', ['{{eval:-p/q}}', '{{eval:p/q}}'], [(['{{eval:p/q}}'], 'Solution négative oubliée', NEG), (['{{eval:-p}}', '{{p}}'], 'Division oubliée', 'Il reste à diviser les deux membres par ${{eval:q^2}}$ avant de chercher $x$.')],
                 [var('q', '2..5'), var('p', '1..9')], ['${{eval:q^2}}x^2={{eval:p^2}}$, donc $x^2=\\dfrac{ {{eval:p^2}} }{ {{eval:q^2}} }$.', '$\\dfrac{ {{p}} }{ {{q}} }$ et $-\\dfrac{ {{p}} }{ {{q}} }$ ont ce carré.'], H8, ['gcd(p,q) == 1'], True)],
       [{'a': 3, 'n': 2}, {'a': 3, 'm': 5}, {'q': 2, 'p': 3}], noeud=CARRE, consigne=RESOUS, delay=75)
modele('O8b-aucune-ou-une', 'Se ramener à x² = a : cas 2', 'Aucune solution, ou seulement 0.', '2-281',
       [resoudre('{{a}}x^2{{b;+}}=0', VIDE, [(['{{eval:-n}}', '{{n}}'], 'Signe perdu', 'En passant à droite, le nombre change de signe : $x^2$ serait négatif.'), (['{{eval:-n}}'], 'Signe perdu', 'En passant à droite, le nombre change de signe : $x^2$ serait négatif.')],
                 [var('a', '2..6'), var('n', '1..6'), var('b', 'eval:a*n^2')], ['${{a}}x^2={{eval:-b}}$, donc $x^2={{eval:-n^2}}$.', 'Un carré n\'est jamais négatif : il n\'y a pas de solution.'], H8, vide=True),
        resoudre('{{c}}-{{a}}x^2={{d}}', VIDE, [(['{{eval:-n}}', '{{n}}'], 'Signe perdu', 'Vérifie les signes quand tu isoles $x^2$ : un carré n\'est jamais négatif.')],
                 [var('a', '2..5'), var('n', '1..5'), var('c', '1..9'), var('d', 'eval:c+a*n^2')], ['$-{{a}}x^2={{eval:d-c}}$, donc $x^2={{eval:-n^2}}$.', 'Un carré n\'est jamais négatif : il n\'y a pas de solution.'], H8, vide=True),
        resoudre('{{a}}x^2{{b;+}}={{b}}', ['0'], [(VIDE, 'Aucune solution', 'Il reste $x^2=0$ : cette équation a une solution.')],
                 [var('a', '2..9;±'), var('b', '1..9;±')], ['${{a}}x^2=0$, donc $x^2=0$.', 'Le seul nombre dont le carré est $0$ est $0$.'], H8, vide=True)],
       [{'a': 3, 'n': 2}, {'a': 2, 'n': 3, 'c': 5}, {'a': 4, 'b': -7}], noeud=CARRE, consigne=RESOUS, delay=75)
RK = '\\sqrt{ {{k}} }'
PAREN = 'Tu as trouvé les valeurs de la parenthèse : il reste à en déduire celles de $x$.'
SIGNE_C = 'Vérifie le signe quand tu passes de la parenthèse à $x$.'
C8 = '{{eval:-b}}'
modele('O8c-parenthese-au-carre', 'Se ramener à x² = a : cas 3', '(x − c)² = k.', '2-281',
       [resoudre('(x{{b;+}})^2={{eval:n^2}}', ['{{eval:-b-n}}', '{{eval:-b+n}}'], [(['{{eval:-b+n}}'], 'Une solution oubliée', 'Deux nombres opposés ont le même carré : la parenthèse peut valoir deux nombres.'), (['{{eval:b-n}}', '{{eval:b+n}}'], 'Signe', SIGNE_C), (['{{eval:-n}}', '{{n}}'], 'Parenthèse non résolue', PAREN)],
                 [var('b', '1..9;±'), var('n', '2..9')], ['$x{{b;+}}={{n}}$ ou $x{{b;+}}=-{{n}}$.', 'Donc $x={{eval:-b+n}}$ ou $x={{eval:-b-n}}$.'], H8, vide=True),
        resoudre('(x{{b;+}})^2={{k}}', [C8 + '-' + RK, C8 + '+' + RK], [([C8 + '+' + RK], 'Une solution oubliée', 'Deux nombres opposés ont le même carré : la parenthèse peut valoir deux nombres.'), (['{{b}}-' + RK, '{{b}}+' + RK], 'Signe', SIGNE_C), (['-' + RK, RK], 'Parenthèse non résolue', PAREN)],
                 [var('b', '1..9;±'), var('k', '2|3|5|6|7|10|11')], ['$x{{b;+}}=%s$ ou $x{{b;+}}=-%s$.' % (RK, RK), 'Donc $x=%s+%s$ ou $x=%s-%s$.' % (C8, RK, C8, RK)], H8, vide=True)],
       [{'b': -1, 'n': 4}, {'b': -1, 'k': 5}], noeud=CARRE, consigne=RESOUS, delay=90)

# --- 9. x² = 3x ---------------------------------------------------------------------------------------------------------
H9 = 'Regroupe tout dans le membre de gauche, puis factorise.'
PERDU0 = 'Tu as divisé par $x$, qui peut valoir $0$ : il manque une solution.'
S0 = 'Vérifie le signe de la solution non nulle, en la remplaçant dans l\'équation.'
RB = '{{eval:b/a}}'
modele('O9a-facteur-x', 'Résoudre en factorisant : cas 1', 'x en facteur commun : la solution 0 à ne pas perdre.', '2-267',
       [resoudre('x^2={{b}}x', ['0', '{{b}}'], [(['{{b}}'], 'Solution 0 perdue', PERDU0), (['0', '{{eval:-b}}'], 'Signe', S0)],
                 [var('b', '2..12;±')], ['$x^2{{eval:-b;+}}x=0$, donc $x(x{{eval:-b;+}})=0$.', 'Donc $x=0$ ou $x={{b}}$.'], H9),
        resoudre('{{a}}x^2={{b}}x', ['0', RB], [([RB], 'Solution 0 perdue', PERDU0), (['0', '{{eval:-b/a}}'], 'Signe', S0), (['0', '{{eval:a/b}}'], 'Quotient inversé', 'Tu as inversé la division dans la seconde solution.')],
                 [var('a', '2..6'), var('b', '2..12;±')], ['${{a}}x^2{{eval:-b;+}}x=0$, donc $x({{a}}x{{eval:-b;+}})=0$.', 'Donc $x=0$ ou $x=%s$.' % RB], H9, ['abs(b) != a']),
        resoudre('{{a}}x^2{{b;+}}x=0', ['0', '{{eval:-b/a}}'], [(['{{eval:-b/a}}'], 'Solution 0 perdue', PERDU0), (['0', RB], 'Signe', S0), (['0', '{{eval:-a/b}}'], 'Quotient inversé', 'Tu as inversé la division dans la seconde solution.')],
                 [var('a', '2..6'), var('b', '2..12;±')], ['On factorise : $x({{a}}x{{b;+}})=0$.', 'Donc $x=0$ ou $x={{eval:-b/a}}$.'], H9, ['abs(b) != a'])],
       [{'b': 3}, {'a': 2, 'b': -7}, {'a': 3, 'b': 5}], consigne=RESOUS, delay=75)
COMMUN = 'Tu as divisé par le facteur commun, qui peut valoir $0$ : il manque une solution.'
AUTRE = 'Le facteur commun donne une solution, l\'autre facteur en donne une aussi.'
R1, R2 = '{{eval:(d-b)/(1-c)}}', '{{eval:-(c+f)/(b+d)}}'
modele('O9b-facteur-parenthese', 'Résoudre en factorisant : cas 2', 'Un facteur commun entre parenthèses.', '2-267',
       [resoudre('(x{{a;+}})(x{{b;+}})=(x{{a;+}})({{c}}x{{d;+}})', ['{{eval:-a}}', R1], [([R1], 'Division par le facteur commun', COMMUN), (['{{eval:-a}}'], 'Second facteur oublié', AUTRE), (['{{a}}', R1], 'Signe', 'Vérifie le signe de la solution donnée par le facteur commun.')],
                 [var('a', '1..9;±'), var('b', '1..9;±'), var('c', '2..5'), var('d', '1..9;±')],
                 ['On regroupe et on factorise : $(x{{a;+}})(x{{b;+}}-({{c}}x{{d;+}}))=0$, c\'est-à-dire $(x{{a;+}})({{eval:1-c}}x{{eval:b-d;+}})=0$.', 'Donc $x={{eval:-a}}$ ou $x=%s$.' % R1], H9, ['b != d', '(d-b)+a*(1-c) != 0', '(d-b)-a*(1-c) != 0', 'a != b']),
        resoudre('(x{{a;+}})({{b}}x{{c;+}})+(x{{a;+}})({{d}}x{{f;+}})=0', ['{{eval:-a}}', R2], [([R2], 'Division par le facteur commun', COMMUN), (['{{eval:-a}}'], 'Second facteur oublié', AUTRE), (['{{eval:-a}}', '{{eval:(c+f)/(b+d)}}'], 'Signe', 'Vérifie le signe de la solution donnée par le second facteur.')],
                 [var('a', '1..9;±'), var('b', '2..5'), var('c', '1..9;±'), var('d', '1..5'), var('f', '1..9;±')],
                 ['On factorise : $(x{{a;+}})({{b}}x{{c;+}}+{{d}}x{{f;+}})=0$, c\'est-à-dire $(x{{a;+}})({{eval:b+d}}x{{eval:c+f;+}})=0$.', 'Donc $x={{eval:-a}}$ ou $x=%s$.' % R2], H9, ['c+f != 0', 'c+f-a*(b+d) != 0', 'c+f+a*(b+d) != 0'])],
       [{'a': 1, 'b': -2, 'c': 2, 'd': 3}, {'a': 1, 'b': 2, 'c': -3, 'd': 1, 'f': 4}], consigne=RESOUS, delay=100)

# --- 10. Choisir la méthode ---------------------------------------------------------------------------------------------
ETAPES = ['Écrire que l\'un des facteurs est nul.', 'Chercher les nombres qui ont ce carré.', 'Regrouper les $x$ d\'un côté, puis isoler $x$.', 'Tout passer à gauche, puis factoriser.', 'Développer d\'abord, puis réduire.']
NOMS = ['Produit nul', 'Carré', 'Premier degré', 'Factoriser', 'Développer']
MSG = ['Cette règle demande un produit égal à $0$.', 'Il faudrait un carré seul, égal à un nombre.', 'Il faudrait que l\'équation soit du premier degré, sans produit à développer.',
       'Il n\'y a pas de facteur commun à mettre en évidence.', 'Développer ne rapproche pas de la solution : regarde la forme de l\'équation.']


def premiere(juste, formule, variables, pourquoi, conditions=None, messages=None):
    m = {**dict(enumerate(MSG)), **(messages or {})}
    return qcm('Quelle première étape mène le plus vite aux solutions de cette équation ?\n\n$$%s$$' % formule, ETAPES, juste, {i: (NOMS[i], m[i]) for i in range(5) if i != juste}, variables,
               [pourquoi, 'La première étape : ' + ETAPES[juste][0].lower() + ETAPES[juste][1:]], 'Y a-t-il un carré, un produit, un facteur commun ? À quoi le membre de droite est-il égal ?', conditions)


def methode(lettre, nom, juste, variations, valeurs, point, noeud):
    modele(f'O10{lettre}-{nom}', f'Choisir la première étape pour résoudre une équation : cas {"abcde".index(lettre) + 1}', 'Cinq mêmes choix pour tous les cas.', point, variations, valeurs, noeud=noeud, delay=45)


DEJA = {3: 'L\'équation est déjà factorisée, et le membre de droite est nul.', 4: 'Le produit est déjà égal à $0$ : développer éloigne de la solution.'}
methode('a', 'etape-1', 0, [premiere(0, '({{a}}x{{b;+}})(x{{d;+}})=0', [var('a', '2..6'), var('b', '1..9;±'), var('d', '1..9;±')], 'C\'est un produit égal à $0$.', messages=DEJA),
                            premiere(0, '{{a}}x(x{{d;+}})=0', [var('a', '2..9;±'), var('d', '1..9;±')], 'C\'est un produit égal à $0$.', messages=DEJA)], [{'a': 2, 'b': -1, 'd': 3}, {'a': 4, 'd': -3}], '2-267', PRODUIT)
SEUL = {3: 'C\'est possible, mais plus long : le carré est déjà seul.', 4: 'Le carré est déjà seul : développer éloigne de la solution.', 2: 'Il y a un carré : ce n\'est pas une équation du premier degré.'}
methode('b', 'etape-2', 1, [premiere(1, 'x^2={{a}}', [var('a', '2..40')], 'Un carré est seul à gauche, un nombre est seul à droite.', messages=SEUL),
                            premiere(1, '(x{{b;+}})^2={{a}}', [var('a', '2..40'), var('b', '1..9;±')], 'Un carré est seul à gauche, un nombre est seul à droite.', messages=SEUL)], [{'a': 7}, {'a': 9, 'b': -2}], '2-281', CARRE)
methode('c', 'etape-3', 2, [premiere(2, '{{a}}x{{b;+}}={{c}}x{{d;+}}', [var('a', '2..9;±'), var('b', '1..9;±'), var('c', '2..9;±'), var('d', '1..9;±')], 'C\'est une équation du premier degré, sans carré ni produit.', ['a != c', 'b != d'], {4: 'Il n\'y a rien à développer.'}),
                            premiere(2, '{{b}}{{a;+}}x={{d}}', [var('a', '2..9;±'), var('b', '1..9;±'), var('d', '1..9;±')], 'C\'est une équation du premier degré, sans carré ni produit.', ['b != d'], {4: 'Il n\'y a rien à développer.'})], [{'a': 4, 'b': -3, 'c': 2, 'd': 1}, {'a': 4, 'b': 3, 'd': 8}], '2-279', AXCX)
FACT = {0: 'Le membre de droite n\'est pas nul : on ne peut pas encore utiliser cette règle.', 1: 'Le membre de droite dépend de $x$ : ce n\'est pas un carré égal à un nombre.', 2: 'Ce n\'est pas une équation du premier degré.', 4: 'Il y a un facteur commun : mieux vaut le garder que développer.'}
methode('d', 'etape-4', 3, [premiere(3, 'x^2={{a}}x', [var('a', '2..9;±')], '$x$ est un facteur commun aux deux membres.', messages={**FACT, 4: 'Il n\'y a rien à développer.'}),
                            premiere(3, '(x{{a;+}})(x{{b;+}})=(x{{a;+}})({{c}}x{{d;+}})', [var('a', '1..9;±'), var('b', '1..9;±'), var('c', '2..5'), var('d', '1..9;±')], '$x{{a;+}}$ est un facteur commun aux deux membres.', ['a != b', 'b != d'], FACT)], [{'a': 3}, {'a': 1, 'b': -2, 'c': 2, 'd': 3}], '2-267', PRODUIT)
DEV = {0: 'Le membre de droite n\'est pas nul : on ne peut pas utiliser cette règle.', 1: 'Le membre de droite dépend de $x$ : ce n\'est pas un carré égal à un nombre.', 2: 'Il faut d\'abord développer pour voir que les $x^2$ s\'éliminent.', 3: 'Les deux membres n\'ont pas de facteur commun.'}
methode('e', 'etape-5', 4, [premiere(4, '(x{{a;+}})(x{{b;+}})=x^2{{c;+}}', [var('a', '1..9;±'), var('b', '1..9;±'), var('c', '1..9;±')], 'En développant, on obtient $x^2$ dans les deux membres : il s\'élimine.', ['a+b != 0', 'a != b'], DEV),
                            premiere(4, '(x{{a;+}})^2=x^2{{c;+}}', [var('a', '1..9;±'), var('c', '2|3|5|6|7|8')], 'En développant, on obtient $x^2$ dans les deux membres : il s\'élimine.', messages=DEV)], [{'a': -1, 'b': 2, 'c': 5}, {'a': 2, 'c': 8}], '2-267', PRODUIT)
