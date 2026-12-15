"""Ajoute les erreurs prévues aux 9 modèles publiés repris dans les séries du chapitre « la proportionnalité » (6e).

Chantier series-6e-proportionnalite, section « Erreurs prévues des modèles publiés : phase 0 » du journal ; phase 0
validée par David le 2026-12-14. Source : l'instantané de prod `scripts/questions/6e-series-proportionnalite-publies/`
(export du 2026-12-14) ; sortie : `scripts/questions/6e-series-proportionnalite-erreurs/`, lot
`proportionnalite-erreurs-6` de `scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des cases retenues dans les séries et signalées par `question:specs` (« aucune
erreur prévue »), et les `testSpecs` (une spec `incorrect` par erreur, avec son message). Rien d'autre.

Messages sans formule ni variable, pour qu'ils ne soient pas réécrits à la résolution.
4b080eed et e0ccaf84 n'ont aucune variable déclarée : les specs reprennent les variables de leurs specs existantes.

Usage : python3 docs/wip/questions/series-6e-proportionnalite-erreurs.py
"""
import copy
import json
import os

SOURCE = 'scripts/questions/6e-series-proportionnalite-publies'
SORTIE = 'scripts/questions/6e-series-proportionnalite-erreurs'


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

M_ORDRE = ('Tu as recopié les prix dans l\'ordre de l\'énoncé : cherche le prix qui va avec le nombre de cahiers'
           ' de cette ligne.')
M_NOMBRE_CAHIERS = 'Tu as recopié le nombre de cahiers : la case attend un prix, en euros.'
M_UN_CAHIER = 'Tu as donné le prix d\'un seul cahier : la case attend le prix de tous les cahiers de la ligne.'

M_PRIX_RECOPIE = ('Tu as recopié un prix du tableau : on cherche le nombre par lequel on multiplie la masse pour'
                  ' obtenir le prix.')
M_ECART = ('Tu as calculé ce qu\'on ajoute à la masse : en proportionnalité, on passe de la masse au prix en'
           ' multipliant, pas en ajoutant.')

M_ADDITIF = ('Tu as ajouté le même nombre aux deux lignes : en proportionnalité, on multiplie toujours par le même'
             ' nombre, on n\'ajoute pas.')
M_COEFFICIENT = ('Tu as donné le nombre par lequel on multiplie : il faut encore l\'appliquer au nombre de la'
                 ' colonne.')
M_RECOPIE_CASE = 'Tu as recopié un nombre du tableau : ce n\'est pas celui de la case cherchée.'
M_MULTIPLIE = ('Tu as multiplié au lieu de diviser : pour revenir de la deuxième ligne à la première, on divise par'
               ' le même nombre.')

M_INVERSE = ('Tu as fait l\'opération inverse : relis la phrase, le nombre cherché est celui qui vient après'
             ' « de ».')
M_RECOPIE_NOMBRE = 'Tu as recopié le nombre de l\'énoncé : le nombre cherché n\'est pas le même.'

M_AJOUTE = ('Tu as ajouté au lieu de multiplier : à chaque minute, le cœur bat le même nombre de fois, il faut'
            ' compter ce nombre autant de fois qu\'il y a de minutes.')
M_PAR_MINUTE = 'Tu as donné le nombre de battements en une minute : la question porte sur plusieurs minutes.'

M_PRIX_FOIS_MASSE = ('Tu as multiplié le prix par la masse : le prix au kilo est le prix d\'un seul kilo, on'
                     ' partage le prix entre les kilos.')
M_PRIX_TOTAL = 'Tu as recopié le prix payé : il est pour plusieurs kilos, pas pour un seul.'
M_SOUSTRAIT = ('Tu as soustrait la masse du prix : on ne mélange pas des euros et des kilos, on partage le prix'
               ' entre les kilos.')

M_FOIS_SEUL = ('Tu as trouvé combien de fois plus d\'argent on a : il faut encore multiplier le nombre d\'objets'
               ' de l\'énoncé par ce nombre de fois.')
