# Découpage et composition des séries de « Construire en miroir : médiatrice et symétrie axiale » (6e)
# m = (id8, quantité[, variations retenues, numérotées depuis 0]) ; « ecrire » = modèles à écrire ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = bilan).
# Arbre (prod, 2026-12-14) : 6-165 à 6-167 → « Géométrie › Figures planes › médiatrice et bissectrice » (4f60ebf4) ;
# 6-179, 6-180 → « Géométrie › Symétrie axiale » (4ca0318e). Nœud commun : « Géométrie » (808d6f9c), trop large :
# deux parties, chacune avec un bilan dont la notion est le nœud de sa partie.
# Les neufs évaluables (cartes exclues) entrent chacun une fois dans le bilan de leur partie.
P1, P2 = "La médiatrice d'un segment", 'La symétrie axiale'
MED, SYM = 'médiatrice et bissectrice', 'Symétrie axiale'
S = [
 # ── Partie 1 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g='Définition et construction de la médiatrice', r=MED, t='Cours', m=[('15f9d78b', 1, [1])], ecrire=[
  "C1. Carte : la médiatrice d'un segment = la droite perpendiculaire au segment qui passe par son milieu ; codage (angle droit, deux longueurs égales) ; c'est un axe de symétrie du segment ; figure — 6-165",
  "C2. Vrai ou faux, 3 var. : « la médiatrice de [AB] passe par le milieu de [AB] » (vrai) ; « toute droite perpendiculaire à [AB] est sa médiatrice » (faux) ; « la médiatrice d'un segment est un segment » (faux : une droite) ×2 — 6-165"],
  note="1 carte + 3 questions. 15f9d78b v2 (« qu'est-ce que la médiatrice ? », à choix) est un « À savoir », donc en Cours."),
 dict(p=P1, g='Définition et construction de la médiatrice', r=MED, t='Méthodes', m=[], ecrire=[
  "M1. « Pour savoir si la droite d est la médiatrice de [AB], que faut-il vérifier ? » choix simple : qu'elle est perpendiculaire à [AB] et qu'elle passe par son milieu (pièges : seulement perpendiculaire ; seulement par le milieu ; qu'elle coupe [AB]) ×1 — 6-165",
  "M2. « Construire au compas la médiatrice de [AB] » : 3 étapes à ranger (un arc de centre A, écartement plus grand que la moitié de AB ; un arc de centre B, même écartement, qui coupe le premier en deux points ; tracer la droite qui passe par ces deux points) ×1 — 6-166",
  "M3. « Construire la médiatrice de [AB] avec la règle graduée et l'équerre » : 3 étapes à ranger (mesurer AB ; placer le milieu I de [AB] ; tracer la perpendiculaire à [AB] qui passe par I) ×1 — 6-165",
  "M4. « Au compas, pourquoi les deux points où se coupent les arcs sont-ils sur la médiatrice ? » choix simple : chacun est à la même distance de A et de B (pièges : ils sont sur le segment ; ils sont au milieu de [AB] ; les arcs sont perpendiculaires à [AB]) ×1 — 6-166"],
  note="4 questions : reconnaître la médiatrice (M1, avant 15f9d78b v1), les deux manières de la construire (compas, règle et équerre), et pourquoi le compas marche (lien avec la propriété), avant c52b5ea3 et ed444b1d."),
 dict(p=P1, g='Définition et construction de la médiatrice', r=MED, t='Applications', m=[('15f9d78b', 1, [0]), ('c52b5ea3', 2, [0, 2]), ('ed444b1d', 2)], ecrire=[],
  note="5 questions : la droite tracée est-elle la médiatrice ? (15f9d78b v1 : oui ; non, pas perpendiculaire ; non, pas par le milieu) ; tracer sur quadrillage à l'équerre (c52b5ea3 v1 horizontal, v3 oblique ; v2 vertical écartée, proche de v1) ; construire au compas, à la règle graduée et l'équerre (ed444b1d, les 2 variations)."),
 dict(p=P1, g='Propriété de la médiatrice', r=MED, t='Cours', m=[('9e90342c', 1, [3])], ecrire=[
  "C3. Carte : la propriété de la médiatrice : si un point est sur la médiatrice de [AB], il est à la même distance de A et de B ; si un point est à la même distance de A et de B, il est sur la médiatrice de [AB] ; figure (M sur la médiatrice, MA = MB codé) — 6-166",
  "C4. Vrai ou faux, 3 var. : « si MA = MB, alors M est le milieu de [AB] » (faux) ; « tout point de la médiatrice de [AB] est à la même distance de A et de B » (vrai) ; « un point plus près de A que de B peut être sur la médiatrice de [AB] » (faux) ×2 — 6-166"],
  note="1 carte + 3 questions. 9e90342c v4 (« comment finit cette propriété ? », dans les deux sens) est un « À savoir », donc en Cours."),
 dict(p=P1, g='Propriété de la médiatrice', r=MED, t='Méthodes', m=[], ecrire=[
  "M5. « Pour savoir si le point M est sur la médiatrice de [AB] sans la tracer, que faire ? » choix simple : comparer MA et MB (pièges : vérifier que (AM) est perpendiculaire à (AB) ; regarder si M est au-dessus du milieu ; mesurer AB) ×1 — 6-166",
  "M6. « M est sur la médiatrice de [AB] et on connaît MA. Comment trouver MB ? » choix simple : MB = MA (pièges : le mesurer sur la figure ; MB = AB − MA ; MB = MA ÷ 2) ×1 — 6-166"],
  note="2 questions : la propriété dans les deux sens, choisie avant d'être utilisée."),
 dict(p=P1, g='Propriété de la médiatrice', r=MED, t='Applications', m=[('9e90342c', 6, [0, 1, 2, 4, 5, 6]), ('eadf2049', 3)], ecrire=[],
  note="9 questions : MB d'après MA (v1), M est-il sur la médiatrice d'après MA et MB (v2), quels points sont sur la médiatrice (tableau, v3), C sur la médiatrice d'après des mesures (v5), C à la même distance ? (v6), régions plus près de A ou de B (v7) ; périmètres de MAB, MA d'après le périmètre, périmètre de AMBN (eadf2049, 3 variations)."),
 dict(p=P1, g='Problèmes avec la médiatrice', r=MED, t='Problèmes', m=[('1b2ed3a5', 3)], ecrire=[
  "P1. « Le trésor est à la même distance des arbres A et B, et à 4 cm du puits P. Où le chercher ? » choix simple, figure : aux points communs à la médiatrice de [AB] et au cercle de centre P de rayon 4 cm (pièges : au milieu de [AB] ; sur le cercle de centre A de rayon 4 cm ; en un seul point, sur la droite (AB)), données tirées ×1 — 6-167"],
  note="4 questions : centre d'un cercle et corde (v1, v2), le puits au bord de la route (v3) ; P1 croise la médiatrice et le cercle (ch. 3), ce que les 3 variations ne font pas."),
 dict(p=P1, g=None, r=MED, t='Bilan', m=[('15f9d78b', 1, [0]), ('c52b5ea3', 1, [2]), ('ed444b1d', 1, [0]), ('9e90342c', 3, [1, 2, 6]), ('eadf2049', 1, [0]), ('1b2ed3a5', 2, [1, 2])], ecrire=[],
  note="9 de l'existant + les 9 neufs évaluables de la partie (C2, M1, M2, M3, M4, C4, M5, M6, P1) → 18."),
 # ── Partie 2 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g="Symétrique d'un point", r=SYM, t='Cours', m=[('9e83ea34', 1, [0])], ecrire=[
  "C5. Carte : le symétrique d'un point A par rapport à une droite d = le point A' tel que d est la médiatrice de [AA'] ; si A est sur d, son symétrique est A lui-même ; figure codée — 6-179",
  "C6. Vrai ou faux, 3 var. : « si A est sur d, son symétrique par rapport à d est A » (vrai) ; « A et son symétrique sont à la même distance de d » (vrai) ; « la droite (AA') est parallèle à d » (faux : perpendiculaire) ×2 — 6-179"],
  note="1 carte + 3 questions. 9e83ea34 v1 (« que veut dire… ? », à choix) est un « À savoir », donc en Cours."),
 dict(p=P2, g="Symétrique d'un point", r=SYM, t='Méthodes', m=[], ecrire=[
  "M7. « Construire le symétrique A' de A par rapport à d, à l'équerre et à la règle graduée » : 3 étapes à ranger (tracer la perpendiculaire à d qui passe par A, elle coupe d en H ; mesurer AH ; placer A' sur cette perpendiculaire, de l'autre côté de d, avec HA' = AH) ×1 — 6-179",
  "M8. « Sur quadrillage, A est à 3 carreaux de l'axe d. Où placer A' ? » choix simple, 2 var. (axe vertical ; axe sur une diagonale des carreaux) : à 3 carreaux de l'autre côté, en suivant la perpendiculaire à d (pièges : 6 carreaux ; 3 carreaux mais sur une autre ligne ; 3 carreaux vers le haut), nombre tiré ×1 — 6-179"],
  note="2 questions : la construction au papier uni et le comptage sur quadrillage (l'erreur la plus courante : l'axe oblique), avant 62f506d2."),
 dict(p=P2, g="Symétrique d'un point", r=SYM, t='Applications', m=[('9e83ea34', 1, [1]), ('62f506d2', 6)], ecrire=[],
  note="7 questions : A' est-il le symétrique de A ? (v2) ; placer des symétriques sur quadrillage (axe vertical, oblique), au compas, à l'équerre, à l'équerre et au compas, compléter une figure pour que d soit un axe de symétrie (62f506d2, les 6 variations)."),
 dict(p=P2, g="Construire le symétrique d'une figure", r=SYM, t='Méthodes', m=[], ecrire=[
  "M9. « Pour construire le symétrique d'un triangle ABC par rapport à d, que faire ? » choix simple : construire les symétriques A', B', C' des sommets, puis tracer le triangle A'B'C' (pièges : recopier le triangle de l'autre côté de d, sans le retourner ; construire le symétrique d'un seul sommet et reporter les longueurs ; le retourner à l'œil) ×1 — 6-180",
  "M10. « Pour construire le symétrique d'un cercle de centre O par rapport à d, que faire ? » choix simple : construire le symétrique O' du centre, puis le cercle de centre O' de même rayon (pièges : les symétriques de trois points pris au hasard ; un cercle de centre O' de rayon double ; le même cercle) ×1 — 6-180"],
  note="2 questions : se ramener aux symétriques de points, et utiliser les propriétés pour un cercle."),
 dict(p=P2, g="Construire le symétrique d'une figure", r=SYM, t='Applications', m=[('59694d66', 5), ('5110b71f', 2), ('44b44f53', 3, [0, 2, 3])], ecrire=[],
  note="10 questions : construire le symétrique d'une figure sur quadrillage, d'un triangle à l'équerre et au compas, au compas seul, avec les perpendiculaires tracées, d'une figure que l'axe coupe (59694d66, les 5) ; reconnaître deux figures symétriques (5110b71f, les 2) ; pavage (44b44f53 v1, v3, v4 ; v2, proche de v1, écartée). Un peu plus de 10 : les 5 constructions vont du quadrillage au papier uni, comme le BO le demande."),
 dict(p=P2, g='Propriétés de la symétrie axiale', r=SYM, t='Cours', m=[('e9b966de', 1, [3])], ecrire=[
  "C7. Carte : ce que conserve la symétrie axiale : les longueurs, les angles, l'alignement, les périmètres et les aires ; le symétrique d'une droite est une droite, d'un segment un segment de même longueur, d'un cercle un cercle de même rayon ; la figure est retournée ; figure — 6-180",
  "C8. Vrai ou faux, 3 var. : « le symétrique d'un segment de 5 cm mesure 5 cm » (vrai, longueur tirée) ; « la symétrie axiale change la mesure des angles » (faux) ; « le symétrique d'un cercle de rayon 3 cm est un cercle de rayon 3 cm » (vrai, rayon tiré) ×2 — 6-180"],
  note="1 carte + 3 questions. e9b966de v4 (alignement conservé ?, à choix) est un « À savoir », donc en Cours."),
 dict(p=P2, g='Propriétés de la symétrie axiale', r=SYM, t='Méthodes', m=[], ecrire=[
  "M11. « [A'B'] est le symétrique de [AB] par rapport à d ; on connaît AB (ou $\\widehat{A'B'C'}$ d'après $\\widehat{ABC}$). Comment trouver A'B' ? » choix simple, 2 var. (longueur ; angle) : c'est la même mesure, la symétrie la conserve (pièges : la mesurer sur la figure ; le double ; on ne peut pas sans connaître d) ×1 — 6-180"],
  note="1 question, avant e9b966de où l'élève fait le calcul."),
 dict(p=P2, g='Propriétés de la symétrie axiale', r=SYM, t='Applications', m=[('e9b966de', 3, [0, 1, 2]), ('e781301f', 3)], ecrire=[],
  note="6 questions : longueur, côté d'un triangle, angle d'après le symétrique (e9b966de v1 à v3) ; relier segments, droites, demi-droites, angles et triangle à leurs symétriques (e781301f, les 3)."),
 dict(p=P2, g=None, r=SYM, t='Bilan', m=[('9e83ea34', 1, [1]), ('62f506d2', 2, [0, 4]), ('59694d66', 1, [1]), ('5110b71f', 1, [1]), ('44b44f53', 1, [0]), ('e9b966de', 2, [0, 2]), ('e781301f', 1, [0])], ecrire=[],
  note="9 de l'existant + les 7 neufs évaluables de la partie (C6, M7, M8, M9, M10, C8, M11) → 16."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["CM1", "CM2"]).
