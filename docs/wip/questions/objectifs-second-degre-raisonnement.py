"""Écrit les modèles neufs des objectifs « Problèmes et raisonnement » (28 à 32) du second degré de 1re spé.

Paquets validés par David le 2026-12-27 : docs/wip/objectifs-chapitre-progress.md, « Les deux paquets ».
L'objectif 28 (problème concret) n'a que des modèles déjà publiés. Les variations de l'objectif 31 viennent de
e5205176, publié, qui reste en place.

Usage : python3 docs/wip/questions/objectifs-second-degre-raisonnement.py scripts/questions/1spe-objectifs-second-degre-raisonnement
"""
import sys

from objectifs_second_degre_commun import case, dossier, err, reprendre, spec, var, variation

STATUT = 'Logique > Proposition mathématique > statut des lettres et des égalités'
CONDITION = 'Logique > Implication et équivalence > condition nécessaire, condition suffisante'
CONTRAPOSEE = 'Logique > Raisonnements > par contraposée'
ecrire = dossier(sys.argv[1], STATUT)
SOURCE = 'scripts/questions/1spe-0-logique/e5205176.json'

# --- Objectif 29 ------------------------------------------------------------------------------
H29 = "Développe chaque membre ; pour écarter une égalité, un seul nombre qui la rend fausse suffit."
M_DOUBLE = 'Il manque le double produit : essaie avec $x = 1$.'
M_MOINS = "Le carré d'une différence n'est pas une différence de carrés : essaie avec $x = 0$."
M_EQ = "Cette égalité n'est vraie que pour une valeur de $x$ : c'est une équation."
M_DIST = "Il faut multiplier les deux termes de la parenthèse."
M_CARRE = 'Le carré porte aussi sur le nombre devant $x$ : essaie avec $x = 1$.'


def cocher(options):
    return ('Coche toutes les égalités vraies pour tout réel $x$.\n\n```choix\nplusieurs: oui\n'
            + ''.join('- $%s$\n' % o for o in options) + '```')


v = {'a': 3, 'b': 5}
AB = [var('a', '2..6'), var('b', '2..6')]
ecrire('O29-cocher-les-identites', 'Cocher les égalités vraies pour tout réel', 'Quatre égalités : reconnaître les identités.',
       '1SPE-202',
       [variation(cocher(['(x+{{a}})^2=x^2+{{eval:2*a}}x+{{eval:a^2}}', '(x-{{b}})(x+{{b}})=x^2-{{eval:b^2}}',
                          '(x+{{b}})^2=x^2+{{eval:b^2}}', 'x^2-{{eval:2*a}}x+{{eval:a^2}}=0']), AB,
                  [case('0;1', [err('2', 'Double produit oublié', M_DOUBLE), err('3', 'Équation', M_EQ)])],
                  ['$(x+{{a}})^2=x^2+{{eval:2*a}}x+{{eval:a^2}}$ et $(x-{{b}})(x+{{b}})=x^2-{{eval:b^2}}$ : identités remarquables, vraies pour tout réel $x$.',
                   '$(x+{{b}})^2=x^2+{{eval:2*b}}x+{{eval:b^2}}$ : sans le double produit, l\'égalité n\'est vraie que pour $x=0$.',
                   '$x^2-{{eval:2*a}}x+{{eval:a^2}}=(x-{{a}})^2$ est nul seulement pour $x={{a}}$.'], H29, ['a != b']),
        variation(cocher(['{{a}}x(x-{{b}})={{a}}x^2-{{eval:a*b}}x', '{{a}}(x+{{b}})={{a}}x+{{b}}',
                          '(x-{{a}})^2=x^2-{{eval:a^2}}', '({{a}}x)^2={{a}}x^2']), AB,
                  [case('0', [err('1', 'Distributivité', M_DIST), err('2', 'Carré d\'une différence', M_MOINS),
                              err('3', 'Carré du nombre oublié', M_CARRE)])],
                  ['${{a}}x(x-{{b}})={{a}}x^2-{{eval:a*b}}x$ : on a développé, c\'est vrai pour tout réel $x$.',
                   '${{a}}(x+{{b}})={{a}}x+{{eval:a*b}}$, pas ${{a}}x+{{b}}$.',
                   '$(x-{{a}})^2=x^2-{{eval:2*a}}x+{{eval:a^2}}$ : fausse par exemple pour $x=0$.',
                   '$({{a}}x)^2={{eval:a^2}}x^2$ : fausse par exemple pour $x=1$.'], H29),
        variation(cocher(['(x-{{a}})^2=x^2-{{eval:2*a}}x+{{eval:a^2}}', 'x^2+{{b}}x=x(x+{{b}})',
                          'x^2-{{eval:b^2}}=(x-{{b}})(x+{{b}})', 'x^2={{b}}x']), AB,
                  [case('0;1;2', [err('3', 'Équation', 'Une des égalités est une équation : essaie avec $x = 1$.')])],
                  ['$(x-{{a}})^2=x^2-{{eval:2*a}}x+{{eval:a^2}}$ : identité remarquable.', '$x^2+{{b}}x=x(x+{{b}})$ : $x$ mis en facteur.',
                   '$x^2-{{eval:b^2}}=(x-{{b}})(x+{{b}})$ : différence de deux carrés.',
                   '$x^2={{b}}x$ n\'est vraie que pour $x=0$ et $x={{b}}$ : c\'est une équation.'], H29, ['a != b'])],
       [spec('les deux identités', 0, '0;1', 'correct', v), spec('double produit', 0, '0;1;2', 'incorrect', v, M_DOUBLE),
        spec('équation', 0, '0;1;3', 'incorrect', v, M_EQ), spec('une seule', 0, '0', 'unoptimal_form', v),
        spec('la seule identité', 1, '0', 'correct', v), spec('distributivité', 1, '0;1', 'incorrect', v, M_DIST),
        spec('carré d\'une différence', 1, '0;2', 'incorrect', v, M_MOINS), spec('carré du nombre', 1, '0;3', 'incorrect', v, M_CARRE),
        spec('les trois identités', 2, '0;1;2', 'correct', v),
        spec('une manque', 2, '0;1', 'unoptimal_form', v),
        spec('équation cochée', 2, '0;1;2;3', 'incorrect', v, 'Une des égalités est une équation : essaie avec $x = 1$.')],
       noeud=STATUT, delay=90)

