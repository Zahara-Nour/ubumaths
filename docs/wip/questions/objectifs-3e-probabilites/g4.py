"""Écrit les 11 modèles neufs du groupe « Simuler avec un programme » (objectifs 14 à 18), 3e.

Usage : python3 docs/wip/questions/objectifs-3e-probabilites/g4.py scripts/questions/3e-objectifs-probabilites-programmes
Objectif 18 : programme en blocs à assembler (bloc `calcul`), jugé sur tous les cas et leurs chances.
"""
import sys

from briques_probas_3e import FREQUENCES, VARIABLES, base, case, distinctes, dossier, err, f, qcm, simplifiee, var, variation

modele = dossier(sys.argv[1])


def scratch(*lignes):
    return '\n\n```scratch\nquand @greenFlag est cliqué\n' + '\n'.join(lignes) + '\n```\n\n'


def hasard(a, b):
    return '(nombre aléatoire entre (%s) et (%s))' % (a, b)


# --- Objectif 14 : choisir le tirage au hasard ---------------------------------------------------------------------------------
T14 = 'Choisir le tirage au hasard qui simule une expérience : cas %d'
H14 = 'Combien de résultats de même chance y a-t-il dans l\'expérience ? Il en faut autant dans le tirage.'
COMPTE = 'Compte les entiers possibles : il n\'y en a pas autant que de résultats dans l\'expérience.'
modele('O14a-une-epreuve', T14 % 1, 'Une seule épreuve.', FREQUENCES, '3-034',
       [qcm('Une roue équilibrée est partagée en ${{n}}$ secteurs, numérotés de $1$ à ${{n}}$. Pour simuler un tour de roue, on tire au hasard…',
            ['un entier entre $1$ et ${{n}}$', 'un entier entre $0$ et ${{n}}$', 'un entier entre $1$ et ${{eval:n+1}}$', 'un entier entre $1$ et $2$'], 0, {1: COMPTE, 2: COMPTE, 3: COMPTE},
            ['La roue a ${{n}}$ résultats de même chance. De $1$ à ${{n}}$, il y a bien ${{n}}$ entiers, tous de même chance.'], H14, [var('n', '5|7|8|9|12')], melanger=True),
        qcm('Une urne contient ${{r}}$ boules rouges et ${{v}}$ boules vertes. Pour simuler le tirage d\'une boule, on tire au hasard…',
            ['un entier entre $1$ et ${{n}}$ : rouge s\'il est inférieur ou égal à ${{r}}$, verte sinon', 'un entier entre $1$ et $2$ : rouge pour $1$, verte pour $2$', 'un entier entre $1$ et ${{n}}$ : rouge s\'il est égal à ${{r}}$, verte sinon',
             'un entier entre $1$ et ${{n}}$ : rouge s\'il est inférieur ou égal à ${{v}}$, verte sinon'], 0,
            {1: 'Les deux couleurs auraient la même chance, alors qu\'il n\'y a pas autant de rouges que de vertes.', 2: 'Un seul entier donnerait une boule rouge : il en faut autant que de boules rouges.', 3: 'Tu as échangé les deux couleurs : compte les entiers qui donnent une boule rouge.'},
            ['Il y a ${{r}}+{{v}}={{n}}$ boules de même chance : il faut ${{n}}$ entiers.', 'Il y a ${{r}}$ boules rouges : il faut que ${{r}}$ de ces entiers donnent « rouge », par exemple de $1$ à ${{r}}$.'], H14,
            [var('r', '2..6'), var('v', '2..6'), var('n', 'eval:r+v')], ['r != v'], melanger=True),
        qcm('Une archère touche la cible avec la probabilité $0{,}{{p}}$. Pour simuler un tir, on tire au hasard…',
            ['un entier entre $1$ et $10$ : touché s\'il est inférieur ou égal à ${{p}}$', 'un entier entre $1$ et $10$ : touché s\'il est strictement inférieur à ${{p}}$', 'un entier entre $1$ et $2$ : touché pour $1$', 'un entier entre $1$ et ${{p}}$ : touché pour $1$'], 0,
            {1: 'Compte les entiers strictement inférieurs : il en manque un.', 2: 'Cela ferait une chance sur deux.', 3: 'Un seul entier donnerait « touché » : compare la probabilité obtenue à celle de l\'énoncé.'},
            ['$0{,}{{p}}=\\dfrac{ {{p}} }{10}$ : sur $10$ entiers de même chance, il faut que ${{p}}$ donnent « touché ».', 'Les entiers de $1$ à ${{p}}$ conviennent : il y en a ${{p}}$.'], 'Écris la probabilité comme une fraction de dénominateur dix.', [var('p', '3|4|6|7|8')], melanger=True)],
       [{'n': 8}, {'r': 4, 'v': 6}, {'p': 7}], delay=60)

