# Découpage et composition des séries de « Prévoir le nombre de succès sur plusieurs essais : la loi binomiale »
# (Tle spé, chapitre 9)
# m = (id8, quantité) ou (id8, quantité, [variations retenues, numérotées depuis 0]) ;
# « ecrire » = modèles à écrire (N1…, phase 0 du lot) ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# t = 'Bilan' : un exemplaire de chaque modèle évaluable des séries de la partie (ni carte, ni démonstration,
# ni programme, ni « Pour aller plus loin »), plus une question de chaque neuf évaluable.
# t = 'Préparation' : section « Préparation » (niveauxPreparation ["1_SPE"]).
# Règles propres au chapitre : ni espérance ni variance (de la loi de Bernoulli ou de la loi binomiale) : ch. 14,
# comme le BO (rubrique « Sommes de variables aléatoires ») ; ni n-uplets ni coefficients binomiaux pour eux-mêmes
# (ch. 2, Dénombrement) ; ni marche aléatoire (TSPE-535, 538 : ch. 14).
import json
import sys

P1 = "Successions d'épreuves"
P2 = 'Schéma de Bernoulli et loi binomiale'
EI = 'épreuves indépendantes successives'
PC = 'Probabilités conditionnelles'
SB = 'schéma de Bernoulli'
EL = 'expression de la loi'
LB = 'Loi binomiale'
S = [
 # --- Partie 1 : Successions d'épreuves ----------------------------------------------------------------------
 dict(p=P1, g='Épreuves indépendantes', r=EI, t='Cours', m=[('21822e75', 2), ('bd9b293f', 1, [2])], ecrire=[
  "N1 Carte : succession d'épreuves indépendantes — univers = produit cartésien des univers, une issue = un n-uplet (x₁, …, xₙ), probabilité d'une issue = produit des probabilités des xᵢ, arbre (même sous-arbre à chaque nœud d'un niveau) — TSPE-501",
  "N2 Vrai ou faux (4 var. : P((x₁, x₂, x₃)) = P(x₁) × P(x₂) × P(x₃) si les épreuves sont indépendantes — vrai ; la probabilité d'une issue est la somme des probabilités des composantes — faux ; dans l'arbre d'épreuves indépendantes, les branches d'un même niveau portent les mêmes probabilités, quel que soit le chemin — vrai ; deux tirages sans remise sont indépendants — faux) ×2 — TSPE-612"],
  note="6 questions : la carte, deux vrai ou faux, éléments et cardinal de A × B (21822e75, 2 var.), écriture de l'univers (bd9b293f v3). Aucun Cours aujourd'hui sur le modèle des épreuves indépendantes (TSPE-501)."),
 dict(p=P1, g='Épreuves indépendantes', r=EI, t='Méthodes', m=[('303aeac2', 2)], ecrire=[
  "N3 « Quel calcul ? » sans calculer (choix simple, 4 var. : une issue précise → produit le long du chemin ; « au moins un succès » → événement contraire, 1 − (1 − p)ⁿ ; « exactement un succès sur trois » → somme de trois chemins de même probabilité ; épreuves non indépendantes → arbre pondéré et probabilités conditionnelles) ×2 — TSPE-507"],
  note="4 questions : reconnaître une succession d'épreuves indépendantes (303aeac2, 2 var.), puis choisir le calcul. Aucune Méthode aujourd'hui sur le calcul."),
 dict(p=P1, g='Épreuves indépendantes', r=EI, t='Applications',
  m=[('bd9b293f', 2, [0, 1]), ('eb12ac14', 2), ('7e357962', 2), ('883c9922', 1, [0]), ('b535b8fd', 2)], ecrire=[],
  note="9 questions : nombre d'issues (produit cartésien), arbre (chemins, indépendance), probabilité d'une issue, compléter l'arbre de trois épreuves indépendantes, trois épreuves (archer, dé + pièce + urne). Rien à écrire."),
 dict(p=P1, g='Épreuves indépendantes', r=EI, t='Problèmes', m=[('e82450c7', 3), ('d5780995', 2)], ecrire=[],
  note="5 questions : composants en série ou en parallèle, trois épreuves de réussites différentes (e82450c7), « au moins une fois » en deux tirages (d5780995)."),
 dict(p=P1, g='Épreuves quelconques', r=PC, t='Cours',
  m=[('832ca79c', 1), ('f11b9fd9', 2, [0, 1]), ('253004ec', 1, [0]), ('5dc47734', 1, [0, 2])], ecrire=[
  "N4 Carte : succession de deux ou trois épreuves quelconques — arbre pondéré (au 2e niveau, des probabilités conditionnelles), règle du nœud, probabilité d'un chemin = produit, formule des probabilités totales sur une partition — TSPE-615"],
  note="6 questions : la carte, ce que porte une branche, règle du nœud (2 vrai ou faux), probabilité d'un chemin, partition de l'univers. Modèles de 2de et de 1re spé : rien de neuf en Tle spé ici, sinon la carte."),
 dict(p=P1, g='Épreuves quelconques', r=PC, t='Méthodes',
  m=[('1317fe6f', 1, [2]), ('8513366b', 1), ('ca014a7e', 2), ('57847ca4', 1), ('12b902e5', 1)], ecrire=[],
  note="6 questions : quel premier niveau pour l'arbre (tirages sans remise), que calculer avec P(A) et P_A(B), quand utiliser les probabilités totales, quels chemins additionner, que retrouver avec trois probabilités. Rien à écrire."),
 dict(p=P1, g='Épreuves quelconques', r=PC, t='Applications',
  m=[('5925e666', 3), ('883c9922', 1, [1]), ('ea48f760', 2), ('9d7c4d98', 1), ('5ba712bc', 2), ('69a05f98', 1)], ecrire=[],
  note="10 questions : deux ou trois tirages sans remise (Tle spé), arbre de trois parties dépendantes, probabilités conditionnelles (Tle spé), compléter une branche, probabilités totales, probabilité « inverse »."),
 dict(p=P1, g='Épreuves quelconques', r=PC, t='Problèmes',
  m=[('ecf4d46b', 3), ('a9c71276', 1), ('2c116f4d', 1), ('6dd2f133', 1)], ecrire=[],
  note="6 questions : probabilités totales en contexte (trois machines, trois parties, deux mondes : Tle spé), test de dépistage, contrôle qualité, construire l'arbre d'un énoncé."),
 dict(p=P1, g=None, r=PC, t='Bilan', m='BILAN', ecrire=[], note=''),
 # --- Partie 2 : Schéma de Bernoulli et loi binomiale -------------------------------------------------------
 dict(p=P2, g='Schéma de Bernoulli', r=SB, t='Cours',
  m=[('ef34cc66', 2, [0, 2]), ('c9413261', 2, [0, 1, 2])], ecrire=[
  "N5 Carte : épreuve de Bernoulli (deux issues, succès de probabilité p), loi de Bernoulli de paramètre p (X vaut 1 ou 0, P(X = 1) = p), schéma de Bernoulli de paramètres n et p (n épreuves de Bernoulli identiques et indépendantes), son arbre — TSPE-503"],
  note="5 questions : la carte, valeurs et loi d'une variable de Bernoulli (ef34cc66 v1, v3), définition d'un schéma et « schéma ou non ? » (c9413261 v1 à v3). Les cartes de Tle comp. (530a04b2) donnent l'espérance : carte neuve sans elle."),
 dict(p=P2, g='Schéma de Bernoulli', r=SB, t='Applications',
  m=[('77498f1b', 1), ('ef34cc66', 1, [1, 3]), ('4d0ee639', 3), ('42bb2d66', 1), ('f2ed0ea0', 2), ('d8c9cb60', 2)], ecrire=[],
  note="10 questions : identifier une loi de Bernoulli, P(X = 1) et P(X = 0), l'arbre d'un schéma (chemins, probabilité d'un chemin, nombre de chemins), compléter l'arbre, répéter (au moins un, exactement k pour n ⩽ 4)."),
 dict(p=P2, g='Loi binomiale', r=EL, t='Cours',
  m=[('9fa1b0e9', 2, [0, 1, 2]), ('30b597c3', 2), ('e56be9b5', 2)], ecrire=[
  "N6 Carte : loi binomiale B(n ; p) = loi du nombre X de succès d'un schéma de Bernoulli ; X prend les valeurs 0, 1, …, n ; P(X = k) = C(n, k) pᵏ(1 − p)ⁿ⁻ᵏ (C(n, k) chemins à k succès, chacun de probabilité pᵏ(1 − p)ⁿ⁻ᵏ) — TSPE-614"],
  note="7 questions : la carte, ce que compte X (9fa1b0e9 v1 à v3), binomiale ou non (avec ou sans remise), l'expression de P(X = k) (e56be9b5)."),
 dict(p=P2, g='Loi binomiale', r=EL, t='Méthodes', m=[('50fec39e', 2), ('f7aa89d4', 3)], ecrire=[],
  note="5 questions : justifier qu'une variable suit une loi binomiale (étapes à ranger), quel calcul pour P(X = k), P(X ⩽ k), P(X ⩾ k), « au moins un » (formule, calculatrice, contraire). Modèles de Tle comp., valables tels quels. Rien à écrire."),
 dict(p=P2, g='Loi binomiale', r=EL, t='Applications',
  m=[('4ff9d049', 2), ('07ebdcbe', 1), ('a95a9c0d', 3), ('a3aa8f4a', 2, [0, 2, 3]), ('9fa1b0e9', 1, [3]), ('bacd052e', 1, [0, 1])], ecrire=[],
  note="10 questions : paramètres n et p, chemins à k succès, P(X = k) à la main et à la calculatrice, P(X = 0), P(X ⩾ 1), valeurs de X, diagramme en bâtons (lire, retrouver p)."),
 dict(p=P2, g='Loi binomiale', r=EL, t='Démonstrations', m=[('a4b9281f', 4)], ecrire=[],
  note="4 questions : la seule démonstration du BO du chapitre (TSPE-512), en quatre étapes. Hors bilan."),
 dict(p=P2, g='Loi binomiale', r=EL, t='Problèmes', m=[('1220760b', 3), ('a3aa8f4a', 1, [1])], ecrire=[],
  note="4 questions : du vocabulaire (« au plus », « au moins ») à P(X ⩽ k) en contexte, P(X = k) en contexte à la calculatrice. Courte : les problèmes de seuil et d'intervalle sont dans le groupe suivant."),
 dict(p=P2, g='Seuil, comparaison, intervalle', r=LB, t='Cours', m=[], ecrire=[
  "N7 Vrai ou faux sur les probabilités cumulées (4 var. : P(X ⩾ k) = 1 − P(X ⩽ k − 1) — vrai ; P(X ⩾ k) = 1 − P(X ⩽ k) — faux ; P(k ⩽ X ⩽ k′) = P(X ⩽ k′) − P(X ⩽ k − 1) — vrai ; P(X < k) = P(X ⩽ k) — faux) ×3 — TSPE-619"],
  note="3 questions. Aucun Cours aujourd'hui sur le passage d'un événement à la probabilité cumulée (TSPE-619, 620)."),
 dict(p=P2, g='Seuil, comparaison, intervalle', r=LB, t='Méthodes', m=[('9c6e9e04', 2)], ecrire=[
  "N8 « Quelle démarche ? » (choix simple, 3 var. : plus petit n tel que P(X ⩾ 1) ⩾ 0,99 → contraire, 1 − (1 − p)ⁿ ⩾ 0,99, puis logarithme ; plus petit k tel que P(X ⩽ k) ⩾ 0,95 → table ou calculatrice des probabilités cumulées, première valeur qui dépasse ; intervalle [a ; b] avec P(a ⩽ X ⩽ b) ⩾ 0,95 → a : premier k où P(X ⩽ k) > 0,025, b : premier k où P(X ⩽ k) ⩾ 0,975) ×3 — TSPE-511"],
  note="5 questions : un intervalle pour X avec la table (étapes, Tle comp.), puis choisir la démarche. Aucune Méthode aujourd'hui sur les seuils."),
 dict(p=P2, g='Seuil, comparaison, intervalle', r=LB, t='Applications',
  m=[('4943ca05', 1), ('7a58b19e', 1), ('f0c8c1fc', 1), ('4ee9a359', 2, [0, 1, 3]), ('6c80b4ec', 2)], ecrire=[],
  note="7 questions : P(X = k), P(a ⩽ X ⩽ b), P(X > k) avec une table, plus petit n pour « au moins un succès », seuil et intervalle avec une table."),
 dict(p=P2, g='Seuil, comparaison, intervalle', r=LB, t='Problèmes',
  m=[('ac0b2c8f', 3), ('4ee9a359', 1, [2])], ecrire=[
  "N9 Comparer deux probabilités de nombre de succès (cases puis choix, 2 var. : au moins un 6 en 4 lancers d'un dé ou au moins un double 6 en 24 lancers de deux dés (problème du chevalier de Méré) ; réussir au moins 2 tirs sur 4 avec p = 0,6 ou au moins 4 sur 8 avec p = 0,5) ×1 — TSPE-509"],
  note="5 questions : surréservation, stock, test d'une pièce avec une table (Tle comp.), comparer deux jeux, le neuf. « Optimisation » (TSPE-509) : aucun modèle ; la surréservation (meilleur nombre de billets) en tient lieu."),
 dict(p=P2, g='Programmer la loi binomiale', r=LB, t='Algorithmes',
  m=[('a29488bc', 1), ('36248788', 1), ('88d644e6', 1), ('5035383b', 1), ('b107cbf1', 1), ('c1e35c06', 1)], ecrire=[],
  note="6 questions : les trois exemples d'algorithme du BO, chaque fois lire puis écrire — planche de Galton (TSPE-513), surréservation (TSPE-514), simulation d'un échantillon (TSPE-515). Hors bilan. 4ee9a359 v5 (seuil en Python) laissé de côté : le modèle est au bilan, et le script refuse un bilan qui reprend un modèle d'une série Algorithmes."),
 dict(p=P2, g=None, r=LB, t='Bilan', m='BILAN', ecrire=[], note=''),
 dict(p=P2, g='Pour aller plus loin', r='Autres lois', t='Problèmes',
  m=[('ea8d7ae6', 1), ('13e2d419', 3), ('7d3632bb', 1), ('76b4061b', 1), ('8d03f8c1', 3)], ecrire=[],
  note="9 questions, hors bilan : loi géométrique (TSPE-516 : identifier, P(X = k), P(X ⩽ k), P(X > k), absence de mémoire, nombre moyen de tentatives), loi de Poisson comme limite de lois binomiales (TSPE-517)."),
 # --- Préparation (1re spé) -------------------------------------------------------------------------------------
 dict(p='Préparation', g='Variable aléatoire et loi', r=None, t='Préparation',
  m=[('76c4ffa9', 1, [0, 2]), ('9c04693a', 2), ('3bd19f82', 1, [0, 1, 2]),
     ('acc54a70', 1, [0, 1]), ('a362079f', 1, [2]), ('d683e906', 1, [1, 3]), ('570f91d5', 2)], ecrire=[],
  note="9 questions de 1re spé : ce qu'est une variable aléatoire, « au plus », « au moins », « strictement » en notation et en phrase, P(X ⩽ a) et P(X > a), loi lue sur un arbre de deux épreuves indépendantes, P(X ⩾ a) et P(a ⩽ X ⩽ b) avec la loi. Sans espérance (ch. 14)."),
]

