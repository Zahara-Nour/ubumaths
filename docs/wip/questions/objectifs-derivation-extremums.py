"""Écrit les modèles neufs des objectifs « Extremums, inégalités et problèmes » (24 à 29) de la dérivation, 1re spé.

Paquets validés par David le 2026-12-28 : docs/archive/wip/objectifs-1spe-derivation-progress.md.
Aucune fonction exponentielle : elle vient dans un chapitre suivant (3fa3af6c, variation 2, n'est pas repris).

Usage : python3 docs/wip/questions/objectifs-derivation-extremums.py scripts/questions/1spe-objectifs-derivation-extremums
"""
import sys

from objectifs_derivation_commun import DERIV, V, X, case, choix, err, groupe, inter, var

VAR, POS = DERIV + 'variations et extremums', DERIV + 'position relative de deux courbes'
modele = groupe(sys.argv[1], VAR)
CUBE = '{{eval:2*w*x^3-3*w*(p+q)*x^2+6*w*p*q*x+k}}'


def image(t):
    return 'eval:w*(2*{0}^3-3*(p+q)*{0}^2+6*p*q*{0})+k'.format(t)


# --- Objectif 24 ------------------------------------------------------------------------------
M_AUTRE = "C'est l'autre extremum : regarde le sens de variation de part et d'autre."
M_ABS = "C'est la valeur de $x$ : on demande ici la valeur de l'extremum."
M_VAL = "C'est la valeur de l'extremum : on demande ici la valeur de $x$."
MAXI, MINI = ('{{if:w>0|{{yp}}|{{yq}}}}', '{{if:w>0|{{p}}|{{q}}}}'), ('{{if:w>0|{{yq}}|{{yp}}}}', '{{if:w>0|{{q}}|{{p}}}}')
modele('O24a-extremums-locaux-degre-trois', 'Trouver les extremums locaux : cas 1', 'Degré 3 : un maximum et un minimum locaux.', '1SPE-401',
       [V('La fonction $f$ définie sur $\\mathbb{R}$ par $f(x)=' + CUBE + '$ admet :\n\n- un maximum local égal à $?$, atteint en $x=?$ ;\n- un minimum local égal à $?$, atteint en $x=?$.',
          [X, var('w', '1|-1'), var('p', '-3..2'), var('d', '1..3'), var('q', 'eval:p+d'), var('k', '1..5;±'), var('yp', image('p')), var('yq', image('q'))],
          [case(MAXI[0], [err(MINI[0], 'Minimum', M_AUTRE), err(MAXI[1], 'Valeur de x', M_ABS)]), case(MAXI[1], [err(MINI[1], 'Minimum', M_AUTRE), err(MAXI[0], "Valeur de l'extremum", M_VAL)]),
           case(MINI[0], [err(MAXI[0], 'Maximum', M_AUTRE), err(MINI[1], 'Valeur de x', M_ABS)]), case(MINI[1], [err(MAXI[1], 'Maximum', M_AUTRE), err(MINI[0], "Valeur de l'extremum", M_VAL)])],
          ["$f'(x)={{eval:6*w*x^2-6*w*(p+q)*x+6*w*p*q}}$ s'annule en ${{p}}$ et en ${{q}}$, en changeant de signe.",
           '$f$ est {{if:w>0|croissante, décroissante puis croissante|décroissante, croissante puis décroissante}} : le maximum local est atteint en ${{if:w>0|{{p}}|{{q}}}}$, le minimum local en ${{if:w>0|{{q}}|{{p}}}}$.',
           '$f({{p}})={{yp}}$ et $f({{q}})={{yq}}$.'], "Dérive $f$, puis étudie le signe de $f'(x)$.",
          {'w': 1, 'p': 1, 'd': 1, 'q': 2, 'k': 2, 'yp': 7, 'yq': 6}, ['7', '1', '6', '2'], {0: ['6', '1'], 1: ['2', '7'], 2: ['7', '2'], 3: ['1', '6']},
          ['q <= 3', 'p != 0', 'q != 0', 'p + q != 0', 'yp != p', 'yq != q', 'yp != q', 'yq != p'])], level=3, delay=210)
