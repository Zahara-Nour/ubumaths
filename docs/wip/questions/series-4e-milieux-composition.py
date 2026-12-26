# Découpage et composition des séries de « Démontrer avec les milieux : droite des milieux et cercle circonscrit » (4e)
# m = (id8, quantité[, variations]) ; « ecrire » = modèles à écrire (id provisoire, quantité ; 0 = carte) ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Sortie : l'introduction HTML de la page à cocher (python3 <ce fichier> > intro.html) ;
# `python3 <ce fichier> --total` : nombre de questions par série et total (jamais compté à la main).
import html
import sys

P1 = 'Droite des milieux'
P2 = 'Triangle rectangle et cercle'
DM = 'droite des milieux'
TR = 'triangles'
G1 = 'Théorèmes des milieux'
G2 = 'Cercle et triangle rectangle'
G3 = 'Rectangle sans équerre'
S = [
 # ---------- Partie 1 : Droite des milieux ----------
 dict(p=P1, g=G1, r=DM, t='Cours', m=[], ecrire=[
  ("C1. Carte « les trois théorèmes des milieux » : dans un triangle ABC, M milieu de [AB] et N milieu de [AC] ; (1) alors (MN) est parallèle à (BC) ; (2) alors MN = BC ÷ 2 ; (3) si M est le milieu de [AB] et si la parallèle à (BC) passant par M coupe [AC] en N, alors N est le milieu de [AC] ; à quoi sert chacun : prouver un parallélisme, calculer une longueur, prouver un milieu — 4-033", 0),
  ("C2. Vrai ou faux, 4 var. : la droite qui joint les milieux de deux côtés est parallèle au troisième (vrai) ; le segment qui joint les milieux de deux côtés mesure le double du troisième (faux : la moitié) ; une droite qui passe par le milieu d'un côté coupe toujours un autre côté en son milieu (faux : il faut qu'elle soit parallèle au troisième côté) ; M milieu de [AB], N sur [AC] et (MN) // (BC) : N est le milieu de [AC] (vrai) ; lettres tirées — 4-033", 4)],
  note="1 carte + 4 questions : les trois théorèmes, le piège du double, la condition « parallèle » du troisième théorème."),
 dict(p=P1, g=G1, r=DM, t='Méthodes', m=[], ecrire=[
  ("M1. Choix simple, 3 var., sans calcul : « M et N sont les milieux de [AB] et [AC]. Pour prouver que (MN) et (BC) sont parallèles, on utilise… » → le théorème : la droite des milieux est parallèle au troisième côté (pièges : le théorème de la parallèle qui passe par un milieu ; Pythagore ; mesurer les angles) ; « … on connaît BC. Pour calculer MN, on… » → divise BC par 2 (pièges : multiplie BC par 2 ; MN = BC ; Pythagore) ; « M est le milieu de [AB], N est sur [AC]. Pour prouver que N est le milieu de [AC], il faut savoir de plus que… » → (MN) est parallèle à (BC) (pièges : N est sur [AC] suffit ; MN = AM ; MN = BC) ; lettres tirées — 4-033", 3),
  ("M2. Étapes à ranger, 2 var. : rédiger une démonstration courte (données → propriété → conclusion) : « Dans le triangle ABC, M est le milieu de [AB] et N celui de [AC]. » / « Or, dans un triangle, la droite qui passe par les milieux de deux côtés est parallèle au troisième côté. » / « Donc (MN) // (BC). » ; même chose avec le troisième théorème (N milieu de [AC]) ; lettres tirées — 4-033", 2)],
  note="5 questions, sans calcul : quel théorème selon le but (prouver un parallélisme, calculer une longueur, prouver un milieu), et l'ordre d'une démonstration (le titre du chapitre : démontrer avec les milieux)."),
 dict(p=P1, g=G1, r=DM, t='Applications', m=[('bdcc75c5', 5, [0, 1, 2, 3, 4])], ecrire=[
  ("A1. Le triangle des milieux, 2 var. : I, J, K milieux des côtés d'un triangle ABC de côtés donnés ; périmètre de IJK = ? (la moitié) ; périmètre de IJK donné, périmètre de ABC = ? (le double) ; trois erreurs prévues par case (périmètre recopié ; double et moitié inversés ; un seul côté divisé par 2) — 4-033", 2)],
  note="7 questions : les trois théorèmes, chacun dans les deux sens (bdcc75c5 v0–v4 : parallèles ?, MN, BC, AN, N milieu ?), puis le triangle formé par les trois milieux (A1, neuf : il applique le théorème trois fois)."),
 dict(p=P1, g=G1, r=DM, t='Problèmes', m=[], ecrire=[
  ("P1. Problèmes en situation, 3 var. : la largeur AB d'un étang, inaccessible, se mesure par les milieux M de [SA] et N de [SB] (MN = d m, AB = 2d) ; l'escabeau dont les deux montants sont reliés en leur milieu par une corde de c cm (écartement au sol = 2c) ; la traverse d'une charpente fixée aux milieux des deux chevrons, largeur du bâtiment L m (traverse = L ÷ 2) ; trois erreurs prévues par case (la longueur recopiée ; le double et la moitié inversés ; la moitié de la moitié) — 4-033", 3)],
  note="3 questions : trouver le triangle et ses milieux dans une situation ; rien de publié en contexte concret."),
 dict(p=P1, g=None, r=DM, t='Bilan',
  m=[('bdcc75c5', 3, [0, 1, 2, 3, 4])],
  ecrire=[("C2", 2), ("M1", 2), ("M2", 1), ("A1", 1), ("P1", 2)],
  note="3 de l'existant + 8 neufs → 11 questions ; au moins une par série de la partie, sans « Pour aller plus loin » ; bilan rangé sous « droite des milieux »."),
 dict(p=P1, g='Pour aller plus loin', r=DM, t='Problèmes', m=[], ecrire=[
  ("V1. Le parallélogramme des milieux (théorème de Varignon, prolongement du BO), 3 var. : ABCD quadrilatère quelconque, I, J, K, L milieux de ses côtés ; nature de IJKL (choix : parallélogramme ; rectangle ; losange ; on ne peut rien dire) ; AC = p et BD = q, périmètre de IJKL = ? (p + q ; erreurs : 2(p + q), (p + q) ÷ 2, p × q) ; si les diagonales de ABCD sont perpendiculaires, IJKL est… (rectangle ; pièges : losange ; carré ; parallélogramme sans plus) — 4-033", 3)],
  note="3 questions, hors bilan, en fin de partie : la droite des milieux appliquée deux fois, dans les triangles ABC et ADC. À trancher (question 3)."),
 # ---------- Partie 2 : Triangle rectangle et cercle ----------
 dict(p=P2, g=G2, r=TR, t='Cours', m=[], ecrire=[
  ("C3. Carte « triangle rectangle et cercle circonscrit » : si ABC est rectangle en A, son cercle circonscrit a pour diamètre l'hypoténuse [BC] : son centre est le milieu O de [BC], son rayon BC ÷ 2 ; la médiane [AO] mesure donc la moitié de l'hypoténuse ; réciproquement, si A est sur le cercle de diamètre [BC] (A distinct de B et C), alors ABC est rectangle en A (triangle inscrit dans un demi-cercle) — 4-036", 0),
  ("C4. Vrai ou faux, 4 var. : le centre du cercle circonscrit à un triangle rectangle est le milieu de l'hypoténuse (vrai) ; … est le sommet de l'angle droit (faux) ; si A est sur le cercle de diamètre [BC], ABC est rectangle en A (vrai) ; le rayon du cercle circonscrit à un triangle rectangle est égal à l'hypoténuse (faux : la moitié) ; lettres tirées — 4-036", 4)],
  note="1 carte + 4 questions : le centre, le rayon, et la propriété dans les deux sens (cercle → rectangle, rectangle → cercle)."),
 dict(p=P2, g=G2, r=TR, t='Méthodes', m=[('a6b11e5f', 1, [0])], ecrire=[
  ("M3. Choix simple, 3 var., sans calcul : « Pour prouver que ABC est rectangle, on connaît les longueurs de ses trois côtés. On utilise… » → la réciproque du théorème de Pythagore (pièges : le cercle de diamètre [BC] ; la droite des milieux ; mesurer l'angle) ; « … on sait que A est sur le cercle de diamètre [BC]. On utilise… » → la propriété du triangle inscrit dans un demi-cercle (pièges : Pythagore ; la contraposée ; la droite des milieux) ; « O est le milieu de [BC] et OA = OB. Pour conclure, on remarque que… » → A est sur le cercle de diamètre [BC], donc ABC est rectangle en A (pièges : ABC est isocèle ; ABC est équilatéral ; on ne peut rien dire) ; lettres tirées — 4-036", 3)],
  note="4 questions, sans calcul : où est le centre sans tracer de médiatrice (a6b11e5f v0, 5e, triangle rectangle), et M3 : trois façons de prouver qu'un triangle est rectangle (Pythagore du chapitre 7, le cercle, OA = OB = OC). v1 de a6b11e5f (triangle isocèle) écartée : hors du chapitre."),
 dict(p=P2, g=G2, r=TR, t='Applications', m=[('75713f0c', 3, [0, 1, 2]), ('f7d802ae', 3, [0, 1, 2])], ecrire=[
  ("A3. La médiane issue de l'angle droit, 2 var. : ABC rectangle en A, M milieu de [BC], BC = x : AM = ? (x ÷ 2) ; AM = y : BC = ? (2y) ; trois erreurs prévues par case (la longueur recopiée ; double et moitié inversés ; Pythagore appliqué à tort, √ de la somme) — 4-037", 2)],
  note="8 questions : rectangle ou non selon la place du point (75713f0c v0, v1), Pythagore dans un demi-cercle (v2), le centre et le rayon (f7d802ae v0–v2 ; v2 avec Pythagore), puis la médiane (A3, neuf : la même propriété dite « médiane = moitié de l'hypoténuse », comme l'écrivent les manuels)."),
 dict(p=P2, g=G2, r=TR, t='Problèmes', m=[('6827dc2a', 2, [0, 1])], ecrire=[
  ("P3. Problèmes en situation, 2 var. : un photographe veut voir une façade [AB] de L m « sous un angle droit » : il se place sur le cercle de diamètre [AB] ; à quelle distance du milieu de la façade ? (L ÷ 2) ; Lina, à d m de A et e m de B, voit [AB] sous un angle droit : longueur AB ? (Pythagore, triplets entiers) ; trois erreurs prévues par case (L recopiée ou doublée ; d + e ; d² + e² sans racine) — 4-036", 2)],
  note="4 questions : l'arroseur à égale distance de trois arbres placés en triangle rectangle (6827dc2a v0, v1, 5e), puis voir un segment sous un angle droit (P3, neuf : la réciproque en situation)."),
 dict(p=P2, g=G3, r=TR, t='Méthodes', m=[], ecrire=[
  ("M4. 3 var., sans calcul : étapes à ranger d'une construction d'un rectangle ABCD connaissant AB et la diagonale AC (tracer [AC] ; placer son milieu O ; tracer le cercle de centre O passant par A ; placer B sur ce cercle à la distance AB de A ; placer D sur (BO) avec OD = OB ; tracer les côtés) ; choix « pourquoi l'angle en B est-il droit ? » → B est sur le cercle de diamètre [AC] (pièges : AB est plus court que AC ; OB = OA ; on l'a vérifié à l'œil) ; choix « deux segments de même longueur et de même milieu sont les diagonales d'un… » → rectangle (pièges : losange ; carré ; trapèze) — 4-038", 3)],
  note="3 questions, sans calcul : l'ordre d'une construction, et les deux propriétés qui la justifient (cercle de diamètre la diagonale, diagonales de même longueur et de même milieu)."),
 dict(p=P2, g=G3, r=TR, t='Applications', m=[('a95aedfd', 1, [0])], ecrire=[
  ("A4. La corde à treize nœuds, 2 var. : choix « quel triangle former avec une corde de 12 intervalles égaux pour obtenir un angle droit ? » → 3, 4 et 5 intervalles (pièges : 4, 4 et 4 ; 2, 5 et 5 ; 3, 3 et 6) ; un jardinier marque 3k m sur un côté et 4k m sur l'autre : quelle distance entre les deux marques pour un angle droit ? (5k ; erreurs : 7k, la somme ; 25k², carré sans racine ; k) — 4-038", 2)],
  note="3 questions : la construction au compas et à la règle (a95aedfd, 4e, figure à compléter), puis l'angle droit des bâtisseurs par la réciproque de Pythagore (A4, neuf)."),
 dict(p=P2, g=None, r=TR, t='Bilan',
  m=[('75713f0c', 2, [0, 1, 2]), ('f7d802ae', 2, [0, 1, 2]), ('6827dc2a', 1, [0, 1])],
  ecrire=[("C4", 2), ("M3", 2), ("A3", 1), ("P3", 1), ("M4", 1), ("A4", 1)],
  note="5 de l'existant + 8 neufs → 13 questions ; au moins une par série de la partie ; sans la construction a95aedfd (longue, déjà travaillée dans sa série) ; bilan rangé sous « triangles », nœud des deux groupes."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["5", "6"]).
PREPARATION = [
 dict(titre="Milieu, cercle circonscrit et rectangle",
  m=[('7b64a012', 0), ('5969f1a7', 0), ('81613010', 0), ('3ec74bbc', 1, [0, 1]), ('ec11ca90', 2, [0, 1]), ('6a0a7937', 1, [0]), ('3a73b395', 1, [0])],
  note="3 cartes de Cours (le milieu d'un segment, 6e ; le cercle circonscrit, 6e ; rectangle, losange et carré, 5e) + 5 questions : longueurs et milieu (3ec74bbc, 6e), le centre du cercle circonscrit et OA = OB = OC (ec11ca90, 6e), les diagonales d'un rectangle (6a0a7937 v0, 5e), prouver un rectangle par ses diagonales (3a73b395 v0, 5e)."),
]

# Modèles publiés repris sans erreur prévue : erreurs prévues ajoutées dans le lot (numéros depuis 0).
COMPLETER = {
 'bdcc75c5': "v1 (MN = BC ÷ 2 : BC recopié ; 2 × BC ; BC − 2) ; v2 (BC = 2 × MN : MN recopié ; MN ÷ 2 ; MN + 2) ; v3 (AN = AC ÷ 2 : AC recopié ; 2 × AC ; AC − 2) — v0 et v4 sont des choix",
 'f7d802ae': "v1 (rayon = BC ÷ 2 : BC, le diamètre ; 2 × BC ; BC ÷ 4) ; v2 (Pythagore puis moitié : BC sans diviser ; (AB + AC) ÷ 2 ; AB² + AC² sans racine, divisé par 2) — v0 est un choix",
 '75713f0c': "v2 (AC par Pythagore : √(BC² + AB²) ; BC − AB ; BC² − AB² sans racine) — v0 et v1 sont des choix",
}

ECARTES = {
 'a6b11e5f v1': "le centre du cercle circonscrit d'un triangle isocèle : hors du chapitre (5e)",
 '0b7c4059 (5e)': "cercle circonscrit d'un triangle rectangle (v0, v1) : redit f7d802ae, de 4e, qui a aussi Pythagore ; v2 isocèle hors chapitre",
 '6e : c199bf10, 0ecb0f0e, 7213e00f': "médiatrices concourantes, construire le cercle circonscrit : 6e ; la carte 5969f1a7 et ec11ca90 en tiennent lieu dans la Préparation",
 'fd1146c7, 326ded4e (4e)': "prouver qu'un triangle est rectangle par Pythagore : chapitre 7 ; M3 renvoie à la réciproque sans la refaire",
}

PLUS_LOIN = "Le BO ne liste aucune démonstration pour ces points : pas de série Démonstrations (la série Méthodes de la partie 1 fait ranger une démonstration courte, sans la faire écrire). Prolongement du BO : le théorème de Varignon (démonstration historique d'Euclide par les aires) ; proposé en « Pour aller plus loin » sous sa forme par la droite des milieux (question 3). Pas d'Algorithmes : aucun point de pensée informatique n'est rattaché au chapitre."

def total():
    n_tot = 0
    for s in S:
        n = sum(e[1] for e in s['m']) + sum(e[1] for e in s['ecrire'])
        n_tot += n
        print(f"{s['p'][:12]:12} {s['g'] or 'Bilan':34} {s['t']:13} {n}")
    for p in PREPARATION:
        n = sum(e[1] for e in p['m'])
        n_tot += n
        print(f"Préparation · {p['titre'][:40]:40} {n}")
    cartes = sum(1 for s in S for e in s['ecrire'] if e[1] == 0) + sum(1 for p in PREPARATION for e in p['m'] if e[1] == 0)
    neufs = sum(1 for s in S for e in s['ecrire'] if '.' in e[0][:4])
    print('Total', n_tot, 'questions, plus', cartes, 'cartes ;', len(S) + len(PREPARATION), 'séries ;', neufs, 'modèles à écrire')


def li(x):
    return f"<li>{html.escape(x)}</li>"


def mods(m):
    out = []
    for e in m:
        v = f", variations {', '.join(map(str, e[2]))}" if len(e) > 2 else ""
        q = "carte" if e[1] == 0 else f"×{e[1]}"
        out.append(f"<code>{e[0]}</code> {q}{v}")
    return " · ".join(out)


QUESTIONS = [
 "Préparation « Milieu, cercle circonscrit et rectangle » (3 cartes de 6e et 5e, 5 questions de 6e et 5e), niveauxPreparation : [\"5\", \"6\"] ? Recommandation : oui.",
 "Erreurs prévues des trois publiés de 4e repris qui n'en ont pas (bdcc75c5 v1–v3, f7d802ae v1, v2, 75713f0c v2), dans le même lot ? Recommandation : oui.",
 "Une série « Pour aller plus loin » (Varignon par la droite des milieux, 3 questions, hors bilan) en fin de partie 1 ? Recommandation : oui (le BO cite Varignon en prolongement, et c'est la droite des milieux appliquée deux fois).",
 "Deux parties (Droite des milieux ; Triangle rectangle et cercle), faute de nœud commun autre que « Géométrie » ? Recommandation : oui.",
]

if __name__ == '__main__':
    if '--total' in sys.argv:
        total()
        sys.exit(0)
    o = ["<h2>Découpage et composition</h2>",
         "<p>Chapitre 11 de 4e, 4 points : 4-033 (les trois théorèmes de la droite des milieux), 4-036 (triangle rectangle et cercle circonscrit, demi-cercle), 4-037 (centre du cercle circonscrit d'un triangle rectangle), 4-038 (construire des rectangles sans équerre). "
         "Deux parties, parce que la droite des milieux (Géométrie › Théorème de Thalès › droite des milieux) et le cercle circonscrit (Géométrie › Figures planes › triangles) n'ont que « Géométrie » en commun. Chaque groupe porte un nom de groupe ; titres : <i>4e · &lt;groupe&gt; · &lt;type&gt;</i> ; bilans : <i>4e · &lt;partie&gt; · Bilan</i> ; « Pour aller plus loin » : <i>4e · Droite des milieux · Pour aller plus loin · Problèmes</i>.</p>",
         "<table><tr><th>Partie</th><th>Groupe</th><th>Notion</th><th>Type</th><th>Modèles publiés</th><th>À écrire</th><th>Recommandation</th></tr>"]
    for s in S:
        ecr = [e[0] + (f" ×{e[1]}" if e[1] and '.' not in e[0][:4] else '') for e in s['ecrire']]
        o.append("<tr>" + "".join(f"<td>{c}</td>" for c in [
            html.escape(s['p']), html.escape(s['g'] or '—'), html.escape(s['r']), s['t'], mods(s['m']) or '—',
            "<ul>" + "".join(li(x) for x in ecr) + "</ul>" if ecr else '—', html.escape(s['note'])]) + "</tr>")
    o.append("</table><h3>Préparation (niveaux 5 et 6)</h3><ul>")
    for p in PREPARATION:
        o.append(f"<li><b>{html.escape(p['titre'])}</b> : {mods(p['m'])} — {html.escape(p['note'])}</li>")
    o.append("</ul><h3>Publiés à compléter (erreurs prévues)</h3><ul>")
    o += [f"<li><code>{html.escape(k)}</code> : {html.escape(v)}</li>" for k, v in COMPLETER.items()]
    o.append("</ul><h3>Écartés</h3><ul>")
    o += [f"<li><code>{html.escape(k)}</code> : {html.escape(v)}</li>" for k, v in ECARTES.items()]
    o.append(f"</ul><p>{html.escape(PLUS_LOIN)}</p><h3>Questions</h3><ol>")
    o += [li(q) for q in QUESTIONS]
    o.append("</ol><h2>Les modèles publiés retenus</h2>")
    print("\n".join(o))
