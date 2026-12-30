"""Écrit les 4 modèles neufs du groupe « Fréquences marginales et conditionnelles » (objectifs 7 et 10), 2de.

Paquets validés par David le 2026-12-30 : docs/wip/objectifs-2de-tableaux-croises-progress.md. Le titre ne dit pas le cas.

Usage : python3 docs/wip/questions/objectifs-2de-tableaux-croises/g2.py scripts/questions/2de-objectifs-tableaux-croises-frequences
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

from objectifs_ajustement_commun import FREQUENCES, bon, choix, croise, ouvrir, poser  # noqa: E402

modele = ouvrir(sys.argv[1], FREQUENCES, ('2',))
P = '${{p}}\\,\\%$'

# --- Objectif 7 : par quel effectif diviser -------------------------------------------------------------------------------
T7 = 'Dire par quel effectif on divise : cas %d'
H7 = 'Cherche de qui la phrase donne une part : le pourcentage est une part de quel groupe ?'


def diviser(phrase, options, messages, etapes, bornes):
    """La première option est la bonne ; `messages` : un par mauvaise option."""
    return poser(f'Pour calculer le pourcentage de la phrase « {phrase} », on divise par le nombre :\n\n{choix(options)}', [('p', bornes)],
                 [bon(0, dict(enumerate(messages, 1)))], etapes, H7)


modele('O7a-un-groupe', T7 % 1, 'La phrase donne une part de un seul groupe.'.replace('de un', "d'un"), '2-384', [
    diviser(f'les filles représentent {P} des internes', ["d'internes", 'de filles', "d'élèves du lycée", 'de filles internes'],
            ['La phrase commence par les filles, mais elle donne une part des internes.', 'La phrase parle seulement des internes, pas de tous les élèves.', 'Les filles internes sont la partie que l\'on compte : elles vont au numérateur.'],
            ['La phrase donne une part **des internes** : on divise par le nombre d\'internes.', 'Au numérateur, on met le nombre de filles internes.'], '30..70'),
    diviser(f'{P} des accidents mortels ont lieu la nuit', ["d'accidents mortels", "d'accidents de nuit", "d'accidents, mortels ou non", "d'accidents mortels de nuit"],
            ['Ce calcul donnerait la part des accidents mortels parmi les accidents de nuit.', 'La phrase parle seulement des accidents mortels, pas de tous les accidents.', 'Les accidents mortels de nuit sont la partie que l\'on compte : ils vont au numérateur.'],
            ['La phrase donne une part **des accidents mortels** : on divise par leur nombre.', 'Au numérateur, on met le nombre d\'accidents mortels de nuit.'], '30..55'),
    diviser(f'chez les fumeurs, {P} ont moins de 25 ans', ['de fumeurs', 'de personnes de moins de 25 ans', 'de personnes interrogées', 'de fumeurs de moins de 25 ans'],
            ['Ce calcul donnerait la part des fumeurs chez les moins de 25 ans.', 'La phrase parle seulement des fumeurs, pas de toutes les personnes interrogées.', 'Les fumeurs de moins de 25 ans sont la partie que l\'on compte : ils vont au numérateur.'],
            ['« Chez les fumeurs » : la phrase donne une part **des fumeurs**. On divise par leur nombre.', 'Au numérateur, on met le nombre de fumeurs de moins de 25 ans.'], '10..40'),
    diviser(f'les femmes occupent {P} des emplois à temps partiel', ["d'emplois à temps partiel", "d'emplois occupés par des femmes", "d'emplois en tout", "d'emplois à temps partiel occupés par des femmes"],
            ['La phrase commence par les femmes, mais elle donne une part des emplois à temps partiel.', "La phrase parle seulement des emplois à temps partiel, pas de tous les emplois.", "C'est la partie que l'on compte : elle va au numérateur."],
            ['La phrase donne une part **des emplois à temps partiel** : on divise par leur nombre.', 'Au numérateur, on met le nombre de ceux occupés par des femmes.'], '60..85'),
], delay=60)

modele('O7b-toute-la-population', T7 % 2, 'La phrase donne une part de toute la population.', '2-485', [
    diviser(f'{P} des élèves sont des filles internes', ["d'élèves du lycée", "d'internes", 'de filles', 'de filles internes'],
            ['Ce calcul donnerait la part des filles parmi les internes.', 'Ce calcul donnerait la part des internes parmi les filles.', 'Les filles internes sont la partie que l\'on compte : elles vont au numérateur.'],
            ['La phrase donne une part **des élèves** : on divise par le nombre d\'élèves du lycée.', 'Au numérateur, on met le nombre de filles internes.'], '5..20'),
    diviser(f'les accidents mortels de nuit représentent {P} des accidents', ["d'accidents, mortels ou non", "d'accidents mortels", "d'accidents de nuit", "d'accidents mortels de nuit"],
            ['Ce calcul donnerait la part des accidents de nuit parmi les accidents mortels.', 'Ce calcul donnerait la part des accidents mortels parmi les accidents de nuit.', "C'est la partie que l'on compte : elle va au numérateur."],
            ['La phrase donne une part **des accidents**, de tous les accidents : on divise par leur nombre.', 'Au numérateur, on met le nombre d\'accidents mortels de nuit.'], '2..9'),
    diviser(f'{P} des personnes interrogées sont des fumeurs', ['de personnes interrogées', 'de fumeurs', 'de personnes qui ne fument pas', 'de personnes dans le pays'],
            ['Les fumeurs sont la partie que l\'on compte : ils vont au numérateur.', "On cherche une part de toutes les personnes interrogées, pas une comparaison entre fumeurs et non-fumeurs.", "L'enquête n'a pas interrogé toutes les personnes du pays."],
            ['La phrase donne une part **des personnes interrogées** : on divise par leur nombre.', 'Au numérateur, on met le nombre de fumeurs.'], '15..35'),
    diviser(f'{P} des emplois sont des temps partiels occupés par des femmes', ["d'emplois en tout", "d'emplois à temps partiel", "d'emplois occupés par des femmes", "d'emplois à temps partiel occupés par des femmes"],
            ['Ce calcul donnerait la part des femmes dans les emplois à temps partiel.', 'Ce calcul donnerait la part du temps partiel dans les emplois occupés par des femmes.', "C'est la partie que l'on compte : elle va au numérateur."],
            ['La phrase donne une part **des emplois**, de tous les emplois : on divise par leur nombre.', 'Au numérateur, on met le nombre de temps partiels occupés par des femmes.'], '8..20'),
], delay=60)

# --- Objectif 10 : choisir la phrase --------------------------------------------------------------------------------------
T10 = 'Choisir la phrase qui décrit une fréquence : cas %d'
H10 = "Retrouve dans le tableau les deux nombres du calcul. Celui du bas est l'effectif de quel groupe ?"
VAL = [['{{a1}}', '{{a2}}'], ['{{b1}}', '{{b2}}']]
LYCEE = dict(intro="Le tableau donne la répartition des élèves d'un lycée selon leur sexe et leur régime.", li=['Filles', 'Garçons'], co=['Interne', 'Externe'], coin='Sexe \\ Régime',
             phrases=['des filles sont internes', 'des internes sont des filles', 'des élèves sont des filles internes', 'des élèves sont internes'],
             groupes=['filles', 'internes', 'élèves'], case='filles internes')
TRI = dict(intro="Le tableau donne la répartition des foyers d'une commune selon leur logement et le tri des déchets.", li=['Maison', 'Appartement'], co=['Trie', 'Ne trie pas'], coin='Logement \\ Tri',
           phrases=['des foyers en maison trient', 'des foyers qui trient vivent en maison', 'des foyers vivent en maison et trient', 'des foyers trient'],
           groupes=['foyers en maison', 'foyers qui trient', 'foyers'], case='foyers en maison qui trient')
CLUB = dict(intro="Le tableau donne la répartition des adhérents d'un club selon leur âge et leur pratique.", li=['Majeurs', 'Mineurs'], co=['Compétition', 'Loisir'], coin='Âge \\ Pratique',
            phrases=['des majeurs font de la compétition', 'des adhérents en compétition sont majeurs', 'des adhérents sont majeurs et font de la compétition', 'des adhérents font de la compétition'],
            groupes=['majeurs', 'adhérents en compétition', 'adhérents'], case='majeurs en compétition')
TA, C1, N = 'a1+a2', 'a1+b1', 'a1+a2+b1+b2'
HAUT, BAS = ['a1', 'a1', 'a1', C1], [TA, C1, N, N]
# Tirages dont le pourcentage est un nombre entier
LIGNE = [('u', '3..9'), ('r', '3..16'), ('p', 'eval:5*r'), ('a1', 'eval:r*u'), ('a2', 'eval:20*u-r*u'), ('b1', '8..90'), ('b2', '8..90')]
COLONNE = [('u', '3..9'), ('r', '3..16'), ('p', 'eval:5*r'), ('a1', 'eval:r*u'), ('b1', 'eval:20*u-r*u'), ('a2', '8..90'), ('b2', '8..90')]
CASE = [('u', '8..15'), ('r', '2..7'), ('p', 'eval:5*r'), ('a1', 'eval:r*u'), ('a2', '8..90'), ('b1', '8..90'), ('b2', 'eval:20*u-a1-a2-b1')]
MARGE = [('u', '8..15'), ('r', '5..14'), ('p', 'eval:5*r'), ('a1', '8..90'), ('b1', 'eval:r*u-a1'), ('a2', '8..90'), ('b2', 'eval:20*u-r*u-a2')]
TIRAGES = [LIGNE, COLONNE, CASE, MARGE]


def phrase(c, juste):
    g = [*c['groupes'], c['groupes'][2]]
    haut = [c['case']] * 3 + [c['groupes'][1]]
    messages = {i: f'Pour cette phrase, on diviserait par le nombre de {g[i]}.'.replace('de élèves', "d'élèves").replace('de internes', "d'internes").replace('de adhérents', "d'adhérents") if g[i] != g[juste]
                else f'Le nombre du bas convient, mais celui du haut serait le nombre de {haut[i]}.'.replace('de internes', "d'internes").replace('de adhérents', "d'adhérents") for i in range(4) if i != juste}
    ev = '{{eval:%s}}'
    dit = lambda n: f'le nombre de {n}'.replace('de élèves', "d'élèves").replace('de internes', "d'internes").replace('de adhérents', "d'adhérents")  # noqa: E731
    fraction = f'\\dfrac{{ {ev % HAUT[juste]} }}{{ {ev % BAS[juste]} }}'
    return poser(f'{c["intro"]}\n\n{croise(c["li"], c["co"], VAL, c["coin"])}\n\nLe calcul ${fraction}={{{{p}}}}\\,\\%$ correspond à la phrase :\n\n{choix([f"{P} {x}" for x in c["phrases"]])}',
                 TIRAGES[juste], [bon(juste, messages)],
                 [f'Au dénominateur, ${ev % BAS[juste]}$ est {dit(g[juste])}{" en tout" if juste > 1 else ""} : le pourcentage est une part de ce groupe.',
                  f'Au numérateur, ${ev % HAUT[juste]}$ est {dit(haut[juste])}.', f'La phrase est donc « {P} {c["phrases"][juste]} ».'], H10,
                 ['b1 > 7', 'b2 > 7', f'({TA}) - ({C1}) != 0', 'a1 > 7', 'a2 > 7', 'a1 != b2', 'a1 != a2', 'a1 != b1'])


modele('O10a-divise-par-un-groupe', T10 % 1, "Le calcul divise par l'effectif d'un groupe.", '2-384', [phrase(LYCEE, 0), phrase(LYCEE, 1), phrase(TRI, 1), phrase(CLUB, 0)], delay=75)
modele('O10b-divise-par-le-total', T10 % 2, "Le calcul divise par l'effectif total.", '2-485', [phrase(LYCEE, 2), phrase(LYCEE, 3), phrase(TRI, 3), phrase(CLUB, 2)], delay=75)
