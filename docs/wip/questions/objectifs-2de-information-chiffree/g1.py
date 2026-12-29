"""Écrit les 16 modèles neufs du groupe « Proportions » (objectifs 1 à 6), 2de.

Usage : python3 docs/wip/questions/objectifs-2de-information-chiffree/g1.py scripts/questions/2de-objectifs-information-chiffree-proportions
"""
import sys

from commun import EFFECTIFS, FORMES, G, POURCENT, arrondi, case, distinctes, err, groupe, qcm, var, variation

modele = groupe(sys.argv[1], POURCENT, G)

# --- Objectif 1 : écrire une proportion sous une autre forme ---------------------------------------------------
H1A = 'Un pourcentage est un nombre de centièmes : combien y a-t-il de centièmes dans ce nombre ?'
RECOPIE = 'Tu as recopié le nombre : le signe « pour cent » veut dire « divisé par cent ».'
RANG = 'La virgule n\'a pas avancé du bon nombre de rangs : passer en pourcentage, c\'est multiplier par cent.'


def vers_pourcent(ecrit, juste, faux, variables, conditions=None):
    return variation(f'$$ {ecrit}=?\\,\\% $$', variables,
                     [case(juste, [err(faux, 'Virgule mal décalée', RANG), err(ecrit, 'Nombre recopié', RECOPIE)])],
                     ['Un pourcentage est une proportion écrite sur $100$ : on multiplie par $100$.', f'$$ {ecrit}=\\dfrac{{ {juste} }}{{100}}={juste}\\,\\% $$'], H1A, conditions)


modele('O1a-decimal-pourcentage', 'Écrire une proportion en pourcentage : cas 1', 'D\'un nombre décimal à un pourcentage.', '2-501',
       [vers_pourcent('{{eval:m/100;d}}', '{{m}}', '{{eval:10*m}}', [var('m', '1..9')]),
        vers_pourcent('{{eval:m/1000;d}}', '{{eval:m/10;d}}', '{{m}}', [var('m', '101..995')], ['mod(m,10) != 0']),
        vers_pourcent('{{eval:m/10;d}}', '{{eval:10*m}}', '{{m}}', [var('m', '1..9')])],
       [{'m': 7}, {'m': 375}, {'m': 4}], consigne='Complète.', noeud=FORMES, delay=30)

H1B = '« Pour cent » veut dire « divisé par cent » : de combien de rangs la virgule recule-t-elle ?'


def vers_decimal(ecrit, juste, faux, variables, conditions=None):
    return variation(f'$$ {ecrit}\\,\\%=? $$', variables,
                     [case(juste, [err(faux, 'Virgule mal décalée', 'La virgule n\'a pas reculé du bon nombre de rangs : on divise par cent, donc de deux rangs.'), err(ecrit, 'Nombre recopié', RECOPIE)])],
                     ['Un pourcentage se lit « sur cent » : on divise par $100$.', f'$$ {ecrit}\\,\\%=\\dfrac{{ {ecrit} }}{{100}}={juste} $$'], H1B, conditions)


modele('O1b-pourcentage-decimal', 'Écrire un pourcentage sous une autre forme : cas 1', 'D\'un pourcentage à un nombre décimal, petits pourcentages compris.', '2-501',
       [vers_decimal('{{m}}', '{{eval:m/100;d}}', '{{eval:m/10;d}}', [var('m', '1..9')]),
        vers_decimal('{{eval:m/10;d}}', '{{eval:m/1000;d}}', '{{eval:m/100;d}}', [var('m', '1..9')]),
        vers_decimal('{{eval:m/10;d}}', '{{eval:m/1000;d}}', '{{eval:m/100;d}}', [var('m', '101..989')], ['mod(m,10) != 0'])],
       [{'m': 4}, {'m': 5}, {'m': 125}], consigne='Donne l\'écriture décimale.', noeud=FORMES, delay=30)

H1C = 'Écris la fraction avec le dénominateur $100$, ou calcule d\'abord son écriture décimale.'


def fraction_pourcent(denominateurs, numerateurs):
    j = '100*a/b'
    return variation('$$ \\dfrac{ {{a}} }{ {{b}} }=?\\,\\% $$', [var('b', denominateurs), var('a', numerateurs)],
                     [case('{{eval:100*a/b;d}}', [err('{{a}}', 'Numérateur recopié', 'Tu as recopié le numérateur : il compte des parts, pas des centièmes.'),
                                                 err('{{eval:a/b;d}}', 'Écriture décimale', 'C\'est l\'écriture décimale de la fraction : il reste à la passer en pourcentage.'),
                                                 err('{{eval:a+b/10;d}}', 'Barre lue comme une virgule', 'La barre de fraction n\'est pas une virgule : c\'est une division.')])],
                     ['On calcule l\'écriture décimale, puis on multiplie par $100$.', '$$ \\dfrac{ {{a}} }{ {{b}} }={{eval:a/b;d}}={{eval:100*a/b;d}}\\,\\% $$'],
                     H1C, ['a < b', 'gcd(a,b) == 1'] + distinctes(j, 'a+b/10'))


