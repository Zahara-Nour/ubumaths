"""Écrit les modèles neufs des objectifs 25 à 27 (« Espérance, variance et écart type ») de « Quantifier le hasard »,
1re spé. Les objectifs 23, 24, 28 et 29 n'ont que des modèles déjà publiés.

Paquets validés par David le 2026-12-28 : docs/archive/wip/objectifs-1spe-quantifier-le-hasard-progress.md.

Usage : python3 docs/wip/questions/objectifs-hasard-esperance.py scripts/questions/1spe-objectifs-hasard-esperance
"""
import sys

from objectifs_hasard_commun import FORME, case, dossier, err, var, variation

ESP = 'Probabilités > Variables aléatoires > espérance'
ecrire = dossier(sys.argv[1])

# --- Objectif 25 : espérance de aX + b ----------------------------------------------------------
TOUT = 'Seule l\'espérance de X est multipliée : le nombre ajouté ne l\'est pas.'
FIXE = 'Tu as oublié la partie fixe.'
ecrire('O25a-linearite-donnee', 'Espérance de aX + b : cas 1', 'Y = aX + b est donnée.', ESP, '1SPE-351',
       [variation('Une variable aléatoire $X$ a pour espérance $E(X)={{eval:m/10;d}}$. On pose $Y={{a}}X{{b;+}}$. ' + FORME
                  + '\n\n$E(Y)=?$', [var('m', '11..69'), var('a', '-5..6'), var('b', '-9..9')],
                  [case('{{eval:a*m/10+b}}', [
                      err('{{eval:a*(m/10+b)}}', 'Constante multipliée', TOUT),
                      err('{{eval:a*m/10}}', 'Constante oubliée', 'Tu as oublié le nombre ajouté.'),
                      err('{{eval:m/10+b}}', 'Coefficient oublié', 'Tu as oublié de multiplier l\'espérance de X.')])],
                  ['$E(aX+b)=aE(X)+b$.', '$E(Y)={{a}}\\times{{eval:m/10;d}}{{b;+}}={{eval:a*m/10+b;d}}$.'],
                  'Comment l\'espérance change-t-elle quand on multiplie $X$, puis quand on ajoute un nombre ?',
                  ['mod(m,10) != 0', 'a != 0', 'a != 1', 'a != -1', 'b != 0'])],
       [{'m': 24, 'a': 3, 'b': -5}], delay=60)

ecrire('O25b-linearite-situation', 'Espérance de aX + b : cas 2', 'Situation où il faut trouver a et b.', ESP, '1SPE-351',
       [variation(
           'Un vendeur gagne ${{b}}~\\unit{€}$ par jour, plus ${{a}}~\\unit{€}$ par abonnement vendu. Le nombre $X$ d\'abonnements '
           'vendus en un jour a pour espérance ${{eval:m/10;d}}$. On note $S$ son salaire d\'un jour, en euros. ' + FORME
           + '\n\n$E(S)=?$', [var('m', '21..79'), var('a', '5..15'), var('b', '30..60')],
           [case('{{eval:a*m/10+b}}', [
               err('{{eval:a*(m/10+b)}}', 'Partie fixe multipliée', TOUT), err('{{eval:a*m/10}}', 'Partie fixe oubliée', FIXE),
               err('{{eval:b*m/10+a}}', 'Rôles échangés', 'Relis : quelle somme est gagnée pour chaque abonnement ?')])],
           ['$S={{a}}X+{{b}}$, donc $E(S)={{a}}E(X)+{{b}}$.',
            '$E(S)={{a}}\\times{{eval:m/10;d}}+{{b}}={{eval:a*m/10+b;d}}$.'],
           'Écris d\'abord $S$ en fonction de $X$.', ['mod(m,10) != 0']),
        variation(
           'Une association vend des gâteaux ${{a}}~\\unit{€}$ pièce sur un marché. L\'emplacement lui coûte ${{b}}~\\unit{€}$. Le '
           'nombre $X$ de gâteaux vendus a pour espérance ${{m}}$. On note $B$ son bénéfice en euros (ventes moins emplacement). '
           + FORME + '\n\n$E(B)=?$', [var('m', '31..69'), var('a', '2..6'), var('b', '15..45')],
           [case('{{eval:a*m-b}}', [
               err('{{eval:a*(m-b)}}', 'Partie fixe multipliée', TOUT), err('{{eval:a*m}}', 'Partie fixe oubliée', FIXE),
               err('{{eval:a*m+b}}', 'Coût ajouté', 'L\'emplacement est un coût : il se retire.')])],
           ['$B={{a}}X-{{b}}$, donc $E(B)={{a}}E(X)-{{b}}$.', '$E(B)={{a}}\\times{{m}}-{{b}}={{eval:a*m-b}}$.'],
           'Écris d\'abord $B$ en fonction de $X$.', ['b != m'])],
       [{'m': 32, 'a': 7, 'b': 40}, {'m': 40, 'a': 3, 'b': 25}], level=2, delay=90)

