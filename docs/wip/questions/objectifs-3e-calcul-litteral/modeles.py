"""Écrit les 43 modèles neufs des objectifs « Développer et factoriser » de 3e, un dossier par groupe.

Usage : python3 docs/wip/questions/objectifs-3e-calcul-litteral/modeles.py
Paquets validés : docs/wip/objectifs-3e-calcul-litteral-progress.md, étape 2. Briques reprises du lot de 2de.
Une fois l'`id` écrit en tête des JSON, ne plus relancer : corriger le JSON.
"""
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.join(ICI, '..', '..', '..', '..')
sys.path.insert(0, os.path.join(ICI, '..', 'objectifs-2de-calcul-algebrique'))

from commun import calcul, case, choix, distinctes, err, ev, groupe, qcm, spec, var, variation  # noqa: E402

LITTERAL = 'Algèbre > Calcul littéral'
REDUIRE = LITTERAL + ' > réduction'
OPPOSE = LITTERAL + ' > opposé d\'une expression'
DEVELOPPER = LITTERAL + ' > développement'
FACTORISER = LITTERAL + ' > factorisation'
IDENTITES = LITTERAL + ' > identités remarquables'
VARIABLES = 'Algorithmique > Variables et instructions > variables et affectation'


def lot(nom, noeud):
    return groupe(os.path.join(RACINE, 'scripts/questions/3e-objectifs-calcul-litteral-' + nom), noeud, ('3',))


def titre(nom, cas=None):
    """Le même titre existe souvent en 2de à la même difficulté : « (3e) » l'en distingue."""
    return nom + (' : cas %d' % cas if cas else '') + ' (3e)'


def grands(*expressions):
    """Coefficients devant une lettre : ni 0, ni 1, ni −1."""
    return ['abs(%s) > 1' % x for x in expressions]


def nommee(consigne, formule, attendu, erreurs, variables, etapes, hint, conditions=None, forme=None):
    """Expression longue : nommée, la case vient dessous (coupée sur téléphone sinon)."""
    return variation(consigne + '$$A=%s$$\n\n$$A=?$$' % formule, variables, [case(attendu, [err(*x) for x in erreurs], forme)], etapes, hint, conditions)


def cocher(enonce, justes, faux, variables, etapes, hint, conditions=None):
    """`justes` : options à cocher ; `faux` : (option, nom, message)."""
    n = len(justes)
    return variation(enonce + '\n\n' + choix(justes + [f[0] for f in faux], plusieurs=True), variables,
                     [case(';'.join(map(str, range(n))), [err(str(n + k), f[1], f[2]) for k, f in enumerate(faux)])], etapes, hint, conditions)


# ===== Groupe 1 : réduire une expression =====================================================================
modele = lot('reduire', REDUIRE)
RED = 'Réduis.'

# --- 1 : somme ou produit
H1 = 'Cherche la dernière opération à effectuer quand on remplace $x$ par un nombre.'
DERNIERE = ('Addition ou soustraction en dernier', 'La dernière opération est une addition ou une soustraction : c\'est une somme.')
modele('O1-somme-ou-produit', titre('Reconnaître les produits'), 'Cocher les produits parmi cinq expressions.', None,
       [cocher('Coche les expressions qui sont des produits.', ['$(x+{{a}})(x-{{b}})$', '$(x+{{b}})^2$'],
               [('$%s$' % f, *DERNIERE) for f in ('{{c}}-(x+{{a}})(x+{{b}})', 'x^2+{{c}}x', '{{c}}(x+{{a}})+{{b}}')], [var('a', '2..9'), var('b', '2..9'), var('c', '2..9')],
               ['Un produit se termine par une multiplication. Le carré $(x+{{b}})^2$ est un produit : c\'est $(x+{{b}})\\times(x+{{b}})$.', 'Dans les trois autres expressions, on termine par une addition ou une soustraction : ce sont des sommes.'], H1, ['a != b']),
        cocher('Coche les expressions qui sont des produits.', ['${{c}}(x-{{a}})$', '$x(x+{{b}})$'],
               [('$%s$' % f, *DERNIERE) for f in ('{{c}}x-{{a}}', '(x+{{a}})(x-{{b}})+{{c}}', '(x+{{b}})^2-{{a}}')], [var('a', '2..9'), var('b', '2..9'), var('c', '2..9')],
               ['Un produit se termine par une multiplication : ${{c}}(x-{{a}})={{c}}\\times(x-{{a}})$ et $x(x+{{b}})=x\\times(x+{{b}})$.', 'Dans les trois autres expressions, on termine par une addition ou une soustraction : ce sont des sommes.'], H1, ['a != b'])],
       [{'a': 3, 'b': 2, 'c': 5}, {'a': 4, 'b': 3, 'c': 5}], delay=45, noeud=LITTERAL)

# --- 2 : réduire un produit
H2 = 'Dans un produit, multiplie les nombres entre eux, puis les lettres entre elles.'
SIGNE = 'Compte les facteurs négatifs pour trouver le signe du produit.'
modele('O2a-produit', titre('Réduire un produit', 1), 'Un signe moins et des puissances de x.', '3-012',
       [calcul('{{a}}x^2\\times(-{{b}}x)', '-%sx^3' % ev('a*b'), [('-%sx^2' % ev('a*b'), 'Puissances de x mal multipliées', 'Compte les facteurs : il y a deux fois $x$ dans le premier terme et une fois dans le second.'), ('%sx^3' % ev('a*b'), 'Erreur de signe', SIGNE), ('%sx^3' % ev('a-b'), 'Coefficients additionnés', 'Dans un produit, les nombres se multiplient.')],
               [var('a', '2..9'), var('b', '2..9')], ['Les nombres : ${{a}}\\times(-{{b}})=-%s$.' % ev('a*b'), 'Les lettres : $x^2\\times x=x^3$.', 'Le résultat est $-%sx^3$.' % ev('a*b')], H2, grands('a-b'))],
       [{'a': 3, 'b': 5}], consigne=RED, delay=30)
modele('O2b-produit', titre('Réduire un produit', 2), 'Deux lettres.', '3-012',
       [calcul('-{{m}}ab\\times{{n}}b', '-%sab^2' % ev('m*n'), [('-%sab' % ev('m*n'), 'Un facteur b oublié', 'La lettre $b$ apparaît dans les deux facteurs.'), ('-%sab' % ev('2*m*n'), 'b × b = 2b', 'Un nombre multiplié par lui-même donne son carré, pas son double.'), ('%sab^2' % ev('m*n'), 'Erreur de signe', SIGNE)],
               [var('m', '2..9'), var('n', '2..9')], ['Les nombres : $-{{m}}\\times{{n}}=-%s$.' % ev('m*n'), 'Les lettres : $ab\\times b=ab^2$.', 'Le résultat est $-%sab^2$.' % ev('m*n')], H2)],
       [{'m': 4, 'n': 2}], consigne=RED, delay=30)
modele('O2c-produit', titre('Réduire un produit', 3), 'Carré d\'un produit.', '3-012',
       [calcul('(-{{a}}x)^2', '%sx^2' % ev('a^2'), [('-%sx^2' % ev('a^2'), 'Erreur de signe', 'Un nombre multiplié par lui-même donne un résultat positif.'), ('{{a}}x^2', 'Coefficient non élevé au carré', 'Le carré porte sur toute la parenthèse, nombre compris.'), ('-%sx' % ev('2*a'), 'Double au lieu du carré', 'Élever au carré, c\'est multiplier par lui-même, pas doubler.')],
               [var('a', '3..9')], ['$(-{{a}}x)^2=(-{{a}}x)\\times(-{{a}}x)$.', 'Les nombres : $(-{{a}})\\times(-{{a}})=%s$. Les lettres : $x\\times x=x^2$.' % ev('a^2'), 'Le résultat est $%sx^2$.' % ev('a^2')], 'Écris le carré comme un produit de deux facteurs égaux.')],
       [{'a': 3}], consigne=RED, delay=30)

# --- 3 : réduire une somme
S3 = 'Réduis l\'expression ; si ce n\'est pas possible, recopie-la.\n\n'
H3 = 'On regroupe seulement les termes semblables : ceux qui ont la même partie littérale.'
modele('O3a-somme', titre('Réduire une somme', 1), 'Termes semblables à regrouper.', None,
       [nommee(S3, '{{a}}x^2-{{b}}x+{{c}}-{{d}}x^2+{{g}}x', '%sx^2%sx+{{c}}' % (ev('a-d'), ev('g-b', '+')), [('%sx^3+{{c}}' % ev('a-d+g-b'), 'Termes en x² et en x regroupés', 'Un terme en $x^2$ et un terme en $x$ ne s\'additionnent pas.'), ('%sx^2%sx+{{c}}' % (ev('a+d'), ev('g-b', '+')), 'Signe du second terme en x²', 'Garde le signe écrit devant chaque terme quand tu les regroupes.'), ('%sx^2+%sx+{{c}}' % (ev('a-d'), ev('g+b')), 'Signe du premier terme en x', 'Garde le signe écrit devant chaque terme quand tu les regroupes.')],
               [var('a', '5..9'), var('b', '2..9'), var('c', '1..9'), var('d', '2..4'), var('g', '2..9')], ['Les termes en $x^2$ : ${{a}}x^2-{{d}}x^2=%sx^2$.' % ev('a-d'), 'Les termes en $x$ : $-{{b}}x+{{g}}x=%sx$.' % ev('g-b'), 'Le résultat est $%sx^2%sx+{{c}}$.' % (ev('a-d'), ev('g-b', '+'))], H3, grands('a-d', 'g-b', 'a-d+g-b'))],
       [{'a': 5, 'b': 3, 'c': 2, 'd': 2, 'g': 7}], delay=45)
