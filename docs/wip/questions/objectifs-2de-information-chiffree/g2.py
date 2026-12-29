"""Écrit les 5 modèles neufs du groupe « Comparer deux quantités » (objectifs 7 à 10), 2de.

Bloc `associer` : la réponse attendue est la place AFFICHÉE de l'étiquette (PLACE), relevée par `question:specs --apercu`.

Usage : python3 docs/wip/questions/objectifs-2de-information-chiffree/g2.py scripts/questions/2de-objectifs-information-chiffree-comparer
"""
import sys

from commun import COMPARER, G, case, choix, deux, distinctes, err, groupe, spec, var, variation

modele = groupe(sys.argv[1], COMPARER, G)

# --- Objectif 7 : par la différence ---------------------------------------------------------------------------------
H7 = 'Calcule la différence, puis regarde son signe : que veut dire une différence négative ?'
SIGNE = 'Regarde le signe de la différence : elle est positive quand le premier nombre est le plus grand.'
ORDRE = 'Tu as calculé la différence dans l\'autre sens : on demande le premier nombre moins le second.'
AB = choix(['$a<b$', '$a>b$'], melanger=False)


def difference(a, b, p, q, r, s, variables, conditions, faux):
    d = f'(({p})*({s})-({r})*({q}))'
    return variation(f'On compare $a={a}$ et $b={b}$ par leur différence, écrite sous la forme d\'une fraction irréductible.\n\n$$a-b=?$$\n\nOn en déduit que :\n\n{AB}', variables + [var('t', f'eval:max(min({d},1),0)')],
                     [case('{{eval:%s/(%s*%s)}}' % (d, q, s), [err('{{eval:-%s/(%s*%s)}}' % (d, q, s), 'Ordre inversé', ORDRE)] + faux), deux('t', SIGNE)],
                     ['On met au même dénominateur : $a-b=\\dfrac{ {{eval:%s*%s}} }{ {{eval:%s*%s}} }-\\dfrac{ {{eval:%s*%s}} }{ {{eval:%s*%s}} }=\\dfrac{ {{eval:%s}} }{ {{eval:%s*%s}} }$.' % (p, s, q, s, r, q, q, s, d, q, s),
                      'Fraction irréductible : $a-b={{eval:%s/(%s*%s)}}$.' % (d, q, s),
                      '{{if:t==1|La différence est positive, donc $a>b$.|La différence est négative, donc $a<b$.}}'], H7, [f'{d} != 0'] + conditions)


modele('O7a-difference-fractions', 'Comparer deux nombres par leur différence : cas 1', 'Deux nombres écrits en fractions ou en écriture décimale.', '2-264',
       [difference('\\dfrac{ {{p}} }{ {{q}} }', '\\dfrac{ {{r}} }{ {{s}} }', 'p', 'q', 'r', 's', [var('q', '4|5|7|9'), var('p', '2..11'), var('s', '3|6|8'), var('d', '0..1'), var('r', 'eval:floor(p*s/q)+d')],
                   ['gcd(p,q) == 1', 'gcd(r,s) == 1', 'r > 0', 'p != r'], [err('\\dfrac{ {{eval:p-r}} }{ {{eval:q-s}} }', 'Dénominateurs soustraits', 'On ne soustrait pas les dénominateurs : mets d\'abord les deux fractions au même dénominateur.')]),
        difference('\\dfrac{ {{p}} }{ {{q}} }', '{{eval:r/10;d}}', 'p', 'q', 'r', '10', [var('q', '3|6|7|9'), var('p', '1..13'), var('r', '1..19')],
                   ['gcd(p,q) == 1', 'mod(r,10) != 0', 'abs(p*10-r*q) < 7'], [])],
       [{'q': 9, 'p': 8, 's': 6, 'd': 0}, {'q': 7, 'p': 5, 'r': 7}], delay=90)