modele('O14b-deux-epreuves', T14 % 2, 'Deux épreuves : deux dés, deux pièces, deux tirages.', FREQUENCES, '3-034',
       [qcm('On lance deux dés équilibrés à ${{n}}$ faces, numérotées de $1$ à ${{n}}$, et on ajoute les deux nombres. Pour simuler cette expérience, on tire au hasard…',
            ['deux entiers entre $1$ et ${{n}}$, et on les ajoute', 'un seul entier entre $2$ et ${{eval:2*n}}$', 'un seul entier entre $1$ et ${{eval:2*n}}$', 'un seul entier entre $1$ et ${{n}}$, et on le multiplie par $2$'], 0,
            {1: 'Toutes les sommes auraient la même chance, alors qu\'avec deux dés certaines sortent plus souvent.', 2: 'La somme de deux dés ne vaut jamais $1$, et toutes les sommes n\'ont pas la même chance.', 3: 'Les deux dés donneraient toujours le même nombre.'},
            ['Il y a deux dés : il faut deux tirages, un par dé, puis on ajoute.', 'Avec un seul tirage, toutes les sommes auraient la même chance, ce qui est faux pour deux dés.'], 'Combien de dés lance-t-on ? Toutes les sommes ont-elles la même chance ?', [var('n', '4|6|8|10')], melanger=True),
        qcm('On lance deux pièces équilibrées et on compte les Pile. Pour simuler cette expérience, on tire au hasard…',
            ['deux entiers entre $0$ et $1$ ($1$ pour Pile), et on les ajoute', 'un seul entier entre $0$ et $2$', 'un seul entier entre $0$ et $1$, et on le multiplie par $2$', 'deux entiers entre $0$ et $2$, et on les ajoute'], 0,
            {1: 'Avoir un seul Pile est plus fréquent que d\'en avoir deux : les trois résultats n\'ont pas la même chance.', 2: 'Les deux pièces tomberaient toujours du même côté.', 3: 'Une pièce n\'a que deux côtés, et on pourrait obtenir plus de deux Pile.'},
            ['Chaque pièce a deux résultats de même chance : $1$ pour Pile, $0$ pour Face.', 'Il y a deux pièces : il faut deux tirages. Leur somme est le nombre de Pile.'], 'Simule chaque pièce séparément : combien de tirages faut-il ?', melanger=True),
        qcm('Une urne contient ${{n}}$ boules, numérotées de $1$ à ${{n}}$. On tire une boule, on la remet, puis on en tire une seconde. Pour simuler cette expérience, on tire au hasard…',
            ['un entier entre $1$ et ${{n}}$, puis un autre entre $1$ et ${{n}}$', 'un entier entre $1$ et ${{n}}$, puis un autre entre $1$ et ${{eval:n-1}}$', 'un seul entier entre $1$ et ${{eval:2*n}}$', 'un seul entier entre $1$ et ${{n}}$, utilisé pour les deux boules'], 0,
            {1: 'La première boule est remise : il y a autant de boules au second tirage.', 2: 'Il faut deux numéros, et chacun ne dépasse pas le nombre de boules.', 3: 'Les deux boules auraient toujours le même numéro.'},
            ['Il y a deux tirages de boule : il faut deux tirages au hasard.', 'La première boule est remise : les deux fois, il y a ${{n}}$ numéros possibles.'], 'Que contient l\'urne au second tirage ?', [var('n', '5..12')], melanger=True)],
       [{'n': 6}, {}, {'n': 8}], delay=60)

# --- Objectif 15 : quelle expérience simule ce programme --------------------------------------------------------------------------------
T15 = 'Scratch : trouver l\'expérience simulée par un programme, cas %d'
H15 = 'Combien de tirages au hasard y a-t-il ? Entre quels nombres ? Que dit le programme à la fin ?'
DEBUT = 'Voici un programme.'
SIMULE = 'Ce programme simule…'
modele('O15a-un-tirage', T15 % 1, 'Un seul tirage, puis un « si ».', VARIABLES, '3-051',
       [qcm(DEBUT + scratch('mettre [résultat v] à ' + hasard('1', '{{n}}'), 'si <(résultat) < [{{eval:r+1}}]> alors', 'dire [Rouge]', 'sinon', 'dire [Verte]', 'fin') + SIMULE,
            ['le tirage d\'une boule dans une urne de ${{r}}$ rouges et ${{eval:n-r}}$ vertes', 'le tirage d\'une boule dans une urne de ${{r}}$ rouges et ${{n}}$ vertes', 'le tirage d\'une boule dans une urne de ${{eval:n-r}}$ rouges et ${{r}}$ vertes', 'le tirage d\'une boule dans une urne de ${{eval:r+1}}$ rouges et ${{eval:n-r-1}}$ vertes'], 0,
            {1: 'Il y a autant de boules en tout que d\'entiers possibles.', 2: 'Tu as échangé les deux couleurs.', 3: 'Le signe est « strictement plus petit » : la borne ne donne pas une boule rouge.'},
            ['Le programme tire un entier entre $1$ et ${{n}}$ compris : l\'urne contient ${{n}}$ boules.', 'Il dit « Rouge » pour les entiers de $1$ à ${{r}}$ compris : il y a ${{r}}$ boules rouges, et ${{n}}-{{r}}={{eval:n-r}}$ vertes.'], H15, [var('n', '7..12'), var('r', '2..8')],
            ['r < n-2', '2*r != n', '2*r+1 != n'], melanger=True),
        qcm(DEBUT + scratch('mettre [résultat v] à ' + hasard('1', '{{n}}'), 'si <(résultat) = [1]> alors', 'dire [Gagné]', 'sinon', 'dire [Perdu]', 'fin') + SIMULE,
            ['un tour d\'une roue à ${{n}}$ secteurs égaux, dont un seul est gagnant', 'un jeu où l\'on a une chance sur deux de gagner', 'un tour d\'une roue à ${{n}}$ secteurs égaux, dont un seul est perdant', 'un tour d\'une roue à ${{eval:n+1}}$ secteurs égaux, dont un seul est gagnant'], 0,
            {1: 'Il y a deux fins possibles, mais pas la même chance pour les deux.', 2: 'Regarde quand le programme dit « Gagné » : pour un seul entier.', 3: 'Compte les entiers possibles : il y en a autant que de secteurs.'},
            ['Le programme tire un entier entre $1$ et ${{n}}$ compris : il y a ${{n}}$ secteurs.', 'Il dit « Gagné » pour un seul d\'entre eux, le $1$.'], H15, [var('n', '4..12')], melanger=True),
        qcm(DEBUT + scratch('mettre [dé v] à ' + hasard('1', '{{n}}'), 'si <(dé) > [{{m}}]> alors', 'dire [Gagné]', 'sinon', 'dire [Perdu]', 'fin') + 'Ce programme simule le lancer d\'un dé à ${{n}}$ faces. On gagne…',
            ['si le nombre est au moins égal à ${{eval:m+1}}$', 'si le nombre est au moins égal à ${{m}}$', 'si le nombre est au plus égal à ${{m}}$', 'si le nombre est exactement ${{eval:m+1}}$'], 0,
            {1: 'Le signe est « strictement plus grand » : la borne ne fait pas gagner.', 2: 'Tu as pris le signe dans l\'autre sens.', 3: 'D\'autres nombres, plus grands, font gagner aussi.'},
            ['Le programme dit « Gagné » quand le dé est strictement plus grand que ${{m}}$.', 'Les nombres gagnants vont de ${{eval:m+1}}$ à ${{n}}$.'], H15, [var('n', '6|8|10|12'), var('m', '2..9')], ['m < n-1'], melanger=True)],
       [{'n': 10, 'r': 4}, {'n': 8}, {'n': 6, 'm': 3}], delay=75)