modele('O1c-fraction-pourcentage', 'Écrire une proportion en pourcentage : cas 2', 'D\'une fraction à un pourcentage.', '2-501',
       [fraction_pourcent('4|5|20|25|50', '1..23'), fraction_pourcent('8|40', '1..23')],
       [{'a': 3, 'b': 5}, {'a': 3, 'b': 8}], consigne='Complète.', noeud=FORMES, delay=45)

H1D = 'Écris d\'abord le pourcentage comme une fraction de dénominateur $100$, puis simplifie.'
modele('O1d-pourcentage-fraction', 'Écrire un pourcentage sous une autre forme : cas 2', 'D\'un pourcentage à une fraction irréductible.', '2-501',
       [variation('$$ {{p}}\\,\\%=? $$', [var('p', '4|5|8|12|15|16|24|28|35|36|45|48|55|64|65|72|80|84|85|95'), var('g', 'eval:gcd(p,100)'), var('u', 'eval:p/g'), var('v', 'eval:100/g')],
                  [case('\\dfrac{ {{u}} }{ {{v}} }', [err('\\dfrac{1}{ {{p}} }', 'Un sur le pourcentage', 'Le nombre du pourcentage est un numérateur : le dénominateur est cent.'),
                                                     err('\\dfrac{ {{p}} }{10}', 'Dénominateur dix', '« Pour cent » veut dire « sur cent », pas « sur dix ».')], {'pattern': '{{u}}/{{v}}'})],
                  ['$$ {{p}}\\,\\%=\\dfrac{ {{p}} }{100}=\\dfrac{ {{u}}\\times{{g}} }{ {{v}}\\times{{g}} }=\\dfrac{ {{u}} }{ {{v}} } $$'], H1D),
        variation('$$ {{eval:p/10;d}}\\,\\%=? $$', [var('p', '25|75|125|175|225|375|425|625|675|875'), var('g', 'eval:gcd(p,1000)'), var('u', 'eval:p/g'), var('v', 'eval:1000/g')],
                  [case('\\dfrac{ {{u}} }{ {{v}} }', [err('\\dfrac{ {{p}} }{100}', 'Virgule oubliée', 'Tu as supprimé la virgule sans changer le dénominateur : multiplie aussi le dénominateur par dix.'),
                                                     err('\\dfrac{ {{p}} }{10}', 'Pourcentage oublié', 'Tu as écrit le nombre sans tenir compte du signe « pour cent » : il reste à diviser par cent.')], {'pattern': '{{u}}/{{v}}'})],
                  ['On multiplie le numérateur et le dénominateur par $10$, puis on simplifie.', '$$ {{eval:p/10;d}}\\,\\%=\\dfrac{ {{p}} }{1\\,000}=\\dfrac{ {{u}} }{ {{v}} } $$'],
                  'Écris le pourcentage sur $100$, puis multiplie le numérateur et le dénominateur par $10$ pour ne plus avoir de virgule.')],
       [{'p': 35}, {'p': 125}], consigne='Donne le résultat sous la forme d\'une fraction irréductible.', noeud=FORMES, delay=45)

# --- Objectif 2 : calculer une proportion -------------------------------------------------------------------------
INVERSE = 'Tu as divisé le tout par la partie : c\'est l\'inverse.'


def part_arrondie(texte, variables, unite, conditions):
    f = 10 ** unite
    q = 'round(%d*k/N)' % (100 * f)
    r = '{{eval:%s%s;d}}' % (q, '/%d' % f if f > 1 else '')
    return variation(texte, variables + [var('q', 'eval:%d*k/N' % (100 * f))],
                     [arrondi(r, unite, [err('{{eval:round(100*N/k)}}', 'Division inversée', INVERSE),
                                         err('{{eval:100-%s%s;d}}' % (q, '/%d' % f if f > 1 else ''), 'Pourcentage des autres', 'Tu as donné le pourcentage des autres : relis la phrase à compléter.'), err('{{k}}', 'Effectif recopié', 'Tu as recopié un effectif : on cherche ce qu\'il représente sur cent.')])],
                     ['Proportion $=\\dfrac{\\text{partie}}{\\text{tout}}=\\dfrac{ {{k}} }{ {{N}} }\\approx{{eval:round(100000*k/N)/100000;d}}$.', f'En pourcentage, arrondi {"au dixième" if unite else "à l’unité"} : ${r}\\,\\%$.'.replace('’', '\'')],
                     'Divise la partie par le tout, passe en pourcentage, et n\'arrondis qu\'à la fin.', conditions + ['mod(%d*k,N) != 0' % (100 * f), 'abs(q-floor(q)-0.5) > 0.05'])


modele('O2a-partie-sur-tout', 'Calculer une proportion en pourcentage : cas 1', 'Partie et tout donnés, résultat arrondi.', '2-375',
       [part_arrondie('Un lycée compte ${{N}}$ élèves, dont ${{k}}$ internes.\n\nLes internes représentent environ $?\\,\\%$ des élèves (arrondis à l\'unité).', [var('N', '600..1400'), var('k', '60..450')], 0, ['k < 0.45*N']),
        part_arrondie('Sur ${{N}}$ paquets livrés par une entreprise, ${{k}}$ sont arrivés en retard.\n\nLa proportion de paquets en retard est d\'environ $?\\,\\%$ (arrondis au dixième).', [var('N', '1500..6000'), var('k', '40..400')], 1, ['k < 0.2*N'])],
       [{'N': 900, 'k': 250}, {'N': 3000, 'k': 125}], noeud=EFFECTIFS, delay=60)

