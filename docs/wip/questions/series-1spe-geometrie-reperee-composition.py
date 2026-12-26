# Découpage et composition des séries de « Calculer pour démontrer : la géométrie repérée » (1re spé)
# m = (id8, quantité) ou (id8, quantité, [variations retenues]) ; « ecrire » = modèles à écrire (lettre du lot, ce qu'il
# demande, point) ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = pas de groupe).
P1, P2 = 'Droites et projeté orthogonal', 'Cercles et configurations'
VN, PO, EC, GR = 'vecteur normal et équation de droite', 'projeté orthogonal', 'équation de cercle', 'Géométrie repérée'
S = [
 # ── Partie 1 ───────────────────────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g=None, r=VN, t='Cours', titre='Vecteur normal et équation de droite', m=[], ecrire=[
  "A1 · Carte : vecteur normal à une droite (non nul, orthogonal à un vecteur directeur) ; n⃗(a ; b) est normal à la droite d'équation ax + by + c = 0, et une droite de vecteur normal n⃗(a ; b) a une équation ax + by + c = 0 — 1SPE-327",
  "A2 · Vecteur normal ou directeur ? (ax + by + c = 0 : n⃗(a ; b), u⃗(−b ; a) ; tout vecteur non nul colinéaire à n⃗ est normal ; deux droites sont perpendiculaires si leurs vecteurs normaux sont orthogonaux, parallèles s'ils sont colinéaires ; pièges : (b ; a), (a ; c), (−b ; a) pris pour normal) (choix, 3 var.) ×3 — 1SPE-417"],
  note="Aucun Cours aujourd'hui : ~4 questions (la carte, trois questions à choix)."),
 dict(p=P1, g=None, r=VN, t='Méthodes', titre='Vecteur normal et équation de droite', m=[], ecrire=[
  "A3 · Pour écrire l'équation de … : quel vecteur normal prendre ? (perpendiculaire à (AB) passant par C → AB⃗ ; médiatrice de [AB] → AB⃗, et le milieu de [AB] ; hauteur issue de A → BC⃗ ; tangente en A au cercle de centre Ω → ΩA⃗ ; pièges : AC⃗, un vecteur directeur de (AB)) (choix simple, 4 var.) ×3 — 1SPE-330",
  "A4 · Équation de la droite passant par A et de vecteur normal n⃗ : étapes à ranger (M(x ; y) ∈ d ⇔ AM⃗·n⃗ = 0 ; coordonnées de AM⃗ ; a(x − x_A) + b(y − y_A) = 0 ; développer, ax + by + c = 0), et la variante « ax + by + c = 0, puis c par les coordonnées de A » (étapes, 2 var.) — 1SPE-330"],
  note="Aucune Méthode aujourd'hui : ~4 questions."),
 dict(p=P1, g=None, r=VN, t='Applications', titre='Vecteur normal et équation de droite', m=[('71d10661', 3, [0, 3, 5]), ('e710f32f', 3), ('518f7f0b', 2), ('81811b59', 2), ('c2add21a', 2)], ecrire=[],
  note="12 questions : lire ou compléter un vecteur normal (équation cartésienne, réduite, vecteur directeur), équation par un point et un vecteur normal, perpendiculaire passant par un point, hauteur, médiatrice. Un peu plus d'une dizaine : cinq gestes, dont trois usages (perpendiculaire, hauteur, médiatrice) qui ne se remplacent pas. Rien à écrire."),
 dict(p=P1, g=None, r=PO, t='Cours', titre='Projeté orthogonal', m=[], ecrire=[
  "B1 · Carte : projeté orthogonal H de M sur d (H ∈ d et (MH) ⊥ d) ; MH est la distance de M à d, la plus courte des distances de M à un point de d — 1SPE-328",
  "B2 · Caractériser le projeté : H projeté de M sur d (vecteur directeur u⃗, vecteur normal n⃗) ⇔ H ∈ d et MH⃗·u⃗ = 0, ou H ∈ d et MH⃗ colinéaire à n⃗ ; M ∈ d ⇒ H = M ; pièges : MH⃗·n⃗ = 0, H ∈ d seul, MH⃗ ⊥ n⃗ (choix, 3 var.) ×3 — 1SPE-328"],
  note="Aucun Cours aujourd'hui (le point 1SPE-328 n'a aucun modèle) : ~4 questions."),
 dict(p=P1, g=None, r=PO, t='Méthodes', titre='Projeté orthogonal', m=[], ecrire=[
  "B3 · Coordonnées du projeté H de M sur d : étapes à ranger (un vecteur normal de d dirige la perpendiculaire Δ à d passant par M ; équation de Δ ; résoudre le système formé par les équations de d et Δ ; la solution donne H), et la variante par la colinéarité de MH⃗ et n⃗ (étapes, 2 var.) — 1SPE-331",
  "B4 · Distance du point M à la droite d : que calculer ? (MH, H projeté de M sur d ; pièges : MA pour un point A quelconque de d, la norme du vecteur normal, la distance de M à l'origine) (choix simple, 2 var.) ×2 — 1SPE-331"],
  note="Aucune Méthode aujourd'hui : ~4 questions."),
 dict(p=P1, g=None, r=PO, t='Applications', titre='Projeté orthogonal', m=[('9bea5ec2', 3), ('f6c423de', 3)], ecrire=[],
  note="6 questions : coordonnées du projeté (équation cartésienne, réduite avec figure, point et vecteur directeur), distance d'un point à une droite (dont la hauteur d'un triangle). Série courte : rien à ajouter."),
 dict(p=P1, g=None, r=GR, t='Bilan', m=[('71d10661', 1), ('e710f32f', 1), ('518f7f0b', 1), ('81811b59', 1), ('c2add21a', 1), ('9bea5ec2', 1), ('f6c423de', 1)], ecrire=[],
  note="7 de l'existant + 4 neufs à choix (A2, A3, B2, B4) → ~11. Ni carte ni étapes à ranger."),
 # ── Partie 2 ───────────────────────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g=None, r=EC, t='Cours', titre='Équation de cercle', m=[('47d451b4', 2)], ecrire=[
  "C1 · Carte : en repère orthonormé, M(x ; y) est sur le cercle de centre Ω(a ; b) et de rayon r ⇔ ΩM² = r² ⇔ (x − a)² + (y − b)² = r² ; une équation x² + y² + αx + βy + γ = 0 n'est pas toujours celle d'un cercle (cercle, point ou ensemble vide) — 1SPE-329",
  "C2 · Lire le centre et le rayon sur (x − a)² + (y − b)² = k : centre (a ; b), rayon √k ; (x + 2)² → abscisse −2 ; k < 0 → aucun point ; pièges : centre (−a ; −b), rayon k, rayon k/2 (choix, 3 var.) ×2 — 1SPE-329"],
  note="~5 questions : l'équation dans les deux sens (47d451b4, à choix, déjà « à savoir »), la carte, lire centre et rayon."),
 dict(p=P2, g=None, r=EC, t='Méthodes', titre='Équation de cercle', m=[], ecrire=[
  "C3 · Centre et rayon d'un cercle d'équation x² + y² − 4x + 6y − 3 = 0 : étapes à ranger (regrouper les termes en x et en y ; x² − 4x = (x − 2)² − 4 ; y² + 6y = (y + 3)² − 9 ; (x − 2)² + (y + 3)² = 16 ; le second membre est positif : centre (2 ; −3), rayon 4) (étapes, 2 var.) — 1SPE-419",
  "C4 · Pour écrire l'équation du cercle, on connaît … : que calculer ? (le centre Ω et un point A → r² = ΩA² ; un diamètre [AB] → le milieu et AB²/4 ; le centre Ω et une tangente d → la distance de Ω à d, par le projeté ; pièges : r = ΩA² , le milieu comme rayon) (choix simple, 3 var.) ×2 — 1SPE-332"],
  note="Aucune Méthode aujourd'hui : ~3 questions."),
 dict(p=P2, g=None, r=EC, t='Applications', titre='Équation de cercle', m=[('3a6583b5', 3), ('a6d7b414', 3, [0, 1, 2]), ('1602c40d', 2), ('60a428b9', 2), ('d7ad48d8', 2)], ecrire=[],
  note="12 questions : écrire l'équation (centre et rayon, centre et point, diamètre, lue sur une figure), un point est-il sur le cercle (dedans, dehors), centre et rayon d'une équation développée, cercle ou non. Un peu plus d'une dizaine : les deux sens du point (écrire, reconnaître) ont chacun leurs gestes. Rien à écrire."),
 dict(p=P2, g='Configurations dans un repère', r=GR, t='Méthodes', m=[], ecrire=[
  "D1 · Choisir un repère pour étudier une configuration : carré ABCD → (A ; AB⃗, AD⃗), orthonormé ; rectangle de côtés 4 et 3 → (A ; i⃗, j⃗) d'unité 1, pas (A ; AB⃗, AD⃗) qui n'est pas orthonormé ; triangle rectangle en A → origine A, axes portés par les côtés de l'angle droit (choix simple, 3 var.) ×2 — 1SPE-437"],
  note="Aucune Méthode aujourd'hui : ~2 questions. Le point du BO « utiliser un repère pour étudier une configuration » commence par le choix du repère, qu'aucun modèle ne demande seul."),
 dict(p=P2, g='Configurations dans un repère', r=GR, t='Problèmes', m=[('9f4c4a19', 2, [1, 2]), ('75a03073', 1), ('bbafb6dd', 1)], ecrire=[
  "D2 · Phare et bateau : un émetteur en Ω couvre un disque de rayon r ; un bateau suit une route droite (équation donnée) : point de la route le plus proche de l'émetteur (projeté), sa distance, le bateau capte-t-il le signal ? (cases, 2 var.) — 1SPE-437",
  "D3 · Route tangente à un rond-point : rond-point circulaire de centre Ω, la route le touche en A : équation de la route (vecteur normal ΩA⃗), puis le point où elle coupe un axe (cases, 2 var.) — 1SPE-437"],
  note="~6 problèmes : un carré dans un repère (triangle rectangle par la réciproque de Pythagore), deux synthèses (droite, perpendiculaire, projeté, cercle), deux problèmes en contexte."),
 dict(p=P2, g='Pour aller plus loin', r=GR, t='Problèmes', m=[('64f54fc1', 3), ('a98fd3cf', 3), ('8cbfcf4b', 3)], ecrire=[],
  note="9 questions : les approfondissements du BO (points équidistants de l'axe des abscisses et d'un point : la parabole ; intersection d'un cercle, d'une parabole avec une droite parallèle à un axe). En fin de partie, hors bilan. Rien à écrire."),
 dict(p=P2, g=None, r=GR, t='Bilan', m=[('47d451b4', 1), ('3a6583b5', 1), ('a6d7b414', 1), ('1602c40d', 1), ('60a428b9', 1), ('d7ad48d8', 1), ('9f4c4a19', 1, [2])], ecrire=[],
  note="7 de l'existant + 4 neufs (C2, C4, D1, D2) → ~11. Sans approfondissement ; une seule question de configuration (IJ² dans le carré) et un problème en contexte."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["2"]).
