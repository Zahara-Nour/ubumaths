"""Écrit les 8 modèles neufs du groupe « Fonctions affines : variations, signe, équations » (objectifs 16 à 21).

Usage : python3 docs/wip/questions/objectifs-2de-variations/g4.py scripts/questions/2de-objectifs-variations-affine-signe
"""
import sys

from socle import *  # noqa: F403

modele = groupe2(sys.argv[1], SIGNE)
MI, PI = '-\\infty', '+\\infty'

# --- Objectif 16 : sens de variation ------------------------------------------------------------------------------------
H16 = 'Pour chaque fonction, quel nombre multiplie $x$ une fois l\'expression réduite ? Regarde son signe.'
Q16 = 'Coche les fonctions décroissantes sur $\\mathbb{R}$.'
modele('O16a-sens-affine', 'Donner le sens de variation d\'une fonction affine', 'Cocher les fonctions décroissantes parmi cinq.', '2-348', [
    cocher(Q16, ['$f(x)={{p}}-{{k}}x$', '$g(x)=-\\dfrac{x}{ {{d}} }+{{q}}$', '$h(x)=-({{q}}-x)$', '$u(x)=\\dfrac{x}{ {{d}} }-{{p}}$', '$v(x)=-{{q}}+{{k}}x$'],
           [('Parenthèse', 'Supprime la parenthèse : le signe « moins » change tous les signes.'), ('Division prise pour une baisse', 'Diviser $x$ par un nombre positif ne rend pas la fonction décroissante.'), ('Signe du terme constant', 'Le signe à regarder est celui du nombre qui multiplie $x$, pas celui du terme sans $x$.')],
           [var('p', '2..9'), var('k', '2..7'), var('d', '2..5'), var('q', '2..9')],
           ['Dans $f(x)$, $x$ est multiplié par $-{{k}}$ ; dans $g(x)$, par $-\\dfrac{1}{ {{d}} }$ : ces nombres sont négatifs, $f$ et $g$ sont décroissantes.', 'Pour $h$, $u$ et $v$, le nombre qui multiplie $x$ est positif : $1$, $\\dfrac{1}{ {{d}} }$ et ${{k}}$.'], H16),
    cocher(Q16, ['$f(x)={{k}}(1-x)$', '$g(x)=\\dfrac{ {{p}}-x}{ {{d}} }$', '$h(x)=-{{k}}(1-x)$', '$u(x)=\\dfrac{x-{{p}}}{ {{d}} }$', '$v(x)=-{{p}}+x$'],
           [('Parenthèse', 'Développe : le produit de deux nombres négatifs est positif.'), ('Signe du terme constant', 'Le signe à regarder est celui du nombre qui multiplie $x$, pas celui du terme sans $x$.'), ('Ordre des termes', 'Le terme écrit en premier n\'est pas toujours celui en $x$ : quel nombre multiplie $x$ ?')],
           [var('p', '2..9'), var('k', '2..7'), var('d', '2..5')],
           ['Dans $f(x)$, $x$ est multiplié par $-{{k}}$ ; dans $g(x)$, par $-\\dfrac{1}{ {{d}} }$ : ces nombres sont négatifs, $f$ et $g$ sont décroissantes.', 'Pour $h$, $u$ et $v$, le nombre qui multiplie $x$ est positif : ${{k}}$, $\\dfrac{1}{ {{d}} }$ et $1$.'], H16)],
       [{'p': 5, 'k': 3, 'd': 4, 'q': 2}, {'p': 5, 'k': 3, 'd': 4}], delay=60)

# --- Objectif 17 : signes de m et de p -------------------------------------------------------------------------------------
Q17 = ('La droite $\\mathcal{D}$ représente la fonction affine $f$ définie par $f(x)=mx+p$. Les graduations ne sont pas écrites.\n\n'
       + courbe('-6 ; 6', '-6 ; 6', 'f(x) = ({{m}})*x+({{p}})   bleu   nom=\\mathcal{D}', 'Droite D dans un repère sans graduations.', grille='100 ; 100', axes='x = x ; y = y')
       + '\n\nLe nombre $m$ est :\n\n' + choix(['positif', 'négatif', 'nul'], melanger=False) + '\n\nLe nombre $p$ est :\n\n' + choix(['positif', 'négatif', 'nul'], melanger=False))
