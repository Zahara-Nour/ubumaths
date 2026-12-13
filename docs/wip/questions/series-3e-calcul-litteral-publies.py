"""Ajoute les erreurs prévues (et leurs specs) aux 10 modèles publiés repris dans les séries du
chantier series-3e-calcul-litteral, exportés de la prod dans
scripts/questions/3-series-calcul-litteral-publies/ (`export-question-templates.ts`).

Phase 0 validée par David le 2026-12-13 : docs/archive/wip/series-3e-calcul-litteral-progress.md,
section « Lot des modèles : phase 0 », groupe G. Seules les cases d'écriture que
`question:specs` signale sans erreur prévue en reçoivent. Le juge compare la valeur : une écriture
de même valeur (termes croisés laissés, non réduit) n'est pas une erreur prévue.

Écarts à la phase 0 (même valeur que la bonne réponse, donc impossibles) :
- 1703620c « terme en x non réduit » et « signe » (tous les nombres sont positifs) → produit
  croisé oublié et « k × k = 2k » ;
- 32cf5766, a6a6c491 « termes croisés laissés » → pris pour (a − b)².

Idempotent : relancé, il réécrit les mêmes erreurs et remplace ses propres specs (description
préfixée « Erreur prévue : »).

Usage : python3 docs/wip/questions/series-3e-calcul-litteral-publies.py scripts/questions/3-series-calcul-litteral-publies
"""
import json
import os
import sys

DOSSIER = sys.argv[1]
PREFIXE = 'Erreur prévue : '

# Messages réécrits à la résolution : la spec les nomme sous leur forme réécrite.
REECRITURES = [
    ('$(a+b)(a-b)=a^2-b^2$', '$\\left( a + b \\right) \\left( a - b \\right) = a^2 - b^2$'),
    ('$(a-b)^2=a^2-2ab+b^2$', '$\\left( a - b \\right)^2 = a^2 - 2 a b + b^2$'),
    ('$(a+b)^2=a^2+2ab+b^2$', '$\\left( a + b \\right)^2 = a^2 + 2 a b + b^2$'),
    ('$a^2-b^2=(a+b)(a-b)$', '$a^2 - b^2 = \\left( a + b \\right) \\left( a - b \\right)$'),
    ('$(ax)^2=a^2x^2$', '$\\left( a x \\right)^2 = a^2 x^2$'),
    ('$(x+a)^2=(x+a)(x+a)$',
     '$\\left( x + a \\right)^2 = \\left( x + a \\right) \\left( x + a \\right)$'),
    ('$(x+a)(x+a)$', '$\\left( x + a \\right) \\left( x + a \\right)$'),
    ('$(x+a)$', '$\\left( x + a \\right)$'),
    ('$(a-b)(a+b)$', '$\\left( a - b \\right) \\left( a + b \\right)$'),
    ('$(a+b)(a-b)$', '$\\left( a + b \\right) \\left( a - b \\right)$'),
    ('$2ab$', '$2 a b$'), ('$-2ab$', '$-2 a b$'),
    ('$a^2-b^2$', '$a^2 - b^2$'), ('$a+b$', '$a + b$'), ('$a-b$', '$a - b$'),
]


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


# id8 → [(variation, case, [erreurs], [specs])]
LOT = {}

# --- c32ebff9 : enlever des parenthèses (v0 : précédées de +, v1 : de −) ----------------------
M_C32_PLUS = ('Devant une parenthèse précédée de « + », on enlève les parenthèses sans changer'
              ' les signes.')
M_C32_UN = ('Devant une parenthèse précédée de « − », on change le signe de TOUS ses termes, pas'
            ' seulement du premier.')
M_C32_AUCUN = ('Devant une parenthèse précédée de « − », il faut changer le signe de chacun de ses'
               ' termes.')