PREPARATION = [
 dict(titre='Équations de droites dans un repère', m=[('36c21f21', 2, [0, 1]), ('d8a958ba', 1, [0]), ('7c0f1c1a', 2, [0, 2]), ('718b7183', 1, [0])],
  note="6 questions de 2de : vecteur directeur lu sur une équation, équation par un point et un vecteur directeur, point sur une droite, équation cartésienne tirée d'une réduite, point d'intersection de deux droites (il sert au projeté)."),
 dict(titre='Milieu et distance dans un repère orthonormé', m=[('59f818c4', 2, [0, 1]), ('576e8aed', 3, [0, 3, 4])],
  note="5 questions de 2de : milieu d'un segment, extrémité connaissant le milieu, distance AB, « C est-il sur le cercle de centre A ? », « C est-il sur la médiatrice ? » (déjà l'idée du cercle et de la médiatrice)."),
]

# Publiés retenus sans erreur prévue sur une case d'écriture (question:specs) : à compléter dans le lot.
ERREURS_A_COMPLETER = [
 '71d10661', 'e710f32f', '518f7f0b', '81811b59', 'c2add21a', '9bea5ec2', 'f6c423de',
 '3a6583b5', 'a6d7b414', '60a428b9', '9f4c4a19', 'bbafb6dd', '64f54fc1', 'a98fd3cf', '8cbfcf4b',
 '36c21f21', 'd8a958ba', '7c0f1c1a', '718b7183', '59f818c4', '576e8aed',
]

