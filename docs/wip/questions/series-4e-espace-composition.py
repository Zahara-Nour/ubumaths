# Découpage et composition des séries de « Construire en pointe : pyramides et cônes » (4e)
# m = (id8, quantité[, variations]) ; « ecrire » = modèles à écrire (id provisoire, quantité ; 0 = carte) ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Sortie : l'introduction HTML de la page à cocher (python3 <ce fichier> > intro.html) ;
# `python3 <ce fichier> --total` : nombre de questions par série et total (jamais compté à la main).
import html
import sys

P1 = 'Reconnaître et représenter'
P2 = 'Calculer un volume'
PR = 'propriétés'
PC = 'perspective cavalière'
SO = 'Solides'
VO = 'pyramide et cône'
G1 = 'Pyramide et cône'
G2 = 'Dessins et patrons'
G3 = "Volume d'une pyramide"
G4 = "Volume d'un cône"
S = [
 # ---------- Partie 1 : Reconnaître et représenter ----------
 dict(p=P1, g=G1, r=PR, t='Cours', m=[('0ea43bcd', 2, [2, 4])], ecrire=[
  ("C1. Carte « la pyramide et le cône de révolution » : pyramide = une base (polygone) et des faces latérales triangulaires qui se rejoignent au sommet ; cône = une base (disque) et une surface courbe, obtenu en faisant tourner un triangle rectangle autour d'un côté de l'angle droit ; deux dessins — 4-027", 0),
  ("C2. Carte « la hauteur d'une pyramide, d'un cône » : le segment qui part du sommet, perpendiculaire à la base ; cône et pyramide régulière : il arrive au centre de la base ; à ne pas confondre avec une arête latérale ni avec la génératrice — 4-027", 0),
  ("C3. Vrai ou faux, 4 var. : « un triangle rectangle qui tourne autour d'un côté de l'angle droit donne un cône » (vrai) ; « une pyramide à base triangulaire s'appelle un tétraèdre » (vrai) ; « l'arête [SA] de cette pyramide régulière est sa hauteur » (faux, dessin) ; « une pyramide a autant de sommets que le prisme de même base » (faux) — 4-027", 2)],
  note="2 cartes + 4 questions : le vocabulaire (0ea43bcd v2, v4), puis la hauteur, la notion qui fait se tromper dans les volumes."),
 dict(p=P1, g=G1, r=PR, t='Applications', m=[('0ea43bcd', 3, [0, 1, 3])], ecrire=[],
  note="3 questions : nommer le solide, le retrouver parmi quatre dessins, compter faces, arêtes et sommets. Rien à écrire ; pas de Méthodes, il n'y a pas de démarche à choisir."),
 dict(p=P1, g=G2, r=PC, t='Cours', m=[], ecrire=[
  ("C4. Carte « dessiner une pyramide ou un cône en perspective cavalière » : base carrée ou rectangle → parallélogramme ; disque → ovale ; hauteur verticale ; arêtes cachées en pointillés — 4-028", 0),
  ("C5. Carte « le patron d'une pyramide, d'un cône » : la base et un triangle par côté de la base ; un disque et une portion de disque, dont le rayon est la génératrice et dont l'arc a la longueur du cercle de base — 4-028", 0),
  ("C6. Vrai ou faux, 4 var. : « une base carrée se dessine comme un parallélogramme » (vrai) ; « patron d'une pyramide à base pentagonale : un pentagone et cinq triangles » (vrai) ; « patron d'un cône : un disque et un triangle » (faux) ; « la hauteur des triangles du patron est celle de la pyramide » (faux) — 4-028", 2)],
  note="2 cartes + 2 questions. L'angle de la portion de disque n'est pas calculé : le BO de 4e ne le demande pas."),
 dict(p=P1, g=G2, r=PC, t='Méthodes', m=[], ecrire=[
  ("M1. Du solide au dessin, 3 var. : étapes à ranger pour dessiner une pyramide régulière à base carrée (la base en parallélogramme → son centre, où se croisent les diagonales → la hauteur, verticale, depuis ce centre → les arêtes du sommet à la base) ; choix : la longueur à prendre pour les côtés des triangles du patron (arête latérale ; pièges : hauteur, demi-diagonale) ; choix : le rayon de la portion de disque du patron d'un cône (génératrice ; pièges : hauteur, rayon de la base) — 4-028", 3)],
  note="3 questions, sans calcul."),
 dict(p=P1, g=G2, r=PC, t='Applications', m=[('235df57a', 6)], ecrire=[
  ("A1. Patron d'une pyramide ou d'un cône, 3 var. : contour du patron en étoile d'une pyramide à base carrée, arêtes latérales données (une case) ; longueur exacte de l'arc du patron d'un cône (une case) ; reconnaître le patron d'un cône décrit par ses morceaux (choix) — 4-028", 3)],
  note="9 questions : 235df57a mêle les solides de 5e et la pyramide, comme le demande le point 4-028 ; aucun modèle ne parle du patron du cône (A1, neuf)."),
 dict(p=P1, g=None, r=SO, t='Bilan',
  m=[('0ea43bcd', 2, [0, 1, 3]), ('235df57a', 2)],
  ecrire=[("C3", 1), ("C6", 1), ("M1", 1), ("A1", 1)],
  note="4 de l'existant + 4 neufs → 8 questions ; au moins une par série de la partie."),
 # ---------- Partie 2 : Calculer un volume ----------
 dict(p=P2, g=G3, r=VO, t='Cours', m=[('6a770d04', 1, [0])], ecrire=[
  ("C7. Carte « le volume d'une pyramide » : aire de la base × hauteur ÷ 3, le tiers du prisme de même base et de même hauteur ; toutes les longueurs dans la même unité — 4-029", 0),
  ("C8. Vrai ou faux, 4 var. : « même aire de base et même hauteur, donc même volume, quelle que soit la forme de la base » (vrai) ; « la hauteur double, le volume double » (vrai) ; « le côté de la base carrée double, le volume double » (faux : × 4) ; « h est la hauteur d'une face latérale » (faux) — 4-029", 2)],
  note="1 carte + 3 questions : la formule (6a770d04 v0) va en Cours."),
 dict(p=P2, g=G3, r=VO, t='Méthodes', m=[], ecrire=[
  ("M2. Avec le volume d'une pyramide, 3 var. : étapes à ranger (mêmes unités → aire de la base → multiplier cette aire par la hauteur → diviser ce produit par 3) ; choix : la longueur à prendre pour hauteur sur une pyramide dessinée ; choix : le calcul de la hauteur quand on connaît le volume et l'aire de la base (3 × V ÷ B) — 4-029", 3)],
  note="3 questions, sans calcul."),
 dict(p=P2, g=G3, r=VO, t='Applications', m=[('6a770d04', 7, [1, 2, 3, 4, 5, 6, 7])], ecrire=[
  ("A2. Retrouver une longueur d'une pyramide, 2 var. : la hauteur, connaissant volume et aire de la base ; le côté de la base carrée, connaissant volume et hauteur — 4-029", 2)],
  note="9 questions : bases carrée, rectangle, triangle, le tiers du pavé, une conversion ; puis la formule à l'envers, que rien ne demande (A2, neuf)."),
 dict(p=P2, g=G3, r=VO, t='Problèmes', m=[('58f04074', 1, [6])], ecrire=[
  ("P1. Problème : du Louvre au toit en pointe, 3 var. : volume de la pyramide du Louvre (base carrée d'environ 35 m de côté, hauteur 21,6 m) ; tour formée d'un pavé et d'un toit en pyramide, volume total ; pyramide dont on connaît une arête latérale et la demi-diagonale de la base : hauteur par Pythagore, puis volume — 4-029", 3)],
  note="4 questions : l'arête latérale par Pythagore (58f04074 v6, laissé de côté au chapitre 7 pour celui-ci), puis trois situations. Le Louvre est le prolongement cité par le BO."),
 dict(p=P2, g=G4, r=VO, t='Cours', m=[('35002b15', 1, [0])], ecrire=[
  ("C9. Carte « le volume d'un cône » : π × r² × h ÷ 3, le tiers du cylindre de même base et de même hauteur ; h est la hauteur, pas la génératrice ; valeur exacte avec π, valeur approchée à la calculatrice — 4-076", 0),
  ("C10. Vrai ou faux, 4 var. : « il faut trois cônes pour remplir le cylindre de même base et de même hauteur » (vrai) ; « le rayon double, le volume est multiplié par 4 » (vrai) ; « h est la longueur de la génératrice » (faux) ; « rayon 3 cm, hauteur 5 cm : 45π cm³ » (faux : 15π) — 4-076", 2)],
  note="1 carte + 3 questions."),
 dict(p=P2, g=G4, r=VO, t='Méthodes', m=[], ecrire=[
  ("M3. Avec le volume d'un cône, 3 var. : étapes à ranger quand le diamètre est donné (rayon → aire du disque → multiplier cette aire par la hauteur → diviser ce produit par 3) ; choix : on connaît le rayon et la génératrice, que chercher d'abord (la hauteur, par Pythagore) ; choix : le calcul de la hauteur quand on connaît le volume et le rayon — 4-076", 3)],
  note="3 questions, sans calcul."),
 dict(p=P2, g=G4, r=VO, t='Applications', m=[('35002b15', 6, [1, 2, 3, 4, 5, 6])], ecrire=[
  ("A3. Retrouver une longueur d'un cône, 2 var. : la hauteur, connaissant le volume exact (kπ) et le rayon ; le rayon, connaissant le volume exact et la hauteur — 4-076", 2)],
  note="8 questions : valeur exacte, valeur approchée, diamètre, le tiers du cylindre, conversions ; puis la formule à l'envers (A3, neuf)."),
 dict(p=P2, g=G4, r=VO, t='Problèmes', m=[('58f04074', 1, [5])], ecrire=[
  ("P2. Problème : cornets, sabliers et tas de sable, 3 var. : contenance d'un cornet en mL, diamètre et hauteur en cm ; durée d'un sablier, volume de sable et débit donnés ; tas de sable dont on connaît le rayon et la génératrice : hauteur par Pythagore, puis volume — 4-076", 3)],
  note="4 questions : la génératrice par Pythagore (58f04074 v5), puis trois situations."),
 dict(p=P2, g=None, r=VO, t='Bilan',
  m=[('6a770d04', 2, [1, 2, 3, 4, 5, 6, 7]), ('35002b15', 2, [1, 2, 3, 4, 5, 6]), ('58f04074', 1, [5, 6])],
  ecrire=[("C8", 1), ("M2", 1), ("A2", 1), ("P1", 1), ("C10", 1), ("M3", 1), ("A3", 1), ("P2", 1)],
  note="5 de l'existant + 8 neufs → 13 questions ; au moins une par série de la partie."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["5"]).
PREPARATION = [
 dict(titre="Solides, aire du disque et volumes de 5e",
  m=[('a8732c13', 0), ('b9a77de1', 0), ('2fbb68a4', 0), ('55ac0791', 0), ('9cc1336b', 1, [0]), ('8db109a5', 1, [1]), ('9dea9199', 1, [1]), ('47971d3d', 1, [0]), ('355bd41a', 1, [4, 6])],
  note="4 cartes de Cours de 5e (perspective cavalière ; patron ; aire du disque ; volume du prisme droit) + 5 questions de 5e : reconnaître un prisme ou un cylindre, aire exacte d'un disque de diamètre donné, volume d'un prisme à base triangulaire, volume exact d'un cylindre, cm³ en mL ou en L."),
]

# Modèles publiés repris sans erreur prévue : erreurs prévues ajoutées dans le lot (numéros depuis 0).
COMPLETER = {
 '0ea43bcd': "v3 (faces : la base oubliée ; comme un prisme, n + 2 ; 2n — arêtes : n ; n + 1 ; 3n, comme un prisme — sommets : le sommet oublié ; 2n, comme un prisme ; n + 2)",
 '235df57a': "v4 (longueur du rectangle : le diamètre ; π × rayon ; l'aire du disque) ; v5 (dimensions de la face grise : la troisième dimension du pavé à la place de l'une des deux)",
 '6a770d04': "v2 et v4 (÷ 3 oublié ; ÷ 2 au lieu de ÷ 3 ; aire du triangle sans ÷ 2) ; v5 (volume du pavé recopié ; ÷ 2 ; × 3)",
 '35002b15': "v2 (÷ 3 oublié ; rayon non mis au carré ; π oublié) ; v4 (volume du cylindre recopié ; ÷ 2 ; × 3)",
}

ECARTES = {
 'Cycle 3 et CE : 964711ea, b423785d, c9d9d6d4, af2d7e03, b9c77a83, a73704d7…': "compter ou nommer sans plus : 0ea43bcd le reprend au niveau 4e",
 '58f04074 v0 à v4 (cube, pavé, cylindre)': "déjà dans les séries du chapitre 7 (Pythagore)",
 'a331ffc3 (5e, patron du cylindre et du prisme)': "déjà vu en 5e ; 235df57a v4 le reprend",
 '3e : 7bb95104, 87f79961…': "sections et boule : 3e",
 'Remplir un cône à mi-hauteur (1/8 du volume)': "effet d'une réduction sur un volume : 3e",
}

PLUS_LOIN = "Le BO ne liste ni démonstration ni algorithme pour ces points. Son seul prolongement (pyramide du Louvre, pyramides égyptiennes) est un contexte : il sert dans P1, sans série « Pour aller plus loin »."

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
    neufs = sum(1 for s in S for e in s['ecrire'] if '.' in e[0][:5])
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
 "Deux parties (Reconnaître et représenter ; Calculer un volume), un bilan chacune ? Recommandation : oui.",
 "Pythagore dans la pyramide et le cône (58f04074 v5, v6 ; une variation de P1 et de P2) rangé dans les Problèmes de volume, sans groupe à part ? Recommandation : oui.",
 "Préparation « Solides, aire du disque et volumes de 5e » (4 cartes et 5 questions de 5e), niveauxPreparation : [\"5\"] ? Recommandation : oui.",
 "Erreurs prévues de 0ea43bcd (v3), 235df57a (v4, v5), 6a770d04 (v2, v4, v5) et 35002b15 (v2, v4), dans le même lot ? Recommandation : oui.",
]