modele('O3b-somme', titre('Réduire une somme', 2), 'Rien à regrouper.', None,
       [nommee(S3, '{{a}}x^2+{{b}}x', '{{a}}x^2+{{b}}x', [('%sx^3' % ev('a+b'), 'Exposants additionnés', 'Un terme en $x^2$ et un terme en $x$ ne s\'additionnent pas.'), ('%sx^2' % ev('a+b'), 'Tout en x²', 'Un terme en $x^2$ et un terme en $x$ ne s\'additionnent pas.')],
               [var('a', '2..9'), var('b', '2..9')], ['Il y a un terme en $x^2$ et un terme en $x$ : ils ne sont pas semblables.', 'L\'expression est déjà réduite : $A={{a}}x^2+{{b}}x$.'], H3),
        nommee(S3, '{{a}}x+{{b}}', '{{a}}x+{{b}}', [('%sx' % ev('a+b'), 'Nombre ajouté au terme en x', 'Un terme en $x$ et un nombre seul ne s\'additionnent pas.'), (ev('a+b'), 'Lettre oubliée', 'Un terme en $x$ et un nombre seul ne s\'additionnent pas.')],
               [var('a', '2..9'), var('b', '2..9')], ['Il y a un terme en $x$ et un nombre seul : ils ne sont pas semblables.', 'L\'expression est déjà réduite : $A={{a}}x+{{b}}$.'], H3)],
       [{'a': 3, 'b': 4}] * 2, delay=30)

# --- 4 : simplifier un quotient
S4 = 'Simplifie le plus possible (%s).\n\n'
NUL = '$x$ ne vaut pas $0$'
H4 = 'Écris le numérateur et le dénominateur comme des produits, puis cherche les facteurs communs.'
V4 = [var('g', '2..5'), var('m', '2..7'), var('n', '2..7'), var('p', 'eval:g*m'), var('q', 'eval:g*n')]
PREMIERS = ['gcd(m,n) == 1']
FORME4 = {'pattern': 'u/v', 'acceptable': 'u'}
INVERSE = ('Quotient inversé', 'Le quotient est inversé : ce qui est au dénominateur y reste.')


def quotient(haut, bas, rh, rb, faux, etapes, cond, extra=(), conditions=()):
    r = '\\frac{ %s }{ %s }' % (rh, rb)
    return calcul('\\dfrac{ %s }{ %s }' % (haut, bas), r, [('\\frac{ %s }{ %s }' % (h, b), nom, m) for h, b, nom, m in faux], V4 + list(extra), etapes + ['Le résultat est $\\dfrac{ %s }{ %s }$.' % (rh, rb)], H4, PREMIERS + list(conditions), avant=S4 % cond)


NOMBRES = '$\\dfrac{ {{p}} }{ {{q}} }=\\dfrac{ {{g}}\\times{{m}} }{ {{g}}\\times{{n}} }$ : on simplifie par ${{g}}$.'
modele('O4a-quotient', titre('Simplifier un quotient avec des lettres', 1), 'La lettre reste au numérateur.', '3-012',
       [quotient('{{p}}x^2', '{{q}}x', '{{m}}x', '{{n}}', [('{{m}}x^2', '{{n}}', 'Lettre non simplifiée', 'La lettre aussi se simplifie : elle est au numérateur et au dénominateur.'), ('{{m}}', '{{n}}', 'Lettre disparue', 'Il y a deux facteurs $x$ en haut et un seul en bas.'), ('{{n}}x', '{{m}}', *INVERSE)],
                 [NOMBRES, 'Pour les lettres : $x^2=x\\times x$, on simplifie une fois par $x$.'], NUL)], [{'g': 2, 'm': 4, 'n': 3}], delay=45)
modele('O4b-quotient', titre('Simplifier un quotient avec des lettres', 2), 'La lettre reste au dénominateur.', '3-012',
       [quotient('{{p}}x', '{{q}}x^2', '{{m}}', '{{n}}x', [('{{m}}x', '{{n}}', 'Lettre au numérateur', 'Il y a plus de facteurs $x$ en bas qu\'en haut : où reste-t-il un $x$ ?'), ('{{m}}', '{{n}}', 'Lettre disparue', 'Il y a deux facteurs $x$ en bas et un seul en haut.'), ('{{n}}x', '{{m}}', *INVERSE)],
                 [NOMBRES, 'Pour les lettres : $x^2=x\\times x$, on simplifie une fois par $x$.'], NUL)], [{'g': 5, 'm': 3, 'n': 2}], delay=45)
A4 = [var('a', '1..9')]
O4C = [quotient('{{p}}(x+{{a}})', '{{q}}', '{{m}}(x+{{a}})', '{{n}}', [('{{m}}x+{{a}}', '{{n}}', 'Parenthèses oubliées', 'La parenthèse entière est un facteur : garde-la.'), ('{{n}}(x+{{a}})', '{{m}}', *INVERSE)],
                ['Le numérateur est le produit de ${{p}}$ par $(x+{{a}})$.', NOMBRES], 'écris un seul quotient, sans développer', A4),
       quotient('{{p}}(x+{{a}})', '{{q}}(x+{{a}})', '{{m}}', '{{n}}', [('{{m}}(x+{{a}})', '{{n}}', 'Parenthèse non simplifiée en bas', 'La parenthèse est un facteur commun au numérateur et au dénominateur.'), ('{{n}}', '{{m}}', *INVERSE)],
                ['La parenthèse $(x+{{a}})$ est un facteur commun : on simplifie.', NOMBRES], '$x$ ne vaut pas $-{{a}}$', A4)]
O4C[1]['blanks'][0]['acceptDecimal'] = True  # 0,6 pour 3/5 : aucune forme n'est demandée
modele('O4c-quotient', titre('Simplifier un quotient avec des lettres', 3), 'Une parenthèse en facteur.', '3-012',
       O4C,
       [{'g': 3, 'm': 2, 'n': 3, 'a': 2}] * 2, delay=60)

# --- 5 : opposé sans parenthèses
S5 = 'Écris sans parenthèses.\n\n'
H5 = 'Le signe moins devant la parenthèse change le signe de chaque terme.'
UN = 'Seul le premier terme a changé de signe : tous doivent changer.'
modele('O5-oppose', titre('Écrire l\'opposé d\'une expression sans parenthèses'), 'Deux ou trois termes.', '3-011',
       [calcul('-({{b}}-{{a}}x)', '-{{b}}+{{a}}x', [('-{{b}}-{{a}}x', 'Un seul signe changé', UN), ('{{b}}-{{a}}x', 'Aucun signe changé', H5), ('{{b}}+{{a}}x', 'Premier signe oublié', 'Le premier terme doit changer de signe lui aussi.')], [var('a', '2..9'), var('b', '1..9')],
               ['Chaque terme change de signe : ${{b}}$ devient $-{{b}}$ et $-{{a}}x$ devient $+{{a}}x$.', '$-({{b}}-{{a}}x)=-{{b}}+{{a}}x$.'], H5, avant=S5),
        calcul('-({{a}}x^2-{{b}}x+{{c}})', '-{{a}}x^2+{{b}}x-{{c}}', [('-{{a}}x^2-{{b}}x+{{c}}', 'Un seul signe changé', UN), ('-{{a}}x^2+{{b}}x+{{c}}', 'Dernier signe oublié', 'Le dernier terme doit changer de signe lui aussi.')], [var('a', '2..9'), var('b', '2..9'), var('c', '1..9')],
               ['Chaque terme change de signe.', '$-({{a}}x^2-{{b}}x+{{c}})=-{{a}}x^2+{{b}}x-{{c}}$.'], H5, avant=S5)],
       [{'a': 4, 'b': 5}, {'a': 2, 'b': 3, 'c': 1}], delay=30, noeud=OPPOSE)