TOTAL = 'Tu as divisé une partie par l\'autre partie : calcule d\'abord le total.'
AUTRES = 'C\'est le pourcentage de l\'autre partie : relis la phrase à compléter.'


def sans_total(texte, quoi):
    return variation(texte, [var('T', '20|25|50'), var('a', '6..35'), var('b', 'eval:T-a')],
                     [case('{{eval:100*a/T;d}}', [err('\\dfrac{ {{eval:100*a}} }{ {{b}} }', 'Partie sur partie', TOTAL), err('{{eval:100*b/T;d}}', 'Autre partie', AUTRES), err('{{a}}', 'Effectif recopié', 'Tu as recopié une quantité : on cherche ce qu\'elle représente sur cent.')])],
                     [f'{quoi} : ${{{{a}}}}+{{{{b}}}}={{{{T}}}}$.', 'La proportion est $\\dfrac{ {{a}} }{ {{T}} }={{eval:a/T;d}}={{eval:100*a/T;d}}\\,\\%$.'], 'La proportion compare une partie au tout. Quel est le tout, ici ?', ['b > 4', 'a != b'])


modele('O2b-tout-a-calculer', 'Calculer une proportion en pourcentage : cas 2', 'Le tout n\'est pas donné.', '2-375',
       [sans_total('Dans une classe, il y a ${{a}}$ filles et ${{b}}$ garçons.\n\nLes filles représentent $?\\,\\%$ de la classe.', 'Nombre d\'élèves de la classe'),
        sans_total('On mélange ${{a}}~\\unit{cL}$ de sirop et ${{b}}~\\unit{cL}$ d\'eau.\n\nLe sirop représente $?\\,\\%$ de la boisson.', 'Volume de la boisson, en centilitres')],
       [{'T': 25, 'a': 11}, {'T': 50, 'a': 15}], noeud=EFFECTIFS, delay=60)

H2C = 'Toutes les parts ensemble font $100\\,\\%$. Écris d\'abord en pourcentage les parts que tu connais.'
P2C = [var('p1', '10|15|20|25|30|35|40'), var('p2', '10|15|20|25|30|35|40')]
modele('O2c-part-du-reste', 'Calculer une proportion en pourcentage : cas 3', 'Part du reste parmi trois catégories.', '2-375',
       [variation('Un club compte ${{N}}$ adhérents : ${{n1}}$ font du judo, ${{n2}}$ du karaté, et les autres de l\'aïkido.\n\nL\'aïkido représente $?\\,\\%$ des adhérents.', [var('m', '4..15'), var('N', 'eval:20*m')] + P2C + [var('n1', 'eval:m*p1/5'), var('n2', 'eval:m*p2/5')],
                  [case('{{eval:100-p1-p2}}', [err('{{eval:p1+p2}}', 'Judo et karaté', 'C\'est la part du judo et du karaté ensemble : on cherche celle des autres.'),
                                              err('{{eval:N-n1-n2}}', 'Effectif', 'C\'est le nombre d\'adhérents qui font de l\'aïkido : on attend un pourcentage.'),
                                              err('{{eval:100-p1}}', 'Karaté oublié', 'Tu n\'as retiré que le judo : retire aussi le karaté.')])],
                  ['Aïkido : ${{N}}-{{n1}}-{{n2}}={{eval:N-n1-n2}}$ adhérents.', 'La proportion est $\\dfrac{ {{eval:N-n1-n2}} }{ {{N}} }={{eval:(100-p1-p2)/100;d}}={{eval:100-p1-p2}}\\,\\%$.'], H2C, ['N != 100', 'p1 != p2'] + distinctes('100-p1-p2', 'p1+p2')),
        variation('Une famille dépense ${{p}}\\,\\%$ de son budget pour le loyer, $\\dfrac{1}{ {{b}} }$ pour l\'alimentation, et le reste pour ses autres dépenses.\n\nLes autres dépenses représentent $?\\,\\%$ du budget.', [var('p', '22..38'), var('b', '4|5|10'), var('f', 'eval:100/b')],
                  [case('{{eval:100-p-f}}', [err('{{eval:p+f}}', 'Loyer et alimentation', 'C\'est la part du loyer et de l\'alimentation ensemble : on cherche celle du reste.'),
                                            err('{{eval:100-p-b}}', 'Dénominateur pris pour un pourcentage', 'Le dénominateur n\'est pas un pourcentage : écris d\'abord la fraction en pourcentage.'),
                                            err('{{eval:100-p}}', 'Alimentation oubliée', 'Tu n\'as retiré que le loyer : retire aussi l\'alimentation.')])],
                  ['Alimentation : $\\dfrac{1}{ {{b}} }={{eval:1/b;d}}={{f}}\\,\\%$.', 'Autres dépenses : $100-{{p}}-{{f}}={{eval:100-p-f}}$, soit ${{eval:100-p-f}}\\,\\%$.'], H2C, distinctes('b', 'f') + distinctes('100-p-f', 'p+f'))],
       [{'m': 9, 'p1': 25, 'p2': 40}, {'p': 30, 'b': 4}], noeud=EFFECTIFS, delay=75)