QUOI = "\n\n$f'({{a}})=?$\n\nEn ${{a}}$, la fonction $f$ :\n\n" + choix('admet un maximum local', 'admet un minimum local', "n'admet pas d'extremum local", melanger=False)
M_CH = "Une dérivée nulle ne suffit pas : regarde si $f'(x)$ change de signe."
M_IMG = "C'est l'image : on demande le nombre dérivé."
M_SENS = "Regarde le signe de $f'(x)$ avant et après."
M_SI = "$f'(x)$ s'annule en changeant de signe : il y a un extremum local."
SANS = [err('0', 'Maximum', M_CH), err('1', 'Minimum', M_CH)]
modele('O24b-derivee-nulle-et-extremum', 'Trouver les extremums locaux : cas 2', 'Dérivée nulle : avec ou sans extremum.', '1SPE-282',
       [V('Soit $f$ la fonction définie sur $\\mathbb{R}$ par $f(x)=(x{{eval:-a;+}})^3{{c;+}}$.' + QUOI, [var('a', '1..4;±'), var('c', '1..5;±')],
          [case('0', [err('{{c}}', 'Image', M_IMG)]), case('2', SANS)],
          ["$f'(x)=3(x{{eval:-a;+}})^2$, donc $f'({{a}})=0$.", "$f'(x)$ est positif des deux côtés de ${{a}}$ : il ne change pas de signe, $f$ n'a pas d'extremum local."],
          "Calcule $f'(x)$ et regarde son signe de chaque côté.", {'a': 2, 'c': 1}, ['0', '2'], {0: ['1'], 1: ['0', '1']}),
        V('Soit $f$ la fonction définie sur $\\mathbb{R}$ par $f(x)={{eval:w*x^3-3*w*a*x^2+3*w*a^2*x+c}}$.' + QUOI,
          [X, var('w', '1|-1'), var('a', '1..3;±'), var('c', '1..5;±'), var('y', 'eval:w*a^3+c')], [case('0', [err('{{y}}', 'Image', M_IMG)]), case('2', SANS)],
          ["$f'(x)={{eval:3*w*x^2-6*w*a*x+3*w*a^2}}={{eval:3*w}}(x{{eval:-a;+}})^2$, donc $f'({{a}})=0$.",
           "$f'(x)$ garde le même signe des deux côtés de ${{a}}$ : $f$ n'a pas d'extremum local."], "Calcule $f'(x)$ et regarde son signe de chaque côté.",
          {'w': 1, 'a': 2, 'c': 1, 'y': 9}, ['0', '2'], {0: ['9'], 1: ['0', '1']}, ['y != 0']),
        V('Soit $f$ la fonction définie sur $\\mathbb{R}$ par $f(x)={{eval:x^3-3*a^2*x+c}}$.' + QUOI,
          [X, var('a', '1..3;±'), var('c', '1..5;±'), var('y', 'eval:c-2*a^3')],
          [case('0', [err('{{y}}', 'Image', M_IMG)]), case('{{if:a>0|1|0}}', [err('{{if:a>0|0|1}}', 'Nature inversée', M_SENS), err('2', "Pas d'extremum", M_SI)])],
          ["$f'(x)={{eval:3*x^2-3*a^2}}=3(x{{eval:-a;+}})(x{{a;+}})$, donc $f'({{a}})=0$.",
           "En ${{a}}$, $f'(x)$ passe {{if:a>0|du négatif au positif : $f$ admet un minimum local|du positif au négatif : $f$ admet un maximum local}}."],
          "Calcule $f'(x)$ et regarde son signe de chaque côté.", {'a': 1, 'c': 4, 'y': 2}, ['0', '1'], {0: ['2'], 1: ['0', '2']}, ['y != 0'])], level=2, delay=90)

