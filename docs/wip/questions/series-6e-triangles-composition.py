# Découpage et composition des séries de « Calculer un angle sans le mesurer : les triangles » (6e)
# m = (id8, quantité[, variations retenues, numérotées depuis 0]) ; « ecrire » = modèles à écrire ;
# « note » = recommandation ; dans les notes, les variations sont numérotées depuis 1, comme dans l'appli. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = bilan).
# Arbre (prod, 2026-12-15) : les 7 points (6-173 à 6-178, 6-207) sont sur « Géométrie › Figures planes › triangles »
# (892e4d01), nœud sans enfant. Toutes les séries ont cette notion ; chaque groupe a un nom de groupe.
# Trois parties, chacune avec son bilan. Ni démonstration (la somme des angles est démontrée en 5e), ni algorithme,
# ni approfondissement au BO de 6e.
# Les neufs évaluables (cartes exclues) entrent chacun une fois dans le bilan de leur partie.
P1, P2, P3 = 'Construire un triangle', "Les angles d'un triangle", 'Le cercle circonscrit'
TRI = 'triangles'
S = [
 # ── Partie 1 : Construire un triangle ───────────────────────────────────────────────────
 dict(p=P1, g='Construire un triangle', r=TRI, t='Cours', m=[], ecrire=[
  "C1. Carte « Construire un triangle » : d'abord un croquis à main levée, codé, avec les mesures ; trois longueurs → un côté à la règle, puis deux arcs de cercle au compas ; deux longueurs et l'angle entre elles → règle et rapporteur ; un côté et les deux angles à ses extrémités → rapporteur aux deux bouts ; triangle isocèle, équilatéral, rectangle : leurs codes donnent les mesures qui manquent ; figure — 6-173",
  "C2. Vrai ou faux, 3 var. : « le croquis à main levée doit être en vraie grandeur » (faux) ; « pour construire un triangle de côtés 4 cm, 5 cm et 6 cm, on trace un côté puis deux arcs de cercle » (vrai) ; « on connaît un côté et les deux angles à ses extrémités : on peut construire le triangle » (vrai) ×2 — 6-173"],
  note="1 carte + 2 questions. Aucun Cours n'existe sur la construction."),
 dict(p=P1, g='Construire un triangle', r=TRI, t='Méthodes', m=[], ecrire=[
  "M1. « On connaît … du triangle. Quels instruments pour le construire ? » choix simple, 3 var. : trois longueurs → règle et compas ; deux longueurs et l'angle entre elles → règle et rapporteur ; un côté et deux angles → règle et rapporteur aux deux extrémités (pièges : l'équerre seule ; le compas seul ; la règle seule) ×2 — 6-173",
  "M2. « Construire le triangle ABC tel que AB = 6 cm, AC = 4 cm, BC = 5 cm » : 4 étapes à ranger (tracer [AB] de 6 cm ; arc de centre A et de rayon 4 cm ; arc de centre B et de rayon 5 cm ; C au point commun des arcs, tracer [AC] et [BC]), longueurs tirées ×1 — 6-173",
  "M3. « Construire le triangle ABC tel que AB = 5 cm, Â = 40°, B̂ = 70° » : 4 étapes à ranger (tracer [AB] ; au rapporteur, en A, une demi-droite qui fait 40° avec [AB] ; en B, une demi-droite qui fait 70° avec [BA] ; C au point commun des deux demi-droites), mesures tirées ×1 — 6-173"],
  note="4 questions, sans tracer : choisir les instruments selon les données, ranger les étapes des deux constructions principales."),
 dict(p=P1, g='Construire un triangle', r=TRI, t='Applications', m=[('f06e45e8', 7, [0, 2, 4, 5, 8, 9, 10])], ecrire=[],
  note="7 constructions à faire dans la figure (f06e45e8, 7 des 12) : reporter des longueurs au compas (v1), un côté et deux angles (v3), trois côtés en cm (v5), deux côtés et l'angle entre eux (v6), d'après un croquis : isocèle, équilatéral, rectangle (v9, v10, v11). Écartées : v2 (double de v6, longueur en segment), v12 (double de v3), v4, v7, v8 (au groupe suivant)."),
 dict(p=P1, g='Trois longueurs, un triangle ?', r=TRI, t='Cours', m=[], ecrire=[
  "C3. Vrai ou faux, 3 var. : « avec trois longueurs, on peut toujours construire un triangle » (faux) ; « 3 cm, 4 cm et 8 cm : les deux arcs de cercle ne se coupent pas » (vrai) ; « si le plus long côté est plus court que les deux autres réunis, les arcs se coupent » (vrai) ×2 — 6-173"],
  note="2 questions : le BO de 6e fait « remarquer » au compas que trois longueurs ne donnent pas toujours un triangle (l'inégalité triangulaire est énoncée en 5e)."),
 dict(p=P1, g='Trois longueurs, un triangle ?', r=TRI, t='Méthodes', m=[], ecrire=[
  "M4. « Peut-on construire un triangle de côtés a cm, b cm et c cm ? Comment le savoir sans le construire ? » choix simple : comparer la plus grande longueur à la somme des deux autres (pièges : comparer les deux plus petites ; ajouter les trois longueurs ; regarder si une longueur dépasse 10 cm) ×1 — 6-173"],
  note="1 question. À trancher : le BO de 6e parle d'une remarque au compas ; f06e45e8 v8 la fait déjà dire (« KL est trop long »). Sans cette Méthode, le groupe garde Cours et Applications."),
 dict(p=P1, g='Trois longueurs, un triangle ?', r=TRI, t='Applications', m=[('f06e45e8', 3, [3, 6, 7])], ecrire=[],
  note="3 questions : trois longueurs, un triangle ou pas (v4) ; cocher les paires de longueurs qui permettent de placer J (v7) ; pourquoi les arcs ne se coupent pas (v8)."),
 dict(p=P1, g=None, r=TRI, t='Bilan', m=[('f06e45e8', 2, [0, 2, 3, 4, 5, 6, 7, 8, 9, 10])], ecrire=[],
  note="2 de l'existant (une construction, ou une question de longueurs) + les 6 neufs évaluables de la partie (C2, C3, M1 à M4) → 8."),
 # ── Partie 2 : Les angles d'un triangle ─────────────────────────────────────────────────
 dict(p=P2, g="Somme des angles d'un triangle", r=TRI, t='Cours', m=[('4e98c2d6', 1, [0])], ecrire=[
  "C4. Carte « La somme des angles d'un triangle » : dans tout triangle, Â + B̂ + Ĉ = 180°, quelle que soit sa taille ; exemple 50° + 60° + 70° ; d'où : un triangle a au plus un angle droit ou obtus ; figure (les trois angles mis bout à bout forment un angle plat) — 6-175",
  "C5. Vrai ou faux, 3 var. : « un grand triangle a une somme d'angles plus grande qu'un petit » (faux) ; « un triangle peut avoir deux angles obtus » (faux) ; « un triangle peut avoir trois angles aigus » (vrai) ×2 — 6-175"],
  note="1 carte + 3 questions : la somme vaut 180° (4e98c2d6 v1, « À savoir » à choix, donc en Cours) et ses conséquences."),
 dict(p=P2, g="Somme des angles d'un triangle", r=TRI, t='Méthodes', m=[], ecrire=[
  "M5. « Dans le triangle ABC, on connaît B̂ et Ĉ. Comment trouver Â ? » choix simple : 180° − (B̂ + Ĉ) (pièges : B̂ + Ĉ ; 180° − B̂ ; le mesurer au rapporteur sur la figure à main levée), mesures tirées ×1 — 6-176",
  "M6. « Un triangle peut-il avoir des angles de a°, b° et c° ? Que faire ? » choix simple : ajouter les trois mesures et comparer à 180° (pièges : vérifier que chacune est plus petite que 90° ; vérifier que chacune est plus petite que 180° ; essayer de le construire) ×1 — 6-175"],
  note="2 questions : la démarche du troisième angle, et le test des trois mesures."),
 dict(p=P2, g="Somme des angles d'un triangle", r=TRI, t='Applications', m=[('7a3e2bc9', 2, [0, 3]), ('4e98c2d6', 1, [1])], ecrire=[],
  note="3 questions : le troisième angle (7a3e2bc9 v1, v4) ; trois mesures, un triangle ou pas (4e98c2d6 v2)."),
 dict(p=P2, g='Angles des triangles particuliers', r=TRI, t='Cours', m=[('e4b77481', 3, [1, 2, 6])], ecrire=[
  "C6. Carte « Les angles des triangles particuliers » : isocèle en A → B̂ = Ĉ (les angles à la base), et un triangle qui a deux angles égaux est isocèle ; équilatéral → trois angles de 60° ; rectangle → les deux angles aigus font 90° à eux deux ; rectangle isocèle → 45° et 45° ; figures codées — 6-174",
  "C7. Vrai ou faux, 3 var. : « dans un triangle isocèle en A, les angles B̂ et Ĉ ont la même mesure » (vrai) ; « un triangle équilatéral peut avoir un angle droit » (faux) ; « dans un triangle isocèle en A, Â = B̂ » (faux) ×2 — 6-174"],
  note="1 carte + 5 questions : équilatéral 60° (e4b77481 v2), deux ou trois angles égaux (v3), somme des angles aigus (v7) : des « À savoir », donc en Cours."),
 dict(p=P2, g='Angles des triangles particuliers', r=TRI, t='Méthodes', m=[], ecrire=[
  "M7. « ABC est isocèle en A. On connaît … Comment trouver … ? » choix simple, 2 var. : Â connu → (180° − Â) ÷ 2 (pièges : 180° − Â ; Â ÷ 2 ; 180° − 2 × Â) ; B̂ connu → 180° − 2 × B̂ (pièges : 180° − B̂ ; (180° − B̂) ÷ 2 ; B̂), mesures tirées ×2 — 6-174",
  "M8. « ABC est rectangle en A ; on connaît B̂. Comment trouver Ĉ ? » choix simple : 90° − B̂ (pièges : 180° − B̂ ; 90° + B̂ ; B̂), mesure tirée ×1 — 6-174"],
  note="3 questions : la démarche pour chaque triangle particulier, sans calcul."),
 dict(p=P2, g='Angles des triangles particuliers', r=TRI, t='Applications', m=[('e4b77481', 4, [0, 3, 4, 5]), ('7a3e2bc9', 3, [1, 2, 4])], ecrire=[],
  note="7 questions : isocèle, angle à la base (e4b77481 v1) ; rectangle, l'autre angle aigu (v4) ; nature d'après deux angles (v5) ; rectangle isocèle (v6) ; isocèle, angles à la base puis au sommet (7a3e2bc9 v2, v3) ; rectangle, un angle double de l'autre (v5)."),
 dict(p=P2, g="Problèmes d'angles", r=TRI, t='Méthodes', m=[], ecrire=[
  "M9. « Construire le triangle ABC tel que AB = 6 cm, Â = 50° et Ĉ = 70°. Par quoi commencer ? » choix simple : calculer B̂ = 60° (pièges : tracer en A un angle de 70° ; tracer en B un angle de 70° ; c'est impossible, Ĉ n'est pas au bout de [AB]), mesures tirées ×1 — 6-176"],
  note="1 question : la somme des angles au service d'une construction (point 6-176)."),
 dict(p=P2, g="Problèmes d'angles", r=TRI, t='Problèmes', m=[], ecrire=[
  "P1. « Problème : le toit de la cabane » : le pignon est un triangle isocèle, l'angle au sommet mesure s° (100 à 130, pair) ; quel angle avec le plancher ? 1 case, 3 erreurs prévues (180 − s ; s ÷ 2 ; 180 − 2s) — 6-176",
  "P2. « Problème : deux triangles côte à côte » : A, B, C alignés, D hors de la droite ; dans ABD, Â et D̂ donnés ; dans BCD, Ĉ donné ; 3 cases : ABD, DBC (angle plat), BDC ; 3 erreurs prévues par case (180 − a ; a + d ; l'angle plat oublié) — 6-176",
  "P3. « Problème : la maison » : un carré surmonté d'un triangle équilatéral ; angle entre un côté du carré et un côté du toit, angle au sommet ; 2 cases (60 ; 150) ; 3 erreurs prévues par case (90 ; 120 ; 180) — 6-174, 6-176"],
  note="3 problèmes (6 cases) : modéliser une situation et enchaîner les propriétés."),
 dict(p=P2, g=None, r=TRI, t='Bilan', m=[('4e98c2d6', 1, [1]), ('7a3e2bc9', 2), ('e4b77481', 2, [0, 3, 4, 5])], ecrire=[],
  note="5 de l'existant + les 10 neufs évaluables de la partie (C5, M5, M6, C7, M7, M8, M9, P1 à P3) → 15."),
 # ── Partie 3 : Le cercle circonscrit ────────────────────────────────────────────────────
 dict(p=P3, g='Médiatrices et cercle circonscrit', r=TRI, t='Cours', m=[('c199bf10', 2), ('ec11ca90', 1, [0])], ecrire=[
  "C8. Carte « Le cercle circonscrit » : les trois médiatrices d'un triangle se coupent en un même point O ; O est à la même distance des trois sommets (rappel : un point de la médiatrice de [AB] est à égale distance de A et de B, ch. 9) ; le cercle de centre O qui passe par A passe aussi par B et C : c'est le cercle circonscrit ; O peut être hors du triangle ; figure — 6-177, 6-178"],
  note="1 carte + 3 questions : la troisième médiatrice (c199bf10 v1), vrai ou faux sur les médiatrices (v2), le centre du cercle circonscrit (ec11ca90 v1)."),
 dict(p=P3, g='Médiatrices et cercle circonscrit', r=TRI, t='Méthodes', m=[], ecrire=[
  "M10. « Construire le cercle circonscrit au triangle ABC » : 4 étapes à ranger (tracer la médiatrice de [AB] ; tracer la médiatrice de [BC] ; nommer O leur point d'intersection ; tracer le cercle de centre O qui passe par A) ×1 — 6-207",
  "M11. « Pour trouver le centre du cercle circonscrit, combien de médiatrices faut-il tracer au moins ? » choix simple : deux, la troisième passe par leur point commun (pièges : trois ; une seule ; aucune, on prend le milieu d'un côté) ×1 — 6-177"],
  note="2 questions."),
 dict(p=P3, g='Médiatrices et cercle circonscrit', r=TRI, t='Applications', m=[('ec11ca90', 1, [1]), ('0ecb0f0e', 1)], ecrire=[],
  note="2 questions : OB et OC d'après OA (ec11ca90 v2) ; construire le cercle circonscrit (0ecb0f0e)."),
 dict(p=P3, g='Médiatrices et cercle circonscrit', r=TRI, t='Problèmes', m=[], ecrire=[
  "P4. « Problème : à égale distance de trois maisons » choix simple, 2 var. (un puits pour trois maisons ; une antenne pour trois villages) : où le placer ? au point commun des médiatrices du triangle (pièges : au milieu du plus long côté ; au point commun des bissectrices ; à l'une des maisons) ; figure ×2 — 6-178"],
  note="2 questions : reconnaître le cercle circonscrit dans une situation."),
 dict(p=P3, g=None, r=TRI, t='Bilan', m=[('c199bf10', 1), ('ec11ca90', 1, [1]), ('0ecb0f0e', 1)], ecrire=[],
  note="3 de l'existant + les 3 neufs évaluables de la partie (M10, M11, P4) → 6."),
]