# --- 6 : supprimer les parenthèses, puis réduire
S6 = 'Supprime les parenthèses, puis réduis.\n\n'
modele('O6a-parentheses', titre('Supprimer les parenthèses, puis réduire', 1), 'Un signe moins devant la parenthèse.', '3-011',
       [nommee(S6, '{{a}}x-({{b}}x-{{c}})', '%sx+{{c}}' % ev('a-b'), [('%sx-{{c}}' % ev('a-b'), 'Un seul signe changé', UN), ('%sx-{{c}}' % ev('a+b'), 'Aucun signe changé', H5)], [var('a', '2..9'), var('b', '2..9'), var('c', '1..9')],
               ['Le signe moins change les signes : $A={{a}}x-{{b}}x+{{c}}$.', 'On réduit : $A=%sx+{{c}}$.' % ev('a-b')], H5, grands('a-b'))], [{'a': 5, 'b': 2, 'c': 5}], delay=45, noeud=OPPOSE)
modele('O6b-parentheses', titre('Supprimer les parenthèses, puis réduire', 2), 'Un signe plus et un signe moins à la suite.', '3-011',
       [nommee(S6, '{{a}}x+({{b}}-{{c}}x)-({{d}}x-{{g}})', '%sx+%s' % (ev('a-c-d'), ev('b+g')), [('%sx%s' % (ev('a-c-d'), ev('b-g', '+')), 'Un seul signe changé derrière le moins', 'Le signe moins change le signe de chaque terme de la seconde parenthèse.'), ('%sx%s' % (ev('a-c+d'), ev('b-g', '+')), 'Aucun signe changé derrière le moins', 'Le signe moins change le signe de chaque terme de la seconde parenthèse.'), ('%sx%s' % (ev('a+c-d'), ev('g-b', '+')), 'Signes changés derrière le plus', 'Un signe plus devant une parenthèse ne change aucun signe.')],
               [var('a', '2..9'), var('b', '1..9'), var('c', '2..9'), var('d', '2..9'), var('g', '1..9')], ['Après le signe plus, rien ne change ; après le signe moins, tous les signes changent.', '$A={{a}}x+{{b}}-{{c}}x-{{d}}x+{{g}}$.', 'On réduit : $A=%sx+%s$.' % (ev('a-c-d'), ev('b+g'))], 'Regarde le signe placé devant chaque parenthèse.', grands('a-c-d', 'a-c+d', 'a+c-d') + ['b != g'])],
       [{'a': 4, 'b': 2, 'c': 3, 'd': 5, 'g': 6}], delay=60, noeud=OPPOSE)

# ===== Groupe 2 : développer =================================================================================
modele = lot('developper', DEVELOPPER)
DEV = 'Développe et réduis.'
H7 = 'Multiplie chaque terme de la première parenthèse par chaque terme de la seconde.'
CROISES = 'Il manque des produits : il y en a quatre à calculer.'


def tri(a, b, c):
    return '%sx^2%sx%s' % (ev(a), ev(b, '+'), ev(c, '+'))


def developper(formule, r, faux, variables, etapes, hint, conditions=(), longue=False):
    faux = [(tri(*t), nom, m) for t, nom, m in faux]
    fin = ['Le résultat est $%s$.' % tri(*r)]
    conditions = grands(r[1]) + ['(%s) != 0' % r[2]] + list(conditions)
    if longue:
        return nommee('', formule, tri(*r), faux, variables, etapes + fin, hint, conditions)
    return calcul(formule, tri(*r), faux, variables, etapes + fin, hint, conditions)


# --- 7 : produit de deux parenthèses
modele('O7a-double-distributivite', titre('Développer un produit de deux parenthèses', 1), 'Que des signes plus.', '3-013',
       [calcul('({{a}}x+{{b}})(x+{{c}})', '{{a}}x^2+%sx+%s' % (ev('a*c+b'), ev('b*c')), [('{{a}}x^2+%s' % ev('b*c'), 'Produits croisés oubliés', CROISES), ('{{a}}x^2+%sx+%s' % (ev('a*c'), ev('b*c')), 'Un produit oublié', CROISES), ('{{a}}x^2+%sx+%s' % (ev('a*c+b'), ev('b+c')), 'Nombres additionnés', 'Les deux nombres seuls se multiplient, ils ne s\'additionnent pas.')],
               [var('a', '2..6'), var('b', '2..9'), var('c', '2..9')], ['Les quatre produits : $({{a}}x+{{b}})(x+{{c}})={{a}}x^2+%sx+{{b}}x+%s$.' % (ev('a*c'), ev('b*c')), 'On regroupe les termes en $x$ : $%s+{{b}}=%s$.' % (ev('a*c'), ev('a*c+b')), 'Le résultat est ${{a}}x^2+%sx+%s$.' % (ev('a*c+b'), ev('b*c'))], H7, distinctes('b*c', 'b+c'))],
       [{'a': 2, 'b': 3, 'c': 5}], consigne=DEV, delay=60)
modele('O7b-double-distributivite', titre('Développer un produit de deux parenthèses', 2), 'Des signes moins, termes dans un autre ordre.', '3-013',
       [developper('({{a}}x-{{b}})({{c}}-x)', ('-a', 'a*c+b', '-b*c'), [(('-a', 'a*c-b', '-b*c'), 'Signe d\'un produit de deux négatifs', 'Le produit de deux nombres négatifs est positif : revois le produit des deux termes précédés d\'un signe moins.'), (('-a', 'a*c+b', 'b*c'), 'Signe du nombre seul', 'Le nombre seul vient d\'un produit de signes contraires.'), (('a', 'a*c+b', '-b*c'), 'Signe du terme en x²', 'Dans la seconde parenthèse, $x$ est précédé d\'un signe moins.')],
                   [var('a', '2..6'), var('b', '2..9'), var('c', '2..9')], ['Les quatre produits : $({{a}}x-{{b}})({{c}}-x)=%sx-{{a}}x^2-%s+{{b}}x$.' % (ev('a*c'), ev('b*c')), 'On regroupe les termes en $x$ : $%s+{{b}}=%s$.' % (ev('a*c'), ev('a*c+b'))], H7, grands('a*c-b'))],
       [{'a': 3, 'b': 2, 'c': 4}], consigne=DEV, delay=75)

# --- 8 : carré d'une somme ou d'une différence
H8 = 'Le résultat a trois termes : les deux carrés et le double produit.'


def carre(s):
    f = '({{a}}x%s{{b}})^2' % s
    r = '%sx^2%s%sx+%s' % (ev('a^2'), s, ev('2*a*b'), ev('b^2'))
    faux = [('%sx^2+%s' % (ev('a^2'), ev('b^2')), 'Double produit oublié', 'Il manque le double produit.'), ('{{a}}x^2%s%sx+%s' % (s, ev('2*a*b'), ev('b^2')), 'Coefficient non élevé au carré', 'Le premier carré porte aussi sur le nombre devant la lettre.')]
    faux.append(('%sx^2+%sx+%s' % (ev('a^2'), ev('a*b'), ev('b^2')), 'Double produit sans le double', 'Le produit des deux termes apparaît deux fois.') if s == '+' else ('%sx^2-%sx-%s' % (ev('a^2'), ev('2*a*b'), ev('b^2')), 'Erreur de signe', 'Un carré est positif : le dernier terme s\'ajoute.'))
    return calcul(f, r, faux, [var('a', '2..6'), var('b', '2..9')], ['Les carrés : $({{a}}x)^2=%sx^2$ et ${{b}}^2=%s$.' % (ev('a^2'), ev('b^2')), 'Le double produit : $2\\times{{a}}x\\times{{b}}=%sx$.' % ev('2*a*b'), 'Le résultat est $%s$.' % r], H8)


T8 = 'Développer le carré d\'une somme ou d\'une différence'
modele('O8a-carre', titre(T8, 1), 'Carré d\'une somme.', '3-016', [carre('+')], [{'a': 3, 'b': 2}], consigne=DEV, delay=60, noeud=IDENTITES)
modele('O8b-carre', titre(T8, 2), 'Carré d\'une différence.', '3-016', [carre('-')], [{'a': 2, 'b': 5}], consigne=DEV, delay=60, noeud=IDENTITES)