# --- Objectif 25 ------------------------------------------------------------------------------
SUR = ('Soit $f$ la fonction définie sur $[{{m}}\\,;{{n}}]$ par $f(x)=' + CUBE + '$.\n\nSur cet intervalle, le maximum de $f$ est $?$ et son minimum est $?$.')
M_LOC = "C'est un extremum local : compare-le aux valeurs de $f$ aux bornes de l'intervalle."
M_BOR = "Compare aussi avec les valeurs de $f$ là où la dérivée s'annule."
M_X = "Tu as donné la valeur de $x$ : on demande la valeur de $f$ en ce point."
H25 = "Compare les valeurs de $f$ aux bornes et là où la dérivée s'annule."
DER = "$f'(x)={{eval:6*w*x^2-6*w*(p+q)*x+6*w*p*q}}$ s'annule en ${{p}}$ et en ${{q}}$%s."
BASE = [X, var('w', '1|-1')]
YS = [var('ym', image('m')), var('yp', image('p')), var('yq', image('q')), var('yn', image('n'))]
QUATRE = '$f({{m}})={{ym}}$, $f({{p}})={{yp}}$, $f({{q}})={{yq}}$ et $f({{n}})={{yn}}$.'
modele('O25a-maximum-minimum-deux-zeros', 'Trouver le maximum et le minimum sur un intervalle : cas 1', "Deux zéros de la dérivée dans l'intervalle.", '1SPE-401',
       [V(SUR, BASE + [var('p', '-3..2'), var('d', '1..3'), var('q', 'eval:p+d'), var('k', '1..5;±'), var('m', 'eval:p-2'), var('n', 'eval:q+2')] + YS,
          [case('{{eval:max(ym,yn)}}', [err('{{eval:max(yp,yq)}}', 'Maximum local', M_LOC), err('{{if:w>0|{{n}}|{{m}}}}', 'Valeur de x', M_X)]),
           case('{{eval:min(ym,yn)}}', [err('{{eval:min(yp,yq)}}', 'Minimum local', M_LOC), err('{{if:w>0|{{m}}|{{n}}}}', 'Valeur de x', M_X)])],
          [DER % '', QUATRE, 'Le maximum est la plus grande de ces quatre valeurs, ${{eval:max(ym,yn)}}$, et le minimum la plus petite, ${{eval:min(ym,yn)}}$.'], H25,
          {'w': 1, 'p': 1, 'd': 1, 'q': 2, 'k': 2, 'm': -1, 'n': 4, 'ym': -21, 'yp': 7, 'yq': 6, 'yn': 34}, ['34', '-21'], {0: ['7', '4'], 1: ['6', '-1']},
          ['p != 0', 'q != 0', 'p + q != 0', 'max(ym,yn) != n', 'max(ym,yn) != m', 'min(ym,yn) != m', 'min(ym,yn) != n']),
        V(SUR, BASE + [var('p', '-3..1'), var('q', 'eval:p+3'), var('k', '1..5;±'), var('m', 'eval:p-1'), var('n', 'eval:q+1')] + YS,
          [case('{{eval:max(yp,yq)}}', [err('{{eval:max(ym,yn)}}', 'Bornes seules', M_BOR), err('{{if:w>0|{{p}}|{{q}}}}', 'Valeur de x', M_X)]),
           case('{{eval:min(yp,yq)}}', [err('{{eval:min(ym,yn)}}', 'Bornes seules', M_BOR), err('{{if:w>0|{{q}}|{{p}}}}', 'Valeur de x', M_X)])],
          [DER % '', QUATRE, 'Le maximum est la plus grande de ces quatre valeurs, ${{eval:max(yp,yq)}}$, et le minimum la plus petite, ${{eval:min(yp,yq)}}$.'], H25,
          {'w': 1, 'p': 1, 'q': 4, 'k': 3, 'm': 0, 'n': 5, 'ym': 3, 'yp': 14, 'yq': -13, 'yn': -2}, ['14', '-13'], {0: ['3', '1'], 1: ['-2', '4']},
          ['p != 0', 'q != 0', 'p + q != 0', 'max(yp,yq) != p', 'max(yp,yq) != q', 'min(yp,yq) != p', 'min(yp,yq) != q'])], level=3, delay=240)
modele('O25b-maximum-minimum-un-zero-hors-intervalle', 'Trouver le maximum et le minimum sur un intervalle : cas 2', "Un zéro de la dérivée hors de l'intervalle.", '1SPE-401',
       [V(SUR, BASE + [var('p', '-3..1'), var('d', '2..3'), var('q', 'eval:p+d'), var('k', '1..5;±'), var('l', '1..2'), var('m', 'eval:p-l'), var('n', 'eval:q-1')] + YS,
          [case('{{if:w>0|{{yp}}|{{eval:max(ym,yn)}}}}', [err('{{if:w>0|{{eval:max(ym,yn)}}|{{yq}}}}', 'Valeurs à comparer', "Compare $f$ aux bornes et là où la dérivée s'annule, dans l'intervalle seulement."),
                                                          err('{{p}}', 'Valeur de x', M_X)]),
           case('{{if:w>0|{{eval:min(ym,yn)}}|{{yp}}}}', [err('{{if:w>0|{{yq}}|{{eval:min(ym,yn)}}}}', 'Valeurs à comparer', "Compare $f$ aux bornes et là où la dérivée s'annule, dans l'intervalle seulement."),
                                                          err('{{p}}', 'Valeur de x', M_X)])],
          [DER % ", mais ${{q}}$ n'est pas dans l'intervalle", '$f({{m}})={{ym}}$, $f({{p}})={{yp}}$ et $f({{n}})={{yn}}$.',
           'Le maximum est ${{if:w>0|{{yp}}|{{eval:max(ym,yn)}}}}$ et le minimum est ${{if:w>0|{{eval:min(ym,yn)}}|{{yp}}}}$.'], H25,
          {'w': 1, 'p': 1, 'd': 2, 'q': 3, 'k': 2, 'l': 1, 'm': 0, 'n': 2, 'ym': 2, 'yp': 10, 'yq': 2, 'yn': 6}, ['10', '2'], {0: ['6', '1'], 1: [None, '1']},
          ['p != 0', 'q != 0', 'p + q != 0', 'ym != yn', 'yp != p', 'max(ym,yn) != p', 'min(ym,yn) != p', 'ym != yq'])], level=3, delay=210)

