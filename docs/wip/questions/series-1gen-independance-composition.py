# Découpage et composition des séries de « Répéter une expérience : l'indépendance » (1re générale)
# m = (id8, quantité[, variations retenues, numérotées depuis 0]) ; « ecrire » = modèles à écrire ;
# « note » = recommandation ; dans les notes, les variations sont numérotées depuis 1, comme dans l'appli.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = bilan).
# Arbre (prod, 2026-12-17) : 6 points reliés au modèle de chapitre 2410d7cc.
#   Probabilités › Probabilités conditionnelles (87b911ae) › indépendance (96c1d264) : 009, 012, 047 ;
#   › épreuves indépendantes successives (7f3ef718) : 010, 011, 046.
#   Autres nœuds de Probabilités conditionnelles : tableaux croisés (621ae782), arbres pondérés (fa23577f),
#   inversion du conditionnement (b99215bd), probabilités totales (7cbc2d4e).
# BO 1re générale, « Phénomènes aléatoires » : probabilité conditionnelle (tableau croisé, arbre pondéré),
# indépendance de deux évènements (utiliser, justifier), répétition de n ⩽ 4 épreuves de Bernoulli identiques et
# indépendantes (arbre, probabilités). Ni variable aléatoire, ni loi binomiale, ni « schéma de Bernoulli », ni
# formule des probabilités totales nommée ; ni démonstration ni algorithme exigibles.
import json
import sys

