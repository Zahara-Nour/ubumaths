# Découpage et composition des séries de « Reconnaître un quadrilatère : les parallélogrammes » (5e)
# m = (id8, quantité[, variations retenues]) ; « ecrire » = modèles à écrire (id provisoire, quantité, texte) ;
# « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Lancer : python3 docs/wip/questions/series-5e-parallelogrammes-composition.py [--html <sortie>] → totaux (et intro HTML).
import html
import sys

P1, P2, P3 = 'Le parallélogramme', 'Rectangle, losange et carré', 'Aires et conversions'
G1, G2, G3 = "Côtés et diagonales d'un parallélogramme", 'Construire un parallélogramme', 'Reconnaître un parallélogramme'
G4 = 'Rectangle, losange et carré'
G5, G6, G7 = "Aire d'un parallélogramme", "Aire d'une figure complexe", 'Convertir des longueurs et des aires'
PG, APG, AI, UC = 'parallélogrammes', 'parallélogramme', 'Aires', 'unités et conversions'
S = [
 # ── Partie 1 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g=G1, r=PG, t='Cours', m=[('9920615f', 1, [0]), ('95bea43b', 1, [2])], ecrire=[
  ('C1', 1, "Carte « Le parallélogramme » : définition (quadrilatère dont les côtés opposés sont parallèles deux à deux) ; ses côtés opposés ont la même longueur ; ses diagonales se coupent en leur milieu ; ce milieu est son centre de symétrie (lien avec le ch. 3) ; figure codée — 5-067, 5-069"),
  ('C2', 3, "Vrai ou faux, 4 var. : « les diagonales d'un parallélogramme ont la même longueur » (faux) ; « les côtés opposés d'un parallélogramme ont la même longueur » (vrai) ; « le point où se coupent les diagonales est le centre de symétrie du parallélogramme » (vrai) ; « un parallélogramme a toujours deux côtés consécutifs de même longueur » (faux) — 5-069")],
  note="1 carte + 5 questions : la définition (9920615f v0), les diagonales (95bea43b v2), puis les deux pièges courants (diagonales de même longueur, côtés consécutifs égaux) et le lien avec la symétrie centrale (C2)."),
 dict(p=P1, g=G1, r=PG, t='Méthodes', m=[], ecrire=[
  ('M1', 2, "« Pour trouver cette longueur, quelle propriété utiliser ? » choix simple, figure de ABCD et de ses diagonales, 3 var. : CD connaissant AB (côtés opposés de même longueur) ; OC connaissant OA (diagonales qui se coupent en leur milieu) ; BD connaissant OB (idem) ; pièges : les diagonales ont la même longueur, deux côtés consécutifs ont la même longueur, mesurer sur la figure — 5-069")],
  note="2 questions sans calcul : choisir la propriété (côtés ou diagonales) avant de calculer. Rien n'existe."),
 dict(p=P1, g=G1, r=PG, t='Applications', m=[('95bea43b', 2, [0, 1])], ecrire=[
  ('A1', 2, "« Longueurs dans un parallélogramme », saisie, figure, 2 var. : périmètre de ABCD connaissant AB et AD (erreurs : AB + AD, 4 × AB, AB × AD) ; AC connaissant OA, avec OB donné aussi (erreurs : OA, 2 × OB, OA + OB) — 5-069")],
  note="4 questions : CD = AB et OA = AC ÷ 2 (95bea43b v0, v1 ; v0 sans erreur prévue, à compléter), puis le périmètre et la diagonale entière, avec une donnée en trop (A1)."),
 dict(p=P1, g=G2, r=PG, t='Méthodes', m=[], ecrire=[
  ('M2', 2, "« On connaît A, B et C ; pour placer D, que peut-on faire ? » choix simple, 2 var. : au compas (reporter DC = AB et AD = BC) ; avec le milieu (O milieu de [AC], puis D symétrique de B par rapport à O) ; pièges : D symétrique de B par rapport à la droite (AC), reporter DC = BC, prendre le milieu de [AB] — 5-068, 5-133"),
  ('M3', 1, "« Les étapes pour construire ABCD de centre O, connaissant A, B et O » : 4 étapes à ranger (placer A, B et O ; tracer la demi-droite [AO) et placer C tel que OC = OA ; tracer la demi-droite [BO) et placer D tel que OD = OB ; tracer les côtés de ABCD) — 5-133")],
  note="3 questions sans tracé : les deux façons de placer le 4e sommet (M2) et l'ordre des gestes par les diagonales (M3). Rien n'existe."),
 dict(p=P1, g=G2, r=PG, t='Applications', m=[('fc22e0ae', 2), ('fbe65ad1', 2)], ecrire=[],
  note="4 constructions : placer le 4e sommet sur quadrillage puis aux instruments (fc22e0ae), construire par les diagonales, parallélogramme puis losange (fbe65ad1)."),
 dict(p=P1, g=G3, r=PG, t='Cours', m=[], ecrire=[
  ('C3', 1, "Carte « Prouver qu'un quadrilatère est un parallélogramme » : ses côtés opposés sont parallèles deux à deux (définition) ; ou c'est un quadrilatère non croisé dont les côtés opposés ont la même longueur ; ou ses diagonales se coupent en leur milieu ; on ne se fie qu'aux codages ; rédaction « On sait que… Or… Donc… » — 5-070"),
  ('C4', 2, "Vrai ou faux, 3 var. : « un quadrilatère qui a deux côtés opposés parallèles est un parallélogramme » (faux : le trapèze) ; « un quadrilatère dont les diagonales se coupent en leur milieu est un parallélogramme » (vrai) ; « un quadrilatère dont les diagonales ont la même longueur est un parallélogramme » (faux) — 5-070")],
  note="1 carte + 2 questions : les trois propriétés qui prouvent, et deux réciproques fausses (trapèze, diagonales de même longueur)."),
 dict(p=P1, g=G3, r=PG, t='Méthodes', m=[], ecrire=[
  ('M4', 2, "« Quelle propriété permet de conclure ? » choix simple, figure codée, 3 var. : diagonales codées de même milieu ; côtés opposés codés de même longueur (non croisé) ; côtés opposés marqués parallèles ; options : les trois propriétés, « on ne peut pas conclure » — 5-070"),
  ('M5', 1, "« Rédiger : ABCD est un parallélogramme » : 3 étapes à ranger (On sait que O est le milieu de [AC] et de [BD]. ; Or un quadrilatère dont les diagonales se coupent en leur milieu est un parallélogramme. ; Donc ABCD est un parallélogramme.), lettres tirées — 5-070")],
  note="3 questions sans calcul : nommer la propriété qu'un codage permet d'utiliser (M4, quand b23f88b2 demande seulement oui ou non) et l'ordre d'une rédaction (M5). Aucune démonstration du BO : c'est une méthode."),
 dict(p=P1, g=G3, r=PG, t='Applications', m=[('b23f88b2', 3)], ecrire=[],
  note="3 questions : diagonales codées, côtés codés, codage insuffisant (b23f88b2, ses trois variations)."),
 dict(p=P1, g=G3, r=PG, t='Problèmes', m=[], ecrire=[
  ('P1', 2, "« Problème : un parallélogramme caché », choix simple, 2 var. : A' et B' symétriques de A et B par rapport à O, quelle est la nature de ABA'B' (parallélogramme, car ses diagonales se coupent en O, leur milieu ; pièges : losange, rectangle, on ne peut pas savoir) ; une étagère pliante dont les barres opposées ont la même longueur, les étagères restent-elles parallèles (oui, côtés opposés de même longueur ; pièges : seulement si on la ferme, non) — 5-070")],
  note="2 questions en situation : le lien avec la symétrie centrale du ch. 3, et un objet articulé. Rien n'existe."),
 dict(p=P1, g=None, r=PG, t='Bilan', m=[('95bea43b', 1, [1]), ('fc22e0ae', 1, [0]), ('fbe65ad1', 1, [0]), ('b23f88b2', 1)], ecrire=[
  ('C2', 1, ''), ('M1', 1, ''), ('A1', 1, ''), ('M2', 1, ''), ('M3', 1, ''), ('C4', 1, ''), ('M4', 1, ''), ('M5', 1, ''), ('P1', 1, '')],
  note="13 questions, une par geste ; aucun programme ni démonstration. Notion : « parallélogrammes »."),
 # ── Partie 2 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g=G4, r=PG, t='Cours', m=[('a920904a', 2)], ecrire=[
  ('C5', 1, "Carte « Rectangle, losange, carré » : un rectangle est un parallélogramme qui a un angle droit, ses diagonales ont la même longueur ; un losange est un parallélogramme qui a deux côtés consécutifs de même longueur, ses diagonales sont perpendiculaires ; un carré est à la fois un rectangle et un losange ; tableau des propriétés des diagonales — 5-071, 5-072"),
  ('C6', 3, "Vrai ou faux, 4 var. : « un carré est un losange » (vrai) ; « un losange est un carré » (faux) ; « les diagonales d'un rectangle sont perpendiculaires » (faux) ; « un parallélogramme dont les diagonales ont la même longueur est un rectangle » (vrai) — 5-071, 5-072")],
  note="1 carte + 5 questions : les définitions (a920904a, deux tirages parmi rectangle, losange, carré), puis les inclusions et les propriétés des diagonales (C6)."),
 dict(p=P2, g=G4, r=PG, t='Méthodes', m=[], ecrire=[
  ('M6', 2, "« Pour prouver que le parallélogramme ABCD est un {rectangle, losange, carré}, il suffit de montrer que… » choix simple, 3 var. : rectangle (un angle droit, ou des diagonales de même longueur) ; losange (deux côtés consécutifs de même longueur, ou des diagonales perpendiculaires) ; carré (un angle droit et deux côtés consécutifs de même longueur) ; pièges : la propriété d'une autre figure, « ses côtés opposés sont parallèles » — 5-072")],
  note="2 questions sans calcul : quoi prouver pour chaque figure. Rien n'existe."),
 dict(p=P2, g=G4, r=PG, t='Applications', m=[('bd4bc904', 4)], ecrire=[
  ('A2', 2, "« Longueurs dans un rectangle ou un losange », saisie, figure, 2 var. : rectangle ABCD de centre O, AC donné → OB (erreurs : AC, 2 × AC, AC ÷ 4) ; losange de périmètre p → son côté (erreurs : p ÷ 2, 4 × p) — 5-072")],
  note="6 questions : nature d'après les codages, propriétés des diagonales, BD = AC dans un rectangle (bd4bc904 v0 à v3 ; v2 sans erreur prévue, à compléter), puis deux calculs de longueurs (A2)."),
 dict(p=P2, g=G4, r=PG, t='Problèmes', m=[], ecrire=[
  ('P2', 2, "« Problème : quelle est cette figure ? », choix simple, 2 var. : un cerf-volant dont les baguettes sont perpendiculaires mais ne se coupent pas en leur milieu (un quadrilatère qui n'est pas un losange ; pièges : losange, carré, parallélogramme) ; deux bandes de papier de même largeur posées en croix, leur partie commune (un losange ; pièges : un carré, un rectangle, un parallélogramme qui n'est pas un losange) — 5-072")],
  note="2 questions en situation : reconnaître en justifiant (automatisme du BO), avec le piège des diagonales perpendiculaires qui ne suffisent pas."),
 dict(p=P2, g=None, r=PG, t='Bilan', m=[('a920904a', 1), ('bd4bc904', 4)], ecrire=[
  ('C6', 1, ''), ('M6', 1, ''), ('A2', 1, ''), ('P2', 1, '')],
  note="9 questions, une par geste ; aucun programme ni démonstration. Notion : « parallélogrammes »."),
 # ── Partie 3 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P3, g=G5, r=APG, t='Cours', m=[], ecrire=[
  ('C7', 1, "Carte « L'aire d'un parallélogramme » : A = base × hauteur, la hauteur étant perpendiculaire à la base (pas le côté oblique) ; on découpe un triangle et on le recolle pour faire un rectangle ; une diagonale le partage en deux triangles de même aire ; figure — 5-073"),
  ('C8', 2, "Vrai ou faux, 3 var. : « l'aire d'un parallélogramme est le produit de deux côtés consécutifs » (faux) ; « deux parallélogrammes de même base et de même hauteur ont la même aire » (vrai) ; « l'aire du parallélogramme ABCD est le double de l'aire du triangle ABC » (vrai) — 5-073")],
  note="1 carte + 2 questions : la formule et son piège (le côté oblique), le lien avec l'aire du triangle du ch. 6."),
 dict(p=P3, g=G5, r=APG, t='Méthodes', m=[], ecrire=[
  ('M7', 2, "« Quelles longueurs multiplier pour l'aire ? » choix simple, figure avec base, côté oblique et hauteur, 2 var. : hauteur tracée à l'intérieur ; hauteur relative à l'autre côté, tracée à l'extérieur ; pièges : la base et le côté oblique, les deux côtés, la base et la hauteur divisé par 2 — 5-073")],
  note="2 questions sans calcul : repérer la hauteur associée à la base. Rien n'existe."),
 dict(p=P3, g=G5, r=APG, t='Applications', m=[('810fd3be', 2, [1, 3]), ('5fb2d24b', 1, [1]), ('1de71a20', 1, [1])], ecrire=[
  ('A3', 2, "« Aire d'un parallélogramme sur une figure », saisie en cm², figure où le côté oblique est aussi donné, 2 var. : hauteur intérieure ; hauteur relative à l'autre côté. Erreurs : base × côté oblique, base × hauteur ÷ 2, base + hauteur — 5-073")],
  note="6 questions : la formule en cm² et en m² (810fd3be v1, v3), retrouver la base et la hauteur (5fb2d24b v1, 1de71a20 v1) ; ces trois modèles n'ont ni figure ni erreur prévue, à compléter. Puis le cœur de la 5e : une figure avec le côté oblique comme piège (A3)."),
 dict(p=P3, g=G5, r=APG, t='Problèmes', m=[], ecrire=[
  ('P3', 2, "« Problème : un terrain en parallélogramme », saisie, 2 var. : prix d'un terrain (base et hauteur en m, prix au m²) ; sac d'engrais pour tant de m², combien de sacs (arrondi au-dessus). Erreurs : avec le côté oblique, l'aire sans le prix (ou sans la division), la division arrondie au-dessous — 5-073")],
  note="2 questions en contexte. Rien n'existe en 5e."),
 dict(p=P3, g=G6, r=AI, t='Méthodes', m=[], ecrire=[
  ('M8', 2, "« Ajouter ou retrancher des aires ? » choix simple, figure, 2 var. : figure en L (découper en deux rectangles, ajouter) ; cadre ou figure trouée (grande aire moins petite aire) ; pièges : multiplier les aires, calculer le périmètre — 5-115")],
  note="2 questions sans calcul : choisir le découpage. Rien n'existe."),
 dict(p=P3, g=G6, r=AI, t='Applications', m=[('dc220b3b', 2, [0, 2]), ('e206964d', 2, [0, 2])], ecrire=[],
  note="4 questions : ajouter (rectangle + triangle ; parallélogramme + triangle) et retrancher (coin coupé ; cadre). Variations au disque écartées (ch. 15)."),
 dict(p=P3, g=G6, r=AI, t='Problèmes', m=[], ecrire=[
  ('P4', 2, "« Problème : semer du gazon », saisie, figure, 2 var. : jardin rectangulaire traversé par une allée en parallélogramme, aire du gazon ; terrain fait d'un rectangle et d'un triangle, nombre de sacs de graines (un sac pour tant de m²). Erreurs : allée non retirée, allée calculée avec le côté oblique, la division arrondie au-dessous — 5-115")],
  note="2 questions en contexte, qui réunissent figure complexe et aire du parallélogramme."),
 dict(p=P3, g=G7, r=UC, t='Cours', m=[('c2949f9a', 1), ('2db887a1', 1, [2])], ecrire=[
  ('C9', 2, "Vrai ou faux, 3 var. : « 1 ha = 10 000 m² » (vrai) ; « 1 km² = 1 000 m² » (faux) ; « si l'on double le côté d'un carré, son aire double » (faux) — 5-074")],
  note="1 carte de 6e (passer d'une unité d'aire à la voisine : × 100) + 3 questions : 1 m² = 10 000 cm² (2db887a1 v2, 6e), l'hectare et le km² (C9), et le piège « longueur doublée, aire doublée »."),
 dict(p=P3, g=G7, r=UC, t='Méthodes', m=[('8f25c7e9', 1)], ecrire=[
  ('M9', 2, "« La base est en m, la hauteur en cm : que fait-on d'abord ? » choix simple, 2 var. (aire demandée en m², en cm²) : convertir les deux longueurs dans l'unité demandée, puis multiplier ; pièges : multiplier puis convertir par 100, multiplier sans convertir, convertir l'aire par 10 — 5-074")],
  note="3 questions sans calcul : m² en cm² en deux sauts (8f25c7e9, 6e) et la règle de la même unité avant de multiplier (M9)."),
 dict(p=P3, g=G7, r=UC, t='Applications', m=[('c88deb37', 2), ('fdd849f5', 1, [11])], ecrire=[
  ('A4', 2, "« Aire avec deux unités de longueur », saisie, 2 var. : parallélogramme de base en m et de hauteur en cm, aire en m² ; triangle de base en dm et de hauteur en cm, aire en cm². Erreurs : produit sans convertir, conversion de l'aire par 10 au lieu de 100, oubli de ÷ 2 (v1) — 5-074")],
  note="5 questions : convertir en sautant une unité (c88deb37, 6e, ses deux variations), un terrain en m et cm (fdd849f5 v11, 6e), puis deux unités sur les figures de 5e (A4)."),
 dict(p=P3, g=G7, r=UC, t='Problèmes', m=[('f628c809', 3)], ecrire=[],
  note="3 questions : carreaux, hectares, affiche en m² (f628c809, 5e) ; sans erreur prévue, à compléter."),
 dict(p=P3, g=None, r=AI, t='Bilan', m=[('810fd3be', 1, [1]), ('1de71a20', 1, [1]), ('dc220b3b', 1, [2]), ('e206964d', 1, [0]), ('c88deb37', 1), ('f628c809', 1, [0])], ecrire=[
  ('C8', 1, ''), ('M7', 1, ''), ('A3', 1, ''), ('P3', 1, ''), ('M8', 1, ''), ('P4', 1, ''), ('C9', 1, ''), ('M9', 1, ''), ('A4', 1, '')],
  note="15 questions, une par geste ; aucun programme ni démonstration. Notion : « Aires » (nœud commun de « parallélogramme » et « unités et conversions »)."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["6", "CM2", "CM1"]).
