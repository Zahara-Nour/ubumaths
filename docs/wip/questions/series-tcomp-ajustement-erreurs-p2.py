"""Ajoute les erreurs prévues à 9 modèles publiés repris dans les séries du chapitre « ajustement » (Tle compl.), partie 2.

Chantier series-tcomp-ajustement. Pistes d'erreurs validées par David (phase 0 du lot). Source : l'instantané de prod
`scripts/questions/tcomp-series-ajustement-publies/` ; sortie : `scripts/questions/tcomp-series-ajustement-erreurs/`
(dossier partagé avec la partie 1, qui traite d'autres modèles : ce script n'écrit que ses 9 ids).

Seuls changent : `expectedErrors` des cases signalées par `question:specs` (« aucune erreur prévue ») sur les
variations retenues, et les `testSpecs` (une spec `incorrect` par erreur, avec son message, ajoutée à la fin).

Messages sans formule LaTeX, pour qu'ils ne soient pas réécrits à la résolution. Une erreur n'est retenue que si
elle ne peut égaler la bonne réponse sur aucun tirage (vérifié sur toutes les plages, conditions comprises, à la
précision de la case) ; les pistes écartées et les cases à moins de trois erreurs sont dites en commentaire.

Usage : python3 docs/wip/questions/series-tcomp-ajustement-erreurs-p2.py
"""
import copy
import json
import os

SOURCE = 'scripts/questions/tcomp-series-ajustement-publies'
SORTIE = 'scripts/questions/tcomp-series-ajustement-erreurs'


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

# e65efb64
M_SIGNE_B_CALC = 'Le signe de b est celui que donne la calculatrice : garde-le en arrondissant.'
M_EXCES = 'Pour arrondir au centième, regarde le chiffre des millièmes : inférieur à 5, on garde le chiffre des' \
          ' centièmes.'
M_NON_ARRONDI = 'On demande b arrondi au centième : garde deux chiffres après la virgule.'
M_SOMME_X = 'La moyenne est la somme des valeurs divisée par leur nombre : divise par 5.'
M_N_MOINS_UN_X = 'Il y a cinq valeurs de x : divise leur somme par 5, pas par 4.'
M_Y_POUR_X = 'x̄ est la moyenne des valeurs de x, pas de celles de y.'
M_SOMME_Y = 'La moyenne est la somme des valeurs divisée par leur nombre : divise par 5.'
M_N_MOINS_UN_Y = 'Il y a cinq valeurs de y : divise leur somme par 5, pas par 4.'
M_X_POUR_Y = 'ȳ est la moyenne des valeurs de y, pas de celles de x.'

# 4f328c8c
M_B_PLUS = 'La droite passe par G : ȳ = a x̄ + b, donc b = ȳ − a x̄ ; on retranche a x̄, on ne l\'ajoute pas.'
M_B_XY = 'Abscisse et ordonnée de G échangées : b = ȳ − a x̄, avec x̄ l\'abscisse de G.'
M_B_X_OUBLIE = 'Multiplie a par l\'abscisse de G avant de le retrancher : b = ȳ − a x̄.'

# 43f1fd84
M_S1_INVERSE = 'S₁ correspond à la première droite, y = 2x + 1.'
M_S2_INVERSE = 'S₂ correspond à la seconde droite, y = 3x − 1.'
M_CONSTANTE_1 = 'L\'ordonnée sur la première droite est 2x + 1 : n\'oublie pas la constante.'
M_CONSTANTE_2 = 'L\'ordonnée sur la seconde droite est 3x − 1 : n\'oublie pas la constante.'
M_ECART_EN_X = 'L\'écart compare l\'ordonnée du point (sa valeur de y) à l\'ordonnée sur la droite, pas son abscisse.'

# f88cc70d
M_SANS_CARRE = 'Chaque écart est mis au carré avant d\'additionner : les écarts positifs et négatifs ne doivent pas se' \
               ' compenser.'
M_HORIZONTAL = 'L\'écart se mesure verticalement : c\'est la valeur de y moins l\'ordonnée sur la droite, pour le même x.'
M_MOYENNE = 'On demande la somme des carrés des écarts : ne divise pas par le nombre de points.'

