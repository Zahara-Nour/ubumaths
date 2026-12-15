# Découpage et composition des séries de « Prévoir à partir de données : l'ajustement affine » (1re générale)
# m = (id8, quantité[, variations retenues, numérotées depuis 0]) ; « ecrire » = modèles à écrire ;
# « note » = recommandation ; dans les notes, les variations sont numérotées depuis 1, comme dans l'appli.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = bilan).
# Arbre (prod, 2026-12-15) : 9 points reliés au modèle de chapitre d2bf309e.
#   Statistiques (e00fbb8a) › Tableaux croisés (6924738e) : 001 ; › tableau croisé d'effectifs (20901f3c) ;
#   › fréquences marginales et conditionnelles (794d04f6) ; Statistiques › Représenter des données (d5f49f81) : 006 ;
#   Statistiques › Statistique à deux variables (492d0ee4) › nuage de points (e3b66731) : 002 ; › point moyen
#   (18fac696) : 004, 008 ; › ajustement affine (61aaeaa9) : 003, 005, 007, 045.
# BO 1re générale, « Analyse de l'information chiffrée » : ni démonstration ni algorithme ; « plusieurs ajustements
# sont proposés (au jugé, droite de Mayer, moindres carrés) mais aucune connaissance théorique n'est attendue ».
# Chapitre voisin déjà fait : T_COMP-ajustement.json (Tle comp.), dont on reprend les Cours et Méthodes sans théorie.
import json
import sys

