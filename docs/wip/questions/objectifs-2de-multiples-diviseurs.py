"""Objectifs 1 à 4 de « Raisonner sur les entiers » (2de) : multiples, division euclidienne, critères, diviseurs. 8 modèles.

Usage, depuis la racine : python3 docs/wip/questions/objectifs-2de-multiples-diviseurs.py
- O3a : une variation par profil de divisibilité ; les conditions gardent le profil.
- O4 : l'énoncé ne dit pas combien il y a de diviseurs, au contraire de `5e6ce5a3`.
"""
from objectifs_multiples_commun import MULTIPLES, case, cocher, ensemble, err, ev, gras, lot, poser, rep, spec

modele = lot('diviseurs', MULTIPLES)

# --- 1. Multiple ou diviseur ------------------------------------------------------------------------------------
H1 = 'Un multiple de ${{b}}$ s\'écrit ${{b}}\\times k$, avec $k$ entier.'
DIVISEUR = ('Diviseur pris pour un multiple', 'C\'est un diviseur, pas un multiple : tu as inversé les deux mots.')
PARTIEL = ('Multiple d\'un diviseur', 'Ce nombre est dans la table d\'un diviseur, pas dans celle du nombre demandé : pose la division.')
CHIFFRE = ('Même chiffre des unités', 'Avoir le même chiffre des unités ne suffit pas : pose la division.')
NON1 = ('$%s={{b}}\\times%s+%s$ : le reste n\'est pas nul.')

modele('O1a-cocher-multiples', 'Cocher les multiples d\'un nombre', 'Un intrus est un diviseur, un autre finit par le même chiffre.', '2-236',
       [cocher('Coche tous les multiples de ${{b}}$.',
               ['$' + ev('b*k') + '$', '$' + ev('b*m') + '$', '${{q}}$', '$' + ev('b*h+q') + '$', '$' + ev('b*j+10') + '$'], [0, 1],
               {2: DIVISEUR, 3: PARTIEL, 4: CHIFFRE},
               [('p', '2|3'), ('q', '6..9'), ('b', 'eval:p*q'), ('k', '3..6'), ('m', '7..12'), ('h', '3..9'), ('j', '3..9')],
               ['$' + ev('b*k') + '={{b}}\\times{{k}}$ et $' + ev('b*m') + '={{b}}\\times{{m}}$ sont des multiples de ${{b}}$.',
                '${{q}}$ est un **diviseur** de ${{b}}$ : ${{b}}={{q}}\\times{{p}}$.',
                NON1 % (ev('b*h+q'), '{{h}}', '{{q}}'), NON1 % (ev('b*j+10'), '{{j}}', '10')],
               H1, ['b > 10', 'h != j', 'b*h+q != b*j+10']),
        cocher('Coche tous les multiples de ${{b}}$.',
               ['${{b}}$', '$' + ev('b*m') + '$', '${{q}}$', '$' + ev('b*h+q') + '$', '$' + ev('b*j+10') + '$'], [0, 1],
               {2: DIVISEUR, 3: PARTIEL, 4: CHIFFRE},
               [('p', '2|3'), ('q', '6..9'), ('b', 'eval:p*q'), ('m', '4..12'), ('h', '3..9'), ('j', '3..9')],
               ['${{b}}={{b}}\\times1$ : un nombre est un multiple de lui-même. $' + ev('b*m') + '={{b}}\\times{{m}}$ aussi.',
                '${{q}}$ est un **diviseur** de ${{b}}$ : ${{b}}={{q}}\\times{{p}}$.',
                NON1 % (ev('b*h+q'), '{{h}}', '{{q}}'), NON1 % (ev('b*j+10'), '{{j}}', '10')],
               H1, ['b > 10', 'h != j', 'b*h+q != b*j+10'])], delay=60)

MULTIPLE = ('Multiple pris pour un diviseur', 'C\'est un multiple, pas un diviseur : tu as inversé les deux mots.')
RESTE = ('Reste non nul', 'La division ne tombe pas juste : le reste n\'est pas nul.')
H1B = 'Un nombre est un diviseur de ${{N}}$ si la division de ${{N}}$ par ce nombre tombe juste.'
FIN1B = ['$' + ev('t*N') + '={{N}}\\times{{t}}$ est un **multiple** de ${{N}}$.',
         'Les divisions de ${{N}}$ par ${{c}}$ et par ${{f}}$ ont un reste non nul.']