H17 = 'Pour $m$, regarde si la droite monte ou descend. Pour $p$, regarde où elle coupe l\'axe vertical.'
SM, SP = '{{if:m>0|0|1}}', '{{if:p>0|0|1}}'
OPP = '{{if:%s>0|1|0}}'
EM = 'Suis la droite de gauche à droite : monte-t-elle ou descend-elle ?'
EP = 'Regarde le point où la droite coupe l\'axe vertical : au-dessus ou au-dessous de l\'origine ?'
VM, VP = var('m', '0.5|1|2|-0.5|-1|-2'), var('p', '2|3|-2|-3')
DM = 'La droite {{if:m>0|monte|descend}} : $m$ est {{if:m>0|positif|négatif}}.'
DP = 'Elle coupe l\'axe vertical {{if:p>0|au-dessus|au-dessous}} de l\'origine : $p$ est {{if:p>0|positif|négatif}}.'
modele('O17a-signes-m-p', 'Donner les signes de m et de p avec la droite', 'Deux choix : positif, négatif ou nul.', '2-352', [
    variation(Q17, [VM, VP], [case(SM, [err(OPP % 'm', 'Signe de m', EM), err('2', 'm nul', '$m$ serait nul si la droite était horizontale.')]), case(SP, [err(OPP % 'p', 'Signe de p', EP), err('2', 'p nul', '$p$ serait nul si la droite passait par l\'origine.')])], [DM, DP], H17),
    variation(Q17, [var('m', '0'), VP], [case('2', [err('0', 'm positif', 'La droite ne monte pas : elle est horizontale.'), err('1', 'm négatif', 'La droite ne descend pas : elle est horizontale.')]), case(SP, [err(OPP % 'p', 'Signe de p', EP), err('2', 'p nul', '$p$ serait nul si la droite passait par l\'origine.')])],
              ['La droite est horizontale : $m$ est nul.', DP], H17),
    variation(Q17, [VM, var('p', '0')], [case(SM, [err(OPP % 'm', 'Signe de m', EM), err('2', 'm nul', '$m$ serait nul si la droite était horizontale.')]), case('2', [err('0', 'p positif', 'La droite passe par l\'origine : quelle est l\'image de $0$ ?'), err('1', 'p négatif', 'La droite passe par l\'origine : quelle est l\'image de $0$ ?')])],
              [DM, 'Elle passe par l\'origine : $p$ est nul.'], H17)],
       [{'m': -2, 'p': 3}, {'m': 0, 'p': -2}, {'m': 1, 'p': 0}], delay=30)

# --- Objectif 18 : où f est positive, négative ---------------------------------------------------------------------------------
FIN18 = '\n\n$f(x)>0$ sur $?$ et $f(x)<0$ sur $?$.'
CR = 'Les inégalités sont strictes : en ${{r}}$, $f(x)$ est nul, cette borne est exclue.'


def gauche(b, d='['):
    return f']{MI};{b}{d}'


def droite_(b, g=']'):
    return f'{g}{b};{PI}['