DEP = 'Cela ne dépend pas de $x$ : quel est le signe de la différence, quel que soit $x$ ?'
CARRE = 'Un carré n\'est jamais négatif : quel est donc le signe de la différence ?'
modele('O7b-difference-expressions', 'Comparer deux nombres par leur différence : cas 2', 'Deux expressions avec x.', '2-264',
       [variation('Pour tout réel $x$, on pose $A=x^2+{{eval:k*k}}$ et $B={{eval:2*k}}x$.\n\n$$A-B=(x-?)^2$$\n\nOn en déduit que, pour tout réel $x$ :\n\n' + choix(['$A\\geqslant B$', '$A\\leqslant B$', 'cela dépend de $x$'], melanger=False), [var('k', '3..12')],
                  [case('{{k}}', [err('{{eval:k*k}}', 'Carré recopié', 'Développe pour vérifier : le terme constant doit être le carré du nombre cherché.'), err('{{eval:2*k}}', 'Double', 'Développe pour vérifier : le coefficient de l\'inconnue est le double du nombre cherché.')]),
                   case('0', [err('1', 'Sens inversé', CARRE), err('2', 'Dépend de x', DEP)])],
                  ['$A-B=x^2-{{eval:2*k}}x+{{eval:k*k}}=(x-{{k}})^2$.', 'Un carré est positif ou nul, donc $A-B\\geqslant0$ : $A\\geqslant B$ pour tout réel $x$.'], 'Reconnais une identité remarquable, puis cherche le signe de la différence.'),
        variation('Pour tout réel $x$, on pose $A=x(x+{{eval:2*k}})$ et $B=(x+{{k}})^2$.\n\n$$A-B=?$$\n\nOn en déduit que, pour tout réel $x$ :\n\n' + choix(['$A<B$', '$A>B$', 'cela dépend de $x$'], melanger=False), [var('k', '2..9')],
                  [case('-{{eval:k*k}}', [err('{{eval:k*k}}', 'Signe oublié', 'Mets le second carré développé entre parenthèses : chaque terme change de signe.'), err('-{{k}}', 'Carré oublié', 'Développe le carré : son terme constant est lui aussi au carré.')]),
                   case('0', [err('1', 'Sens inversé', 'La différence est négative : lequel des deux est le plus petit ?'), err('2', 'Dépend de x', DEP)])],
                  ['$A-B=x^2+{{eval:2*k}}x-(x^2+{{eval:2*k}}x+{{eval:k*k}})=-{{eval:k*k}}$.', 'La différence est négative, donc $A<B$ pour tout réel $x$.'], 'Développe les deux expressions, puis soustrais.')],
       [{'k': 3}, {'k': 4}], delay=90)

# --- Objectif 8 : par le rapport ------------------------------------------------------------------------------------
H8 = 'Écris le rapport comme un produit de deux quotients : celui des nombres, et celui des puissances de $10$.'
PUISS = 'Tu as divisé les nombres sans tenir compte des puissances de dix.'
INV = 'Tu as calculé le rapport dans l\'autre sens.'
modele('O8a-rapport-notation-scientifique', 'Comparer deux nombres par leur rapport', 'Deux nombres en notation scientifique.', '2-425',
       [variation('On compare $a={{u}}\\times10^{ {{n}} }$ et $b={{v}}\\times10^{ {{eval:n+1}} }$ par leur rapport.\n\n$$\\dfrac{b}{a}=?$$\n\nOn en déduit que :\n\n' + AB, [var('u', '2|4|5|8'), var('v', '1..7'), var('n', '4..15')],
                  [case('{{eval:10*v/u;d}}', [err('{{eval:v/u;d}}', 'Puissances oubliées', PUISS), err('{{eval:u/(10*v)}}', 'Rapport inversé', INV)]), deux(0, 'Le rapport est plus grand que un, et le nombre au numérateur est le second.')],
                  ['$\\dfrac{b}{a}=\\dfrac{ {{v}} }{ {{u}} }\\times10={{eval:10*v/u;d}}$.', 'Le rapport est plus grand que $1$, donc $b>a$, même si ${{v}}<{{u}}$.'], H8, ['v < u', '10*v > u']),
        variation('On compare $a={{u}}\\times10^{ -{{n}} }$ et $b={{v}}\\times10^{ -{{eval:n+1}} }$ par leur rapport.\n\n$$\\dfrac{a}{b}=?$$\n\nOn en déduit que :\n\n' + AB, [var('v', '2|4|5|8'), var('u', '1..7'), var('n', '2..9')],
                  [case('{{eval:10*u/v;d}}', [err('{{eval:u/v;d}}', 'Puissances oubliées', PUISS), err('{{eval:u/(10*v);d}}', 'Exposants mal soustraits', 'Compare les deux puissances de dix : la première est dix fois plus grande que la seconde.')]), deux(1, 'Le rapport est plus grand que un, et le nombre au numérateur est le premier.')],
                  ['$\\dfrac{10^{ -{{n}} }}{10^{ -{{eval:n+1}} }}=10$, donc $\\dfrac{a}{b}=\\dfrac{ {{u}} }{ {{v}} }\\times10={{eval:10*u/v;d}}$.', 'Le rapport est plus grand que $1$, donc $a>b$, même si ${{u}}<{{v}}$.'], H8, ['u < v', '10*u > v'])],
       [{'u': 4, 'v': 3, 'n': 8}, {'v': 8, 'u': 2, 'n': 5}], delay=90)

# --- Objectif 9 : choisir -----------------------------------------------------------------------------------------------
DI, RA, NI = 'la différence', 'le rapport', 'ni l\'une ni l\'autre'
PLACE = [{DI: '2', RA: '0', NI: '1'}, {DI: '0', RA: '2', NI: '1'}]


