"""Écrit les modèles neufs des objectifs « Équations » (19 à 22) du second degré de 1re spé.

Paquets validés par David le 2026-12-27 : docs/wip/objectifs-chapitre-progress.md, « Les deux paquets ».
Les variations viennent de modèles publiés (32993a13, ab2bfc54, a08d33ab, 29f4ca68), qui restent en place.

- Titres « cas 1 », « cas 2 »… quand le titre soufflerait la réponse ; le cas est dans la description.
- Objectif 21 : les quatre mêmes choix dans les quatre modèles « me tester ».

Usage : python3 docs/wip/questions/objectifs-second-degre-equations.py scripts/questions/1spe-objectifs-second-degre-equations
"""
import sys

from objectifs_second_degre_commun import X, case, dossier, err, reprendre, spec, var, variation

DISC = 'Algèbre > Équations : second degré > discriminant'
ecrire = dossier(sys.argv[1], DISC)
NOMBRE = 'scripts/questions/1spe-0-second-degre/32993a13.json'
RESOUDRE = 'scripts/questions/idees-1re-second-degre-neufs/f1-resoudre-equation-ensemble.json'
PARAMETRE = 'scripts/questions/idees-1re-second-degre-neufs/f4-parametre-m.json'

# --- Objectif 19 ------------------------------------------------------------------------------
CHOIX19 = ("```choix\nmelanger: non\n- n'a aucune solution réelle\n- a une seule solution réelle\n"
           '- a deux solutions réelles\n```')
H19 = 'Le nombre de solutions dépend du signe du discriminant.'
M19 = ["Il n'y a aucune solution seulement quand le discriminant est strictement négatif.",
       "Il y a une seule solution seulement quand le discriminant est nul.",
       'Il y a deux solutions seulement quand le discriminant est strictement positif.']
FIN19 = ["l'équation n'a **aucune solution** réelle.", "l'équation a **une seule solution**.",
         "l'équation a **deux solutions**."]
SIGNE = ['<', '=', '>']


def erreurs19(bon):
    return [err(str(i), 'Signe du discriminant', M19[i]) for i in range(3) if i != bon]


def donne(bon, expression):
    valeur = '0' if expression is None else '{{d}}'
    return variation("Le discriminant d'une équation du second degré vaut $\\Delta=%s$. Cette équation :\n\n%s"
                     % (valeur, CHOIX19), [var('d', expression)] if expression else [],
                     [case(str(bon), erreurs19(bon))],
                     ['Comme $\\Delta%s0$, %s' % (SIGNE[bon], FIN19[bon])], H19)


ecrire('O19a-discriminant-donne', 'Nombre de solutions, discriminant donné', 'Δ positif, négatif ou nul est donné.',
       '1SPE-386', [donne(2, '1..60'), donne(0, '-60..-1'), donne(1, None)],
       [spec('Δ = 12', 0, '2', 'correct', {'d': 12}), spec('une seule', 0, '1', 'incorrect', {'d': 12}, M19[1]),
        spec('Δ = −7', 1, '0', 'correct', {'d': -7}), spec('deux', 1, '2', 'incorrect', {'d': -7}, M19[2]),
        spec('Δ = 0', 2, '1', 'correct', {}), spec('aucune', 2, '0', 'incorrect', {}, M19[0])], delay=20)


def combien(nom, cas, description, bon, index, valeurs):
    v, _ = reprendre(NOMBRE, index, enonce="L'équation ${{eval:a*x^2+b*x+c}}=0$ :\n\n" + CHOIX19, indice=H19)
    v['blanks'] = [case(str(bon), erreurs19(bon))]
    v['correction']['steps'][-1] = 'Comme $\\Delta%s0$, %s' % (SIGNE[bon], FIN19[bon])
    autres = [i for i in range(3) if i != bon]
    ecrire(nom, 'Nombre de solutions : cas %d' % cas, description, '1SPE-386', [v],
           [spec('bonne réponse', 0, str(bon), 'correct', valeurs)]
           + [spec('signe du discriminant', 0, str(i), 'incorrect', valeurs, M19[i]) for i in autres], delay=60)


