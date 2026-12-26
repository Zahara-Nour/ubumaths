# Découpage et composition des séries de « Trouver le nombre caché : schémas en barre et motifs » (6e)
# m = (id8, quantité[, variations retenues, numérotées depuis 0]) ; « ecrire » = modèles à écrire ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = bilan).
# Arbre (prod, 2026-12-15) : 6-142 → « Algèbre › Premiers pas algébriques › nombre inconnu » (b71cd23f) ;
# 6-143 → « … › suites de motifs » (c330a893) ; 6-196 (algorithme) → « Algorithmique › Préalgorithmique » (3854295b).
# Nœud commun aux deux sous-notions : « Premiers pas algébriques » (76ec9d1e). Deux parties, chacune avec son bilan :
# Schémas en barre (nombre inconnu) et Motifs (suites de motifs) ; la série Algorithmes, dans la partie Motifs, reste
# hors bilan (règle du 2026-12-09), comme « Programmer un chemin » du chapitre des angles.
# Les neufs évaluables (cartes exclues) entrent chacun une fois dans le bilan de leur partie.
P1, P2 = 'Schémas en barre', 'Motifs'
INC, MOT, ALG = 'nombre inconnu', 'suites de motifs', 'Préalgorithmique'
S = [
 # ── Partie 1 : Schémas en barre ──────────────────────────────────────────────────────────
 dict(p=P1, g='Lire un schéma en barres', r=INC, t='Cours', m=[], ecrire=[
  "C1. Carte : le schéma en barres : une barre par quantité ; deux barres de même longueur = la même quantité ; « n fois plus » = n parts égales ; « de plus », « de moins » = l'écart, au bout de la barre ; l'accolade = le total ; « ? » = ce qu'on cherche ; exemple dessiné (Léa et Tom) — 6-142",
  "C2. Vrai ou faux, 3 var. : « deux barres de même longueur représentent la même quantité » (vrai) ; « Léa a 5 billes de plus que Tom : la barre de Tom est la plus longue » (faux) ; « Léa a 3 fois plus de billes que Tom : la barre de Léa est faite de 3 parts égales à celle de Tom » (vrai) ×2 — 6-142"],
  note="1 carte + 2 questions. Aucun Cours n'existe : ni carte, ni « À savoir » sur le schéma."),
 dict(p=P1, g='Lire un schéma en barres', r=INC, t='Méthodes', m=[('a9c37578', 4), ('9e0a8c36', 2, [1, 3])], ecrire=[],
  note="6 questions, sans calcul : choisir le schéma qui traduit l'énoncé (a9c37578, 4 des 6 variations : de plus, de moins, partie et tout, n fois plus, partage, groupement) ; choisir le calcul (9e0a8c36 v2 « de plus, de moins » des âges, v4 partage : les énoncés où l'on se trompe d'opération)."),
 dict(p=P1, g='Lire un schéma en barres', r=INC, t='Applications', m=[('660db94b', 3)], ecrire=[],
  note="3 questions : compléter l'énoncé d'après le schéma (660db94b, 3 des 4 : achats, triathlon, randonnée, partage avec reste)."),
 dict(p=P1, g='Parts égales', r=INC, t='Méthodes', m=[], ecrire=[
  "M1. « Léa a n fois plus de timbres que Tom. On connaît … Combien de parts égales ? » choix simple, 2 var. : total connu → partager le total en n + 1 parts (pièges : n parts ; n − 1 parts ; 2 parts) ; écart connu → l'écart fait n − 1 parts (pièges : n ; n + 1 ; 1) ×2 — 6-142",
  "M2. « a objets identiques et un objet à b € coûtent c €. Par quoi commencer ? » choix simple : retirer b du total, puis partager en a (pièges : diviser c par a ; diviser c par a + 1 ; ajouter b puis diviser) ×1 — 6-142"],
  note="3 questions : combien de parts égales dans le total ou dans l'écart, retirer d'abord ce qui n'est pas une part."),
 dict(p=P1, g='Parts égales', r=INC, t='Applications', m=[('d79ea0bc', 2, [0, 1]), ('2af325bb', 3, [0, 1, 2])], ecrire=[],
  note="5 questions : « n fois plus » avec le total puis avec l'écart (d79ea0bc, les 2) ; parts égales et un reste, entiers puis prix décimaux (2af325bb, les 3)."),
 dict(p=P1, g='Somme et écarts', r=INC, t='Méthodes', m=[], ecrire=[
  "M3. « On connaît le total de deux quantités et leur écart. Par quoi commencer ? » choix simple, 2 var. (« de plus » ; « de moins ») : retirer l'écart du total, puis partager en deux (pièges : diviser le total par 2 ; ajouter l'écart puis diviser par 2 ; retirer l'écart seulement) ×1 — 6-142",
  "M4. « Trois primes : or = argent + u, bronze = argent − v, total T. Comment trouver la prime d'argent ? » choix simple : T − u + v, puis ÷ 3 (pièges : T ÷ 3 ; T − u − v puis ÷ 3 ; T + u − v puis ÷ 3) ×1 — 6-142"],
  note="2 questions : se ramener à des barres égales, avec deux puis trois quantités (l'exemple de réussite du BO : les primes d'une course)."),
 dict(p=P1, g='Somme et écarts', r=INC, t='Applications', m=[('399342ff', 3), ('e97ca3dd', 2, [0, 1])], ecrire=[],
  note="5 questions : somme et différence, cartes, ruban, euros (399342ff, 3 des 4) ; trois parts avec des écarts (e97ca3dd, les 2, l'exemple du BO)."),
 dict(p=P1, g='Problèmes à deux nombres inconnus', r=INC, t='Méthodes', m=[], ecrire=[
  "M5. « Deux achats (3 stylos et 1 cahier ; 1 stylo et 1 cahier). Par quoi commencer ? » choix simple, 2 var. (deux achats ; billets de 5 € et de 10 € « si tous étaient des billets de 5 € ») : comparer les deux lignes : leur différence est le prix de 2 stylos / l'écart vient des billets de 10 € (pièges : diviser le total par le nombre d'objets ; ajouter les deux totaux ; diviser chaque total par 2) ×2 — 6-142"],
  note="2 questions : la démarche des problèmes à deux inconnues (comparer, faire une hypothèse), avant 4c967bde et 4048d9c5."),
 dict(p=P1, g='Problèmes à deux nombres inconnus', r=INC, t='Problèmes', m=[('4c967bde', 2, [0, 1]), ('a06458ad', 2), ('4048d9c5', 2, [0, 3, 4])], ecrire=[
  "P1. « Problème : la veste et le pantalon » : ensemble à T €, la veste coûte d € de plus que le pantalon, sans schéma donné ; 2 cases, 3 erreurs prévues par case (T ÷ 2 et T ÷ 2 + d ; (T + d) ÷ 2 inversé ; T − d sans ÷ 2) — 6-142",
  "P2. « Problème : n fois plus, sans schéma » : un album et un livre coûtent T €, l'album coûte n fois plus que le livre ; 2 cases, 3 erreurs prévues par case (T ÷ n ; T ÷ 2 ; T ÷ (n − 1)) — 6-142",
  "P3. « Problème : un partage en trois » : N billes ; Léa en a 2 fois plus que Tom, Zoé en a k de plus que Tom ; 3 cases, 3 erreurs prévues par case (N ÷ 3 ; k oublié : N ÷ 4 ; k ajouté au lieu de retiré) — 6-142"],
  note="9 questions : deux achats, la pastèque et l'ananas du BO (4c967bde, les 2) ; deux pesées (a06458ad, 2 des 4) ; billets, têtes et pattes, pièces (4048d9c5 v1, v4, v5 ; v2, v3, somme et produit, se résolvent par essais, pas par un schéma). Les trois neufs n'ont pas de schéma : l'élève le fait lui-même, la correction le dessine (les Applications donnent le schéma)."),
 dict(p=P1, g=None, r=INC, t='Bilan', m=[('a9c37578', 1), ('660db94b', 1), ('d79ea0bc', 1, [0, 1]), ('2af325bb', 1, [0, 1, 2]), ('399342ff', 1), ('e97ca3dd', 1, [0, 1]), ('4c967bde', 1, [0, 1]), ('a06458ad', 1), ('4048d9c5', 1, [0, 3, 4])], ecrire=[],
  note="9 de l'existant + les 9 neufs évaluables de la partie (C2, M1 à M5, P1 à P3) → 18."),
 # ── Partie 2 : Motifs ───────────────────────────────────────────────────────────────────
 dict(p=P2, g='Motifs évolutifs', r=MOT, t='Cours', m=[], ecrire=[
  "C3. Carte : le motif évolutif : des étapes numérotées ; repérer ce qu'on ajoute d'une étape à la suivante ; étape n = étape 1 + (n − 1) × l'ajout ; ranger ses calculs dans un tableau étape / nombre ; exemple : les maisons d'allumettes (6, 11, 16…, 6 + 24 × 5 = 126 pour 25 maisons, l'exemple de réussite du BO) — 6-143",
  "C4. Vrai ou faux, 3 var. : « de l'étape 1 à l'étape 10, on ajoute 10 fois la même quantité » (faux : 9 fois) ; « on ajoute 3 allumettes à chaque étape et l'étape 1 en compte 4 : l'étape 20 en compte 3 × 20 » (faux : 4 + 19 × 3) ; « si on double le numéro de l'étape, on double le nombre d'allumettes » (faux, sauf quand l'étape 1 compte exactement l'ajout) ×2 — 6-143"],
  note="1 carte + 2 questions : les deux fautes du motif évolutif (compter n ajouts au lieu de n − 1, croire à la proportionnalité)."),
 dict(p=P2, g='Motifs évolutifs', r=MOT, t='Méthodes', m=[('3ffa86cd', 2)], ecrire=[
  "M6. « Pour connaître l'étape 50, combien de fois ajoute-t-on ? » choix simple : 49 fois l'ajout à l'étape 1 (pièges : 50 fois ; 50 fois à partir de 0 ; multiplier l'étape 1 par 50), étape tirée ×1 — 6-143",
  "M7. « À quelle étape le motif compte-t-il N allumettes ? Par quoi commencer ? » choix simple : retirer le nombre de l'étape 1, diviser par l'ajout, puis ajouter 1 (pièges : N ÷ l'ajout ; N − l'étape 1 seulement ; oublier + 1) ×1 — 6-143"],
  note="4 questions : choisir le calcul de l'étape n (3ffa86cd, CM2, 2 des 4), compter les ajouts, remonter du nombre à l'étape."),
 dict(p=P2, g='Motifs évolutifs', r=MOT, t='Applications', m=[('974dd27b', 2), ('39bafe0e', 4), ('048246da', 2)], ecrire=[],
  note="8 questions : construire l'étape 4 en repérant la structure (974dd27b, 2 des 4 : carré creux, croix, escalier, coin de cubes) ; compter une étape, ce qu'on ajoute, l'étape 100, l'étape d'un nombre (39bafe0e, 4 des 7) ; ce nombre est-il dans la suite ? (048246da, 2 des 3)."),
 dict(p=P2, g='Motifs répétitifs', r=MOT, t='Méthodes', m=[], ecrire=[
  "M8. « Frise dont le bloc compte b formes : comment trouver la forme n° R ? » choix simple : le reste de la division de R par b donne sa place dans le bloc (pièges : le quotient ; R − b ; R ÷ b arrondi), b et R tirés ×1 — 6-143"],
  note="1 question : la division euclidienne (ch. 4) au service du motif."),
 dict(p=P2, g='Motifs répétitifs', r=MOT, t='Applications', m=[('b407006d', 3)], ecrire=[],
  note="3 questions : longueur du bloc, forme d'un rang lointain, ronds parmi les 60 premières formes (b407006d, les 3)."),
 dict(p=P2, g='Problèmes de motifs', r=MOT, t='Problèmes', m=[], ecrire=[
  "P4. « Problème : les maisons d'allumettes » (exemple de réussite du BO) : maisons accolées, 3 cases : 1, 4 et n maisons (n de 20 à 40) ; 3 erreurs prévues par case (6 × n ; 5 × n ; 6 + n × 5) — 6-143",
  "P5. « Problème : les tables accolées » : une table carrée accueille 4 personnes, on les accole en ligne ; 2 cases : nombre de places pour n tables (2n + 2), nombre de tables pour N personnes ; 3 erreurs prévues par case (4 × n ; 2 × n ; N ÷ 4) — 6-143"],
  note="2 questions (5 cases) : modéliser un motif en contexte."),
 dict(p=P2, g='Répéter une séquence', r=ALG, t='Algorithmes', m=[('a8ec4c14', 4), ('54fd68a7', 1, [0])], ecrire=[],
  note="5 questions : suivre une boucle « répéter » à la main (a8ec4c14, 4 des 6 : robot, lutin, nombre de répétitions, programmes équivalents) — point 6-196 ; formule recopiée vers le bas dans un tableur (54fd68a7 v1, une suite évolutive : le BO cite le tableur pour les suites). Hors bilan."),
 dict(p=P2, g=None, r=MOT, t='Bilan', m=[('974dd27b', 1), ('39bafe0e', 2), ('048246da', 1), ('b407006d', 1, [1, 2]), ('3ffa86cd', 1)], ecrire=[],
  note="6 de l'existant + les 6 neufs évaluables de la partie (C4, M6, M7, M8, P4, P5) → 12. Ni a8ec4c14 ni 54fd68a7 (Algorithmes)."),
]

