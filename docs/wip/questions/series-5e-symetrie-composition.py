# Découpage et composition des séries de « Faire un demi-tour : la symétrie centrale » (5e)
# m = (id8, quantité[, variations retenues]) ; « ecrire » = modèles à écrire (id provisoire, quantité, texte) ;
# « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Lancer : python3 docs/wip/questions/series-5e-symetrie-composition.py [--html <sortie>] → totaux (et intro HTML).
import html
import sys

P1, P2 = 'La symétrie centrale', 'Angles et parallèles'
G1, G2, G3, G4, G5 = ('Le symétrique d’un point', 'Ce que conserve la symétrie centrale',
                      'Centre de symétrie d’une figure', 'Les angles de l’équerre',
                      'Angles alternes-internes et correspondants')
S = [
 # ── Partie 1 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g=G1, r='Symétrie centrale', t='Cours', m=[('017b381a', 1, [0])], ecrire=[
  ('C1', 1, "Carte « Le symétrique d'un point par rapport à un point » : A' est le symétrique de A par rapport à O quand O est le milieu de [AA'] ; c'est un demi-tour autour de O ; le symétrique de O est O ; figure — 5-054"),
  ('C2', 3, "Vrai ou faux, 4 var. : « si O est le milieu de [AA'], A' est le symétrique de A par rapport à O » (vrai) ; « le symétrique de O par rapport à O est O » (vrai) ; « si OA = OA', A' est le symétrique de A par rapport à O » (faux : il faut aussi l'alignement) ; « A, O et A' ne sont pas toujours alignés » (faux) — 5-054")],
  note="1 carte + 4 questions : la définition (017b381a v0, « À savoir » à choix, donc en Cours) et le piège « même distance suffit »."),
 dict(p=P1, g=G1, r='Symétrie centrale', t='Méthodes', m=[], ecrire=[
  ('M1', 1, "« Construire le symétrique de A par rapport à O avec la règle et le compas » : 3 étapes à ranger (tracer la droite (AO) ; tracer le cercle de centre O qui passe par A ; A' est l'autre point d'intersection, de l'autre côté de O) — 5-054"),
  ('M2', 1, "« Sur un quadrillage, pour placer le symétrique de A par rapport à O, que fait-on ? » choix simple : compter le déplacement de A à O, puis le refaire à partir de O (pièges : le refaire à partir de A ; le refaire dans l'autre sens à partir de O ; tracer la perpendiculaire en O), 2 var. (déplacement tiré) — 5-054")],
  note="2 questions sans construire : l'ordre des gestes au compas, et le déplacement sur quadrillage."),
 dict(p=P1, g=G1, r='Symétrie centrale', t='Applications', m=[('0d4760f8', 3), ('017b381a', 1, [1])], ecrire=[
  ('A1', 2, "Longueurs dans un demi-tour, saisie, 2 var. : OA = a cm, A' symétrique de A par rapport à O, AA' = ? (erreurs prévues : a, a/2, a + 2) ; AA' = b cm, OA' = ? (erreurs : b, 2b, b − 2) — 5-054")],
  note="6 questions : placer sur quadrillage, construire le symétrique d'une figure, au compas sur feuille blanche (0d4760f8, toutes les variations) ; reconnaître le symétrique parmi quatre points (017b381a v1) ; puis les longueurs (A1, qui manque : O est le milieu)."),
 dict(p=P1, g=G2, r='Symétrie centrale', t='Cours', m=[('b05fcd29', 1, [2])], ecrire=[
  ('C3', 1, "Carte « Ce que conserve la symétrie centrale » : les longueurs, les angles, l'alignement, les aires ; le symétrique d'une droite est une droite parallèle ; d'un segment, un segment de même longueur ; d'un cercle, un cercle de même rayon dont le centre est le symétrique du centre ; figure — 5-055"),
  ('C4', 3, "Vrai ou faux, 4 var. : « un segment et son symétrique par rapport à O ont la même longueur » (vrai) ; « le symétrique d'une droite par rapport à O lui est perpendiculaire » (faux) ; « le symétrique d'un cercle de rayon r cm est un cercle de rayon 2r cm » (faux, r tiré) ; « la symétrie centrale conserve les angles » (vrai) — 5-055")],
  note="1 carte + 4 questions : ce qui ne change pas, et la droite image parallèle (b05fcd29 v2, « À savoir » à choix)."),
 dict(p=P1, g=G2, r='Symétrie centrale', t='Méthodes', m=[], ecrire=[
  ('M3', 2, "« Comment trouver A'B' (ou l'angle A'B'C') sans mesurer ? » choix simple : A'B' = AB, la symétrie centrale conserve les longueurs (les angles) (pièges : la mesurer sur la figure ; calculer 2 × AB ; on ne peut pas sans la figure), 2 var. (longueur ; angle) — 5-055"),
  ('M4', 1, "« Pour construire le symétrique d'un triangle par rapport à O, que suffit-il de construire ? » choix simple : les symétriques des trois sommets, puis les relier (pièges : le symétrique d'un seul sommet ; les symétriques des milieux des côtés ; il faut tout reconstruire point par point), 2 var. (triangle ; segment) — 5-055")],
  note="3 questions : utiliser une propriété au lieu de mesurer, et ne construire que les sommets."),
 dict(p=P1, g=G2, r='Symétrie centrale', t='Applications', m=[('b05fcd29', 2, [0, 1])], ecrire=[
  ('A2', 3, "Images par une symétrie centrale, saisie, 3 var. : rayon du cercle image (r tiré ; erreurs prévues : 2r, r/2, diamètre 2r…) ; périmètre du triangle image (côtés tirés ; erreurs : somme de deux côtés, double du périmètre, un seul côté) ; aire du rectangle image (erreurs : périmètre, double de l'aire, a + b) — 5-055")],
  note="5 questions : une longueur, un angle (b05fcd29 v0, v1), puis rayon, périmètre et aire de l'image (A2)."),
 dict(p=P1, g=G3, r='Symétrie centrale', t='Problèmes', m=[], ecrire=[
  ('P1', 2, "« Cette figure a-t-elle un centre de symétrie ? » choix, 3 var. : lettres majuscules (N, S, Z oui ; A, E, T non — choix multiple ou simple selon l'aperçu) ; une carte à jouer, un logo, un panneau (figure dessinée) ; symétrie axiale, centrale, les deux ou aucune (rectangle, losange, triangle équilatéral, cercle) — 5-054")],
  note="2 questions : reconnaître une figure qui ne change pas par un demi-tour. Le BO ne nomme pas le « centre de symétrie » : à garder si David le veut (sinon la partie 1 n'a pas de Problèmes)."),
 dict(p=P1, g=None, r='Symétrie centrale', t='Bilan', m=[('017b381a', 2, [0, 1]), ('0d4760f8', 1), ('b05fcd29', 2)], ecrire=[
  ('C2', 1, ''), ('M1', 1, ''), ('M2', 1, ''), ('A1', 1, ''), ('C4', 1, ''), ('M3', 1, ''), ('A2', 1, ''), ('P1', 1, '')],
  note="5 de l'existant + 8 neufs → 13 questions. Aucun programme."),
 # ── Partie 2 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g=G4, r='Angles', t='Cours', m=[('ddf4a07c', 1, [2])], ecrire=[
  ('C5', 1, "Carte « Les angles de l'équerre » : une équerre a un angle droit ; les deux autres mesurent 30° et 60°, ou 45° et 45° ; en accolant deux angles d'équerre, on trace 75°, 105°, 120°… ; figure des deux équerres — 5-056")],
  note="1 carte + 1 question (ddf4a07c v2, quelle équerre pour 30° ou 60°)."),
 dict(p=P2, g=G4, r='Angles', t='Applications', m=[('ddf4a07c', 2, [0, 1])], ecrire=[
  ('A3', 2, "Accoler ou retrancher deux angles d'équerre, saisie, 3 var. : 45° + 30° = ? ; 60° + 45° = ? ; 45° − 30° = ? (angles tirés ; erreurs prévues : la somme au lieu de la différence, 90° − l'angle, 180° − l'angle) — 5-056")],
  note="4 questions : le troisième angle d'une équerre (ddf4a07c v0, v1), puis les angles qu'on trace avec deux équerres (A3, qui manque)."),
 dict(p=P2, g=G5, r='perpendiculaires et parallèles', t='Cours', m=[], ecrire=[
  ('C6', 1, "Carte « Angles alternes-internes et correspondants » : deux droites coupées par une sécante ; alternes-internes = de part et d'autre de la sécante, entre les deux droites ; correspondants = du même côté, l'un entre, l'autre dehors ; si les droites sont parallèles, ces angles sont égaux ; si deux de ces angles sont égaux, les droites sont parallèles ; figure — 5-057"),
  ('C7', 3, "Vrai ou faux, 4 var. : « deux angles alternes-internes sont du même côté de la sécante » (faux) ; « si (d) // (d'), deux angles correspondants ont la même mesure » (vrai) ; « si deux angles alternes-internes ont la même mesure, les droites sont parallèles » (vrai) ; « deux angles alternes-internes ont toujours la même mesure » (faux : seulement si les droites sont parallèles) — 5-057")],
  note="1 carte + 3 questions : la position des angles, la propriété et sa réciproque, le piège « toujours égaux »."),
 dict(p=P2, g=G5, r='perpendiculaires et parallèles', t='Méthodes', m=[], ecrire=[
  ('M5', 1, "« Pour savoir si (d) et (d') sont parallèles, que fait-on ? » choix simple : comparer deux angles alternes-internes (ou correspondants) formés avec une sécante (pièges : regarder si elles ont l'air parallèles ; additionner deux angles ; mesurer l'angle entre (d) et la sécante seulement), 2 var. — 5-057"),
  ('M6', 2, "« Quelle propriété utiliser ? » choix simple, 2 var. : on sait que (d) // (d') et on cherche un angle → « si deux droites sont parallèles, alors les angles alternes-internes sont égaux » ; on connaît deux angles égaux et on veut prouver le parallélisme → la réciproque (pièges : l'autre propriété ; une propriété de la symétrie centrale) — 5-057")],
  note="3 questions : la démarche, puis la propriété directe ou sa réciproque, sans calcul."),
 dict(p=P2, g=G5, r='perpendiculaires et parallèles', t='Applications', m=[('aac77fdb', 3), ('a69eb7f7', 2, [0, 1])], ecrire=[
  ('A4', 2, "Un angle voisin, saisie, 2 var. : (d) // (d'), un angle de a° marqué ; l'angle rouge est adjacent supplémentaire à l'alterne-interne (ou au correspondant) → 180 − a (erreurs prévues : a, 90 − a, 360 − a) ; figure de a69eb7f7 — 5-057")],
  note="7 questions : reconnaître (aac77fdb, 6 positions tirées), l'angle égal et parallèles ou non (a69eb7f7 v0, v1), puis l'angle supplémentaire (A4, qui manque). a69eb7f7 v2 écartée : elle demande la somme des angles d'un triangle, vue au chapitre 6."),
 dict(p=P2, g=G5, r='perpendiculaires et parallèles', t='Problèmes', m=[], ecrire=[
  ('P2', 2, "Parallèles en situation, 3 var. : rails coupés par une traverse oblique (angles mesurés : parallèles ou non ?) ; étagère et montant incliné (angle à trouver) ; deux rues coupées par une avenue (angles tirés) ; choix ou saisie — 5-057")],
  note="2 questions : modéliser par deux droites et une sécante."),
 dict(p=P2, g=None, r='perpendiculaires et parallèles', t='Bilan', m=[('ddf4a07c', 2), ('aac77fdb', 2), ('a69eb7f7', 1, [0, 1])], ecrire=[
  ('A3', 1, ''), ('C7', 1, ''), ('M5', 1, ''), ('M6', 1, ''), ('A4', 1, ''), ('P2', 1, '')],
  note="5 de l'existant + 6 neufs → 11 questions. Notion : « Angles » (Grandeurs et mesures) et « perpendiculaires et parallèles » (Géométrie) n'ont pas de nœud commun ; proposé : « perpendiculaires et parallèles », qui porte l'objectif du BO (5-057)."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["6"]).