# --- Objectif 30 ------------------------------------------------------------------------------
ROLES = ['une variable', 'une inconnue', 'un paramètre']
MR = ['Une variable prend toutes les valeurs d\'un ensemble.', 'Une inconnue est un nombre que l\'on cherche.',
      'Un paramètre est un nombre fixé, mais quelconque : on ne le cherche pas.']
H30 = 'Quelle lettre est fixée ? Laquelle cherche-t-on ? Laquelle prend toutes les valeurs ?'


def role(i):
    return case(str(i), [err(str(j), 'Rôle : ' + ROLES[j], MR[j]) for j in range(3) if j != i])


def lettres(situation, l1, r1, l2, r2, variables, etapes):
    choix = '```choix\nmelanger: non\n' + ''.join('- %s\n' % r for r in ROLES) + '```'
    return variation('%s\n\nIci, la lettre $%s$ est :\n\n%s\n\nEt la lettre $%s$ est :\n\n%s' % (situation, l1, choix, l2, choix), variables, [role(r1), role(r2)], etapes, H30)


SITUATIONS = [
    ('Soit $m$ un nombre réel. On cherche les réels $x$ tels que $x^2+mx-{{b}}=0$.', 'm', 2, 'x', 1, [var('b', '2..9')],
     ["$m$ est fixé, mais quelconque : c'est un **paramètre**.", "On cherche $x$ : c'est une **inconnue**."], {'b': 3}),
    ('Soit $k$ un nombre réel. On note $f$ la fonction définie sur $\\mathbb{R}$ par $f(x)={{a}}x^2+k$.', 'x', 0, 'k', 2, [var('a', '2..9')],
     ["$x$ prend toutes les valeurs réelles : c'est une **variable**.",
      "$k$ est fixé, mais quelconque : c'est un **paramètre**."], {'a': 3}),
    ('On note $f$ la fonction définie sur $\\mathbb{R}$ par $f(x)=x^2+{{b}}x$. On cherche les réels $a$ tels que $f(a)={{c}}$.', 'a', 1,
     'x', 0, [var('b', '2..9'), var('c', '1..9')],
     ["On cherche $a$ : c'est une **inconnue**.",
      "$x$ sert à définir $f$, il prend toutes les valeurs réelles : c'est une **variable**."], {'b': 3, 'c': 4}),
    ('On lance une balle avec une vitesse $v$ fixée. Sa hauteur, en mètres, est donnée à chaque instant $t$, en secondes, par '
     '$h(t)=-5t^2+vt+{{b}}$.', 't', 0, 'v', 2, [var('b', '1..3')],
     ["$t$ prend toutes les valeurs du temps de vol : c'est une **variable**.",
      "$v$ est fixée, mais quelconque : c'est un **paramètre**."], {'b': 2}),
]
variations, specs = [], []
for i, (texte, l1, r1, l2, r2, variables, etapes, valeurs) in enumerate(SITUATIONS):
    variations.append(lettres(texte, l1, r1, l2, r2, variables, etapes))
    specs.append(spec('bons rôles', i, [str(r1), str(r2)], 'correct', valeurs))
    specs.append(spec('rôles échangés', i, [str(r2), str(r1)], 'incorrect', valeurs))
    autre = 3 - r1 - r2
    specs.append(spec('première lettre', i, [str(autre), str(r2)], 'incorrect', valeurs, MR[autre]))