def associer(situations, variables, etapes):
    return variation('Associe chaque question au calcul qui permet d\'y répondre.\n\n```associer\ngeste: étiquettes\n' + ''.join(f'- {s} -> {t}\n' for s, t in situations) + '```', variables, [], etapes,
                     '« De plus » et « fois plus » ne demandent pas la même opération.')


S1 = [('Un forfait coûte ${{a}}$ € et un autre ${{b}}$ €. Combien d\'euros de plus coûte le second ?', DI), ('Une ville a $9\\,000$ habitants et un village $600$. Combien de fois plus d\'habitants a la ville ?', RA),
      ('Léa a ${{a}}$ € et Tom ${{b}}$ €. Combien ont-ils à eux deux ?', NI), ('Il fait $-4$ °C à Lille et $7$ °C à Nice. Combien de degrés de plus fait-il à Nice ?', DI)]
S2 = [('Une fourmi pèse $5$ mg et porte $250$ mg. Combien de fois son poids porte-t-elle ?', RA), ('Un sommet est à ${{eval:100*b}}$ m et un col à ${{eval:100*a}}$ m. Combien de mètres les séparent ?', DI),
      ('Un prix est passé de ${{a}}$ € à ${{b}}$ €. Par quel nombre a-t-il été multiplié ?', RA), ('Un rectangle mesure ${{a}}$ cm sur ${{b}}$ cm. Quelle est son aire ?', NI)]
V9 = [var('a', '12..19'), var('b', '22..45')]
J9 = [{'a': 15, 'b': 24}, {'a': 15, 'b': 24}]
modele('O9a-difference-ou-rapport', 'Choisir entre la différence et le rapport', 'Quatre questions à associer au bon calcul.', '2-427',
       [associer(S1, V9, ['« Combien de plus » : on soustrait, c\'est la différence.', '« Combien de fois plus » : on divise, c\'est le rapport.', '« À eux deux » : on additionne, donc ni l\'une ni l\'autre.']),
        associer(S2, V9, ['« Combien de fois » et « multiplié par » : on divise, c\'est le rapport.', 'Un écart en mètres : on soustrait, c\'est la différence.', 'Une aire : on multiplie, donc ni l\'une ni l\'autre.'])],
       J9, [spec('juste', i, [PLACE[i][t] for _, t in s], 'correct', J9[i]) for i, s in enumerate((S1, S2))]
       + [spec('fois plus pris pour une différence', 0, [PLACE[0][t] for t in (DI, DI, NI, DI)], 'incorrect', J9[0]),
          spec('multiplié par pris pour une différence', 1, [PLACE[1][t] for t in (RA, DI, DI, NI)], 'incorrect', J9[1])], delay=90)

# --- Objectif 10 : interpréter un rapport au même moment ----------------------------------------------------------------
H10 = 'Si le village B avait $100$ habitants, combien le village A en aurait-il ?'


def rapport(plage, juste, faux, message, conclusion):
    return variation('Deux villages A et B ont ${a}$ et ${b}$ habitants, avec $\\dfrac{a}{b}={{eval:k/100;d}}$.\n\nLe village A a :\n\n'.replace('${a}$', '$a$').replace('${b}$', '$b$') + choix(['plus d\'habitants que B', 'moins d\'habitants que B'], melanger=False) + '\n\nL\'écart représente $?\\,\\%$ de la population de B.', [var('k', plage)],
                     [deux(juste, 'Compare le rapport à un : au-dessus, c\'est A qui a le plus d\'habitants ; en dessous, c\'est B.'),
                      case('{{eval:abs(k-100)}}', [err('{{k}}', 'Rapport lu comme un écart', 'C\'est ce que représente A par rapport à B : on cherche l\'écart entre les deux.'), err(faux, 'Écart en écriture décimale', message)])],
                     ['$a={{eval:k/100;d}}\\times b$ : la population de A représente ${{k}}\\,\\%$ de celle de B.', conclusion], H10, ['k != 150'])


modele('O10a-rapport-de-deux-quantites', 'Interpréter le rapport de deux quantités', 'Écart en pourcentage lu sur un rapport.', '2-428',
       [rapport('55|60|65|70|75|80|85|90|95', 1, '{{eval:(100-k)/100;d}}', 'C\'est l\'écart en écriture décimale : on attend un pourcentage.', '${{k}}-100={{eval:k-100}}$ : A a ${{eval:100-k}}\\,\\%$ d\'habitants de moins que B.'),
        rapport('105|108|110|115|120|125|130|140|160|175|180', 0, '{{eval:(k-100)/100;d}}', 'C\'est l\'écart en écriture décimale : on attend un pourcentage.', '${{k}}-100={{eval:k-100}}$ : A a ${{eval:k-100}}\\,\\%$ d\'habitants de plus que B.')],
       [{'k': 80}, {'k': 125}], delay=60)
