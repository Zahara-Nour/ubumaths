"""Écrit les 3 modèles neufs des objectifs « Fréquences et comparaison de deux groupes » (6 à 9), 1re générale.

Paquets validés par David le 2026-12-29 : docs/wip/objectifs-1gen-ajustement-progress.md. Le titre ne dit pas le cas.

Usage : python3 docs/wip/questions/objectifs-1gen-ajustement-frequences.py scripts/questions/1gen-objectifs-ajustement-frequences
"""
import sys

from objectifs_ajustement_commun import COULEUR, FREQUENCES, case, choix, croise, err, ev, ouvrir, poser, rep

modele = ouvrir(sys.argv[1], FREQUENCES)
V4 = [(n, '12..95') for n in ('a1', 'a2', 'b1', 'b2')]
CASES = [['{{a1}}', '{{a2}}'], ['{{b1}}', '{{b2}}']]
ARRONDI = 'Donne le pourcentage arrondi à $0{,}1\\,\\%$ près.'


def part(x, total):
    return f'round(1000*{x}/({total}))/10'


# --- Objectif 7 : fréquence conditionnelle ------------------------------------------------------------------------------
T7 = 'Calculer une fréquence conditionnelle : cas %d'
H7 = "Le mot « parmi » donne le groupe étudié. Quel est l'effectif de ce groupe ? C'est lui qui va au dénominateur."


def parmi(intro, li, co, coin, x, en_ligne, groupe, qui):
    """x : case lue ('a1'…) ; `en_ligne` : le groupe est la ligne de x, sinon sa colonne."""
    ligne, colonne = f'{x[0]}1+{x[0]}2', f'a{x[1]}+b{x[1]}'
    t, autre = (ligne, colonne) if en_ligne else (colonne, ligne)
    n = 'a1+a2+b1+b2'
    return poser(f'{intro}\n\n{croise(li, co, CASES, coin)}\n\n{ARRONDI}\n\nParmi {groupe}, la part {qui} est $?\\,\\%$.', V4,
                 [rep(part(x, t), (part(x, n), "Division par l'effectif total", f"Tu as divisé par l'effectif total : on regarde seulement {groupe}."),
                      (part(x, autre), 'Condition inversée', f"Tu as divisé par l'effectif de l'autre groupe : on regarde {groupe}."),
                      (part(t, n), 'Part du groupe', "Tu as calculé la part du groupe dans l'ensemble."), fmt='d')],
                 [f"On regarde seulement {groupe} : l'effectif de ce groupe est ${ev(t)}$.", f'Parmi eux, on compte ${{{{{x}}}}}$ : c\'est la case à lire.'.replace('Parmi eux', 'Dans ce groupe'),
                  f'$\\dfrac{{ {{{{{x}}}}} }}{{ {ev(t)} }}\\approx{COULEUR % (ev(part(x, t), "d") + chr(92) + "," + chr(92) + "%")}$.'], H7)


LYCEE = ("Le tableau donne la répartition des élèves d'un lycée selon leur sexe et leur régime.", ['Filles', 'Garçons'], ['Interne', 'Externe'], 'Sexe \\ Régime')
FILM = ("Le tableau donne l'avis des spectateurs d'un film selon leur âge.", ['Moins de 25 ans', '25 ans et plus'], ['Avis favorable', 'Avis défavorable'], 'Âge \\ Avis')
TRI = ("Le tableau donne la répartition des foyers d'une commune selon leur logement et le tri des déchets.", ['Maison', 'Appartement'], ['Trie', 'Ne trie pas'], 'Logement \\ Tri')
modele('O7a-groupe-en-ligne', T7 % 1, 'Le groupe étudié est une ligne du tableau.', '1GEN-001', [
    parmi(*LYCEE, 'b1', True, 'les garçons', 'des internes'),
    parmi(*FILM, 'a1', True, 'les moins de 25 ans', 'des avis favorables'),
    parmi(*TRI, 'b2', True, 'les foyers en appartement', 'de ceux qui ne trient pas'),
], delay=75)
modele('O7b-groupe-en-colonne', T7 % 2, 'Le groupe étudié est une colonne du tableau.', '1GEN-001', [
    parmi(*LYCEE, 'a1', False, 'les internes', 'des filles'),
    parmi(*FILM, 'b2', False, 'les avis défavorables', 'de ceux donnés par les 25 ans et plus'),
    parmi(*TRI, 'a1', False, 'les foyers qui trient', 'de ceux qui vivent en maison'),
], delay=75)