V_C32 = {'k': 'c|c', 'm': 'b|b', 'q': 4, 'r': 9, 's': -5}
LOT['c32ebff9'] = [
    (0, 0, [e('{{eval:qk-rm-s}}', M_C32_PLUS, 'Signes changés devant un +')],
     [s(0, V_C32, '4c-9b+5', M_C32_PLUS, 'signes changés')]),
    (1, 0, [e('{{eval:qk-rm+s}}', M_C32_UN, 'Seul le premier terme a changé de signe'),
            e('{{eval:qk+rm+s}}', M_C32_AUCUN, 'Signes non changés')],
     [s(1, V_C32, '4c-9b-5', M_C32_UN, 'un seul terme changé'),
      s(1, V_C32, '4c+9b-5', M_C32_AUCUN, 'signes non changés')]),
]

# --- 843c3186 : opposé de pr + q ----------------------------------------------------------------
M_843_1 = 'Tu n\'as changé que le signe du premier terme : l\'opposé change le signe de chaque terme.'
M_843_2 = 'Tu n\'as changé que le signe du second terme : l\'opposé change le signe de chaque terme.'
V_843 = {'p': 9, 'q': -7, 'r': 'a|a'}
LOT['843c3186'] = [
    (0, 0, [e('{{eval:-(p)r}}{{eval:q;+}}', M_843_1, 'Seul le premier terme changé'),
            e('{{eval:pr}}{{eval:-(q);+}}', M_843_2, 'Seul le second terme changé')],
     [s(0, V_843, '-9a-7', M_843_1, 'premier terme seul'),
      s(0, V_843, '9a+7', M_843_2, 'second terme seul')]),
]

# --- 1703620c : (p + qk)(r + sk), tous positifs ------------------------------------------------
M_170_2 = ('Il manque les produits croisés : chaque terme de la première parenthèse multiplie'
           ' chaque terme de la seconde, cela fait quatre produits.')
M_170_1 = 'Il manque un des deux produits croisés : il y a quatre produits en tout.'
M_170_KK = ('Un produit de deux facteurs égaux à la lettre donne son carré, pas son double :'
            ' le terme de plus haut degré est au carré.')
V_170 = {'k': 'b|b', 'p': 9, 'q': 2, 'r': 5, 's': 7}
E_170 = [e('{{eval:q*s*k^2+p*r}}', M_170_2, 'Produits croisés oubliés'),
         e('{{eval:q*s*k^2+p*s*k+p*r}}', M_170_1, 'Un produit croisé oublié'),
         e('{{eval:(2*q*s+p*s+q*r)*k+p*r}}', M_170_KK, 'Lettre × lettre pris pour le double')]
LOT['1703620c'] = [
    (vi, 0, E_170,
     [s(vi, V_170, '14b^2+45', M_170_2, 'v{0} produits croisés'.format(vi)),
      s(vi, V_170, '14b^2+63b+45', M_170_1, 'v{0} un produit croisé'.format(vi)),
      s(vi, V_170, '101b+45', M_170_KK, 'v{0} lettre × lettre'.format(vi))])
    for vi in range(4)
]

# --- dcaabf69 : facteur commun -------------------------------------------------------------------
M_DCA_PROD = ('Une fois le facteur commun mis devant, ce qui reste s\'ajoute (ou se soustrait) :'
              ' on ne le multiplie pas.')
M_DCA_REP = ('Tu as écrit deux fois le facteur commun : il ne se met qu\'une fois devant, le reste'
             ' va entre crochets.')
M_DCA_UN = ('Le signe « − » devant le second produit change le signe de TOUS les termes de ce qui'
            ' reste, pas seulement du premier.')
M_DCA_AUCUN = 'Tu as ajouté au lieu de soustraire : regarde le signe entre les deux produits.'
M_DCA_CARRE = ('Le carré s\'écrit $(x+a)(x+a)$ : après la mise en facteur, il reste une seule'
               ' parenthèse $(x+a)$ à ajouter.')
M_DCA_RESTE = ('Tu as oublié ce qui reste du carré : $(x+a)^2=(x+a)(x+a)$, il reste un facteur'
               ' $(x+a)$.')