ECARTES = {
 '1043c29e': "variance d'une loi de Bernoulli : ch. 14 (Sommes de variables aléatoires)",
 '4ccf75c2': "espérance d'une loi de Bernoulli : ch. 14", 'a5fd6528': "écart type d'une loi de Bernoulli : ch. 14",
 '530a04b2': "carte de Tle comp. : donne l'espérance et l'écart type (carte neuve N5)",
 '2985426d': "carte de Tle comp. : donne l'espérance et l'écart type (carte neuve N6)",
 'dbee4649': "espérance de la loi binomiale : ch. 14", '38001c3f': "variance de la loi binomiale : ch. 14",
 '71a12f45': "n-uplets : ch. 2 (Dénombrement)", 'db8b5dc8': "couple de A × B : ch. 2 (Dénombrement)",
 '1cfc575d': "probabilité d'un chemin : déjà ea48f760 (Tle spé), même calcul",
 '6ddd7dfc': "deux tirages sans remise (2de) : déjà 5925e666 (Tle spé)",
 '0bcf9fae': "retrouver P(A) par les probabilités totales : 1re spé, la série en a assez",
 '201e64fd': "problème à données mélangées : 1re spé, la série en a assez",
 'e0520082': "partition de l'univers (application) : la carte et 5dc47734 suffisent",
 '2f4f4ae0': "probabilité lue sur l'arbre (1re spé) : déjà 7e357962 et b535b8fd",
 'e7ee2fb2': "valeurs possibles d'une variable aléatoire (1re spé) : `\\textcolor` hors `$` (question:specs à corriger) ; 9fa1b0e9 suffit",
 'fe6f5606': "compléter l'arbre de deux épreuves (1re spé) : déjà 883c9922 (trois épreuves, Tle spé)",
 '21f42c7f': "indépendance de deux événements (1re spé) : pas une succession d'épreuves",
 'ebe7e788': "tester l'indépendance de deux événements (1re spé) : idem",
 '36010981': "réunion d'événements indépendants (1re spé) : idem",
 'e88df3bb': "justifier l'indépendance (1re spé) : idem", '114abeb8': "indépendance et contraires (1re spé) : idem",
 'f601bd17': "indépendants ou incompatibles (1re spé) : idem", '6d12829c': "l'indépendance en mots (1re spé) : idem",
 '7f9366af': "marche aléatoire et loi binomiale (TSPE-538) : ch. 14",
 '8319bfce': "marche aléatoire en Python (TSPE-535) : ch. 14", '957c2012': "marche aléatoire en Python : ch. 14",
}