AB = ['mettre [a v] à ' + hasard('1', '{{n}}'), 'mettre [b v] à ' + hasard('1', '{{n}}')]
N4 = var('n', '4|6|8|10')
modele('O15b-deux-tirages', T15 % 2, 'Deux tirages.', VARIABLES, '3-051',
       [qcm(DEBUT + scratch(*AB, 'dire ((a) + (b))') + SIMULE,
            ['le lancer de deux dés à ${{n}}$ faces, dont on ajoute les nombres', 'le lancer d\'un dé à ${{eval:2*n}}$ faces', 'le lancer d\'un dé à ${{n}}$ faces, dont on double le nombre', 'le lancer de ${{n}}$ dés, dont on ajoute les nombres'], 0,
            {1: 'Le programme fait deux tirages, pas un seul.', 2: 'Les deux tirages sont différents : ils ne donnent pas toujours le même nombre.', 3: 'Compte les tirages au hasard : c\'est le nombre de dés.'},
            ['Le programme fait deux tirages entre $1$ et ${{n}}$ compris : ce sont deux dés à ${{n}}$ faces.', 'Il dit $a+b$, la somme des deux nombres.'], H15, [N4], melanger=True),
        qcm(DEBUT + scratch('mettre [a v] à ' + hasard('1', '2'), 'mettre [b v] à ' + hasard('1', '{{n}}'), 'dire (a) pendant (1) secondes', 'dire (b) pendant (1) secondes') + SIMULE,
            ['le lancer d\'une pièce, puis celui d\'un dé à ${{n}}$ faces', 'le lancer de deux dés à ${{n}}$ faces', 'le lancer de deux pièces', 'le lancer d\'un seul dé, à ${{eval:n+2}}$ faces'], 0,
            {1: 'Le premier tirage n\'a que deux résultats possibles.', 2: 'Le second tirage a plus de deux résultats possibles.', 3: 'Le programme fait deux tirages et dit deux nombres.'},
            ['Le premier tirage a deux résultats de même chance, comme une pièce.', 'Le second a ${{n}}$ résultats de même chance, comme un dé à ${{n}}$ faces.'], H15, [N4], melanger=True),
        qcm(DEBUT + scratch(*AB, 'si <(a) = (b)> alors', 'dire [Gagné]', 'sinon', 'dire [Perdu]', 'fin') + 'Ce programme simule le lancer de deux dés à ${{n}}$ faces. On gagne…',
            ['si les deux dés donnent le même nombre', 'si la somme des deux dés est égale à $2$', 'si les deux dés donnent $1$', 'si les deux dés donnent des nombres différents'], 0,
            {1: 'La condition compare les deux dés : elle ne calcule pas leur somme.', 2: 'D\'autres doubles conviennent aussi.', 3: 'C\'est le contraire : regarde ce que dit le programme quand la condition est vraie.'},
            ['$a$ et $b$ sont les nombres des deux dés.', 'La condition $a=b$ est vraie quand ils sont égaux : on gagne avec un double.'], H15, [N4], melanger=True)],
       [{'n': 6}, {'n': 6}, {'n': 6}], delay=75)