M_DCA_1 = ('Tu as oublié le « 1 » : le terme seul s\'écrit (facteur commun) × 1, et ce 1 reste'
           ' dans les crochets.')
M_DCA_RECOPIE = ('Tu as recopié le facteur commun dans les crochets : le terme seul est'
                 ' (facteur commun) × 1, il reste 1.')
X1 = '({{eval:x+(a)}})'
LOT['dcaabf69'] = [
    (0, 0, [e(X1 + '({{eval:(b)*x+(c)}})({{eval:(d)*x+(f)}})', M_DCA_PROD, 'Restes multipliés'),
            e(X1 + '^2({{eval:(b+d)*x+(c+f)}})', M_DCA_REP, 'Facteur commun répété')],
     [s(0, {'a': 2, 'b': 3, 'c': -1, 'd': 1, 'f': 4}, '(x+2)(3x-1)(x+4)', M_DCA_PROD,
        'restes multipliés'),
      s(0, {'a': 2, 'b': 3, 'c': -1, 'd': 1, 'f': 4}, '(x+2)^2(4x+3)', M_DCA_REP,
        'facteur répété')]),
    (1, 0, [e(X1 + '({{eval:(b-d)*x+(c+f)}})', M_DCA_UN, 'Seul le premier terme a changé de signe'),
            e(X1 + '({{eval:(b+d)*x+(c+f)}})', M_DCA_AUCUN, 'Somme au lieu de différence'),
            e(X1 + '^2({{eval:(b-d)*x+(c-f)}})', M_DCA_REP, 'Facteur commun répété')],
     [s(1, {'a': 2, 'b': 5, 'c': 1, 'd': 2, 'f': -3}, '(x+2)(3x-2)', M_DCA_UN, 'un seul signe'),
      s(1, {'a': 2, 'b': 5, 'c': 1, 'd': 2, 'f': -3}, '(x+2)(7x-2)', M_DCA_AUCUN, 'somme'),
      s(1, {'a': 2, 'b': 5, 'c': 1, 'd': 2, 'f': -3}, '(x+2)^2(3x+4)', M_DCA_REP,
        'facteur répété')]),
    (2, 0, [e('({{eval:(a)*x+(b)}})({{eval:(c)*x+(d)}})({{eval:(f)*x+(g)}})', M_DCA_PROD,
              'Restes multipliés'),
            e('({{eval:(a)*x+(b)}})^2({{eval:(c+f)*x+(d+g)}})', M_DCA_REP,
              'Facteur commun répété')],
     [s(2, {'a': 2, 'b': 1, 'c': 1, 'd': 3, 'f': 2, 'g': -5}, '(2x+1)(x+3)(2x-5)', M_DCA_PROD,
        'restes multipliés'),
      s(2, {'a': 2, 'b': 1, 'c': 1, 'd': 3, 'f': 2, 'g': -5}, '(2x+1)^2(3x-2)', M_DCA_REP,
        'facteur répété')]),
    (3, 0, [e(X1 + '^2({{eval:(b)*x+(c)}})', M_DCA_CARRE, 'Carré gardé en facteur'),
            e(X1 + '({{eval:(b)*x+(c)}})', M_DCA_RESTE, 'Reste du carré oublié')],
     [s(3, {'a': 3, 'b': 2, 'c': -1}, '(x+3)^2(2x-1)', M_DCA_CARRE, 'carré gardé'),
      s(3, {'a': 3, 'b': 2, 'c': -1}, '(x+3)(2x-1)', M_DCA_RESTE, 'reste oublié')]),
    (4, 0, [e(X1 + '({{eval:(b)*x+(c)}})', M_DCA_1, '1 oublié'),
            e(X1 + '({{eval:(b+1)*x+(a+c)}})', M_DCA_RECOPIE, 'Facteur recopié dans les crochets'),
            e(X1 + '^2({{eval:(b)*x+(c)}})', M_DCA_PROD, 'Produit au lieu de somme')],
     [s(4, {'a': 3, 'b': 2, 'c': 4}, '(x+3)(2x+4)', M_DCA_1, '1 oublié'),
      s(4, {'a': 3, 'b': 2, 'c': 4}, '(x+3)(3x+7)', M_DCA_RECOPIE, 'facteur recopié'),
      s(4, {'a': 3, 'b': 2, 'c': 4}, '(x+3)^2(2x+4)', M_DCA_PROD, 'produit')]),
]