def signe(avec_droite, s):
    pos, neg = (droite_, gauche) if s > 0 else (gauche, droite_)
    autre = '{{p}}' if avec_droite else '{{eval:-r}}'
    nom, msg = ('Axe vertical lu', 'Tu as lu le point où la droite coupe l\'axe vertical : c\'est sur l\'axe horizontal que $f(x)$ vaut $0$.') if avec_droite else ('Signe de la solution', 'Vérifie la solution de $f(x)=0$ : remplace $x$ par ta valeur.')
    inv = 'Regarde si la droite est au-dessus ou au-dessous de l\'axe horizontal sur cet intervalle.' if avec_droite else 'Regarde le signe du nombre qui multiplie $x$ : la fonction est-elle croissante ou décroissante ?'
    fermes = (droite_('{{r}}', '['), gauche('{{r}}', ']')) if s > 0 else (gauche('{{r}}', ']'), droite_('{{r}}', '['))
    if avec_droite:
        debut = 'La droite $\\mathcal{D}$ ci-dessous représente une fonction affine $f$.\n\n' + courbe('-6 ; 6', '-7 ; 7', 'f(x) = ({{m}})*x+({{p}})   bleu   nom=\\mathcal{D}', 'Droite D représentant une fonction affine f.')
        etapes = ['La droite coupe l\'axe horizontal au point d\'abscisse ${{r}}$ : $f({{r}})=0$.', f'Elle {"monte" if s > 0 else "descend"} : $f(x)>0$ sur ${pos("{{r}}")}$ et $f(x)<0$ sur ${neg("{{r}}")}$.']
        vs = [var('k', '1..2' if s > 0 else '2..3'), var('r', '-3..3!0')]
    else:
        debut = 'La fonction $f$ est définie par $f(x)={{m}}x{{p;+}}$.'
        etapes = ['On résout $f(x)=0$ : ${{m}}x={{eval:-p}}$, donc $x={{r}}$.', f'Le nombre ${{{{m}}}}$ est {"positif" if s > 0 else "négatif"}, $f$ est {"croissante" if s > 0 else "décroissante"} : $f(x)>0$ sur ${pos("{{r}}")}$ et $f(x)<0$ sur ${neg("{{r}}")}$.']
        vs = [var('k', '2..9'), var('r', '-9..9!0')]
    vs += [var('m', 'eval:k' if s > 0 else 'eval:-k'), var('p', 'eval:-m*r')]
    return variation(debut + FIN18, vs,
                     [ens(pos('{{r}}'), [err(neg('{{r}}'), 'Signes échangés', inv), err(pos(autre), nom, msg), err(fermes[0], 'Borne comprise', CR)]),
                      ens(neg('{{r}}'), [err(pos('{{r}}'), 'Signes échangés', inv), err(neg(autre), nom, msg), err(fermes[1], 'Borne comprise', CR)])], etapes,
                     'Pour quelle valeur de $x$ a-t-on $f(x)=0$ ? Ensuite, $f$ est-elle croissante ou décroissante ?', ['p != r'])


modele('O18a-signe-affine', 'Dire où une fonction affine est positive, négative : cas 1', 'Avec la formule.', '2-352', [signe(False, 1), signe(False, -1)], [{'k': 3, 'r': 2}, {'k': 4, 'r': -3}], delay=60)
modele('O18b-signe-affine', 'Dire où une fonction affine est positive, négative : cas 2', 'Avec la droite.', '2-352', [signe(True, 1), signe(True, -1)], [{'k': 2, 'r': 2}, {'k': 2, 'r': -3}], delay=45)

# --- Objectif 19 : f(x) = k avec la droite -------------------------------------------------------------------------------------------
E19 = [err('\\{ {{eval:m*k+p}} \\}', 'Image lue', 'Tu as lu l\'image de ${{k}}$ : ici ${{k}}$ se place sur l\'axe vertical.'), err('\\{ {{eval:-p/m}} \\}', 'f(x) = 0 résolue', 'Tu as pris le point de la droite situé sur l\'axe horizontal : on cherche celui qui est à la hauteur ${{k}}$.')]


def graphique(vs):
    return variation('La droite $\\mathcal{D}$ ci-dessous représente une fonction affine $f$.\n\n' + courbe('-6 ; 6', '-6 ; 6', 'f(x) = ({{m}})*x+({{p}})   bleu   nom=\\mathcal{D}', 'Droite D représentant une fonction affine f.')
                     + '\n\nRésous graphiquement l\'équation $f(x)={{k}}$.\n\nL\'ensemble des solutions est $S=?$.', vs + [var('k', 'eval:m*r+p')], [ens('\\{ {{r}} \\}', E19)],
                     ['On cherche le point de la droite d\'ordonnée ${{k}}$ : c\'est $({{r}}\\,;{{k}})$.', 'L\'équation a une seule solution, son abscisse : $S=\\{ {{r}} \\}$.'], 'Place ${{k}}$ sur l\'axe vertical, rejoins la droite, puis lis l\'abscisse.',
                     ['abs(k) <= 5', 'k != 0', 'm*k+p != r', 'm*k != -2*p'])


modele('O19a-equation-graphique', 'Résoudre graphiquement f(x) = k (fonction affine)', 'Lire l\'abscisse d\'un point de la droite.', '2-339', [
    graphique([var('m', '1|2|-1|-2'), var('p', '-4..4!0'), var('r', '-4..4!0')]), graphique([var('m', '0.5|-0.5'), var('p', '-3..3!0'), var('r', '-4|-2|2|4')])],
       [{'m': -2, 'p': 1, 'r': 2}, {'m': 0.5, 'p': 1, 'r': 4}], noeud=EQAFF, delay=30)