modele('O1b-cocher-diviseurs', 'Cocher les diviseurs d\'un nombre', 'Un intrus est un multiple.', '2-418',
       [cocher('Coche tous les diviseurs de ${{N}}$.', ['${{a}}$', '${{b}}$', '$' + ev('t*N') + '$', '${{c}}$', '${{f}}$'], [0, 1],
               {2: MULTIPLE, 3: RESTE, 4: RESTE},
               [('a', '4..9'), ('b', '10..16'), ('N', 'eval:a*b'), ('t', '2|3'), ('c', '3..9'), ('f', '11..19')],
               ['${{N}}={{a}}\\times{{b}}$ : ${{a}}$ et ${{b}}$ sont des diviseurs de ${{N}}$.', *FIN1B], H1B,
               ['mod(N,c) != 0', 'mod(N,f) != 0']),
        cocher('Coche tous les diviseurs de ${{N}}$.', ['$1$', '${{N}}$', '$' + ev('t*N') + '$', '${{c}}$', '${{f}}$'], [0, 1],
               {2: MULTIPLE, 3: RESTE, 4: RESTE},
               [('a', '4..9'), ('b', '10..16'), ('N', 'eval:a*b'), ('t', '2|3'), ('c', '3..9'), ('f', '11..19')],
               ['${{N}}=1\\times{{N}}$ : $1$ et ${{N}}$ sont toujours des diviseurs de ${{N}}$.', *FIN1B], H1B,
               ['mod(N,c) != 0', 'mod(N,f) != 0'])], delay=60)

# --- 2. Division euclidienne --------------------------------------------------------------------------------------
FORME2 = {'pattern': '{{b}}*k:integer + r:integer & gte(0) & lt({{b}})',
          'message': 'C\'est égal, mais on demande la division euclidienne : le reste doit être plus petit que ${{b}}$.'}
egalite = poser(
    'Écris la division euclidienne de ${{n}}$ par ${{b}}$ sous la forme ${{n}}={{b}}\\times q+r$.\n\n${{n}}=?$',
    [('b', '6..25'), ('q', '5..40'), ('r', '1..24'), ('n', 'eval:b*q+r')],
    [case('{{b}}\\times{{q}}+{{r}}', [
        err('{{b}}\\times{{q}}', 'Reste oublié', 'Tu as oublié le reste.'),
        err('{{b}}\\times{{q}}+' + ev('b-r'), 'Ce qui manque au lieu du reste',
            'Tu as ajouté ce qui manque pour atteindre le multiple suivant, pas le reste.'),
        err('{{b}}\\times{{r}}+{{q}}', 'Quotient et reste inversés', 'Tu as inversé le quotient et le reste.')], FORME2)],
    ['On cherche le plus grand multiple de ${{b}}$ qui ne dépasse pas ${{n}}$ : ${{b}}\\times{{q}}=' + ev('b*q') + '$, et '
     '${{b}}\\times' + ev('q+1') + '=' + ev('b*(q+1)') + '$ est trop grand.',
     'Le reste est ${{n}}-' + ev('b*q') + '={{r}}$, plus petit que ${{b}}$.',
     '${{n}}=' + '\\textcolor{{{color:primary.0}}}{ {{b}}\\times{{q}}+{{r}} }$'],
    'Cherche le plus grand multiple de ${{b}}$ qui ne dépasse pas ${{n}}$.', ['r < b', 'n <= 999', 'r != q', '2*r != b'])
JEU = {'b': 12, 'q': 7, 'r': 5, 'n': 89}
modele('O2a-ecrire-egalite', 'Écrire une division euclidienne : cas 1', 'Écrire l\'égalité en entier.', '2-236', [egalite],
       en_plus=[spec('reste trop grand', 0, ['12\\times6+17'], 'bad_form', JEU), spec('facteurs échangés', 0, ['7\\times12+5'], 'correct', JEU)],
       delay=90)

