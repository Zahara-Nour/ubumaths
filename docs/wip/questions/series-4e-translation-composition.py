# Découpage et composition des séries de « Faire glisser une figure : la translation » (4e)
# m = (id8, quantité[, variations]) ; « ecrire » = modèles à écrire (id provisoire, quantité) ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Sortie : l'introduction HTML de la page à cocher (python3 <ce fichier> > intro.html) ;
# `python3 <ce fichier> --total` : nombre de questions par série et total (jamais compté à la main).
import html
import sys

P = 'Translation'
S = [
 # ---------- Effet d'une translation (4-030) ----------
 dict(p=P, g="Effet d'une translation", r='Translations', t='Cours', m=[('11b25659', 1, [2])], ecrire=[
  ("C1. Carte « La translation : faire glisser » : la translation qui transforme A en B fait glisser chaque point comme de A à B, même direction, même sens, même longueur ; la figure glisse sans tourner ni se retourner (au contraire de la symétrie axiale, qui retourne, et du demi-tour) ; sur quadrillage : compter les carreaux de A à B et refaire ce déplacement depuis chaque sommet — 4-030", 0),
  ("C2. Vrai ou faux, 3 var. : une translation peut faire tourner une figure (faux) ; les flèches qui vont de chaque point à son image ont toutes la même direction, le même sens et la même longueur (vrai) ; une figure et son image par une translation ont la même orientation, on peut la retrouver sans la retourner (vrai) — 4-030", 3)],
  note="1 carte + 4 questions : 11b25659 v2 (3e, « la translation qui transforme A en B transforme aussi B en A » : faux) dit le sens du glissement."),
 dict(p=P, g="Effet d'une translation", r='Translations', t='Méthodes', m=[('a24bb462', 1, [0])], ecrire=[
  ("M1. Choix simple, 3 var., sans construire : « Comment savoir si la figure G est l'image de F par une translation ? » → elle a glissé sans tourner ni se retourner : chaque point a fait le même déplacement (pièges : elles ont la même forme ; elles ont la même aire ; G est plus loin que F) ; « G est F retournée comme dans un miroir : quelle transformation ? » → une symétrie axiale (pièges : translation ; demi-tour ; aucune) ; « G est F tête en bas, sans être retournée : quelle transformation ? » → un demi-tour (symétrie centrale) (pièges : translation ; symétrie axiale ; aucune) — 4-030", 3)],
  note="4 questions : a24bb462 v0 (3e, placer une image sur quadrillage : compter les carreaux) puis reconnaître la transformation, automatisme du BO (« dire si des figures sont images par une symétrie axiale ou un demi-tour »)."),
 dict(p=P, g="Effet d'une translation", r='Translations', t='Applications', m=[('0150ef82', 4, [0, 1, 2, 3]), ('c30aba98', 2, [0, 1])], ecrire=[],
  note="6 questions : image d'une figure et d'un point sur quadrillage, quelle transformation (0150ef82, 4e) ; image d'un point dans un repère (c30aba98, 3e : coordonnées, v1 avec des relatifs, connus depuis la 5e)."),
 dict(p=P, g="Effet d'une translation", r='Translations', t='Problèmes', m=[('0b5e8250', 2, [0, 1]), ('ac665f1e', 2, [0, 1])], ecrire=[],
  note="4 questions : translations dans un pavage (0b5e8250, 3e ; le BO cite Escher et l'Alhambra) ; un courant, un tapis roulant qui déplacent tout de la même façon (ac665f1e, 3e, repère)."),
 # ---------- Translation et parallélogramme (4-031) ----------
 dict(p=P, g='Translation et parallélogramme', r='Translations', t='Cours', m=[('6dd778e0', 0), ('11b25659', 2, [0, 1])], ecrire=[],
  note="1 carte + 2 questions : la carte de 3e (6dd778e0 : M' tel que ABM'M soit un parallélogramme, l'ordre des sommets) et les deux vrai/faux sur cet ordre (11b25659 v0, v1). Rien à écrire."),
 dict(p=P, g='Translation et parallélogramme', r='Translations', t='Méthodes', m=[('a24bb462', 2, [1, 2])], ecrire=[],
  note="2 questions : construire l'image sans quadrillage (parallélogramme), démontrer qu'un quadrilatère est un parallélogramme par une translation (a24bb462 v1, v2, 3e). Série courte, assumée."),
 dict(p=P, g='Translation et parallélogramme', r='Translations', t='Applications', m=[('c8306505', 3, [0, 1, 2])], ecrire=[],
  note="3 questions : nature de ABDC, image d'un point dans un parallélogramme, image dans une frise de parallélogrammes (c8306505, 4e)."),
 # ---------- Ce que conserve une translation (4-032, et les angles de 4-031) ----------
 dict(p=P, g='Ce que conserve une translation', r='Translations', t='Cours', m=[('e7ef2835', 2, [0, 4]), ('11b25659', 1, [3])], ecrire=[
  ("C3. Carte « Ce que conserve une translation » : longueurs, angles, aires et périmètres, alignement, parallélisme, milieux ; l'image d'une droite est une droite parallèle ; l'image d'un cercle est un cercle de même rayon, de centre l'image du centre ; lien avec les angles : quand on fait glisser un angle le long d'une sécante, il vient sur l'angle correspondant, de même mesure — 4-032", 0),
  ("C4. Vrai ou faux, 3 var. : l'image d'un cercle de rayon r cm est un cercle de rayon r cm (vrai) ; l'image du milieu de [AB] est le milieu de [A'B'] (vrai) ; l'image d'un triangle par une translation peut avoir une aire plus grande (faux) ; r tiré — 4-032", 3)],
  note="1 carte + 6 questions : e7ef2835 v0 (cocher ce qui est conservé) et v4 (image d'une droite : parallèle) sont des « À savoir » à choix, donc en Cours ; 11b25659 v3 (M'N' = MN, 3e)."),
 dict(p=P, g='Ce que conserve une translation', r='Translations', t='Méthodes', m=[], ecrire=[
  ("M2. Choix simple, 3 var., sans calcul : « DEF est l'image de ABC par une translation. On connaît AB et on cherche DE. On… » → dit que la translation conserve les longueurs : DE = AB (pièges : mesure DE sur la figure ; DE = AD, la longueur du glissement ; on ne peut pas savoir) ; même question pour l'angle DEF (→ il est égal à ABC ; pièges : supplémentaire de ABC ; égal à BAC ; on ne peut pas savoir) ; « quel segment est l'image de [BC] ? » → [EF], les images dans le même ordre (pièges : [DE] ; [DF] ; [BE]) — 4-032", 3)],
  note="3 questions : utiliser une conservation, et d'abord repérer les éléments qui se correspondent."),
 dict(p=P, g='Ce que conserve une translation', r='Translations', t='Applications', m=[('e7ef2835', 3, [1, 2, 3])], ecrire=[
  ("A1. Translation et angles, case numérique, 2 var. : l'angle xAy est l'image de l'angle uOv par la translation qui transforme O en A (figure) ; uOv mesure a° : combien mesure xAy ? ; deux parallèles coupées par une sécante, l'une est l'image de l'autre par une translation le long de la sécante : l'angle marqué mesure a°, combien mesure l'angle correspondant ? ; a tiré ; erreurs prévues : 180 − a (supplémentaire), 90 − a (complémentaire), 360 − a — 4-031", 2),
  ("A2. Image d'un cercle, d'un polygone, case numérique, 3 var. : cercle de centre O et de rayon r : rayon de son image ? ; triangle de côtés a, b, c : périmètre de son image ? ; rectangle de L sur l : aire de son image ? ; nombres tirés ; erreurs prévues : diamètre 2r, r + longueur du glissement, la somme de deux côtés seulement, le périmètre au lieu de l'aire (et l'inverse), L × l × 2 — 4-032", 3)],
  note="8 questions : une longueur, un angle, une aire par translation (e7ef2835 v1–v3, 4e, avec leurs erreurs prévues), puis l'angle par translation (lien du BO avec les angles) et les images de cercle et de polygone."),
 # ---------- Algorithmes (4-069) ----------
 dict(p=P, g='Translater un tracé', r='Translations', t='Algorithmes', m=[], ecrire=[
  ("T1. Bloc tortue (niveau 4e), 3 var. : le programme posé dans l'espace de travail fait tracer un carré (puis un rectangle, puis un L) ; « modifie-le pour que la tortue trace l'image de la figure par la translation de k carreaux vers la droite (puis vers le haut, puis les deux) » : lever le stylo, glisser, baisser le stylo, puis le même tracé ; figure visée montrée en gris, `comparer: position` ; k tiré — 4-069", 3)],
  note="3 questions : modifier un programme donné pour changer son comportement (4-069), en translatant le tracé ; pas d'erreur prévue (case tortue, jugée sur le tracé)."),
 # ---------- Bilan ----------
 dict(p=P, g=None, r='Translations', t='Bilan',
  m=[('0150ef82', 2, [2, 3]), ('c30aba98', 1, [0, 1]), ('0b5e8250', 1, [0, 1]), ('ac665f1e', 1, [0, 1]), ('11b25659', 1, [0, 1]), ('a24bb462', 1, [1, 2]), ('c8306505', 2, [0, 1]), ('e7ef2835', 1, [1, 2, 3])],
  ecrire=[("C2", 1), ("M1", 1), ("C4", 1), ("M2", 1), ("A1", 1), ("A2", 1)],
  note="10 de l'existant + 6 neufs → 16 questions ; au moins une par série (hors Algorithmes, exclus des bilans) ; rangé sous « Translations »."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["5"]).
PREPARATION = [
 dict(titre="Demi-tour, parallélogramme et angles de 5e",
  m=[('0cbc5ab7', 0), ('9920615f', 1, [0]), ('95bea43b', 2, [1, 2]), ('b23f88b2', 2, [0, 1, 2]), ('56bd9e26', 0), ('aac77fdb', 1)],
  note="2 cartes de cours de 5e (le symétrique d'un point par rapport à un point ; angles alternes-internes et correspondants) puis 6 questions : définir et reconnaître un parallélogramme (les mêmes qu'en Préparation du chapitre des vecteurs de 3e), reconnaître des angles correspondants. Ce sont les automatismes du BO de cette rubrique (demi-tour, parallélogramme) et le prérequis du lien translation–angles."),
]

COMPLETER = {}

ECARTES = {
 'd43fda5a (Modifier un programme avec condition, 4e, 4-069)': "modifie un programme de calcul à condition, sans lien avec la translation : il irait mieux au chapitre 6 (programmes de calcul) ou 1 (signe)",
 '9373d0ae, cfa9e691 (deux translations à la suite, 3e)': "composée de translations, somme de vecteurs : 3e",
 '0150ef82 v0, v1 dans le bilan': "même question que v2 avec une figure : une seule variante suffit au bilan",
}

PLUS_LOIN = "Le BO ne liste ni démonstration ni approfondissement (seulement un prolongement culturel, les pavages d'Escher et de l'Alhambra, déjà dans 0b5e8250) : pas de série Démonstrations ni « Pour aller plus loin »."


def total():
    n_tot = 0
    for s in S:
        n = sum(e[1] for e in s['m']) + sum(e[1] for e in s['ecrire'])
        n_tot += n
        print(f"{s['g'] or 'Bilan':32} {s['t']:15} {n}")
    for p in PREPARATION:
        n = sum(e[1] for e in p['m'])
        n_tot += n
        print(f"Préparation · {p['titre'][:38]:38} {n}")
    cartes = sum(1 for s in S for e in s['ecrire'] if e[1] == 0) + sum(1 for s in S for e in s['m'] if e[1] == 0) + sum(1 for p in PREPARATION for e in p['m'] if e[1] == 0)
    print('Total', n_tot, 'questions, plus', cartes, 'cartes ;', len(S) + len(PREPARATION), 'séries')


def li(x):
    return f"<li>{html.escape(x)}</li>"


def mods(m):
    out = []
    for e in m:
        v = f", variations {', '.join(map(str, e[2]))}" if len(e) > 2 else ""
        q = "carte" if e[1] == 0 else f"×{e[1]}"
        out.append(f"<code>{e[0]}</code> {q}{v}")
    return " · ".join(out)


if __name__ == '__main__':
    if '--total' in sys.argv:
        total()
        sys.exit(0)
    o = ["<h2>Découpage et composition</h2>",
         "<p>Chapitre 3 de 4e, 4 points : 4-030 (comprendre l'effet d'une translation), 4-031 (lien avec les parallélogrammes, les angles), 4-032 (propriétés de conservation), 4-069 (modifier un programme donné, pensée informatique). "
         "Une seule partie, « Translation », rangée sous « Géométrie › Translations » (les trois points de géométrie y sont) ; trois groupes nommés et un groupe d'algorithmes. Titres : <i>4e · &lt;groupe&gt; · &lt;type&gt;</i> ; bilan : <i>4e · Translation · Bilan</i>. "
         "Le BO ne liste aucune démonstration.</p>",
         "<table><tr><th>Groupe</th><th>Notion</th><th>Type</th><th>Modèles publiés</th><th>À écrire</th><th>Recommandation</th></tr>"]
    for s in S:
        ecr = [e[0] + (f" ×{e[1]}" if e[1] and '.' not in e[0][:4] else '') for e in s['ecrire']]
        o.append("<tr>" + "".join(f"<td>{c}</td>" for c in [
            html.escape(s['g'] or '— (bilan)'), html.escape(s['r']), s['t'], mods(s['m']) or '—',
            "<ul>" + "".join(li(x) for x in ecr) + "</ul>" if ecr else '—', html.escape(s['note'])]) + "</tr>")
    o.append("</table><h3>Préparation (niveau 5)</h3><ul>")
    for p in PREPARATION:
        o.append(f"<li><b>{html.escape(p['titre'])}</b> : {mods(p['m'])} — {html.escape(p['note'])}</li>")
    o.append("</ul><h3>Publiés à compléter (erreurs prévues)</h3><p>Aucun : <code>question:specs</code> n'avertit sur aucune variation retenue (les cases à choix n'en prennent pas ; c30aba98, ac665f1e, e7ef2835 v1–v3 en ont).</p><h3>Écartés</h3><ul>")
    o += [f"<li><code>{html.escape(k)}</code> : {html.escape(v)}</li>" for k, v in ECARTES.items()]
    o.append(f"</ul><p>{html.escape(PLUS_LOIN)}</p><h2>Les modèles publiés retenus</h2>")
    print("\n".join(o))