# --- Objectif 20 : inéquation par le calcul, m négatif ---------------------------------------------------------------------------------
H20 = 'Isole le terme en $x$, puis divise. Attention au signe du nombre par lequel tu divises.'


def inequation(signe_, retourne, haut, strict_):
    g, d = (']', '[') if strict_ else ('[', ']')
    juste, faux = (droite_('{{r}}', g), gauche('{{r}}', d)) if not haut else (gauche('{{r}}', d), droite_('{{r}}', g))
    crochet = (droite_('{{r}}', '[' if strict_ else ']')) if not haut else gauche('{{r}}', ']' if strict_ else '[')
    return variation('La fonction $f$ est définie par $f(x)=-{{n}}x{{p;+}}$.\n\nRésous l\'inéquation $f(x)' + signe_ + '{{k}}$.\n\nL\'ensemble des solutions est $S=?$.', [var('n', '2..9'), var('r', '-9..9!0'), var('p', '-9..9!0'), var('k', 'eval:p-n*r')],
                     [ens(juste, [err(faux, 'Sens non changé', 'On divise par un nombre négatif : le sens de l\'inégalité change.'), err(crochet, 'Crochet', 'Regarde si l\'inégalité est stricte ou large : la borne est-elle solution ?'), err(juste.replace('{{r}}', '{{eval:-r}}'), 'Signe', 'Vérifie le signe de la borne : remplace $x$ par ta valeur dans $f(x)$.')])],
                     [f'$-{{{{n}}}}x{{{{p;+}}}}{signe_}{{{{k}}}}$, donc $-{{{{n}}}}x{signe_}{{{{eval:k-p}}}}$.', f'On divise par $-{{{{n}}}}$, négatif : le sens change, $x{retourne}{{{{r}}}}$.', f'$S={juste}$'], H20)


L, G_ = '\\leqslant ', '\\geqslant '
modele('O20a-inequation-calcul', 'Résoudre une inéquation avec une fonction affine', 'Coefficient directeur négatif : le sens de l\'inégalité change.', '2-457',
       [inequation('<', '>', False, True), inequation(L, G_, False, False), inequation('>', '<', True, True), inequation(G_, L, True, False)], [{'n': 3, 'r': 2, 'p': 5}] * 4, noeud=EQAFF, delay=60, level=2)

# --- Objectif 21 : problèmes concrets -----------------------------------------------------------------------------------------------------
H21 = 'Note $x$ le nombre cherché et écris la quantité étudiée en fonction de $x$. Quelle équation ou quelle inéquation obtiens-tu ?'


def probleme(texte, vs, juste, erreurs, etapes, conditions=None):
    return variation(texte, vs, [case(juste, erreurs)], etapes, H21, conditions)


modele('O21a-probleme-equation', 'Résoudre un problème avec une fonction affine : cas 1', 'Une équation à écrire et à résoudre.', '2-455', [
    probleme('Une cuve contient ${{P}}$ litres d\'eau. On la vide à la vitesse de ${{d}}$ litres par minute.\n\nIl reste ${{K}}$ litres dans la cuve au bout de $?$ minutes.', [var('d', '5..15'), var('n', '6..20'), var('j', '3..12'), var('K', 'eval:d*j'), var('P', 'eval:K+d*n')], '{{n}}',
             [err('{{eval:n+j}}', 'Cuve vide', 'C\'est le temps nécessaire pour vider toute la cuve.'), err('{{j}}', 'Volume restant divisé', 'Tu as divisé le volume qui reste : c\'est le volume parti qui s\'écoule pendant ce temps.')],
             ['Au bout de $x$ minutes, il reste ${{P}}-{{d}}x$ litres.', '${{P}}-{{d}}x={{K}}$ donne ${{d}}x={{eval:P-K}}$, donc $x={{n}}$.'], ['n != j']),
    probleme('La salle Tonus demande ${{A}}~\\unit{€}$ d\'inscription, puis ${{s}}~\\unit{€}$ par séance. La salle Forme demande ${{q}}~\\unit{€}$ par séance, sans inscription.\n\nLes deux salles coûtent le même prix pour $?$ séances.', [var('s', '3..6'), var('w', '2..5'), var('q', 'eval:s+w'), var('n', '6..15'), var('A', 'eval:w*n')], '{{n}}',
             [err('{{eval:A/q}}', 'Prix de la séance oublié', 'Les séances de la première salle sont payantes aussi : compare les deux prix pour $x$ séances.'), err('{{eval:A/(s+q)}}', 'Prix ajoutés', 'On n\'ajoute pas les deux prix : on cherche quand ils sont égaux.')],
             ['Pour $x$ séances, on paie ${{s}}x+{{A}}$ euros chez Tonus et ${{q}}x$ euros chez Forme.', '${{s}}x+{{A}}={{q}}x$ donne ${{w}}x={{A}}$, donc $x={{n}}$.']),
    probleme('Un bambou mesure ${{A}}$ cm. Il grandit de ${{d}}$ cm par jour.\n\nIl mesurera ${{K}}$ cm au bout de $?$ jours.', [var('A', '20..60'), var('d', '3..9'), var('n', '7..20'), var('K', 'eval:A+d*n')], '{{n}}',
             [err('{{eval:K/d}}', 'Taille de départ oubliée', 'Le bambou mesure déjà quelque chose au départ.'), err('{{eval:K-A}}', 'Centimètres donnés', 'C\'est ce que le bambou doit gagner, en centimètres : on demande un nombre de jours.')],
             ['Au bout de $x$ jours, il mesure ${{A}}+{{d}}x$ cm.', '${{A}}+{{d}}x={{K}}$ donne ${{d}}x={{eval:K-A}}$, donc $x={{n}}$.'])],
       [{'d': 8, 'n': 10, 'j': 5}, {'s': 4, 'w': 3, 'n': 10}, {'A': 30, 'd': 5, 'n': 12}], noeud=EQAFF, delay=90, level=2)
