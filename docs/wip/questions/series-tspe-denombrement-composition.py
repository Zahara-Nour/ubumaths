# Découpage et composition des séries de « Compter sans tout énumérer : le dénombrement » (Tle spé)
# m = (id8, quantité) ; « ecrire » = modèles à écrire ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = pas de groupe).
P1, P2, P3 = 'Principes de dénombrement', 'Arrangements et combinaisons', 'Problèmes de dénombrement'
S = [
 dict(p=P1, g='Principes additif et multiplicatif', r='principes additif et multiplicatif', t='Cours', m=[('71a12f45', 3)], ecrire=[
  "Carte : principe additif (réunion d'ensembles deux à deux disjoints) et principe multiplicatif (Card(A × B) = Card A × Card B) — TSPE-305",
  "Principe additif : Card(A ∪ B) = Card A + Card B, quand ? (choix : A et B disjoints ; toujours ; A ⊂ B ; même nombre d'éléments) (2 var.) — TSPE-305",
  "Card(A × B) et Card(Aᵏ) : choisir la bonne formule parmi Card A + Card B, Card A × Card B, (Card A)^Card B… (choix, 2 var.) — TSPE-306"],
  note="~6 questions. 71a12f45 (n-uplets : composantes, ordre, n-uplet ≠ ensemble, 6 var.) est de Tle complémentaire : voir la question 1. Il porte TSPE-301 (n-uplets), qui n'a aucun modèle T_SPE."),
 dict(p=P1, g='Principes additif et multiplicatif', r='principes additif et multiplicatif', t='Applications', m=[('89d49fae', 3), ('ed01a843', 3), ('a26e6e50', 1)], ecrire=[],
  note="7 questions : « ou » sans compter deux fois (4 var.), produit cartésien, menus, identifiants, formule « soit… soit… » (4 var.), Card(A × B) et Card(B × B)."),
 dict(p=P1, g="k-uplets et parties d'un ensemble", r='Principes de dénombrement', t='Cours', m=[('3ebbca97', 3)], ecrire=[
  "Carte : nombre de k-uplets d'un ensemble à n éléments (nᵏ) ; nombre de parties (2ⁿ) — TSPE-307",
  "Parties d'un ensemble à n éléments : à quoi les associer pour les compter ? mots binaires de longueur n, chemins d'un arbre à n niveaux, issues de n épreuves de Bernoulli (choix, 3 var.) — TSPE-544"],
  note="~5 questions. 3ebbca97 (2ⁿ parmi n², n!, 2n ; ensemble à 5 éléments ; n-uplet de {0 ; 1}) ×3. TSPE-544 (épreuves de Bernoulli) n'a aucun modèle : le neuf le couvre, avec les mots et les chemins."),
 dict(p=P1, g="k-uplets et parties d'un ensemble", r='Principes de dénombrement', t='Applications', m=[('67b349ab', 3), ('dfb727cd', 2), ('c0b45c61', 1), ('6a9a3d5b', 1)], ecrire=[],
  note="7 questions : cadenas, QCM, ADN, dé, mots (5 var.) ; parties, pizzas avec ou sans « au moins une » ; mots binaires ; chemins d'un arbre."),
 dict(p=P1, g=None, r='Principes de dénombrement', t='Bilan', m=[('71a12f45', 1), ('89d49fae', 1), ('ed01a843', 1), ('a26e6e50', 1), ('3ebbca97', 1), ('67b349ab', 1), ('dfb727cd', 1), ('c0b45c61', 1), ('6a9a3d5b', 1)], ecrire=[],
  note="9 de l'existant + les 3 neufs évaluables de la partie (sans la carte) → ~12."),
 dict(p=P2, g='Arrangements et permutations', r='Arrangements et permutations', t='Cours', m=[], ecrire=[
  "Carte : n! ; nombre de k-uplets d'éléments distincts n(n − 1)…(n − k + 1) = n!/(n − k)! ; nombre de permutations n! — TSPE-309",
  "Nombre de k-uplets d'éléments distincts d'un ensemble à n éléments : choisir la formule (pièges nᵏ, (n choose k), k!) (choix, 2 var.) — TSPE-309",
  "Permutation : ce qu'elle est (un n-uplet d'éléments distincts de E, tous pris) et combien il y en a ; 0! = 1, pourquoi (choix, 3 var.) — TSPE-311"],
  note="~4 questions (neufs ×1, le dernier ×2). Aucun modèle de cours aujourd'hui : rien que des calculs."),
 dict(p=P2, g='Arrangements et permutations', r='Arrangements et permutations', t='Applications', m=[('ecc7bf70', 3), ('e76a43eb', 1), ('0965c56c', 3), ('dd23bf2d', 1)], ecrire=[],
  note="8 questions : factorielle (calculer, (n + 1)! à partir de n!, quotient, 0!) ; podiums ; codes, bureaux, places, anagrammes, code mixte ; livres sur une étagère."),
 dict(p=P2, g='Combinaisons', r='combinaisons', t='Cours', m=[], ecrire=[
  "Carte : combinaison de k éléments = partie à k éléments ; (n choose k) = n(n − 1)…(n − k + 1)/k! = n!/((n − k)! k!) — TSPE-312",
  "Combinaison ou k-uplet ? {a ; b} = {b ; a} mais (a ; b) ≠ (b ; a) : l'ordre compte-t-il ? (vrai/faux, 3 var.) — TSPE-312",
  "Représenter une combinaison : partie à k éléments ↔ mot de n lettres avec k lettres A ↔ chemin du quadrillage avec k pas vers la droite (choix, 2 var.) — TSPE-545"],
  note="~5 questions (le vrai/faux ×2, la représentation ×2). TSPE-546 (chemins) est couvert par la 2e variation."),
 dict(p=P2, g='Combinaisons', r='combinaisons', t='Applications', m=[('3aca54e9', 3), ('74604a26', 1), ('0bde6091', 2), ('07ebdcbe', 1)], ecrire=[],
  note="7 questions : délégués, mains, loterie, poignées de main ; mots à deux lettres ; chemins du quadrillage (dont « passant par C ») ; chemins à k succès d'un arbre de Bernoulli."),
 dict(p=P2, g='Coefficients binomiaux et triangle de Pascal', r='Combinaisons', t='Cours', m=[('4dcbae71', 1)], ecrire=[
  "Carte : (n choose 0), (n choose 1), (n choose 2), symétrie (n choose k) = (n choose n − k), relation de Pascal — TSPE-315",
  "Relation de Pascal : laquelle est juste ? (pièges : produit, décalage des indices) ; où la lire dans le triangle (choix, 2 var.) — TSPE-316",
  "Symétrie : (n choose k) est égal à… ; pourquoi (choisir k éléments, c'est laisser les n − k autres) (choix, 2 var.) — TSPE-315"],
  note="~4 questions. 4dcbae71 ((n choose 0), (n choose 1), (n choose n)) est une question de cours : le BO demande l'explicitation pour k = 0, 1, 2."),
 dict(p=P2, g='Coefficients binomiaux et triangle de Pascal', r='Combinaisons', t='Applications', m=[('7d9d9b81', 2), ('970dab52', 1), ('ef3c495c', 2), ('2bae040c', 2)], ecrire=[],
  note="7 questions : (n choose 2), (n choose 3) ; symétrie ; Pascal sur deux coefficients, ligne suivante ; somme des (n choose k), parties d'au moins deux éléments."),
 dict(p=P2, g='Démonstrations du cours', r='Dénombrement', t='Démonstrations', m=[('185496e9', 4), ('3ca56be0', 4)], ecrire=[
  "Démontrer par dénombrement que la somme des (n choose k) vaut 2ⁿ : compter les parties de E selon leur nombre d'éléments (étapes à compléter, 3 var., + étapes à ranger) — TSPE-320"],
  note="~12 questions : les trois démonstrations du BO, chacune entière (étapes + étapes à ranger). TSPE-320 n'a pas de démonstration aujourd'hui (2bae040c fait calculer la somme, sans la démontrer). Plus d'une dizaine : les couper ferait une série d'une démonstration et demie."),
 dict(p=P2, g='Générer et compter avec Python', r='Dénombrement', t='Algorithmes', m=[('96be181c', 1), ('42ff780b', 2), ('a69dfde7', 2), ('176ccc33', 1), ('0671ee48', 1), ('dd401ba7', 1)], ecrire=[],
  note="8 questions, trois paires « faire tourner → écrire » : ligne du triangle de Pascal (96be181c puis 42ff780b) ; paires et triplets (a69dfde7 puis 176ccc33) ; permutations (0671ee48 puis dd401ba7). Les trois exemples d'algorithme du BO. Rien à écrire."),
 dict(p=P2, g=None, r='Dénombrement', t='Bilan', m=[('ecc7bf70', 1), ('e76a43eb', 1), ('0965c56c', 1), ('dd23bf2d', 1), ('3aca54e9', 1), ('74604a26', 1), ('0bde6091', 1), ('07ebdcbe', 1), ('4dcbae71', 1), ('7d9d9b81', 1), ('970dab52', 1), ('ef3c495c', 1), ('2bae040c', 1)], ecrire=[],
  note="13 de l'existant + les 6 neufs évaluables de la partie (sans les cartes) → ~19. Ni démonstration, ni programme."),
 dict(p=P2, g='Pour aller plus loin', r='combinaisons', t='Problèmes', m=[('8a6e41cc', 3)], ecrire=[],
  note="3 questions, hors bilan : combinaisons avec répétitions (glaces, bonbons, solutions entières de x + y + z = k), le seul approfondissement du BO hors algorithmes. Rien à écrire."),
 dict(p=P3, g='Reconnaître les objets à dénombrer', r='Problèmes de dénombrement', t='Méthodes', m=[('f796ffc0', 3)], ecrire=[
  "« Au moins un » : par quoi passer ? compter le complémentaire (« aucun ») et le retirer du total (choix, 3 var. : comité, code, main) ×2 — TSPE-318",
  "« Exactement k de ceci et le reste de cela » : quel calcul ? produit de deux combinaisons, pas une somme ni une seule combinaison (choix, 2 var.) ×2 — TSPE-318",
  "Quelle représentation pour ce problème ? arbre (choix successifs), tableau à double entrée (deux critères), diagramme (ensembles qui se chevauchent) (choix, 3 var.) ×2 — TSPE-317"],
  note="~9 questions. f796ffc0 (k-uplet, k-uplet d'éléments distincts ou combinaison ? 4 situations) ×3 : c'est le cœur de TSPE-318."),
 dict(p=P3, g='Tirages et dénombrements', r='Problèmes de dénombrement', t='Applications', m=[('b500b44e', 3), ('0feeabaf', 3), ('4a1deda8', 3)], ecrire=[],
  note="9 questions : avec remise, sans remise, simultanés ; « exactement » ; « au moins un »."),
 dict(p=P3, g='Dénombrer en situation', r='Problèmes de dénombrement', t='Problèmes', m=[('c3f70ab6', 3)], ecrire=[
  "Informatique : octets (2⁸), adresses, mots de passe avec contraintes (au moins un chiffre) (case, 3 var.) — TSPE-319",
  "Génétique : codons (4³ = 64), séquences de bases avec une base imposée (case, 2 var.) — TSPE-319",
  "Jeux : tournoi (matchs aller simple (n choose 2), aller-retour n(n − 1)), mains de poker avec une paire de rois exactement (case, 3 var.) — TSPE-319"],
  note="~6 questions. c3f70ab6 (probabilité par dénombrement, 4 var.) ×3 : le domaine « probabilités » du BO. Les neufs couvrent les trois autres domaines cités."),
 dict(p=P3, g=None, r='Problèmes de dénombrement', t='Bilan', m=[('f796ffc0', 1), ('b500b44e', 1), ('0feeabaf', 1), ('4a1deda8', 1), ('c3f70ab6', 1)], ecrire=[],
  note="5 de l'existant + les 6 neufs de la partie → ~11."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["2"]) : modèles publiés de 2de.
PREPARATION = [
 dict(titre='Ensembles', m=[('e41081cc', 1), ('9724dc3d', 1), ('0598a535', 1), ('e7db99fc', 1), ('0a1ff14f', 2), ('db8b5dc8', 1)],
  note="7 questions : ∈ et ⊂, réunion, intersection, ensemble vide, cardinal d'une réunion (prépare le principe additif), couple de A × B (prépare les n-uplets)."),
 dict(titre='Arbres et tirages', m=[('38fe4cd5', 2), ('52796a6c', 2), ('6ddd7dfc', 2)],
  note="6 questions : arbre de deux épreuves, urne numérotée (dénombrer), deux tirages sans remise."),
]

ECARTES = {
 '04e65a91': "triangle jusqu'à n = 8, T_COMP/T_TECHNO : doublon d'ef3c495c",
 '98ce1795': "T_TECHNO seul : doublon d'ef3c495c",
 'ff3a3a15': "factorielle en Python (1re spé) : hors des algorithmes du BO de Tle",
 '1534a5f4': "factorielle en Python (1re spé) : idem",
}