combien('O19b-nombre-de-solutions-1', 1, 'Δ > 0 : deux solutions.', 2, 3, {'a': 2, 'b': -7, 'c': 1})
combien('O19c-nombre-de-solutions-2', 2, 'Δ = 0 : une seule solution.', 1, 5, {'a': 2, 'r': 3, 'b': -12, 'c': 18})
combien('O19d-nombre-de-solutions-3', 3, 'Δ < 0 : aucune solution.', 0, 4, {'a': 2, 'b': 3, 'c': 4})

# --- Objectif 20 ------------------------------------------------------------------------------
E20 = '${{eval:a*x^2+b*x+c}}=0$\n\n$S=?$'
M_UNE = 'Le discriminant est strictement positif : il y a deux solutions.'
M_R = "Un trinôme dont le discriminant est négatif ne s'annule jamais."
M_2A = "Il manque la division par le double du coefficient de $x^2$."
M_ZERO = 'Attention au signe de la solution non nulle.'


def resoudre(nom, titre, description, index, enonce, ajouts, specs, level=1, delay=90, conditions=()):
    v, s = reprendre(RESOUDRE, index, enonce=enonce, erreurs={0: ajouts} if ajouts else None, conditions=conditions)
    ecrire(nom, titre, description, '1SPE-386', [v],
           s + [spec(d, 0, r, 'incorrect', valeurs, m) for d, r, valeurs, m in specs],
           consigne='Résous.', level=level, delay=delay)


resoudre('O20a-resoudre-unitaire', 'Résoudre avec le discriminant, coefficient 1', 'a = 1, deux solutions entières.', 0, E20,
         [err('\\{ {{s}} \\}', 'Une solution oubliée', M_UNE)],
         [('une solution oubliée', '\\{3\\}', {'r': -2, 's': 3, 'a': 1, 'b': -1, 'c': -6}, M_UNE)],
         conditions=['r != -s', 'r != 0', 's != 0'])
resoudre('O20b-resoudre-x-en-facteur', 'Résoudre ax² = bx', 'Factoriser par x sans perdre la solution 0.', 6,
         '${{eval:a*x^2}}={{eval:b*x}}$\n\n$S=?$', [err('\\{ 0 ; {{eval:-b/a}} \\}', 'Signe', M_ZERO)],
         [('signe', '\\{0;-\\frac{3}{2}\\}', {'a': 2, 'b': 3}, M_ZERO)], delay=60, conditions=['a != -b'])
resoudre('O20c-resoudre-cas-1', 'Résoudre une équation : cas 1', 'a ≠ 1, deux solutions, dont une peut être une fraction.', 1, E20,
         [err('\\{ {{r}} \\}', 'Une solution oubliée', M_UNE)],
         [('une solution oubliée', '\\{1\\}', {'a': 2, 'r': 1, 'q': 3, 'b': -5, 'c': 3}, M_UNE)],
         level=2, delay=120, conditions=['q != -a*r'])
resoudre('O20d-resoudre-valeurs-exactes', 'Résoudre une équation, valeurs exactes', 'a = 1, solutions avec une racine carrée.', 4,
         'Donne les valeurs exactes.\n\n' + E20,
         [err('\\{ {{eval:2*h}}-2\\sqrt{ {{k}} } ; {{eval:2*h}}+2\\sqrt{ {{k}} } \\}', 'Division oubliée', M_2A)],
         [('division oubliée', '\\{2-2\\sqrt{3};2+2\\sqrt{3}\\}', {'a': 1, 'h': 1, 'k': 3, 'b': -2, 'c': -2}, M_2A)],
         level=2, delay=150)
resoudre('O20e-resoudre-cas-2', 'Résoudre une équation : cas 2', 'Δ = 0 : une seule solution.', 2, E20, None, [], delay=90)
resoudre('O20f-resoudre-cas-3', 'Résoudre une équation : cas 3', 'Δ < 0 : aucune solution.', 3, E20,
         [err('\\mathbb{R}', 'Tous les réels', M_R)],
         [('tous les réels', '\\mathbb{R}', {'a': 1, 'h': 1, 'k': 2, 'sg': 1, 'b': -2, 'c': 3}, M_R)])
