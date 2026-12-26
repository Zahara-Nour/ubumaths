# Découpage et composition des séries de « Faire le tour et couvrir : périmètres et aires » (6e)
# m = (id8, quantité[, variations retenues, numérotées depuis 0]) ; « ecrire » = modèles à écrire ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = bilan).
# Arbre (prod, 2026-12-14) : 6-144, 6-199 → « Grandeurs et mesures › Périmètres › carré / rectangle » ;
# 6-145 à 6-147 → « Périmètres › disque » (29609fdb) ; 6-148 → « Périmètres » (390f3077) ; 6-149 → « Longueurs »
# (d73c0be5) ; 6-150 → « Aires › unités et conversions » (918e4a82) ; 6-151, 6-152 → « Aires › carré » ;
# 6-200, 6-201 → « Aires › rectangle ». Nœud commun : « Grandeurs et mesures » (101154f4), trop large : deux
# parties, Périmètres (390f3077) et Aires (8f71054a), chacune avec un bilan dont la notion est le nœud de sa partie.
# Les neufs évaluables (cartes exclues) entrent chacun une fois dans le bilan de leur partie.
P1, P2 = 'Périmètres', 'Aires'
PER, DIS, AIR, CONV = 'Périmètres', 'disque', 'Aires', 'unités et conversions'
S = [
 # ── Partie 1 : Périmètres ───────────────────────────────────────────────────────────────
 dict(p=P1, g='Périmètre du carré et du rectangle', r=PER, t='Cours', m=[('c26b4d4c', 2, [0, 1]), ('0d55c1de', 2, [0, 1])], ecrire=[
  "C1. Carte : le périmètre d'une figure = la longueur de son contour ; carré P = 4 × c ; rectangle P = 2 × (L + l) ; les longueurs dans la même unité ; figure — 6-199",
  "C2. Vrai ou faux, 3 var. : « le périmètre d'un rectangle de L cm sur l cm est L + l cm » (faux : 2 × (L + l)) ; « le périmètre d'un carré de côté c est 4 × c » (vrai, c tiré) ; « un périmètre peut s'écrire en cm² » (faux : c'est une longueur) ×2 — 6-199"],
  note="1 carte + 6 questions. Les formules à écrire et les phrases à compléter (c26b4d4c v1, v2 ; 0d55c1de v1, v2) sont des « À savoir » : en Cours."),
 dict(p=P1, g='Périmètre du carré et du rectangle', r=PER, t='Méthodes', m=[], ecrire=[
  "M1. « Un rectangle mesure 2 m sur 45 cm. Que faire avant de calculer son périmètre ? » choix simple : écrire les deux longueurs dans la même unité (pièges : ajouter 2 et 45 ; multiplier 2 par 45 ; garder la plus grande unité sans convertir), unités tirées ×1 — 6-199",
  "M2. « On connaît le périmètre d'un carré. Comment trouver son côté ? » choix simple : diviser le périmètre par 4 (pièges : diviser par 2 ; multiplier par 4 ; retirer 4) ×1 — 6-144",
  "M3. « On connaît le périmètre P et la longueur L d'un rectangle. Comment trouver sa largeur ? » choix simple : P ÷ 2, puis retirer L (pièges : P − L ; P ÷ 4 ; P ÷ 2 seulement) ×1 — 6-199"],
  note="3 questions : la même unité d'abord, et remonter du périmètre au côté (carré, rectangle), avant 00e255ee et d6633d24."),
 dict(p=P1, g='Périmètre du carré et du rectangle', r=PER, t='Applications', m=[('060086c8', 2, [1, 7, 8]), ('66f9abbf', 2, [1, 7, 8]), ('c26b4d4c', 1, [2]), ('0d55c1de', 1, [2]), ('00e255ee', 1, [1, 3]), ('d6633d24', 1, [2])], ecrire=[],
  note="8 questions : périmètre d'un carré, d'un rectangle (côtés en cm, figure codée, décimaux : v2, v8, v9 de chacun ; les autres variations ne changent que l'unité, de mm à km) ; substituer une valeur dans P = 4 × c et P = 2 × (L + l), comme le BO le demande ; côté d'un carré d'après son périmètre (00e255ee, cm ou m) ; autre côté d'un rectangle d'après son périmètre (d6633d24 v3, CM1)."),
 dict(p=P1, g='Périmètre du disque', r=DIS, t='Cours', m=[('ccb4f5e5', 3), ('4343af4c', 2, [1, 3])], ecrire=[
  "C3. Carte : le périmètre d'un disque : P = π × D = 2 × π × R ; il est proportionnel au diamètre, le coefficient est π ≈ 3,14 ; valeur exacte (12π cm) ou valeur approchée (≈ 37,7 cm) ; « périmètre du cercle » se dit aussi ; figure — 6-146"],
  note="1 carte + 5 questions : choisir et écrire la formule avec D ou avec R (ccb4f5e5, 3 des 4 variations) ; diamètre multiplié par k (4343af4c v2) ; ce qu'est π (v4)."),
 dict(p=P1, g='Périmètre du disque', r=DIS, t='Méthodes', m=[], ecrire=[
  "M4. « On connaît le rayon R d'un disque. Comment calculer son périmètre ? » choix simple : 2 × π × R, ou doubler R pour avoir le diamètre puis π × D (pièges : π × R ; π × R × R ; 2 × R) ×1 — 6-147",
  "M5. « Valeur exacte ou valeur approchée ? » choix simple, 2 var. (« donne la valeur exacte » → garder π : 2 × D … écrire n π ; « avec π ≈ 3,14 » → multiplier par 3,14) ; pièges : remplacer π par 3 ; arrondir avant de multiplier ; écrire 3,14 dans une valeur exacte ×1 — 6-147",
  "M6. « Un disque a un périmètre de p cm. Le diamètre d'un autre disque est k fois plus grand. Comment trouver son périmètre sans π ? » choix simple : multiplier p par k (proportionnalité) (pièges : ajouter k ; multiplier par k × k ; impossible sans le diamètre), p et k tirés ×1 — 6-145"],
  note="3 questions : partir du rayon, choisir la valeur demandée, se servir de la proportionnalité (ch. 7)."),
 dict(p=P1, g='Périmètre du disque', r=DIS, t='Applications', m=[('cfb4c692', 4, [0, 1, 2, 3]), ('4343af4c', 2, [0, 2])], ecrire=[],
  note="6 questions : périmètre avec π ≈ 3,14 d'après le diamètre, le rayon, une figure, valeur exacte (cfb4c692 v1 à v4) ; périmètre d'un disque k fois plus grand, quotient périmètre ÷ diamètre ≈ π (4343af4c v1, v3)."),
 dict(p=P1, g='Périmètres de figures composées', r=PER, t='Méthodes', m=[], ecrire=[
  "M7. « Quelles longueurs ajouter pour le périmètre de cette figure ? » choix simple, figure (rectangle et demi-disque accolés) : seulement les morceaux du contour, pas le segment intérieur (pièges : tous les segments tracés ; les périmètres des deux figures ajoutés ; le contour et le segment intérieur) ×1 — 6-148",
  "M8. « Comment calculer le périmètre d'un demi-disque de diamètre D ? » choix simple : la moitié de π × D, plus le diamètre D (pièges : la moitié de π × D seulement ; π × D + D ; π × D ÷ 2 + R) ×1 — 6-148"],
  note="2 questions : ne compter que le contour, et ne pas oublier le diamètre d'un demi-disque (l'erreur la plus courante de 8ac28cf5)."),
 dict(p=P1, g='Périmètres de figures composées', r=PER, t='Applications', m=[('60f165a8', 4), ('8ac28cf5', 3), ('cfb4c692', 1, [4]), ('84648b3b', 2)], ecrire=[],
  note="10 questions : figure en L, rectangle et demi-disque, piste, triangle et demi-disque… (60f165a8, 4 des 6 variations) ; quart, demi, trois quarts de disque (8ac28cf5, les 3) ; demi-disque avec R et D (cfb4c692 v5, aussi dans « Périmètre du disque », variation différente) ; comparer des périmètres sans mesurer (84648b3b, 2 des 3)."),
 dict(p=P1, g='Problèmes de longueurs', r=PER, t='Problèmes', m=[('d6633d24', 2, [0, 1])], ecrire=[
  "P1. « Clôture avec un portail » : terrain rectangulaire L m sur l m, portail de p m ; longueur de grillage = 2 × (L + l) − p ; saisie, 3 erreurs prévues (portail pas retiré ; L + l − p ; portail retiré deux fois) — 6-149",
  "P2. « La roue de vélo » : diamètre D cm, n tours ; distance parcourue = n × π × D avec π ≈ 3,14, en m ; saisie, 3 erreurs prévues (oubli de n ; π × R ; pas de conversion en m) — 6-149",
  "P3. « Le ruban d'une boîte ronde » : couvercle de diamètre D cm, ruban tout autour plus n cm pour le nœud ; saisie, 3 erreurs prévues (nœud oublié ; 2 × π × D ; π × D ÷ 2) — 6-149",
  "P4. « Bordure d'un cadre » : cadre carré de côté en cm et mm (ex. 24,5 cm) ou rectangle d'une longueur en m et d'une autre en cm, bordure en cm ; saisie, 3 erreurs prévues (unités mélangées ; L + l ; 4 × la longueur) — 6-149"],
  note="6 questions : quatre situations de 6e (portail, roue, ruban, unités mélangées) ; côté manquant d'un triangle et d'un quadrilatère d'après le périmètre (d6633d24 v1, v2, CM1). Rangement : « Périmètres » plutôt que « Longueurs » (où est le point 6-149) : ce sont des problèmes de périmètre, et le bilan de la partie reste sous « Périmètres »."),
 dict(p=P1, g=None, r=PER, t='Bilan', m=[('060086c8', 1, [7]), ('66f9abbf', 1, [8]), ('00e255ee', 1, [1]), ('ccb4f5e5', 1, [2, 3]), ('cfb4c692', 2, [1, 3]), ('4343af4c', 1, [0]), ('60f165a8', 1, [3, 4, 5]), ('8ac28cf5', 1, [1]), ('84648b3b', 1, [0]), ('d6633d24', 1, [2])], ecrire=[],
  note="11 de l'existant + les 13 neufs évaluables de la partie (C2, M1 à M8, P1 à P4) → 24."),
 # ── Partie 2 : Aires ────────────────────────────────────────────────────────────────────
 dict(p=P2, g='Mesurer une aire', r=AIR, t='Cours', m=[('57720668', 1, [0])], ecrire=[
  "C4. Carte : l'aire d'une surface = la place qu'elle occupe ; comparer sans mesurer : superposer, découper et recoller ; 1 cm² = aire d'un carré de 1 cm de côté (de même dm², m²) ; sur un quadrillage de carreaux de 1 cm, compter les carreaux ; aire et périmètre ne varient pas ensemble ; figure — 6-150",
  "C5. Vrai ou faux, 3 var. : « deux figures de même aire ont le même périmètre » (faux) ; « en découpant une figure et en recollant les morceaux autrement, on garde son aire » (vrai) ; « 1 m² est l'aire d'un carré de 1 m de côté » (vrai, unité tirée) ×2 — 6-150"],
  note="1 carte + 3 questions. 57720668 v1 (« 1 cm² est l'aire d'un carré de côté ? ») est un « À savoir » : en Cours."),
 dict(p=P2, g='Mesurer une aire', r=AIR, t='Applications', m=[('9c9c7081', 3), ('36b7d2e8', 3)], ecrire=[],
  note="6 questions : comparer des aires sans mesurer (9c9c7081, les 3) ; aire en cm² sur un quadrillage, rectangle, carré, demi-carreaux (36b7d2e8, les 3). Pas de Méthodes : pas de démarche à choisir ici."),
 dict(p=P2, g="Conversions d'aire", r=CONV, t='Cours', m=[('57720668', 2, [1, 3])], ecrire=[
  "C6. Carte : convertir des aires : 1 m² = 10 dm² × 10 = 100 dm² ; 1 dm² = 100 cm² ; 1 cm² = 1/100 dm² = 0,01 dm² ; 1 dm² = 0,01 m² ; d'une unité à la suivante, × 100 ou ÷ 100 ; tableau à deux colonnes par unité — 6-150",
  "C7. Vrai ou faux, 3 var. : « 1 m² = 10 dm² » (faux : 100) ; « 1 dm² = 0,01 m² » (vrai) ; « 1 m² = 10 000 cm² » (vrai) ×2 — 6-150"],
  note="1 carte + 4 questions. 57720668 v2 (1 m² = 10 dm × 10 dm = 100 dm²) et v4 (1 cm² est un centième de 1 dm²) sont des « À savoir » du BO : en Cours."),
 dict(p=P2, g="Conversions d'aire", r=CONV, t='Méthodes', m=[], ecrire=[
  "M9. « Pour convertir des cm² en dm², faut-il multiplier ou diviser, et par combien ? » choix simple, 2 var. (vers une unité plus petite ; plus grande) : × 100 ou ÷ 100 (pièges : × 10 ou ÷ 10 ; le sens inverse ; × 1 000) ×1 — 6-150",
  "M10. « Comment convertir des m² en cm² ? » choix simple : multiplier par 100 deux fois, donc par 10 000 (pièges : × 100 ; × 1 000 ; ÷ 10 000) ×1 — 6-150"],
  note="2 questions : le sens et le facteur 100 (l'erreur courante : × 10 comme pour les longueurs), puis deux unités d'écart."),
 dict(p=P2, g="Conversions d'aire", r=CONV, t='Applications', m=[('82748db8', 4, [4, 5, 6, 7]), ('57720668', 1, [2])], ecrire=[
  "A1. « Convertir en sautant une unité » : m² ↔ cm², 2 var. (vers cm² ; vers m², décimal) ; saisie, 3 erreurs prévues (× 100 seulement ; × 1 000 ; virgule déplacée dans le mauvais sens) ×2 — 6-150"],
  note="7 questions : unités voisines, entiers et décimaux, dans les deux sens (82748db8 v5 à v8 ; v1 à v4 font la même chose sans erreur prévue) ; 1 cm² en dm² (57720668 v3) ; deux unités d'écart (A1, à écrire : aucun modèle de 6e ne le fait)."),
 dict(p=P2, g='Aire du carré et du rectangle', r=AIR, t='Cours', m=[('533bb8d0', 2, [0, 1]), ('6aef6255', 2, [0, 1])], ecrire=[
  "C8. Carte : aire du carré A = c × c ; aire du rectangle A = L × l ; les deux longueurs dans la même unité ; cm × cm donne des cm² ; figure — 6-200",
  "C9. Vrai ou faux, 3 var. : « l'aire d'un carré de c cm de côté est 4 × c cm² » (faux : c × c, c tiré) ; « l'aire d'un rectangle s'écrit en cm » (faux : en cm²) ; « si on double la longueur d'un rectangle sans changer sa largeur, son aire double » (vrai) ×2 — 6-200"],
  note="1 carte + 6 questions. Les formules à écrire et les phrases à compléter (533bb8d0 v1, v2 ; 6aef6255 v1, v2) sont des « À savoir » : en Cours."),
 dict(p=P2, g='Aire du carré et du rectangle', r=AIR, t='Méthodes', m=[], ecrire=[
  "M11. « Aire ou périmètre ? » choix simple, 3 var. (moquette d'une chambre → aire ; plinthes autour d'une pièce → périmètre ; peinture d'un mur → aire) ×2 — 6-201",
  "M12. « Un rectangle mesure 3 m sur 80 cm. Que faire avant de calculer son aire ? » choix simple : écrire les deux longueurs dans la même unité (pièges : 3 × 80 ; convertir le résultat en m² ; ajouter les longueurs) ×1 — 6-201",
  "M13. « On connaît l'aire A et la longueur L d'un rectangle. Comment trouver sa largeur ? » choix simple : A ÷ L (pièges : A − L ; A ÷ 2 ; A × L) ; variante carré : le nombre qui, multiplié par lui-même, donne A (pièges : A ÷ 4 ; A ÷ 2) ×1 — 6-200"],
  note="4 questions : aire ou périmètre (l'erreur la plus courante), la même unité, remonter de l'aire à un côté, avant 9f33998e et 059e3fc9."),
 dict(p=P2, g='Aire du carré et du rectangle', r=AIR, t='Applications', m=[('01e205ed', 1, [7, 8]), ('fdd849f5', 3, [7, 8, 11]), ('533bb8d0', 1, [2]), ('6aef6255', 1, [2]), ('7a8294a4', 2, [0, 1]), ('9f33998e', 1, [1]), ('059e3fc9', 1, [1])], ecrire=[],
  note="10 questions : aire d'un carré (figure ou côté décimal, 01e205ed v8, v9), d'un rectangle (figure, côté décimal, terrain en m et cm : fdd849f5 v8, v9, v12) ; substituer dans A = c × c et A = L × l ; périmètre et aire du même rectangle ou carré (7a8294a4 v1, v2) ; côté d'un carré d'après son aire, largeur d'un rectangle d'après son aire (en cm², v2 de chacun)."),
 dict(p=P2, g="Problèmes d'aires", r=AIR, t='Problèmes', m=[('3e3c05d6', 2), ('7a8294a4', 1, [2]), ('fdd849f5', 1, [9, 10])], ecrire=[
  "P5. « Carreler une pièce » : pièce rectangulaire L m sur l m, dalles carrées de 50 cm de côté (4 par m²) ; nombre de dalles ; saisie, 3 erreurs prévues (aire seule ; périmètre ; 2 dalles par m²) — 6-201",
  "P6. « Peindre un mur » : mur L m sur h m, une porte de a m sur b m ; un pot couvre 10 m² ; aire à peindre puis nombre de pots entiers ; 2 cases, erreurs prévues (porte pas retirée ; arrondi au-dessous ; périmètre) — 6-201",
  "P7. « Le prix d'un terrain » : terrain rectangulaire, prix au m² ; prix total ; saisie, 3 erreurs prévues (périmètre × prix ; L + l ; oubli d'une conversion) — 6-201"],
  note="7 questions : rectangles accolés (3e3c05d6, 2 des 3) ; même périmètre, aires différentes (7a8294a4 v3) ; reconnaître un rectangle codé puis calculer son aire (fdd849f5 v10, v11) ; carrelage, peinture, prix d'un terrain (à écrire)."),
 dict(p=P2, g=None, r=AIR, t='Bilan', m=[('9c9c7081', 1, [2]), ('36b7d2e8', 1, [2]), ('82748db8', 2, [4, 5, 6, 7]), ('01e205ed', 1, [8]), ('fdd849f5', 1, [8, 11]), ('7a8294a4', 1, [0, 1]), ('9f33998e', 1, [1]), ('3e3c05d6', 1, [0])], ecrire=[],
  note="9 de l'existant + les 12 neufs évaluables de la partie (C5, C7, C9, M9 à M13, A1, P5 à P7) → 21."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["CM1", "CM2"]).
PREPARATION = [
 dict(titre='Périmètres et aires au CM1 et au CM2', m=[('a43667e9', 1, [0]), ('3a6017c8', 1, [1, 3]), ('da2e705f', 2, [0, 3, 4]), ('31d64c00', 1, [0, 1]), ('087df1a4', 1)],
  note="6 questions de CM1-CM2 : qu'est-ce que le périmètre ? (a43667e9 v1) ; périmètre d'un polygone (3a6017c8 v2, v4) ; conversions de longueurs (da2e705f v1, v4, v5 : l'automatisme de 6e « convertir en mètre » n'a ni point ni modèle de 6e) ; aire en carreaux (31d64c00 v1, v2) ; choisir l'unité d'aire (087df1a4)."),
]

# Modèles publiés retenus sans erreur prévue sur une case (question:specs, variations depuis 1) : à compléter.
ERREURS_A_ECRIRE = {
 '060086c8 v2': "périmètre d'un carré de côté a cm = 4a : 2a ; a × a ; a + 4",
 '66f9abbf v2': "périmètre d'un rectangle = 2(c + d) : c + d ; c × d ; 2c + d",
 '00e255ee v2, v4': "côté d'un carré de périmètre P = P ÷ 4 : P ÷ 2 ; P × 4 ; P − 4",
 'd6633d24 v1, v2, v3': "côté manquant : somme des côtés connus seule ; P + somme ; (v3) P − a sans ÷ 2 ; P ÷ 2",
 'cfb4c692 v1, v2': "π × D : π × R ; 2 × π × D (v1) ; D × 3",
 '4343af4c v1, v3': "v1 périmètre proportionnel : ajouter l'écart des diamètres ; v3 quotient ≈ 3,14 : D ÷ P ; P − D",
 '60f165a8 v1, v2, v3': "figure en L : segment intérieur compté ; côtés manquants oubliés ; aire au lieu du périmètre ; (v2, v3) diamètre compté en trop, π × D entier au lieu de la moitié",
 '9f33998e v2': "côté d'un carré d'aire A : A ÷ 4 ; A ÷ 2 ; A",
 '059e3fc9 v2': "largeur = A ÷ L : A − L ; A ÷ 2 ; A × L",
 '3a6017c8 v2, v4': "périmètre d'un polygone : un côté oublié ; côtés comptés deux fois ; (v4) carreaux comptés au lieu des côtés",
 'da2e705f v1, v4, v5': "conversions de longueurs : décalage d'un rang de trop ou de moins ; × au lieu de ÷ ; (v4, v5) a km b m → a + b ; a × 100 + b",
 '31d64c00 v1, v2': "aire en carreaux : périmètre compté ; demi-carreaux comptés entiers ; carreaux d'une ligne oubliée",
}

ECARTES = {
 '060086c8, 66f9abbf, 01e205ed, fdd849f5, 00e255ee, 9f33998e, 059e3fc9 v1 à v7 (sauf retenues)': "le même énoncé dans 7 unités, de mm à km, sans erreur prévue : une seule (cm) retenue",
 '82748db8 v1 à v4': "les mêmes conversions que v5 à v8, sans erreur prévue",
 '396c543f': "problèmes de périmètre de CM1 (grillage, champ, ruban carré) : doublés par P1 et P4, plus proches du BO de 6e",
 '302c7dcd, 6243c462, d2e2f75d, 614048c9': "aires et conversions de CM2 / CM1 : doublées par les modèles de 6e du chapitre",
 'f5651c7d': "produit de décimaux par l'aire (6-117) : rangé au ch. 2",
 '3a7a5711': "brouillon de 2026-09 (« Trouver la largeur d'un rectangle »), doublon de 059e3fc9",
 "aire du disque, aires de figures composées": "au programme de 5e (8db109a5, 28d7ad74, dc220b3b, e206964d), pas de 6e",
}


if __name__ == '__main__':
    def neuf(e):
        return 0 if e.split('. ', 1)[1].startswith('Carte') else (2 if '×2' in e else 1)
    tot = 0
    for s in S:
        k = sum(q for _, q, *_ in s['m']) + sum(neuf(e) for e in s['ecrire'])
        if s['t'] == 'Bilan':
            neufs = [e for x in S if x['p'] == s['p'] for e in x['ecrire'] if neuf(e)]
            k = sum(q for _, q, *_ in s['m']) + len(neufs)
        tot += k
        print(f"{s['p'][:12]:12} {str(s['g']):40} {s['t']:12} {k:3}")
    prep = sum(q for _, q, *_ in PREPARATION[0]['m'])
    print('Préparation', prep, '— total', tot + prep, '— séries', len(S) + 1,
          '— à écrire', sum(len(s['ecrire']) for s in S))