modele('O2b-reste-trop-grand', 'Écrire une division euclidienne : cas 2', 'À partir d\'une égalité juste dont le « reste » est trop grand.', '2-236',
       [poser('On sait que ${{n}}={{b}}\\times' + ev('q-m') + '+' + ev('r+m*b') + '$.\n\nDans la division euclidienne de ${{n}}$ par ${{b}}$, '
              'le quotient est $?$ et le reste est $?$.',
              [('b', '4..12'), ('q', '6..40'), ('m', '1|2'), ('r', '1..11'), ('n', 'eval:b*q+r')],
              [rep('q', ('q-m', 'Quotient recopié', 'Tu as recopié le quotient, mais le nombre ajouté est plus grand que le diviseur.'),
                   ('q+m', 'Quotient trop grand', 'Avec ce quotient, tu dépasses le nombre à diviser.')),
               rep('r', ('r+m*b', 'Reste recopié', 'Ce nombre est plus grand que le diviseur : ce n\'est pas le reste.'),
                   ('b-r', 'Ce qui manque au lieu du reste', 'C\'est ce qui manque pour atteindre le multiple suivant, pas le reste.'))],
              ['$' + ev('r+m*b') + '$ est plus grand que ${{b}}$ : ce n\'est pas le reste. '
               '$' + ev('r+m*b') + '={{b}}\\times{{m}}+{{r}}$.',
               '${{n}}={{b}}\\times' + ev('q-m') + '+{{b}}\\times{{m}}+{{r}}={{b}}\\times' + ev('q') + '+{{r}}$',
               'Le quotient est $' + gras('q') + '$ et le reste $' + gras('r') + '$, plus petit que ${{b}}$.'],
              'Le reste doit être plus petit que ${{b}}$. Est-ce le cas de $' + ev('r+m*b') + '$ ?', ['r < b'])], combien=3, delay=75)

# --- 3. Critères de divisibilité ----------------------------------------------------------------------------------
ERR3 = {0: ('Critère de 2', 'Le chiffre des unités est impair : le nombre n\'est pas divisible par 2.'),
        1: ('Critère de 3', 'La somme des chiffres n\'est pas un multiple de 3.'),
        2: ('Critère de 4', 'Le nombre formé par les deux derniers chiffres n\'est pas un multiple de 4.'),
        3: ('Critère de 5', 'Le chiffre des unités n\'est ni 0 ni 5.'),
        4: ('Critère de 9', 'La somme des chiffres n\'est pas un multiple de 9.')}
D3 = (2, 3, 4, 5, 9)


def profil(pas, justes):
    """Multiples de `pas` à trois chiffres divisibles exactement par les nombres `justes`."""
    ind = [D3.index(x) for x in justes]
    non = [i for i in range(5) if i not in ind]
    liste = ', '.join(f'${x}$' for x in justes[:-1]) + f' et ${justes[-1]}$'
    return cocher('Coche tous les nombres par lesquels ${{n}}$ est divisible.', [f'${x}$' for x in D3], ind, {i: ERR3[i] for i in non},
                  [('k', f'{-(-100 // pas)}..{999 // pas}'), ('n', f'eval:{pas}*k'), ('u', 'eval:mod(n,10)'), ('d', 'eval:mod((n-u)/10,10)'),
                   ('c', 'eval:(n-10*d-u)/100'), ('s', 'eval:c+d+u')],
                  ['**Par $2$ et par $5$** : le chiffre des unités est ${{u}}$.',
                   '**Par $3$ et par $9$** : la somme des chiffres ${{c}}$, ${{d}}$ et ${{u}}$ est ${{s}}$.',
                   '**Par $4$** : les deux derniers chiffres, ${{d}}$ et ${{u}}$, forment le nombre $' + ev('10*d+u') + '$.',
                   '${{n}}$ est divisible par ' + liste + '.'],
                  'Pour $2$ et $5$, regarde le dernier chiffre ; pour $4$, les deux derniers ; pour $3$ et $9$, la somme des chiffres.',
                  [f'mod(n,{D3[i]}) != 0' for i in non], melanger=False)


modele('O3a-cocher-criteres', 'Utiliser les critères de divisibilité : cas 1', 'Cocher parmi 2, 3, 4, 5 et 9.', '2-236',
       [profil(12, (2, 3, 4)), profil(18, (2, 3, 9)), profil(45, (3, 5, 9)), profil(20, (2, 4, 5)), profil(30, (2, 3, 5)), profil(36, (2, 3, 4, 9))],
       combien=1, delay=60)