P1, P2 = 'Probabilités conditionnelles et indépendance', 'Répéter une épreuve'
COURT = {P1: 'Conditionnelles', P2: 'Répéter une épreuve'}
NIVEAU = '1ère G'
S = [
 # ── Partie 1 : Probabilités conditionnelles et indépendance ─────────────────────────────────────────────
 dict(p=P1, g='Probabilité conditionnelle', r='Probabilités conditionnelles', t='Cours',
  m=[('2d926c62', 1, [0]), ('526ea067', 2), ('73bbca44', 3, [0, 1, 2]), ('31096bae', 2, [0, 1, 2, 3]),
     ('e4f23d67', 2), ('85f4e5b0', 1, [0, 1])], ecrire=[],
  note="Carte de la définition (2de) ; définition, condition P(A) ≠ 0, événement « sachant » (2de) ; « et », "
       "« parmi », « sachant » (2de, v1 à v3 ; v4 = test, en arbres) ; traduire une phrase en notation (2de, v1 à v4 ; "
       "v5 demande P(B) par les probabilités totales) ; P_A(B) dans un tableau croisé (2de) ; vrai/faux P_A(B) = "
       "P_B(A), 0 ⩽ P_A(B) ⩽ 1 (2de, v1, v2). 10 questions + 1 carte."),
 dict(p=P1, g='Probabilité conditionnelle', r='Probabilités conditionnelles', t='Méthodes',
  m=[('2745226e', 3), ('406224a9', 3, [0, 1, 2, 3]), ('462d5ee0', 2, [0, 2])], ecrire=[],
  note="Dans un tableau croisé, quelle division (2de) ; un pourcentage, quelle probabilité (2de, v1 à v4 ; v5 "
       "redit v1 sur un tableau à trois lignes) ; P(A) et P(A ∩ B) connus, que calculer (2de, v1, v3). 8 questions."),
 dict(p=P1, g='Probabilité conditionnelle', r='Probabilités conditionnelles', t='Applications',
  m=[('f3e68e4b', 1), ('4016b05c', 2), ('cf548ea1', 1), ('77d6fedc', 2), ('289a085b', 2, [0, 1, 2, 3])], ecrire=[],
  note="Tableau croisé : P_A(B), P_B(A), intersection (2de) ; « parmi les… » (2de) ; P(A ∩ B) = P(A) × P_A(B) et "
       "réciproque (2de, v1 à v4 ; v5 et v6 sont des arbres et un diagramme). 8 questions."),
 dict(p=P1, g='Arbres pondérés', r='arbres pondérés', t='Cours',
  m=[('832ca79c', 3), ('f11b9fd9', 2, [0, 1]), ('253004ec', 2, [0, 1]), ('ad1e88e2', 2, [0, 2]),
     ('f1a41dfa', 1, [0])], ecrire=[],
  note="Ce que porte une branche (2de) ; règle du nœud (2de, v1, v2) ; probabilité d'un chemin (2de, v1, v2) ; "
       "formule du produit, et « P(A ∩ B) = P(A) × P(B) pour tous A, B » faux (2de, v1, v3 : prépare l'indépendance) ; "
       "P_A(B̄) = 1 − P_A(B) (2de, v1). 10 questions."),
 dict(p=P1, g='Arbres pondérés', r='arbres pondérés', t='Méthodes',
  m=[('1317fe6f', 3), ('8513366b', 3), ('209861fb', 1, [1]), ('23b6bb77', 2, [0, 1])], ecrire=[],
  note="Quel premier niveau pour l'arbre (2de) ; P(A) et P_A(B) connus, que calculer (2de) ; test de dépistage, "
       "étapes pour P_T(M) (2de, v2) ; quelle notation, P_M(T) ou P_T(M) (2de, v1, v2). 9 questions."),
 dict(p=P1, g='Arbres pondérés', r='arbres pondérés', t='Applications',
  m=[('b28f4a68', 1), ('9d7c4d98', 1), ('1cfc575d', 2, [0, 1, 2]), ('d7507e78', 2), ('5ba712bc', 2, [0, 1]),
     ('69a05f98', 2, [0, 3])], ecrire=[],
  note="Compléter l'arbre (2de) ; une pondération manquante (2de) ; probabilité d'un chemin (2de, v1 à v3) ; "
       "P_A(B) sur l'arbre (2de) ; P(B) par les deux chemins (1re spé, v1, v2 ; la formule n'est pas nommée dans "
       "l'énoncé) ; P_B(A) à partir de l'arbre (1re spé, v1, v4). 10 questions."),
 dict(p=P1, g='Arbres pondérés', r='arbres pondérés', t='Problèmes',
  m=[('a9c71276', 2), ('94b22887', 2), ('2c116f4d', 2, [0, 1]), ('6dd2f133', 1, [1])], ecrire=[],
  note="Tests médicaux, faux positifs (BO) : test de dépistage par l'arbre (1re spé), par un tableau croisé (2de) ; "
       "contrôle qualité, d'où vient la pièce (1re spé, v1, v2) ; réviser et réussir, construire l'arbre puis P(M) "
       "(1re spé, v2). 7 questions."),
 dict(p=P1, g='Indépendance', r='indépendance', t='Cours',
  m=[('21f42c7f', 2), ('6d12829c', 2, [0, 1]), ('f601bd17', 3), ('114abeb8', 2, [0, 1]), ('e88df3bb', 1, [1])],
  ecrire=[
  "C1 · « Cours : définition de deux évènements indépendants (carte) » (carte, 1 var. : A et B indépendants "
  "lorsque P(A ∩ B) = P(A) × P(B) ; si P(B) ≠ 0, cela revient à P_B(A) = P(A) ; savoir que B est réalisé ne change "
  "pas la probabilité de A) ×1 — 1GEN-009"],
  note="Définition (1re spé) ; l'indépendance en mots, P_A(B) = P(B) (1re spé, v1, v2) ; indépendants ou "
       "incompatibles (1re spé) ; contraires d'évènements indépendants (1re spé, v1, v2) ; sur un arbre aux "
       "branches égales (1re spé, v2). 10 questions + 1 carte (C1, neuve)."),
 dict(p=P1, g='Indépendance', r='indépendance', t='Méthodes',
  m=[('e88df3bb', 1, [2])], ecrire=[
  "M1 · « Méthode : A et B sont-ils indépendants, que comparer ? » (choix simple, 4 var. : on connaît P(A), P(B), "
  "P(A ∩ B) → comparer P(A ∩ B) et P(A) × P(B) ; un tableau croisé → comparer la fréquence de B parmi A à celle de "
  "B dans tout le tableau ; un arbre → comparer P_A(B) et P_Ā(B) ; P(A ∩ B) = 0 → incompatibles, donc pas "
  "indépendants si P(A), P(B) ≠ 0 ; pièges : comparer P(A) et P(B), P(A) + P(B) = 1, P(A ∩ B) = 0) ×3 — 1GEN-047",
  "M2 · « Méthode : A et B sont indépendants, quel calcul ? » (choix simple, 4 var. : P(A ∩ B) → P(A) × P(B) ; "
  "P_A(B) → P(B) ; P(Ā ∩ B) → (1 − P(A)) × P(B) ; P(A ∪ B) → P(A) + P(B) − P(A) × P(B) ; pièges : P(A) + P(B), "
  "P(A) × P_A(B) sans P_A(B), 0) ×3 — 1GEN-012"],
  note="Égalités qui prouvent l'indépendance, à cocher (1re spé, v3). Manquent : que comparer pour justifier, quelle "
       "formule pour utiliser (M1, M2 neufs). 7 questions."),
 dict(p=P1, g='Indépendance', r='indépendance', t='Applications',
  m=[('ebe7e788', 3), ('ab35bb06', 3), ('36010981', 2), ('82e6baff', 1, [1]), ('114abeb8', 1, [2])], ecrire=[],
  note="Tester l'indépendance par P(A ∩ B) (1re G) ; sur un tableau d'effectifs, et trouver l'effectif qui rend "
       "A et B indépendants (1re spé) ; P(A ∩ B) et P(A ∪ B) d'évènements indépendants (1re G) ; tableau des "
       "probabilités de deux évènements indépendants (1re spé, v2) ; P(Ā ∩ B) (1re spé, v3). 10 questions."),
 dict(p=P1, g=None, r='Probabilités conditionnelles', t='Bilan',
  m=[('526ea067', 1, [0]), ('2745226e', 1), ('4016b05c', 1), ('289a085b', 1, [0, 1]), ('832ca79c', 1),
     ('8513366b', 1), ('1cfc575d', 1, [0, 1, 2]), ('5ba712bc', 1, [0, 1]), ('69a05f98', 1, [0, 3]), ('a9c71276', 1),
     ('21f42c7f', 1), ('f601bd17', 1), ('ebe7e788', 1), ('ab35bb06', 1), ('36010981', 1)], ecrire=[],
  note="Une question par notion, plus M1 et M2 (neufs). Ni carte, ni programme, ni démonstration. Notion : "
       "Probabilités conditionnelles (nœud commun de ses trois groupes)."),
 # ── Partie 2 : Répéter une épreuve ────────────────────────────────────────────────────────────────────────
 dict(p=P2, g='Deux épreuves indépendantes', r='épreuves indépendantes successives', t='Cours',
  m=[('56a8a031', 4)], ecrire=[],
  note="Vrai/faux : deux dés, avec remise, sans remise, une simulation ne donne pas la probabilité exacte (3e). "
       "4 questions. (303aeac2, avec ou sans remise, est de Terminale : écarté.)"),
 dict(p=P2, g='Deux épreuves indépendantes', r='épreuves indépendantes successives', t='Applications',
  m=[('38fe4cd5', 2), ('fe6f5606', 2), ('2f4f4ae0', 2), ('b535b8fd', 1, [2]), ('22332630', 1, [0])], ecrire=[],
  note="Arbre pièce puis urne (2de) ; compléter l'arbre de deux épreuves (1re spé) ; probabilité lue sur l'arbre "
       "(1re spé) ; dé, pièce et urne (1re spé, v3) ; deux dés, probabilité lue sur le tableau (1re spé, v1). "
       "8 questions."),
 dict(p=P2, g="Répétition d'une épreuve de Bernoulli", r='épreuves indépendantes successives', t='Cours',
  m=[], ecrire=[
  "C2 · « Cours : répéter une épreuve de Bernoulli (carte) » (carte, 1 var. : épreuve à deux issues, succès de "
  "probabilité p, échec de probabilité 1 − p ; n répétitions identiques et indépendantes → arbre à 2^n chemins ; "
  "probabilité d'un chemin = produit des probabilités de ses branches) ×1 — 1GEN-010",
  "C3 · « Cours : répétition d'épreuves de Bernoulli, vrai ou faux » (vrai/faux et choix, 6 var. : lancer un dé et "
  "regarder « 6 ou non » est une épreuve de Bernoulli (V) ; tirer trois boules sans remise, ce sont trois épreuves "
  "identiques et indépendantes (F) ; l'arbre de trois répétitions a 6 chemins (F, 8) ; la probabilité de trois "
  "succès est 3p (F, p³) ; « au moins un succès » est le contraire de « que des échecs » (V) ; dans l'arbre, les "
  "branches d'un même niveau portent les mêmes probabilités (V)) ×4 — 1GEN-011"],
  note="Aucun cours publié dans les mots du BO de 1re G (les cours existants parlent de schéma, de loi ou de "
       "variable aléatoire : Terminale, 1re techno). C2 et C3 neufs. 4 questions + 1 carte."),
 dict(p=P2, g="Répétition d'une épreuve de Bernoulli", r='épreuves indépendantes successives', t='Méthodes',
  m=[], ecrire=[
  "M3 · « Méthode : répétition d'une épreuve de Bernoulli, quel calcul ? » (choix simple, 4 var., n ⩽ 4 : n succès "
  "→ p^n ; aucun succès → (1 − p)^n ; au moins un succès → 1 − (1 − p)^n ; exactement un succès sur 3 → "
  "3 × p × (1 − p)² ; pièges : n × p, 1 − p^n, p × (1 − p)² sans compter les chemins) ×3 — 1GEN-046"],
  note="Aucune méthode publiée hors Terminale. M3 neuf. 3 questions."),
 dict(p=P2, g="Répétition d'une épreuve de Bernoulli", r='épreuves indépendantes successives', t='Applications',
  m=[('42bb2d66', 2), ('f2ed0ea0', 2), ('d8c9cb60', 3), ('b535b8fd', 2, [0, 1]), ('d5780995', 2)], ecrire=[],
  note="Arbre de trois épreuves : compléter, lire (1re G) ; nombre de chemins, un chemin donné (1re G) ; exactement "
       "j succès, au moins un (1re G) ; trois succès, avec et sans l'arbre (1re spé, v1, v2) ; deux tirages avec "
       "remise, deux fléchettes, « au moins une fois » (1re G). 11 questions."),
 dict(p=P2, g="Répétition d'une épreuve de Bernoulli", r='épreuves indépendantes successives', t='Problèmes',
  m=[('4bd92a32', 2)], ecrire=[
  "P1 · « Problème : jeux de hasard, répéter une épreuve » (saisie, 4 var. : croix ou pile de d'Alembert, au moins "
  "un pile en deux lancers (3/4) ; pari du chevalier de Méré, au moins un 6 en quatre lancers, arrondi au millième ; "
  "QCM de 4 questions à k réponses, répondu au hasard : toutes justes ; contrôle de 3 pièces, défaut p : au moins "
  "une défectueuse. Erreurs : 1 − p^n ; n × p ; p^n (le contraire oublié)) ×3 — 1GEN-046"],
  note="Marche aléatoire sur une droite graduée, trois étapes (1re spé). P1 neuf, sur les jeux du BO (d'Alembert, "
       "Méré). 5 questions."),
 dict(p=P2, g=None, r='épreuves indépendantes successives', t='Bilan',
  m=[('56a8a031', 1, [1, 2]), ('38fe4cd5', 1), ('2f4f4ae0', 1), ('42bb2d66', 1), ('f2ed0ea0', 1), ('d8c9cb60', 1),
     ('d5780995', 1), ('b535b8fd', 1, [0, 1]), ('4bd92a32', 1)], ecrire=[],
  note="Une question par notion, plus C3, M3 et P1 (neufs). Ni carte, ni programme, ni démonstration. Notion : "
       "épreuves indépendantes successives (un seul nœud pour la partie)."),
]

