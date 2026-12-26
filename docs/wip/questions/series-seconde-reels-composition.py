# Découpage et composition des séries de « Situer et encadrer un nombre : les nombres réels » (2de)
# m = (id8, quantité) ; « ecrire » = modèles à écrire ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = pas de groupe).
P1, P2, P3 = 'Ensembles de nombres', 'Droite numérique, intervalles et valeur absolue', 'Encadrer, arrondir, estimer'
S = [
 dict(p=P1, g='Ensembles et symboles', r='Ensembles (branche)', t='Cours', m=[('e41081cc', 2), ('c22d387e', 2)], ecrire=[
  "Carte : élément (∈), sous-ensemble (⊂), ensemble vide (∅), intersection A ∩ B (dans A et dans B), réunion A ∪ B (dans A ou dans B) — 2-203",
  "A ∩ B ou A ∪ B ? « les éléments qui sont dans A et dans B », « dans A ou dans B », « au moins un des deux » (choix, 3 var.) — 2-404"],
  note="~5 questions. e41081cc (∈, ∉, ⊂, ⊄ : élément, partie, ensemble de nombres, 4 var.) et c22d387e (le bon symbole ; écritures justes {a} ∈ F, a ⊂ F…) sont des questions de notation : elles vont en Cours."),
 dict(p=P1, g='Ensembles et symboles', r='Ensembles (branche)', t='Applications', m=[('99af2696', 2), ('9724dc3d', 2), ('0598a535', 2), ('e7db99fc', 2)], ecrire=[],
  note="8 questions : ∈ ou ∉ des diviseurs, écrire un ensemble en extension ; réunion, intersection (en extension, par les diviseurs) ; ensemble vide (S = ∅ d'une équation, A ∩ B = ∅)."),
 dict(p=P1, g='ℕ, ℤ, 𝔻, ℚ, ℝ', r='Ensembles de nombres', t='Cours', m=[('5062197a', 1)], ecrire=[
  "Carte : ℕ ⊂ ℤ ⊂ 𝔻 ⊂ ℚ ⊂ ℝ ; décimal = a/10ⁿ ; rationnel = p/q ; irrationnel = réel non rationnel (√2, π) — 2-243",
  "Définitions : un décimal s'écrit… (a/10ⁿ), un rationnel s'écrit… (p/q, q ≠ 0), un irrationnel est… (choix, 3 var.) — 2-247 (rangé « ℕ, ℤ, 𝔻, ℚ, ℝ »)",
  "Vrai ou faux : « tout entier est décimal », « tout décimal est rationnel », « 1/3 est décimal », « π est rationnel », « √9 est irrationnel » (vrai/faux, 5 var.) ×2 — 2-248"],
  note="~5 questions. 5062197a (vrai ou faux : inclusion, 3 var. : intervalles, ensembles de nombres, ensembles finis) ×1 en ouverture. Aucun modèle de cours sur les définitions de 𝔻 et ℚ aujourd'hui."),
 dict(p=P1, g='ℕ, ℤ, 𝔻, ℚ, ℝ', r='Ensembles de nombres', t='Applications', m=[('5b20321f', 2), ('bfcbf381', 2), ('da94a049', 1), ('d7392618', 2), ('b6ece43a', 1), ('a1a20304', 1), ('30585711', 2)], ecrire=[],
  note="11 questions : à quels ensembles appartient ce nombre ; le plus petit ensemble (d'un nombre, d'un résultat de calcul) ; décimal ou non ; décimal → fraction irréductible ; fraction → écriture décimale ; irrationnels de la géométrie (diagonale c√2, hauteur c√3, périmètre πd, lesquels sont irrationnels)."),
 dict(p=P1, g='Démonstrations du cours', r='nombres irrationnels', t='Démonstrations', m=[('d9a627e4', 2), ('d8f7648f', 4), ('8de4b8c9', 4)], ecrire=[],
  note="10 questions : les deux démonstrations du BO, chacune entière (3 variations d'étapes + 1 d'étapes à ranger) ; en ouverture, d9a627e4 ×2 (le raisonnement par l'absurde sur n² = p, point 2-217 du chapitre), parce que les deux démonstrations sont par l'absurde. Voir la question 2."),
 dict(p=P1, g=None, r='Ensembles de nombres', t='Bilan', m=[('e41081cc', 1), ('c22d387e', 1), ('99af2696', 1), ('9724dc3d', 1), ('0598a535', 1), ('e7db99fc', 1), ('5062197a', 1), ('5b20321f', 1), ('bfcbf381', 1), ('da94a049', 1), ('d7392618', 1), ('b6ece43a', 1), ('a1a20304', 1), ('30585711', 1)], ecrire=[],
  note="14 de l'existant + les 3 neufs évaluables de la partie (sans les cartes) → ~17. Ni démonstration, ni programme. Rangé sur la branche « Ensembles », nœud commun aux deux groupes."),
 dict(p=P1, g='Pour aller plus loin', r='ℕ, ℤ, 𝔻, ℚ, ℝ', t='Applications', m=[('726d42bd', 3), ('85e575ea', 3)], ecrire=[],
  note="6 questions, hors bilan : les deux approfondissements du BO (développement décimal illimité : 0,ddd… = d/9, 0,999… = 1, troncature de π ; périodicité : n-ième chiffre de a/7, 0,uvuv… = uv/99, pourquoi 1/7 est périodique). Type Applications plutôt que Problèmes : ce sont des calculs guidés, sans mise en situation."),
 dict(p=P2, g='Droite numérique', r='ℕ, ℤ, 𝔻, ℚ, ℝ', t='Applications', m=[('a692569a', 4), ('3b0a04c0', 3)], ecrire=[],
  note="7 questions : lire une abscisse (dixièmes, tiers, quarts, centièmes, droite agrandie, fraction irréductible ; 9 var.) ; placer un réel (2,7 ; −5/3 ; −7/4 ; −1,17). Pas de Cours : rien à savoir qui ne soit pas déjà vu au collège."),
 dict(p=P2, g='Intervalles', r='intervalles', t='Cours', m=[], ecrire=[
  "Carte : les intervalles [a ; b], ]a ; b[, [a ; +∞[, ]−∞ ; a] ; crochet tourné vers le nombre = borne comprise ; du côté de l'infini, toujours ouvert — 2-244",
  "Notation : quel intervalle pour « a ⩽ x < b », « x > a » ; [a ; +∞] est-il juste ? ; [a ; b] contient-il a ? (choix, 3 var.) ×2 — 2-407"],
  note="~3 questions. Aucun modèle de cours sur les notations aujourd'hui : b720edd7 et 2069ac7e font écrire et représenter, ils vont en Applications."),
 dict(p=P2, g='Intervalles', r='intervalles', t='Applications', m=[('b720edd7', 3), ('2069ac7e', 2), ('98eee50d', 2), ('c6634cf8', 2), ('8c31675a', 2)], ecrire=[],
  note="11 questions : inégalités ↔ intervalles (dont lire sur la droite) ; représenter un intervalle ; un réel appartient-il à un intervalle (borne, 3,99, √2 ∈ [1,4 ; 1,5]) ; compter les entiers d'un intervalle ; réunion, intersection, complémentaire. Une de plus qu'une dizaine : les cinq capacités du BO y sont."),
 dict(p=P2, g='« Et », « ou » et intervalles', r='et, ou, non', t='Applications', m=[('219c9470', 1), ('1e9a534f', 1), ('6c3ee9e6', 2), ('55341e85', 2)], ecrire=[],
  note="6 questions : une proposition « et », « ou » est-elle vraie pour cette valeur ; la traduire par un intervalle ou une réunion d'intervalles (points 2-210 et 2-408 du chapitre). Groupe à part : rangés en logique, pas sous « intervalles »."),
 dict(p=P2, g='Valeur absolue et distance', r='Fonction valeur absolue', t='Cours', m=[('a0018475', 1)], ecrire=[
  "Carte : |a| = distance de a à 0 ; |a − b| = distance entre a et b ; |x − a| ⩽ r ⟺ x ∈ [a − r ; a + r] — 2-245",
  "Lire une valeur absolue comme une distance : |x − 3| est la distance entre x et… ; |x + 2| est la distance entre x et… (piège : 2 au lieu de −2) ; |a − b| = |b − a| ? (choix, 3 var.) — 2-420"],
  note="~3 questions. a0018475 ×1 : ses deux dernières variations (|x + c| est la distance entre x et ? ; écrire la distance avec une valeur absolue) sont du cours, les autres du calcul."),
 dict(p=P2, g='Valeur absolue et distance', r='Fonction valeur absolue', t='Méthodes', m=[], ecrire=[
  "Pour résoudre |x − a| ⩽ r (ou < r), que faire ? lire « la distance de x à a est au plus r » puis prendre l'intervalle centré en a de rayon r (pièges : x ⩽ a + r seul, centré en −a, de rayon 2r) (choix simple, 3 var.) ×2 — 2-246",
  "|x − a| ⩽ r ou |x − a| ⩾ r : les solutions sont-elles un intervalle centré en a, ou ce qui est en dehors ? (choix simple, 2 var., sans calcul : dessin des deux réponses) ×2 — 2-246"],
  note="~4 questions. La démarche à choisir dans ce chapitre : passer de la valeur absolue à la distance, puis à l'intervalle."),
 dict(p=P2, g='Valeur absolue et distance', r='Fonction valeur absolue', t='Applications', m=[('d540f96e', 1), ('d03e49c0', 1), ('896125d8', 1), ('a0018475', 2), ('939153b6', 1), ('f4a12cab', 3), ('37b3a637', 1)], ecrire=[],
  note="10 questions : calculer une valeur absolue (nombres variés ; |π − 3|, |√b − a| où il faut le signe ; plusieurs valeurs absolues) ; distance entre deux nombres ; |x − a| = b par la distance ; |x − a| ⩽ r → intervalle centré, retrouver a et r ; |x − a| > r (réunion, 1 question : le même raisonnement, en dehors)."),
 dict(p=P2, g=None, r='Ensembles de nombres', t='Bilan', m=[('a692569a', 1), ('3b0a04c0', 1), ('b720edd7', 1), ('2069ac7e', 1), ('98eee50d', 1), ('c6634cf8', 1), ('8c31675a', 1), ('6c3ee9e6', 1), ('55341e85', 1), ('d540f96e', 1), ('d03e49c0', 1), ('a0018475', 1), ('939153b6', 1), ('f4a12cab', 1), ('37b3a637', 1)], ecrire=[],
  note="15 de l'existant + les 5 neufs évaluables de la partie (sans les cartes) → ~20. Rangement : voir la question 3 (les groupes sont dans deux branches : Ensembles et Fonctions)."),
 dict(p=P3, g='Encadrements décimaux', r='encadrement', t='Cours', m=[], ecrire=[
  "Carte : encadrement à 10⁻ⁿ près (a ⩽ x ⩽ a + 10⁻ⁿ, a décimal à n chiffres après la virgule), amplitude d'un encadrement, troncature — 2-421",
  "Quel encadrement est à 10⁻² près ? quelle est l'amplitude de 1,41 < √2 < 1,42 ? (choix, 3 var.) ×2 — 2-421"],
  note="~3 questions. Aucun modèle de cours aujourd'hui."),
 dict(p=P3, g='Encadrements décimaux', r='encadrement', t='Applications', m=[('c99ae1e8', 3), ('7d411132', 3)], ecrire=[],
  note="6 questions : encadrement à 10⁻ⁿ près (√2, √3, π, 2/7 ; développement donné ; droite agrandie ; à la dizaine, à la centaine) ; amplitude donnée (multiples de 0,5, 0,2, 0,05 ; √n entre deux entiers)."),
 dict(p=P3, g='Encadrer √2 par balayage', r='encadrement', t='Algorithmes', m=[('66cd841d', 3)], ecrire=[],
  note="3 questions, l'exemple d'algorithme du BO : faire tourner balayage(n), compléter la condition de la boucle, l'amplitude obtenue. Courte, mais complète : rien à ajouter qui compte."),
 dict(p=P3, g=None, r='arrondis et ordres de grandeur', t='Cours', m=[], ecrire=[
  "Carte : chiffres significatifs (les zéros de tête ne comptent pas, ceux de queue si) ; un résultat ne se donne pas plus précis que la donnée la moins précise ; la calculatrice donne des valeurs approchées — 2-254",
  "Vrai ou faux : « 0,0340 a trois chiffres significatifs », « 12 et 12,0 disent la même chose », « 0,333 333 333 3 affiché par la calculatrice est égal à 1/3 » (vrai/faux, 4 var.) ×2 — 2-254"],
  note="~3 questions. Les « nombres de la calculatrice » sont dans l'histoire des mathématiques du BO."),
 dict(p=P3, g=None, r='arrondis et ordres de grandeur', t='Méthodes', m=[], ecrire=[
  "Combien de chiffres significatifs garder ? données à 2 et 3 chiffres significatifs → le résultat à 2 ; choisir la règle, sans calculer (choix simple, 3 var.) ×2 — 2-254",
  "Comment contrôler ce résultat de calculatrice ? un ordre de grandeur, un arrondi, refaire le même calcul, le signe (choix simple, 3 var. : virgule mal placée, facteur 10, signe) ×2 — 2-503"],
  note="~4 questions."),
 dict(p=P3, g=None, r='arrondis et ordres de grandeur', t='Applications', m=[('10a51999', 2), ('22b0a9d6', 1), ('9f01ca57', 2), ('76fad8ba', 2), ('ca1a1201', 2)], ecrire=[],
  note="9 questions : arrondir (dont √n et p/q à la calculatrice) ; compter les chiffres significatifs ; encadrer entre deux puissances de 10 ; estimer un ordre de grandeur (pourcentage, produit, somme de puissances, rapport) ; est-ce vraisemblable (aire, masse, durée… 20 var.)."),
 dict(p=P3, g=None, r='arrondis et ordres de grandeur', t='Problèmes', m=[('22b0a9d6', 2), ('c1efaedb', 2)], ecrire=[
  "Géométrie : diagonale d'un carré de côté mesuré (c√2), à arrondir au nombre de chiffres significatifs de la mesure (case, 3 var. : diagonale, hauteur d'un triangle équilatéral, périmètre d'un cercle) — 2-254",
  "Physique : vitesse, masse volumique ou débit à partir de deux mesures de précisions différentes, résultat arrondi au bon nombre de chiffres significatifs (case, 3 var.) — 2-254"],
  note="~6 questions. 22b0a9d6 ×2 (aire d'un disque, vitesse : ses variations en contexte) ; c1efaedb ×2 (virgule de la calculatrice, unité vraisemblable, un résultat forcément faux). Les neufs relient l'arrondi aux irrationnels de la partie 1."),
 dict(p=P3, g=None, r='Décimaux : numération', t='Bilan', m=[('c99ae1e8', 1), ('7d411132', 1), ('10a51999', 1), ('22b0a9d6', 1), ('9f01ca57', 1), ('76fad8ba', 1), ('ca1a1201', 1), ('c1efaedb', 1)], ecrire=[],
  note="8 de l'existant + les 7 neufs évaluables de la partie (sans les cartes) → ~15. Ni l'algorithme de balayage. Rangé sous « Décimaux : numération », notion commune à « encadrement » et « arrondis et ordres de grandeur »."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["5", "4", "3"]) : modèles publiés du collège.
PREPARATION = [
 dict(titre='Droite graduée et comparaison', m=[('2f1302fe', 1), ('64a067cf', 1), ('e0b6d00a', 1), ('7abb09ef', 1), ('8683328e', 1)],
  note="5 questions de 5e : lire et placer une abscisse relative, comparer deux relatifs, deux fractions, ranger des relatifs."),
 dict(titre='Racines carrées et rationnels', m=[('ee4e4979', 1), ('4df558f0', 1), ('207d451a', 2), ('70c52ae9', 1)],
  note="5 questions de 4e : existence d'une racine carrée, carré et racine, encadrer une racine entre deux entiers, nombre rationnel."),
 dict(titre='Inéquations', m=[('24aff7b0', 2), ('06601c87', 2)],
  note="4 questions de 3e : résoudre ax ⩾ b, représenter ses solutions sur une droite (prépare les intervalles)."),
]

ECARTES = {
 'd6a810f4': "|expression littérale| selon le signe de x : hors programme (« toute autre utilisation [de la valeur absolue] est hors programme »)",
 '6ece66a6': "calculer une valeur absolue : doublon de d540f96e",
 '226e5b3b': "calculer une valeur absolue (entiers) : doublon de d540f96e",
 '62b99aa7': "|x| = a : point 2-458 du ch. 10 (fonction valeur absolue)",
 '80a87e34': "|x| < k : point 2-460 du ch. 10",
 'b807cc6c': "|x| = k sur la courbe : ch. 10",
 'cbf00ce7': "|x| < k sur la courbe : ch. 10",
 'be39c27d': "entiers naturels, relatifs (2-235) : ch. 3, Arithmétique",
 '2ffa6d80': "boucle bornée (2-222) : ch. 5",
 '333c2268': "écrire une boucle bornée (2-226) : ch. 5",
}