Q3B = 'Coche tous les chiffres que l\'on peut écrire à la place de $\\square$ pour que ${{a}}\\square{{c}}$ soit divisible par $%d$.'
V3B = [('a', '1..9'), ('c', '0..9'), ('s', 'eval:a+c')]
PAS3 = ('Critère de 3', 'Avec ce chiffre, la somme des chiffres n\'est pas un multiple de 3.')
SEUL3 = ('Multiple de 3 seulement', 'Avec ce chiffre, la somme des chiffres est un multiple de 3, mais pas de 9.')
modele('O3b-chiffre-manquant', 'Utiliser les critères de divisibilité : cas 2', 'Cocher les chiffres qui conviennent.', '2-236',
       [cocher(Q3B % 3, [f'${i}$' for i in range(10)], '{{r}};{{eval:r+3}};{{eval:r+6}}{{if:r==0|;9|}}',
               {ev(f'r+{i}'): PAS3 for i in (1, 2, 4, 5)}, [*V3B, ('r', 'eval:mod(3-mod(s,3),3)')],
               ['La somme des chiffres connus est ${{a}}+{{c}}={{s}}$.',
                'La somme de tous les chiffres doit être un multiple de $3$ : on peut ajouter ${{r}}$, $' + ev('r+3') + '$, $' + ev('r+6') + '${{if:r==0|, $9$|}}.'],
               'Additionne les chiffres connus. Que faut-il ajouter pour obtenir un multiple de $3$ ?', melanger=False),
        cocher(Q3B % 9, [f'${i}$' for i in range(10)], '{{r}}{{if:r==0|;9|}}',
               {ev('mod(r+3,9)'): SEUL3, ev('mod(r+6,9)'): SEUL3}, [*V3B, ('r', 'eval:mod(9-mod(s,9),9)')],
               ['La somme des chiffres connus est ${{a}}+{{c}}={{s}}$.',
                'La somme de tous les chiffres doit être un multiple de $9$ : on peut ajouter ${{r}}${{if:r==0| ou $9$|}}.'],
               'Additionne les chiffres connus. Que faut-il ajouter pour obtenir un multiple de $9$ ?', melanger=False)], delay=75)

# --- 4. Tous les diviseurs ----------------------------------------------------------------------------------------
Q4 = 'L\'ensemble de tous les diviseurs positifs de ${{n}}$ est $?$ (entre accolades, séparés par des points-virgules).'
H4 = 'Essaie $1$, $2$, $3$… dans l\'ordre : chaque diviseur trouvé en donne un autre, le quotient.'
BORDS = 'Tu as oublié 1 et le nombre lui-même : ce sont toujours des diviseurs.'
PETITS = 'À chaque diviseur trouvé correspond un autre diviseur : le quotient de la division.'
RACINE = 'Tu as oublié un diviseur : celui qui, multiplié par lui-même, donne le nombre.'


def diviseurs(variables, petits, grands, milieu=None):
    """`petits` et `grands` vont par paires de produit n ; `milieu` : le nombre dont le carré est n."""
    tous = petits + ([milieu] if milieu else []) + grands[::-1]
    erreurs = [(tous[1:-1], '1 et n oubliés', BORDS), (petits + ([milieu] if milieu else []), 'Quotients oubliés', PETITS)]
    if milieu:
        erreurs.insert(0, (petits + grands[::-1], 'Racine oubliée', RACINE))
    paires = [f'{ev(a)}\\times{ev(b)}' for a, b in zip(petits, grands)] + ([f'{ev(milieu)}\\times{ev(milieu)}'] if milieu else [])
    return poser(Q4, variables, [ensemble(tous, *erreurs)],
                 ['On cherche toutes les écritures de ${{n}}$ comme produit de deux entiers :', *['${{n}}=' + p + '$' for p in paires],
                  'Les diviseurs de ${{n}}$ sont ' + ', '.join(f'${ev(x)}$' for x in tous[:-1]) + f' et ${ev(tous[-1])}$.'], H4)


modele('O4a-diviseurs-1', 'Trouver tous les diviseurs d\'un nombre : cas 1', 'Le nombre de diviseurs n\'est pas donné.', '2-418',
       [diviseurs([('p', '5|7|11|13'), ('n', 'eval:4*p')], ['1', '2', '4'], ['4*p', '2*p', 'p']),
        diviseurs([('p', '7|11|13'), ('n', 'eval:6*p')], ['1', '2', '3', '6'], ['6*p', '3*p', '2*p', 'p']),
        diviseurs([('n', '30')], ['1', '2', '3', '5'], ['30', '15', '10', '6']),
        diviseurs([('p', '5|7'), ('n', 'eval:9*p')], ['1', '3', 'p'], ['9*p', '3*p', '9'])], combien=1, delay=150, level=2)
modele('O4b-diviseurs-2', 'Trouver tous les diviseurs d\'un nombre : cas 2', 'Carré parfait ; le nombre de diviseurs n\'est pas donné.', '2-418',
       [diviseurs([('n', '36')], ['1', '2', '3', '4'], ['36', '18', '12', '9'], '6'),
        diviseurs([('p', '2|3'), ('n', 'eval:p^4')], ['1', 'p'], ['p^4', 'p^3'], 'p^2'),
        diviseurs([('p', '5|7'), ('n', 'eval:4*p^2')], ['1', '2', '4', 'p'], ['4*p^2', '2*p^2', 'p^2', '4*p'], '2*p'),
        diviseurs([('n', '64')], ['1', '2', '4'], ['64', '32', '16'], '8')], combien=1, delay=150, level=2)
