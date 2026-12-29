"""Objectifs 10, 12 et 13 de « Raisonner sur les entiers » (2de) : nombres premiers et fractions. 5 modèles.

Usage, depuis la racine : python3 docs/wip/questions/objectifs-2de-multiples-premiers.py
- O10 : aucun point de 2de sur la notion « Nombres premiers » : modèles rangés sans point.
- O13 reprend les deux variations de `b0c57a57`, une par modèle ; il reste intact.
"""
from objectifs_multiples_commun import FRACTIONS, PREMIERS, case, cocher, err, ev, lot, poser, qcm, spec

modele = lot('premiers', PREMIERS + ' > primalité')

# --- 10. Nombre premier ---------------------------------------------------------------------------------------------
UN = ('1 pris pour premier', '1 n\'a qu\'un seul diviseur : il n\'est pas premier.')
PIEGE = ('Diviseur non vu', 'Ce nombre a un diviseur autre que 1 et lui-même : essaie 3, puis 7.')
SEPT = ('Diviseur 7 non vu', 'Ce nombre est un multiple de 7.')
V10 = [('t', '51|57|87|91'), ('f', '{{if:t==91|7|3}}'), ('g', 'eval:t/f'), ('j', '7|11|17|19')]
FIN10 = '$1$ n\'a qu\'un seul diviseur ; ${{t}}={{f}}\\times{{g}}$ ; $' + ev('7*j') + '=7\\times{{j}}$ : ils ne sont pas premiers.'
modele('O10a-cocher-premiers', 'Dire si un nombre est premier : cas 1', 'Pièges : 1, 51, 57, 87, 91.', None,
       [cocher('Coche tous les nombres premiers.', ['${{p}}$', '${{q}}$', '$1$', '${{t}}$', '$' + ev('7*j') + '$'], [0, 1], {2: UN, 3: PIEGE, 4: SEPT},
               [('p', '11|13|17|19|23|29|31|37|41|43|47'), ('q', '53|59|61|67|71|73|79|83|89|97'), *V10],
               ['Un nombre premier a exactement deux diviseurs, $1$ et lui-même.', FIN10, '${{p}}$ et ${{q}}$ sont premiers : ni $2$, ni $3$, ni $5$, ni $7$ ne les divise.'],
               'Essaie de diviser chaque nombre par $2$, $3$, $5$ et $7$.'),
        cocher('Coche tous les nombres premiers.', ['$2$', '${{q}}$', '$1$', '${{t}}$', '$' + ev('7*j') + '$'], [0, 1], {2: UN, 3: PIEGE, 4: SEPT},
               [('q', '53|59|61|67|71|73|79|83|89|97'), *V10],
               ['Un nombre premier a exactement deux diviseurs, $1$ et lui-même.', FIN10,
                '$2$ est premier : ses seuls diviseurs sont $1$ et $2$. ${{q}}$ est premier : ni $2$, ni $3$, ni $5$, ni $7$ ne le divise.'],
               'Combien de diviseurs a chaque nombre ? Essaie $2$, $3$, $5$ et $7$.')], delay=60)

C10 = ['${{N}}$ est premier.', '${{N}}$ est divisible par $7$.', '${{N}}$ est divisible par $11$.', '${{N}}$ est divisible par $13$.']
PREMIER = ('Pris pour premier', 'Un nombre premier plus petit le divise : essaie 7, 11 et 13 dans l\'ordre.')
DIVISE = ('Division fausse', 'Refais la division : le reste n\'est pas nul.')


def dire(k, variables, etapes):
    return qcm('Que peut-on dire du nombre ${{N}}$ ?', C10, k, {i: DIVISE if i else PREMIER for i in range(4) if i != k}, variables,
               ['${{N}}$ n\'est divisible ni par $2$, ni par $3$, ni par $5$. On essaie les nombres premiers suivants : $7$, $11$, $13$.', *etapes],
               'Essaie de diviser ${{N}}$ par $7$, par $11$, puis par $13$.')


modele('O10b-premier-ou-divisible', 'Dire si un nombre est premier : cas 2', 'Un nombre à trois chiffres.', None,
       [dire(0, [('N', '101|103|107|109|113|127|131|137|139|149|151|157|163|167|173|179|181|191|193|197|199|211|223|227|229|233|239|241|251|257|263|269|271|277|281|283')],
             ['Aucun ne le divise. Inutile d\'aller plus loin : $17\\times17=289$ dépasse ${{N}}$. ${{N}}$ est premier.']),
        *[dire(k, [('m', ms), ('N', f'eval:{d}*m')], [f'${{{{N}}}}={d}\\times{{{{m}}}}$ : ${{{{N}}}}$ est divisible par ${d}$, il n\'est pas premier.'])
          for k, d, ms in ((1, 7, '17|19|23|29|31|37'), (2, 11, '11|17|19|23'), (3, 13, '13|17|19'))]], delay=75)

# --- 12. Fraction irréductible ou non --------------------------------------------------------------------------------
modele_f = lot('premiers', FRACTIONS)


def fr(a, b):
    return '\\dfrac{ %s }{ %s }' % tuple(ev(x) if not x.isalpha() else '{{%s}}' % x for x in (a, b))


def simplifiable(d):
    return ('Diviseur commun non vu', f'Le numérateur et le dénominateur sont tous les deux des multiples de {d}.')