# a573d517
M_AB_ECHANGES = 'Dans y = ax + b, a est le coefficient de x et b la constante : ne les échange pas.'
M_B_OUBLIE_Y = 'Après le produit de a par x, il faut ajouter b, l\'ordonnée à l\'origine.'
M_B_FOIS_X = 'Seul a est multiplié par x ; b s\'ajoute ensuite.'
M_XY_ECHANGES = 'On connaît y : résous l\'équation en x, ne remplace pas x par cette valeur.'
M_SIGNE_B_EQ = 'Pour isoler x, on retranche b aux deux membres, puis on divise par a.'
M_B_OUBLIE_X = 'Retranche d\'abord b à la valeur de y, puis divise par a.'
M_RANG_DECALE = 'Le rang 1 correspond à 2016 : le rang d\'une année est cette année moins 2015.'
M_ANNEE = 'x est le rang de l\'année, pas l\'année elle-même : calcule le rang d\'abord.'

# 17f35a67
M_LN_DIXIEME = 'Arrondis au centième, pas au dixième : garde deux chiffres après la virgule.'
M_LN_UNITE = 'Arrondis au centième, pas à l\'unité : garde deux chiffres après la virgule.'
M_Z_POUR_Y = 'Tu as donné z : comme z = ln y, il reste à calculer y, e puissance z.'
M_SANS_EB = 'e puissance (ax + b) vaut e puissance ax fois e puissance b : n\'oublie pas e puissance b.'
M_FACTEUR_B = 'Le coefficient devant l\'exponentielle est e puissance b, pas b.'
M_K_B = 'y = e puissance (ax + b) = e puissance b fois e puissance ax : k vaut e puissance b, pas b.'
M_K_LN_B = 'k vaut e puissance b : on applique exp à b, pas ln.'
M_K_EA = 'k vaut e puissance b ; le coefficient a reste dans l\'exposant, avec x.'
M_SANS_PLUS_UN = 'Au rang trouvé par la partie entière, le seuil n\'est pas encore atteint : il faut l\'entier suivant.'
M_LN_SEUIL = 'Comme z = ln y, compare ax + b au logarithme du seuil, pas au seuil lui-même.'
M_B_SEUIL = 'Retranche b au logarithme du seuil avant de diviser par a.'

# 80850db7
M_TERME_A_TERME = 'L\'inverse d\'une somme n\'est pas la somme des inverses : calcule z, puis son inverse.'
M_AB_Z = 'Dans z = ax + b, a multiplie x et b est la constante : ne les échange pas.'
M_EXP_Z = 'Ici z est l\'inverse de y, pas ln y : y est l\'inverse de z, pas e puissance z.'
M_T_X = 'On a posé t = x² : remplace t par le carré de x, pas par x.'
M_T_2X = 'Le carré de x n\'est pas le double de x.'
M_AB_T = 'Dans y = at + b, a multiplie t et b est la constante : ne les échange pas.'

# 68ee10e5
M_K_Y_X = 'La relation est y = kt avec t = x² : k est le quotient de y par t, pas par x.'
M_K_T_Y = 'k est le quotient de y par t, pas de t par y.'
M_K_DIFFERENCE = 'y = kt est une relation de proportionnalité : k est un quotient, pas une différence.'
M_A_Z1 = 'a est l\'augmentation de z quand x augmente de 1, pas la valeur de z pour x = 1.'
M_A_INVERSE = 'Coefficient directeur : variation de z divisée par variation de x, dans cet ordre.'
M_A_MOYENNES = 'La droite ne passe pas par l\'origine : a n\'est pas le quotient des moyennes ; regarde de combien z' \
               ' augmente quand x augmente de 1.'
M_B_Z1 = 'b est la valeur de z pour x = 0, pas pour x = 1.'
M_B_Y0 = 'On demande b dans z = ax + b : c\'est la valeur de z pour x = 0, pas celle de y.'
M_B_MOYENNE = 'b est l\'ordonnée à l\'origine, la valeur de z pour x = 0, pas la moyenne des z.'

# 007822c5
M_Z_Y = 'On a posé z = 1/y : z est l\'inverse de y, pas y lui-même.'
M_Z_Y_SUR_10 = '1/y, c\'est 1 divisé par y, pas y divisé par 10.'
M_Z_X = 'z est l\'inverse de y, pas l\'inverse de x.'

# ---------------------------------------------------------------------------------------------
# Erreurs : id8 → [(variation, case, [erreurs])], variation et case comptées depuis 0
# ---------------------------------------------------------------------------------------------

XB2 = '(x0+2*h)'
YB2 = '(a0*(x0+2*h)+b0)'
XB3 = '(10*x0+30)'
YB3 = '(A*(x0+3)+b0)'