# --- Objectif 26 ------------------------------------------------------------------------------
LIBRE = {'pattern': 'u'}
M_COTES = "La clôture forme deux côtés de longueur $x$ : retire-les tous les deux."
modele('O26a-exprimer-une-aire', "Exprimer une aire en fonction de x", 'Enclos adossé à un mur.', '1SPE-284',
       [V('Avec ${{m}}~\\unit{m}$ de clôture, on ferme un enclos rectangulaire adossé à un mur : la clôture forme les trois autres côtés. '
          "On note $x$ la longueur, en mètres, de chacun des deux côtés perpendiculaires au mur.\n\nEn fonction de $x$, l'aire de l'enclos, en mètres carrés, est $A(x)=?$.",
          [var('j', '5..20'), var('m', 'eval:4*j')],
          [case('x({{m}}-2x)', [err('x({{m}}-x)', 'Un seul côté retiré', M_COTES), err('x({{eval:m/2}}-x)', 'Mur oublié', "Le côté le long du mur n'a pas besoin de clôture."),
                                err('{{m}}-2x', 'Longueur seule', "C'est la longueur du côté parallèle au mur : on demande l'aire.")], LIBRE)],
          ['Les deux côtés perpendiculaires au mur utilisent $2x$ mètres : il reste ${{m}}-2x$ mètres pour le troisième côté.', "L'aire est $A(x)=x({{m}}-2x)$."],
          'Combien de mètres de clôture reste-t-il pour le côté parallèle au mur ?', {'j': 10, 'm': 40}, ['x(40-2x)'],
          {0: ['x(40-x)', 'x(20-x)', '40-2x']}, None, [('forme développée', ['40x-2x^2'], 'correct')])], level=2, delay=90)
modele('O26b-exprimer-un-volume', 'Exprimer un volume en fonction de x', 'Boîte sans couvercle.', '1SPE-284',
       [V("Dans une plaque carrée de ${{c}}~\\unit{cm}$ de côté, on découpe un carré de côté $x$ (en centimètres) à chaque coin, puis on relève les bords : on obtient une boîte sans couvercle.\n\n"
          'En fonction de $x$, le volume de la boîte, en centimètres cubes, est $V(x)=?$.',
          [var('j', '2..10'), var('c', 'eval:6*j')],
          [case('x({{c}}-2x)^2', [err('x({{c}}-x)^2', 'Un seul carré retiré', "Il y a un carré découpé à chaque bout du côté : retire-les tous les deux."),
                                  err('({{c}}-2x)^2', 'Hauteur oubliée', "C'est l'aire du fond : il reste à multiplier par la hauteur."),
                                  err('x({{c}}-2x)', 'Aire du fond', "Le fond est un carré : son aire est le carré de son côté.")], LIBRE)],
          ['Le fond est un carré de côté ${{c}}-2x$, et la hauteur est $x$.', 'Le volume est $V(x)=x({{c}}-2x)^2$.'], 'Trouve le côté du fond, puis la hauteur.',
          {'j': 5, 'c': 30}, ['x(30-2x)^2'], {0: ['x(30-x)^2', '(30-2x)^2', 'x(30-2x)']}, None, [('forme développée', ['4x^3-120x^2+900x'], 'correct')])], level=2, delay=90)