# --- Objectif 3 : calculer une partie -------------------------------------------------------------------------------
H3 = 'Prendre une proportion d\'une quantité : par quel nombre multiplie-t-on cette quantité ?'
AUTRE = 'Tu as calculé l\'effectif des autres : relis la phrase à compléter.'
PARTIE = 'Un pourcentage n\'est pas un effectif : il se prend sur le tout.'
modele('O3a-la-partie', 'Calculer une partie d\'un tout : cas 1', 'Proportion en pourcentage ou en fraction.', '2-375',
       [variation('Un lycée compte ${{N}}$ élèves ; ${{p}}\\,\\%$ d\'entre eux sont internes.\n\nIl y a $?$ élèves internes.', [var('m', '20..60'), var('N', 'eval:20*m'), var('p', '15|20|25|30|35|40|45'), var('R', 'eval:N*p/100')],
                  [case('{{R}}', [err('{{eval:N-R}}', 'Les autres', AUTRE), err('{{p}}', 'Pourcentage recopié', PARTIE), err('{{eval:N-p}}', 'Pourcentage retiré', PARTIE)])],
                  ['On multiplie le tout par la proportion : ${{N}}\\times\\dfrac{ {{p}} }{100}={{N}}\\times{{eval:p/100;d}}={{R}}$.'], H3),
        variation('Les $\\dfrac{ {{a}} }{ {{b}} }$ des ${{N}}$ spectateurs d\'un match ont un abonnement.\n\n$?$ spectateurs ont un abonnement.', [var('b', '4|5|6|8'), var('a', '2..5'), var('m', '30..90'), var('N', 'eval:b*m'), var('R', 'eval:a*m')],
                  [case('{{R}}', [err('{{eval:N-R}}', 'Les autres', AUTRE), err('{{m}}', 'Numérateur oublié', 'Tu as calculé une seule part : relis le numérateur.'), err('{{eval:N*a}}', 'Dénominateur oublié', 'La partie ne peut pas être plus grande que le tout : utilise aussi le dénominateur.')])],
                  ['On multiplie le tout par la proportion : ${{N}}\\times\\dfrac{ {{a}} }{ {{b}} }={{m}}\\times{{a}}={{R}}$.'], H3, ['a < b', 'gcd(a,b) == 1'] + distinctes('N-R', 'm')),
        variation('Un verger compte ${{N}}$ arbres ; ${{p}}\\,\\%$ d\'entre eux sont malades.\n\nIl y a $?$ arbres malades.', [var('m', '3..12'), var('N', 'eval:100*m'), var('p', '2..9'), var('R', 'eval:m*p')],
                  [case('{{R}}', [err('{{eval:10*R}}', 'Virgule mal placée', 'Écris le pourcentage sous la forme d\'un nombre décimal : il y a des centièmes, pas des dixièmes.'), err('{{eval:N-R}}', 'Les autres', AUTRE), err('{{p}}', 'Pourcentage recopié', PARTIE)])],
                  ['On multiplie le tout par la proportion : ${{N}}\\times\\dfrac{ {{p}} }{100}={{N}}\\times{{eval:p/100;d}}={{R}}$.'], H3)],
       [{'m': 40, 'p': 35}, {'b': 8, 'a': 3, 'm': 40}, {'m': 6, 'p': 4}], noeud=EFFECTIFS, delay=45)

H3B = 'Attention à ce qu\'on cherche : quelle proportion du tout représentent ceux dont parle la dernière phrase ?'
LUI = 'Tu as calculé la partie dont parle l\'énoncé : on cherche le reste.'
modele('O3b-le-reste', 'Calculer une partie d\'un tout : cas 2', 'Ceux qui ne font pas partie de la partie donnée.', '2-375',
       [variation('Un train transporte ${{N}}$ voyageurs ; ${{p}}\\,\\%$ d\'entre eux ont une carte de réduction.\n\n$?$ voyageurs n\'ont pas cette carte.', [var('m', '10..40'), var('N', 'eval:20*m'), var('p', '15|20|25|30|35|40|45|60|65|70'), var('R', 'eval:N*p/100')],
                  [case('{{eval:N-R}}', [err('{{R}}', 'La partie donnée', LUI), err('{{eval:N-p}}', 'Pourcentage retiré', PARTIE), err('{{eval:100-p}}', 'Pourcentage du reste', 'C\'est le pourcentage du reste : on cherche un nombre de voyageurs.')])],
                  ['$100-{{p}}={{eval:100-p}}$ : ${{eval:100-p}}\\,\\%$ des voyageurs n\'ont pas la carte.', '${{N}}\\times{{eval:(100-p)/100;d}}={{eval:N-R}}$.'], H3B),
        variation('Un livre compte ${{N}}$ pages. Léa en a lu les $\\dfrac{ {{a}} }{ {{b}} }$.\n\nIl lui reste $?$ pages à lire.', [var('b', '5|7|8|9'), var('a', '2..6'), var('m', '12..40'), var('N', 'eval:b*m'), var('R', 'eval:a*m')],
                  [case('{{eval:N-R}}', [err('{{R}}', 'La partie donnée', LUI), err('{{m}}', 'Une seule part', 'Tu as calculé une seule part : combien de parts reste-t-il ?')])],
                  ['Il reste $1-\\dfrac{ {{a}} }{ {{b}} }=\\dfrac{ {{eval:b-a}} }{ {{b}} }$ du livre.', '${{N}}\\times\\dfrac{ {{eval:b-a}} }{ {{b}} }={{eval:N-R}}$.'], H3B, ['a < b-1', 'gcd(a,b) == 1'] + distinctes('N-R', 'R'))],
       [{'m': 30, 'p': 35}, {'b': 8, 'a': 3, 'm': 30}], noeud=EFFECTIFS, delay=60)