# --- Objectif 16 : compléter un programme ----------------------------------------------------------------------------------------------------
T16 = 'Scratch : compléter un programme de simulation, cas %d'
COND = 'La condition à écrire après « si » est…'
COMPTER = ['si <> alors', 'ajouter (1) à [compteur v]', 'fin', 'fin']
modele('O16a-un-tirage', T16 % 1, 'Un seul tirage à chaque tour.', VARIABLES, '3-051',
       [qcm('Une archère touche la cible avec la probabilité $0{,}{{p}}$. Ce programme simule $1\\,000$ tirs et compte les tirs réussis.' + scratch('mettre [compteur v] à (0)', 'répéter (1000) fois', 'mettre [tir v] à ' + hasard('1', '10'), *COMPTER, 'dire (compteur)') + COND,
            ['tir $<{{eval:p+1}}$', 'tir $<{{p}}$', 'tir $={{p}}$', 'tir $>{{p}}$'], 0,
            {1: 'Il manque un entier : la borne n\'est pas comptée.', 2: 'Un seul entier ferait réussir le tir.', 3: 'Compte les entiers qui conviennent : c\'est la probabilité de rater.'},
            ['Il faut ${{p}}$ entiers sur $10$ : ceux de $1$ à ${{p}}$.', 'Ce sont les entiers strictement plus petits que ${{eval:p+1}}$.'], 'Combien d\'entiers, sur dix, doivent faire réussir le tir ?', [var('p', '3|4|6|7|8')], melanger=True),
        qcm('Ce programme simule le tirage d\'une boule dans une urne de ${{r}}$ boules rouges et ${{v}}$ boules vertes.' + scratch('mettre [boule v] à ' + hasard('', ''), 'si <(boule) < [{{eval:r+1}}]> alors', 'dire [Rouge]', 'sinon', 'dire [Verte]', 'fin') + 'Les deux nombres à écrire après « nombre aléatoire » sont…',
            ['$1$ et ${{n}}$', '$0$ et ${{n}}$', '$1$ et ${{v}}$', '$1$ et $2$'], 0,
            {1: 'De zéro à ce nombre, il y a un entier de trop.', 2: 'Il faut autant d\'entiers que de boules en tout, rouges comprises.', 3: 'Le programme dirait toujours « Rouge ».'},
            ['L\'urne contient ${{r}}+{{v}}={{n}}$ boules : il faut ${{n}}$ entiers, de $1$ à ${{n}}$.', 'Les entiers de $1$ à ${{r}}$ donnent une boule rouge, les ${{v}}$ autres une verte.'], 'Combien de boules y a-t-il en tout ?', [var('r', '2..6'), var('v', '3..8'), var('n', 'eval:r+v')], ['r != v'], melanger=True),
        qcm('Ce programme simule ${{if:k==0|1\\,000|5\\,000}}$ tours d\'une roue à ${{n}}$ secteurs et compte les parties gagnées. À la fin, il doit dire la **fréquence** des parties gagnées.'
            + scratch('mettre [compteur v] à (0)', 'répéter ({{if:k==0|1000|5000}}) fois', 'si <' + hasard('1', '{{n}}') + ' = [1]> alors', 'ajouter (1) à [compteur v]', 'fin', 'fin', 'dire ()') + 'Il faut écrire dans le dernier bloc…',
            ['compteur divisé par ${{if:k==0|1000|5000}}$', 'compteur', '${{if:k==0|1000|5000}}$ divisé par compteur', 'compteur divisé par ${{n}}$'], 0,
            {1: 'C\'est le nombre de parties gagnées, pas leur fréquence.', 2: 'La fraction est à l\'envers.', 3: 'On divise par le nombre de parties jouées, pas par le nombre de secteurs.'},
            ['La fréquence est le nombre de parties gagnées divisé par le nombre de parties jouées.', 'Le compteur donne les parties gagnées, et on en a joué ${{if:k==0|1\\,000|5\\,000}}$.'], 'Comment calcule-t-on une fréquence ?', [var('k', '0..1'), var('n', '4..12')], melanger=True)],
       [{'p': 7}, {'r': 3, 'v': 5}, {'k': 0, 'n': 8}], delay=75)

TOURS = ['mettre [compteur v] à (0)', 'répéter (1000) fois']
DEUX = '$a$ et $b$ sont les nombres des deux dés.'
modele('O16b-deux-tirages', T16 % 2, 'Deux tirages à chaque tour.', VARIABLES, '3-051',
       [qcm('Ce programme simule $1\\,000$ lancers de deux dés. Il doit compter les lancers où l\'on obtient **au moins un** ${{k}}$.' + scratch(*TOURS, 'mettre [a v] à ' + hasard('1', '6'), 'mettre [b v] à ' + hasard('1', '6'), *COMPTER, 'dire (compteur)') + COND,
            ['$a={{k}}$ ou $b={{k}}$', '$a={{k}}$ et $b={{k}}$', '$a+b={{k}}$', '$a=b$'], 0,
            {1: 'Cette condition demande les deux à la fois : un seul dé suffit.', 2: 'Cette condition parle de la somme des deux dés.', 3: 'Cette condition compte les doubles.'},
            [DEUX, '« Au moins un » veut dire l\'un, l\'autre ou les deux : on relie les deux conditions par « ou ».'], 'Suffit-il d\'un seul dé, ou faut-il les deux ?', [var('k', '2..6')], melanger=True),
        qcm('Une urne contient ${{n}}$ boules : ${{r}}$ rouges, numérotées de $1$ à ${{r}}$, et des vertes. Ce programme simule $1\\,000$ fois deux tirages avec remise. Il doit compter les fois où l\'on tire **deux boules rouges**.'
            + scratch(*TOURS, *AB, *COMPTER, 'dire (compteur)') + COND,
            ['$a<{{eval:r+1}}$ et $b<{{eval:r+1}}$', '$a<{{eval:r+1}}$ ou $b<{{eval:r+1}}$', '$a+b<{{eval:r+1}}$', '$a={{r}}$ et $b={{r}}$'], 0,
            {1: 'Cette condition est vraie dès qu\'une seule boule est rouge.', 2: 'Il faut regarder chaque boule, pas la somme des numéros.', 3: 'Cette condition ne garde qu\'une seule boule rouge : toutes conviennent.'},
            ['Une boule est rouge quand son numéro est strictement plus petit que ${{eval:r+1}}$.', 'Il faut que les deux boules soient rouges : on relie les deux conditions par « et ».'], 'Une seule boule rouge suffit-elle, ou faut-il les deux ?', [var('n', '7..12'), var('r', '3..5')], melanger=True),
        qcm('Ce programme simule le lancer d\'une pièce, puis celui d\'un dé à ${{n}}$ faces. La variable $a$ est le résultat de la pièce, la variable $b$ celui du dé.' + scratch('mettre [a v] à ' + hasard('1', '2'), 'mettre [b v] à ()', 'dire (a) pendant (1) secondes', 'dire (b) pendant (1) secondes') + 'Il faut mettre $b$ à…',
            ['un nombre aléatoire entre $1$ et ${{n}}$', 'un nombre aléatoire entre $1$ et $2$', 'un nombre aléatoire entre $1$ et ${{eval:n+2}}$', 'un nombre aléatoire entre $0$ et ${{n}}$'], 0,
            {1: 'Ce tirage simule une seconde pièce.', 2: 'La pièce et le dé se simulent séparément : on n\'ajoute pas leurs résultats.', 3: 'De zéro à ce nombre, il y a un entier de trop.'},
            ['La pièce est déjà simulée par $a$.', 'Le dé a ${{n}}$ faces de même chance : il faut un nombre aléatoire entre $1$ et ${{n}}$.'], 'Que reste-t-il à simuler, et avec combien de résultats ?', [N4], melanger=True)],
       [{'k': 6}, {'n': 10, 'r': 4}, {'n': 6}], delay=75)