modele('O26c-exprimer-un-benefice', 'Exprimer un bénéfice en fonction de x', 'Prix de vente et coût donnés.', '1SPE-284',
       [V("Un artisan vend chaque objet ${{r}}~\\unit{€}$. Fabriquer $x$ objets lui coûte $x^2+{{c}}x+{{f}}$ euros.\n\nEn fonction de $x$, son bénéfice pour $x$ objets vendus, en euros, est $B(x)=?$.",
          [X, var('r', '50|60|70|80|90'), var('c', '10|20|30'), var('f', '100|150|200|300')],
          [case('{{eval:-x^2+(r-c)*x-f}}', [err('{{eval:-x^2+(r+c)*x+f}}', 'Parenthèses oubliées', "On retire tout le coût : chaque terme change de signe."),
                                            err('{{eval:x^2+(c-r)*x+f}}', 'Ordre', "Le bénéfice est ce qu'on gagne moins ce qu'on dépense."),
                                            err('{{eval:-x^2-c*x+r-f}}', 'Prix d\'un seul objet', "La recette est le prix d'un objet multiplié par le nombre d'objets.")], LIBRE)],
          ['La vente de $x$ objets rapporte ${{r}}x$ euros.', '$B(x)={{r}}x-(x^2+{{c}}x+{{f}})$, soit $B(x)={{eval:-x^2+(r-c)*x-f}}$.'], "Combien rapporte la vente de $x$ objets ?",
          {'r': 80, 'c': 20, 'f': 200}, ['-x^2+60x-200'], {0: ['-x^2+100x+200', 'x^2-60x+200', '-x^2-20x-120']}, None,
          [('non réduite', ['80x-(x^2+20x+200)'], 'correct')])], level=2, delay=90)

# --- Objectif 27 ------------------------------------------------------------------------------
M_FIX = "Il reste à retirer ${{c}}$."
modele('O27a-optimiser-fonction-donnee', "Résoudre un problème d'optimisation : cas 1", 'Fonction donnée, sans sa dérivée.', '1SPE-284',
       [V("Une entreprise fabrique $x$ centaines d'objets par jour, avec $0\\leqslant x\\leqslant{{eval:3*s}}$. Son bénéfice, en centaines d'euros, est $B(x)={{eval:-x^3+3*s*x^2-c}}$.\n\n"
          "Le bénéfice est maximal pour $x=?$ ; il est alors égal à $?$ centaines d'euros.",
          [X, var('s', '2..5'), var('c', '5|10|15|20')],
          [case('{{eval:2*s}}', [err('{{eval:3*s}}', 'Borne', "Produire le plus possible ne donne pas le bénéfice maximal : étudie le signe de $B'(x)$."),
                                 err('{{s}}', 'Facteur 2 oublié', "Résous $B'(x)=0$ : reprends le coefficient de $x$ dans $B'(x)$.")]),
           case('{{eval:4*s^3-c}}', [err('{{eval:4*s^3}}', 'Constante oubliée', M_FIX), err('{{eval:2*s^3-c}}', 'Image en s', "Calcule l'image de la valeur qui annule la dérivée.")])],
          ["$B'(x)={{eval:-3*x^2+6*s*x}}=3x({{eval:2*s}}-x)$ : positif entre $0$ et ${{eval:2*s}}$, négatif ensuite.",
           'Le bénéfice est maximal pour $x={{eval:2*s}}$, et $B({{eval:2*s}})={{eval:4*s^3-c}}$.'], "Dérive $B$, puis étudie le signe de $B'(x)$.",
          {'s': 3, 'c': 10}, ['6', '98'], {0: ['9', '3'], 1: ['108', '44']})], level=3, delay=240)