def fractions(premiere, seconde, variables, cond, communs, etape):
    """`communs` : trois (diviseur, num, dén), toutes simplifiables."""
    faux = [(f'{d}*{a}', f'{d}*{b}') for d, a, b in communs]
    return cocher('Coche toutes les fractions irréductibles.', ['$' + fr(*x) + '$' for x in (premiere, seconde, *faux)], [0, 1],
                  {i + 2: simplifiable(d) for i, (d, _, _) in enumerate(communs)}, variables,
                  [etape, *['$' + fr(*x) + '$ se simplifie par $%d$.' % c[0] for x, c in zip(faux, communs)]],
                  'Cherche un diviseur commun au numérateur et au dénominateur : essaie $2$, $3$, $5$, $7$, puis $11$, $13$, $17$.', cond)


modele_f('O12-cocher-irreductibles', 'Dire si une fraction est irréductible', 'Pièges : 91/65, 51/34, deux nombres impairs.', '2-238',
         [fractions(('a', 'b'), ('p', 'c'), [('a', '25|35|49|55'), ('b', '9|27|33|39'), ('p', '19|23|29'), ('c', '12..18'), ('x', '5|7'), ('y', '2|3|4|6'),
                                             ('z', '19|29'), ('w', '17|23')], ['gcd(a,b) == 1'],
                    [(13, 'x', 'y'), (17, '3', '2'), (3, 'z', 'w')],
                    '${{a}}$ et ${{b}}$ n\'ont pas de diviseur commun autre que $1$. ${{p}}$ est premier et ne divise pas ${{c}}$ : ces deux fractions sont irréductibles.'),
          fractions(('a', 'a+1'), ('c', 'p'), [('a', '14..35'), ('p', '19|23|29'), ('c', '12..18'), ('x', '7|11'), ('y', '3|5'), ('z', '3|5'), ('v', '2|7'),
                                               ('w', '17|23')], [],
                    [(11, 'z', 'v'), (7, 'x', 'y'), (3, 'w', '13')],
                    '${{a}}$ et $' + ev('a+1') + '$ se suivent : leur seul diviseur commun est $1$. ${{p}}$ est premier et ne divise pas ${{c}}$ : ces deux fractions sont irréductibles.')],
         delay=90)

# --- 13. Rendre une fraction irréductible -----------------------------------------------------------------------------
CONSIGNE = 'Donne le résultat sous la forme d\'une fraction irréductible.'
RENV = ('Fraction renversée', 'Tu as renversé la fraction : le numérateur reste au numérateur.')

IRR = {'pattern': '{{p}}/{{q}}', 'message': 'C\'est égal, mais on peut encore simplifier cette fraction.'}


def rendre_irreductible(d, variables, etape_d, hint, cond=()):
    num, den = ev(f'p*({d})'), ev(f'q*({d})')
    f = '\\dfrac{ %s }{ %s }' % (num, den)
    return poser(f'$${f}=?$$', variables, [case('\\frac{ {{p}} }{ {{q}} }', [err('\\frac{ {{q}} }{ {{p}} }', *RENV)], IRR)],
                 [etape_d, f'${num}={{{{p}}}}\\times{ev(d)}$ et ${den}={{{{q}}}}\\times{ev(d)}$.', f'${f}=\\textcolor{{{{{{color:primary.0}}}}}}{{ \\dfrac{{ {{{{p}}}} }}{{ {{{{q}}}} }} }}$',
                  '${{p}}$ et ${{q}}$ n\'ont pas de diviseur commun autre que $1$ : la fraction est irréductible.'], hint, cond)


modele_f('O13a-irreductible-1', 'Rendre une fraction irréductible : cas 1', 'Facteurs communs 2 et 3.', '2-238',
         [rendre_irreductible('2^u*3^v', [('u', '1..2'), ('v', '1..2'), ('p', '5|7|11|13'), ('q', '5|7|11|13')],
                              'Les deux nombres sont pairs, et la somme des chiffres de chacun est un multiple de $3$ : on peut simplifier par $2$ et par $3$.',
                              'Utilise les critères de divisibilité par $2$ et par $3$, jusqu\'à ce que tu ne puisses plus simplifier.', ['p != q'])],
         en_plus=[spec('simplifiée par 2 seulement', 0, ['\\frac{15}{21}'], 'bad_form', {'u': 1, 'v': 1, 'p': 5, 'q': 7})], consigne=CONSIGNE, delay=75)
modele_f('O13b-irreductible-2', 'Rendre une fraction irréductible : cas 2', 'Facteurs communs cachés : 7, 11 ou 13.', '2-238',
         [rendre_irreductible('r*s', [('p', '2|3|5'), ('q', '2|3|5'), ('r', '7|11'), ('s', '11|13')],
                              'Aucun petit diviseur commun : on essaie $7$, $11$ et $13$. Les deux nombres sont des multiples de ${{r}}$ et de ${{s}}$.',
                              'Divise le plus petit des deux nombres par $2$, $3$ ou $5$, puis cherche des diviseurs plus grands : $7$, $11$, $13$.', ['p != q', 'r != s'])],
         en_plus=[spec('simplifiée par 7 seulement', 0, ['\\frac{22}{33}'], 'bad_form', {'p': 2, 'q': 3, 'r': 7, 's': 11})], consigne=CONSIGNE, delay=90)