PREPARATION = [
 dict(titre='La symétrie axiale au CM1 et au CM2', m=[('54c0f87f', 1, [0]), ('66b4d4ed', 1, [0]), ('f521ccf8', 2, [2, 3]), ('74e6d19d', 1, [0]), ('0cb5aa4f', 1, [0])],
  note="6 questions de CM1-CM2 : deux droites perpendiculaires ? (54c0f87f v1) ; tracer la perpendiculaire par un point (66b4d4ed v1) ; la droite rouge est-elle un axe de symétrie d'une figure usuelle ? (f521ccf8 v3), axes d'une lettre (v4) ; compléter une figure symétrique sur quadrillage (74e6d19d v1) ; symétrique d'un point, axe sur une diagonale (0cb5aa4f v1)."),
]

# Modèles publiés retenus sans erreur prévue sur une case (question:specs, variations depuis 1) : à compléter.
ERREURS_A_ECRIRE = {
 'eadf2049 v1': "périmètre de MAB = 2a + c : a + c (oublie MB = MA) ; 2a (oublie AB) ; a + 2c",
 'eadf2049 v2': "MA d'après le périmètre = (P − c) ÷ 2 : P − c (oublie ÷ 2) ; P ÷ 3 (triangle équilatéral) ; (P + c) ÷ 2",
 'eadf2049 v3': "périmètre de AMBN = 2a + 2n : a + n (oublie MB et NA) ; 2a + n ; a + 2n",
 '9e90342c v1': "MB = MA, recopiée : aucune erreur d'élève réelle à prévoir (MA ÷ 2 serait inventée) ; avertissement gardé",
}