ECARTES = {
 '6e074f0e': "équation de (AB) par deux points (2de) : déjà vue en 2de, la Préparation garde le point et le vecteur directeur, plus proche de « point et vecteur normal »",
 'c23f5a94': "droites parallèles ou sécantes (2de) : le chapitre parle de perpendicularité ; le parallélisme par les vecteurs normaux est dans A2",
 '044a3ae3': "cercle de diamètre [AB] (ch. 7, produit scalaire) : déjà dans ses séries, la Préparation ne reprend pas la même année",
}

QUESTIONS = [
 "1. Deux parties (Droites et projeté orthogonal · Cercles et configurations), chacune avec son bilan (~11 q.) ? Recommandation : deux ; une seule partie ferait un bilan de ~22 questions à couper.",
 "2. Équation de cercle en un seul groupe (Cours · Méthodes · Applications de 12 q.), ou deux (« Écrire une équation de cercle », « Centre et rayon d'une équation ») ? Recommandation : un seul.",
 "3. Problèmes en contexte D2 (phare et bateau : projeté et distance) et D3 (route tangente à un rond-point) ? Recommandation : les deux.",
 "4. Méthode D1 « choisir un repère » (carré, rectangle non carré, triangle rectangle) ? Recommandation : oui, c'est le premier geste du point 1SPE-437.",
 "5. Préparation : deux séries de 2de (équations de droites ; milieu et distance), niveauxPreparation [\"2\"] ? Le produit scalaire et la forme canonique viennent de chapitres de la même année : pas en Préparation.",
 "6. 21 modèles publiés retenus n'ont pas d'erreurs prévues (15 de 1re spé, 6 de 2de en Préparation) : les compléter dans le lot (règle du 2026-12-13), trois par case d'écriture. C'est le gros du lot ; je le fais, sauf avis contraire.",
]