# --- Objectif 4 : retrouver le tout ---------------------------------------------------------------------------------
H4 = 'Partie $=$ proportion $\\times$ tout. Tu connais la partie et la proportion : quelle opération redonne le tout ?'
MULT = 'Tu as pris une proportion de la partie : le tout doit être plus grand que la partie.'
modele('O4a-partie-connue', 'Retrouver le tout : cas 1', 'La partie et sa proportion sont données.', '2-490',
       [variation('Dans un lycée, ${{k}}$ élèves sont internes, soit ${{p}}\\,\\%$ des élèves.\n\nLe lycée compte $?$ élèves.', [var('m', '20..60'), var('T', 'eval:20*m'), var('p', '5|10|15|20|25|30|35|40'), var('k', 'eval:T*p/100')],
                  [case('{{T}}', [err('{{eval:k*p/100;d}}', 'Pourcentage de la partie', MULT), err('{{eval:T-k}}', 'Les autres', 'C\'est le nombre des autres élèves : ajoute les internes.'), err('{{eval:k+100-p}}', 'Pourcentage ajouté', 'On n\'ajoute pas un pourcentage à un nombre d\'élèves.')])],
                  ['Tout $=\\dfrac{\\text{partie}}{\\text{proportion}}=\\dfrac{ {{k}} }{ {{eval:p/100;d}} }={{T}}$.', 'Vérification : ${{p}}\\,\\%$ de ${{T}}$ font ${{k}}$.'], H4),
        variation('${{k}}$ films d\'une médiathèque sont en anglais, soit les $\\dfrac{ {{a}} }{ {{b}} }$ des films.\n\nLa médiathèque possède $?$ films.', [var('b', '5|7|8|9'), var('a', '2..5'), var('m', '20..60'), var('k', 'eval:a*m'), var('T', 'eval:b*m')],
                  [case('{{T}}', [err('\\dfrac{ {{eval:k*a}} }{ {{b}} }', 'Fraction de la partie', MULT), err('{{eval:k*b}}', 'Numérateur oublié', 'Tu n\'as utilisé que le dénominateur : à combien de parts correspond la partie ?'), err('{{m}}', 'Une seule part', 'Tu as calculé une seule part : combien de parts y a-t-il dans le tout ?')])],
                  ['${{a}}$ parts font ${{k}}$ films, donc une part fait $\\dfrac{ {{k}} }{ {{a}} }={{m}}$ films.', 'Le tout compte ${{b}}$ parts : ${{b}}\\times{{m}}={{T}}$.'], H4, ['a < b', 'gcd(a,b) == 1'])],
       [{'m': 40, 'p': 15}, {'b': 8, 'a': 3, 'm': 40}], delay=60)

H4B = 'La quantité connue n\'est pas celle dont on donne la proportion. Quelle proportion du tout représente-t-elle ?'
MAUVAIS = 'Tu as utilisé la proportion de l\'énoncé, mais elle ne correspond pas à la quantité connue.'
modele('O4b-les-autres', 'Retrouver le tout : cas 2', 'On connaît l\'effectif des autres.', '2-490',
       [variation('Pour un concert, ${{p}}\\,\\%$ des places sont vendues ; il en reste ${{v}}$.\n\nLa salle compte $?$ places.', [var('p', '60|65|70|75|80|85|90'), var('m', '10..60'), var('T', 'eval:20*m'), var('v', 'eval:T*(100-p)/100')],
                  [case('{{T}}', [err('\\dfrac{ {{eval:100*v}} }{ {{p}} }', 'Mauvais pourcentage', MAUVAIS), err('{{eval:T-v}}', 'Places vendues', 'C\'est le nombre de places vendues : on cherche toutes les places.'), err('{{eval:v*p/100;d}}', 'Pourcentage de la partie', MULT)])],
                  ['Les places restantes représentent $100-{{p}}={{eval:100-p}}$, soit ${{eval:100-p}}\\,\\%$ du total.', 'Tout $=\\dfrac{ {{v}} }{ {{eval:(100-p)/100;d}} }={{T}}$.'], H4B),
        variation('Un réservoir était plein. On a utilisé les $\\dfrac{ {{a}} }{ {{b}} }$ de l\'eau ; il reste ${{v}}~\\unit{L}$.\n\nPlein, le réservoir contient $?~\\unit{L}$.', [var('b', '5|7|8|9'), var('a', '2..6'), var('m', '12..60'), var('T', 'eval:b*m'), var('v', 'eval:(b-a)*m')],
                  [case('{{T}}', [err('\\dfrac{ {{eval:v*b}} }{ {{a}} }', 'Mauvaise fraction', MAUVAIS), err('{{eval:a*m}}', 'Eau utilisée', 'C\'est la quantité d\'eau utilisée : on cherche ce que contient le réservoir plein.')])],
                  ['Il reste $1-\\dfrac{ {{a}} }{ {{b}} }=\\dfrac{ {{eval:b-a}} }{ {{b}} }$ de l\'eau.', 'Une part fait $\\dfrac{ {{v}} }{ {{eval:b-a}} }={{m}}$ litres, donc le tout fait ${{b}}\\times{{m}}={{T}}$ litres.'], H4B, ['a < b-1', 'gcd(a,b) == 1', '2*a != b'])],
       [{'p': 85, 'm': 40}, {'b': 8, 'a': 5, 'm': 20}], delay=75)