PREPARATION = [
 dict(titre='Les triangles au CM1 et au CM2', niveaux=['CM1', 'CM2'],
  m=[('20907b18', 1, [2]), ('6108cc4c', 1, [2]), ('5834743b', 1, [1]), ('5f2c283f', 1, [3]), ('3a888b08', 1)],
  note="5 questions : triangle isocèle, quel côté a la même longueur (20907b18 v3, CM1) ; codes de longueur d'un triangle (6108cc4c v3, CM1) ; codes d'angle d'un triangle (5834743b v2, CM2) ; nature d'un triangle d'après ses longueurs (5f2c283f v4, CM2) ; construire un triangle rectangle de côtés donnés (3a888b08, CM1-CM2)."),
]

ERREURS_A_ECRIRE = {
 'e4b77481 v1': "isocèle en A, angle à la base : 180 − 2b (l'angle au sommet) ; (180 − b) ÷ 2 ; 90 − b",
 'e4b77481 v2': "équilatéral : 180 (la somme) ; 90 ; 120",
 'e4b77481 v4': "rectangle en B, l'autre angle aigu : 180 − c (angle droit oublié) ; 90 + c ; c recopié",
 '7a3e2bc9 v1': "troisième angle : 180 − b ; 180 − c ; b + c",
 '7a3e2bc9 v2': "isocèle, angle au sommet 2r connu : 180 − 2r ; r ; 180 − r",
 '7a3e2bc9 v3': "isocèle, angle à la base b connu : 180 − b ; (180 − b) ÷ 2 ; b",
 'ec11ca90 v2 (2 cases)': "OB, OC d'après OA : le diamètre (2 × OA) ; OA ÷ 2",
}