ECARTES = {
 'b307a9f9, 79e8e279, 49b8dc0b': "axes de symétrie et compléter une figure (CE2) : la Préparation prend les modèles de CM",
 'f521ccf8 v0': "nombre d'axes d'une figure usuelle (CM1) : sans erreur prévue, et v2 dit la même chose",
 '452b9a91': "symétrique d'une figure (CM1) : doublé par 0cb5aa4f (CM2), axe oblique",
 '13908afe': "médiatrices concourantes (2de) : ch. 12 (triangles, cercle circonscrit) en 6e",
}


if __name__ == '__main__':
    def n(s):
        return sum(q for _, q, *_ in s['m']) + sum(
            2 if '×2' in e else (0 if e.split('. ', 1)[1].startswith('Carte') else 1) for e in s['ecrire'])
    tot = 0
    for s in S:
        k = n(s)
        if s['t'] == 'Bilan':
            neufs = [e for x in S if x['p'] == s['p'] for e in x['ecrire'] if not e.split('. ', 1)[1].startswith('Carte')]
            k = sum(q for _, q, *_ in s['m']) + len(neufs)
        tot += k
        print(f"{s['p'][:12]:12} {str(s['g']):40} {s['t']:12} {k:3}")
    prep = sum(q for _, q, *_ in PREPARATION[0]['m'])
    print('Préparation', prep, '— total', tot + prep, '— séries', len(S) + 1,
          '— à écrire', sum(len(s['ecrire']) for s in S))