H4C = 'Le montant donné est une partie du prix de départ : quelle proportion de ce prix représente-t-il ?'
modele('O4c-remise', 'Retrouver le tout : cas 3', 'Montant d\'une remise ou d\'une hausse, et son pourcentage.', '2-490',
       [variation('Un vélo est en solde : la remise de ${{p}}\\,\\%$ est de ${{r}}~\\unit{€}$.\n\nAvant la remise, le vélo coûtait $?~\\unit{€}$.', [var('p', '10|15|20|25|30|40'), var('m', '10..40'), var('T', 'eval:20*m'), var('r', 'eval:T*p/100')],
                  [case('{{T}}', [err('{{eval:T-r}}', 'Prix après la remise', 'C\'est le prix après la remise : on cherche le prix avant.'), err('{{eval:r*p/100;d}}', 'Pourcentage de la remise', 'Tu as pris un pourcentage de la remise : elle est déjà une partie du prix.'), err('\\dfrac{ {{eval:100*r}} }{ {{eval:100-p}} }', 'Remise prise pour le prix soldé', 'La somme donnée est la remise, pas le prix soldé.')])],
                  ['La remise représente ${{p}}\\,\\%$ du prix avant la remise.', 'Prix avant $=\\dfrac{ {{r}} }{ {{eval:p/100;d}} }={{T}}$ euros.'], H4C),
        variation('Un loyer augmente de ${{p}}\\,\\%$, soit ${{r}}~\\unit{€}$ de plus par mois.\n\nAvant la hausse, le loyer était de $?~\\unit{€}$.', [var('p', '2|3|4|5'), var('m', '4..12'), var('T', 'eval:100*m'), var('r', 'eval:m*p')],
                  [case('{{T}}', [err('{{eval:T+r}}', 'Loyer après la hausse', 'C\'est le loyer après la hausse : on cherche le loyer avant.'), err('{{eval:r*p/100;d}}', 'Pourcentage de la hausse', 'Tu as pris un pourcentage de la hausse : elle est déjà une partie du loyer.'), err('{{eval:10*m}}', 'Virgule mal placée', 'Écris le pourcentage sous la forme d\'un nombre décimal : il y a des centièmes, pas des dixièmes.')])],
                  ['La hausse représente ${{p}}\\,\\%$ du loyer avant la hausse.', 'Loyer avant $=\\dfrac{ {{r}} }{ {{eval:p/100;d}} }={{T}}$ euros.'], H4C)],
       [{'p': 15, 'm': 20}, {'p': 3, 'm': 7}], delay=60)

# --- Objectif 5 : comparer des proportions ------------------------------------------------------------------------
H5 = 'Un effectif ne suffit pas : calcule la proportion dans chaque groupe avant de comparer.'
EFF = 'Tu as comparé les effectifs : les deux groupes n\'ont pas la même taille.'


def comparer(texte, options, variables, juste, erreurs, conditions):
    return qcm(texte, options, juste, erreurs, variables,
               ['Groupe A : $\\dfrac{ {{a}} }{ {{A}} }={{eval:a/A;d}}={{pa}}\\,\\%$.', 'Groupe B : $\\dfrac{ {{b}} }{ {{B}} }={{eval:b/B;d}}={{pb}}\\,\\%$.', {0: 'La proportion est la plus grande dans le groupe A.', 1: 'La proportion est la plus grande dans le groupe B.', 2: 'Les deux proportions sont égales.'}[juste]], H5, conditions)