P1, P2 = 'Deux caractères qualitatifs', 'Deux caractères quantitatifs'
NIVEAU = '1ère G'
S = [
 # ── Partie 1 : Deux caractères qualitatifs ─────────────────────────────────────────────────────────────
 dict(p=P1, g="Tableau croisé d'effectifs", r="tableau croisé d'effectifs", t='Cours',
  m=[('7c28efae', 1, [2])], ecrire=[
  "C1 · « Cours : tableau croisé, vrai ou faux » (vrai/faux, 4 var. : une case compte les individus qui ont les deux "
  "modalités ; les totaux sont les marges ; la somme des totaux d'une ligne et d'une colonne n'est pas l'effectif "
  "total ; le total des totaux de ligne = celui des totaux de colonne = l'effectif total) ×3 — 1GEN-001"],
  note="7c28efae v3 (2de) : un caractère est-il qualitatif ou quantitatif, la première question du chapitre. "
       "4 questions."),
 dict(p=P1, g="Tableau croisé d'effectifs", r="tableau croisé d'effectifs", t='Applications',
  m=[('eb0dcd85', 3), ('89e928a4', 2), ('2405ca31', 3), ('b6ab5599', 1)], ecrire=[],
  note="Lire une case, une marge, l'effectif total (2de) ; compléter les cases cachées (2de) ; ranger des données "
       "brutes dans le tableau (1re techno) ; compléter à partir de « p % des filles » (2de). 9 questions."),
 dict(p=P1, g='Fréquences marginales et conditionnelles', r='fréquences marginales et conditionnelles', t='Cours',
  m=[], ecrire=[
  "C2 · « Cours : fréquence marginale ou conditionnelle ? » (choix simple, 4 var. : une phrase « 40 % des élèves "
  "sont internes », « parmi les internes, 40 % sont des filles », « 40 % des filles sont internes », « 12 % des "
  "élèves sont des filles internes » → marginale, conditionnelle (sachant…), fréquence d'une case ; pièges : "
  "« parmi » oublié, sens de la conditionnelle inversé) ×3 — 1GEN-001"],
  note="Rien d'existant : les 2de « Reconnaître… » choisissent un quotient, c'est une démarche (Méthodes). "
       "3 questions."),
 dict(p=P1, g='Fréquences marginales et conditionnelles', r='fréquences marginales et conditionnelles', t='Méthodes',
  m=[('ba16b4f4', 2), ('d64946e4', 2)], ecrire=[
  "M1 · « Méthode : quelle fréquence pour comparer deux groupes ? » (choix simple, 3 var. : « les filles viennent-"
  "elles plus à vélo que les garçons ? » → comparer la part de vélo parmi les filles et parmi les garçons ; pièges : "
  "comparer les effectifs, diviser par l'effectif total, comparer la part des filles parmi les cyclistes) ×2 — "
  "1GEN-001"],
  note="Choisir le quotient au bon dénominateur, sans calculer (2de), puis la fréquence qui répond à une question "
       "de comparaison : le geste du chapitre. 6 questions."),
 dict(p=P1, g='Fréquences marginales et conditionnelles', r='fréquences marginales et conditionnelles',
  t='Applications', m=[('62105594', 2), ('ed96107e', 2)], ecrire=[],
  note="Fréquence marginale et conditionnelle, en pourcentage ou en fraction (2de). 4 questions."),
 dict(p=P1, g='Comparer deux groupes', r='Tableaux croisés', t='Cours',
  m=[], ecrire=[
  "C3 · « Cours : comparer deux groupes, vrai ou faux » (vrai/faux, 4 var. : deux groupes d'effectifs différents "
  "se comparent en proportions, pas en effectifs ; un diagramme circulaire montre des parts ; deux diagrammes en "
  "barres d'effectifs peuvent tromper si les groupes n'ont pas le même effectif ; une proportion plus grande ne veut "
  "pas dire un effectif plus grand) ×3 — 1GEN-001"],
  note="L'idée du BO (« analyse du croisement par représentation graphique ») ; rien d'existant. 3 questions."),
 dict(p=P1, g='Comparer deux groupes', r='Tableaux croisés', t='Applications',
  m=[('9bedbaf4', 2, [0, 3]), ('9852d62c', 3)], ecrire=[],
  note="9bedbaf4 v1, v4 (1re G) : part d'un groupe lue sur un diagramme, effectif retrouvé d'un pourcentage ; "
       "9852d62c (1re spé, 1re techno) : effectif ↔ angle d'un secteur, choisir le bon diagramme. 5 questions."),
 dict(p=P1, g='Comparer deux groupes', r='Tableaux croisés', t='Problèmes',
  m=[('9bedbaf4', 1, [1, 2])], ecrire=[
  "P1 · « Problème : comparer deux groupes avec un tableau croisé » (saisie et choix, 3 var., contextes du BO : "
  "malades selon la vaccination, emploi selon le diplôme, mode de transport selon l'âge ; case 1 : la fréquence "
  "conditionnelle d'un groupe en %, case 2 : celle de l'autre, case 3 : la conclusion en choix) ×3 — 1GEN-001"],
  note="9bedbaf4 v2, v3 : en proportion, qui vient le plus à vélo (le piège des effectifs). 4 questions."),
 dict(p=P1, g='Tableur', r='Représenter des données', t='Applications',
  m=[('2e898e54', 4)], ecrire=[],
  note="Formules d'un tableau croisé (total de ligne, de colonne, référence bloquée), choix du diagramme (1re G, "
       "1GEN-006). 4 questions. Série à part : le tableur est une capacité du BO à lui seul."),
 dict(p=P1, g=None, r='Statistiques', t='Bilan',
  m=[('7c28efae', 1, [2]), ('eb0dcd85', 1), ('89e928a4', 1), ('2405ca31', 1), ('b6ab5599', 1), ('ba16b4f4', 1),
     ('d64946e4', 1), ('62105594', 1), ('ed96107e', 1), ('9bedbaf4', 1), ('9852d62c', 1), ('2e898e54', 1)],
  ecrire=[],
  note="Une question par modèle, plus une par modèle neuf (C1, C2, M1, C3, P1). Notion : « Statistiques » (nœud "
       "commun de « Tableaux croisés » et de « Représenter des données »). Aucun programme : les deux modèles "
       "Python de 2de (82101744, e5da67bb) sont écartés."),
 # ── Partie 2 : Deux caractères quantitatifs ────────────────────────────────────────────────────────────
 dict(p=P2, g='Nuage de points', r='nuage de points', t='Cours',
  m=[('f00a198a', 1), ('7461bb44', 3, [1, 2, 3])], ecrire=[],
  note="Carte (Tle comp.) ; 7461bb44 v2 à v4 (1re G) : tendance, ajustement affine adapté ou non. Comme en Tle "
       "comp. 3 questions + 1 carte."),
 dict(p=P2, g='Nuage de points', r='nuage de points', t='Applications',
  m=[('f3cb0c7a', 3), ('7461bb44', 1, [0])], ecrire=[],
  note="Placer les points d'un tableau (1re G), lire une valeur sur le nuage. 4 questions."),
 dict(p=P2, g='Point moyen', r='point moyen', t='Cours',
  m=[('49d6cb57', 1, [0]), ('a625b2ba', 2, [0, 1])], ecrire=[],
  note="Carte v1 et choix v1, v2 (Tle comp.) ; la carte v2 et le choix v3 (« la droite des moindres carrés passe "
       "par G ») sont écartés : connaissance théorique, hors BO de 1re G. 2 questions + 1 carte."),
 dict(p=P2, g='Point moyen', r='point moyen', t='Applications',
  m=[('1c65d58e', 3), ('4f328c8c', 2, [0, 2])], ecrire=[],
  note="Coordonnées de G par le calcul (1GEN-008), placer G, reconnaître G (1re G). 5 questions."),
 dict(p=P2, g='Ajustement affine', r='ajustement affine', t='Cours',
  m=[], ecrire=[
  "C4 · « Cours : ajuster un nuage par une droite (carte) » (carte, 2 var. : au jugé (droite proche des points, "
  "autant au-dessus qu'au-dessous) et droite de Mayer (deux groupes de même effectif, droite par leurs deux points "
  "moyens) ; droite donnée par la calculatrice (moindres carrés), sans théorie) ×1 — 1GEN-003",
  "C5 · « Cours : ajustement affine, vrai ou faux » (vrai/faux, 4 var. : la droite d'ajustement passe par tous les "
  "points (F) ; la droite de Mayer passe par le point moyen G (V) ; deux personnes qui ajustent au jugé trouvent la "
  "même droite (F) ; dans y = ax + b, a est la variation moyenne de y quand x augmente de 1 (V)) ×3 — 1GEN-003"],
  note="Les Cours de Tle comp. (72224c16, 48e2e682) parlent de la droite des moindres carrés et de sa formule : "
       "hors BO de 1re G (« aucune connaissance théorique »). 3 questions + 1 carte."),
 dict(p=P2, g='Ajustement affine', r='ajustement affine', t='Méthodes',
  m=[], ecrire=[
  "M2 · « Méthode : la droite de Mayer (étapes) » (étapes à ranger, 2 var. : Mayer (partager en deux groupes de "
  "même effectif, point moyen de chaque groupe, coefficient directeur par les deux points, ordonnée à l'origine, "
  "équation) ; droite par G de coefficient directeur donné (calculer G, écrire ȳ = a x̄ + b, en déduire b)) ×2 — "
  "1GEN-007"],
  note="La démarche de 3fec6b41 v1, v2 et 4f328c8c v2, sans le calcul. 2 questions."),
 dict(p=P2, g='Ajustement affine', r='ajustement affine', t='Applications',
  m=[('3fec6b41', 4), ('49fac266', 2), ('4f328c8c', 1, [1])], ecrire=[],
  note="3fec6b41 (1re G) : Mayer (v1, v2), au jugé (v3 à v5), coefficients de la calculatrice arrondis (v6) ; "
       "interpréter a et b (1re G) ; b par G (4f328c8c v2). 7 questions."),
 dict(p=P2, g='Interpoler, extrapoler', r='ajustement affine', t='Cours',
  m=[('ef8ade24', 3, [0, 1, 2]), ('583d6552', 1)], ecrire=[],
  note="Interpolation ou extrapolation (1re G, v1 à v3) et la carte de Tle comp. 3 questions + 1 carte."),
 dict(p=P2, g='Interpoler, extrapoler', r='ajustement affine', t='Méthodes',
  m=[('387e71e4', 2, [0, 1])], ecrire=[],
  note="Estimer y en une année (rang), trouver l'année d'un seuil (Tle comp., v1, v2) ; v3 (z = ln y) écartée. "
       "2 questions."),
 dict(p=P2, g='Interpoler, extrapoler', r='ajustement affine', t='Applications',
  m=[('a573d517', 3)], ecrire=[],
  note="Estimer y pour x donné, x pour y donné, avec un rang d'année (1re G, 1GEN-045). 3 questions."),
 dict(p=P2, g='Interpoler, extrapoler', r='ajustement affine', t='Problèmes',
  m=[('ef8ade24', 1, [3]), ('ffabe2ce', 3)], ecrire=[
  "P2 · « Problème : ajuster par la droite de Mayer, puis prévoir » (saisie, 3 var., contextes du BO : niveau "
  "moyen des océans, population d'une ville, émissions de gaz à effet de serre ; tableau de 6 relevés par rang "
  "d'année ; case 1 : a, case 2 : b, case 3 : l'estimation pour une année future) ×3 — 1GEN-045"],
  note="Extrapolation lointaine peu fiable (ef8ade24 v4) ; valeur future et année d'un seuil (ffabe2ce, Tle comp. : "
       "l'année manque dans son énoncé, écart V307, corrigé dans le lot) ; P2 enchaîne ajustement et prévision. "
       "7 questions."),
 dict(p=P2, g=None, r='Statistique à deux variables', t='Bilan',
  m=[('7461bb44', 1, [1, 2, 3]), ('f3cb0c7a', 1), ('a625b2ba', 1, [0, 1]), ('1c65d58e', 1), ('4f328c8c', 1, [0, 2]),
     ('3fec6b41', 1), ('49fac266', 1), ('ef8ade24', 1, [0, 1, 2]), ('387e71e4', 1, [0, 1]), ('a573d517', 1),
     ('ffabe2ce', 1)], ecrire=[],
  note="Une question par modèle, plus une par modèle neuf (C5, M2, P2), sans carte. Notion : « Statistique à deux "
       "variables »."),
]

