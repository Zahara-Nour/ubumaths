"""Écrit les 10 modèles neufs du groupe « Équations du premier degré » (objectifs 1 à 4).

Usage : python3 docs/wip/questions/objectifs-2de-equations/g1.py scripts/questions/2de-objectifs-equations-premier-degre
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], AXCX, N)

# --- 1. Dire si un nombre est solution ----------------------------------------------------------------------------------
H1 = 'Remplace $x$ par chaque nombre, avec des parenthèses s\'il est négatif, puis compare les deux membres.'
CARRE_NEG = 'Vérifie le carré : le carré d\'un nombre négatif est positif.'
PAS_EGAUX = 'Remplace $x$ par ce nombre dans les deux membres : ils ne sont pas égaux.'


def test(n, gauche, droite, fin):
    return f'Pour $x={n}$ : à gauche ${ev(gauche % ((n[2:-2],) * gauche.count("%s")))}$, à droite ${ev(droite % ((n[2:-2],) * droite.count("%s")))}$, {fin}.'


G, Dr = 'a*(%s)^2+b*(%s)+c', 'd*(%s)+k'
modele('O1a-solutions-equation', 'Dire si un nombre est solution : une équation', 'Une ou deux solutions parmi quatre nombres.', '2-265',
       [cocher('Coche les solutions de cette équation.\n\n$$x^2{{b;+}}x{{c;+}}={{d}}x{{k;+}}$$', ['${{r}}$', '${{s}}$'],
               [('${{t}}$', 'Signe du carré', CARRE_NEG), ('${{w}}$', 'Membres différents', PAS_EGAUX)],
               [var('a', '1|1'), var('r', '-5..-1'), var('s', '1..6'), var('d', '2..5;±'), var('k', '1..9;±'), var('b', 'eval:d-r-s'), var('c', 'eval:r*s+k'), var('t', 'eval:-r'), var('w', '-6..7')],
               [test('{{r}}', G, Dr, 'donc ${{r}}$ est solution'), test('{{s}}', G, Dr, 'donc ${{s}}$ est solution'), test('{{t}}', G, Dr, 'donc ${{t}}$ n\'est pas solution'), test('{{w}}', G, Dr, 'donc ${{w}}$ n\'est pas solution')],
               H1, ['b != 0', 'c != 0', 't != s', 'w != r', 'w != s', 'w != t']),
        cocher('Coche les solutions de cette équation.\n\n$${{a}}x^2{{c;+}}={{d}}x{{k;+}}$$', ['${{r}}$'],
               [('${{t}}$', 'Signe perdu', PAS_EGAUX), ('${{w}}$', 'Membres différents', PAS_EGAUX), ('${{z}}$', 'Membres différents', PAS_EGAUX)],
               [var('a', '2..3'), var('b', '0|0'), var('r', '-4..-2'), var('d', '2..5'), var('k', '1..9;±'), var('c', 'eval:d*r+k-a*r^2'), var('t', 'eval:-r'), var('w', 'eval:r-1'), var('z', 'eval:r+1')],
               [test('{{r}}', G, Dr, 'donc ${{r}}$ est solution')] + [test(n, G, Dr, f'donc ${n}$ n\'est pas solution') for n in ('{{t}}', '{{w}}', '{{z}}')],
               H1, ['c != 0'] + [f'a*({n})^2+c-d*({n})-k != 0' for n in ('t', 'w', 'z')])],
       [{'a': 1, 'r': -2, 's': 3, 'd': 2, 'k': 4, 'w': 1}, {'a': 2, 'b': 0, 'r': -3, 'd': 2, 'k': 5}], noeud=AXB, delay=120)


def test_ineq(s, t):
    """Deux nombres solutions de chaque sorte, et la borne m ; `t` : signe du coefficient."""
    sens = 1 if (s in (2, 3)) == (t > 0) else -1
    bon = ['${{eval:m%+d*g}}$' % sens, '${{eval:m%+d*f}}$' % sens]
    faux = [('${{eval:m%+d*g}}$' % -sens, 'Mauvais côté', 'Remplace $x$ par ce nombre : l\'inégalité obtenue est fausse.'),
            ('${{eval:m%+d*f}}$' % -sens, 'Mauvais côté', 'Remplace $x$ par ce nombre : l\'inégalité obtenue est fausse.')]
    if s in (1, 3):
        bon.append('${{m}}$')
    else:
        faux.append(('${{m}}$', 'Égalité', 'Pour ce nombre, les deux membres sont égaux, et l\'inégalité est stricte.'))
    borne = 'Pour $x={{m}}$, les deux membres sont égaux à ${{k}}$. ' + ('L\'inégalité est large, donc ${{m}}$ est solution.' if s in (1, 3) else 'L\'inégalité est stricte, donc ${{m}}$ n\'est pas solution.')
    def ligne(o, oui):
        n = o[3 + 5:-3]
        return f'Pour $x={o[1:-1]}$ : ${{{{a}}}}x{{{{b;+}}}}$ vaut ${ev("a*(" + n + ")+b")}$, {"solution" if oui else "pas solution"}.'
    lignes = [ligne(o, True) for o in bon[:2]] + [ligne(f[0], False) for f in faux[:2]]
    return cocher('Coche les solutions de cette inéquation.\n\n$${{a}}x{{b;+}}%s{{k}}$$' % SIGNES[s], bon, faux,
                  [var('q', '2..5'), var('a', 'eval:%d*q' % t), var('b', '1..9;±'), var('m', '-5..5'), var('k', 'eval:a*m+b'), var('g', '1|2'), var('f', 'eval:g+2')],
                  lignes + [borne], 'Remplace $x$ par chaque nombre. Regarde bien si l\'inégalité est stricte ou large.')


modele('O1b-solutions-inequation', 'Dire si un nombre est solution : une inéquation', 'La borne est parmi les nombres proposés.', '2-266',
       [test_ineq(s, t) for s in range(4) for t in (1, -1)],
       [{'q': 3, 'b': 4, 'm': -2, 'g': 1}] * 8, noeud=INEQ_B, delay=90)

# --- 2. x + 7 = 3 ou −4x = 12 -------------------------------------------------------------------------------------------
H2 = 'Quelle opération accompagne $x$ ? Fais l\'opération inverse sur les deux membres.'
SIGNE = 'Vérifie le signe : on divise les deux membres par le nombre qui multiplie $x$, signe compris.'
INVERSE = 'Tu as inversé la division : c\'est le membre de droite qu\'on divise par le nombre qui multiplie $x$.'
OTE = 'Le nombre multiplie $x$ : on divise les deux membres par lui, on ne le soustrait pas.'
DIVISE = 'On divise les deux membres par ${{a}}$ : $x=%s$.'
modele('O2a-ax-egale-b', 'Résoudre une équation ax = b : cas 1', 'Coefficient souvent négatif, solution entière ou fractionnaire.', '2-429',
       [resoudre('{{a}}x={{b}}', ['{{n}}'], [(['{{eval:-n}}'], 'Signe', SIGNE), (['{{eval:b-a}}'], 'Soustraction', OTE)],
                 [var('a', '-9..-2'), var('n', '1..9;±'), var('b', 'eval:a*n')], [DIVISE % '{{n}}'], H2, distinctes('n', '-n', 'b-a')),
        resoudre('-x={{b}}', ['{{eval:-b}}'], [(['{{b}}'], 'Signe', 'Tu as donné la valeur de $-x$ : on cherche celle de $x$.')],
                 [var('b', '2..15;±')], ['Dire que $-x={{b}}$, c\'est dire que $x$ est l\'opposé de ${{b}}$.'], '$x$ et $-x$ sont opposés : de quel nombre connais-tu la valeur ?'),
        resoudre('{{a}}x={{b}}', ['{{eval:b/a}}'], [(['{{eval:-b/a}}'], 'Signe', SIGNE), (['{{eval:a/b}}'], 'Quotient inversé', INVERSE), (['{{eval:b-a}}'], 'Soustraction', OTE)],
                 [var('a', '2..9;±'), var('b', '2..15;±')], [DIVISE % '{{eval:b/a}}'], H2, ['mod(abs(b),abs(a)) != 0', 'b/a-(b-a) != 0', 'b/a+a/b != 0', 'a/b-(b-a) != 0', 'b/a+b-a != 0'])],
       [{'a': -4, 'n': -3}, {'b': 7}, {'a': -6, 'b': 4}], noeud=DEG1, consigne=RESOUS, delay=45)
MULT = 'Tu as multiplié par la fraction : pour isoler $x$, on divise par elle, donc on multiplie par son inverse.'
modele('O2b-x-sur-p-egale-b', 'Résoudre une équation ax = b : cas 2', 'x divisé par un nombre, ou multiplié par une fraction.', '2-429',
       [resoudre('\\dfrac{x}{ {{p}} }={{b}}', ['{{eval:p*b}}'], [(['{{eval:b/p}}'], 'Division', '$x$ est divisé par ${{p}}$ : l\'opération inverse est la multiplication.'), (['{{eval:b-p}}'], 'Soustraction', '$x$ est divisé par ${{p}}$ : l\'opération inverse est la multiplication.')],
                 [var('p', '2..9'), var('b', '2..9;±')], ['On multiplie les deux membres par ${{p}}$ : $x={{eval:p*b}}$.'], H2, ['p*b-b+p != 0']),
        resoudre('\\dfrac{ {{p}} }{ {{q}} }x={{b}}', ['{{eval:b*q/p}}'], [(['{{eval:b*p/q}}'], 'Multiplication par la fraction', MULT), (['{{eval:-b*q/p}}'], 'Signe', 'Vérifie le signe de ta solution en remplaçant $x$ dans l\'équation.')],
                 [var('p', '2..7'), var('q', '2..9'), var('b', '2..9;±')], ['Diviser par $\\dfrac{ {{p}} }{ {{q}} }$, c\'est multiplier par $\\dfrac{ {{q}} }{ {{p}} }$ : $x={{b}}\\times \\dfrac{ {{q}} }{ {{p}} }={{eval:b*q/p}}$.'], H2, ['gcd(p,q) == 1']),
        resoudre('\\dfrac{ {{p}}x }{ {{q}} }={{b}}', ['{{eval:b*q/p}}'], [(['{{eval:b*p/q}}'], 'Multiplication par la fraction', MULT), (['{{eval:b*q}}'], 'Division oubliée', 'Il reste à diviser par ${{p}}$, le nombre qui multiplie $x$.')],
                 [var('p', '-7..-2'), var('q', '3..9'), var('b', '2..9;±')], ['On multiplie les deux membres par ${{q}}$ : ${{p}}x={{eval:b*q}}$.', 'On divise par ${{p}}$ : $x={{eval:b*q/p}}$.'], H2, ['gcd(abs(p),q) == 1'])],
       [{'p': 5, 'b': -2}, {'p': 2, 'q': 3, 'b': 4}, {'p': -2, 'q': 5, 'b': 4}], noeud=DEG1, consigne=RESOUS, delay=60)

# --- 3. 5x − 2 = 3x + 8 -------------------------------------------------------------------------------------------------
H3 = 'Regroupe les termes en $x$ d\'un côté et les nombres de l\'autre.'
DEPLACE = 'Un nombre qui change de membre change de signe : vérifie celui que tu as déplacé.'
REGROUPE = 'Un terme en $x$ qui change de membre change de signe : vérifie ton regroupement.'
FINAL = 'Vérifie le signe de ta solution : remplace $x$ par ta valeur dans les deux membres.'
F3 = '{{a}}x{{b;+}}={{c}}x{{d;+}}'
E3 = [(['{{eval:(d+b)/(a-c)}}'], 'Nombre déplacé', DEPLACE), (['{{eval:(d-b)/(a+c)}}'], 'Terme en x déplacé', REGROUPE), (['{{eval:(b-d)/(a-c)}}'], 'Signe final', FINAL)]
C3 = ['a != c', 'a+c != 0', 'd != 0', 'd != b', 'd+b != 0', '(d+b)*(a+c)-(d-b)*(a-c) != 0', '(b-d)*(a+c)-(d-b)*(a-c) != 0']
S3 = ['On regroupe : ${{eval:a-c}}x={{eval:d-b}}$.', 'On divise par ${{eval:a-c}}$ : $x={{eval:(d-b)/(a-c)}}$.']
modele('O3a-ax-b-egale-cx-d', 'Résoudre une équation ax + b = cx + d : cas 1', 'Une seule solution, entière ou fractionnaire.', '2-279',
       [resoudre(F3, ['{{eval:(d-b)/(a-c)}}'], E3, [var('a', '2..9;±'), var('c', '2..9;±'), var('n', '1..6;±'), var('b', '1..9;±'), var('d', 'eval:(a-c)*n+b')], S3, H3, C3 + ['abs(a-c) != 1'], True),
        resoudre(F3, ['{{eval:(d-b)/(a-c)}}'], E3, [var('a', '2..9;±'), var('c', '2..9;±'), var('b', '1..9;±'), var('d', '1..9;±')], S3, H3, C3 + ['mod(abs(d-b),abs(a-c)) != 0'], True)],
       [{'a': 5, 'c': 3, 'n': 5, 'b': -2}, {'a': 2, 'c': 5, 'b': 3, 'd': -4}], consigne=RESOUS, delay=75)
FAUX0 = 'Les $x$ s\'éliminent : il ne reste pas une valeur de $x$, mais une égalité entre deux nombres. Est-elle vraie ?'
F3B = '{{a}}x{{b;+}}={{c}}x{{d;+}}{{g;+}}x'
V3B = [var('c', '2..6;±'), var('g', '2..6;±'), var('a', 'eval:c+g'), var('b', '1..9;±')]
modele('O3b-termes-eliminent', 'Résoudre une équation ax + b = cx + d : cas 2', 'Des termes s\'éliminent : aucune solution, tous les réels, ou 0.', '2-279',
       [resoudre(F3B, VIDE, [(['0'], 'Zéro', FAUX0), (REELS, 'Tous les réels', FAUX0)], V3B + [var('d', '1..9;±')],
                 ['À droite, on réduit : ${{a}}x{{b;+}}={{a}}x{{d;+}}$.', 'On retire ${{a}}x$ des deux membres : ${{b}}={{d}}$, ce qui est toujours faux.'], H3, ['a != 0', 'abs(a) != 1', 'd != b'], True),
        resoudre(F3B, REELS, [(['0'], 'Zéro', FAUX0), (VIDE, 'Aucune solution', FAUX0)], V3B + [var('d', 'eval:b')],
                 ['À droite, on réduit : ${{a}}x{{b;+}}={{a}}x{{d;+}}$.', 'Les deux membres sont les mêmes : l\'égalité est vraie pour tous les réels.'], H3, ['a != 0', 'abs(a) != 1'], True),
        resoudre(F3, ['0'], [(VIDE, 'Aucune solution', 'Ce sont les nombres qui s\'éliminent, pas les $x$ : il reste un nombre fois $x$ égal à $0$.'), (REELS, 'Tous les réels', 'Les deux membres sont égaux pour une seule valeur de $x$ : essaie avec $x=1$.')],
                 [var('a', '2..9;±'), var('c', '2..9;±'), var('b', '1..9;±'), var('d', 'eval:b')], ['On regroupe : ${{eval:a-c}}x=0$.', 'On divise par ${{eval:a-c}}$ : $x=0$.'], H3, ['a != c', 'abs(a-c) != 1'], True)],
       [{'c': 3, 'g': 2, 'b': 4, 'd': -1}, {'c': 3, 'g': -5, 'b': 4}, {'a': 5, 'c': 3, 'b': 4}], consigne=RESOUS, delay=75)

# --- 4. Parenthèses ou fractions ----------------------------------------------------------------------------------------
H4 = 'Écris d\'abord une équation sans parenthèses ni fraction, puis regroupe les $x$.'
DISTR = 'Le nombre devant la parenthèse multiplie chacun des deux termes de la parenthèse.'
MOINS = 'Un signe moins devant une parenthèse change le signe de chacun de ses termes.'
modele('O4a-parentheses', 'Résoudre une équation avec parenthèses ou fractions : cas 1', 'Un nombre en facteur devant une parenthèse.', '2-279',
       [resoudre('{{k}}(x{{b;+}})={{c}}x{{d;+}}', ['{{n}}'], [(['{{eval:(d-b)/(k-c)}}'], 'Distribution incomplète', DISTR), (['{{eval:(d+k*b)/(k-c)}}'], 'Nombre déplacé', DEPLACE)],
                 [var('k', '2..6;±'), var('b', '1..6;±'), var('c', '2..9;±'), var('n', '1..6;±'), var('d', 'eval:(k-c)*n+k*b')],
                 ['On développe : ${{k}}x{{eval:k*b;+}}={{c}}x{{d;+}}$.', 'On regroupe : ${{eval:k-c}}x={{eval:d-k*b}}$, donc $x={{n}}$.'], H4, ['abs(k-c) > 1', 'd != 0', 'd-b-n*(k-c) != 0', 'd+k*b-n*(k-c) != 0', 'd+k*b-(d-b) != 0']),
        resoudre('{{k}}({{m}}x{{b;+}})={{c}}x{{d;+}}', ['{{eval:(d-k*b)/(k*m-c)}}'], [(['{{eval:(d-b)/(k*m-c)}}'], 'Distribution incomplète', DISTR), (['{{eval:(d+k*b)/(k*m-c)}}'], 'Nombre déplacé', DEPLACE)],
                 [var('k', '2..5;±'), var('m', '2..4'), var('b', '1..6;±'), var('c', '2..9;±'), var('d', '1..9;±')],
                 ['On développe : ${{eval:k*m}}x{{eval:k*b;+}}={{c}}x{{d;+}}$.', 'On regroupe : ${{eval:k*m-c}}x={{eval:d-k*b}}$, donc $x={{eval:(d-k*b)/(k*m-c)}}$.'], H4, ['abs(k*m-c) > 1', 'abs(k*m-c) < 13', 'd-k*b != 0', 'd+k*b-(d-b) != 0'])],
       [{'k': 3, 'b': -2, 'c': 5, 'n': 4}, {'k': 2, 'm': 3, 'b': 1, 'c': 2, 'd': 5}], consigne=RESOUS, delay=90)
modele('O4b-moins-parenthese', 'Résoudre une équation avec parenthèses ou fractions : cas 2', 'Un signe moins devant une parenthèse.', '2-279',
       [resoudre('{{k}}-({{a}}x{{b;+}})={{c}}x{{d;+}}', ['{{eval:(k-b-d)/(a+c)}}'], [(['{{eval:(k+b-d)/(a+c)}}'], 'Second terme de la parenthèse', MOINS), (['{{eval:(d+b-k)/(a+c)}}'], 'Signe final', FINAL)],
                 [var('k', '2..9'), var('a', '2..6;±'), var('b', '1..9;±'), var('c', '2..6;±'), var('d', '1..9;±')],
                 ['On enlève la parenthèse : ${{k}}{{eval:-a;+}}x{{eval:-b;+}}={{c}}x{{d;+}}$.', 'On regroupe : ${{eval:-a-c}}x={{eval:d-k+b}}$, donc $x={{eval:(k-b-d)/(a+c)}}$.'], H4, ['abs(a+c) > 1', 'k-b-d != 0', 'k+b-d-(d+b-k) != 0']),
        resoudre('{{a}}x-({{c}}x{{b;+}})={{d}}', ['{{eval:(d+b)/(a-c)}}'], [(['{{eval:(d-b)/(a-c)}}'], 'Second terme de la parenthèse', MOINS), (['{{eval:(d+b)/(a+c)}}'], 'Premier terme de la parenthèse', MOINS)],
                 [var('a', '2..9'), var('c', '2..6;±'), var('b', '1..9;±'), var('d', '1..9;±')],
                 ['On enlève la parenthèse : ${{a}}x{{eval:-c;+}}x{{eval:-b;+}}={{d}}$.', 'On regroupe : ${{eval:a-c}}x={{eval:d+b}}$, donc $x={{eval:(d+b)/(a-c)}}$.'], H4, ['abs(a-c) > 1', 'a+c != 0', 'd+b != 0', '(d-b)*(a+c)-(d+b)*(a-c) != 0'])],
       [{'k': 7, 'a': 2, 'b': -3, 'c': 3, 'd': 5}, {'a': 5, 'c': 2, 'b': -4, 'd': 8}], consigne=RESOUS, delay=90)
PAS_MULT = 'Pour supprimer le dénominateur, on multiplie tout le membre de droite par ce dénominateur.'
modele('O4c-un-quotient', 'Résoudre une équation avec parenthèses ou fractions : cas 3', 'Un quotient dans le membre de gauche.', '2-279',
       [resoudre('\\dfrac{ {{a}}x{{b;+}} }{ {{c}} }={{d}}', ['{{eval:(c*d-b)/a}}'], [(['{{eval:(c*d+b)/a}}'], 'Nombre déplacé', DEPLACE), (['{{eval:(d-b)/a}}'], 'Multiplication oubliée', PAS_MULT)],
                 [var('a', '2..6;±'), var('b', '1..9;±'), var('c', '2..6'), var('d', '2..6;±')],
                 ['On multiplie les deux membres par ${{c}}$ : ${{a}}x{{b;+}}={{eval:c*d}}$.', 'Donc ${{a}}x={{eval:c*d-b}}$ et $x={{eval:(c*d-b)/a}}$.'], H4, ['c*d-b != 0', 'c*d+b-d+b != 0']),
        resoudre('\\dfrac{ {{a}}x{{b;+}} }{ {{c}} }=\\dfrac{ {{d}} }{ {{q}} }', ['{{eval:(c*d-b*q)/(a*q)}}'], [(['{{eval:(c*d+b*q)/(a*q)}}'], 'Nombre déplacé', DEPLACE), (['{{eval:(c*d-b)/(a*q)}}'], 'Produit en croix incomplet', 'Dans le produit en croix, ${{q}}$ multiplie tout le numérateur de gauche.')],
                 [var('a', '2..5'), var('b', '1..6;±'), var('c', '2..6'), var('d', '1..7'), var('q', '2..6')],
                 ['Les produits en croix sont égaux : ${{q}}({{a}}x{{b;+}})={{eval:c*d}}$.', 'On développe : ${{eval:a*q}}x{{eval:b*q;+}}={{eval:c*d}}$, donc $x={{eval:(c*d-b*q)/(a*q)}}$.'], H4, ['gcd(d,q) == 1', 'c != q', 'c*d-b*q != 0', 'b*q+b != 0'])],
       [{'a': 2, 'b': -1, 'c': 3, 'd': 5}, {'a': 2, 'b': -1, 'c': 3, 'd': 5, 'q': 4}], consigne=RESOUS, delay=100)
TOUS = 'On multiplie chaque terme par le même nombre, y compris celui qui n\'a pas de $x$.'
modele('O4d-deux-denominateurs', 'Résoudre une équation avec parenthèses ou fractions : cas 4', 'Deux dénominateurs.', '2-279',
       [resoudre('\\dfrac{x}{ {{p}} }{{b;+}}=\\dfrac{x}{ {{q}} }', ['{{eval:b*p*q/(p-q)}}'], [(['{{eval:b/(p-q)}}'], 'Nombre non multiplié', TOUS), (['{{eval:-b*p*q/(p-q)}}'], 'Signe', FINAL)],
                 [var('p', '2..7'), var('q', '2..7'), var('b', '1..6;±')],
                 ['On multiplie chaque terme par ${{eval:p*q}}$ : ${{q}}x{{eval:b*p*q;+}}={{p}}x$.', 'On regroupe : ${{eval:q-p}}x={{eval:-b*p*q}}$, donc $x={{eval:b*p*q/(p-q)}}$.'], H4, ['p != q', 'gcd(p,q) == 1']),
        resoudre('\\dfrac{x}{ {{p}} }+\\dfrac{x}{ {{q}} }={{b}}', ['{{eval:b*p*q/(p+q)}}'], [(['{{eval:b/(p+q)}}'], 'Nombre non multiplié', TOUS), (['{{eval:b*(p+q)/2}}'], 'Dénominateurs ajoutés', 'On n\'ajoute pas les dénominateurs : mets d\'abord les deux fractions au même dénominateur.')],
                 [var('p', '2..7'), var('q', '2..7'), var('b', '1..9;±')],
                 ['On multiplie chaque terme par ${{eval:p*q}}$ : ${{q}}x+{{p}}x={{eval:b*p*q}}$.', 'On regroupe : ${{eval:p+q}}x={{eval:b*p*q}}$, donc $x={{eval:b*p*q/(p+q)}}$.'], H4, ['p != q', 'gcd(p,q) == 1'])],
       [{'p': 2, 'q': 3, 'b': 1}, {'p': 2, 'q': 3, 'b': 4}], consigne=RESOUS, delay=100)