ERREURS = {
    # v1 case 2 (b) : « arrondi par troncature » écarté, la condition mod(B, 100) < 50 fait de la troncature
    # l'arrondi juste ; remplacé par l'arrondi par excès. v3 et v4 : les cases signalées sont x̄ et ȳ (b a déjà ses
    # erreurs), d'où des erreurs de moyenne au lieu de « b = x̄ − a ȳ » et « b = ȳ + a x̄ ».
    'e65efb64': [
        (0, 1, [E('{{eval:-round(B/100)/100;d}}', M_SIGNE_B_CALC, 'Signe de b'),
                E('{{eval:(floor(B/100)+1)/100;d}}', M_EXCES, 'Arrondi par excès'),
                E('{{eval:B/10000;d}}', M_NON_ARRONDI, 'Non arrondi')]),
        (2, 0, [E('{{eval:5*' + XB2 + '}}', M_SOMME_X, 'Somme'),
                E('{{eval:5*' + XB2 + '/4;d}}', M_N_MOINS_UN_X, 'Divisé par 4'),
                E('{{eval:' + YB2 + '}}', M_Y_POUR_X, 'Moyenne des y')]),
        (2, 1, [E('{{eval:5*' + YB2 + '}}', M_SOMME_Y, 'Somme'),
                E('{{eval:5*' + YB2 + '/4;d}}', M_N_MOINS_UN_Y, 'Divisé par 4'),
                E('{{eval:' + XB2 + '}}', M_X_POUR_Y, 'Moyenne des x')]),
        (3, 0, [E('{{eval:5*' + XB3 + '}}', M_SOMME_X, 'Somme'),
                E('{{eval:5*' + XB3 + '/4;d}}', M_N_MOINS_UN_X, 'Divisé par 4'),
                E('{{eval:' + YB3 + '}}', M_Y_POUR_X, 'Moyenne des y')]),
        (3, 1, [E('{{eval:5*' + YB3 + '}}', M_SOMME_Y, 'Somme'),
                E('{{eval:5*' + YB3 + '/4;d}}', M_N_MOINS_UN_Y, 'Divisé par 4'),
                E('{{eval:' + XB3 + '}}', M_X_POUR_Y, 'Moyenne des x')]),
    ],
    '4f328c8c': [
        (1, 0, [E('{{eval:gy+A*gx/2}}', M_B_PLUS, 'b = ȳ + a x̄'),
                E('{{eval:gx-A*gy/2}}', M_B_XY, 'b = x̄ − a ȳ'),
                E('{{eval:gy-A/2}}', M_B_X_OUBLIE, 'b = ȳ − a')]),
    ],
    # v2 : « somme des écarts sans carré » et « écart horizontal » écartés, ils égalent la bonne réponse sur
    # certains tirages (écarts 0, 0, 0 : S₁ = 0) ; remplacés par la constante oubliée et l'écart calculé avec x.
    '43f1fd84': [
        (1, 0, [E('{{eval:(1+d1)^2+d2^2+(d3-1)^2}}', M_S1_INVERSE, 'S₁ et S₂ inversés'),
                E('{{eval:(1+d1)^2+(1+d2)^2+(1+d3)^2}}', M_CONSTANTE_1, 'Constante oubliée'),
                E('29', M_ECART_EN_X, 'Écart avec x')]),
        (1, 1, [E('{{eval:d1^2+d2^2+d3^2}}', M_S2_INVERSE, 'S₁ et S₂ inversés'),
                E('{{eval:d1^2+(d2-1)^2+(d3-2)^2}}', M_CONSTANTE_2, 'Constante oubliée'),
                E('35', M_ECART_EN_X, 'Écart avec x')]),
    ],
    'f88cc70d': [
        (0, 0, [E('{{eval:d1+d2+d3}}', M_SANS_CARRE, 'Sans carré'),
                E('{{eval:(d1^2+d2^2+d3^2)/a^2}}', M_HORIZONTAL, 'Écart horizontal'),
                E('{{eval:(d1^2+d2^2+d3^2)/3}}', M_MOYENNE, 'Moyenne des carrés')]),
    ],
    # v1 : « x et y échangés » égale la bonne réponse sur 190 tirages (A = 51, B = 49, x0 = 10) : remplacé par
    # « b multiplié par x ». v2 : « a et b échangés » égale la bonne réponse arrondie sur 4 184 tirages : remplacé
    # par « b oublié ». « Rang décalé » ne sert qu'à v3, la seule à porter un rang.
    'a573d517': [
        (0, 0, [E('{{eval:B*x0/10+A/100}}', M_AB_ECHANGES, 'a et b échangés'),
                E('{{eval:A*x0/100}}', M_B_OUBLIE_Y, 'b oublié'),
                E('{{eval:(A/100+B/10)*x0}}', M_B_FOIS_X, 'b multiplié par x')]),
        (1, 0, [E('{{eval:round(10*(A*y0/100+B/10))/10;a1}}', M_XY_ECHANGES, 'x et y échangés'),
                E('{{eval:round(10*(y0+B/10)/(A/100))/10;a1}}', M_SIGNE_B_EQ, 'Signe de b'),
                E('{{eval:round(10*y0/(A/100))/10;a1}}', M_B_OUBLIE_X, 'b oublié')]),
        (2, 0, [E('{{eval:A*(Y-2016)/100+B/10}}', M_RANG_DECALE, 'Rang décalé'),
                E('{{eval:A*Y/100+B/10}}', M_ANNEE, 'Année au lieu du rang'),
                E('{{eval:B*(Y-2015)/10+A/100}}', M_AB_ECHANGES, 'a et b échangés')]),
    ],
    # v1 : deux erreurs seulement. « ln y arrondi par troncature » égale l'arrondi juste dès que le chiffre des
    # millièmes est inférieur à 5 (251 tirages sur 480, y = 16) ; aucune autre vraie erreur ne reste distincte.
    '17f35a67': [
        (0, 0, [E('{{eval:round(10*ln(y))/10;a1}}', M_LN_DIXIEME, 'Arrondi au dixième'),
                E('{{eval:round(ln(y))}}', M_LN_UNITE, 'Arrondi à l\'unité')]),
        (1, 0, [E('{{eval:round(A*x0/100+B/100)}}', M_Z_POUR_Y, 'z au lieu de y'),
                E('{{eval:round(exp(A*x0/100))}}', M_SANS_EB, 'e puissance b oublié'),
                E('{{eval:round(B/100*exp(A*x0/100))}}', M_FACTEUR_B, 'b devant l\'exponentielle')]),
        (2, 0, [E('{{eval:round(B/10)/10;a1}}', M_K_B, 'k = b'),
                E('{{eval:round(10*ln(B/100))/10;a1}}', M_K_LN_B, 'k = ln b'),
                E('{{eval:round(10*exp(A/100))/10;a1}}', M_K_EA, 'k = e puissance a')]),
        (3, 0, [E('{{eval:floor(s)}}', M_SANS_PLUS_UN, 'Sans + 1'),
                E('{{eval:floor((y0-B/100)/(A/100))+1}}', M_LN_SEUIL, 'ln du seuil oublié'),
                E('{{eval:floor(ln(y0)/(A/100))+1}}', M_B_SEUIL, 'b oublié')]),
    ],
    # v1 : « z au lieu de y » (et « 1/z oublié », la même réponse) égale la bonne réponse quand z = 1
    # (a = 0,04, b = 0,2, x0 = 20) : remplacé par la somme des inverses et la confusion avec z = ln y.
    '80850db7': [
        (0, 0, [E('{{eval:round(100*(1/(a*x0)+1/b))/100;a2}}', M_TERME_A_TERME, 'Inverse terme à terme'),
                E('{{eval:round(100/(a+b*x0))/100;a2}}', M_AB_Z, 'a et b échangés'),
                E('{{eval:round(100*exp(a*x0+b))/100;a2}}', M_EXP_Z, 'e puissance z')]),
        (1, 0, [E('{{eval:a*x0+b;d}}', M_T_X, 'x au lieu de x²'),
                E('{{eval:2*a*x0+b;d}}', M_T_2X, '2x au lieu de x²'),
                E('{{eval:b*x0^2+a;d}}', M_AB_T, 'a et b échangés')]),
    ],
    # v2 : « a et b échangés » écarté, p = q = 0,1 est un tirage possible.
    '68ee10e5': [
        (0, 0, [E('{{eval:2*a;d}}', M_K_Y_X, 'y/x au lieu de y/t'),
                E('{{eval:1/a}}', M_K_T_Y, 't/y'),
                E('{{eval:a-1;d}}', M_K_DIFFERENCE, 'Différence')]),
        (1, 0, [E('{{eval:p+q;d}}', M_A_Z1, 'z pour x = 1'),
                E('{{eval:1/p}}', M_A_INVERSE, 'Pente inversée'),
                E('{{eval:p+q/2;d}}', M_A_MOYENNES, 'Quotient des moyennes')]),
        (1, 1, [E('{{eval:p+q;d}}', M_B_Z1, 'z pour x = 1'),
                E('{{eval:1/q}}', M_B_Y0, 'y au lieu de z'),
                E('{{eval:2*p+q;d}}', M_B_MOYENNE, 'Moyenne des z')]),
    ],
    # v2 : « arrondi trop tôt » écarté, les inverses sont presque tous décimaux à une ou deux décimales
    # (1/2, 1/4, 1/5, 1/10…) : l'arrondi égale la bonne réponse.
    '007822c5': [
        (1, i, [E('{{y' + str(i + 1) + '}}', M_Z_Y, 'y au lieu de 1/y'),
                E('{{eval:y' + str(i + 1) + '/10;d}}', M_Z_Y_SUR_10, 'y/10'),
                E(['1', '{{eval:1/2;d}}', '\\dfrac{1}{3}', '{{eval:1/4;d}}'][i], M_Z_X, '1/x')])
        for i in range(4)
    ],
}