PREPARATION = [
 dict(titre='Quadrilatères usuels et aires avant la 5e',
  m=[('273dce6f', 1, [0]), ('20907b18', 1, [1]), ('5c13d53e', 1, [2]), ('1cc0d48a', 1), ('fdd849f5', 1, [7]), ('57720668', 1, [1]), ('f8606374', 1, [0])],
  note="1 carte + 6 questions : nommer une figure codée (CM1), le côté parallèle dans un rectangle ou un losange (CM1), les figures aux côtés opposés parallèles (CM2), l'aire du rectangle (carte et figure, 6e), 1 m² = 100 dm² et convertir des aires (6e)."),
]

ECARTES = {
 '810fd3be, 5fb2d24b, 1de71a20 (autres variations)': "mêmes calculs en mm², dm², dam², hm², km² : une variation en cm² et une en m² suffisent",
 'dc220b3b v1, e206964d v1': "aire du disque : ch. 15 (5-052)",
 '9920615f v1': "« (AB) // (DC) et (AD) // (BC) → parallélogramme » : la définition, déjà vue en v0 ; M4 la reprend comme propriété qui prouve",
 '143404e6, 579556df (6e, notion d\'aire)': "notion d'aire de 6e, hors du chapitre",
 '82748db8, 302c7dcd, 087df1a4 (6e, CM2)': "conversions directes de 6e et CM2 : c88deb37 (en sautant une unité) les couvre au niveau 5e",
 'CE1, CE2, CM (figures usuelles)': "trois retenus en Préparation (273dce6f, 20907b18, 5c13d53e) ; les autres sont des CE",
 '3e3c05d6 (6e)': "rectangles accolés : longueurs, pas des aires de figures complexes",
}