# --- Objectif 17 : de quelle probabilité s'approche la fréquence -------------------------------------------------------------------------------
T17 = 'Scratch : trouver la probabilité dont s\'approche une fréquence, cas %d'
NB = '{{if:k==0|1000|{{if:k==1|5000|10000}}}}'
NBL = '{{if:k==0|1\\,000|{{if:k==1|5\\,000|10\\,000}}}}'
K = var('k', '0..2')
H17 = 'Quand le compteur augmente-t-il ? Cherche la probabilité que cela arrive en un tour.'


def freq(tirages, condition, variables, cases, etapes, conditions=()):
    return variation(DEBUT + scratch('mettre [compteur v] à (0)', 'répéter (%s) fois' % NB, *tirages, 'si <%s> alors' % condition, 'ajouter (1) à [compteur v]', 'fin', 'fin', 'dire ((compteur) / (%s))' % NB)
                     + 'Le nombre que dit ce programme est proche d\'une probabilité. Cette probabilité est $?$.', [K, *variables], cases,
                     ['Le programme fait ${{if:k==0|1\\,000|{{if:k==1|5\\,000|10\\,000}}}}$ tours et dit la **fréquence** des tours où la condition est vraie. Sur autant de tours, elle est proche de la probabilité que la condition soit vraie.'] + etapes, H17, conditions)


def proba(haut, bas):
    return 'La probabilité est $%s%s$.' % (f(haut, bas), simplifiee(haut, bas))


R = ['mettre [résultat v] à ' + hasard('1', '{{n}}')]
BORNE = 'Le signe est strict : la borne ne fait pas augmenter le compteur.'
CONTRAIRE = 'C\'est la probabilité que le compteur n\'augmente pas.'
SEUL = 'Plusieurs entiers font augmenter le compteur : compte-les tous.'
modele('O17a-un-tirage', T17 % 1, 'Un seul tirage à chaque tour.', VARIABLES, '3-051',
       [freq(R, '(résultat) < [{{m}}]', [var('n', '5|6|8|10|12'), var('m', '3..9')],
             [case('{{eval:(m-1)/n}}', [err('{{eval:m/n}}', 'Borne comptée', BORNE), err('{{eval:(n-m+1)/n}}', 'Contraire', CONTRAIRE), err('{{eval:1/n}}', 'Un seul entier', SEUL)])],
             ['Les entiers strictement plus petits que ${{m}}$ vont de $1$ à ${{eval:m-1}}$ compris : il y en a ${{eval:m-1}}$ sur ${{n}}$.', proba('m-1', 'n')], ['m < n', '2*m != n+2', '2*m != n+1']),
        freq(R, '(résultat) > [{{m}}]', [var('n', '5|6|8|10|12'), var('m', '2..9')],
             [case('{{eval:(n-m)/n}}', [err('{{eval:(n-m+1)/n}}', 'Borne comptée', BORNE), err('{{eval:m/n}}', 'Contraire', CONTRAIRE), err('{{eval:1/n}}', 'Un seul entier', SEUL)])],
             ['Les entiers strictement plus grands que ${{m}}$ vont de ${{eval:m+1}}$ à ${{n}}$ compris : il y en a ${{eval:n-m}}$ sur ${{n}}$.', proba('n-m', 'n')], ['m < n-1', '2*m != n', '2*m != n+1']),
        freq(R, '<(résultat) = [1]> ou <(résultat) = [{{n}}]>', [var('n', '5|6|8|10|12')],
             [case('{{eval:2/n}}', [err('{{eval:1/n}}', 'Un seul entier', SEUL), err('{{eval:1/(n*n)}}', 'Probabilités multipliées', 'Il y a un seul tirage à chaque tour : compte les entiers qui conviennent.'), err('{{eval:(n-2)/n}}', 'Contraire', CONTRAIRE)])],
             ['Deux entiers conviennent, $1$ et ${{n}}$, sur ${{n}}$ entiers de même chance.', proba('2', 'n')])],
       [{'k': 0, 'n': 8, 'm': 4}, {'k': 1, 'n': 10, 'm': 7}, {'k': 2, 'n': 6}], delay=90)