# --- 18e2afca : (x ± n)², (ax ± b)² ------------------------------------------------------------
M_18_DP = ('Tu as oublié le double produit : le carré d\'une somme ou d\'une différence n\'est pas'
           ' la somme ou la différence des carrés.')
M_18_2 = 'Dans le double produit $2ab$, n\'oublie pas le facteur $2$.'
M_18_CAR = 'Le dernier terme est le carré du nombre, pas son double.'
M_18_SIGNE = ('Dans $(a-b)^2=a^2-2ab+b^2$, le carré $b^2$ s\'ajoute : seul le double produit est'
              ' précédé d\'un « − ».')
M_18_AX = 'Le carré porte aussi sur le coefficient : $(ax)^2=a^2x^2$.'
M_18_DIFF = 'Le produit $(a+b)(a-b)=a^2-b^2$ : le carré de $b$ se soustrait.'
M_18_PRIS = ('$(a-b)(a+b)$ n\'est pas un carré : $(a+b)(a-b)=a^2-b^2$, il n\'y a pas de double'
             ' produit.')
LOT['18e2afca'] = [
    (0, 0, [e('x^2+{{eval:n^2}}', M_18_DP, 'Double produit oublié'),
            e('x^2+{{n}}x+{{eval:n^2}}', M_18_2, 'Facteur 2 oublié'),
            e('x^2+{{eval:2*n}}x+{{eval:2*n}}', M_18_CAR, 'Double au lieu du carré')],
     [s(0, {'n': 3}, 'x^2+9', M_18_DP, 'double produit'),
      s(0, {'n': 3}, 'x^2+3x+9', M_18_2, 'facteur 2'),
      s(0, {'n': 3}, 'x^2+6x+6', M_18_CAR, 'double au lieu du carré')]),
    (1, 0, [e('x^2-{{eval:n^2}}', M_18_DP, 'Double produit oublié'),
            e('x^2-{{eval:2*n}}x-{{eval:n^2}}', M_18_SIGNE, 'Signe du dernier terme'),
            e('x^2-{{n}}x+{{eval:n^2}}', M_18_2, 'Facteur 2 oublié')],
     [s(1, {'n': 5}, 'x^2-25', M_18_DP, 'double produit'),
      s(1, {'n': 5}, 'x^2-10x-25', M_18_SIGNE, 'signe'),
      s(1, {'n': 5}, 'x^2-5x+25', M_18_2, 'facteur 2')]),
    (2, 0, [e('{{eval:a^2}}x^2+{{eval:b^2}}', M_18_DP, 'Double produit oublié'),
            e('{{a}}x^2+{{eval:2*a*b}}x+{{eval:b^2}}', M_18_AX, 'Coefficient non élevé au carré'),
            e('{{eval:a^2}}x^2+{{eval:a*b}}x+{{eval:b^2}}', M_18_2, 'Facteur 2 oublié')],
     [s(2, {'a': 3, 'b': 2}, '9x^2+4', M_18_DP, 'double produit'),
      s(2, {'a': 3, 'b': 2}, '3x^2+12x+4', M_18_AX, 'coefficient'),
      s(2, {'a': 3, 'b': 2}, '9x^2+6x+4', M_18_2, 'facteur 2')]),
    (3, 0, [e('{{eval:a^2}}x^2-{{eval:b^2}}', M_18_DP, 'Double produit oublié'),
            e('{{a}}x^2-{{eval:2*a*b}}x+{{eval:b^2}}', M_18_AX, 'Coefficient non élevé au carré'),
            e('{{eval:a^2}}x^2-{{eval:2*a*b}}x-{{eval:b^2}}', M_18_SIGNE,
              'Signe du dernier terme')],
     [s(3, {'a': 2, 'b': 5}, '4x^2-25', M_18_DP, 'double produit'),
      s(3, {'a': 2, 'b': 5}, '2x^2-20x+25', M_18_AX, 'coefficient'),
      s(3, {'a': 2, 'b': 5}, '4x^2-20x-25', M_18_SIGNE, 'signe')]),
    (4, 0, [e('{{eval:a^2}}x^2+{{eval:b^2}}', '{{if:t==2|' + M_18_DIFF + '|' + M_18_DP + '}}',
              'Double produit oublié, ou carré ajouté'),
            e('{{if:t==0|{{a}}x^2+{{eval:2*a*b}}x+{{eval:b^2}}|{{if:t==1|{{a}}x^2-{{eval:2*a*b}}x'
              '+{{eval:b^2}}|{{a}}x^2-{{eval:b^2}}}}}}', M_18_AX, 'Coefficient non élevé au carré'),
            e('{{if:t==0|{{eval:a^2}}x^2+{{eval:a*b}}x+{{eval:b^2}}|{{if:t==1|{{eval:a^2}}x^2'
              '-{{eval:2*a*b}}x-{{eval:b^2}}|{{eval:a^2}}x^2-{{eval:2*a*b}}x+{{eval:b^2}}}}}}',
              '{{if:t==0|' + M_18_2 + '|{{if:t==1|' + M_18_SIGNE + '|' + M_18_PRIS + '}}}}',
              'Facteur 2, signe, ou pris pour un carré')],
     [s(4, {'t': 0, 'a': 3, 'b': 2}, '9x^2+4', M_18_DP, 't0 double produit'),
      s(4, {'t': 2, 'a': 3, 'b': 2}, '9x^2+4', M_18_DIFF, 't2 carré ajouté'),
      s(4, {'t': 1, 'a': 3, 'b': 2}, '3x^2-12x+4', M_18_AX, 't1 coefficient'),
      s(4, {'t': 0, 'a': 3, 'b': 2}, '9x^2+6x+4', M_18_2, 't0 facteur 2'),
      s(4, {'t': 1, 'a': 3, 'b': 2}, '9x^2-12x-4', M_18_SIGNE, 't1 signe'),
      s(4, {'t': 2, 'a': 3, 'b': 2}, '9x^2-12x+4', M_18_PRIS, 't2 pris pour un carré')]),
]