# Modèles publiés repris sans erreur prévue (à compléter dans le lot) : variations à saisie retenues.
SANS_ERREUR = {'95bea43b': 'v0', 'bd4bc904': 'v2', '810fd3be': 'v1, v3', '5fb2d24b': 'v1', '1de71a20': 'v1', 'f628c809': 'v0, v1, v2'}


def total(series):
    q = cartes = 0
    for s in series:
        for it in s['m']:
            if it[0] == 'c2949f9a':
                cartes += it[1]
            else:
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
    print(f'{len(S)} séries typées + {len(PREPARATION)} de Préparation ; {q} questions + {c} cartes dans le bloc ;'
          f' {len(a_ecrire())} modèles à écrire ; Préparation : {prep} items')
    for s in S:
        qs, cs = total([s])
        print(f"  {s['p'][:12]:12} · {(s['g'] or '—')[:40]:40} · {s['t']:12} {qs:3} q {cs} c")
    if '--html' in sys.argv:
        sortie = sys.argv[sys.argv.index('--html') + 1]
        e = html.escape
        h = [f'<p><b>{len(S)} séries typées + {len(PREPARATION)} de Préparation</b> ; {q} questions + {c} cartes dans le bloc ; '
             f'<b>{len(a_ecrire())} modèles à écrire</b> (<code>grades: [\'5\']</code>) ; Préparation : {prep} items. '
             f'<b>{len(SANS_ERREUR)} modèles publiés de 5e à compléter</b> (erreurs prévues) : '
             + ', '.join(f'{k} ({v})' for k, v in SANS_ERREUR.items()) + '. Les fiches des modèles existants sont plus bas.</p>']
        partie = None
        for s in S:
            if s['p'] != partie:
                partie = s['p']
                h.append(f'<h2>{e(partie)}</h2>')
            qs, cs = total([s])
            titre = f"{s['g'] or partie} · {s['t']}"
            h.append(f'<h3>{e(titre)} <small>({qs} questions{f" + {cs} carte" if cs else ""} · notion : {e(s["r"])})</small></h3><ul>')
            for it in s['m']:
                v = f" (variations {', '.join(str(x) for x in it[2])})" if len(it) > 2 else ''
                h.append(f'<li><code>{it[0]}</code> ×{it[1]}{v} — fiche plus bas</li>')
            for (i, n, txt) in s['ecrire']:
                h.append(f'<li><b>À écrire {i}</b> ×{n}' + (f' : {e(txt)}' if txt else ' (voir plus haut)') + '</li>')
            h.append(f'</ul><p><i>Recommandation :</i> {e(s["note"])}</p>')
        h.append('<h2>Préparation</h2>')
        for p in PREPARATION:
            h.append(f'<h3>{e(p["titre"])}</h3><ul>')
            for it in p['m']:
                v = f" (variations {', '.join(str(x) for x in it[2])})" if len(it) > 2 else ''
                h.append(f'<li><code>{it[0]}</code> ×{it[1]}{v}</li>')
            h.append(f'</ul><p><i>Recommandation :</i> {e(p["note"])}</p>')
        h.append('<h2>Écartés</h2><ul>' + ''.join(f'<li><code>{e(k)}</code> : {e(v)}</li>' for k, v in ECARTES.items()) + '</ul>')
        open(sortie, 'w').write('\n'.join(h))