PREPARATION = [
 dict(titre='Symétrie axiale et angles en 6e', m=[('d5e7c9f6', 0), ('4855cf55', 1), ('9e83ea34', 1, [0]), ('ec5f54a1', 0), ('e9b966de', 2, [0, 2]), ('a12524c2', 1), ('9afeabba', 0), ('c8741112', 2, [1, 2]), ('816e2b9a', 1, [1])],
  note="8 questions de 6e + 3 cartes : le symétrique d'un point par rapport à une droite (carte, vrai/faux, définition), ce que conserve la symétrie axiale (carte, longueur, angle, méthode), les angles adjacents, opposés par le sommet, supplémentaires (carte, reconnaître, calculer) et l'angle qui reste dans un angle plat."),
]

ECARTES = {
 'a69eb7f7 v2': "somme des angles d'un triangle : vue au chapitre 6 (Triangles)",
 'c8741112 v0, v3 à v6': "nature et notation d'un angle : acquis de 6e, sans lien direct avec le chapitre",
 '9e83ea34 v1, e9b966de v1, v3': "la Préparation garde une question par idée",
}

# Modèles publiés à compléter d'erreurs prévues (question:specs, 2026-12-19) : cases à saisie sans erreur prévue.
SANS_ERREUR = {'a69eb7f7': 'v0', 'b05fcd29': 'v0, v1', 'ddf4a07c': 'v0, v1'}


def total(series):
    q = cartes = 0
    for s in series:
        for it in s['m']:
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
        print(f"  {s['p'][:12]:12} · {(s['g'] or '—')[:30]:30} · {s['t']:12} {qs:3} q {cs} c")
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
                h.append(f'<li><code>{it[0]}</code> ' + ('carte' if it[1] == 0 else f'×{it[1]}') + f'{v}</li>')
            h.append(f'</ul><p><i>Recommandation :</i> {e(p["note"])}</p>')
        h.append('<h2>Écartés</h2><ul>' + ''.join(f'<li><code>{e(k)}</code> : {e(v)}</li>' for k, v in ECARTES.items()) + '</ul>')
        h.append('<h2>Erreurs prévues à ajouter (modèles publiés repris)</h2><ul>' + ''.join(f'<li><code>{k}</code> : {v}</li>' for k, v in SANS_ERREUR.items()) + '</ul>')
        open(sortie, 'w').write('\n'.join(h))