# --- 32cf5766 : (a + bc)(a − bc), nombres ---------------------------------------------------------
M_DIFF_PLUS = 'Le produit $(a+b)(a-b)=a^2-b^2$ : le carré de $b$ se soustrait.'
M_DIFF_ORDRE = ('Tu as inversé l\'ordre : dans $(a+b)(a-b)=a^2-b^2$, on soustrait le carré du terme'
                ' qui change de signe.')
M_DIFF_CARRE = ('$(a+b)(a-b)$ n\'est pas un carré : il n\'y a pas de double produit, il reste'
                ' $a^2-b^2$.')
V_32 = {'a': 7, 'b': 9, 'c': 'z|z'}
LOT['32cf5766'] = [
    (vi, 0, [e(('{{eval:a^2}}+{{eval:(bc)^2}}' if vi < 2 else '{{eval:(bc)^2}}+{{eval:a^2}}'),
               M_DIFF_PLUS, 'Carré ajouté'),
             e(('{{eval:(bc)^2}}-{{eval:a^2}}' if vi < 2 else '{{eval:a^2}}-{{eval:(bc)^2}}'),
               M_DIFF_ORDRE, 'Ordre inversé'),
             e(('{{eval:a^2}}-{{eval:2*a*b*c}}+{{eval:(bc)^2}}' if vi < 2
                else '{{eval:(bc)^2}}-{{eval:2*a*b*c}}+{{eval:a^2}}'),
               M_DIFF_CARRE, 'Pris pour le carré d\'une différence')],
     [s(vi, V_32, '49+81z^2', M_DIFF_PLUS, 'v{0} carré ajouté'.format(vi)),
      s(vi, V_32, '81z^2-49' if vi < 2 else '49-81z^2', M_DIFF_ORDRE,
        'v{0} ordre inversé'.format(vi)),
      s(vi, V_32, '49-126z+81z^2', M_DIFF_CARRE, 'v{0} pris pour un carré'.format(vi))])
    for vi in range(4)
]