resoudre('O20g-resoudre-deux-membres', 'Résoudre une équation, termes des deux côtés', 'Tout passer dans un membre, puis résoudre.', 5,
         '${{eval:p*x^2+m*x+n}}={{eval:q*x^2+u*x+w}}$\n\n$S=?$',
         [err('\\{ {{s}} \\}', 'Une solution oubliée', M_UNE)],
         [('une solution oubliée', '\\{4\\}',
           {'q': 1, 'p': 2, 'u': 3, 'w': -2, 'r': -1, 's': 4, 'm': 0, 'n': -6}, M_UNE)],
         level=2, delay=150, conditions=['r != -s'])

# --- Objectif 21 : me tester ------------------------------------------------------------------
METHODES = ['isoler $x^2$', 'mettre $x$ en facteur', 'utiliser directement la règle du produit nul',
            'calculer le discriminant']
M21 = ["On ne peut isoler $x^2$ que s'il n'y a pas de terme en $x$.",
       "On ne peut mettre $x$ en facteur que s'il n'y a pas de terme constant.",
       "La règle du produit nul demande un produit égal à zéro.",
       'Le discriminant marcherait, mais il y a plus rapide.']


def methode(nom, cas, description, bon, equation, variables, valeurs, etapes, indice, conditions=None):
    ordre = [bon] + [i for i in range(4) if i != bon]
    ecrire(nom, 'Choisir la méthode la plus rapide : cas %d' % cas, description, '1SPE-386',
           [variation('La méthode la plus rapide pour résoudre $%s$ est de :\n\n```choix\n%s```'
                      % (equation, ''.join('- %s\n' % METHODES[i] for i in ordre)), variables,
                      [case('0', [err(str(k), 'Méthode : ' + METHODES[i].replace('$', ''), M21[i])
                                  for k, i in enumerate(ordre) if k])], etapes, indice, conditions)],
           [spec('bonne méthode', 0, '0', 'correct', valeurs)]
           + [spec('autre méthode', 0, str(k), 'incorrect', valeurs, M21[i]) for k, i in enumerate(ordre) if k], delay=40)


methode('O21a-methode-1', 1, 'Sans terme en x : isoler x².', 0, '{{a}}x^2-{{eval:a*k^2}}=0',
        [var('a', '2..5'), var('k', '2..5')], {'a': 3, 'k': 2},
        ['Pas de terme en $x$ : ${{a}}x^2={{eval:a*k^2}}\\iff x^2={{eval:k^2}}\\iff x={{k}}$ ou $x=-{{k}}$.'],
        "Regarde quel terme manque.")
methode('O21b-methode-2', 2, 'Sans terme constant : x en facteur.', 1, '{{a}}x^2{{eval:b;+}}x=0',
        [var('a', '2|3|5'), var('b', '7|11|13|-7|-11|-13')], {'a': 2, 'b': 7},
        ['Pas de terme constant : $x({{a}}x{{eval:b;+}})=0\\iff x=0$ ou $x={{eval:-b/a}}$.'], 'Regarde quel terme manque.')
methode('O21c-methode-3', 3, 'Déjà un produit nul.', 2, '({{a}}x{{eval:-b;+}})(x{{eval:c;+}})=0',
        [var('a', '2..5'), var('b', '1..9;±'), var('c', '1..9;±')], {'a': 3, 'b': 4, 'c': 2},
        ["Le membre de gauche est déjà un produit : ${{a}}x{{eval:-b;+}}=0$ ou $x{{eval:c;+}}=0$."],
        'Sous quelle forme est le membre de gauche ?')
methode('O21d-methode-4', 4, 'Aucun raccourci : discriminant.', 3, '{{eval:a*x^2+b*x+c}}=0',
        [X, var('a', '3|5|7'), var('b', '1|3|5|7;±'), var('c', '1|3|5|7;±')], {'a': 3, 'b': -5, 'c': -1},
        ["Aucun terme ne manque, et le membre de gauche n'est pas un produit.",
         '$\\Delta={{b;()}}^2-4\\times{{a}}\\times{{c;()}}={{eval:b^2-4*a*c}}$ donne ensuite le nombre de solutions.'],
        'Les raccourcis marchent-ils ici ?', ['gcd(gcd(a,abs(b)),abs(c)) == 1'])