M_PRIX_UN = ('Tu as divisé par le nombre d\'objets au lieu du prix : relis ce que coûte un objet, puis cherche'
             ' combien on en achète.')
M_SOMME = 'Tu as additionné : avec plusieurs fois plus d\'argent, on achète plusieurs fois plus d\'objets.'

M_FOIS_SEUL_H = ('Tu as trouvé combien de fois plus d\'eau s\'échappe : il faut encore multiplier la durée de'
                 ' l\'énoncé par ce nombre de fois.')
M_DUREE_UNE = ('Tu as utilisé ce qui s\'échappe en une heure au lieu de la durée de l\'énoncé : multiplie la durée'
               ' donnée par le nombre de fois plus d\'eau.')

M_UNITE_ECHELLE = ('Vérifie l\'unité : tu as multiplié par l\'échelle, mais le résultat est en centimètres ; écris-le'
                   ' dans l\'unité demandée.')
M_UNITE_DOUBLE = ('Tu as converti deux fois : le produit par l\'échelle est déjà dans l\'unité de l\'échelle.')
M_AJOUTE_ECHELLE = ('Tu as ajouté au lieu de multiplier : chaque centimètre de la carte représente la longueur de'
                    ' l\'échelle.')
M_RECOPIE_CARTE = ('Tu as recopié la longueur mesurée sur la carte : la longueur réelle est bien plus grande.')

M_SANS_DIVISER = ('Tu as seulement converti la longueur réelle en centimètres : il faut encore la diviser par ce'
                  ' que représente un centimètre de la carte.')
M_DIVISE_SANS_CONVERTIR = ('Tu as divisé sans convertir : écris d\'abord la longueur réelle et l\'échelle dans la'
                           ' même unité.')
M_MULTIPLIE_CARTE = ('Tu as multiplié au lieu de diviser : sur la carte, la longueur est plus petite qu\'en'
                     ' vrai.')

M_FOIS_NOMBRE = ('Tu as multiplié le prix par le nombre d\'objets : on le multiplie par le nombre de fois plus'
                 ' d\'objets.')
M_ADDITIF_PRIX = ('Tu as ajouté au prix le nombre d\'objets en plus : en proportionnalité, on multiplie, on'
                  ' n\'ajoute pas.')
M_AJOUTE_FOIS = ('Tu as ajouté le nombre de fois au prix : avec plusieurs fois plus d\'objets, le prix est'
                 ' multiplié par ce nombre.')

M_AJOUTE_OEUFS = ('Tu as ajouté le nombre d\'œufs à la masse de farine : on ne mélange pas des œufs et des grammes,'
                  ' cherche la farine pour les œufs en plus.')
M_FARINE_PART = ('Tu as donné la farine pour les œufs en plus seulement : il faut aussi celle des œufs de'
                 ' l\'énoncé.')
M_FOIS_PART = ('Tu as multiplié la masse donnée par le nombre de parts : on ajoute une seule part de farine, pas'
               ' plusieurs fois toute la masse.')

# ---------------------------------------------------------------------------------------------
# Erreurs : id8 → [(variation, case, [erreurs])], variations depuis 0
# ---------------------------------------------------------------------------------------------

