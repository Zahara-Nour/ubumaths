"""Écrit les 4 modèles neufs du groupe « Répéter un calcul avec Python » (objectifs 22 et 23), 2de.

Usage : python3 docs/wip/questions/objectifs-2de-information-chiffree/g5.py scripts/questions/2de-objectifs-information-chiffree-python
"""
import sys

from commun import BOUCLE, G, arrondi, case, distinctes, err, groupe, var, variation

modele = groupe(sys.argv[1], BOUCLE, G)

# --- Objectif 22 : exécuter une boucle -------------------------------------------------------------------------------------------
H22 = 'Fais un tableau : une ligne par tour, avec la valeur du compteur et celle de la variable à la fin du tour.'
BORNE = 'La borne de droite n\'est jamais atteinte : le compteur s\'arrête juste avant.'


def lire(code):
    return f'```python\n{code}\n```\n\nÀ la fin de ce programme, `s` vaut $?$.'


modele('O22a-boucle-avec-compteur', 'Trouver la valeur calculée par une boucle : cas 1', 'Le calcul utilise le compteur.', '2-222',
       [variation(lire('s = {{a}}\nfor k in range({{n}}):\n    s = s + k'), [var('a', '2..20'), var('n', '4..6'), var('S', 'eval:n*(n-1)/2')],
                  [case('{{eval:a+S}}', [err('{{eval:a+S+n}}', 'Borne comprise', BORNE), err('{{S}}', 'Valeur de départ oubliée', 'La variable ne part pas de zéro : relis la première ligne.'), err('{{eval:a+n-1}}', 'Dernier tour seulement', 'La variable garde sa valeur d\'un tour à l\'autre : ajoute le compteur à chaque tour.')])],
                  ['`k` prend les valeurs de $0$ à ${{eval:n-1}}$ : la borne de droite est exclue.', 'Somme de ces valeurs : ${{S}}$. À la fin, `s` vaut ${{a}}+{{S}}={{eval:a+S}}$.'], H22),
        variation(lire('s = 0\nfor k in range(1, {{n}}):\n    s = s + {{c}} * k'), [var('c', '2..9'), var('n', '4..6'), var('S', 'eval:n*(n-1)/2')],
                  [case('{{eval:c*S}}', [err('{{eval:c*(S+n)}}', 'Borne comprise', BORNE), err('{{eval:c*(n-1)}}', 'Dernier tour seulement', 'La variable garde sa valeur d\'un tour à l\'autre : ajoute à chaque tour.'), err('{{S}}', 'Multiplication oubliée', 'À chaque tour, on n\'ajoute pas le compteur mais un multiple du compteur.')])],
                  ['`k` prend les valeurs de $1$ à ${{eval:n-1}}$ : la borne de droite est exclue.', 'Somme de ces valeurs : ${{S}}$. À la fin, `s` vaut ${{c}}\\times{{S}}={{eval:c*S}}$.'], H22, distinctes('c*S', 'c*(S+n)', 'c*(n-1)', 'S'))],
       [{'a': 7, 'n': 5}, {'c': 3, 'n': 5}], delay=75)


def repeter(s, tours, t):
    """La boucle multiplie par 1 + t/100 ; V est choisi pour que le résultat ait au plus deux décimales."""
    c = '{{eval:1%st/100;d}}' % s
    f = '(1%st/100)' % s
    lignes = [f'Tour {i} : ${{{{eval:V*{f}^{i - 1};d}}}}\\times{c}={{{{eval:V*{f}^{i};d}}}}$.' for i in range(1, tours + 1)]
    code = f'p = {{{{V}}}}\nfor k in range({tours}):\n    p = p * {c}'
    return variation(f'```python\n{code}\n```\n\nÀ la fin de ce programme, `p` vaut $?$.', [var('m', '1..9'), var('V', 'eval:%d*m' % (1000 if tours == 3 else 100)), t],
                     [case('{{eval:V*%s^%d;d}}' % (f, tours), [err('{{eval:V*%s;d}}' % f, 'Un seul tour', 'Tu n\'as fait qu\'un seul tour de boucle.'), err('{{eval:V*(1%s%d*t/100);d}}' % (s, tours), 'Taux additionnés', 'À chaque tour, on multiplie la nouvelle valeur : les taux ne s\'additionnent pas.'),
                                                               err('{{eval:V*%s^%d;d}}' % (f, tours + 1), 'Un tour de trop', 'Compte les tours : le compteur part de zéro et s\'arrête juste avant la borne.')])],
                     [f'La boucle fait ${tours}$ tours. À chaque tour, `p` est multiplié par ${c}$ : c\'est une {"hausse" if s == "+" else "baisse"} de ${{{{t}}}}\\,\\%$.'] + lignes, H22)