# --- 9 : (a + b)(a − b)
H9 = 'Les deux parenthèses ne diffèrent que par un signe : quelle identité remarquable reconnais-tu ?'
CARRE9 = 'Le carré porte aussi sur le nombre devant la lettre.'
V9 = [var('a', '2..7'), var('b', '2..9')]
modele('O9-somme-par-difference', titre('Développer le produit d\'une somme par une différence'), 'Différence de deux carrés, dans les deux ordres.', '3-016',
       [calcul('({{a}}x+{{b}})({{a}}x-{{b}})', '%sx^2-%s' % (ev('a^2'), ev('b^2')), [('{{a}}x^2-%s' % ev('b^2'), 'Coefficient non élevé au carré', CARRE9), ('%sx^2+%s' % (ev('a^2'), ev('b^2')), 'Erreur de signe', 'Le produit des deux nombres seuls est négatif.'), ('%sx^2-%sx+%s' % (ev('a^2'), ev('2*a*b'), ev('b^2')), 'Pris pour un carré', 'Les deux parenthèses sont différentes : ce n\'est pas un carré.')], V9,
               ['On reconnaît le produit d\'une somme par une différence : le résultat est la différence des deux carrés.', '$({{a}}x)^2=%sx^2$ et ${{b}}^2=%s$.' % (ev('a^2'), ev('b^2')), 'Le résultat est $%sx^2-%s$.' % (ev('a^2'), ev('b^2'))], H9),
        calcul('({{b}}-{{a}}x)({{b}}+{{a}}x)', '%s-%sx^2' % (ev('b^2'), ev('a^2')), [('%s-{{a}}x^2' % ev('b^2'), 'Coefficient non élevé au carré', CARRE9), ('%sx^2-%s' % (ev('a^2'), ev('b^2')), 'Ordre inversé', 'Regarde quel terme est précédé d\'un signe moins dans la première parenthèse.'), ('%s+%sx^2' % (ev('b^2'), ev('a^2')), 'Erreur de signe', 'Le produit des deux termes en $x$ est négatif.')], V9,
               ['On reconnaît le produit d\'une somme par une différence : le résultat est la différence des deux carrés.', '${{b}}^2=%s$ et $({{a}}x)^2=%sx^2$.' % (ev('b^2'), ev('a^2')), 'Le résultat est $%s-%sx^2$.' % (ev('b^2'), ev('a^2'))], H9, ['a != b'])],
       [{'a': 3, 'b': 5}] * 2, consigne=DEV, delay=45, noeud=IDENTITES)

# --- 10 : développer et réduire
T10 = 'Développer et réduire une expression'
modele('O10a-terme-et-produit', titre(T10, 1), 'Un terme, puis un produit.', '3-013',
       [developper('{{d}}x+(x+{{a}})({{b}}x-{{c}})', ('b', 'a*b-c+d', '-a*c'), [(('b', 'a*b-c+d', 'a*c'), 'Signe du nombre seul', 'Le nombre seul vient d\'un produit de signes contraires.'), (('b', 'a*b+c+d', '-a*c'), 'Signe d\'un produit', 'Dans la seconde parenthèse, le nombre est précédé d\'un signe moins.'), (('b', 'a*b-c', '-a*c'), 'Premier terme oublié', 'N\'oublie pas le terme écrit avant le produit.')],
                   [var('a', '2..7'), var('b', '2..5'), var('c', '1..9'), var('d', '2..9')], ['La multiplication est prioritaire : $(x+{{a}})({{b}}x-{{c}})={{b}}x^2-{{c}}x+%sx-%s$.' % (ev('a*b'), ev('a*c')), 'On regroupe les termes en $x$ : ${{d}}-{{c}}+%s=%s$.' % (ev('a*b'), ev('a*b-c+d'))], 'La multiplication est prioritaire : développe d\'abord le produit, puis regroupe.', grands('a*b-c'), longue=True)],
       [{'a': 4, 'b': 2, 'c': 5, 'd': 3}], consigne=DEV, delay=90)
MOINS = 'Le signe moins porte sur tout le produit : développe-le entre parenthèses, puis change tous les signes.'
modele('O10b-moins-devant-un-produit', titre(T10, 2), 'Signe moins devant un produit.', '3-013',
       [developper('{{d}}-({{a}}x-{{b}})(x+{{c}})', ('-a', 'b-a*c', 'd+b*c'), [(('-a', 'a*c-b', 'd-b*c'), 'Un seul signe changé', MOINS), (('-a', 'b-a*c', 'd-b*c'), 'Dernier signe oublié', MOINS), (('a', 'a*c-b', 'd-b*c'), 'Aucun signe changé', MOINS)],
                   [var('a', '2..5'), var('b', '1..9'), var('c', '2..7'), var('d', '2..9')], ['On garde des parenthèses : $A={{d}}-({{a}}x^2%sx-%s)$.' % (ev('a*c-b', '+'), ev('b*c')), 'Chaque terme change de signe : $A={{d}}-{{a}}x^2%sx+%s$.' % (ev('b-a*c', '+'), ev('b*c'))], 'Développe d\'abord le produit en gardant des parenthèses.', ['d != b*c'], longue=True)],
       [{'a': 2, 'b': 1, 'c': 3, 'd': 7}], consigne=DEV, delay=90)
modele('O10c-deux-identites', titre(T10, 3), 'Deux identités remarquables.', '3-016',
       [nommee('', '(x+{{a}})^2-(x-{{b}})(x+{{b}})', '%sx+%s' % (ev('2*a'), ev('a^2+b^2')), [('%sx%s' % (ev('2*a'), ev('a^2-b^2', '+')), 'Signe du second carré', 'Le signe moins porte sur toute la différence de deux carrés.'), (ev('a^2+b^2'), 'Double produit oublié', 'Il manque le double produit.')], [var('a', '2..9'), var('b', '2..9')],
               ['$(x+{{a}})^2=x^2+%sx+%s$ et $(x-{{b}})(x+{{b}})=x^2-%s$.' % (ev('2*a'), ev('a^2'), ev('b^2')), '$A=x^2+%sx+%s-x^2+%s$.' % (ev('2*a'), ev('a^2'), ev('b^2')), 'Le résultat est $A=%sx+%s$.' % (ev('2*a'), ev('a^2+b^2'))], 'Reconnais deux identités remarquables. Garde des parenthèses après le signe moins.', ['a != b'])],
       [{'a': 4, 'b': 2}], consigne=DEV, delay=90, noeud=IDENTITES)

# ===== Groupe 3 : factoriser =================================================================================
modele = lot('factoriser', FACTORISER)
S11 = 'Factorise le plus possible.\n\n'
H11 = 'Cherche un facteur présent dans chaque terme, et mets-le devant une parenthèse.'
T11 = 'Factoriser avec un facteur commun'
REPETE = ('Facteur commun répété', 'Le facteur commun ne s\'écrit qu\'une fois devant.')


def commun(formule, facteur, reste, faux, variables, etapes, conditions=()):
    """`reste` : (coefficient de x, nombre) ; le reste est irréductible, donc la factorisation est complète."""
    r = '%s(%sx%s)' % (facteur, ev(reste[0]), ev(reste[1], '+'))
    return nommee(S11, formule, r, [('%s(%sx%s)' % (facteur, ev(a), ev(b, '+')), nom, m) for a, b, nom, m in faux] + [('%s^2(%sx%s)' % (facteur, ev(reste[0]), ev(reste[1], '+')), *REPETE)], variables, etapes + ['Le résultat est $A=%s$.' % r], H11,
                  ['gcd(abs(%s),abs(%s)) == 1' % reste, '(%s) != 0' % reste[1]] + list(conditions))


modele('O11a-facteur-commun', titre(T11, 1), 'Un nombre et la lettre.', '3-054',
       [calcul('%sx^2%s%sx' % (ev('g*a'), s, ev('g*b')), '{{g}}x({{a}}x%s{{b}})' % s, [('{{g}}({{a}}x%s{{b}})' % s, 'Lettre oubliée', 'La lettre $x$ est aussi un facteur commun.'), ('{{g}}x({{a}}x%s%s)' % (s, ev('g*b')), 'Second terme non divisé', 'Chaque terme doit être divisé par le facteur commun.'), ('{{g}}x({{a}}x%s{{b}})' % o, 'Erreur de signe', 'Développe ta réponse pour vérifier le signe.')], [var('g', '2..7'), var('a', '2..5'), var('b', '2..9')],
               ['Le facteur commun est ${{g}}x$ : $%sx^2={{g}}x\\times{{a}}x$ et $%sx={{g}}x\\times{{b}}$.' % (ev('g*a'), ev('g*b')), 'Le résultat est ${{g}}x({{a}}x%s{{b}})$.' % s], H11, ['gcd(a,b) == 1'], avant=S11) for s, o in ('-+', '+-')], [{'g': 3, 'a': 2, 'b': 3}] * 2, delay=60)
V11 = [var('a', '1..9'), var('b', '2..6'), var('c', '1..9'), var('d', '1..9')]
modele('O11b-facteur-commun', titre(T11, 2), 'Une parenthèse, somme.', '3-054',
       [commun('(x+{{a}})({{b}}x-{{c}})+(x+{{a}})(x+{{d}})', '(x+{{a}})', ('b+1', 'd-c'), [('b+1', 'd+c', 'Erreur de signe', 'Attention au signe dans la première parenthèse.')], V11,
               ['Le facteur commun est $x+{{a}}$ : $A=(x+{{a}})\\left[({{b}}x-{{c}})+(x+{{d}})\\right]$.', 'On réduit dans les crochets : $({{b}}x-{{c}})+(x+{{d}})=%sx%s$.' % (ev('b+1'), ev('d-c', '+'))], ['a != d'])], [{'a': 3, 'b': 2, 'c': 1, 'd': 5}], delay=75)
