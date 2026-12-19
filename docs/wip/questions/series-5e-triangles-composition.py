# Découpage et composition des séries de « Prouver avec les angles : les triangles » (5e)
# m = (id8, quantité[, variations retenues]) ; « ecrire » = modèles à écrire (id provisoire, quantité, texte) ;
# « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Lancer : python3 docs/wip/questions/series-5e-triangles-composition.py [--html <sortie>] → totaux (et intro HTML).
import html
import sys

P1, P2, P3 = 'Les angles d’un triangle', 'Hauteurs, médianes et cercle circonscrit', 'L’aire d’un triangle'
G1, G2, G3, G4 = ('Somme des angles d’un triangle', 'Démontrer la somme des angles', 'Construire un triangle',
                  'Tracer un triangle avec un programme')
G5, G6, G7 = 'Hauteurs d’un triangle', 'Médianes d’un triangle', 'Triangles particuliers'
G8, G9 = 'Aire d’un triangle', 'Une médiane partage l’aire en deux'
S = [
 # ── Partie 1 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g=G1, r='triangles', t='Cours', m=[('5e39bc16', 0), ('d8e6cefc', 0), ('ab48749e', 1, [1])], ecrire=[
  ('C1', 3, "Vrai ou faux, 4 var. : « un triangle peut avoir deux angles droits » (faux) ; « dans un triangle rectangle, les deux angles aigus ont pour somme 90° » (vrai) ; « un triangle isocèle peut avoir deux angles de 100° » (faux) ; « si deux triangles ont deux angles égaux deux à deux, leurs troisièmes angles sont égaux » (vrai) — 5-058")],
  note="2 cartes de 6e (somme des angles, triangles particuliers) + 4 questions : « deux angles obtus » (ab48749e v1, 6e), puis C1, qui va plus loin qu'en 6e (angles aigus du triangle rectangle, troisième angle déterminé)."),
 dict(p=P1, g=G1, r='triangles', t='Méthodes', m=[('62736560', 1), ('3bdd5e93', 2), ('eb816ebf', 1)], ecrire=[
  ('M1', 2, "« Pour trouver l'angle marqué, quelle propriété utiliser ? » choix simple, figure (triangle et parallèles, ou triangle et angle plat), 2 var. : la somme des angles du triangle ; des angles alternes-internes (pièges : angles opposés par le sommet ; angles supplémentaires ; mesurer) — 5-058")],
  note="6 questions sans calcul : le troisième angle, l'isocèle, le rectangle (6e), puis M1, propre à la 5e : choisir entre la somme des angles et les angles alternes-internes du chapitre 3."),
 dict(p=P1, g=G1, r='triangles', t='Applications', m=[('6bf0a792', 5), ('7a3e2bc9', 2, [3, 4])], ecrire=[],
  note="7 questions : le troisième angle (quelconque, isocèle dans les deux sens, rectangle, équilatéral : 6bf0a792, toutes les variations), le triangle obtus sur figure et le triangle rectangle « double » (7a3e2bc9 v3, v4, 6e). 6bf0a792 n'a aucune erreur prévue : à compléter dans le lot."),
 dict(p=P1, g=G1, r='triangles', t='Problèmes', m=[('9c4db29c', 1)], ecrire=[
  ('P1', 2, "« Un triangle et une parallèle » : figure, triangle ABC et droite (d) parallèle à (BC) par A, deux angles donnés (l'un sur (d)), un angle du triangle à trouver, saisie, 2 var. — 5-058"),
  ('P2', 2, "« Angles d'un triangle en situation » : une échelle contre un mur (angle droit, angle au sol → angle en haut), un pignon de toit isocèle (pente → angle au sommet), saisie, 2 var. — 5-058")],
  note="5 questions : deux triangles côte à côte (9c4db29c, 6e), puis P1 (somme des angles et parallèles, comme dans la démonstration) et P2 (modéliser par un triangle)."),
 dict(p=P1, g=G2, r='triangles', t='Démonstrations', m=[], ecrire=[
  ('D1', 1, "« Démonstration : la somme des angles d'un triangle » : 4 étapes à ranger (on trace la parallèle (d) à (BC) passant par A ; les angles alternes-internes formés avec (AB) sont égaux ; de même avec (AC) ; les trois angles en A forment un angle plat, donc la somme vaut 180°) — 5-130"),
  ('D2', 3, "« Démonstration de la somme des angles : justifier une étape » : choix simple, 3 var. (quelle droite trace-t-on ? ; pourquoi ces deux angles sont-ils égaux ? — alternes-internes et (d) // (BC) ; pourquoi la somme vaut-elle 180° ? — angle plat) ; pièges : la symétrie centrale, des angles correspondants, « on mesure » — 5-130"),
  ('D3', 2, "« Mesurer n'est pas démontrer » : vrai ou faux, 2 var. : « on a mesuré les angles de dix triangles : la somme vaut toujours 180°, c'est démontré » (faux) ; « la démonstration utilise la propriété des angles alternes-internes » (vrai) — 5-130")],
  note="6 questions sur la démonstration du BO (5-130) : l'ordre des étapes, la raison de chaque étape, et la différence entre vérifier et démontrer. Hors bilan."),
 dict(p=P1, g=G3, r='triangles', t='Cours', m=[('b9060b9c', 0), ('6e7cab1e', 1, [2])], ecrire=[
  ('C2', 3, "Vrai ou faux, 4 var. : « deux côtés et l'angle qu'ils forment suffisent pour construire un triangle » (vrai) ; « trois angles de 50°, 60° et 70° suffisent pour construire un seul triangle » (faux : la taille n'est pas fixée) ; « on peut construire un triangle de côtés 3 cm, 4 cm et 8 cm » (faux, longueurs tirées) ; « un côté et deux angles de 100° et 90° suffisent » (faux) — 5-059")],
  note="1 carte de 6e + 4 questions : un côté et deux angles (6e7cab1e v2), puis C2 sur les « données partielles » du BO de 5e : ce qui suffit, ce qui ne suffit pas."),
 dict(p=P1, g=G3, r='triangles', t='Méthodes', m=[('74faa0b3', 3), ('f4f9235d', 1), ('ec60179c', 1)], ecrire=[],
  note="5 questions de 6e : les instruments selon les données (74faa0b3, trois variations), calculer d'abord le troisième angle, trois longueurs donnent-elles un triangle ? Rien à écrire."),
 dict(p=P1, g=G3, r='triangles', t='Applications', m=[('f06e45e8', 5, [1, 2, 4, 5, 7])], ecrire=[],
  note="5 constructions de 6e sur la figure (deux côtés et l'angle compris, un côté et deux angles, trois côtés, deux arcs se coupent-ils ?). Rien à écrire."),
 dict(p=P1, g=G4, r='triangles', t='Algorithmes', m=[], ecrire=[
  ('G1', 2, "« Tracer un triangle équilatéral avec une boucle » : tortue, répéter 3 [avancer c ; tourner à gauche 120], côté tiré, 2 var. (de côté c ; deux triangles accolés ?) — 5-106"),
  ('G2', 2, "« Modifier le programme d'un triangle » : tortue, programme posé qui trace un triangle équilatéral de côté 3 → de côté c ; programme qui tourne de 60° (le tracé ne se ferme pas) → le corriger, 2 var. — 5-105"),
  ('G3', 1, "« De combien la tortue doit-elle tourner ? » choix simple : 120° (pièges : 60°, l'angle du triangle ; 180° ; 90°) — 5-106")],
  note="5 questions sur les deux points d'informatique reliés au chapitre (5-105, 5-106) : boucle « répéter 3 fois » et paramètres d'un tracé. Le piège 60°/120° relie l'angle du triangle au demi-tour. Hors bilan."),
 dict(p=P1, g=None, r='triangles', t='Bilan', m=[('6bf0a792', 2, [0, 1]), ('62736560', 1), ('7a3e2bc9', 1, [3]), ('74faa0b3', 1), ('f06e45e8', 1, [1, 2, 5])], ecrire=[
  ('C1', 1, ''), ('M1', 1, ''), ('P1', 1, ''), ('C2', 1, '')],
  note="6 de l'existant + 4 neufs → 10 questions. Ni démonstration ni programme."),
 # ── Partie 2 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g=G5, r='triangles', t='Cours', m=[], ecrire=[
  ('C3', 1, "Carte « La hauteur d'un triangle » : la hauteur issue de A est la droite qui passe par A et qui est perpendiculaire à (BC) ; son pied ; dans un triangle obtus, le pied peut être hors du côté ; les trois hauteurs se coupent en un même point ; figures — 5-062, 5-063"),
  ('C4', 3, "Vrai ou faux, 4 var. : « la hauteur issue de A passe par le milieu de [BC] » (faux) ; « la hauteur issue de A est perpendiculaire à (BC) » (vrai) ; « les trois hauteurs d'un triangle se coupent en un même point » (vrai) ; « une hauteur est toujours à l'intérieur du triangle » (faux) — 5-062")],
  note="1 carte + 3 questions : définition, pied hors du triangle, concours."),
 dict(p=P2, g=G5, r='triangles', t='Méthodes', m=[], ecrire=[
  ('M2', 1, "« Les étapes pour tracer la hauteur issue de A » : 3 étapes à ranger (placer l'équerre le long de (BC) ; la glisser jusqu'à A ; tracer la droite qui passe par A, prolonger (BC) au besoin) — 5-131"),
  ('M3', 2, "« Deux hauteurs sont tracées : comment avoir la troisième ? » choix simple : tracer la droite qui passe par le troisième sommet et par leur point d'intersection (pièges : relier le sommet au milieu du côté opposé ; tracer la médiatrice ; c'est impossible sans équerre), 2 var. (triangle aigu ; obtus) — 5-063")],
  note="3 questions : les gestes à l'équerre, puis utiliser le concours au lieu de tracer."),
 dict(p=P2, g=G5, r='triangles', t='Applications', m=[('80bfd3d6', 2), ('9dc37ad2', 2), ('2b80162e', 2)], ecrire=[],
  note="6 questions : reconnaître la hauteur issue de A (aigu, obtus), la tracer sur quadrillage (aigu, obtus), le concours des hauteurs (80bfd3d6, 9dc37ad2, 2b80162e, toutes les variations). Rien à écrire."),
 dict(p=P2, g=G6, r='triangles', t='Cours', m=[], ecrire=[
  ('C5', 1, "Carte « La médiane d'un triangle » : la médiane issue de A est le segment (ou la droite) qui joint A au milieu de [BC] ; ne pas confondre avec la hauteur (perpendiculaire) ni la médiatrice (perpendiculaire au milieu) ; figure des trois — 5-064"),
  ('C6', 3, "Vrai ou faux, 4 var. : « la médiane issue de A passe par le milieu de [BC] » (vrai) ; « la médiane issue de A est perpendiculaire à (BC) » (faux) ; « la médiatrice de [BC] passe toujours par A » (faux) ; « un triangle a trois médianes » (vrai) — 5-064")],
  note="1 carte + 3 questions : la médiane, et les confusions avec la hauteur et la médiatrice."),
 dict(p=P2, g=G6, r='triangles', t='Méthodes', m=[], ecrire=[
  ('M4', 3, "« Hauteur, médiane ou médiatrice ? » choix simple, 3 var. : la droite passe par un sommet et par le milieu du côté opposé → médiane ; par un sommet, perpendiculaire au côté opposé → hauteur ; perpendiculaire à un côté en son milieu → médiatrice (pièges : les deux autres, et la bissectrice) — 5-064")],
  note="3 questions : reconnaître une droite d'après ce qu'elle doit vérifier, sans figure."),
 dict(p=P2, g=G6, r='triangles', t='Applications', m=[('500804ed', 1), ('28cbee57', 1)], ecrire=[
  ('A1', 2, "« Médiane et milieu » : saisie, 2 var. : [AM] est la médiane issue de A et BC = b cm → BM = ? (erreurs prévues : b, 2b, b − 1) ; BM = m cm → BC = ? (erreurs : m, m/2, m + m/2) ; figure — 5-064")],
  note="4 questions : reconnaître et tracer la médiane (500804ed, 28cbee57), puis A1 : ce que la médiane dit des longueurs."),
 dict(p=P2, g=G7, r='triangles', t='Cours', m=[], ecrire=[
  ('C7', 1, "Carte « Droites remarquables des triangles particuliers » : triangle isocèle en A, la hauteur issue de A est aussi la médiane et la médiatrice de [BC] ; triangle équilatéral, c'est vrai pour les trois ; triangle rectangle, deux hauteurs sont les côtés de l'angle droit, et le centre du cercle circonscrit est le milieu de l'hypoténuse ; figures — 5-060, 5-066"),
  ('C8', 3, "Vrai ou faux, 4 var. : « dans un triangle isocèle en A, la hauteur issue de A passe par le milieu de [BC] » (vrai) ; « dans un triangle rectangle en A, la hauteur issue de B est le côté [BA] » (vrai) ; « le centre du cercle circonscrit d'un triangle rectangle est le sommet de l'angle droit » (faux) ; « dans un triangle quelconque, la hauteur issue de A est aussi une médiane » (faux) — 5-060, 5-066")],
  note="1 carte + 3 questions : ce que deviennent les droites remarquables dans les triangles particuliers."),
 dict(p=P2, g=G7, r='triangles', t='Méthodes', m=[], ecrire=[
  ('M5', 2, "« Où est le centre du cercle circonscrit ? » choix simple, 2 var. : triangle rectangle → au milieu de l'hypoténuse, sans tracer de médiatrice ; triangle isocèle en A → sur la hauteur issue de A (pièges : au sommet de l'angle droit ; au milieu d'un côté de l'angle droit ; il faut tracer les trois médiatrices) — 5-060")],
  note="2 questions : se servir de la nature du triangle pour éviter une construction."),
 dict(p=P2, g=G7, r='triangles', t='Applications', m=[('0b7c4059', 3), ('d8991c01', 3)], ecrire=[],
  note="6 questions : cercle circonscrit d'un triangle rectangle ou isocèle (0b7c4059), hauteurs et médianes des triangles particuliers (d8991c01), toutes les variations. Erreurs prévues à compléter : 0b7c4059 v1, d8991c01 v0."),
 dict(p=P2, g=G7, r='triangles', t='Problèmes', m=[], ecrire=[
  ('P3', 2, "« À égale distance de trois points, dans un triangle rectangle » : trois arbres forment un triangle rectangle, hypoténuse de h m : où placer l'arroseur, à quelle distance de chaque arbre ? saisie, 2 var. (h tiré) ; erreurs prévues : h, 2h, la moyenne des côtés — 5-060"),
  ('P4', 2, "« Un toit isocèle » : pignon isocèle de base b m, le poinçon tombe du sommet perpendiculairement au sol : à quelle distance des murs ? saisie, 2 var. ; erreurs prévues : b, 2b, b − 1 — 5-066")],
  note="4 questions : modéliser une situation par un triangle particulier et sa droite remarquable."),
 dict(p=P2, g=None, r='triangles', t='Bilan', m=[('80bfd3d6', 1), ('2b80162e', 1), ('500804ed', 1), ('0b7c4059', 1), ('d8991c01', 1)], ecrire=[
  ('C4', 1, ''), ('M3', 1, ''), ('M4', 1, ''), ('A1', 1, ''), ('C8', 1, ''), ('M5', 1, ''), ('P3', 1, '')],
  note="5 de l'existant + 7 neufs → 12 questions. Les tracés sur quadrillage (9dc37ad2, 28cbee57) restent dans les Applications."),
 # ── Partie 3 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P3, g=G8, r='triangle quelconque', t='Cours', m=[], ecrire=[
  ('C9', 1, "Carte « L'aire d'un triangle » : aire = base × hauteur associée ÷ 2 ; la hauteur associée à une base est perpendiculaire à cette base ; triangle rectangle : produit des côtés de l'angle droit ÷ 2 ; un triangle est la moitié d'un rectangle ; figures (aigu, obtus) — 5-061"),
  ('C10', 3, "Vrai ou faux, 4 var. : « l'aire d'un triangle est base × hauteur » (faux) ; « on peut prendre n'importe quel côté comme base, avec la hauteur qui lui est associée » (vrai) ; « dans un triangle rectangle, un côté de l'angle droit est une hauteur » (vrai) ; « deux triangles de même base et de même hauteur ont la même aire » (vrai) — 5-061")],
  note="1 carte + 3 questions : la formule, et la hauteur associée à la base."),
 dict(p=P3, g=G8, r='triangle quelconque', t='Méthodes', m=[], ecrire=[
  ('M6', 2, "« Quelle hauteur avec cette base ? » choix simple, figure avec trois longueurs (deux côtés et une hauteur), 2 var. (triangle aigu ; obtus, hauteur hors du triangle) ; pièges : l'autre côté, la hauteur associée à une autre base — 5-061"),
  ('M7', 1, "« Retrouver une base d'après l'aire » choix simple : 2 × aire ÷ hauteur (pièges : aire ÷ hauteur ; aire × 2 × hauteur ; aire ÷ 2 ÷ hauteur) — 5-061")],
  note="3 questions : associer la bonne hauteur à la base, et remonter de l'aire à une longueur."),
 dict(p=P3, g=G8, r='triangle quelconque', t='Applications', m=[('72ac333e', 2), ('f3ae46e9', 1), ('4a1e0767', 1), ('91c0f9a0', 1), ('d006d936', 1)], ecrire=[
  ('A2', 2, "« L'aire d'un triangle sur une figure » : figure avec la base, la hauteur associée et un autre côté (longueur qui ne sert pas), 2 var. (triangle aigu ; obtus) ; erreurs prévues : base × hauteur, base × autre côté ÷ 2, (base + hauteur) ÷ 2 — 5-061")],
  note="8 questions : l'aire (quelconque, rectangle), une base, une hauteur, un côté de l'angle droit d'après l'aire (5e), puis A2, sur figure avec une donnée en trop. 4a1e0767, 91c0f9a0, d006d936 : aucune erreur prévue, à compléter dans le lot."),
 dict(p=P3, g=G8, r='triangle quelconque', t='Problèmes', m=[], ecrire=[
  ('P5', 2, "« La façade d'une maison » : un rectangle surmonté d'un triangle (pignon), dimensions tirées, aire totale, saisie, 2 var. ; erreurs prévues : sans le ÷ 2, le rectangle seul, la somme des longueurs — 5-061"),
  ('P6', 1, "« Semer un terrain triangulaire » : base et hauteur en m, x g de graines par m², masse de graines, saisie ; erreurs prévues : sans le ÷ 2, l'aire seule — 5-061")],
  note="3 questions : l'aire d'un triangle dans une figure composée et dans un calcul de quantité."),
 dict(p=P3, g=G9, r='triangles', t='Démonstrations', m=[], ecrire=[
  ('D4', 1, "« Démonstration : une médiane partage l'aire en deux » : 3 étapes à ranger ([AM] médiane, donc BM = MC ; les triangles ABM et AMC ont la même hauteur issue de A ; même base et même hauteur, donc même aire) — 5-065"),
  ('D5', 2, "« Médiane et aire : justifier une étape » : choix simple, 2 var. (pourquoi BM = MC ? — M est le milieu de [BC] ; pourquoi la même hauteur ? — c'est la hauteur issue de A pour les deux) ; pièges : « on mesure », « la médiane est perpendiculaire » — 5-065")],
  note="3 questions sur la seconde démonstration du BO (5-065). Groupe rangé sous « triangles », comme son point. Hors bilan."),
 dict(p=P3, g=None, r='triangle quelconque', t='Bilan', m=[('72ac333e', 1), ('f3ae46e9', 1), ('4a1e0767', 1)], ecrire=[
  ('C10', 1, ''), ('M6', 1, ''), ('M7', 1, ''), ('A2', 1, ''), ('P5', 1, '')],
  note="3 de l'existant + 5 neufs → 8 questions, sur le seul groupe « Aire d'un triangle » (la démonstration en est exclue)."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["6", "CM2", "CM1"]).