PREPARATION = [dict(titre=f'{NIVEAU} · Préparation · Proportions et moyennes',
  m=[('45a3c8bd', 1), ('526af634', 1, [0]), ('5b3bef9f', 2, [0, 2]), ('d751d7b3', 1, [3]), ('8a679d73', 1, [4]),
     ('c2497d96', 1, [0])],
  note="Proportion d'une partie dans un tout (carte, méthode, calcul ; 2de), somme = effectif × moyenne, moyenne "
       "d'un tableau d'effectifs (2de, 4e) : ce que demandent les fréquences conditionnelles et le point moyen. "
       "niveauxPreparation : 2, 4.")]

ECARTES = {
 'droite des moindres carrés (72224c16, 48e2e682, 726c15b3, 43f1fd84, f88cc70d, e65efb64)':
  "« aucune connaissance théorique n'est attendue » (BO de 1re G)",
 'a625b2ba v3, 49d6cb57 v2': "« la droite des moindres carrés passe par G » : même raison",
 '582f94b1': "démonstration de Tle comp. ; le BO de 1re G n'en liste aucune",
 'corrélation (a6cc7712, 860f59fc, a7bd6deb, c47843f3, c8ab29ff)': "hors programme de 1re G",
 'changement de variable (17f35a67, 80850db7, …)': "hors programme de 1re G (Tle comp., Tle techno)",
 '387e71e4 v3': "z = ln y",
 '82101744, e5da67bb': "programmes Python (2de) : aucun algorithme au BO de cette partie",
 'diagrammes du cycle 3 et de 5e (98db0948, 86e43598, …)': "un seul caractère : automatismes, pas le croisement",
}