# --- a6a6c491 : (a + b)(a − b), b lettre ------------------------------------------------------------
V_A6 = {'a': 7, 'b': 'z|z'}
LOT['a6a6c491'] = [
    (vi, 0, [e(('{{eval:a^2}}+{{b}}^2' if vi < 2 else '{{b}}^2+{{eval:a^2}}'), M_DIFF_PLUS,
               'Carré ajouté'),
             e(('{{b}}^2-{{eval:a^2}}' if vi < 2 else '{{eval:a^2}}-{{b}}^2'), M_DIFF_ORDRE,
               'Ordre inversé'),
             e(('{{eval:a^2}}-{{eval:2*a}}{{b}}+{{b}}^2' if vi < 2
                else '{{b}}^2-{{eval:2*a}}{{b}}+{{eval:a^2}}'),
               M_DIFF_CARRE, 'Pris pour le carré d\'une différence')],
     [s(vi, V_A6, '49+z^2', M_DIFF_PLUS, 'v{0} carré ajouté'.format(vi)),
      s(vi, V_A6, 'z^2-49' if vi < 2 else '49-z^2', M_DIFF_ORDRE,
        'v{0} ordre inversé'.format(vi)),
      s(vi, V_A6, '49-14z+z^2', M_DIFF_CARRE, 'v{0} pris pour un carré'.format(vi))])
    for vi in range(4)
]

# --- ff9bb2fb : a² − b², v0 et v1 --------------------------------------------------------------------
M_FF_CARRE = ('Une différence de deux carrés n\'est pas un carré : $a^2-b^2=(a+b)(a-b)$, un facteur'
              ' avec « + », l\'autre avec « − ».')
M_FF_RAC = ('Dans $a^2-b^2=(a+b)(a-b)$, $a$ et $b$ sont les nombres dont les carrés sont dans'
            ' l\'expression : prends la racine du coefficient.')
V_FF = {'a': 7, 'b': 9, 'c': 'z|z'}
LOT['ff9bb2fb'] = [
    (0, 0, [e('({{a}}-{{eval:bc}})^2', M_FF_CARRE, 'Pris pour (a − b)²'),
            e('({{a}}+{{eval:bc}})^2', M_FF_CARRE, 'Deux fois le signe +'),
            e('({{a}}+{{eval:b^2*c}})({{a}}-{{eval:b^2*c}})', M_FF_RAC,
              'Racine du coefficient oubliée')],
     [s(0, V_FF, '(7-9z)^2', M_FF_CARRE, '(a − b)²'),
      s(0, V_FF, '(7+9z)^2', M_FF_CARRE, '(a + b)²'),
      s(0, V_FF, '(7+81z)(7-81z)', M_FF_RAC, 'racine oubliée')]),
    (1, 0, [e('({{eval:bc}}-{{a}})^2', M_FF_CARRE, 'Pris pour (a − b)²'),
            e('({{eval:bc}}+{{a}})^2', M_FF_CARRE, 'Deux fois le signe +'),
            e('({{eval:b^2*c}}+{{a}})({{eval:b^2*c}}-{{a}})', M_FF_RAC,
              'Racine du coefficient oubliée')],
     [s(1, V_FF, '(9z-7)^2', M_FF_CARRE, '(a − b)²'),
      s(1, V_FF, '(9z+7)^2', M_FF_CARRE, '(a + b)²'),
      s(1, V_FF, '(81z+7)(81z-7)', M_FF_RAC, 'racine oubliée')]),
]

