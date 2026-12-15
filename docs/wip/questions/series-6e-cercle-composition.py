# Découpage et composition des séries de « Tracer à distance égale : le cercle » (6e)
# m = (id8, quantité[, variations retenues]) ; « ecrire » = modèles à écrire ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = bilan).
# Les 5 points du chapitre (6-160 à 6-164) sont tous rangés sous le même nœud « cercle »
# (Géométrie › Figures planes › cercle) : toutes les séries ont cette notion, chaque groupe a un nom.
P1, P2 = 'Distances', 'Cercle et disque'
S = [
 # ── Partie 1 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g='Distance entre deux points', r='cercle', t='Cours', m=[], ecrire=[
  "C1. Carte : la distance entre deux points (AB est la longueur du segment [AB] ; AB est un nombre, [AB] un segment ; si C est sur [AB], AC + CB = AB, sinon AC + CB est plus grand que AB) — 6-160",
  "C2. Vrai ou faux, 3 var. : « la notation [AB] désigne une longueur » (faux) ; « si AC + CB = AB, alors C est sur le segment [AB] » (vrai) ; « pour tout point C, AC + CB = AB » (faux) ×2 — 6-160"],
  note="1 carte + 2 questions : la notation AB / [AB] et le chemin le plus court."),
 dict(p=P1, g='Distance entre deux points', r='cercle', t='Méthodes', m=[], ecrire=[
  "M1. « On connaît AB, AC et CB. Comment savoir si C est sur le segment [AB] ? » choix simple : comparer AC + CB et AB (pièges : vérifier que AC = CB ; comparer AC et AB ; on ne peut pas savoir sans figure) ×1 — 6-160"],
  note="1 question : choisir la démarche avant 4a86db27 v3, où on la fait."),
 dict(p=P1, g='Distance entre deux points', r='cercle', t='Applications', m=[('4a86db27', 4)], ecrire=[],
  note="4 questions, les 4 variations : AB = AC + CB quand C est sur [AB], AB plus petit sinon, C sur [AB] ? d'après trois longueurs, comparer deux chemins."),
 dict(p=P1, g="Milieu d'un segment", r='cercle', t='Cours', m=[], ecrire=[
  "C3. Carte : le milieu d'un segment (I est sur [AB] et IA = IB ; alors IA = IB = AB ÷ 2 ; codage des deux longueurs égales) — 6-161",
  "C4. Vrai ou faux, 3 var. : « si IA = IB, alors I est le milieu de [AB] » (faux : I peut être hors du segment) ; « le milieu d'un segment de 7 cm est à 3,5 cm de chaque bout » (vrai, longueur tirée) ; « si I est sur [AB], alors I est le milieu de [AB] » (faux) ×2 — 6-161"],
  note="1 carte + 2 questions : les deux conditions de la définition."),
 dict(p=P1, g="Milieu d'un segment", r='cercle', t='Méthodes', m=[], ecrire=[
  "M2. « Pour prouver que I est le milieu de [AB], que faut-il vérifier ? » choix simple : I est sur [AB] et IA = IB (pièges : IA = IB seulement ; I est sur [AB] seulement ; IA = AB) ×1 — 6-161",
  "M3. « Placer le milieu d'un segment [AB] de 7,4 cm » : 3 étapes à ranger (mesurer AB : 7,4 cm ; calculer la moitié : 3,7 cm ; placer I sur [AB] à 3,7 cm de A), longueur tirée ×1 — 6-161"],
  note="2 questions."),
 dict(p=P1, g="Milieu d'un segment", r='cercle', t='Applications', m=[('3ec74bbc', 3)], ecrire=[],
  note="3 questions, les 3 variations : AI d'après AB, AB d'après AI (figures codées), I est-il le milieu ? (même distance, sur le segment)."),
 dict(p=P1, g=None, r='cercle', t='Bilan', m=[('4a86db27', 2, [0, 2]), ('3ec74bbc', 2, [0, 2])], ecrire=[],
  note="4 de l'existant + les 5 neufs évaluables de la partie (C2, M1, C4, M2, M3) → 9."),
 # ── Partie 2 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g='Vocabulaire du cercle', r='cercle', t='Cours', m=[('b8939937', 2, [2, 5])], ecrire=[
  "C5. Carte : cercle, centre, rayon, diamètre, corde, disque (figure légendée ; un rayon / le rayon : un segment ou une longueur ; diamètre = 2 × rayon ; un diamètre est une corde qui passe par le centre) — 6-162",
  "C6. Vrai ou faux, 3 var. : « un diamètre est une corde » (vrai) ; « une corde passe toujours par le centre » (faux) ; « le rayon est la moitié du diamètre » (vrai) ×2 — 6-162"],
  note="1 carte + 4 questions. b8939937 v2 (cercle ou disque ?) et v5 (« le rayon » ou « un rayon » ?) : des « À savoir » à choix, donc en Cours."),
 dict(p=P2, g='Vocabulaire du cercle', r='cercle', t='Méthodes', m=[], ecrire=[
  "M4. « Tracer le cercle de diamètre [AB] » : 3 étapes à ranger (placer le milieu I de [AB] ; piquer le compas en I et l'ouvrir jusqu'à A ; tracer le cercle) ×1 — 6-162",
  "M5. « Pour tracer un cercle de diamètre 7 cm, de combien ouvrir le compas ? » choix simple : 3,5 cm, la moitié du diamètre (pièges : 7 cm ; 14 cm ; 7 cm puis on trace la moitié du cercle), diamètre tiré ×1 — 6-162"],
  note="2 questions : le lien milieu ↔ centre, rayon ↔ diamètre, avant de tracer (c9bc598a)."),
 dict(p=P2, g='Vocabulaire du cercle', r='cercle', t='Applications', m=[('b8939937', 4, [1, 3, 4, 6]), ('10d20825', 3), ('c9bc598a', 3)], ecrire=[],
  note="10 questions : rayon ↔ diamètre, longueur possible d'une corde, désigner un segment, segment → rayon / diamètre / corde (choix multiple, v6, préférée à v0 qui la double) ; retrouver le programme d'un cercle tracé ; tracer au compas (diamètre donné, diamètre [AB], programme de construction)."),
 dict(p=P2, g='Cercle et disque : ensembles de points', r='cercle', t='Cours', m=[('48524505', 2, [4])], ecrire=[
  "C7. Carte : le cercle de centre O et de rayon r est l'ensemble des points à r de O ; le disque, celui des points à r de O au plus ; un point M est sur le cercle si OM = r, dans le disque si OM ≤ r, hors du disque si OM > r — 6-163"],
  note="1 carte + 2 questions : 48524505 v4 (« l'ensemble des points à r cm au plus / exactement de O ») est un « À savoir » à choix, donc en Cours, ses deux cas (quantité 2)."),
 dict(p=P2, g='Cercle et disque : ensembles de points', r='cercle', t='Applications', m=[('48524505', 5, [0, 1, 2, 3, 5])], ecrire=[],
  note="5 questions : quels points sont sur le cercle, dans le disque (d'après OM), où est M, tracer l'ensemble des points à une distance donnée, lire OM sur la figure."),
 dict(p=P2, g='Problèmes de distances à un point', r='cercle', t='Méthodes', m=[], ecrire=[
  "M6. « Trouver les points situés à 3 cm de A et à 2 cm de B : que tracer ? » choix simple, 2 var. : exactement → le cercle de centre A de rayon 3 cm et celui de centre B de rayon 2 cm, puis prendre leurs points communs (pièges : un seul cercle de centre A de rayon 5 cm ; le segment [AB] ; le milieu de [AB]) ; « au plus » → les deux disques et leur partie commune, distances tirées ×2 — 6-164"],
  note="2 questions : passer de « à telle distance de » au cercle, de « au plus » au disque."),
 dict(p=P2, g='Problèmes de distances à un point', r='cercle', t='Problèmes', m=[('2f3da9ce', 6)], ecrire=[],
  note="6 questions, les 6 variations : chèvre et touffe d'herbe, maisons à moins de… et plus de…, points à a de A et b de B, couronne entre deux cercles, deux disques, zone broutée dans un enclos."),
 dict(p=P2, g=None, r='cercle', t='Bilan', m=[('b8939937', 2, [1, 6]), ('10d20825', 1), ('c9bc598a', 1, [1]), ('48524505', 2, [0, 2]), ('2f3da9ce', 3, [0, 2, 3])], ecrire=[],
  note="9 de l'existant + les 4 neufs évaluables de la partie (C6, M4, M5, M6) → 13."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["CM2"]).
PREPARATION = [
 dict(titre='Le cercle au CM2', m=[('7d048525', 1), ('2e15c33a', 1), ('f988f07a', 2, [0, 2])],
  note="4 questions de CM1-CM2 : tracer un segment de longueur donnée, tracer un cercle de rayon donné (règle et compas), nommer un trait (rayon, diamètre, corde, arc), quel point est sur le cercle ou hors du disque."),
]

ECARTES = {
 'b8939937 v0': "segment → rayon / diamètre / corde, réponse unique : v6 (choix multiple) le fait mieux",
 'f988f07a v1, v3': "cercle ou disque, rayon ↔ diamètre (CM) : doublés par b8939937 v2 et v1 en 6e",
 '6fd368e5': "tracer droite, segment, demi-droite (CM2 et 6e) : hors du chapitre",
 'cfb4c692, ccb4f5e5, 4343af4c, 8ac28cf5': "périmètre du disque : ch. 10",
 '0ecb0f0e, ec11ca90': "cercle circonscrit : ch. 12",
}