PREPARATION = [
 dict(titre='Médiatrice, milieu, perpendiculaire et aire du rectangle en 6e',
      m=[('050cfad9', 1, [0]), ('7b64a012', 0), ('3ec74bbc', 1, [1]), ('66b4d4ed', 1), ('2f8cec2b', 0), ('15f9d78b', 1, [1]), ('9e90342c', 1, [3]), ('5969f1a7', 0), ('ec11ca90', 1, [0]), ('1cc0d48a', 0), ('6aef6255', 2, [1, 2])],
  note="8 questions + 4 cartes : reconnaître un triangle codé (automatisme du BO de 5e), le milieu (médiane), la perpendiculaire à l'équerre (hauteur), la médiatrice et le cercle circonscrit (automatisme du BO), l'aire du rectangle (aire du triangle)."),
]

ECARTES = {
 '6e : 4e98c2d6, e4b77481, 2e553b44, e7181cea, cc98c17b, c3511b2e': "la somme des angles et les triangles particuliers ont tout un chapitre en 6e ; la 5e n'en garde qu'une question par idée",
 '6e : 31e6979f, 7213e00f, 0ecb0f0e, c199bf10, a81e7d0e': "médiatrices et construction du cercle circonscrit : chapitre de 6e ; la 5e garde les triangles particuliers (5-060), et la Préparation la carte",
 'f06e45e8 v0, v3, v6, v8 à v11': "les reports de longueurs et les croquis : gestes de 6e ; la 5e garde une variation par cas de données",
 '7cb0e200, 51636342': "tortue de 5e, mais carrés, rectangles, escaliers : aucun triangle ; G1 et G2 les remplacent pour ce chapitre",
 '2 (31177044, b1b7bfc1), 4 (f7d802ae, 75713f0c, a95aedfd)': "niveaux suivants",
}