modele('O27b-optimiser-situation-complete', "Résoudre un problème d'optimisation : cas 2", 'Fonction à trouver.', '1SPE-284',
       [V("Dans une plaque carrée de ${{c}}~\\unit{cm}$ de côté, on découpe un même carré à chaque coin, puis on relève les bords : on obtient une boîte sans couvercle.\n\n"
          'Le volume de la boîte est maximal quand les carrés découpés ont un côté de $?~\\unit{cm}$. Il est alors égal à $?~\\unit{cm^3}$.',
          [var('j', '1..5'), var('c', 'eval:6*j'), var('y', 'eval:16*j^3')],
          [case('{{j}}', [err('{{eval:3*j}}', 'Autre zéro', "Avec ce côté, il ne reste rien pour le fond : le volume est nul."), err('{{eval:2*j}}', 'Côté du fond', "Reprends l'expression du côté du fond : on retire deux carrés.")]),
           case('{{y}}', [err('{{eval:16*j^2}}', 'Aire du fond', "C'est l'aire du fond : il reste à multiplier par la hauteur."),
                          err('{{eval:25*j^3}}', 'Un seul carré retiré', "On retire un carré à chaque bout : le côté du fond perd deux fois le côté du carré.")])],
          ['Avec des carrés de côté $x$, $V(x)=x({{c}}-2x)^2$, pour $0\\leqslant x\\leqslant{{eval:c/2}}$.',
           "$V'(x)=12x^2-{{eval:8*c}}x+{{eval:c^2}}$ s'annule en ${{j}}$ et en ${{eval:3*j}}$ ; il est positif avant ${{j}}$, négatif ensuite.",
           'Le volume est maximal pour $x={{j}}$, et $V({{j}})={{j}}\\times{{eval:4*j}}^2={{y}}$.'], "Appelle $x$ le côté des carrés découpés et exprime le volume.",
          {'j': 2, 'c': 12, 'y': 128}, ['2', '128'], {0: ['6', '4'], 1: ['64', '200']}, ['j != 1']),
        V("Avec ${{m}}~\\unit{m}$ de clôture, on ferme un enclos rectangulaire adossé à un mur : la clôture forme les trois autres côtés.\n\n"
          "L'aire de l'enclos est maximale quand les deux côtés perpendiculaires au mur mesurent $?~\\unit{m}$. Elle est alors égale à $?~\\unit{m^2}$.",
          [var('j', '5..20'), var('m', 'eval:4*j')],
          [case('{{j}}', [err('{{eval:2*j}}', 'Côté parallèle ou borne', "C'est la longueur du côté parallèle au mur."), err('{{eval:4*j/3}}', 'Carré', "L'enclos le plus grand n'est pas un carré : exprime l'aire et dérive.")]),
           case('{{eval:2*j^2}}', [err('{{eval:j^2}}', 'Carré', "Le côté parallèle au mur n'a pas la même longueur que les deux autres."), err('{{eval:3*j^2}}', 'Un seul côté retiré', "Les deux côtés perpendiculaires utilisent de la clôture.")])],
          ["Si ces côtés mesurent $x$, l'aire est $A(x)=x({{m}}-2x)={{m}}x-2x^2$.", "$A'(x)={{m}}-4x$ s'annule en ${{j}}$ ; il est positif avant, négatif ensuite.",
           "L'aire est maximale pour $x={{j}}$, et $A({{j}})={{j}}\\times{{eval:2*j}}={{eval:2*j^2}}$."], "Appelle $x$ la longueur de ces deux côtés et exprime l'aire.",
          {'j': 10, 'm': 40}, ['10', '200'], {0: ['20', '\\frac{40}{3}'], 1: ['100', '300']})], level=3, delay=300)

# --- Objectif 28 ------------------------------------------------------------------------------
INEG = ('On veut démontrer que, pour tout réel $x%s0$, $%s$.\n\nPour cela, on étudie la différence $g(x)$ entre le membre de gauche et le membre de droite. '
        'Sur $%s$, $g$ atteint son minimum en $x=?$ et ce minimum est égal à $?$.')
M_HORS = "Cette valeur n'est pas dans l'intervalle étudié."
M_CAR = "Tu as trouvé $x^2$ : il reste à trouver $x$."
M_G0 = "C'est $g(0)$ : calcule l'image de la valeur qui annule la dérivée."
M_GAU = "C'est la valeur du membre de gauche : calcule la différence des deux membres."
CONCL = 'Sur cet intervalle, $g(x)\\geqslant{{u}}$, donc $g(x)\\geqslant0$ : l\'inégalité est démontrée.'
modele('O28a-inegalite-degre-trois', "Établir une inégalité : cas 1", 'Différence du degré 3.', '1SPE-285',
       [V(INEG % ('\\geqslant', 'x^3+{{k}}\\geqslant{{eval:3*a^2}}x', '[0\\,;+\\infty['), [var('a', '2..4'), var('u', '0..5'), var('k', 'eval:2*a^3+u')],
          [case('{{a}}', [err('{{eval:-a}}', "Hors de l'intervalle", M_HORS), err('{{eval:a^2}}', 'Racine oubliée', M_CAR)]),
           case('{{u}}', [err('{{k}}', 'Image de 0', M_G0), err('{{eval:a^3+k}}', 'Membre de gauche', M_GAU)])],
          ["$g(x)=x^3-{{eval:3*a^2}}x+{{k}}$ et $g'(x)=3x^2-{{eval:3*a^2}}=3(x-{{a}})(x+{{a}})$.",
           "Sur $[0\\,;+\\infty[$, $g'(x)$ est négatif avant ${{a}}$, positif après : le minimum est $g({{a}})={{u}}$.", CONCL],
          "Écris $g(x)$, dérive, puis étudie le signe de la dérivée.", {'a': 2, 'u': 3, 'k': 19}, ['2', '3'], {0: ['-2', '4'], 1: ['19', '27']})], level=3, delay=210)
