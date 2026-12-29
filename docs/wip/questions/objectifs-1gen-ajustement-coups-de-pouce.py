"""Coups de pouce ajoutés aux modèles PUBLIÉS que « M'entraîner » reprend (accord de David du 2026-12-29).

Usage : python3 <script> scripts/questions/1gen-objectifs-ajustement-publies   (fichiers exportés de la prod)
N'ajoute que des `hint` aux variations qui n'en ont pas ; ne touche à rien d'autre.
"""
import json, sys
from pathlib import Path

PARMI = "Le mot « parmi » dit quel groupe on regarde. Trouve l'effectif de ce groupe dans la ligne ou la colonne Total."
ENSEMBLE = "On étudie tous les élèves du lycée. Par quel effectif faut-il alors diviser ?"
BRUTES = "Pour chaque case, relis la liste et compte ceux qui ont les deux caractères à la fois. Vérifie ensuite que les quatre cases, sans les totaux, font $12$ en tout."
MOYEN = "L'abscisse du point moyen est la moyenne des $x_i$, son ordonnée est la moyenne des $y_i$."
PROPORTION = "Les deux groupes n'ont pas le même effectif. Calcule d'abord l'effectif de chaque groupe, puis la part de ceux qui viennent à vélo."
NUAGE = "Chaque colonne du tableau donne un point : $x_i$ se lit sur l'axe horizontal, $y_i$ sur l'axe vertical."
BORNES = "Compare l'année demandée avec la première et la dernière année du relevé."

HINTS = {
    'eb0dcd85': ["Repère d'abord la ligne des filles, puis la colonne du régime demandé.",
                 "La question porte sur tous les internes, filles et garçons. Dans quelle ligne sont-ils réunis ?",
                 "Le tableau n'a pas de totaux. Chaque élève est compté dans une seule case."],
    '89e928a4': ["Cherche une ligne ou une colonne où une seule valeur manque : elle s'obtient par une soustraction."] * 2,
    'b6ab5599': ["Le pourcentage porte sur les filles seulement. Calcule d'abord le nombre de filles internes, puis complète par des soustractions."],
    '2405ca31': [BRUTES] * 3,
    'd64946e4': [ENSEMBLE] * 2, '62105594': [ENSEMBLE] * 2, 'ba16b4f4': [PARMI] * 2, 'ed96107e': [PARMI] * 2,
    '9bedbaf4': ["Regarde seulement le diagramme des filles. Combien sont-elles en tout ?", PROPORTION, PROPORTION,
                 "Lis le pourcentage sur le diagramme des garçons, puis applique-le au nombre de garçons."],
    '86e43598': ["Plus une réponse est fréquente, plus son secteur est grand.",
                 "Lis d'abord le pourcentage sur le diagramme. Combien d'élèves représente $1\\,\\%$ de $200$ élèves ?"],
    '9852d62c': ["Le disque entier, soit $360^\\circ$, représente tous les élèves. Commence par trouver la part du vélo dans l'effectif total.",
                 "Le disque entier mesure $360^\\circ$. Quelle fraction du disque le secteur du bus occupe-t-il ?"],
    'f3cb0c7a': [NUAGE, NUAGE + " Regarde bien combien vaut un carreau sur chaque axe.", NUAGE + " Regarde bien combien vaut un carreau sur chaque axe."],
    '1c65d58e': [MOYEN] * 3,
    '49fac266': ["Que devient $y$ quand $x$ augmente de $1$, c'est-à-dire d'une année à la suivante ?",
                 "Que vaut $y$ quand $x=0$ ?"],
    'ef8ade24': [BORNES, BORNES, "Dans une interpolation, la valeur de $x$ est entre la plus petite et la plus grande valeur observées.",
                 "L'année demandée est-elle dans la période du relevé ? En est-elle proche ou loin ?"],
}
n = 0
for f in sorted(Path(sys.argv[1]).glob('*.json')):
    m = json.loads(f.read_text())
    textes = HINTS.pop(m['id'][:8])
    sans = [v for v in m['variations'] if not v.get('hint') and not v.get('hintFromFirstStep')]
    if not sans:
        print('déjà fait', f.name); continue
    assert len(sans) == len(textes), (f.name, len(sans), len(textes))
    for v, t in zip(sans, textes):
        v['hint'] = t; n += 1
    f.write_text(json.dumps(m, ensure_ascii=False, indent='\t') + '\n')
assert not HINTS, HINTS.keys()
print(n, 'coups de pouce ajoutés')