ecrire('O30-role-de-deux-lettres', 'Donner le rôle de deux lettres', 'Variable, inconnue ou paramètre, dans une même situation.',
       '1SPE-366', variations, specs, noeud=STATUT, delay=45)

# --- Objectif 31 ------------------------------------------------------------------------------
H31 = 'Si la première est vraie, la seconde l\'est-elle ? Et dans l\'autre sens ?'


def condition(nom, titre, description, index, level=2):
    v, s = reprendre(SOURCE, index, indice=H31)
    ecrire(nom, titre, description, '1SPE-201', [v], s, noeud=CONDITION, level=level, delay=60,
           options={'constraints': {'spaces': 'off'}})


condition('O31a-condition-multiples', 'Condition nécessaire, suffisante : multiples', 'Multiples et diviseurs.', 2)
condition('O31b-condition-inegalites', 'Condition nécessaire, suffisante : inégalités', 'x < a et x < b.', 0)
condition('O31c-condition-carres', 'Condition nécessaire, suffisante : carrés', 'x et x².', 1)

# --- Objectif 32 ------------------------------------------------------------------------------
H32 = 'La contraposée de « si $P$, alors $Q$ » est « si non $Q$, alors non $P$ ».'
M_RECIPROQUE = "C'est la réciproque : elle peut être fausse."
M_NIER = "On a nié les deux parties sans les échanger."
M_CONTRAIRE = "Le contraire d'une des deux parties est mal écrit."


def contraposee(phrase, options, variables, etape):
    return variation('La contraposée de « %s » est :\n\n```choix\n%s```' % (phrase, ''.join('- %s\n' % o for o in options)), variables,
                     [case('0', [err('1', 'Réciproque', M_RECIPROQUE), err('2', 'Négation sans échange', M_NIER),
                                 err('3', 'Contraire mal écrit', M_CONTRAIRE)])],
                     ['On échange les deux parties, et on prend le contraire de chacune.', etape], H32)


PHRASES = [
    ('si $x>{{a}}$, alors $x^2>{{eval:a^2}}$',
     ['si $x^2\\leqslant{{eval:a^2}}$, alors $x\\leqslant{{a}}$', 'si $x^2>{{eval:a^2}}$, alors $x>{{a}}$',
      'si $x\\leqslant{{a}}$, alors $x^2\\leqslant{{eval:a^2}}$', 'si $x^2<{{eval:a^2}}$, alors $x<{{a}}$'],
     [var('a', '2..9')], 'Le contraire de $x^2>{{eval:a^2}}$ est $x^2\\leqslant{{eval:a^2}}$ ; celui de $x>{{a}}$ est $x\\leqslant{{a}}$.', {'a': 3}),
    ("si $n$ est un multiple de ${{eval:m*c}}$, alors $n$ est un multiple de ${{m}}$",
     ["si $n$ n'est pas un multiple de ${{m}}$, alors $n$ n'est pas un multiple de ${{eval:m*c}}$",
      'si $n$ est un multiple de ${{m}}$, alors $n$ est un multiple de ${{eval:m*c}}$',
      "si $n$ n'est pas un multiple de ${{eval:m*c}}$, alors $n$ n'est pas un multiple de ${{m}}$",
      "si $n$ n'est pas un multiple de ${{m}}$, alors $n$ est un multiple de ${{eval:m*c}}$"],
     [var('m', '2..5'), var('c', '2..4')], 'Le contraire de « est un multiple » est « n\'est pas un multiple ».', {'m': 3, 'c': 2}),
    ("si $ac<0$, alors l'équation $ax^2+bx+c=0$ a deux solutions réelles",
     ["si l'équation $ax^2+bx+c=0$ n'a pas deux solutions réelles, alors $ac\\geqslant0$",
      "si l'équation $ax^2+bx+c=0$ a deux solutions réelles, alors $ac<0$",
      "si $ac\\geqslant0$, alors l'équation $ax^2+bx+c=0$ n'a pas deux solutions réelles",
      "si l'équation $ax^2+bx+c=0$ n'a pas deux solutions réelles, alors $ac>0$"],
     [], 'Le contraire de $ac<0$ est $ac\\geqslant0$ : ne pas oublier le cas où le produit est nul.', {}),
]
specs = []
for i, p in enumerate(PHRASES):
    specs += [spec('contraposée', i, '0', 'correct', p[4]), spec('réciproque', i, '1', 'incorrect', p[4], M_RECIPROQUE),
              spec('négation sans échange', i, '2', 'incorrect', p[4], M_NIER), spec('contraire', i, '3', 'incorrect', p[4], M_CONTRAIRE)]