V11M = [var('a', '2..5'), var('b', '1..9'), var('c', '1..9'), var('d', '3..6'), var('g', '1..9')]
PAR = ('Parenthèses oubliées', 'Le signe moins porte sur toute la parenthèse qui le suit : garde des parenthèses dans les crochets.')
modele('O11c-facteur-commun', titre(T11, 3), 'Une parenthèse, différence.', '3-054',
       [commun('({{a}}x-{{b}})({{d}}x-{{g}})-({{a}}x-{{b}})(x+{{c}})', '({{a}}x-{{b}})', ('d-1', '-g-c'), [('d-1', 'c-g', *PAR)], V11M,
               ['Le facteur commun est ${{a}}x-{{b}}$ : il reste $({{d}}x-{{g}})-(x+{{c}})$.', '$({{d}}x-{{g}})-(x+{{c}})={{d}}x-{{g}}-x-{{c}}=%sx%s$.' % (ev('d-1'), ev('-g-c', '+'))], ['gcd(a,b) == 1', 'c != g']),
        commun('({{a}}x-{{b}})(x+{{c}})-({{a}}x-{{b}})({{d}}x-{{g}})', '({{a}}x-{{b}})', ('1-d', 'c+g'), [('1-d', 'c-g', *PAR)], V11M,
               ['Le facteur commun est ${{a}}x-{{b}}$ : il reste $(x+{{c}})-({{d}}x-{{g}})$.', '$(x+{{c}})-({{d}}x-{{g}})=x+{{c}}-{{d}}x+{{g}}=%sx+%s$.' % (ev('1-d'), ev('c+g'))], ['gcd(a,b) == 1', 'c != g'])],
       [{'a': 2, 'b': 1, 'c': 4, 'd': 3, 'g': 1}] * 2, delay=90)
modele('O11d-facteur-commun', titre(T11, 4), 'Un carré.', '3-054',
       [commun('(x+{{a}})^2+(x+{{a}})({{b}}x-{{c}})', '(x+{{a}})', ('b+1', 'a-c'), [('b', '1-c', 'Le carré laisse 1', 'Le carré est un produit de deux parenthèses égales : après avoir pris l\'une en facteur, il reste l\'autre.')], V11[:3],
               ['$(x+{{a}})^2=(x+{{a}})(x+{{a}})$ : le facteur commun est $x+{{a}}$.', 'Il reste $(x+{{a}})+({{b}}x-{{c}})=%sx%s$.' % (ev('b+1'), ev('a-c', '+'))])], [{'a': 2, 'b': 3, 'c': 1}], delay=75)
modele('O11e-facteur-commun', titre(T11, 5), 'Le facteur commun seul dans un terme.', '3-054',
       [commun('(x+{{a}})({{b}}x+{{c}})+(x+{{a}})', '(x+{{a}})', ('b', 'c+1'), [('b', 'c', 'Le 1 oublié', 'Le second terme est le facteur commun multiplié par $1$ : il reste quelque chose.'), ('b+1', 'c+a', 'Facteur commun recopié dans le reste', 'Quand on met le facteur commun devant, il ne reste que $1$ dans le second terme.')], V11[:3],
               ['$(x+{{a}})=(x+{{a}})\\times1$ : le facteur commun est $x+{{a}}$.', 'Il reste $({{b}}x+{{c}})+1={{b}}x+%s$.' % ev('c+1')])], [{'a': 3, 'b': 2, 'c': 4}], delay=75)

# --- 12 : différence de deux carrés
H12 = 'Écris chaque terme comme un carré.'
ENTIERS = ['gcd(a,b) == 1']
modele('O12-difference-de-deux-carres', titre('Factoriser une différence de deux carrés'), 'Dans les deux ordres.', '3-058',
       [calcul('%sx^2-%s' % (ev('a^2'), ev('b^2')), '({{a}}x-{{b}})({{a}}x+{{b}})', [('({{a}}x-{{b}})^2', 'Carré d\'une différence', 'Développe ta réponse : il y aurait un terme en $x$.'), ('(%sx-{{b}})(%sx+{{b}})' % (ev('a^2'), ev('a^2')), 'Coefficient non réduit', 'Le premier terme est le carré de quelle expression ?'), ('({{a}}x-%s)({{a}}x+%s)' % (ev('b^2'), ev('b^2')), 'Nombre resté au carré', 'Le second terme est le carré de quel nombre ?')], V9,
               ['$%sx^2-%s=({{a}}x)^2-{{b}}^2$ : c\'est une différence de deux carrés.' % (ev('a^2'), ev('b^2')), 'Le résultat est $({{a}}x-{{b}})({{a}}x+{{b}})$.'], H12, ENTIERS, avant=S11),
        calcul('%s-%sx^2' % (ev('b^2'), ev('a^2')), '({{b}}-{{a}}x)({{b}}+{{a}}x)', [('({{b}}-{{a}}x)^2', 'Carré d\'une différence', 'Développe ta réponse : il y aurait un terme en $x$.'), ('({{b}}-%sx)({{b}}+%sx)' % (ev('a^2'), ev('a^2')), 'Coefficient non réduit', 'Le second terme est le carré de quelle expression ?'), ('({{a}}x-{{b}})({{a}}x+{{b}})', 'Ordre inversé', 'Regarde quel carré est soustrait.')], V9,
               ['$%s-%sx^2={{b}}^2-({{a}}x)^2$ : c\'est une différence de deux carrés.' % (ev('b^2'), ev('a^2')), 'Le résultat est $({{b}}-{{a}}x)({{b}}+{{a}}x)$.'], H12, ENTIERS, avant=S11)],
       [{'a': 3, 'b': 5}, {'a': 3, 'b': 4}], delay=60, noeud=IDENTITES)

# --- 13 : x² + 6x + 9
CARRE = {'pattern': 'u^2', 'acceptable': 'u*v'}
SIGNE13 = 'Regarde le signe du double produit.'
DIFF13 = ('Différence de deux carrés', 'Il y a un double produit : c\'est le carré d\'une somme ou d\'une différence.')
H13 = 'Repère les deux carrés, puis vérifie le double produit.'
modele('O13a-carre', titre('Factoriser avec le carré d\'une somme ou d\'une différence'), 'Somme avec un coefficient, ou différence.', '3-058',
       [calcul('%sx^2+%sx+%s' % (ev('k^2'), ev('2*k*a'), ev('a^2')), '({{k}}x+{{a}})^2', [('({{k}}x-{{a}})^2', 'Erreur de signe', SIGNE13), ('({{k}}x-{{a}})({{k}}x+{{a}})', *DIFF13), ('(%sx+{{a}})^2' % ev('k^2'), 'Coefficient non réduit', 'Le premier terme est le carré de quelle expression ?')], [var('k', '2..5'), var('a', '1..9')],
               ['$%sx^2=({{k}}x)^2$ et $%s={{a}}^2$.' % (ev('k^2'), ev('a^2')), 'Le double produit est $2\\times{{k}}x\\times{{a}}=%sx$ : c\'est bien le terme du milieu.' % ev('2*k*a'), 'Le résultat est $({{k}}x+{{a}})^2$.'], H13, ['gcd(k,a) == 1'], CARRE, avant=S11),
        calcul('x^2-%sx+%s' % (ev('2*a'), ev('a^2')), '(x-{{a}})^2', [('(x+{{a}})^2', 'Erreur de signe', SIGNE13), ('(x-{{a}})(x+{{a}})', *DIFF13), ('(x-%s)^2' % ev('2*a'), 'Coefficient de x repris', 'Le coefficient de $x$ vaut deux fois le nombre cherché.')], [var('a', '3..9')],
               ['$%s={{a}}^2$ et $%sx=2\\times x\\times{{a}}$ : on reconnaît un carré.' % (ev('a^2'), ev('2*a')), 'Le résultat est $(x-{{a}})^2$.'], H13, None, CARRE, avant=S11)],
       [{'k': 3, 'a': 2}, {'a': 5}], delay=60, noeud=IDENTITES)
modele('O13b-reconnaitre-un-carre', titre('Reconnaître le carré d\'une somme ou d\'une différence'), 'Parmi quatre expressions développées.', '3-058',
       [cocher('Coche les expressions qui sont le carré d\'une somme ou d\'une différence.', ['$x^2%s%sx+%s$' % (s, ev('2*a'), ev('a^2')), '$%sx^2%s%sx+%s$' % (ev('k^2'), o, ev('2*k*b'), ev('b^2'))],
               [('$x^2%s%sx+%s$' % (s, ev('2*c'), ev('d^2')), 'Double produit faux', 'Les carrés sont là, mais le terme du milieu n\'est pas le bon double produit.'), ('$x^2-%s$' % ev('c^2'), 'Différence de deux carrés', 'Il n\'y a pas de double produit : c\'est une différence de deux carrés.')], [var('a', '2..9'), var('b', '1..5'), var('c', '2..9'), var('d', '2..9'), var('k', '2..4')],
               ['On cherche deux carrés et leur double produit.', '$x^2%s%sx+%s=(x%s{{a}})^2$ et $%sx^2%s%sx+%s=({{k}}x%s{{b}})^2$.' % (s, ev('2*a'), ev('a^2'), s, ev('k^2'), o, ev('2*k*b'), ev('b^2'), o), 'Dans $x^2%s%sx+%s$, le double produit devrait être $%sx$. Dans $x^2-%s$, il n\'y a pas de double produit.' % (s, ev('2*c'), ev('d^2'), ev('2*d'), ev('c^2'))], H13, ['a != c', 'a != d', 'c != d', 'gcd(k,b) == 1']) for s, o in ('+-', '-+')],
       [{'a': 5, 'b': 1, 'c': 3, 'd': 2, 'k': 2}] * 2, delay=60, noeud=IDENTITES)