# --- Objectif 26 : jeu favorable, équitable ou défavorable --------------------------------------
N26 = '(a+b*h-10*m)'
SIGNE26 = '{{eval:1-(abs(%s+1)-abs(%s-1))/2}}' % (N26, N26)
ecrire('O26-esperance-puis-conclusion', 'Un jeu est-il favorable au joueur ?', 'Calculer E(G), puis conclure.', ESP, '1SPE-358',
       [variation(
           'Une urne contient $10$ boules : une rouge, ${{b}}$ vertes et des noires. On mise ${{m}}~\\unit{€}$, puis on tire une boule '
           'au hasard. La rouge rapporte ${{a}}~\\unit{€}$, une verte ${{h}}~\\unit{€}$, une noire ne rapporte rien. On note $G$ le gain '
           'algébrique en euros, mise déduite. ' + FORME + '\n\n$E(G)=?$\n\nCe jeu est :\n\n```choix\nmelanger: non\n'
           '- favorable au joueur\n- équitable\n- défavorable au joueur\n```',
           [var('m', '2..5'), var('b', '2..4'), var('h', '2..4'), var('t', '-1..1'), var('k', '1..9'), var('a', 'eval:10*m-b*h+t*k')],
           [case('{{eval:%s/10}}' % N26, [
               err('{{eval:(a+b*h)/10}}', 'Mise oubliée', 'Tu as oublié de retirer la mise, payée à chaque partie.'),
               err('{{eval:a+h-m}}', 'Probabilités oubliées', 'Chaque gain doit être multiplié par sa probabilité.'),
               err('{{eval:(a+h-3*m)/3}}', 'Couleurs équiprobables', 'Les trois couleurs n\'ont pas la même probabilité.')]),
            case(SIGNE26, [err('0', 'Favorable', 'Le jeu est favorable seulement si l\'espérance du gain est strictement positive.'),
                           err('1', 'Équitable', 'Le jeu est équitable seulement si l\'espérance du gain est nulle.'),
                           err('2', 'Défavorable',
                               'Le jeu est défavorable seulement si l\'espérance du gain est strictement négative.')])],
           ['$G$ vaut ${{eval:a-m}}$ (rouge, probabilité $0.1$), ${{eval:h-m}}$ (verte, ${{eval:b/10;d}}$) ou $-{{m}}$ (noire, '
            '${{eval:(9-b)/10;d}}$).',
            '$E(G)={{eval:a-m}}\\times0.1+{{eval:h-m;()}}\\times{{eval:b/10;d}}+(-{{m}})\\times{{eval:(9-b)/10;d}}={{eval:%s/10;d}}$.' % N26,
            '{{if:t>0|$E(G)>0$ : le jeu est favorable au joueur.}}{{if:t=0|$E(G)=0$ : le jeu est équitable.}}'
            '{{if:t<0|$E(G)<0$ : le jeu est défavorable au joueur.}}'],
           'Fais la loi de $G$, mise déduite, puis regarde le signe de l\'espérance.', ['a > 4'])],
       [{'m': 3, 'b': 4, 'h': 2, 't': 1, 'k': 5, 'a': 27}], level=3, delay=180)

# --- Objectif 27 : le prix qui annule le bénéfice moyen -----------------------------------------
TOTAL = 'Tu as pris le coût entier : il faut le multiplier par sa probabilité.'
ecrire('O27-prix-qui-annule-le-benefice', 'Trouver le prix qui annule le bénéfice moyen', 'Assurance : un sinistre, puis deux.',
       ESP, '1SPE-358',
       [variation(
           'Une assurance pour téléphone coûte $p$ euros au client. Le téléphone se casse avec la probabilité ${{eval:q/100;d}}$ ; '
           'l\'assureur paie alors une réparation de ${{c}}~\\unit{€}$ (une casse au plus). On note $B$ le bénéfice de l\'assureur, '
           'en euros, sur un contrat. ' + FORME + '\n\n$E(B)=0$ quand $p=?$',
           [var('q', '4..19'), var('c', '120|150|180|200|250|300')],
           [case('{{eval:q*c/100}}', [
               err('{{c}}', 'Coût non pondéré', TOTAL),
               err('{{eval:q*c/(100-q)}}', 'Contrat non payé en cas de casse', 'Le client paie le contrat même quand son téléphone se casse.'),
               err('{{eval:(100-q)*c/100}}', 'Mauvaise probabilité', 'Tu as pris la probabilité qu\'il ne se casse pas.')])],
           ['Sans casse, $B=p$ ; avec une casse, $B=p-{{c}}$.',
            '$E(B)=p\\times{{eval:(100-q)/100;d}}+(p-{{c}})\\times{{eval:q/100;d}}=p-{{eval:q*c/100;d}}$, nul pour $p={{eval:q*c/100;d}}$.'],
           'Écris les deux valeurs possibles de $B$ en fonction de $p$, puis son espérance.', ['q != 10']),
        variation(
           'Une assurance pour vélo coûte $p$ euros au client. Le vélo est volé avec la probabilité ${{eval:q/100;d}}$ (l\'assureur '
           'paie ${{c}}~\\unit{€}$) ou abîmé avec la probabilité ${{eval:r/100;d}}$ (il paie ${{w}}~\\unit{€}$), un sinistre au plus. On '
           'note $B$ le bénéfice de l\'assureur, en euros, sur un contrat. ' + FORME + '\n\n$E(B)=0$ quand $p=?$',
           [var('q', '2..6'), var('r', '7..15'), var('c', '400|500|600|800'), var('w', '60|80|90|120')],
           [case('{{eval:(q*c+r*w)/100}}', [
               err('{{eval:c+w}}', 'Coûts non pondérés', TOTAL), err('{{eval:q*c/100}}', 'Un sinistre oublié', 'Tu as oublié les vélos abîmés.'),
               err('{{eval:(c+w)/2}}', 'Moyenne simple', 'Les deux sinistres n\'ont pas la même probabilité.')])],
           ['$B$ vaut $p$, $p-{{c}}$ ou $p-{{w}}$.',
            '$E(B)=p-{{c}}\\times{{eval:q/100;d}}-{{w}}\\times{{eval:r/100;d}}=p-{{eval:(q*c+r*w)/100;d}}$, nul pour '
            '$p={{eval:(q*c+r*w)/100;d}}$.'],
           'Combien l\'assureur paie-t-il en moyenne par contrat ?')],
       [{'q': 8, 'c': 150}, {'q': 3, 'r': 9, 'c': 500, 'w': 80}], level=3, delay=150)