if __name__ == '__main__':
    if '--total' in sys.argv:
        total()
        sys.exit(0)
    o = ["<h2>Découpage et composition</h2>",
         "<p>Chapitre 15 de 4e, le dernier ; 4 points : 4-027 (reconnaître pyramide et cône), 4-028 (représentations des solides), 4-029 (volume d'une pyramide), 4-076 (volume d'un cône). "
         "Rangements lus en base : 4-027 sous Solides › « propriétés » ; 4-028 sous Solides › « perspective cavalière » ; 4-029 et 4-076 sous Volumes › « pyramide et cône ». Titres : <i>4e · &lt;groupe&gt; · &lt;type&gt;</i> ; bilans : <i>4e · &lt;partie&gt; · Bilan</i>.</p>",
         "<style>.compo{border-collapse:collapse;width:100%}.compo th,.compo td{border:1px solid var(--line);padding:6px 8px;vertical-align:top;text-align:left}.compo ul{margin:0;padding-left:1.1em}.compo tr:first-child{display:none}.compo,.compo tbody,.compo tr,.compo td{display:block;width:auto}.compo tr{border:1px solid var(--line);margin:0 0 12px;padding:8px}.compo td{border:0;padding:3px 0;overflow-wrap:anywhere}.compo td:nth-child(2),.compo td:nth-child(4){font-weight:700}</style>",
         "<table class='compo'><tr><th>Partie</th><th>Groupe</th><th>Notion</th><th>Type</th><th>Modèles publiés</th><th>À écrire</th><th>Recommandation</th></tr>"]
    for s in S:
        ecr = [e[0] + (f" ×{e[1]}" if e[1] and '.' not in e[0][:5] else '') for e in s['ecrire']]
        o.append("<tr>" + "".join(f"<td>{c}</td>" for c in [
            html.escape(s['p']), html.escape(s['g'] or '—'), html.escape(s['r']), s['t'], mods(s['m']) or '—',
            "<ul>" + "".join(li(x) for x in ecr) + "</ul>" if ecr else '—', html.escape(s['note'])]) + "</tr>")
    o.append("</table><h3>Préparation (niveau 5)</h3><ul>")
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