CASES = 'Il y a ${{n}}\\times {{n}}={{eval:n*n}}$ couples $(a\\,;\\,b)$ de même chance.'
SOM = 'Tu as additionné les deux nombres de résultats : il faut compter les couples.'
V2 = [var('n', '4|6|8|10')]
modele('O17b-deux-tirages', T17 % 2, 'Deux tirages à chaque tour.', VARIABLES, '3-051',
       [freq(AB, '((a) + (b)) = [{{s}}]', [var('n', '4|6|8'), var('s', '3..15'), var('m', 'eval:min(s-1,2*n+1-s)')],
             [case('{{eval:m/(n*n)}}', [err('{{eval:1/(2*n-1)}}', 'Sommes de même chance', 'Les sommes n\'ont pas toutes la même chance : compte les couples.'), err('{{eval:m/(2*n)}}', 'Total additionné', SOM), err('{{eval:1/(n*n)}}', 'Un seul couple', 'Plusieurs couples donnent cette somme.')])],
             [CASES, 'La somme est égale à ${{s}}$ quand $a$ va de ${{eval:max(1,s-n)}}$ à ${{eval:min(n,s-1)}}$, avec $b$ qui donne ce qui manque. Cela fait ${{m}}$ couples.', proba('m', 'n*n')], ['s < 2*n', 'm > 1'] + distinctes('m*(2*n-1)', 'n*n')),
        freq(AB, '(a) = (b)', V2,
             [case('{{eval:1/n}}', [err('{{eval:1/(n*n)}}', 'Un seul couple', 'Plusieurs couples conviennent : il y a un double pour chaque nombre.'), err('{{eval:2/n}}', 'Deux tirages, deux chances', 'Compte les couples où les deux nombres sont égaux.'), err('{{eval:(n-1)/n}}', 'Contraire', CONTRAIRE)])],
             [CASES, 'Les deux nombres sont égaux dans ${{n}}$ couples, un pour chaque nombre.', proba('n', 'n*n')]),
        freq(AB, '<(a) = [{{j}}]> et <(b) = [{{j}}]>', V2 + [var('j', '1..4')],
             [case('{{eval:1/(n*n)}}', [err('{{eval:1/n}}', 'Un seul tirage', 'C\'est la probabilité pour un seul des deux tirages.'), err('{{eval:2/n}}', 'Probabilités additionnées', 'Il faut les deux à la fois : c\'est plus rare qu\'un seul.'), err('{{eval:1/(2*n)}}', 'Total additionné', SOM)])],
             [CASES, 'Un seul convient, $({{j}}\\,;\\,{{j}})$.', 'La probabilité est ' + '$%s$.' % f('1', 'n*n')]),
        freq(AB, '<(a) = [{{j}}]> ou <(b) = [{{j}}]>', V2 + [var('j', '1..4')],
             [case('{{eval:(2*n-1)/(n*n)}}', [err('{{eval:2/n}}', 'Probabilités additionnées', 'Le couple où les deux nombres conviennent est compté deux fois.'), err('{{eval:1/(n*n)}}', 'Les deux à la fois', 'Un seul des deux nombres suffit.'), err('{{eval:2*(n-1)/(n*n)}}', 'Exactement un', 'Le couple où les deux nombres conviennent compte aussi.')])],
             [CASES, 'Aucun des deux nombres n\'est ${{j}}$ dans ${{eval:n-1}}\\times {{eval:n-1}}={{eval:(n-1)*(n-1)}}$ couples. Il en reste ${{eval:n*n}}-{{eval:(n-1)*(n-1)}}={{eval:2*n-1}}$.', proba('2*n-1', 'n*n')])],
       [{'k': 0, 'n': 6, 's': 5}, {'k': 1, 'n': 6}, {'k': 2, 'n': 6, 'j': 3}, {'k': 0, 'n': 6, 'j': 2}], delay=120)

# --- Objectif 18 : écrire un programme -----------------------------------------------------------------------------------------------------------
T18 = 'Écrire un programme qui simule une expérience aléatoire : cas %d'
NA = 'nombre aléatoire entre %s et %s'


def ecrire(enonce, prog, variables, etapes, hint, conditions=(), essais=None):
    v = variation(enonce + '\n\n```calcul\nniveau: 3e\nattendu: %s\n%s```' % (prog, 'essais: %s\n' % essais if essais else ''), variables, [], etapes, hint, conditions)
    v.pop('blanks', None)
    return v


def sp(vi, jeu, cas):
    return [base.spec(n, vi, [p], 'correct' if ok else 'incorrect', jeu) for n, p, ok in cas]