ECARTES = {
 'f06e45e8 v2, v12': "doublent v6 (longueur en segment) et v3 (deux angles)",
 '5f2c283f v1, 273dce6f v1, 273dce6f v0 et v2, c2eb20cb': "nommer une figure : mélangent triangles et quadrilatères ; 5f2c283f v4 retenue en Préparation",
 '5c13d53e (CM2), 3a888b08 hors Préparation': "quadrilatères ; construction du triangle rectangle reprise en 6e par f06e45e8 v11",
 '6bf0a792, 0b7c4059 et les modèles de 5e': "niveau suivant (somme démontrée, hauteurs, médianes)",
}


def nb_questions(s):
    return sum(q for _, q, *_ in s['m'])


def neuf(e):
    return 0 if 'Carte' in e.split(' : ', 1)[0] or e.split('. ', 1)[1].startswith('Carte') else (2 if '×2' in e else 1)


def total_serie(s):
    if s['t'] == 'Bilan':
        neufs = [e for x in S if x['p'] == s['p'] for e in x['ecrire'] if neuf(e)]
        return nb_questions(s) + len(neufs)
    return nb_questions(s) + sum(neuf(e) for e in s['ecrire'])


if __name__ == '__main__':
    tot = 0
    for s in S:
        k = total_serie(s)
        tot += k
        print(f"{s['p'][:22]:22} {str(s['g']):36} {s['t']:12} {k:3}")
    prep = sum(q for _, q, *_ in PREPARATION[0]['m'])
    print('Préparation', prep, '— total', tot + prep, '— séries', len(S) + 1,
          '— à écrire', sum(len(s['ecrire']) for s in S))