ecrire('O32a-trouver-la-contraposee', "Trouver la contraposée d'une phrase", 'Trois phrases différentes, avec leurs pièges.', '1SPE-205',
       [contraposee(*p[:4]) for p in PHRASES], specs, noeud=CONTRAPOSEE, level=2, delay=60)

M_DIRECT = "La phrase dit l'inverse : relis-la en partant de ce que l'on sait."
M_RIEN = 'La contraposée permet de conclure ici.'
M_TROP = "La phrase ne dit rien dans ce cas : ne pas confondre avec la contraposée."
RIEN = 'on ne peut rien en déduire'


def conclure(phrase, fait, options, erreurs, variables, etapes):
    return variation('On sait que « %s ».\n\n%s Avec cette seule phrase :\n\n```choix\n%s```'
                     % (phrase, fait, ''.join('- %s\n' % o for o in options)), variables,
                     [case('0', [err(str(k + 1), label, m) for k, (label, m) in enumerate(erreurs)])], etapes, H32)


CONCLUT = [('Conclusion inverse', M_DIRECT), ('Rien', M_RIEN)]
MULTIPLE = PHRASES[1][0]
CAS = [
    (PHRASES[0][0], 'Un réel $x$ vérifie $x^2={{b}}$.', ['$x\\leqslant{{a}}$', '$x>{{a}}$', RIEN], CONCLUT,
     [var('a', '4..9'), var('d', '1..6'), var('b', 'eval:a^2-d')],
     ['Contraposée : si $x^2\\leqslant{{eval:a^2}}$, alors $x\\leqslant{{a}}$.', 'Or ${{b}}\\leqslant{{eval:a^2}}$ : donc $x\\leqslant{{a}}$.'],
     {'a': 5, 'd': 4, 'b': 21}),
    (MULTIPLE, "Un entier $n$ n'est pas un multiple de ${{m}}$.",
     ["$n$ n'est pas un multiple de ${{eval:m*c}}$", '$n$ est un multiple de ${{eval:m*c}}$', RIEN], CONCLUT,
     [var('m', '2..5'), var('c', '2..4')],
     ["Contraposée : si $n$ n'est pas un multiple de ${{m}}$, alors $n$ n'est pas un multiple de ${{eval:m*c}}$.",
      "Donc $n$ n'est pas un multiple de ${{eval:m*c}}$."], {'m': 3, 'c': 2}),
    (PHRASES[2][0], "Une équation $ax^2+bx+c=0$, avec $a\\neq0$, n'a aucune solution réelle.",
     ['$ac\\geqslant0$', '$ac<0$', RIEN], CONCLUT, [],
     ["Contraposée : si l'équation n'a pas deux solutions réelles, alors $ac\\geqslant0$.", 'Donc $ac\\geqslant0$.'], {}),
    (MULTIPLE, "Un entier $n$ n'est pas un multiple de ${{eval:m*c}}$.",
     [RIEN, "$n$ n'est pas un multiple de ${{m}}$", '$n$ est un multiple de ${{m}}$'],
     [('Négation sans échange', M_TROP), ('Conclusion inverse', M_TROP)], [var('m', '2..5'), var('c', '2..4')],
     ["La phrase part des multiples de ${{eval:m*c}}$, sa contraposée part des nombres qui ne sont pas multiples de ${{m}}$ : aucune ne s'applique.",
      "En effet, ${{m}}$ et ${{eval:m+1}}$ ne sont pas des multiples de ${{eval:m*c}}$ ; le premier est un multiple de ${{m}}$, l'autre non."],
     {'m': 3, 'c': 2}),
]
specs = []
for i, c in enumerate(CAS):
    specs += [spec('bonne conclusion', i, '0', 'correct', c[6])]
    specs += [spec(label.lower(), i, str(k + 1), 'incorrect', c[6], m) for k, (label, m) in enumerate(c[3])]
ecrire('O32b-conclure-par-contraposee', 'Conclure avec la contraposée', 'Trois cas où elle conclut, un cas où rien ne se déduit.', '1SPE-205',
       [conclure(*c[:6]) for c in CAS], specs, noeud=CONTRAPOSEE, level=2, delay=75)