modele('O28b-inegalite-inverse', "Établir une inégalité : cas 2", 'Somme avec a²/x.', '1SPE-285',
       [V(INEG % ('>', 'x+\\dfrac{ {{eval:a^2}} }{x}\\geqslant{{k}}', ']0\\,;+\\infty['), [var('a', '2..6'), var('u', '0..3'), var('k', 'eval:2*a-u')],
          [case('{{a}}', [err('{{eval:-a}}', "Hors de l'intervalle", M_HORS), err('{{eval:a^2}}', 'Racine oubliée', M_CAR)]),
           case('{{u}}', [err('{{eval:2*a}}', 'Membre de gauche', M_GAU), err('{{eval:a-k}}', 'Un terme oublié', "Le membre de gauche a deux termes : ajoute-les.")])],
          ["$g(x)=x+\\dfrac{ {{eval:a^2}} }{x}-{{k}}$ et $g'(x)=1-\\dfrac{ {{eval:a^2}} }{x^2}=\\dfrac{(x-{{a}})(x+{{a}})}{x^2}$.",
           "Sur $]0\\,;+\\infty[$, $g'(x)$ est négatif avant ${{a}}$, positif après : le minimum est $g({{a}})={{u}}$.", CONCL],
          "Écris $g(x)$, dérive, puis étudie le signe de la dérivée.", {'a': 3, 'u': 2, 'k': 4}, ['3', '2'], {0: ['-3', '9'], 1: ['6', '-1']})], level=3, delay=210)

# --- Objectif 29 ------------------------------------------------------------------------------
COURBES = 'Soit $f$ et $g$ les fonctions définies sur $\\mathbb{R}$ par $f(x)=%s$ et $g(x)=%s$, de courbes $\\mathcal{C}_f$ et $\\mathcal{C}_g$.\n\n'
OU = "$\\mathcal{C}_f$ est strictement %s de $\\mathcal{C}_g$ sur l'ensemble $?$."
M_CONT = "C'est là où la courbe de $f$ est de l'autre côté : regarde le signe de $f(x)-g(x)$."
M_STR = "Aux points d'intersection, les courbes se touchent : ces valeurs sont exclues."
M_SIR = "Attention au signe des racines de $f(x)-g(x)$."
H29 = 'Étudie le signe de $f(x)-g(x)$.'


def dehors(r, s, a=']', b='['):
    # a, b : crochets du côté des racines
    return ']-\\infty;%s%s\\cup%s%s;+\\infty[' % (r, b, a, s)


R, S = '{{r}}', '{{s}}'
SD = [X, var('a', '2|-1|-2'), var('r', '-4..2'), var('d', '1..5'), var('s', 'eval:r+d'), var('l', '1..4;±'), var('c', '1..5;±')]
FD = COURBES % ('{{eval:(a+1)*x^2+(l-a*(r+s))*x+c+a*r*s}}', '{{eval:x^2+l*x+c}}')
DIF = '$f(x)-g(x)={{eval:a*x^2-a*(r+s)*x+a*r*s}}$ : ce trinôme a pour racines ${{r}}$ et ${{s}}$.'
CD = ['r != 0', 's != 0', 'r + s != 0']
modele('O29a-position-relative-second-degre', 'Étudier la position relative de deux courbes : cas 1', 'Différence du second degré.', '1SPE-286',
       [V(FD + OU % '{{if:a>0|au-dessous|au-dessus}}', SD,
          [inter(case(']{{r}};{{s}}[', [err(dehors(R, S), 'Position contraire', M_CONT), err('[{{r}};{{s}}]', 'Bornes incluses', M_STR), err(']{{eval:-s}};{{eval:-r}}[', 'Signes', M_SIR)]))],
          [DIF, "Il est {{if:a>0|négatif|positif}} entre ses racines : $\\mathcal{C}_f$ est strictement {{if:a>0|au-dessous|au-dessus}} de $\\mathcal{C}_g$ sur $]{{r}}\\,;{{s}}[$."], H29,
          {'a': 2, 'r': 1, 'd': 2, 's': 3, 'l': 1, 'c': 2}, [']1;3['], {0: [']-\\infty;1[\\cup]3;+\\infty[', '[1;3]', ']-3;-1[']}, CD),
        V(FD + OU % '{{if:a>0|au-dessus|au-dessous}}', SD,
          [inter(case(dehors(R, S), [err(']{{r}};{{s}}[', 'Position contraire', M_CONT), err(dehors(R, S, '[', ']'), 'Bornes incluses', M_STR),
                                     err(dehors('{{eval:-s}}', '{{eval:-r}}'), 'Signes', M_SIR)]))],
          [DIF, "Il est {{if:a>0|positif|négatif}} à l'extérieur de ses racines : $\\mathcal{C}_f$ est strictement {{if:a>0|au-dessus|au-dessous}} de $\\mathcal{C}_g$ sur $]-\\infty\\,;{{r}}[\\cup]{{s}}\\,;+\\infty[$."], H29,
          {'a': 2, 'r': 1, 'd': 2, 's': 3, 'l': 1, 'c': 2}, [']-\\infty;1[\\cup]3;+\\infty['],
          {0: [']1;3[', ']-\\infty;1]\\cup[3;+\\infty[', ']-\\infty;-3[\\cup]-1;+\\infty[']}, CD)], noeud=POS, level=2, delay=150)