modele('O5a-effectif-et-proportion', 'Comparer la proportion dans deux groupes', 'Le plus grand effectif n\'a pas la plus grande proportion.', '2-375',
       [comparer('Au lycée A, ${{a}}$ élèves sur ${{A}}$ sont internes. Au lycée B, ${{b}}$ élèves sur ${{B}}$ sont internes.\n\nLa proportion d\'internes est la plus grande :', ['au lycée A', 'au lycée B', 'nulle part : elle est la même'],
                 [var('B', '400|500|600'), var('k', '2|3'), var('A', 'eval:k*B'), var('pb', '20..40'), var('pa', '12..35'), var('a', 'eval:A*pa/100'), var('b', 'eval:B*pb/100')], 1, {0: ('Effectifs comparés', EFF), 2: ('Proportions jugées égales', 'Calcule les deux proportions : elles sont différentes.')}, ['pa < pb-2', 'a > b']),
        comparer('La joueuse A marque ${{a}}$ paniers sur ${{A}}$ tirs. La joueuse B marque ${{b}}$ paniers sur ${{B}}$ tirs.\n\nLa plus adroite est :', ['la joueuse A', 'la joueuse B', 'ni l\'une ni l\'autre : elles sont aussi adroites'],
                 [var('A', '20|25|50'), var('k', '2|3|4'), var('B', 'eval:k*A'), var('pa', '44|48|52|56|60|64|68|72|76'), var('pb', '40|44|48|52|56|60|64|68|72'), var('a', 'eval:A*pa/100'), var('b', 'eval:B*pb/100')], 0, {1: ('Effectifs comparés', EFF), 2: ('Proportions jugées égales', 'Calcule les deux proportions : elles sont différentes.')}, ['pb < pa', 'b > a', 'mod(A*pa,100) == 0', 'mod(B*pb,100) == 0']),
        comparer('Dans la ville A, ${{a}}$ personnes interrogées sur ${{A}}$ prennent le bus. Dans la ville B, ${{b}}$ personnes sur ${{B}}$ prennent le bus.\n\nLa proportion de personnes qui prennent le bus est la plus grande :', ['dans la ville A', 'dans la ville B', 'nulle part : elle est la même'],
                 [var('A', '200|300|400'), var('B', '500|600|800'), var('pa', '12..48'), var('pb', 'eval:pa'), var('a', 'eval:A*pa/100'), var('b', 'eval:B*pb/100')], 2, {1: ('Effectifs comparés', EFF), 0: ('Taille des groupes comparée', 'Un groupe plus petit n\'a pas forcément une plus grande proportion : calcule-la.')}, None)],
       [{'B': 500, 'k': 2, 'pb': 30, 'pa': 22}, {'A': 25, 'k': 2, 'pa': 60, 'pb': 48}, {'A': 300, 'B': 500, 'pa': 24}], noeud=EFFECTIFS, delay=75)

# --- Objectif 6 : pourcentage de pourcentage ------------------------------------------------------------------------
H6 = 'Le second pourcentage se prend sur une partie, pas sur le tout. Essaie avec un tout de $100$ ou de $1\\,000$.'
SOMME = 'On n\'additionne pas ces deux pourcentages : ils ne portent pas sur le même ensemble.'
SECOND = 'Tu as recopié la proportion dans la partie : on cherche la proportion dans le tout.'
P1, P2 = var('p1', '20|30|40|50|60|70|80'), var('p2', '15|20|25|30|35|40|45|60|70')
modele('O6a-proportion-dans-le-tout', 'Calculer un pourcentage de pourcentage : cas 1', 'Proportion d\'une partie de partie dans le tout.', '2-376',
       [variation('Dans une médiathèque, ${{p1}}\\,\\%$ des livres sont des romans, et ${{p2}}\\,\\%$ des romans sont policiers.\n\nLes romans policiers représentent $?\\,\\%$ des livres.', [P1, P2],
                  [case('{{eval:p1*p2/100;d}}', [err('{{eval:p1+p2}}', 'Pourcentages additionnés', SOMME), err('{{p2}}', 'Second pourcentage recopié', SECOND), err('{{eval:p1*p2}}', 'Division par cent oubliée', 'Une partie ne peut pas dépasser le tout : multiplie les proportions, pas les nombres de pour cent.')])],
                  ['On multiplie les proportions : ${{eval:p1/100;d}}\\times{{eval:p2/100;d}}={{eval:p1*p2/10000;d}}$, soit ${{eval:p1*p2/100;d}}\\,\\%$.'], H6),
        variation('Le quart des salariés d\'une entreprise sont des cadres, et ${{p2}}\\,\\%$ des cadres travaillent à temps partiel.\n\nLes cadres à temps partiel représentent $?\\,\\%$ des salariés.', [var('p2', '12|16|20|24|28|32|36|40|44|48')],
                  [case('{{eval:p2/4}}', [err('{{eval:25+p2}}', 'Pourcentages additionnés', SOMME), err('{{p2}}', 'Second pourcentage recopié', SECOND), err('{{eval:4*p2}}', 'Division inversée', 'Prendre le quart, c\'est diviser par quatre, pas multiplier.')])],
                  ['On prend le quart de ${{p2}}\\,\\%$ : ${{eval:p2/100;d}}\\div4={{eval:p2/400;d}}$, soit ${{eval:p2/4}}\\,\\%$.'], H6)],
       [{'p1': 40, 'p2': 30}, {'p2': 24}], delay=60)

