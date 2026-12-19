# Découpage et composition des séries de « Résoudre en étudiant le signe : les tableaux de signes » (2de)
# m = (id8, quantité[, variations retenues, depuis 0]) ; « ecrire » = modèles à écrire (nom, quantité, texte) ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# « compléter » = modèle publié retenu sans erreur prévue sur une case d'écriture (complété dans le lot).
# Une carte de cours compte pour un item, pas pour une question.
P1, P2 = 'Étudier un signe', 'Résoudre en étudiant le signe'
S = [
 # ── Partie 1 : étudier un signe ───────────────────────────────────────────────────────────
 dict(p=P1, g='Signe de mx + p', r='variations et signe', t='Cours',
  m=[('a29a6928', 1), ('eacf071e', 2, [1, 4])], ecrire=[],
  note="Carte + 2 questions, reprises du ch. 8 (sa maîtrise compte dans les deux) : carte « variations et signe d'une fonction affine », et les deux vrai/faux qui parlent du signe (« 2x − 6 est négative sur ]−∞ ; 3[ », « une fonction affine croissante est positive »). C'est le rappel qui ouvre chaque tableau de signes (2-328)."),
 dict(p=P1, g='Signe de mx + p', r='variations et signe', t='Applications',
  m=[('0f673c27', 3, [0, 1, 2]), ('bba95c2d', 1)], ecrire=[],
  note="4 questions : compléter le tableau de signes de ax + b et de b + ax, cocher les expressions qui ont un tableau donné (0f673c27, 2-328, de 2de et 1re) ; choisir le bon tableau parmi deux (bba95c2d, 20 variations, images). À compléter : 0f673c27 v0, v1."),
 dict(p=P1, g="Signe d'un produit", r='tableau de signes', t='Cours', m=[], ecrire=[
  ('C1', 1, "Carte « Tableau de signes d'un produit » : un produit est positif quand ses facteurs ont le même signe, négatif sinon, nul quand un facteur est nul ; pour (ax + b)(cx + d) : une ligne par facteur (la valeur qui l'annule, le signe de a à droite), puis la ligne du produit par la règle des signes, colonne par colonne ; un facteur toujours positif (x², un carré, un nombre > 0) ne change pas le signe — 2-330"),
  ('C2', 2, "Vrai ou faux : « (x − 2)(x + 3) est positif sur ]−3 ; 2[ » (faux) ; « un produit de deux facteurs négatifs est positif » (vrai) ; « dans un tableau de signes, on range les valeurs qui annulent les facteurs dans l'ordre croissant » (vrai) ; « −2(x − 1) a le même signe que x − 1 » (faux) ; « (x − 4)² est positif ou nul pour tout réel x » (vrai) (vrai/faux, 5 var.) — 2-268")],
  note="Carte + 2 questions, toutes neuves : aucun Cours de tableau de signes en 2de (ceux de 1re parlent du trinôme)."),
 dict(p=P1, g="Signe d'un produit", r='tableau de signes', t='Méthodes', m=[], ecrire=[
  ('M1', 2, "« Comment étudier le signe de … ? » : un produit de facteurs du premier degré → un tableau de signes ; une somme (x² − 4) → factoriser d'abord ; un produit développé → le factoriser, pas développer davantage ; un facteur constant (−3) → il change ou garde tous les signes ; un carré en facteur → toujours positif, il s'annule seulement (pièges : développer, étudier chaque facteur sans conclure, règle des signes sur une somme) (choix simple, 5 var.) — 2-268"),
  ('M2', 1, "Étapes à ranger : dresser le tableau de signes de (ax + b)(cx + d) (valeur qui annule chaque facteur ; les ranger sur la ligne des x ; signe de chaque facteur ; 0 sous chaque valeur ; règle des signes colonne par colonne) (ranger, 2 var.) — 2-330")],
  note="3 questions, sans calcul."),
 dict(p=P1, g="Signe d'un produit", r='tableau de signes', t='Applications',
  m=[('6bb5ff09', 2), ('f0163416', 4)], ecrire=[],
  note="6 questions : signe de A(a) ou de A(x) sur un intervalle, sans développer (6bb5ff09, 2-268) ; compléter le tableau de signes d'un produit, la ligne du produit seule, k(ax + b), x(cx + d), deux droites lues sur un graphique (f0163416 v0 à v6, 2-330). À compléter : f0163416 v0, v1, v3 à v6."),
 dict(p=P1, g="Signe d'un quotient", r='tableau de signes', t='Cours', m=[], ecrire=[
  ('C3', 1, "Carte « Tableau de signes d'un quotient » : A/B a la même règle des signes que A × B ; il n'existe pas quand B = 0 : valeur interdite, marquée d'une double barre ; il est nul quand A = 0 et B ≠ 0 ; une ligne pour A, une pour B, puis celle de A/B — 2-446"),
  ('C4', 2, "Vrai ou faux : « (x − 1)/(x + 2) et (x − 1)(x + 2) ont le même signe là où le quotient existe » (vrai) ; « (x − 1)/(x + 2) est nul pour x = −2 » (faux) ; « la double barre marque une valeur où le quotient n'existe pas » (vrai) ; « un quotient de deux nombres négatifs est négatif » (faux) ; « (x − 3)/(x − 3) vaut 1 pour tout réel x » (faux) (vrai/faux, 5 var.) — 2-426")],
  note="Carte + 2 questions, toutes neuves."),
 dict(p=P1, g="Signe d'un quotient", r='tableau de signes', t='Méthodes', m=[], ecrire=[
  ('M3', 2, "« Que mettre dans le tableau ? » : la valeur qui annule le numérateur → un 0 ; celle qui annule le dénominateur → une double barre ; signe de A/B entre deux valeurs → règle des signes comme pour un produit ; deux valeurs égales (numérateur et dénominateur) → la double barre l'emporte ; un dénominateur toujours positif (x² + 1) → le signe de A/B est celui de A (pièges : 0 sous la valeur interdite, oubli de la double barre) (choix simple, 5 var.) — 2-446")],
  note="2 questions, sans calcul."),
 dict(p=P1, g="Signe d'un quotient", r='tableau de signes', t='Applications',
  m=[('80826238', 2), ('9c7ab1c7', 3)], ecrire=[],
  note="5 questions : signe de B(a), « n'existe pas » en valeur interdite, signe sur un intervalle (80826238, 2-426) ; compléter le tableau de signes d'un quotient, puis la ligne du quotient seule (9c7ab1c7, 2-446). À compléter : 9c7ab1c7 v0, v1."),
 dict(p=P1, g=None, r='tableau de signes', t='Bilan',
  m=[('eacf071e', 1, [1, 4]), ('0f673c27', 1, [0, 1, 2]), ('bba95c2d', 1), ('6bb5ff09', 1), ('f0163416', 2), ('80826238', 1), ('9c7ab1c7', 1)],
  ecrire=[('C2', 1, ''), ('M1', 1, ''), ('M2', 1, ''), ('C4', 1, ''), ('M3', 1, '')],
  note="8 de l'existant + 5 neufs → 13. Rangement à trancher (question 1) : « variations et signe » (Fonctions) et « tableau de signes » (Algèbre) n'ont aucun nœud commun."),
 # ── Partie 2 : résoudre en étudiant le signe ──────────────────────────────────────────────────
 dict(p=P2, g='Équations et inéquations produit', r='tableau de signes', t='Méthodes', m=[], ecrire=[
  ('M4', 2, "« Comment lire les solutions ? » : A(x) = 0 → les valeurs marquées 0 ; A(x) > 0 → les intervalles où la ligne de A porte +, bornes exclues ; A(x) ⩾ 0 → bornes où A s'annule incluses ; plusieurs intervalles → les réunir par ∪ ; inéquation qui n'est pas « … > 0 » (A(x) > B(x)) → tout passer d'un côté et factoriser d'abord (pièges : lire la ligne d'un facteur, crochets, oublier un intervalle) (choix simple, 5 var.) — 2-450")],
  note="2 questions, sans calcul."),
 dict(p=P2, g='Équations et inéquations produit', r='tableau de signes', t='Applications',
  m=[('d80a7d42', 2), ('71174c9c', 5)], ecrire=[],
  note="7 questions : A(x) = 0 lu dans un tableau donné (d80a7d42, 2-337) ; A(x) > 0, ⩾, <, ⩽ lus dans le tableau, puis résolus sans tableau donné, avec trois facteurs ou un carré (71174c9c v0 à v6, 2-450). À compléter : d80a7d42 v0 à v2 ; 71174c9c v0 à v6."),
 dict(p=P2, g='Équations et inéquations produit', r='tableau de signes', t='Problèmes', m=[], ecrire=[
  ('P1', 3, "« Quand est-ce positif ? » : bénéfice B(x) = (x − a)(b − x) en milliers d'euros pour x centaines d'objets : pour quelles quantités l'entreprise gagne-t-elle de l'argent ? ; hauteur d'une balle h(t) = −5t(t − T), quand est-elle au-dessus du sol ; aire d'un rectangle de côtés x et (c − x) comparée à un carré, après factorisation (3 var., 3 erreurs prévues par case) — 2-450")],
  note="3 questions, toutes neuves : aucun problème de signe en contexte en 2de."),
 dict(p=P2, g='Inéquations quotient', r='tableau de signes', t='Méthodes', m=[], ecrire=[
  ('M5', 2, "Étapes à ranger : résoudre (ax + b)/(cx + d) ⩾ 0 (valeur interdite ; valeur qui annule le numérateur ; tableau de signes ; lire les + ; crochet ouvert à la valeur interdite, même avec ⩾) ; puis résoudre A(x)/B(x) ⩽ k (tout passer d'un côté ; même dénominateur ; tableau ; conclure) (ranger, 2 var.) — 2-451")],
  note="2 questions, sans calcul."),
 dict(p=P2, g='Inéquations quotient', r='tableau de signes', t='Applications',
  m=[('284bc012', 2), ('118c4696', 5)], ecrire=[],
  note="7 questions : B(x) = 0 lu dans un tableau (284bc012, 2-449) ; B(x) > 0, ⩾, <, ⩽ lus dans le tableau, puis résolus sans tableau, avec un carré au dénominateur (118c4696 v0 à v9, 2-451). À compléter : 284bc012 v0, v1 ; 118c4696 v0 à v9."),
 dict(p=P2, g='Inéquations quotient', r='tableau de signes', t='Problèmes', m=[], ecrire=[
  ('P2', 3, "« Un quotient en situation » : coût moyen C(x)/x d'une production, quand passe-t-il sous un seuil (ramener à un quotient ⩽ 0) ; concentration d'un médicament (at)/(t + b) comparée à un seuil ; vitesse moyenne d'un aller-retour, quand dépasse-t-elle une valeur (3 var., 3 erreurs prévues par case) — 2-451")],
  note="3 questions, toutes neuves."),
 dict(p=P2, g='Équation quotient', r='équation quotient', t='Cours', m=[], ecrire=[
  ('C5', 2, "Vrai ou faux : « A(x)/B(x) = 0 équivaut à A(x) = 0 et B(x) ≠ 0 » (vrai) ; « (x − 2)/(x − 2) = 0 a pour solution 2 » (faux) ; « 3/x = 6 a pour solution x = 1/2 » (vrai) ; « on cherche la valeur interdite avant de résoudre » (vrai) ; « (x² − 1)/(x − 1) = 0 a deux solutions » (faux, 1 est interdite) (vrai/faux, 5 var.) — 2-269")],
  note="2 questions, toutes neuves. Pas de carte : la règle tient dans le vrai ou faux, et la carte C3 du quotient dit déjà « nul quand A = 0 et B ≠ 0 »."),
 dict(p=P2, g='Équation quotient', r='équation quotient', t='Méthodes', m=[], ecrire=[
  ('M6', 2, "« Quelle démarche ? » : A(x)/B(x) = 0 → valeur interdite, puis A(x) = 0, puis écarter la valeur interdite ; A(x)/B(x) = k → valeur interdite, puis A(x) = k B(x) ; a/x = b → x = a/b, x ≠ 0 ; A/B = C/D → valeurs interdites, puis produit en croix A D = B C ; une solution égale à la valeur interdite → elle est rejetée (pièges : simplifier sans condition, garder la valeur interdite) (choix simple, 5 var.) — 2-269")],
  note="2 questions, sans calcul."),
 dict(p=P2, g='Équation quotient', r='équation quotient', t='Applications',
  m=[('9ed8c72e', 4)], ecrire=[],
  note="4 questions : a/x = b, valeur interdite puis solution de (x + p)/(x + q) = k, de (ax + aq)/(x + q) = k (pas de solution), d'un produit sur un facteur, d'une égalité de deux quotients, d'un quotient nul (9ed8c72e v0 à v5, 2-269). À compléter : 9ed8c72e v0 à v5."),
 dict(p=P2, g=None, r='Algèbre', t='Bilan',
  m=[('d80a7d42', 1), ('71174c9c', 2), ('284bc012', 1), ('118c4696', 2), ('9ed8c72e', 2)],
  ecrire=[('M4', 1, ''), ('P1', 1, ''), ('M5', 1, ''), ('P2', 1, ''), ('C5', 1, ''), ('M6', 1, '')],
  note="8 de l'existant + 6 neufs → 14. Nœud commun lu en base à « tableau de signes » (sous Inéquations : produit et quotient) et « équation quotient » (sous Équations : produit et quotient) : « Algèbre »."),
]

# Préparation (section « Préparation » ; niveauxPreparation : ["4"]) : modèles publiés de 4e.
PREPARATION = [
 dict(titre='Règle des signes (4e)', m=[('4bee24f9', 1), ('74a31e06', 1), ('4d13f5d6', 1), ('ace89247', 1)],
  note="4 questions : signe d'un produit de deux, puis de trois facteurs, d'un quotient, d'un facteur manquant. La règle des signes sur des nombres, avant de l'appliquer colonne par colonne."),
]

if __name__ == '__main__':
    tot = 0
    for s in S:
        q = sum(x[1] for x in s['m']) + sum(x[1] for x in s['ecrire'])
        tot += q
        print(f"{s['p'][:12]:12} · {s['g'] or '—':34} · {s['t']:12} · {q}")
    prep = sum(x[1] for p in PREPARATION for x in p['m'])
    print('séries', len(S), '+', len(PREPARATION), '; items', tot, '+', prep)