# Modèles publiés repris sans erreur prévue sur une case d'écriture (variations retenues) : complétés au lot.
SANS_ERREUR = {
 'eb12ac14': 'v1', '883c9922': 'v1, v2', '5925e666': 'v1 à v3', 'ea48f760': 'v1 à v3', 'ecf4d46b': 'v1, v2',
 'a4b9281f': 'v2',
 # Pour aller plus loin
 '13e2d419': 'v1 à v3', '7d3632bb': 'v1', '76b4061b': 'v1', '8d03f8c1': 'v1 à v3',
 # Préparation (1re spé)
 'a362079f': 'v3', 'd683e906': 'v2, v4', '570f91d5': 'v1 à v4',
}

CARTES = set()  # aucune carte publiée retenue : les quatre cartes sont des neufs (N1, N4, N5, N6)


def bilans():
    """Remplit chaque bilan : un exemplaire de chaque modèle évaluable des séries de sa partie, plus les neufs."""
    for b in S:
        if b['m'] != 'BILAN':
            continue
        vus, items, neufs = set(), [], []
        for s in S:
            if s['p'] != b['p'] or s['m'] == 'BILAN' or s['t'] in ('Démonstrations', 'Algorithmes') \
                    or s['g'] == 'Pour aller plus loin':
                continue
            for m in s['m']:
                if m[0] in CARTES:
                    continue
                if m[0] in vus:  # même modèle dans deux séries de la partie : variations réunies
                    i = next(k for k, it in enumerate(items) if it[0] == m[0])
                    if len(items[i]) > 2 and len(m) > 2:
                        items[i] = (m[0], 1, sorted(set(items[i][2]) | set(m[2])))
                    elif len(items[i]) > 2:
                        items[i] = (m[0], 1)
                    continue
                vus.add(m[0])
                items.append((m[0], 1, m[2]) if len(m) > 2 else (m[0], 1))
            neufs += [e.split(' ')[0] for e in s['ecrire'] if 'Carte' not in e.split(':')[0]]
        b['m'], b['neufs'] = items, neufs
        b['note'] = f"{len(items) + len(neufs)} questions : un exemplaire de chaque modèle évaluable de la partie" \
            + (f", plus {', '.join(neufs)}" if neufs else '') + '. Ni démonstration, ni programme.'


bilans()
if __name__ == '__main__' and '--json' in sys.argv:
    json.dump(dict(series=S, ecartes=ECARTES, sans_erreur=SANS_ERREUR), sys.stdout, ensure_ascii=False, indent=1)