NEUFS = {'C1': 3, 'C2': 3, 'M1': 2, 'C3': 3, 'P1': 3, 'C4': 1, 'C5': 3, 'M2': 2, 'P2': 3}
CARTES = {'f00a198a', '49d6cb57', '583d6552', '45a3c8bd', 'C4'}


def neufs_de(s):
    return [e.split(' ·')[0] for e in s['ecrire']]


def total_serie(s):
    existants = sum(q for i, q, *_ in s['m'] if i not in CARTES)
    if s['t'] == 'Bilan':
        neufs = [n for x in S if x['p'] == s['p'] for n in neufs_de(x) if n not in CARTES]
        return existants + len(neufs)
    return existants + sum(NEUFS[n] for n in neufs_de(s) if n not in CARTES)


def titre(s):
    if s['t'] == 'Bilan':
        return f"{NIVEAU} · {s['p']} · Bilan"
    return f"{NIVEAU} · {s['g']} · {s['t']}"


if __name__ == '__main__':
    if len(sys.argv) > 1:
        json.dump({'series': S, 'preparation': PREPARATION, 'ecartes': ECARTES}, open(sys.argv[1], 'w'),
                  ensure_ascii=False, indent=1)
    tot = 0
    for s in S:
        k = total_serie(s)
        tot += k
        cartes = sum(q for i, q, *_ in s['m'] if i in CARTES) + sum(1 for n in neufs_de(s) if n in CARTES)
        print(f"{titre(s):62} {k:3}" + (f" (+{cartes} carte)" if cartes else ''))
    prep = sum(q for i, q, *_ in PREPARATION[0]['m'] if i not in CARTES)
    print('Préparation', prep, '(+1 carte) — total', tot + prep, '— séries', len(S) + 1,
          '— à écrire', sum(len(s['ecrire']) for s in S))