PREPARATION = [
 dict(titre=f'{NIVEAU} · Préparation · Évènements et probabilités',
  m=[('72267870', 1), ('247fddd1', 2, [0, 3, 6]), ('964ccd10', 2, [0, 1]), ('cd2ffd9b', 2, [0, 1, 5]),
     ('2c0bc696', 1, [0])],
  note="Carte réunion et intersection (3e) ; évènement contraire, dont « au moins une fois » (2de, v1, v4, v7) ; "
       "vrai/faux réunion et intersection (3e, v1, v2) ; P(A ∪ B), P(A ∩ B), incompatibles (3e, v1, v2, v6) ; "
       "probabilité « et » dans un tableau d'effectifs (3e, v1). niveauxPreparation : 2, 3."),
]

ECARTES = {
 'formule des probabilités totales et partition nommées (699b1aae, 5dc47734, e0520082, 0bcf9fae, 12b902e5, '
 'ca014a7e, 57847ca4, 201e64fd)': "le BO de 1re G ne les nomme pas ; P(B) se lit sur l'arbre (5ba712bc)",
 'loi de Bernoulli, schéma de Bernoulli, variable aléatoire (ef34cc66, 530a04b2, 7bba4905, c9413261, 4d0ee639, '
 '77498f1b, 4ccf75c2)': "hors BO de 1re G (Terminale, 1re techno)",
 'modèles de Terminale (3dd0575e, d5491ef9, 303aeac2, ff607540, 553c3963, e82450c7, ea48f760, ecf4d46b, eb12ac14, '
 '883c9922, 7e357962, bd9b293f, 5925e666, 7f9366af, b500b44e)': "année suivante ; leur contenu est déjà couvert",
 'simulations et Python (2bf630e5, c7928fc7, 8319bfce, 957c2012)': "le BO de 1re G n'a pas d'algorithme exigible",
 'tirages sans remise (6ddd7dfc), Bayes (37737e58), inversion en étapes v1 (209861fb v1), données mélangées '
 '(201e64fd)': "au-delà des capacités de 1re G ; un seul cas de test de dépistage suffit",
 'doublons (23ceafb0, 82e6baff v1, 22332630 v2, 9d7c4d98 v2, v3, 253004ec v3, 289a085b v5, v6)':
  "même question qu'un modèle retenu",
}