PREPARATION = [
 dict(titre='Nombres inconnus et motifs au CM1 et au CM2', niveaux=['CM1', 'CM2'],
  m=[('c4011427', 2, [0, 2]), ('b28c7f78', 1, [1]), ('d962df2c', 1, [1]), ('b47f2699', 1, [0]), ('37dd213b', 1, [2])],
  note="6 questions : schéma en barres, nombre choisi et « k fois plus » (c4011427 v1, v3, CM1) ; balance avec une masse (b28c7f78 v2, CM1) ; deux égalités à symboles (d962df2c v2, CM2) ; suite où l'on ajoute toujours le même nombre (b47f2699 v1, CM1) ; motif d'allumettes, les étapes suivantes (37dd213b v3, CM1)."),
]

ERREURS_A_ECRIRE = {
 'd79ea0bc v1, v2': "« n fois plus » : total ÷ n ; total ÷ 2 ; (v2) écart ÷ n, écart pris pour la petite quantité",
 '2af325bb v1, v2': "parts et reste : c ÷ a sans retirer b ; (c + b) ÷ a ; c − b sans ÷ a",
 '399342ff v1, v2': "somme et écart : total ÷ 2 pour les deux ; (total + d) ÷ 2 pour le petit ; total − d sans ÷ 2",
 'e97ca3dd v1, v2': "trois parts : T ÷ 3 ; écarts retirés tous deux ; or et bronze inversés",
 '4c967bde v1, v2': "deux achats : total ÷ nombre d'objets ; différence prise pour le prix d'un seul objet ; cahier = total 2 − différence",
 '39bafe0e v1 à v4': "motif : s × ajout ; étape 1 × s ; s ajouts au lieu de s − 1 ; (v4) N ÷ ajout",
 'a8ec4c14 v3': "nombre de répétitions : distance − pas ; distance × pas ; distance ÷ pas arrondi",
 'c4011427 v1, v3': "(Préparation, CM1) v1 : r ÷ k sans retirer b ; (r + b) ÷ k ; r − b ; v3 : t ÷ k ; t ÷ 2 ; t ÷ (k − 1)",
 'b28c7f78 v2': "(Préparation, CM1) w ÷ k sans retirer a ; (w + a) ÷ k ; w − a",
 'd962df2c v2': "(Préparation, CM2) s ÷ n ; différence des totaux prise pour △ ; symboles inversés",
 'b47f2699 v1': "(Préparation, CM1) les termes suivants : ajout oublié une fois ; ajout doublé ; décalage d'un terme",
 '37dd213b v3': "(Préparation, CM1) étapes 4, 5, 6 : 4 × allumettes d'un carré ; + 4 au lieu de + 3 ; étape 3 + 1",
}