# ===== Groupe 4 : utiliser le calcul littéral ================================================================
modele = lot('utiliser', LITTERAL)
ESPACES = {'constraints': {'spaces': 'off'}}  # 9700 comme 9 700 : l'énoncé ne parle pas des espaces
FORMES = ['la forme factorisée', 'la forme développée']
T15 = 'Choisir l\'écriture la plus pratique'
H15 = 'Imagine le calcul avec chaque écriture : laquelle demande le moins d\'opérations ?'


def pratique(factorisee, developpee, valeur, juste, message, resultat, faux, variables, etapes, conditions=()):
    return variation('On donne deux écritures de la même expression $A$.\n\n- Forme factorisée : $A=%s$\n- Forme développée : $A=%s$\n\nPour calculer $A$ sans calculatrice quand $x=%s$, l\'écriture la plus pratique est :\n\n%s\n\nPour $x=%s$, $A=?$.' % (factorisee, developpee, valeur, choix(FORMES, melanger=False), valeur), variables,
                     [case(str(juste), [err(str(1 - juste), 'Écriture moins pratique', message)]), case(resultat, [err(*x) for x in faux])], etapes, H15, list(conditions))


V15 = [var('p', '2..9'), var('q', '2..9')]
F15, D15 = '(x-{{p}})(x+{{q}})', 'x^2%sx-%s' % (ev('q-p', '+'), ev('p*q'))
modele('O15a-ecriture-pratique', titre(T15, 1), 'Pour x = 0.', None,
       [pratique(F15, D15, '0', 1, 'Dans la forme développée, les termes en $x$ valent $0$ : il ne reste rien à calculer.', '-' + ev('p*q'), [(ev('p*q'), 'Erreur de signe', 'Garde le signe écrit devant le nombre seul.'), ('0', 'Nombre seul oublié', 'Les termes en $x$ valent $0$, mais pas le nombre seul.')], V15,
                 ['Dans la forme développée, $x^2$ et le terme en $x$ valent $0$ : il ne reste que le nombre seul.', 'Pour $x=0$, $A=-%s$.' % ev('p*q')], grands('q-p'))], [{'p': 3, 'q': 5}], delay=45)
NULLE = 'Dans la forme factorisée, l\'un des facteurs vaut $0$ : il n\'y a presque rien à calculer.'
modele('O15b-ecriture-pratique', titre(T15, 2), 'Pour une valeur qui annule un facteur.', None,
       [pratique(F15, D15, v, 0, NULLE, '0', [(ev(faux), 'Facteur nul oublié', 'Un produit dont un facteur est $0$ vaut $0$.')], V15, [etape, 'Un produit dont un facteur est nul vaut $0$ : $A=0$.'], grands('q-p'))
        for v, faux, etape in (('{{p}}', 'p+q', 'Pour $x={{p}}$, le facteur $x-{{p}}$ vaut $0$.'), ('-{{q}}', '-q-p', 'Pour $x=-{{q}}$, le facteur $x+{{q}}$ vaut $0$.'))], [{'p': 3, 'q': 5}] * 2, delay=45)
modele('O15c-ecriture-pratique', titre(T15, 3), 'Pour un nombre proche de 100.', None,
       [pratique('x(x%s{{k}})' % s, 'x^2%s{{k}}x' % s, '{{n}}', 0, 'Dans la forme factorisée, l\'un des facteurs vaut $100$ : le calcul se fait de tête.', ev('100*n'), [('10000', 'Un seul facteur utilisé', 'Les deux facteurs sont différents : un seul vaut $100$.'), (ev('n'), 'Multiplication oubliée', 'Il reste à multiplier par le facteur qui vaut $100$.')], [var('k', '2..9'), var('n', 'eval:100%sk' % o)],
                 ['Pour $x={{n}}$, le facteur $x%s{{k}}$ vaut $100$.' % s, '$A={{n}}\\times100=%s$.' % ev('100*n')]) for s, o in ('+-', '-+')], [{'k': 3}] * 2, delay=60, options=ESPACES)

# --- 16 : calculer sans calculatrice
S16 = 'Calcule sans calculatrice, avec une identité remarquable.\n\n'
T16 = 'Calculer sans calculatrice avec une identité remarquable'
DEUX16 = 'Il manque le double produit.'


def carre16(s):
    N = ev('A%sb' % s)
    r = ev('(A%sb)^2' % s)
    return calcul('%s^2' % N, r, [(ev('A^2+b^2'), 'Double produit oublié', DEUX16), (ev('A^2%sA*b+b^2' % s), 'Double produit sans le double', 'Le produit des deux termes compte deux fois.'), (ev('2*(A%sb)' % s), 'Double au lieu du carré', 'Élever au carré, c\'est multiplier par lui-même, pas doubler.')], [var('A', '50|100'), var('b', '1..4')],
                  ['$%s={{A}}%s{{b}}$, donc $%s^2={{A}}^2%s2\\times{{A}}\\times{{b}}+{{b}}^2$.' % (N, s, N, s), '$%s^2=%s%s%s+%s=%s$.' % (N, ev('A^2'), s, ev('2*A*b'), ev('b^2'), r)], 'Écris ce nombre comme la somme ou la différence d\'un nombre rond et d\'un petit nombre.', avant=S16)


modele('O16a-carre', titre(T16, 1), 'Carré d\'un nombre proche d\'un nombre rond.', '3-016', [carre16('+'), carre16('-')], [{'A': 100, 'b': 3}, {'A': 100, 'b': 2}], delay=75, options=ESPACES, noeud=IDENTITES)
modele('O16b-produit', titre(T16, 2), 'Produit de deux nombres autour d\'un nombre rond.', '3-016',
       [calcul('%s\\times%s' % (ev('A+b'), ev('A-b')), ev('A^2-b^2'), [(ev('A^2+b^2'), 'Erreur de signe', 'Le second carré se soustrait.'), (ev('A^2-b'), 'Second nombre non élevé au carré', 'On soustrait le carré du petit nombre.'), (ev('A^2'), 'Second carré oublié', 'Il manque le carré du petit nombre.')], [var('A', '30|40|50|60|100'), var('b', '2..4')],
               ['$%s={{A}}+{{b}}$ et $%s={{A}}-{{b}}$.' % (ev('A+b'), ev('A-b')), 'Le produit vaut ${{A}}^2-{{b}}^2=%s-%s=%s$.' % (ev('A^2'), ev('b^2'), ev('A^2-b^2'))], 'Quel nombre rond est juste au milieu des deux facteurs ?', avant=S16)], [{'A': 50, 'b': 2}], delay=60, options=ESPACES, noeud=IDENTITES)
modele('O16c-difference-de-carres', titre(T16, 3), 'Différence de deux carrés.', '3-058',
       [calcul('{{n}}^2-{{m}}^2', ev('20*t*h'), [(ev('4*h^2'), 'Carré de la différence', 'Une différence de deux carrés n\'est pas le carré de la différence.'), (ev('2*h'), 'Carrés oubliés', 'Il reste à multiplier par la somme des deux nombres.'), (ev('10*t'), 'Différence oubliée', 'Il reste à multiplier par la différence des deux nombres.')], [var('t', '3..12'), var('h', '1..4'), var('n', 'eval:5*t+h'), var('m', 'eval:5*t-h')],
               ['${{n}}^2-{{m}}^2=({{n}}-{{m}})({{n}}+{{m}})$.', '${{n}}-{{m}}=%s$ et ${{n}}+{{m}}=%s$.' % (ev('2*h'), ev('10*t')), 'Le résultat est $%s\\times%s=%s$.' % (ev('2*h'), ev('10*t'), ev('20*t*h'))], 'Factorise d\'abord la différence de deux carrés.', distinctes('20*t*h', '4*h^2', '2*h', '10*t'), avant=S16)], [{'t': 5, 'h': 2}], delay=60, options=ESPACES, noeud=IDENTITES)


# --- 17 : exprimer une aire
def figure(description, lignes):
    return '```figure\nfenetre: 0 ; 10 ; 0 ; 6.6\ndescription: %s\n---\n%s\n```' % (description, '\n'.join(lignes))