SI = 'si %s alors [ afficher %s ] sinon [ afficher %s ]'
H18 = 'Commence par le tirage au hasard : entre quels nombres ? Puis demande-toi pour lesquels on affiche $1$.'
modele('O18a-une-epreuve', T18 % 1, 'Une seule épreuve, avec un « si ».', VARIABLES, '3-051',
       [ecrire('Une roue équilibrée a ${{n}}$ secteurs égaux, dont ${{g}}$ sont gagnants. Écris un programme qui simule un tour de roue : il affiche $1$ si on gagne et $0$ si on perd.', SI % (NA % (1, '{{n}}') + ' ≤ {{g}}', 1, 0), [var('n', '5..12'), var('g', '2..5')],
               ['On tire un nombre aléatoire entre $1$ et ${{n}}$ compris : un entier pour chaque secteur', 'On décide que les entiers de $1$ à ${{g}}$ sont gagnants : il y en a bien ${{g}}$', 'Si le nombre est inférieur ou égal à ${{g}}$, alors on affiche $1$, sinon on affiche $0$'], H18, ['g < n-1', '2*g != n']),
        ecrire('Une joueuse de basket réussit un lancer franc avec la probabilité $0{,}{{p}}$. Écris un programme qui simule un lancer : il affiche $1$ si elle réussit et $0$ si elle rate.', SI % (NA % (1, 10) + ' ≤ {{p}}', 1, 0), [var('p', '3|4|6|7|8')],
               ['$0{,}{{p}}$, c\'est ${{p}}$ chances sur $10$ : on tire un nombre aléatoire entre $1$ et $10$', 'On décide que les entiers de $1$ à ${{p}}$ sont réussis', 'Si le nombre est inférieur ou égal à ${{p}}$, alors on affiche $1$, sinon on affiche $0$'], 'Écris la probabilité comme une fraction de dénominateur dix. Entre quels nombres faut-il tirer ?'),
        ecrire('Une urne contient ${{r}}$ boules rouges, ${{v}}$ vertes et ${{b}}$ bleues. Écris un programme qui simule le tirage d\'une boule : il affiche $1$ pour une rouge, $2$ pour une verte et $3$ pour une bleue.',
               'mettre x à ' + NA % (1, '{{eval:r+v+b}}') + ' ; si x ≤ {{r}} alors [ afficher 1 ] sinon [ si x ≤ {{eval:r+v}} alors [ afficher 2 ] sinon [ afficher 3 ] ]', [var('r', '1..4'), var('v', '1..4'), var('b', '1..4')],
               ['Il y a ${{eval:r+v+b}}$ boules : on range dans une variable $x$ un nombre aléatoire entre $1$ et ${{eval:r+v+b}}$', 'Si $x$ est inférieur ou égal à ${{r}}$, alors on affiche $1$', 'Sinon, si $x$ est inférieur ou égal à ${{eval:r+v}}$, alors on affiche $2$, sinon on affiche $3$'],
               'Range d\'abord le nombre tiré dans une variable : tu auras besoin de le comparer deux fois.', ['r != v', 'v != b'])],
       [{'n': 8, 'g': 3}, {'p': 7}, {'r': 3, 'v': 2, 'b': 4}], delay=180,
       specs=sp(0, {'n': 8, 'g': 3}, [('référence', SI % (NA % (1, 8) + ' ≤ 3', 1, 0), True), ('avec une variable', 'mettre x à ' + NA % (1, 8) + ' ; ' + SI % ('x < 4', 1, 0), True), ('par les perdants', SI % (NA % (1, 8) + ' > 3', 0, 1), True),
                                      ('borne oubliée', SI % (NA % (1, 8) + ' < 3', 1, 0), False), ('une chance sur deux', 'afficher ' + NA % (0, 1), False), ('un seul gagnant', SI % (NA % (1, 8) + ' = 3', 1, 0), False)])
       + sp(1, {'p': 7}, [('référence', SI % (NA % (1, 10) + ' ≤ 7', 1, 0), True), ('sur cent', SI % (NA % (1, 100) + ' ≤ 70', 1, 0), True), ('de 0 à 10', SI % (NA % (0, 10) + ' ≤ 7', 1, 0), False)])
       + sp(2, {'r': 3, 'v': 2, 'b': 4}, [('référence', 'mettre x à ' + NA % (1, 9) + ' ; si x ≤ 3 alors [ afficher 1 ] sinon [ si x ≤ 5 alors [ afficher 2 ] sinon [ afficher 3 ] ]', True), ('trois couleurs de même chance', 'afficher ' + NA % (1, 3), False),
                                          ('un second tirage', 'si ' + NA % (1, 9) + ' ≤ 3 alors [ afficher 1 ] sinon [ si ' + NA % (1, 9) + ' ≤ 5 alors [ afficher 2 ] sinon [ afficher 3 ] ]', False)]))