ECARTES = {
 '9e0a8c36 v1, v3': "choisir le calcul d'un ajout, d'un produit : déjà sûrs en 6e, on garde les deux où l'on se trompe d'opération",
 '4048d9c5 v2, v3': "deux entiers d'après leur somme et leur produit : par essais, pas par un schéma",
 'c4011427, 98f558e4, b28c7f78 (CM1), d962df2c (CM2)': "doublés par les modèles de 6e : en Préparation seulement (un ou deux exemples)",
 '557f32a9, 37dd213b, ac5fcd5c (CM1), 4baa1364, 6223743f, dcb448fb (CM2)': "motifs de CM : doublés par 974dd27b et 39bafe0e, sauf 37dd213b v3 en Préparation",
 'b47f2699, e59976bf (CM1), 4d75350c, 1b122322 (CM2)': "suites de nombres de CM : 048246da les reprend en 6e ; b47f2699 v1 en Préparation",
 '818d5e6b, ba899229, f3bf4c64 (CM2 et 6e, égalités à trous)': "calcul, pas raisonnement sur l'inconnu : laissés hors chapitre",
 '66a1a4ee (CM2, toutes les solutions)': "recherche exhaustive, sans motif ni inconnu",
}


def nb_questions(s):
    return sum(q for _, q, *_ in s['m'])


if __name__ == '__main__':
    def neuf(e):
        return 0 if e.split('. ', 1)[1].startswith('Carte') else (2 if '×2' in e else 1)
    tot = 0
    for s in S:
        k = nb_questions(s) + sum(neuf(e) for e in s['ecrire'])
        if s['t'] == 'Bilan':
            neufs = [e for x in S if x['p'] == s['p'] and x['t'] != 'Algorithmes' for e in x['ecrire'] if neuf(e)]
            k = nb_questions(s) + len(neufs)
        tot += k
        print(f"{s['p'][:16]:16} {str(s['g']):36} {s['t']:12} {k:3}")
    prep = sum(q for _, q, *_ in PREPARATION[0]['m'])
    print('Préparation', prep, '— total', tot + prep, '— séries', len(S) + 1,
          '— à écrire', sum(len(s['ecrire']) for s in S))