def polygone(nom, sommets, couleur='bleu', opacite='0.3'):
    points = ['%s%d = point(%s, %s, visible=faux)' % (nom, i, x, y) for i, (x, y) in enumerate(sommets)]
    return points + ['polygone(%s, couleur="noir", remplissage="%s", opacite_fond=%s)' % (', '.join('%s%d' % (nom, i) for i in range(len(sommets))), couleur, opacite)]


T17 = 'Exprimer une aire en fonction de x'
UNITE = '$?~\\unit{cm^2}$'
FIG17A = figure('Rectangle dont on a retiré un carré dans le coin en haut à droite.',
                polygone('P', [(1.8, 1.2), (9, 1.2), (9, 4.2), (7.2, 4.2), (7.2, 6), (1.8, 6)]) + ['texte(5.4, 0.6, "x + {{a}}")', 'texte(0.9, 3.6, "x + {{b}}")', 'texte(8.3, 4.6, "{{c}}")', 'texte(7.55, 5.4, "{{c}}")'])
R17 = 'x^2+%sx+%s' % (ev('a+b'), ev('a*b-c^2'))
modele('O17a-rectangle-moins-carre', titre(T17, 1), 'Rectangle dont on retire un carré.', '3-013',
       [variation('Dans un rectangle, on découpe un carré de ${{c}}$ cm de côté. Les longueurs sont en centimètres. La figure n\'est pas à l\'échelle.\n\n' + FIG17A + '\n\nL\'aire de la partie colorée, sous forme développée et réduite, est ' + UNITE + '.', [var('a', '4..9'), var('b', '4..9'), var('c', '2..3')],
                  [case(R17, [err('x^2+%s' % ev('a*b-c^2'), 'Produits croisés oubliés', 'L\'aire du rectangle est un produit de deux sommes : il y a quatre produits à calculer.'), err('x^2+%sx+%s' % (ev('a+b'), ev('a*b')), 'Carré non retiré', 'Il faut retirer l\'aire du carré découpé.'), err('x^2+%sx+%s' % (ev('a+b'), ev('a*b+c^2')), 'Carré ajouté', 'L\'aire du carré découpé se soustrait.')])],
                  ['L\'aire du rectangle est $(x+{{a}})(x+{{b}})=x^2+%sx+%s$.' % (ev('a+b'), ev('a*b')), 'On retire l\'aire du carré : ${{c}}^2=%s$.' % ev('c^2'), 'L\'aire est $%s$.' % R17], 'Calcule l\'aire du rectangle entier, puis retire celle du carré.', ['a != b'])],
       [{'a': 5, 'b': 4, 'c': 2}], delay=120, noeud=DEVELOPPER)


def fig17b(dehors, dedans):
    return figure('Carré dans lequel on a découpé un carré plus petit.', polygone('P', [(2.4, 1.1), (7.6, 1.1), (7.6, 6.3), (2.4, 6.3)]) + polygone('Q', [(4, 2.7), (6, 2.7), (6, 4.7), (4, 4.7)], 'blanc', '1') + ['texte(5, 0.5, "%s")' % dehors, 'texte(5, 2.2, "%s")' % dedans])


def carre17(dehors, dedans, condition):
    r = '(%s-%s)(%s+%s)' % (dehors, dedans, dehors, dedans)
    return variation('Dans un carré de $%s$ cm de côté, on découpe un carré de $%s$ cm de côté, avec $%s$. La figure n\'est pas à l\'échelle.\n\n' % (dehors, dedans, condition) + fig17b(dehors, dedans) + '\n\nL\'aire de la partie colorée, écrite sous la forme d\'un produit, est ' + UNITE + '.', [var('a', '2..9')],
                     [case(r, [err('(%s-%s)^2' % (dehors, dedans), 'Carré de la différence', 'Une différence de deux carrés n\'est pas le carré de la différence.'), err('(%s+%s)^2' % (dehors, dedans), 'Carré de la somme', 'On retire une aire : pars d\'une différence de deux carrés.')], 'product')],
                     ['L\'aire du grand carré est $%s^2$, celle du petit est $%s^2$.' % (dehors, dedans), 'L\'aire colorée est $%s^2-%s^2$ : une différence de deux carrés.' % (dehors, dedans), 'Le résultat est $%s$.' % r], 'Écris d\'abord l\'aire comme une différence, puis factorise.')


modele('O17b-carre-dans-un-carre', titre(T17, 2), 'Carré dont on retire un carré.', '3-058', [carre17('x', '{{a}}', 'x>{{a}}'), carre17('{{a}}', 'x', 'x<{{a}}')], [{'a': 3}] * 2, delay=90, noeud=IDENTITES)

# ===== Groupe 5 : variables dans un programme ================================================================
modele = lot('variables', VARIABLES)
ALGO = {'intent': 'algorithm'}


def scratch(*lignes):
    return '```scratch\n' + '\n'.join(lignes) + '\n```'


def mettre(nom, valeur):
    return 'mettre [%s v] à (%s)' % (nom, valeur)


FIN = '\n\nÀ la fin du programme, $a=?$ et $b=?$.'
H19 = 'Suis le programme ligne par ligne, et note la valeur de chaque variable après chaque instruction.'
T19 = 'Trouver la valeur d\'une variable à la fin d\'un programme'
ANCIENNE = ('Ancienne valeur utilisée', 'Quand on calcule cette variable, l\'autre a déjà changé : utilise sa nouvelle valeur.')
NM = [var('n', '2..12'), var('m', '2..12')]


def derouler(lignes, ra, rb, fa, fb, variables, etapes, conditions=()):
    return variation('Voici un programme.\n\n' + scratch(*lignes) + FIN, variables, [case(ra, [err(*x) for x in fa]), case(rb, [err(*x) for x in fb])], etapes, H19, list(conditions))


INITIALE = 'La valeur de cette variable a changé pendant le programme.'
modele('O19a-deux-variables', titre(T19, 1), 'Deux variables modifiées l\'une après l\'autre.', '3-047',
       [derouler([mettre('a', '{{n}}'), mettre('b', '{{m}}'), mettre('a', '(a) + (b)'), mettre('b', '(a) * ({{k}})')], ev('n+m'), ev('k*(n+m)'), [('{{n}}', 'Valeur du départ', INITIALE)], [(ev('k*n'), *ANCIENNE), ('{{m}}', 'Valeur du départ', INITIALE)], NM + [var('k', '2..5')],
                 ['Au départ, $a={{n}}$ et $b={{m}}$.', 'Puis $a$ prend la valeur ${{n}}+{{m}}=%s$.' % ev('n+m'), 'Enfin $b$ prend la valeur $%s\\times{{k}}=%s$.' % (ev('n+m'), ev('k*(n+m)'))], ['k*n != m', 'n != m']),
        derouler([mettre('a', '{{n}}'), mettre('b', '{{m}}'), mettre('b', '(a) + (b)'), mettre('a', '(b) - ({{k}})')], ev('n+m-k'), ev('n+m'), [(ev('m-k'), *ANCIENNE), ('{{n}}', 'Valeur du départ', INITIALE)], [('{{m}}', 'Valeur du départ', INITIALE)], NM + [var('k', '2..5')],
                 ['Au départ, $a={{n}}$ et $b={{m}}$.', 'Puis $b$ prend la valeur ${{n}}+{{m}}=%s$.' % ev('n+m'), 'Enfin $a$ prend la valeur $%s-{{k}}=%s$.' % (ev('n+m'), ev('n+m-k'))], ['m != k', 'm-k != n', 'n != m'])],
       [{'n': 4, 'm': 3, 'k': 2}, {'n': 5, 'm': 7, 'k': 3}], delay=60, options=ALGO)
modele('O19b-boucle', titre(T19, 2), 'Une boucle modifie deux variables.', '3-047',
       [derouler([mettre('a', '{{n}}'), mettre('b', '0'), 'répéter (3) fois', 'ajouter ({{p}}) à [a v]', 'ajouter (a) à [b v]', 'fin'], ev('n+3*p'), ev('3*n+6*p'), [(ev('n+p'), 'Boucle faite une fois', 'Les instructions de la boucle sont répétées trois fois.')], [(ev('n+p'), 'Boucle faite une fois', 'Les instructions de la boucle sont répétées trois fois.'), (ev('3*n+3*p'), 'Ancienne valeur de a', 'À chaque tour, $a$ change d\'abord, puis sa nouvelle valeur est ajoutée à $b$.')], [var('n', '1..6'), var('p', '2..5')],
                 ['Tour 1 : $a=%s$, puis $b=%s$.' % (ev('n+p'), ev('n+p')), 'Tour 2 : $a=%s$, puis $b=%s$.' % (ev('n+2*p'), ev('2*n+3*p')), 'Tour 3 : $a=%s$, puis $b=%s$.' % (ev('n+3*p'), ev('3*n+6*p'))])], [{'n': 1, 'p': 2}], delay=90, options=ALGO)