H2 = 'Il y a deux épreuves : il faut deux tirages au hasard. Que fait-on ensuite des deux nombres ?'
modele('O18b-deux-epreuves', T18 % 2, 'Deux épreuves : somme, nombre de Pile, double.', VARIABLES, '3-051',
       [ecrire('Écris un programme qui simule le lancer de deux dés équilibrés à ${{n}}$ faces, numérotées de $1$ à ${{n}}$, et qui affiche la somme des deux nombres.', 'afficher ' + NA % (1, '{{n}}') + ' + ' + NA % (1, '{{n}}'), [var('n', '4|6|8|10|12')],
               ['Il y a deux dés : il faut deux nombres aléatoires entre $1$ et ${{n}}$', 'On affiche leur somme', 'Un seul nombre aléatoire entre $2$ et ${{eval:2*n}}$ ne convient pas : toutes les sommes auraient la même chance'], H2),
        ecrire('On lance deux pièces équilibrées. Écris un programme qui simule cette expérience et qui affiche le nombre de Pile obtenus.', 'afficher ' + NA % (0, 1) + ' + ' + NA % (0, 1), [],
               ['Chaque pièce se simule par un nombre aléatoire entre $0$ et $1$, où $1$ veut dire Pile', 'On affiche la somme des deux nombres : c\'est le nombre de Pile', 'Un seul nombre aléatoire entre $0$ et $2$ ne convient pas : obtenir un seul Pile est plus fréquent que d\'en obtenir deux'], H2),
        ecrire('On lance deux dés équilibrés à ${{n}}$ faces, numérotées de $1$ à ${{n}}$. Écris un programme qui simule cette expérience : il affiche $1$ si les deux dés donnent le même nombre, et $0$ sinon.', SI % (NA % (1, '{{n}}') + ' = ' + NA % (1, '{{n}}'), 1, 0), [var('n', '4|6|8|10|12')],
               ['Il y a deux dés : il faut deux nombres aléatoires entre $1$ et ${{n}}$', 'Si les deux nombres sont égaux, alors on affiche $1$, sinon on affiche $0$'], H2)],
       [{'n': 6}, {}, {'n': 6}], delay=180,
       specs=sp(0, {'n': 6}, [('référence', 'afficher ' + NA % (1, 6) + ' + ' + NA % (1, 6), True), ('avec deux variables', 'mettre a à ' + NA % (1, 6) + ' ; mettre b à ' + NA % (1, 6) + ' ; afficher b + a', True), ('un seul tirage', 'afficher ' + NA % (2, 12), False), ('un dé doublé', 'afficher ' + NA % (1, 6) + ' × 2', False)])
       + sp(1, {}, [('référence', 'afficher ' + NA % (0, 1) + ' + ' + NA % (0, 1), True), ('avec 1 et 2', 'afficher ' + NA % (1, 2) + ' + ' + NA % (1, 2) + ' − 2', True), ('un seul tirage', 'afficher ' + NA % (0, 2), False)])
       + sp(2, {'n': 6}, [('référence', SI % (NA % (1, 6) + ' = ' + NA % (1, 6), 1, 0), True), ('une chance sur six', SI % (NA % (1, 6) + ' = 1', 1, 0), True), ('inversé', SI % (NA % (1, 6) + ' = ' + NA % (1, 6), 0, 1), False)]))

BOUCLE = 'répéter nombre [ si %s alors [ ajouter 1 à compteur ] ] ; afficher compteur'
H3 = 'Il faut une variable qui compte, et une répétition. Que fait-on à chaque tour ? Que fait-on une seule fois, à la fin ?'
FIN = 'Après la répétition, on affiche **compteur**'


def compter(enonce, quoi, cond, variables, tirage, conditions=()):
    return ecrire(enonce + ' Le nombre choisi est le nombre ' + quoi, BOUCLE % cond, variables, ['On crée une variable **compteur**, qui part de $0$', 'On répète **nombre** fois la même expérience', tirage, FIN], H3, conditions, '1 ; 2')


modele('O18c-compter', T18 % 3, 'Compter combien de fois un évènement se réalise, le nombre d\'essais étant choisi.', VARIABLES, '3-051',
       [compter('Écris un programme qui simule plusieurs lancers d\'un dé équilibré à ${{n}}$ faces, numérotées de $1$ à ${{n}}$, et qui affiche combien de fois le ${{k}}$ est sorti.', 'de lancers.', NA % (1, '{{n}}') + ' = {{k}}', [var('n', '4|6|8|10'), var('k', '1..10')],
                'À chaque tour, si un nombre aléatoire entre $1$ et ${{n}}$ est égal à ${{k}}$, alors on ajoute $1$ à **compteur**', ['k <= n']),
        compter('Une roue équilibrée a ${{n}}$ secteurs égaux, dont ${{g}}$ sont gagnants. Écris un programme qui simule plusieurs parties et qui affiche le nombre de parties gagnées.', 'de parties.', NA % (1, '{{n}}') + ' ≤ {{g}}', [var('n', '5..12'), var('g', '2..5')],
                'À chaque tour, si un nombre aléatoire entre $1$ et ${{n}}$ est inférieur ou égal à ${{g}}$, alors on ajoute $1$ à **compteur**', ['g < n-1', '2*g != n']),
        compter('Écris un programme qui simule plusieurs lancers de **deux** dés équilibrés à six faces et qui affiche combien de fois la somme des deux dés est égale à ${{s}}$.', 'de lancers.', NA % (1, 6) + ' + ' + NA % (1, 6) + ' = {{s}}', [var('s', '4..10')],
                'À chaque tour, si la somme de deux nombres aléatoires entre $1$ et $6$ est égale à ${{s}}$, alors on ajoute $1$ à **compteur**')],
       [{'n': 6, 'k': 6}, {'n': 8, 'g': 3}, {'s': 7}], delay=240,
       specs=sp(0, {'n': 6, 'k': 6}, [('référence', BOUCLE % (NA % (1, 6) + ' = 6'), True), ('compteur mis à 0 d\'abord', 'mettre c à 0 ; répéter nombre [ si ' + NA % (1, 6) + ' = 6 alors [ ajouter 1 à c ] ] ; afficher c', True),
                                      ('affiché à chaque tour', 'répéter nombre [ si ' + NA % (1, 6) + ' = 6 alors [ ajouter 1 à compteur ] ; afficher compteur ]', False), ('tiré une seule fois', 'mettre x à ' + NA % (1, 6) + ' ; ' + BOUCLE % 'x = 6', False)])
       + sp(1, {'n': 8, 'g': 3}, [('référence', BOUCLE % (NA % (1, 8) + ' ≤ 3'), True), ('un seul gagnant', BOUCLE % (NA % (1, 8) + ' = 3'), False)])
       + sp(2, {'s': 7}, [('référence', BOUCLE % (NA % (1, 6) + ' + ' + NA % (1, 6) + ' = 7'), True), ('un seul tirage', BOUCLE % (NA % (2, 12) + ' = 7'), False)]))