H6B = 'Proportion dans le tout $=$ première proportion $\\times$ seconde proportion. Laquelle des trois cherches-tu ?'
MULT6 = 'Tu as multiplié les deux proportions données : l\'une d\'elles est déjà le produit.'
SOUS = 'On ne soustrait pas ces pourcentages : la proportion dans le tout est un produit.'
modele('O6b-proportion-a-retrouver', 'Calculer un pourcentage de pourcentage : cas 2', 'L\'une des deux proportions est à retrouver.', '2-376',
       [variation('Dans un lycée, ${{p1}}\\,\\%$ des élèves sont en seconde, et les élèves de seconde internes représentent ${{eval:p1*p2/100;d}}\\,\\%$ des élèves du lycée.\n\nParmi les élèves de seconde, $?\\,\\%$ sont internes.', [var('p1', '20|40|50|60'), var('p2', '10|15|20|25|30|35|40|45')],
                  [case('{{p2}}', [err('{{eval:p1*p1*p2/10000;d}}', 'Proportions multipliées', MULT6), err('{{eval:p1-p1*p2/100;d}}', 'Pourcentages soustraits', SOUS), err('{{eval:p1*p2/100;d}}', 'Pourcentage recopié', 'Ce pourcentage est pris sur tous les élèves du lycée : on cherche celui pris sur les élèves de seconde.')])],
                  ['On cherche $p$ tel que ${{eval:p1/100;d}}\\times p={{eval:p1*p2/10000;d}}$.', '$p=\\dfrac{ {{eval:p1*p2/10000;d}} }{ {{eval:p1/100;d}} }={{eval:p2/100;d}}$, soit ${{p2}}\\,\\%$.'], H6B),
        variation('Dans un club, ${{p2}}\\,\\%$ des mineurs font de la natation, et les mineurs qui font de la natation représentent ${{eval:p1*p2/100;d}}\\,\\%$ de tous les adhérents.\n\nLes mineurs représentent $?\\,\\%$ des adhérents.', [var('p1', '15|25|30|35|40|45|60|70'), var('p2', '20|40|50|80')],
                  [case('{{p1}}', [err('{{eval:p1*p2*p2/10000;d}}', 'Proportions multipliées', MULT6), err('{{eval:p2-p1*p2/100;d}}', 'Pourcentages soustraits', SOUS), err('{{eval:p2+p1*p2/100;d}}', 'Pourcentages additionnés', SOMME)])],
                  ['On cherche $p$ tel que $p\\times{{eval:p2/100;d}}={{eval:p1*p2/10000;d}}$.', '$p=\\dfrac{ {{eval:p1*p2/10000;d}} }{ {{eval:p2/100;d}} }={{eval:p1/100;d}}$, soit ${{p1}}\\,\\%$.'], H6B)],
       [{'p1': 40, 'p2': 15}, {'p1': 30, 'p2': 40}], delay=75)

H6C = 'Calcule d\'abord l\'effectif de la première partie : c\'est sur lui que se prend le second pourcentage.'
N6 = var('N', '500|600|800|1200|1500|2000|2400|3000')
E6 = ['mod(N*p1,100) == 0', 'mod(N*p1*p2,10000) == 0']
modele('O6c-effectif', 'Calculer un pourcentage de pourcentage : cas 3', 'Effectif d\'une partie de partie.', '2-376',
       [variation('Un festival accueille ${{N}}$ spectateurs. ${{p1}}\\,\\%$ d\'entre eux viennent en train, et ${{p2}}\\,\\%$ de ceux-ci ont moins de $25$ ans.\n\n$?$ spectateurs de moins de $25$ ans viennent en train.', [N6, P1, P2, var('E', 'eval:N*p1/100')],
                  [case('{{eval:E*p2/100}}', [err('{{E}}', 'Second pourcentage oublié', 'C\'est le nombre de tous ceux qui viennent en train : prends encore le second pourcentage.'), err('{{eval:N*p2/100}}', 'Premier pourcentage oublié', 'Le second pourcentage se prend sur ceux qui viennent en train, pas sur tous les spectateurs.'), err('{{eval:N*(p1+p2)/100}}', 'Pourcentages additionnés', SOMME)])],
                  ['Venus en train : ${{N}}\\times{{eval:p1/100;d}}={{E}}$.', 'Parmi eux, moins de $25$ ans : ${{E}}\\times{{eval:p2/100;d}}={{eval:E*p2/100}}$.'], H6C, E6 + distinctes('p1', 'p2')),
        variation('Un musée a reçu ${{N}}$ visiteurs. ${{p1}}\\,\\%$ d\'entre eux sont des enfants, et ${{p2}}\\,\\%$ des enfants sont entrés gratuitement.\n\n$?$ enfants ont payé leur entrée.', [N6, P1, P2, var('E', 'eval:N*p1/100')],
                  [case('{{eval:E*(100-p2)/100}}', [err('{{eval:E*p2/100}}', 'Enfants entrés gratuitement', 'C\'est le nombre d\'enfants entrés gratuitement : on cherche les autres.'), err('{{eval:N*(100-p2)/100}}', 'Premier pourcentage oublié', 'Le second pourcentage se prend sur les enfants, pas sur tous les visiteurs.'), err('{{E}}', 'Tous les enfants', 'C\'est le nombre de tous les enfants : retire ceux qui sont entrés gratuitement.')])],
                  ['Enfants : ${{N}}\\times{{eval:p1/100;d}}={{E}}$.', '$100-{{p2}}={{eval:100-p2}}$ : ${{eval:100-p2}}\\,\\%$ des enfants ont payé.', '${{E}}\\times{{eval:(100-p2)/100;d}}={{eval:E*(100-p2)/100}}$.'], H6C, E6)],
       [{'N': 1200, 'p1': 40, 'p2': 25}, {'N': 2000, 'p1': 30, 'p2': 35}], delay=75)
