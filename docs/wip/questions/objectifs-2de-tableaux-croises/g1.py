"""Écrit les 6 modèles neufs du groupe « Le tableau croisé » (objectifs 2, 5 et 6), 2de.

Paquets validés par David le 2026-12-30 : docs/wip/objectifs-2de-tableaux-croises-progress.md. Le titre ne dit pas le cas.

Usage : python3 docs/wip/questions/objectifs-2de-tableaux-croises/g1.py scripts/questions/2de-objectifs-tableaux-croises-effectifs
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

from objectifs_ajustement_commun import EFFECTIFS, croise, ev, gras, ouvrir, poser, rep  # noqa: E402

modele = ouvrir(sys.argv[1], EFFECTIFS, ('2',))

# --- Objectif 2 : et, ou, non --------------------------------------------------------------------------------------------
T2 = 'Compter avec « et », « ou », « non » : cas %d'
SIX = [(n, '8..60') for n in ('a1', 'a2', 'a3', 'b1', 'b2', 'b3')]
CASES = [['{{a1}}', '{{a2}}', '{{a3}}'], ['{{b1}}', '{{b2}}', '{{b3}}']]
TA, TB, TOUT = 'a1+a2+a3', 'b1+b2+b3', 'a1+a2+a3+b1+b2+b3'
# A : première ligne ; C : troisième colonne
LYCEE = dict(intro="Le tableau donne la répartition des élèves d'un lycée selon leur sexe et leur façon de venir.", li=['Filles', 'Garçons'],
             co=['À pied', 'Vélo', 'Bus'], coin='Sexe \\ Trajet', A='les filles', nonA='les garçons', nonC='tous les élèves qui ne viennent pas en bus',
             AC='les filles qui viennent en bus',
             ou="d'élèves qui sont des filles **ou** qui viennent en bus", et="d'élèves qui sont des filles **et** qui ne viennent **pas** en bus",
             ni="d'élèves qui ne sont **ni** des filles, **ni** des élèves qui viennent en bus")
CLUB = dict(intro="Le tableau donne la répartition des adhérents d'un club selon leur âge et leur sport.", li=['Juniors', 'Adultes'],
            co=['Judo', 'Danse', 'Golf'], coin='Âge \\ Sport', A='les juniors', nonA='les adultes', nonC='tous les adhérents qui ne font pas de golf',
            AC='les juniors qui font du golf',
            ou="d'adhérents qui sont juniors **ou** qui font du golf", et="d'adhérents qui sont juniors **et** qui ne font **pas** de golf",
            ni="d'adhérents qui ne sont **ni** juniors, **ni** inscrits au golf")
VACANCES = dict(intro="Le tableau donne la répartition des clients d'une agence de voyages selon leur âge et leur destination.", li=['Moins de 30 ans', '30 ans et plus'],
                co=['Mer', 'Ville', 'Montagne'], coin='Âge', A='les moins de 30 ans', nonA='les 30 ans et plus', nonC='tous les clients qui ne partent pas à la montagne',
                AC='les moins de 30 ans qui partent à la montagne',
                ou='de clients qui ont moins de 30 ans **ou** qui partent à la montagne', et='de clients qui ont moins de 30 ans **et** qui ne partent **pas** à la montagne',
                ni="de clients qui ne sont **ni** âgés de moins de 30 ans, **ni** partis à la montagne")
TROIS = [LYCEE, CLUB, VACANCES]


def enonce(c, phrase):
    return f'{c["intro"]}\n\n{croise(c["li"], c["co"], CASES, c["coin"])}\n\nLe nombre {phrase} est $?$.'


def ou(c):
    return poser(enonce(c, c['ou']), SIX,
                 [rep(f'{TA}+b3', (f'{TA}+a3+b3', 'Case commune comptée deux fois', f'Tu as additionné les deux totaux : {c["AC"]} sont comptés deux fois.'.replace('filles qui viennent en bus sont comptés', 'filles qui viennent en bus sont comptées')),
                      ('a3', 'ET au lieu de OU', f'Tu as compté seulement {c["AC"]} : « ou » compte aussi ceux qui vérifient une seule des deux conditions.'),
                      ('a1+a2+b3', 'OU exclusif', f'Tu as oublié {c["AC"]} : « ou » compte aussi ceux qui vérifient les deux conditions.'))],
                 [f'On prend toute la ligne « {c["li"][0]} », puis les autres cases de la colonne « {c["co"][2]} ».',
                  f'${ev(TA)}+{{{{b3}}}}={gras(TA + "+b3")}$.',
                  f'Autre calcul : ${ev(TA)}+{ev("a3+b3")}-{{{{a3}}}}$, car la case commune est dans les deux totaux.'],
                 '« Ou » compte ceux qui vérifient au moins une des deux conditions. Entoure les cases qui conviennent, chacune une seule fois.')


def et_pas(c):
    return poser(enonce(c, c['et']), SIX,
                 [rep('a1+a2', ('a3', 'Négation oubliée', f'Tu as compté {c["AC"]} : tu as oublié le « ne … pas ».'),
                      ('a1+a2+b1+b2', 'Première condition oubliée', f'Tu as compté {c["nonC"]} : garde seulement {c["A"]}.'),
                      ('a1', 'Une seule case', f'Tu as compté une seule case de la ligne « {c["li"][0]} » : une autre convient aussi.'))],
                 [f'On reste sur la ligne « {c["li"][0]} », sans la colonne « {c["co"][2]} ».', f'${{{{a1}}}}+{{{{a2}}}}={gras("a1+a2")}$.',
                  f'Autre calcul : ${ev(TA)}-{{{{a3}}}}$.'],
                 'Les deux conditions doivent être vérifiées en même temps. Quelle ligne garder ? Quelle colonne enlever ?')


def ni_ni(c):
    return poser(enonce(c, c['ni']), SIX,
                 [rep('b1+b2', (TB, 'Seconde condition oubliée', f'Tu as compté {c["nonA"]}, sans enlever la colonne « {c["co"][2]} ».'),
                      ('a1+a2+b1+b2', 'Première condition oubliée', f'Tu as compté {c["nonC"]} : enlève aussi la ligne « {c["li"][0]} ».'),
                      ('b1+b2-a3', 'Case commune retirée deux fois', f'Tu as retiré les deux totaux : {c["AC"]} sont retirés deux fois.'.replace('filles qui viennent en bus sont retirés', 'filles qui viennent en bus sont retirées')))],
                 [f'On enlève la ligne « {c["li"][0]} » et la colonne « {c["co"][2]} » : il reste deux cases.', f'${{{{b1}}}}+{{{{b2}}}}={gras("b1+b2")}$.'],
                 'Les deux conditions sont refusées. Barre la ligne et la colonne qui ne conviennent pas : quelles cases reste-t-il ?', ['b1+b2 > a3'])


modele('O2a-ou', T2 % 1, 'Compter ceux qui vérifient au moins une des deux conditions.', '2-383', [ou(c) for c in TROIS], delay=75)
modele('O2b-et-ne-pas', T2 % 2, "Compter ceux qui vérifient une condition et pas l'autre.", '2-383', [et_pas(c) for c in TROIS], delay=75)
modele('O2c-ni-ni', T2 % 3, 'Compter ceux qui ne vérifient aucune des deux conditions.', '2-383', [ni_ni(c) for c in TROIS], delay=75)

# --- Objectif 5 : retrouver l'effectif d'un groupe à partir d'une fréquence -----------------------------------------------
REGIME = dict(li=['Filles', 'Garçons'], co=['Interne', 'Externe'], coin='Sexe \\ Régime')
PRATIQUE = dict(li=['Majeurs', 'Mineurs'], co=['Compétition', 'Loisir'], coin='Âge \\ Pratique')
ACHATS = dict(li=['Carte', 'Espèces'], co=['Plus de 20 €', 'Moins de 20 €'], coin='Paiement \\ Montant')


def retrouver(c, intro, phrase, noms, groupe, case_connue):
    li, co = c['li'], c['co']
    val = [['{{x1}}', '{{eval:na-x1}}'], ['{{y1}}', '{{eval:nb-y1}}']]
    masque = [f'{li[0]}/{co[1]}', f'{li[0]}/Total', f'Total/{co[1]}', 'Total/Total']
    v = [('u', '3..9'), ('r', '3..15'), ('p', 'eval:5*r'), ('na', 'eval:20*u'), ('x1', 'eval:r*u'), ('nb', '40..160'), ('y1', '5..90')]
    return poser(f'{intro} On sait que ${{{{p}}}}\\,\\%$ {phrase}.\n\n{croise(li, co, val, c["coin"], masque)}\n\nComplète.\n\n' + '\n\n'.join(f'{n} : $?$' for n in noms), v,
                 [rep('na', ('p*x1/100', 'Pourcentage de la case', f'Tu as pris le pourcentage de la case connue : elle est seulement une partie du groupe. On cherche {groupe}.'),
                      ('x1+y1', 'Total de la colonne', f'Tu as additionné la colonne « {co[0]} » : on cherche le total de la ligne « {li[0]} ».')),
                  rep('na-x1', ('na', 'Total de la ligne', f'Tu as donné le total de la ligne : retire {case_connue}.')),
                  rep('na+nb', ('x1+nb', 'Case au lieu du total', f'Tu as ajouté une seule case de la ligne « {li[0]} » : prends son total.'))],
                 [f'{{{{x1}}}} représente ${{{{p}}}}\\,\\%$ du total de la ligne « {li[0]} ».'.replace('{{x1}} représente', '${{x1}}$ représente'),
                  f'{noms[0]} : ${{{{x1}}}}\\div\\dfrac{{ {{{{p}}}} }}{{100}}={gras("na")}$.', f'{noms[1]} : ${{{{na}}}}-{{{{x1}}}}={gras("na-x1")}$.',
                  f'{noms[2]} : ${{{{na}}}}+{{{{nb}}}}={gras("na+nb")}$.', croise(li, co, val, c['coin'])],
                 f'La case connue est une partie de la ligne « {li[0]} ». Si tu connaissais le total de cette ligne, quel calcul donnerait cette case ?',
                 ['y1 < nb-3', 'p != 50', 'p != x1'])


modele('O5c-effectif-du-groupe', "Compléter un tableau croisé à l'aide d'un pourcentage : cas 3", "La case et le pourcentage sont donnés : retrouver l'effectif du groupe.", '2-487', [
    retrouver(REGIME, "On a relevé le sexe et le régime des élèves d'un lycée.", 'des filles sont internes', ['Nombre total de filles', 'Filles externes', "Nombre total d'élèves"], 'toutes les filles', 'les filles internes'),
    retrouver(PRATIQUE, "On a relevé l'âge des adhérents d'un club et s'ils font de la compétition.", 'des majeurs font de la compétition', ['Nombre total de majeurs', 'Majeurs en loisir', "Nombre total d'adhérents"], 'tous les majeurs', 'les majeurs en compétition'),
    retrouver(ACHATS, "On a relevé, pour les clients d'un magasin, le moyen de paiement et le montant.", 'des clients qui paient par carte dépensent plus de 20 €', ['Nombre total de paiements par carte', 'Carte, moins de 20 €', 'Nombre total de clients'], 'tous les paiements par carte', 'la case « Plus de 20 € »'),
], level=2, delay=120)

# --- Objectif 6 : construire un tableau croisé à partir d'un texte ---------------------------------------------------------
T6 = "Construire un tableau croisé à partir d'un texte : cas %d"
VAL = [['{{x1}}', '{{x2}}'], ['{{y1}}', '{{y2}}']]


def vide(c):
    li, co = c['li'], c['co']
    return croise(li, co, VAL, c['coin'], [f'{x}/{y}' for x in [*li, 'Total'] for y in [*co, 'Total']])


def texte(c, recit, variables, demandes, etapes, hint, conditions=()):
    """`demandes` : [(nom, case)]."""
    return poser(f'{recit}\n\n{vide(c)}\n\nComplète.\n\n' + '\n\n'.join(f'{n} : $?$' for n, _ in demandes), variables, [x for _, x in demandes],
                 [*etapes, croise(c['li'], c['co'], VAL, c['coin'])], hint, conditions)


QUATRE = [('x1', '12..80'), ('x2', '12..80'), ('y1', '12..80'), ('y2', '12..80')]
H6 = "Place d'abord chaque nombre du texte dans le tableau : est-ce une case, un total de ligne ou un total de colonne ?"
N, L1, L2, C1, C2 = 'x1+x2+y1+y2', 'x1+x2', 'y1+y2', 'x1+y1', 'x2+y2'
modele('O6a-effectifs', T6 % 1, 'Le texte donne seulement des effectifs.', '2-386', [
    texte(REGIME, f'Un lycée compte ${ev(N)}$ élèves, dont ${ev(L1)}$ filles. Il y a ${ev(C1)}$ internes, dont ${{{{x1}}}}$ filles. Les autres élèves sont externes.', QUATRE,
          [('Garçons internes', rep('y1', (C1, 'Total de la colonne', 'Tu as donné le nombre total des internes : retire les filles internes.'), (L2, 'Total de la ligne', 'Tu as donné le nombre total de garçons : on veut seulement les internes.'))),
           ('Filles externes', rep('x2', (L1, 'Total de la ligne', 'Tu as donné le nombre total de filles : retire les filles internes.'), (C2, 'Total de la colonne', "Tu as donné le nombre total d'externes : on veut seulement les filles."))),
           ('Garçons externes', rep('y2', (L2, 'Total de la ligne', 'Tu as donné le nombre total de garçons : retire les garçons internes.'), (C2, 'Total de la colonne', "Tu as donné le nombre total d'externes : retire les filles externes.")))],
          [f'Garçons internes : ${ev(C1)}-{{{{x1}}}}={gras("y1")}$.', f'Filles externes : ${ev(L1)}-{{{{x1}}}}={gras("x2")}$.',
           f'Nombre total de garçons : ${ev(N)}-{ev(L1)}={ev(L2)}$.', f'Garçons externes : ${ev(L2)}-{{{{y1}}}}={gras("y2")}$.'], H6),
    texte(PRATIQUE, f'Un club compte ${ev(L1)}$ majeurs et ${ev(L2)}$ mineurs. Parmi les majeurs, ${{{{x1}}}}$ font de la compétition. Chaque adhérent est soit en compétition, soit en loisir. En tout, ${ev(C2)}$ adhérents sont en loisir.', QUATRE,
          [('Majeurs en loisir', rep('x2', (L1, 'Total de la ligne', 'Tu as donné le nombre total de majeurs : retire ceux qui font de la compétition.'), (C2, 'Total de la colonne', "Tu as donné le nombre total d'adhérents en loisir : on veut seulement les majeurs."))),
           ('Mineurs en loisir', rep('y2', (C2, 'Total de la colonne', "Tu as donné le nombre total d'adhérents en loisir : retire les majeurs."), (L2, 'Total de la ligne', 'Tu as donné le nombre total de mineurs : on veut seulement ceux qui sont en loisir.'))),
           ('Mineurs en compétition', rep('y1', (L2, 'Total de la ligne', 'Tu as donné le nombre total de mineurs : retire ceux qui sont en loisir.'), (C1, 'Total de la colonne', "Tu as donné le nombre total d'adhérents en compétition : retire les majeurs.")))],
          [f'Majeurs en loisir : ${ev(L1)}-{{{{x1}}}}={gras("x2")}$.', f'Mineurs en loisir : ${ev(C2)}-{{{{x2}}}}={gras("y2")}$.', f'Mineurs en compétition : ${ev(L2)}-{{{{y2}}}}={gras("y1")}$.'], H6),
    texte(ACHATS, f'Un magasin a eu ${ev(N)}$ clients. ${{{{x1}}}}$ clients ont payé par carte plus de 20 €, et ${{{{y2}}}}$ ont payé en espèces moins de 20 €. En tout, ${ev(L1)}$ clients ont payé par carte. Les autres ont payé en espèces.', QUATRE,
          [('Carte, moins de 20 €', rep('x2', (L1, 'Total de la ligne', 'Tu as donné tous les paiements par carte : retire ceux de plus de 20 €.'), (L2, "Total de l'autre ligne", 'Tu as donné le nombre de paiements en espèces : on veut des paiements par carte.'))),
           ('Espèces, plus de 20 €', rep('y1', (L2, 'Total de la ligne', 'Tu as donné tous les paiements en espèces : retire ceux de moins de 20 €.'), (f'{N}-x1-y2', 'Deux cases ensemble', 'Tu as retiré du total les deux cases connues : il reste deux cases, pas une seule.'))),
           ('Total, plus de 20 €', rep(C1, ('x1', 'Une seule case', 'Tu as compté seulement les paiements par carte : ajoute les paiements en espèces.'), ('y1', 'Autre case seule', 'Tu as compté seulement les paiements en espèces : ajoute les paiements par carte.')))],
          [f'Carte, moins de 20 € : ${ev(L1)}-{{{{x1}}}}={gras("x2")}$.', f'Nombre total de paiements en espèces : ${ev(N)}-{ev(L1)}={ev(L2)}$.',
           f'Espèces, plus de 20 € : ${ev(L2)}-{{{{y2}}}}={gras("y1")}$.', f'Total, plus de 20 € : ${{{{x1}}}}+{{{{y1}}}}={gras(C1)}$.'], H6),
], level=2, delay=150)

H6B = "Chaque pourcentage porte sur un seul groupe. Calcule d'abord l'effectif de chaque groupe."


def deux_parts(c, recit, noms, g1, g2, tous, total_en_pourcentage):
    """x1 = p % de la première ligne, y1 = q % de la seconde."""
    if total_en_pourcentage:
        v = [('m', '2..5'), ('t', '3|4|6|7'), ('nn', 'eval:200*m'), ('na', 'eval:20*t*m'), ('nb', 'eval:200*m-20*t*m'), ('pa', 'eval:10*t')]
        debut = [f'Le nombre total de {g1[1]} est $\\dfrac{{ {{{{pa}}}} }}{{100}}\\times{{{{nn}}}}={{{{na}}}}$.', f'Le nombre total de {g2[1]} est ${{{{nn}}}}-{{{{na}}}}={{{{nb}}}}$.']
    else:
        v = [('u', '3..9'), ('w', '3..9'), ('na', 'eval:20*u'), ('nb', 'eval:20*w'), ('nn', 'eval:na+nb')]
        debut = [f'Le nombre total de {g2[1]} est ${{{{nn}}}}-{{{{na}}}}={{{{nb}}}}$.']
    v += [('r', '2..16'), ('s', '2..16'), ('p', 'eval:5*r'), ('q', 'eval:5*s'), ('x1', 'eval:na*p/100'), ('y1', 'eval:nb*q/100'), ('x2', 'eval:na-x1'), ('y2', 'eval:nb-y1')]
    return texte(c, recit, v,
                 [(noms[0], rep('x1', ('p*nn/100', 'Mauvais ensemble', f'Tu as pris le pourcentage de {tous} : il porte seulement sur {g1[0]}.'), ('p', 'Pourcentage recopié', 'Tu as recopié le pourcentage : on veut un effectif.'))),
                  (noms[1], rep('y1', ('q*nn/100', 'Mauvais ensemble', f'Tu as pris le pourcentage de {tous} : il porte seulement sur {g2[0]}.'), ('q', 'Pourcentage recopié', 'Tu as recopié le pourcentage : on veut un effectif.'))),
                  (noms[2], rep('x1+y1', ('(p+q)*nn/100', 'Pourcentages additionnés', "Tu as additionné les deux pourcentages : ils ne portent pas sur le même groupe. Additionne les deux effectifs."), ('p+q', 'Somme des pourcentages', 'Tu as additionné les deux pourcentages : on veut un effectif.')))],
                 [*debut, f'{noms[0]} : $\\dfrac{{ {{{{p}}}} }}{{100}}\\times{{{{na}}}}={gras("x1")}$.', f'{noms[1]} : $\\dfrac{{ {{{{q}}}} }}{{100}}\\times{{{{nb}}}}={gras("y1")}$.',
                  f'{noms[2]} : ${{{{x1}}}}+{{{{y1}}}}={gras("x1+y1")}$.'], H6B, ['p != q', 'na != nb'])


modele('O6b-pourcentages', T6 % 2, 'Le texte donne un pourcentage pour chaque groupe.', '2-487', [
    deux_parts(REGIME, 'Un lycée compte ${{nn}}$ élèves, dont ${{na}}$ filles. ${{p}}\\,\\%$ des filles et ${{q}}\\,\\%$ des garçons sont internes. Les autres élèves sont externes.',
               ['Filles internes', 'Garçons internes', "Nombre total d'internes"], ('les filles', 'filles'), ('les garçons', 'garçons'), 'tous les élèves', False),
    deux_parts(PRATIQUE, "Un club compte ${{nn}}$ adhérents, dont ${{pa}}\\,\\%$ de majeurs. ${{p}}\\,\\%$ des majeurs et ${{q}}\\,\\%$ des mineurs font de la compétition. Les autres adhérents sont en loisir.",
               ['Majeurs en compétition', 'Mineurs en compétition', 'Nombre total en compétition'], ('les majeurs', 'majeurs'), ('les mineurs', 'mineurs'), 'tous les adhérents', True),
    deux_parts(ACHATS, "Un magasin a eu ${{nn}}$ clients. ${{na}}$ ont payé par carte, les autres en espèces. ${{p}}\\,\\%$ des clients qui ont payé par carte et ${{q}}\\,\\%$ de ceux qui ont payé en espèces ont dépensé plus de 20 €.",
               ['Carte, plus de 20 €', 'Espèces, plus de 20 €', 'Total, plus de 20 €'], ('les paiements par carte', 'paiements par carte'), ('les paiements en espèces', 'paiements en espèces'), 'tous les clients', False),
], level=2, delay=150)