ERREURS = {
    # 3838457d v1 : prix donnés dans l'ordre q2, q3, q1 ; cases q1·p, q2·p, q3·p.
    # 3838457d v2 : coefficient p, masse m1 → prix m1·p.
    '3838457d': [
        (0, 0, [E('{{eval:q2*p}}', M_ORDRE, 'Ordre de l\'énoncé'), E('{{q1}}', M_NOMBRE_CAHIERS, 'Nombre recopié'),
                E('{{p}}', M_UN_CAHIER, 'Prix d\'un cahier')]),
        (0, 1, [E('{{eval:q3*p}}', M_ORDRE, 'Ordre de l\'énoncé'), E('{{q2}}', M_NOMBRE_CAHIERS, 'Nombre recopié'),
                E('{{p}}', M_UN_CAHIER, 'Prix d\'un cahier')]),
        (0, 2, [E('{{eval:q1*p}}', M_ORDRE, 'Ordre de l\'énoncé'), E('{{q3}}', M_NOMBRE_CAHIERS, 'Nombre recopié'),
                E('{{p}}', M_UN_CAHIER, 'Prix d\'un cahier')]),
        (1, 0, [E('{{eval:m1*p}}', M_PRIX_RECOPIE, 'Prix recopié'), E('{{eval:m1*p-m1}}', M_ECART, 'Écart additif')]),
    ],
    # 4b080eed v1 : a → ?, b → b·c ; réponse a·c. v3 : a → a·c, ? → b·c ; réponse b.
    '4b080eed': [
        (0, 0, [E('{{eval:a+b*c-b}}', M_ADDITIF, 'Raisonnement additif'), E('{{c}}', M_COEFFICIENT, 'Coefficient'),
                E('{{eval:b*c}}', M_RECOPIE_CASE, 'Nombre recopié')]),
        (2, 0, [E('{{eval:b*c-a*c+a}}', M_ADDITIF, 'Raisonnement additif'),
                E('{{eval:b*c*c}}', M_MULTIPLIE, 'Multiplié au lieu de divisé'),
                E('{{c}}', M_COEFFICIENT, 'Coefficient')]),
    ],
    # 7981dab0 v2 : « X est le double (quadruple, moitié, tiers, quart) de ? ».
    '7981dab0': [
        (1, 0, [E('{{if:r<2|{{eval:(2+2*r)*(2+2*r)*n}}|{{eval:n/r}}}}', M_INVERSE, 'Opération inverse'),
                E('{{if:r<2|{{eval:(2+2*r)*n}}|{{n}}}}', M_RECOPIE_NOMBRE, 'Nombre recopié')]),
    ],
    # d960edfb v2 : b battements par minute, en n minutes ; v3 : m kg coûtent t €, prix au kilo p.
    'd960edfb': [
        (1, 0, [E('{{eval:b+n}}', M_AJOUTE, 'Addition'), E('{{b}}', M_PAR_MINUTE, 'Une minute')]),
        (2, 0, [E('{{eval:t*m}}', M_PRIX_FOIS_MASSE, 'Multiplié'), E('{{t}}', M_PRIX_TOTAL, 'Prix recopié'),
                E('{{eval:t-m}}', M_SOUSTRAIT, 'Soustraction')]),
    ],
    # e0ccaf84 v2 : b objets coûtent a·b €, combien avec a·b·c € (b·c) ; v6 : a·b L en b h, a·b·c L en b·c h.
    'e0ccaf84': [
        (1, 0, [E('{{c}}', M_FOIS_SEUL, 'Nombre de fois'), E('{{eval:a*c}}', M_PRIX_UN, 'Divisé par le nombre'),
                E('{{eval:b+c}}', M_SOMME, 'Addition')]),
        (5, 0, [E('{{eval:(c)[h]}}', M_FOIS_SEUL_H, 'Nombre de fois'),
                E('{{eval:(a*c)[h]}}', M_DUREE_UNE, 'Débit au lieu de la durée')]),
    ],
    # 52bf3fb9 v1 : 1 cm → 10 cm, b cm sur la carte → b dm ; v5 : 1 cm → 1 km, b cm → b km.
    '52bf3fb9': [
        (0, 0, [E('{{eval:(10*b)[dm]}}', M_UNITE_ECHELLE, 'Unité non convertie'),
                E('{{eval:(b+10)[cm]}}', M_AJOUTE_ECHELLE, 'Addition'),
                E('{{c}}', M_RECOPIE_CARTE, 'Longueur recopiée')]),
        (4, 0, [E('{{c}}', M_RECOPIE_CARTE, 'Longueur recopiée'),
                E('{{eval:(100000*b)[km]}}', M_UNITE_DOUBLE, 'Converti deux fois')]),
    ],
    # 5e4e5e9d v1 : 1 cm → 10 cm, réel b dm → b cm ; v5 : 1 cm → 1 km, réel b km → b cm.
    '5e4e5e9d': [
        (0, 0, [E('{{eval:10*b}}', M_SANS_DIVISER, 'Sans diviser'), E('{{eval:b/10}}', M_DIVISE_SANS_CONVERTIR,
                                                                         'Divisé sans convertir'),
                E('{{eval:100*b}}', M_MULTIPLIE_CARTE, 'Multiplié')]),
        (4, 0, [E('{{eval:100000*b}}', M_SANS_DIVISER, 'Sans diviser'),
                E('{{eval:b/100000}}', M_DIVISE_SANS_CONVERTIR, 'Divisé sans convertir')]),
    ],
    # 5343077e v1 : n croissants à n·u centimes, k·n croissants ; v3 : q·h œufs → q·f g, (q + 1)·h œufs.
    '5343077e': [
        (0, 0, [E('{{eval:n*u*k*n/100;d}}', M_FOIS_NOMBRE, 'Multiplié par le nombre'),
                E('{{eval:n*u/100+(k-1)*n;d}}', M_ADDITIF_PRIX, 'Raisonnement additif'),
                E('{{eval:n*u/100+k;d}}', M_AJOUTE_FOIS, 'Ajouté le nombre de fois')]),
        (2, 0, [E('{{eval:q*f+h}}', M_AJOUTE_OEUFS, 'Œufs ajoutés'), E('{{f}}', M_FARINE_PART, 'Une part'),
                E('{{eval:q*f*(q+1)}}', M_FOIS_PART, 'Multiplié')]),
    ],
    # 1dd68bdd v2 : n croissants à P dixièmes d'euro, K = k·n croissants.
    '1dd68bdd': [
        (1, 0, [E('{{eval:P*K/10;d}}', M_FOIS_NOMBRE, 'Multiplié par le nombre'),
                E('{{eval:P/10+K-n;d}}', M_ADDITIF_PRIX, 'Raisonnement additif'),
                E('{{eval:P/10+k;d}}', M_AJOUTE_FOIS, 'Ajouté le nombre de fois')]),
    ],
}