# Modèles publiés à compléter d'erreurs prévues (question:specs, 2026-12-19) : cases à saisie sans erreur prévue.
SANS_ERREUR = {'6bf0a792': 'v0 à v4', '0b7c4059': 'v1', 'd8991c01': 'v0', '4a1e0767': 'v0 à v6',
               '91c0f9a0': 'v0 à v6', 'd006d936': 'v0 à v6'}


def total(series):
    q = cartes = 0
    for s in series:
        for it in s['m']:
            if it[1] == 0:
                cartes += 1
            q += it[1]
        for (_, n, txt) in s['ecrire']:
            if s['t'] == 'Cours' and txt.startswith('Carte'):
                cartes += n
            else:
                q += n
    return q, cartes


def a_ecrire():
    vus = {}
    for s in S:
        for (i, n, txt) in s['ecrire']:
            if txt:
                vus[i] = (s, txt)
    return vus


if __name__ == '__main__':
    q, c = total(S)
    prep = sum(it[1] for p in PREPARATION for it in p['m'])
    prep_c = sum(1 for p in PREPARATION for it in p['m'] if it[1] == 0)
    print(f'{len(S)} séries typées + {len(PREPARATION)} de Préparation ; {q} questions + {c} cartes dans le bloc ;'
          f' {len(a_ecrire())} modèles à écrire ; Préparation : {prep} questions + {prep_c} cartes')
    for s in S:
        qs, cs = total([s])
        print(f"  {s['p'][:12]:12} · {(s['g'] or '—')[:34]:34} · {s['t']:14} {qs:3} q {cs} c")
    if '--html' in sys.argv:
        sortie = sys.argv[sys.argv.index('--html') + 1]
        e = html.escape
        h = []
        partie = None
        for s in S:
            if s['p'] != partie:
                partie = s['p']
                h.append(f'<h2>{e(partie)}</h2>')
            qs, cs = total([s])
            titre = f"{s['g'] or partie} · {s['t']}"
            h.append(f'<h3>{e(titre)} <small>({qs} questions{f" + {cs} carte(s)" if cs else ""} · notion : {e(s["r"])})</small></h3><ul>')
            for it in s['m']:
                v = f" (variations {', '.join(str(x) for x in it[2])})" if len(it) > 2 else ''
                h.append(f'<li><code>{it[0]}</code> ' + ('carte' if it[1] == 0 else f'×{it[1]}') + f'{v} — fiche plus bas</li>')
            for (i, n, txt) in s['ecrire']:
                h.append(f'<li><b>À écrire {i}</b> ×{n}' + (f' : {e(txt)}' if txt else ' (voir plus haut)') + '</li>')
            h.append(f'</ul><p><i>Recommandation :</i> {e(s["note"])}</p>')
        h.append('<h2>Préparation</h2>')
        for p in PREPARATION:
            h.append(f'<h3>{e(p["titre"])}</h3><ul>')
            for it in p['m']:
                v = f" (variations {', '.join(str(x) for x in it[2])})" if len(it) > 2 else ''
                h.append(f'<li><code>{it[0]}</code> ' + ('carte' if it[1] == 0 else f'×{it[1]}') + f'{v}</li>')
            h.append(f'</ul><p><i>Recommandation :</i> {e(p["note"])}</p>')
        h.append('<h2>Écartés</h2><ul>' + ''.join(f'<li><code>{e(k)}</code> : {e(v)}</li>' for k, v in ECARTES.items()) + '</ul>')
        h.append('<h2>Erreurs prévues à ajouter (modèles publiés repris)</h2><ul>' + ''.join(f'<li><code>{k}</code> : {v}</li>' for k, v in SANS_ERREUR.items()) + '</ul>')
        open(sortie, 'w').write('\n'.join(h))