# --- bfbd40fc v0, case 2 : programme B = m x + a² -------------------------------------------------
M_BF_ORDRE = ('On multiplie d\'abord par ${{m}}$, puis on ajoute ${{eval:a^2}}$ : seul $x$ est'
              ' multiplié.')
M_BF_PLUS = 'Multiplier par ${{m}}$, ce n\'est pas ajouter ${{m}}$.'
V_BF = {'a': 3, 'm': 6, 't': 0}
LOT['bfbd40fc'] = [
    (0, 1, [e('{{eval:m*(x+a^2)}}', M_BF_ORDRE, 'Ordre des étapes inversé'),
            e('{{eval:x+m+a^2}}', M_BF_PLUS, 'Ajouté au lieu de multiplié')],
     [s(0, V_BF, ['6x+9', '6x+54', '0'],
        'On multiplie d\'abord par $6$, puis on ajoute $9$ : seul $x$ est multiplié.',
        'ordre inversé'),
      s(0, V_BF, ['6x+9', 'x+15', '0'], 'Multiplier par $6$, ce n\'est pas ajouter $6$.',
        'ajouté')]),
]

# --- 962da675 v0 (deux variables) et v1 (prix) ---------------------------------------------------
M_962_A = 'La troisième ligne change $a$ : il vaut alors la somme de $a$ et de $b$.'
M_962_ANC = ('À la quatrième ligne, $a$ a déjà changé : on utilise sa nouvelle valeur, pas celle'
             ' du départ.')
M_962_B = 'La quatrième ligne change $b$ : il ne garde pas sa valeur de départ.'
M_962_EGAL = 'La quatrième ligne range $a-b$ dans $b$, pas la valeur de $a$.'
M_962_FRAIS = 'Tu as oublié d\'ajouter les frais de port, à la dernière ligne.'
M_962_PAR = 'Les frais de port s\'ajoutent une seule fois, au total : ils ne sont pas multipliés.'
M_962_ADD = 'Le total est le prix multiplié par la quantité : on ne les ajoute pas.'
LOT['962da675'] = [
    (0, 0, [e('{{n}}', M_962_A, 'a inchangé')],
     [s(0, {'m': 3, 'n': 5}, ['5', '5'], M_962_A, 'a inchangé')]),
    (0, 1, [e('{{eval:n-m}}', M_962_ANC, 'Ancienne valeur de a'),
            e('{{m}}', M_962_B, 'b inchangé'),
            e('{{eval:n+m}}', M_962_EGAL, 'b = a')],
     [s(0, {'m': 3, 'n': 5}, ['8', '2'], M_962_ANC, 'ancienne valeur de a'),
      s(0, {'m': 3, 'n': 5}, ['8', '3'], M_962_B, 'b inchangé'),
      s(0, {'m': 3, 'n': 5}, ['8', '8'], M_962_EGAL, 'b = a')]),
    (1, 0, [e('{{eval:p*q}}', M_962_FRAIS, 'Frais oubliés'),
            e('{{eval:(p+f)*q}}', M_962_PAR, 'Frais par objet'),
            e('{{eval:p+q+f}}', M_962_ADD, 'Prix et quantité ajoutés')],
     [s(1, {'p': 12, 'q': 3, 'f': 5}, '36', M_962_FRAIS, 'frais oubliés'),
      s(1, {'p': 12, 'q': 3, 'f': 5}, '51', M_962_PAR, 'frais par objet'),
      s(1, {'p': 12, 'q': 3, 'f': 5}, '20', M_962_ADD, 'ajoutés')]),
]


def appliquer(id8, travaux):
    chemin = os.path.join(DOSSIER, id8 + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    specs = [x for x in m['testSpecs'] if not x['description'].startswith(PREFIXE)]
    for vi, ci, erreurs, nouvelles in travaux:
        m['variations'][vi]['blanks'][ci]['expectedErrors'] = erreurs
        specs += nouvelles
    m['testSpecs'] = specs
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


for id8, travaux in LOT.items():
    appliquer(id8, travaux)
print(len(LOT), 'modèles complétés dans', DOSSIER)