# ---------------------------------------------------------------------------------------------
# Specs : une par erreur, (variation, variables, réponses saisies, message)
# ---------------------------------------------------------------------------------------------

V38 = {'p': 3, 'q1': 2, 'q2': 5, 'q3': 8}
V38b = {'p': 4, 'm1': 2, 'm2': 5, 'm3': 8}
V4B = {'a': 7, 'b': 9, 'c': 3, 'k': 1}
VE0 = {'a': 2.5, 'b': 4, 'c': 3}
V53 = {'k': 3, 'n': 4, 'u': 110, 'x': 22}
V53b = {'f': 300, 'h': 6, 'q': 2, 'z': 60}
V1D = {'K': 9, 'P': 36, 'k': 3, 'n': 3, 'u': 12}

SPECS = {
    '3838457d': [
        (0, V38, ['15', '15', '24'], M_ORDRE), (0, V38, ['2', '15', '24'], M_NOMBRE_CAHIERS),
        (0, V38, ['3', '15', '24'], M_UN_CAHIER),
        (0, V38, ['6', '24', '24'], M_ORDRE), (0, V38, ['6', '5', '24'], M_NOMBRE_CAHIERS),
        (0, V38, ['6', '3', '24'], M_UN_CAHIER),
        (0, V38, ['6', '15', '6'], M_ORDRE), (0, V38, ['6', '15', '8'], M_NOMBRE_CAHIERS),
        (0, V38, ['6', '15', '3'], M_UN_CAHIER),
        (1, V38b, ['8'], M_PRIX_RECOPIE), (1, V38b, ['6'], M_ECART),
    ],
    '4b080eed': [
        (0, V4B, ['25'], M_ADDITIF), (0, V4B, ['3'], M_COEFFICIENT), (0, V4B, ['27'], M_RECOPIE_CASE),
        (2, V4B, ['13'], M_ADDITIF), (2, V4B, ['81'], M_MULTIPLIE), (2, V4B, ['3'], M_COEFFICIENT),
    ],
    '7981dab0': [
        (1, {'n': 12, 'r': 3}, ['4'], M_INVERSE), (1, {'n': 12, 'r': 3}, ['12'], M_RECOPIE_NOMBRE),
        (1, {'n': 5, 'r': 0}, ['20'], M_INVERSE), (1, {'n': 5, 'r': 0}, ['10'], M_RECOPIE_NOMBRE),
    ],
    'd960edfb': [
        (1, {'b': 70, 'n': 3}, ['73'], M_AJOUTE), (1, {'b': 70, 'n': 3}, ['70'], M_PAR_MINUTE),
        (2, {'f': 0, 'm': 5, 'p': 3, 't': 15}, ['75'], M_PRIX_FOIS_MASSE),
        (2, {'f': 0, 'm': 5, 'p': 3, 't': 15}, ['15'], M_PRIX_TOTAL),
        (2, {'f': 0, 'm': 5, 'p': 3, 't': 15}, ['10'], M_SOUSTRAIT),
    ],
    'e0ccaf84': [
        (1, VE0, ['3'], M_FOIS_SEUL), (1, VE0, ['7{,}5'], M_PRIX_UN), (1, VE0, ['7'], M_SOMME),
        (5, VE0, ['3\\,\\mathrm{h}'], M_FOIS_SEUL_H), (5, VE0, ['7{,}5\\,\\mathrm{h}'], M_DUREE_UNE),
    ],
    '52bf3fb9': [
        (0, {'b1': 9, 'b2': 0}, ['90~\\unit{dm}'], M_UNITE_ECHELLE),
        (0, {'b1': 9, 'b2': 0}, ['19~\\unit{cm}'], M_AJOUTE_ECHELLE),
        (0, {'b1': 9, 'b2': 0}, ['9~\\unit{cm}'], M_RECOPIE_CARTE),
        (4, {'b1': 3, 'b2': 1}, ['30~\\unit{cm}'], M_RECOPIE_CARTE),
        (4, {'b1': 3, 'b2': 1}, ['3\\,000\\,000~\\unit{km}'], M_UNITE_DOUBLE),
    ],
    '5e4e5e9d': [
        (0, {'b1': 9}, ['900'], M_SANS_DIVISER), (0, {'b1': 9}, ['9'], M_DIVISE_SANS_CONVERTIR),
        (0, {'b1': 9}, ['9\\,000'], M_MULTIPLIE_CARTE),
        (4, {'b1': 4}, ['4\\,000\\,000'], M_SANS_DIVISER), (4, {'b1': 4}, ['0{,}0004'], M_DIVISE_SANS_CONVERTIR),
    ],
    '5343077e': [
        (0, V53, ['52{,}8'], M_FOIS_NOMBRE), (0, V53, ['12{,}4'], M_ADDITIF_PRIX), (0, V53, ['7{,}4'], M_AJOUTE_FOIS),
        (2, V53b, ['606'], M_AJOUTE_OEUFS), (2, V53b, ['300'], M_FARINE_PART), (2, V53b, ['1\\,800'], M_FOIS_PART),
    ],
    '1dd68bdd': [
        (1, V1D, ['32{,}4'], M_FOIS_NOMBRE), (1, V1D, ['9{,}6'], M_ADDITIF_PRIX), (1, V1D, ['6{,}6'], M_AJOUTE_FOIS),
    ],
}


def spec_json(vi, variables, answers, message):
    return {'description': 'Erreur prévue : ' + message, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()},
            'answers': answers,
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
print(len(ERREURS), 'modèles,', sum(len(e) for c in ERREURS.values() for _, _, e in c), 'erreurs,',
      sum(len(s) for s in SPECS.values()), 'specs écrits dans', SORTIE)