# --- Objectif 22 ------------------------------------------------------------------------------
ENSEMBLE = "L'ensemble des réels $m$ pour lesquels l'équation $%s=0$ %s est $?$."
EQ = 'x^2{{eval:2*p;+}}x+m'
H22 = 'Exprime le discriminant en fonction de $m$, puis étudie son signe.'
M_DEUX = 'Pour ces valeurs, le discriminant est strictement positif : il y a deux solutions.'
M_SECOND = "Le cas où l'équation est du second degré peut aussi donner une seule solution."


def parametre(nom, titre, description, index, equation, condition, ajouts=None, specs=(), level=2):
    v, s = reprendre(PARAMETRE, index, enonce=ENSEMBLE % (equation, condition), erreurs={0: ajouts} if ajouts else None)
    ecrire(nom, titre, description, '1SPE-248', [v], s + list(specs), level=level, delay=120)


parametre('O22a-parametre-devant-x', 'Paramètre devant x : deux solutions', 'x² + mx + k² = 0.', 2,
          'x^2+mx+{{eval:k^2}}', 'a deux solutions réelles distinctes', level=3)
parametre('O22b-parametre-devant-x2', 'Paramètre devant x² : une seule solution', 'mx² + 2px + 1 = 0, cas m = 0 compris.', 3,
          'mx^2+{{eval:2*p}}x+1', 'a exactement une solution réelle', [err('\\{ 0 \\}', 'Cas du second degré oublié', M_SECOND)],
          [spec('second degré oublié', 0, '\\{0\\}', 'incorrect', {'p': 2}, M_SECOND)], level=3)
parametre('O22c-parametre-deux-solutions', 'Paramètre : deux solutions', 'x² + 2px + m = 0, Δ > 0.', 0, EQ,
          'a deux solutions réelles distinctes')
parametre('O22d-parametre-une-solution', 'Paramètre : une seule solution', 'x² + 2px + m = 0, Δ = 0.', 1, EQ,
          'a exactement une solution réelle', [err(']-\\infty;{{eval:p^2}}[', 'Deux solutions', M_DEUX)],
          [spec('deux solutions', 0, ']-\\infty;4[', 'incorrect', {'p': 2}, M_DEUX)])
M22 = [M_DEUX, "Pour la borne, le discriminant est nul : il y a une solution, la borne est exclue.",
       'Pense à diviser aussi par $4$.']
ecrire('O22e-parametre-aucune-solution', 'Paramètre : aucune solution', 'x² + 2px + m = 0, Δ < 0.', '1SPE-248',
       [variation(ENSEMBLE % (EQ, "n'a aucune solution réelle"), [var('p', '1..4;±')],
                  [dict(case(']{{eval:p^2}};+\\infty[',
                             [err(']-\\infty;{{eval:p^2}}[', "Sens de l'inégalité", M22[0]),
                              err('[{{eval:p^2}};+\\infty[', 'Borne incluse', M22[1]),
                              err(']{{eval:4*p^2}};+\\infty[', 'Division par 4 oubliée', M22[2])]), answerKind='intervalles')],
                  ['$a=1$, $b={{eval:2*p}}$, $c=m$ : $\\Delta={{eval:2*p;()}}^2-4\\times1\\times m={{eval:4*p^2}}-4m$.',
                   'Aucune solution $\\iff\\Delta<0\\iff{{eval:4*p^2}}-4m<0\\iff m>{{eval:p^2}}$.',
                   "L'ensemble cherché est $\\textcolor{{{color:primary.0}}}{\\left]{{eval:p^2}}\\,;+\\infty\\right[}$."], H22)],
       [spec('p = 3', 0, ']9;+\\infty[', 'correct', {'p': 3}), spec('sens', 0, ']-\\infty;9[', 'incorrect', {'p': 3}, M22[0]),
        spec('borne incluse', 0, '[9;+\\infty[', 'incorrect', {'p': 3}, M22[1]),
        spec('division oubliée', 0, ']36;+\\infty[', 'incorrect', {'p': 3}, M22[2])], level=2, delay=120)