# Specs : id8 → [(variation, variables, réponses, message)]
V_E0 = {'A': 23471, 'B': 150823}                  # 2,35 ; 15,08
V_E2 = {'x0': 2, 'h': 1, 'a0': 3, 'b0': 7, 's': 1}   # 4, 19, 3, 7
V_E3 = {'x0': 1, 'A': 23, 'b0': 10, 's': 1}         # 40, 102, 10
V_43 = {'d1': 1, 'd2': 0, 'd3': -1}                 # S1 = 2, S2 = 8
V_F8 = {'a': 2, 'b': 1, 'd1': 2, 'd2': -1, 'd3': 0}  # S = 5
V_A57 = {'A': 235, 'B': 124}
V_68 = {'p': '0.1', 'q': '0.3'}
V_00 = {'y1': 4, 'y2': 20, 'y3': 50, 'y4': 100}
J_00 = ['0,25', '0,05', '0,02', '0,01']


def avec(reponses, i, valeur):
    r = list(reponses)
    r[i] = valeur
    return r


SPECS = {
    'e65efb64': [
        (0, V_E0, ['2,35', '-15,08'], M_SIGNE_B_CALC), (0, V_E0, ['2,35', '15,09'], M_EXCES),
        (0, V_E0, ['2,35', '15,0823'], M_NON_ARRONDI),
        (2, V_E2, ['20', '19', '3', '7'], M_SOMME_X), (2, V_E2, ['5', '19', '3', '7'], M_N_MOINS_UN_X),
        (2, V_E2, ['19', '19', '3', '7'], M_Y_POUR_X),
        (2, V_E2, ['4', '95', '3', '7'], M_SOMME_Y), (2, V_E2, ['4', '23,75', '3', '7'], M_N_MOINS_UN_Y),
        (2, V_E2, ['4', '4', '3', '7'], M_X_POUR_Y),
        (3, V_E3, ['200', '102', '10'], M_SOMME_X), (3, V_E3, ['50', '102', '10'], M_N_MOINS_UN_X),
        (3, V_E3, ['102', '102', '10'], M_Y_POUR_X),
        (3, V_E3, ['40', '510', '10'], M_SOMME_Y), (3, V_E3, ['40', '127,5', '10'], M_N_MOINS_UN_Y),
        (3, V_E3, ['40', '40', '10'], M_X_POUR_Y),
    ],
    '4f328c8c': [
        (1, {'A': 3, 'gx': 6, 'gy': 40}, ['49'], M_B_PLUS), (1, {'A': 3, 'gx': 6, 'gy': 40}, ['-54'], M_B_XY),
        (1, {'A': 3, 'gx': 6, 'gy': 40}, ['38,5'], M_B_X_OUBLIE),
    ],
    '43f1fd84': [
        (1, V_43, ['8', '8'], M_S1_INVERSE), (1, V_43, ['5', '8'], M_CONSTANTE_1), (1, V_43, ['29', '8'], M_ECART_EN_X),
        (1, V_43, ['2', '2'], M_S2_INVERSE), (1, V_43, ['2', '11'], M_CONSTANTE_2), (1, V_43, ['2', '35'], M_ECART_EN_X),
    ],
    'f88cc70d': [
        (0, V_F8, ['1'], M_SANS_CARRE), (0, V_F8, ['1,25'], M_HORIZONTAL), (0, V_F8, ['\\frac{5}{3}'], M_MOYENNE),
    ],
    'a573d517': [
        (0, dict(V_A57, x0=10), ['126,35'], M_AB_ECHANGES), (0, dict(V_A57, x0=10), ['23,5'], M_B_OUBLIE_Y),
        (0, dict(V_A57, x0=10), ['147,5'], M_B_FOIS_X),
        (1, dict(V_A57, y0=70), ['176,9'], M_XY_ECHANGES), (1, dict(V_A57, y0=70), ['35,1'], M_SIGNE_B_EQ),
        (1, dict(V_A57, y0=70), ['29,8'], M_B_OUBLIE_X),
        (2, dict(V_A57, Y=2026), ['35,9'], M_RANG_DECALE), (2, dict(V_A57, Y=2026), ['4773,5'], M_ANNEE),
        (2, dict(V_A57, Y=2026), ['138,75'], M_AB_ECHANGES),
    ],
    '17f35a67': [
        (0, {'y': 50}, ['3,9'], M_LN_DIXIEME), (0, {'y': 50}, ['4'], M_LN_UNITE),
        (1, {'A': 20, 'B': 140, 'x0': 10}, ['3'], M_Z_POUR_Y), (1, {'A': 20, 'B': 140, 'x0': 10}, ['7'], M_SANS_EB),
        (1, {'A': 20, 'B': 140, 'x0': 10}, ['10'], M_FACTEUR_B),
        (2, {'A': 20, 'B': 150}, ['1,5'], M_K_B), (2, {'A': 20, 'B': 150}, ['0,4'], M_K_LN_B),
        (2, {'A': 20, 'B': 150}, ['1,2'], M_K_EA),
        (3, {'A': 20, 'B': 150, 'y0': 500}, ['23'], M_SANS_PLUS_UN),
        (3, {'A': 20, 'B': 150, 'y0': 500}, ['2493'], M_LN_SEUIL),
        (3, {'A': 20, 'B': 150, 'y0': 500}, ['32'], M_B_SEUIL),
    ],
    '80850db7': [
        (0, {'a': '0.04', 'b': '0.2', 'x0': 12}, ['7,08'], M_TERME_A_TERME),
        (0, {'a': '0.04', 'b': '0.2', 'x0': 12}, ['0,41'], M_AB_Z),
        (0, {'a': '0.04', 'b': '0.2', 'x0': 12}, ['1,97'], M_EXP_Z),
        (1, {'a': '1.5', 'b': 4, 'x0': 10}, ['19'], M_T_X), (1, {'a': '1.5', 'b': 4, 'x0': 10}, ['34'], M_T_2X),
        (1, {'a': '1.5', 'b': 4, 'x0': 10}, ['401,5'], M_AB_T),
    ],
    '68ee10e5': [
        (0, {'a': 3}, ['6'], M_K_Y_X), (0, {'a': 3}, ['\\frac{1}{3}'], M_K_T_Y), (0, {'a': 3}, ['2'], M_K_DIFFERENCE),
        (1, V_68, ['0,4', '0,3'], M_A_Z1), (1, V_68, ['10', '0,3'], M_A_INVERSE), (1, V_68, ['0,25', '0,3'], M_A_MOYENNES),
        (1, V_68, ['0,1', '0,4'], M_B_Z1), (1, V_68, ['0,1', '\\frac{10}{3}'], M_B_Y0), (1, V_68, ['0,1', '0,5'], M_B_MOYENNE),
    ],
    '007822c5': [
        (1, V_00, avec(J_00, i, rep), msg)
        for i, reps in enumerate((('4', '0,4', '1'), ('20', '2', '0,5'), ('50', '5', '\\frac{1}{3}'),
                                  ('100', '10', '0,25')))
        for rep, msg in zip(reps, (M_Z_Y, M_Z_Y_SUR_10, M_Z_X))
    ],
}


def spec_json(vi, variables, answers, message):
    return {'description': 'Erreur prévue : ' + message, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()}, 'answers': answers,
            'expected': {'status': 'incorrect', 'expectedErrorMessage': message}}


os.makedirs(SORTIE, exist_ok=True)
for id8, cases in ERREURS.items():
    with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
        m = json.load(f)
    m = copy.deepcopy(m)
    for vi, ci, erreurs in cases:
        blank = m['variations'][vi]['blanks'][ci]
        assert not blank.get('expectedErrors'), f'{id8} v{vi + 1} case {ci + 1} a déjà des erreurs prévues'
        blank['expectedErrors'] = erreurs
    m['testSpecs'] = m.get('testSpecs', []) + [spec_json(*s) for s in SPECS[id8]]
    with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
print(len(ERREURS), 'modèles écrits dans', SORTIE)