modele('O22b-boucle-qui-repete-une-evolution', 'Trouver la valeur calculée par une boucle : cas 2', 'La boucle répète une évolution en pourcentage.', '2-222',
       [repeter('+', 3, var('t', '10|20|30|50')), repeter('-', 2, var('t', '10|20|30|40|50')), repeter('-', 3, var('t', '10|20|50'))],
       [{'m': 2, 't': 10}, {'m': 4, 't': 20}, {'m': 3, 't': 10}], delay=75)

# --- Objectif 23 : écrire une boucle ------------------------------------------------------------------------------------------------
ALGO = {'intent': 'algorithm'}


def ecrire_boucle(contexte, fonction, v, depart, ligne, etapes, hint, variables, unite='an'):
    tete = f'  def {fonction}(n):\n      {v} = {depart}\n      for k in range(n):\n'
    bas = f'      return {v}\n'
    return variation(f'{contexte}\n\nComplète la fonction `{fonction}(n)` pour qu\'elle renvoie {unite}. Utilise une boucle `for`.\n\n```python-a-ecrire\nfonction: {fonction}\n'
                     f'depart: |\n  def {fonction}(n):\n      ...\n{bas}solution: |\n{tete}          {ligne}\n{bas}essais: {fonction}(0) ; {fonction}(1) ; {fonction}(5)\nexiger: boucle\n```',
                     variables, [], etapes, hint)


TOURS = '`range(n)` fait `n` tours. '
modele('O23a-evolution-repetee', 'Écrire une boucle for : cas 1', 'Hausse ou baisse en pourcentage répétée n fois.', '2-226',
       [ecrire_boucle('Le loyer d\'un studio est de ${{c}}~\\unit{€}$. Il augmente de ${{t}}\\,\\%$ par an.', 'loyer', 'p', '{{c}}', 'p = p * (1 + {{t}} / 100)',
                      [TOURS + 'À chaque tour, `p = p * (1 + {{t}} / 100)` augmente le loyer de ${{t}}\\,\\%$.', 'La variable `p` reçoit le loyer de départ **avant** la boucle.'],
                      'Augmenter d\'un pourcentage, c\'est multiplier par un nombre : lequel ? Et que vaut la variable avant le premier tour ?', [var('c', '400|450|500|600'), var('t', '2|3|4|5')], 'le loyer, en euros, au bout de `n` années'),
        ecrire_boucle('Une voiture vaut ${{c}}~\\unit{€}$. Sa valeur baisse de ${{t}}\\,\\%$ par an.', 'valeur', 'v', '{{c}}', 'v = v * (1 - {{t}} / 100)',
                      [TOURS + 'À chaque tour, `v = v * (1 - {{t}} / 100)` baisse la valeur de ${{t}}\\,\\%$.', 'La variable `v` reçoit la valeur de départ **avant** la boucle.'],
                      'Baisser d\'un pourcentage, c\'est multiplier par un nombre : lequel ? Et que vaut la variable avant le premier tour ?', [var('c', '8000|9000|12000|15000'), var('t', '10|12|15|20')], 'la valeur de la voiture, en euros, au bout de `n` années')],
       [{'c': 500, 't': 3}, {'c': 9000, 't': 12}], options=ALGO, level=4, delay=180)
modele('O23b-montant-ajoute', 'Écrire une boucle for : cas 2', 'Même montant ajouté n fois.', '2-226',
       [ecrire_boucle('Inès a ${{c}}~\\unit{€}$ sur son livret. Elle y ajoute ${{m}}~\\unit{€}$ par mois.', 'epargne', 's', '{{c}}', 's = s + {{m}}',
                      [TOURS + 'À chaque tour, `s = s + {{m}}` ajoute le versement du mois.', 'La variable `s` reçoit la somme de départ **avant** la boucle.'],
                      'Que fait-on chaque mois à la somme : on ajoute, ou on multiplie ? Et que vaut la variable avant le premier tour ?', [var('c', '50|80|100|150'), var('m', '15|20|25|30')], 'la somme, en euros, au bout de `n` mois'),
        ecrire_boucle('Une citerne contient ${{c}}~\\unit{L}$ d\'eau. On y prend ${{m}}~\\unit{L}$ par jour.', 'citerne', 'v', '{{c}}', 'v = v - {{m}}',
                      [TOURS + 'À chaque tour, `v = v - {{m}}` retire l\'eau prise dans la journée.', 'La variable `v` reçoit le volume de départ **avant** la boucle.'],
                      'Que fait-on chaque jour au volume : on retire, ou on multiplie ? Et que vaut la variable avant le premier tour ?', [var('c', '1000|1500|2000'), var('m', '30|40|50|60')], 'le volume d\'eau, en litres, au bout de `n` jours')],
       [{'c': 100, 'm': 20}, {'c': 1500, 'm': 40}], options=ALGO, level=4, delay=180)