NEUFS = {'C1': 0, 'M1': 3, 'M2': 3, 'C2': 0, 'C3': 4, 'M3': 3, 'P1': 3}
BILAN_NEUFS = {P1: ['M1', 'M2'], P2: ['C3', 'M3', 'P1']}
CARTES = {'2d926c62', '72267870'}


def neufs_de(s):
    return [e.split(' ·')[0] for e in s['ecrire']]


def total_serie(s):
    existants = sum(q for i, q, *_ in s['m'] if i not in CARTES)
    if s['t'] == 'Bilan':
        return existants + len(BILAN_NEUFS[s['p']])
    return existants + sum(NEUFS[n] for n in neufs_de(s))


def titre(s):
    if s['t'] == 'Bilan':
        return f"{NIVEAU} · {s['p']} · Bilan"
    return f"{NIVEAU} · {s['g']} · {s['t']}"


def pour_la_page():
    series = [dict(s, n=total_serie(s), titre=titre(s)) for s in S]
    for p in PREPARATION:
        series.append(dict(p='Préparation', g=p['titre'].split(' · ')[-1], r=None, t='Préparation', m=p['m'],
                           ecrire=[], note=p['note'], titre=p['titre'],
                           n=sum(q for i, q, *_ in p['m'] if i not in CARTES)))
    return series


if __name__ == '__main__':
    if len(sys.argv) > 1:
        json.dump({'series': pour_la_page(), 'ecartes': ECARTES}, open(sys.argv[1], 'w'),
                  ensure_ascii=False, indent=1)
    tot = 0
    for s in S:
        k = total_serie(s)
        tot += k
        print(f"{titre(s):80} {k:3}")
    prep = sum(q for p in PREPARATION for i, q, *_ in p['m'] if i not in CARTES)
    print('Préparation', prep, '(+1 carte) — total', tot + prep, '— séries', len(S) + len(PREPARATION),
          '— à écrire', sum(len(s['ecrire']) for s in S))