AUD, AUS = ']{{r}};0[\\cup]{{s}};+\\infty[', ']-\\infty;{{r}}[\\cup]0;{{s}}['
CV = [X, var('r', '-4..-1'), var('s', '1..4'), var('l', '1..4;±')]
FC = COURBES % ('{{eval:x^3+(l+r*s)*x}}', '{{eval:(r+s)*x^2+l*x}}')
FACT = '$f(x)-g(x)={{eval:x^3-(r+s)*x^2+r*s*x}}$, soit $x(x{{eval:-r;+}})(x{{eval:-s;+}})$ : il s\'annule en ${{r}}$, $0$ et ${{s}}$.'
M_ZERO = "$f(x)-g(x)$ a trois facteurs : il s'annule aussi en $0$."
TABL = '```variation\nvariable: x\ndomain: -inf, {{r}}, 0, {{s}}, +inf\n\nsign: f(x)-g(x)\n  -inf,{{r}}: -\n  {{r}}: z\n  {{r}},0: +\n  0: z\n  0,{{s}}: -\n  {{s}}: z\n  {{s}},+inf: +\n```'
CC = ['r + s != 0', 'l + r*s != 0']
modele('O29b-position-relative-degre-trois', 'Étudier la position relative de deux courbes : cas 2', 'Différence du degré 3, x en facteur.', '1SPE-286',
       [V(FC + OU % 'au-dessus', CV,
          [inter(case(AUD, [err(AUS, 'Position contraire', M_CONT), err('[{{r}};0]\\cup[{{s}};+\\infty[', 'Bornes incluses', M_STR), err(dehors(R, S), 'Zéro oublié', M_ZERO)]))],
          [FACT, TABL, '$\\mathcal{C}_f$ est strictement au-dessus de $\\mathcal{C}_g$ sur $]{{r}}\\,;0[\\cup]{{s}}\\,;+\\infty[$.'], 'Étudie le signe de $f(x)-g(x)$ : mets $x$ en facteur.',
          {'r': -1, 's': 2, 'l': 3}, [']-1;0[\\cup]2;+\\infty['], {0: [']-\\infty;-1[\\cup]0;2[', '[-1;0]\\cup[2;+\\infty[', ']-\\infty;-1[\\cup]2;+\\infty[']}, CC),
        V(FC + OU % 'au-dessous', CV,
          [inter(case(AUS, [err(AUD, 'Position contraire', M_CONT), err(']-\\infty;{{r}}]\\cup[0;{{s}}]', 'Bornes incluses', M_STR), err(']{{r}};{{s}}[', 'Zéro oublié', M_ZERO)]))],
          [FACT, TABL, '$\\mathcal{C}_f$ est strictement au-dessous de $\\mathcal{C}_g$ sur $]-\\infty\\,;{{r}}[\\cup]0\\,;{{s}}[$.'], 'Étudie le signe de $f(x)-g(x)$ : mets $x$ en facteur.',
          {'r': -1, 's': 2, 'l': 3}, [']-\\infty;-1[\\cup]0;2['], {0: [']-1;0[\\cup]2;+\\infty[', ']-\\infty;-1]\\cup[0;2]', ']-1;2[']}, CC)], noeud=POS, level=3, delay=210)