TROP = 'Avec une unité de plus, on dépasse la limite : vérifie.'
ENT = 'On demande un nombre entier : lequel respecte la limite ?'


def au_plus(texte, fixe, fin, oubli, dit):
    return probleme(texte, [var('F', fixe[0]), var('s', fixe[1]), var('n', fixe[2]), var('t', '1..3'), var('B', 'eval:F+s*n+t')], '{{n}}',
                    [err('{{eval:n+1}}', 'Arrondi au-dessus', TROP), err('{{eval:(B-F)/s}}', 'Nombre non entier', ENT), err('{{eval:(B-mod(B,s))/s}}', 'Partie fixe oubliée', oubli)], [dit, fin], ['s > t', '(B-mod(B,s))/s != n+1'])


modele('O21b-probleme-inequation', 'Résoudre un problème avec une fonction affine : cas 2', 'Une inéquation, réponse entière.', '2-457', [
    au_plus('Un taxi demande ${{F}}~\\unit{€}$ de prise en charge, puis ${{s}}~\\unit{€}$ par kilomètre. On dispose de ${{B}}~\\unit{€}$.\n\nOn peut parcourir au plus $?$ kilomètres entiers.', ('8..15', '4', '5..14'),
            '${{s}}x+{{F}}\\leqslant {{B}}$ donne ${{s}}x\\leqslant {{eval:B-F}}$ : ${{s}}\\times {{n}}={{eval:s*n}}$ convient, ${{s}}\\times {{eval:n+1}}={{eval:s*n+s}}$ est trop grand. Donc ${{n}}$ kilomètres.', 'La prise en charge se paie aussi : retire-la d\'abord du budget.', 'Pour $x$ kilomètres, on paie ${{s}}x+{{F}}$ euros.'),
    au_plus('Un monte-charge supporte au plus ${{B}}$ kg. Une personne de ${{F}}$ kg y monte avec des caisses de ${{s}}$ kg chacune.\n\nElle peut emporter au plus $?$ caisses.', ('60..90', '12..25', '8..15'),
            '${{s}}x+{{F}}\\leqslant {{B}}$ donne ${{s}}x\\leqslant {{eval:B-F}}$ : ${{s}}\\times {{n}}={{eval:s*n}}$ convient, ${{s}}\\times {{eval:n+1}}={{eval:s*n+s}}$ est trop grand. Donc ${{n}}$ caisses.', 'La personne pèse aussi : retire d\'abord sa masse de la limite.', 'Avec $x$ caisses, la masse totale est ${{s}}x+{{F}}$ kg.')],
       [{'F': 10, 's': 4, 'n': 8, 't': 2}, {'F': 70, 's': 15, 'n': 10, 't': 3}], noeud=EQAFF, delay=90, level=2)