# --- Objectif 9 : comparer deux groupes, groupes en colonnes ---------------------------------------------------------------
T9 = 'Comparer deux groupes avec un tableau croisé'
H9 = "Les deux groupes n'ont pas le même effectif : calcule la part dans chaque groupe avant de comparer."


def comparer(intro, li, co, coin, phrases, question, options):
    """Les groupes sont les deux colonnes ; on compare la part de la première ligne."""
    p, q = part('a1', 'a1+b1'), part('a2', 'a2+b2')
    vrai = 'a1*(a2+b2) > a2*(a1+b1)'
    return poser(f'{intro}\n\n{croise(li, co, CASES, coin)}\n\n{ARRONDI.replace("le pourcentage arrondi", "les pourcentages arrondis")}\n\n{phrases[0]} : $?\\,\\%$\n\n{phrases[1]} : $?\\,\\%$\n\n{question}\n\n{choix(options, melanger=False)}', V4,
                 [rep(p, (part('a1', 'a1+a2'), 'Division par la ligne', "Tu as divisé par le total de la ligne : le groupe est une colonne."),
                      (part('a1', 'a1+a2+b1+b2'), "Division par l'effectif total", "Tu as divisé par l'effectif total : le groupe est une colonne."), fmt='d'),
                  rep(q, (part('a2', 'a1+a2'), 'Division par la ligne', "Tu as divisé par le total de la ligne : le groupe est une colonne."),
                      (part('a2', 'a1+a2+b1+b2'), "Division par l'effectif total", "Tu as divisé par l'effectif total : le groupe est une colonne."), fmt='d'),
                  case('{{if:%s|0|1}}' % vrai, [err('{{if:%s|1|0}}' % vrai, 'Effectifs comparés', "Compare les deux pourcentages, pas les effectifs.")])],
                 [f'{phrases[0]} : $\\dfrac{{ {{{{a1}}}} }}{{ {ev("a1+b1")} }}\\approx{COULEUR % (ev(p, "d") + chr(92) + "," + chr(92) + "%")}$.',
                  f'{phrases[1]} : $\\dfrac{{ {{{{a2}}}} }}{{ {ev("a2+b2")} }}\\approx{COULEUR % (ev(q, "d") + chr(92) + "," + chr(92) + "%")}$.',
                  'On compare ces deux pourcentages, pas les effectifs : **{{if:%s|%s|%s}}**.' % (vrai, options[0], options[1])], H9,
                 ['(a1-a2)*(a1*(a2+b2)-a2*(a1+b1)) < 0', 'abs(a1/(a1+b1)-a2/(a2+b2)) > 1/20'])


modele('O9b-groupes-en-colonnes', T9, 'Les deux groupes à comparer sont les colonnes ; les effectifs trompent.', '1GEN-001', [
    comparer("Le tableau donne la façon de venir au lycée des élèves de Seconde et de Première.", ['Vélo', 'Autre moyen'], ['Seconde', 'Première'], 'Transport \\ Classe',
             ['Part des élèves à vélo en Seconde', 'Part des élèves à vélo en Première'], 'En proportion, où vient-on le plus à vélo ?', ['En Seconde', 'En Première']),
    comparer("On a testé deux traitements sur des plants de tomates. Le tableau donne le nombre de plants guéris.", ['Guéri', 'Non guéri'], ['Traitement A', 'Traitement B'], 'Résultat \\ Traitement',
             ['Part des plants guéris avec le traitement A', 'Part des plants guéris avec le traitement B'], 'Quel traitement guérit la plus grande part des plants ?', ['Le traitement A', 'Le traitement B']),
    comparer("Deux magasins ont compté leurs clients satisfaits.", ['Satisfait', 'Non satisfait'], ['Magasin 1', 'Magasin 2'], 'Avis \\ Magasin',
             ['Part des clients satisfaits dans le magasin 1', 'Part des clients satisfaits dans le magasin 2'], 'Quel magasin a la plus grande part de clients satisfaits ?', ['Le magasin 1', 'Le magasin 2']),
], level=2, delay=120)
