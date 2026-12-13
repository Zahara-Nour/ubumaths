# Découpage et composition des séries de « Calculer une longueur inaccessible : le théorème de Thalès » (3e)
# m = (id8, quantité[, variations]) ; « ecrire » = modèles à écrire ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = pas de groupe).
P1, P2 = 'Théorème de Thalès', 'Réciproque et contraposée'
S = [
 dict(p=P1, g='Configurations de Thalès', r='calcul de longueurs', t='Cours', m=[('16478dab', 1, [0, 1])], ecrire=[
  "C1. Carte « Le théorème de Thalès » : (BM) et (CN) sécantes en A, (MN) // (BC) ⇒ AM/AB = AN/AC = MN/BC ; les deux configurations (triangles emboîtés, papillon), avec leur figure ; les longueurs du petit triangle en haut — 3-022",
  "C2. Vrai ou faux, 4 var. : « on peut appliquer le théorème de Thalès sans droites parallèles » (faux) ; « AM/MB = AN/NC est l'égalité de Thalès » (faux) ; « dans un papillon, A est entre M et B » (vrai) ; « MN/BC fait partie de l'égalité » (vrai) ×2 — 3-059"],
  note="1 carte + 3 questions. 16478dab, variations 0 et 1 seulement (nommer la configuration : « À savoir » à choix → Cours, voir la question 3)."),
 dict(p=P1, g='Configurations de Thalès', r='calcul de longueurs', t='Applications', m=[('16478dab', 3, [2, 3, 4, 5]), ('034e6b74', 3)], ecrire=[],
  note="6 questions : quels triangles, quelles droites parallèles (16478dab, variations 2 à 5), puis l'égalité des rapports dans les deux configurations, à l'endroit et à l'envers (034e6b74)."),
 dict(p=P1, g='Calculer une longueur', r='calcul de longueurs', t='Méthodes', m=[], ecrire=[
  "M1. « On connaît AM, AB et BC ; on cherche MN : quelle égalité utiliser ? » choix simple : AM/AB = MN/BC (pièges : AN/AC = MN/BC, deux inconnues ; AM/MB = MN/BC ; AB/AM = MN/BC) ; 3 var. (longueur cherchée MN, AN, AB) ×2 — 3-060",
  "M2. « On connaît AM et MB, pas AB : par quoi commencer ? » choix simple : calculer AB = AM + MB (pièges : utiliser MB à la place de AB ; calculer AB = MB − AM ; appliquer Thalès dans AMN et MBC) ; 2 var. (emboîtés : AB = AM + MB ; papillon : BM = AM + AB) ×1 — 3-060",
  "M3. Calculer MN avec Thalès : 5 étapes à ranger (citer les points alignés et les droites parallèles ; écrire l'égalité des rapports ; remplacer par les longueurs connues ; produit en croix ; conclure avec l'unité) ×1 — 3-060",
  "M4. « Avant d'écrire l'égalité de Thalès, que faut-il savoir ? » choix simple : que (MN) et (BC) sont parallèles et que les points sont alignés (pièges : que le triangle est rectangle ; que M est le milieu de [AB] ; que AM < AB) ×1 — 3-022"],
  note="5 questions, aucune ne fait le calcul."),
 dict(p=P1, g='Calculer une longueur', r='calcul de longueurs', t='Applications', m=[('f55d07b0', 8)], ecrire=[],
  note="8 questions : le seul modèle du point en a 9 variations toutes différentes (longueur cherchée dans le petit ou le grand triangle, MB donné à la place de AB, papillon, inconnue au dénominateur)."),
 dict(p=P1, g='Calculer une longueur', r='calcul de longueurs', t='Problèmes', m=[('210bffdd', 3)], ecrire=[
  "P1. Hauteur par l'ombre, 2 var. : un bâton de 1,5 m a une ombre de 2 m, l'arbre une ombre de 12 m, rayons parallèles (emboîtés) ; la pyramide de Khéops et le bâton de Thalès (repère historique du BO) ; case, unité m ×2 — 3-060",
  "P2. Largeur d'une rivière (papillon), 2 var. : jalons des deux côtés, (AB) // (CD), trois longueurs données, la largeur demandée ; case ×2 — 3-060",
  "P3. Charpente ou toboggan, 2 var. : barre parallèle au sol, longueur de la barre ; la longueur donnée est la partie restante (MB), pas AB ; case ×2 — 3-060"],
  note="9 questions : 210bffdd (droites perpendiculaires à une même droite, rectangle, MB demandé) et 3 problèmes en contexte : le titre du chapitre est « une longueur inaccessible », et aucun modèle d'aujourd'hui n'en a."),
 dict(p=P1, g=None, r='calcul de longueurs', t='Bilan', m=[('16478dab', 1, [2, 3, 4, 5]), ('034e6b74', 1), ('f55d07b0', 1), ('210bffdd', 1)], ecrire=[],
  note="4 de l'existant + les 8 neufs évaluables de la partie (C2, M1, M2, M3, M4, P1, P2, P3) → 12."),
 dict(p=P2, g=None, r='réciproque', t='Cours', m=[], ecrire=[
  "C3. Carte « Réciproque et contraposée » : réciproque (AM/AB = AN/AC et les points A, M, B et A, N, C dans le même ordre ⇒ (MN) // (BC)) ; contraposée (AM/AB ≠ AN/AC ⇒ (MN) et (BC) non parallèles) ; à quoi sert chacune — 3-055",
  "C4. Vrai ou faux, 4 var. : « si AM/AB = AN/AC et les points sont dans le même ordre, (MN) // (BC) » (vrai) ; « si AM/AB ≠ AN/AC, (MN) et (BC) ne sont pas parallèles » (vrai) ; « la réciproque sert à calculer une longueur » (faux) ; « il suffit que AM/AB = AN/AC, l'ordre des points ne compte pas » (faux) ×2 — 3-055"],
  note="1 carte + 2 questions."),
 dict(p=P2, g=None, r='réciproque', t='Méthodes', m=[], ecrire=[
  "M5. « Quelle propriété utiliser ? » choix simple, 3 var. : prouver que deux droites sont parallèles → la réciproque ; prouver qu'elles ne le sont pas → la contraposée ; calculer une longueur → le théorème (les trois en options, plus « Pythagore ») ×2 — 3-055",
  "M6. Prouver que (MN) // (BC) : 5 étapes à ranger (calculer AM/AB ; calculer AN/AC ; constater l'égalité ; vérifier l'ordre des points ; conclure par la réciproque) ×1 — 3-055",
  "M7. « AM/AB = 3/7 et AN/AC = 4,5/10,5 : comment les comparer ? » choix simple : produits en croix (ou simplifier) (pièges : arrondir chaque quotient au dixième ; comparer les numérateurs ; comparer les différences AB − AM et AC − AN) ×1 — 3-055"],
  note="4 questions, sans calcul."),
 dict(p=P2, g=None, r='réciproque', t='Applications', m=[('37c13d51', 4)], ecrire=[
  "A1. Rapports égaux, points dans un ordre différent (M entre A et B, A entre N et C) : les droites sont-elles parallèles ? choix (non, la réciproque ne s'applique pas ; pièges : oui par la réciproque ; non par la contraposée) ; 2 var. ×1 — 3-055"],
  note="5 questions : 37c13d51 (4 variations, emboîtés et papillon, données AM ou MB) toujours avec les points dans le bon ordre ; A1 vérifie l'ordre, que personne ne vérifie aujourd'hui."),
 dict(p=P2, g=None, r='réciproque', t='Bilan', m=[('37c13d51', 2)], ecrire=[],
  note="37c13d51 ×2 + les 5 neufs évaluables de la partie (C4, M5, M6, M7, A1) → 7. Petit : la partie l'est."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["4"]).
PREPARATION = [
 dict(titre="Droite des milieux", m=[('bdcc75c5', 5)],
  note="5 questions de 4e : les trois théorèmes de la droite des milieux (automatisme du BO de 3e), cas particulier de Thalès."),
 dict(titre="Égalité de deux quotients", m=[('44a3062b', 3, [4, 0, 1]), ('21c79ea0', 1, [0])],
  note="4 questions de 4e : trouver x dans x/a = c/b, quatrième proportionnelle dans un tableau, x/p = y/q ; c'est le calcul de la dernière étape de Thalès."),
]

ECARTES = {
 '19889310': "proportionnalité, graphique et Thalès (3-037) : point du chapitre 7 (fonctions linéaires)",
 '277be356': "calculs liés à une homothétie (3e, sans point) : l'homothétie n'est plus au BO de 3e",
 'a5e70b85': "image d'un point par une homothétie (3e, sans point) : idem",
 '1f133534': "triangles semblables (3e, sans point) : hors du BO de cycle 4",
 '1584c3b5': "agrandissement et réduction, aires et volumes (3e, sans point) : hors du BO de 3e",
 '342cff76': "comparer avec un rapport (4e) : sans lien direct avec Thalès",
}