modele('O19c-echange', titre(T19, 3), 'Un échange de valeurs, réussi ou non.', '3-047',
       [derouler([mettre('a', '{{n}}'), mettre('b', '{{m}}'), mettre('c', 'a'), mettre('a', 'b'), mettre('b', 'c')], '{{m}}', '{{n}}', [('{{n}}', 'Valeur du départ', INITIALE)], [('{{m}}', 'Ancienne valeur de a perdue', 'La variable $c$ a gardé la première valeur de $a$.')], NM,
                 ['$c$ garde la valeur de $a$ : $c={{n}}$.', 'Puis $a$ prend la valeur de $b$ : $a={{m}}$.', 'Enfin $b$ prend la valeur de $c$ : $b={{n}}$. Les deux valeurs sont échangées.'], ['n != m']),
        derouler([mettre('a', '{{n}}'), mettre('b', '{{m}}'), mettre('a', 'b'), mettre('b', 'a')], '{{m}}', '{{m}}', [('{{n}}', 'Valeur du départ', INITIALE)], [('{{n}}', 'Échange supposé', 'Quand $b$ prend la valeur de $a$, la première valeur de $a$ a déjà été effacée.')], NM,
                 ['$a$ prend la valeur de $b$ : $a={{m}}$. L\'ancienne valeur ${{n}}$ est perdue.', 'Puis $b$ prend la valeur de $a$ : $b={{m}}$. Les valeurs ne sont pas échangées.'], ['n != m'])],
       [{'n': 4, 'm': 9}] * 2, delay=60, options=ALGO)

# --- 20 : résultat en fonction de x
T20 = 'Écrire en fonction de x le résultat d\'un programme'
H20 = 'Écris, après chaque instruction, ce que contient la variable en fonction de $x$.'
S20 = 'La variable $x$ contient un nombre. On exécute ce programme.\n\n%s\n\nÉcris la valeur finale de $y$ sous forme développée et réduite.\n\n$$y=?$$'


def carre20(s):
    r = 'x^2%s%sx%s' % (s, ev('2*a'), ev('a^2-b', '+'))
    return variation(S20 % scratch(mettre('y', '(x) %s ({{a}})' % s), mettre('y', '(y) * (y)'), mettre('y', '(y) - ({{b}})')), [var('a', '2..9'), var('b', '2..9')],
                     [case(r, [err('x^2%s' % ev('a^2-b', '+'), 'Double produit oublié', DEUX16), err('x^2%s%sx+%s' % (s, ev('2*a'), ev('a^2')), 'Dernière instruction oubliée', 'La dernière instruction change encore la valeur de $y$.')])],
                     ['Après la première instruction, $y=x%s{{a}}$. Après la deuxième, $y=(x%s{{a}})^2$.' % (s, s), '$(x%s{{a}})^2=x^2%s%sx+%s$.' % (s, s, ev('2*a'), ev('a^2')), 'On soustrait ${{b}}$ : $y=%s$.' % r], H20, ['a^2 != b'])


modele('O20a-une-variable', titre(T20, 1), 'Une variable modifiée trois fois.', '3-047', [carre20('+'), carre20('-')], [{'a': 4, 'b': 5}] * 2, delay=90, options=ALGO)
modele('O20b-deux-variables', titre(T20, 2), 'Produit de deux variables.', '3-047',
       [variation(S20 % scratch(mettre('a', '(x) + ({{p}})'), mettre('b', '(x) - ({{q}})'), mettre('y', '(a) * (b)')), [var('p', '2..9'), var('q', '2..9')],
                  [case('x^2%sx-%s' % (ev('p-q', '+'), ev('p*q')), [err('x^2-%s' % ev('p*q'), 'Produits croisés oubliés', CROISES), err('x^2%sx+%s' % (ev('p-q', '+'), ev('p*q')), 'Signe du nombre seul', 'Le nombre seul vient d\'un produit de signes contraires.'), err('x^2+%sx-%s' % (ev('p+q'), ev('p*q')), 'Signe d\'un produit croisé', 'Un des deux produits croisés est négatif.')])],
                  ['$a=x+{{p}}$ et $b=x-{{q}}$, donc $y=(x+{{p}})(x-{{q}})$.', '$y=x^2-{{q}}x+{{p}}x-%s$.' % ev('p*q'), 'Le résultat est $y=x^2%sx-%s$.' % (ev('p-q', '+'), ev('p*q'))], H20, grands('p-q'))], [{'p': 5, 'q': 2}], delay=90, options=ALGO)

# --- 21 : écrire un programme avec deux variables (jugé sur ce qu'il affiche)
T21 = 'Écrire un programme avec deux variables'


def blocs(attendu, essais):
    return '```calcul\nniveau: 3e\nattendu: %s\nessais: %s\n```' % (attendu, essais)


def programme(vi, jeu, justes, faux):
    return [spec(d, vi, [p], 'correct', jeu) for d, p in justes] + [spec(d, vi, [p], 'incorrect', jeu) for d, p in faux]


modele('O21a-produit', titre(T21, 1), 'Produit de deux variables calculées.', '3-047',
       [variation('Écris un programme qui crée deux variables. La variable **a** vaut le nombre choisi plus ${{p}}$. La variable **b** vaut le nombre choisi multiplié par ${{q}}$. Le programme affiche ensuite le produit de a et de b.\n\n' + blocs('mettre a à nombre + {{p}} ; mettre b à nombre × {{q}} ; afficher a × b', '0 ; 1 ; 4 ; 10'), [var('p', '2..9'), var('q', '2..9')], [],
                  ['On crée les deux variables : mettre a à nombre $+$ ${{p}}$, puis mettre b à nombre $\\times$ ${{q}}$.', 'On affiche a $\\times$ b. Pour le nombre $1$, a vaut $%s$, b vaut ${{q}}$ et le programme affiche $%s$.' % (ev('1+p'), ev('q*(1+p)'))], 'Commence par donner une valeur à chaque variable avec le bloc « mettre ». Affiche le résultat à la fin.')],
       [{'p': 3, 'q': 2}], en_plus=programme(0, {'p': 3, 'q': 2}, [('juste', 'mettre a à nombre + 3 ; mettre b à nombre × 2 ; afficher a × b'), ('juste, b d\'abord', 'mettre b à nombre × 2 ; mettre a à nombre + 3 ; afficher b × a')],
                                             [('Somme au lieu du produit', 'mettre a à nombre + 3 ; mettre b à nombre × 2 ; afficher a + b'), ('b calculé à partir de a', 'mettre a à nombre + 3 ; mettre b à a × 2 ; afficher a × b')]), delay=240, options=ALGO)
modele('O21b-deux-tirelires', titre(T21, 2), 'Deux variables qui évoluent dans une boucle.', '3-047',
       [variation('Le nombre choisi est la somme, en euros, dans la tirelire d\'Ana. Celle de Tom contient ${{t}}$ €. Chaque semaine, Ana ajoute ${{p}}$ € dans la sienne et Tom retire ${{r}}$ € de la sienne.\n\nÉcris un programme avec deux variables, **a** pour Ana et **t** pour Tom. Il affiche la somme d\'Ana, puis celle de Tom, au bout de ${{n}}$ semaines.\n\n' + blocs('mettre a à nombre ; mettre t à {{t}} ; répéter {{n}} [ mettre a à a + {{p}} ; mettre t à t − {{r}} ] ; afficher a ; afficher t', '0 ; 5 ; 20'), [var('t', '50|60|80'), var('p', '2..9'), var('r', '2..5'), var('n', '4..8')], [],
                  ['Avant la boucle : mettre a au nombre choisi, et mettre t à ${{t}}$.', 'Dans la boucle, répétée ${{n}}$ fois : on ajoute ${{p}}$ à a et on retire ${{r}}$ à t.', 'Après la boucle, on affiche a, puis t. Pour le nombre $5$, on lit $%s$, puis $%s$.' % (ev('5+n*p'), ev('t-n*r'))], 'Donne les valeurs du départ avant la boucle, et affiche les résultats après la boucle.')],
       [{'t': 50, 'p': 4, 'r': 3, 'n': 6}], en_plus=programme(0, {'t': 50, 'p': 4, 'r': 3, 'n': 6}, [('juste', 'mettre a à nombre ; mettre t à 50 ; répéter 6 [ mettre a à a + 4 ; mettre t à t − 3 ] ; afficher a ; afficher t'), ('juste, sans boucle', 'mettre a à nombre + 24 ; mettre t à 50 − 18 ; afficher a ; afficher t')],
                                                              [('Affichage dans la boucle', 'mettre a à nombre ; mettre t à 50 ; répéter 6 [ mettre a à a + 4 ; mettre t à t − 3 ; afficher a ; afficher t ]'), ('Ordre inversé', 'mettre a à nombre ; mettre t à 50 ; répéter 6 [ mettre a à a + 4 ; mettre t à t − 3 ] ; afficher t ; afficher a'), ('Boucle oubliée', 'mettre a à nombre + 4 ; mettre t à 50 − 3 ; afficher a ; afficher t')]), delay=300, options=ALGO)
