# Découpage et composition des séries de « Calculer une longueur dans un triangle rectangle : le théorème de Pythagore » (4e)
# m = (id8, quantité[, variations]) ; « ecrire » = modèles à écrire (id provisoire, quantité ; 0 = carte) ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Sortie : l'introduction HTML de la page à cocher (python3 <ce fichier> > intro.html) ;
# `python3 <ce fichier> --total` : nombre de questions par série et total (jamais compté à la main).
import html
import sys

P1 = 'Racine carrée'
P2 = 'Théorème de Pythagore'
DEF = 'définition'
CL = 'calcul de longueurs'
REC = 'réciproque'
S = [
 # ---------- Partie 1 : Racine carrée ----------
 dict(p=P1, g="Racine carrée d'un nombre", r=DEF, t='Cours', m=[], ecrire=[
  ("C1. Carte « la racine carrée » : pour a positif, √a est le nombre positif dont le carré vaut a (√25 = 5 car 5² = 25 et 5 > 0) ; √a n'existe pas si a est négatif ; (√a)² = a ; √(a²) = a pour a positif ; le côté d'un carré d'aire a mesure √a ; √a se lit à la calculatrice, souvent arrondie ; pour encadrer √n entre deux entiers, on cherche les deux carrés qui entourent n (25 < 30 < 36, donc 5 < √30 < 6) — 4-019", 0),
  ("C2. Vrai ou faux, 4 var. : √(−a) n'existe pas (vrai) ; √(k²) vaut k ou −k (faux : k seulement, positif) ; √(2k) = k (faux : la racine n'est pas la moitié) ; (√a)² = a (vrai) ; nombres tirés — 4-019", 4)],
  note="1 carte + 4 questions : la définition (positif, carré), l'existence, le piège de la moitié."),
 dict(p=P1, g="Racine carrée d'un nombre", r=DEF, t='Méthodes', m=[], ecrire=[
  ("M1. Choix simple, 3 var., sans calcul : « Pour calculer √((−k)²), on… » → calcule d'abord (−k)² = k², puis sa racine : k (pièges : répond −k ; dit qu'elle n'existe pas ; calcule √(−k) d'abord) ; « Pour savoir si √x existe, on regarde… » → le signe du nombre sous la racine (pièges : le signe du résultat ; si x est un carré parfait ; si x est entier) ; « Un carré a une aire de a cm². Pour trouver son côté, on calcule… » → √a (pièges : a ÷ 4 ; a ÷ 2 ; a²) ; nombres tirés — 4-019", 3)],
  note="3 questions, sans calcul : l'ordre carré puis racine, l'existence, le côté d'un carré."),
 dict(p=P1, g="Racine carrée d'un nombre", r=DEF, t='Applications', m=[('99f5a54a', 1, [0]), ('ce6c3465', 2, [0, 1]), ('4df558f0', 2, [1, 2]), ('ee4e4979', 3, [0, 1, 2, 3, 4, 5, 6, 7])], ecrire=[],
  note="8 questions : √ d'un carré parfait (99f5a54a), (√a)² et √a × √a (ce6c3465), √(a²) et √((−a)²) (4df558f0 v1, v2 ; v0 et v3 redisent ce6c3465), la racine existe-t-elle ? (ee4e4979, 3 tirages parmi 8)."),
 dict(p=P1, g='Encadrer une racine carrée', r=DEF, t='Méthodes', m=[], ecrire=[
  ("M2. Choix simple, 2 var., sans calcul : « Pour encadrer √n entre deux entiers consécutifs, on… » → cherche les deux carrés parfaits consécutifs qui entourent n (pièges : divise n par 2 ; prend n − 1 et n + 1 ; arrondit n à la dizaine) ; « On sait que m² < n < (m + 1)². Donc… » → m < √n < m + 1 (pièges : m² < √n < (m + 1)² ; √n est entre n − 1 et n + 1 ; √n = m) ; nombres tirés — 4-020", 2)],
  note="2 questions, sans calcul : chercher les carrés qui entourent, et ce qu'on en conclut."),
 dict(p=P1, g='Encadrer une racine carrée', r=DEF, t='Applications', m=[('207d451a', 3, [0, 1, 2])], ecrire=[],
  note="3 questions (207d451a, 4-020) : compléter l'encadrement, le côté d'un carré d'aire donnée, le choix de l'encadrement. Trois questions qui comptent ; rien d'autre de publié sur ce point."),
 dict(p=P1, g=None, r=DEF, t='Bilan',
  m=[('99f5a54a', 1, [0]), ('ce6c3465', 1, [0, 1]), ('4df558f0', 1, [1, 2]), ('ee4e4979', 2, [0, 1, 2, 3, 4, 5, 6, 7]), ('207d451a', 2, [0, 1, 2])],
  ecrire=[("C2", 1), ("M1", 1), ("M2", 1)],
  note="7 de l'existant + 3 neufs → 10 questions ; au moins une par série de la partie ; bilan rangé sous « définition » (les deux groupes y sont)."),
 # ---------- Partie 2 : Théorème de Pythagore ----------
 dict(p=P2, g='Calculer une longueur avec Pythagore', r=CL, t='Cours', m=[('22d947f4', 1, [0])], ecrire=[
  ("C3. Carte « le théorème de Pythagore » : dans un triangle rectangle, l'hypoténuse est le côté opposé à l'angle droit, le plus long ; si ABC est rectangle en A, alors BC² = AB² + AC² ; pour l'hypoténuse on ajoute les carrés puis on prend la racine ; pour un côté de l'angle droit on soustrait (AB² = BC² − AC²) ; la valeur exacte s'écrit √…, la valeur approchée s'arrondit — 4-034", 0),
  ("C4. Vrai ou faux, 4 var. : l'hypoténuse est le côté opposé à l'angle droit (vrai) ; si ABC est rectangle en A, BC = AB + AC (faux : les carrés) ; l'hypoténuse est le plus long côté (vrai) ; l'égalité de Pythagore s'écrit dans n'importe quel triangle (faux : seulement s'il est rectangle) ; lettres tirées — 4-034", 4)],
  note="1 carte + 5 questions : quelle égalité (22d947f4 v0, un « À savoir » à choix : il va en Cours), l'hypoténuse, les carrés, la condition « rectangle »."),
 dict(p=P2, g='Calculer une longueur avec Pythagore', r=CL, t='Méthodes', m=[], ecrire=[
  ("M3. Choix simple, 3 var., sans calcul : « ABC est rectangle en A ; on connaît AB et AC. Pour calculer BC, on calcule… » → √(AB² + AC²) (pièges : AB + AC ; √(AB² − AC²) ; AB² + AC²) ; « … on connaît BC et AB. Pour calculer AC… » → √(BC² − AB²) (pièges : √(BC² + AB²) ; BC − AB ; √(AB² − BC²)) ; « Avant d'écrire l'égalité de Pythagore, on repère… » → l'hypoténuse, le côté opposé à l'angle droit (pièges : le plus petit côté ; le côté dont on cherche la longueur ; le côté horizontal) ; lettres tirées — 4-034", 3)],
  note="3 questions, sans calcul : ajouter ou soustraire les carrés, repérer l'hypoténuse."),
 dict(p=P2, g='Calculer une longueur avec Pythagore', r=CL, t='Applications', m=[('22d947f4', 5, [1, 2, 3, 4, 5])], ecrire=[],
  note="5 questions (22d947f4, 4-034) : l'hypoténuse, un côté de l'angle droit, chacun arrondi au dixième, puis la valeur exacte en √. Écartées v9 et v10 : racine carrée simplifiée (√12 = 2√3), hors du programme de 4e."),
 dict(p=P2, g='Calculer une longueur avec Pythagore', r=CL, t='Problèmes', m=[('22d947f4', 3, [6, 7, 8]), ('58f04074', 3, [0, 1, 2, 3, 4])], ecrire=[
  ("P1. Problèmes en situation, 3 var., réponse arrondie au dixième : une échelle de longueur L posée à d du pied d'un mur, à quelle hauteur touche-t-elle le mur ? ; un terrain rectangulaire de a m sur b m, longueur du chemin en diagonale ; un câble tendu du haut d'un mât de h m à un piquet à d m du pied ; trois erreurs prévues par case (somme des longueurs ; carrés ajoutés au lieu de soustraits ; racine oubliée) — 4-034", 3)],
  note="9 questions : trouver le triangle rectangle dans une figure (losange, rectangle, triangle équilatéral : 22d947f4 v6–v8), dans un solide (cube, pavé, cylindre : 58f04074 v0–v4 ; v5 cône et v6 pyramide écartées, chapitre 15), dans une situation (P1, neuf : rien de publié en contexte concret)."),
 dict(p=P2, g='Réciproque et contraposée', r=REC, t='Cours', m=[('03f891f6', 1, [3])], ecrire=[
  ("C5. Carte « réciproque et contraposée » : [BC] est le plus long côté ; si BC² = AB² + AC², alors ABC est rectangle en A (réciproque) ; si BC² ≠ AB² + AC², alors ABC n'est pas rectangle (contraposée) ; on calcule séparément BC² et AB² + AC², puis on compare ; la contraposée d'une propriété vraie est toujours vraie, sa réciproque pas forcément — 4-072", 0),
  ("C6. Vrai ou faux, 3 var. : si BC² = AB² + AC², le triangle est rectangle en A (vrai) ; si BC² ≠ AB² + AC² avec [BC] le plus long, il peut quand même être rectangle (faux) ; le triangle est rectangle en le sommet opposé au plus long côté (vrai) ; nombres tirés — 4-072", 3)],
  note="1 carte + 4 questions : réciproque, contraposée, le sommet de l'angle droit ; 03f891f6 v3 (la contraposée d'une propriété vraie est toujours vraie, 4-035)."),
 dict(p=P2, g='Réciproque et contraposée', r=REC, t='Méthodes', m=[('5e85f283', 2, [1, 2])], ecrire=[
  ("M4. Choix simple, 3 var., sans calcul : « Pour savoir si un triangle de côtés a, b, c est rectangle, on compare… » → le carré du plus long côté et la somme des carrés des deux autres (pièges : le plus long côté et la somme des deux autres ; les carrés de deux côtés pris au hasard ; les trois carrés entre eux deux à deux) ; « On veut calculer une longueur dans un triangle dont on sait qu'il est rectangle. On utilise… » → le théorème de Pythagore (pièges : la réciproque ; la contraposée ; un encadrement) ; « On veut prouver qu'un triangle n'est pas rectangle. On utilise… » → la contraposée (pièges : la réciproque ; le théorème ; une mesure au rapporteur) ; nombres tirés — 4-072", 3)],
  note="5 questions, sans calcul : quel théorème pour conclure (5e85f283 v1, v2), puis M4 : quoi comparer, quel théorème selon le but."),
 dict(p=P2, g='Réciproque et contraposée', r=REC, t='Applications', m=[('5e85f283', 2, [0]), ('03f891f6', 3, [0, 1, 2])], ecrire=[
  ("R1. Tester un triangle, 3 var. : trois longueurs données (entières, décimales, dans le désordre) ; cases : carré du plus long côté = ?, somme des carrés des deux autres = ?, puis choix « rectangle / pas rectangle » ; trois erreurs prévues par case numérique (carré pris pour le double ; mauvais côté mis seul ; les trois carrés ajoutés) — 4-072", 3)],
  note="8 questions : est-il rectangle ? (5e85f283 v0, deux tirages), le calcul en deux cases puis la conclusion (R1, neuf : 5e85f283 v0 ne demande que la conclusion), réciproque et contraposée de propriétés quelconques (03f891f6 v0–v2, 4-035)."),
 dict(p=P2, g='Tester un triangle avec un programme', r='instructions conditionnelles', t='Algorithmes', m=[('8b6f9e98', 3, [0, 1, 2, 3, 4]), ('81ab97a2', 2, [0, 1, 2])], ecrire=[
  ("A1. Programme qui dit si un triangle est rectangle (blocs, 2 var., choix) : « demander a, b, c (c le plus long) ; si a × a + b × b = c × c alors dire « rectangle » sinon dire « pas rectangle » » : que dit le lutin pour (3 ; 4 ; 5) ou (4 ; 5 ; 6) ? ; quelle condition écrire à la place de ??? (pièges : a + b = c ; a × a + b × b = c ; c × c + a × a = b × b) — 4-066", 2)],
  note="7 questions, du point 4-066 (écrire des instructions conditionnelles) : faire tourner un programme avec « si … sinon » (8b6f9e98), en écrire un (81ab97a2), puis le test de la réciproque en programme (A1, neuf, comme le prévoit le journal d'année). Hors bilan."),
 dict(p=P2, g=None, r='Théorème de Pythagore', t='Bilan',
  m=[('22d947f4', 3, [1, 2, 3, 4, 5, 6, 7, 8]), ('58f04074', 1, [0, 1, 2, 3, 4]), ('5e85f283', 2, [0, 1, 2]), ('03f891f6', 1, [0, 1, 2, 3])],
  ecrire=[("C4", 1), ("M3", 1), ("P1", 1), ("C6", 1), ("M4", 1), ("R1", 1)],
  note="7 de l'existant + 6 neufs → 13 questions ; au moins une par série de la partie, sauf Algorithmes (aucun programme dans un bilan) ; bilan rangé sous « Théorème de Pythagore », nœud commun de « calcul de longueurs » et « réciproque »."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["5", "6"]).
PREPARATION = [
 dict(titre="Carrés, aire du carré et arrondis",
  m=[('1cc0d48a', 0), ('37a02ba4', 0, [0]), ('be35cd63', 2, [0]), ('9f33998e', 1, [1]), ('e75cb1a3', 2, [1, 3])],
  note="2 cartes de Cours de 6e (aire du carré et du rectangle ; arrondir au dixième) + 5 questions : les carrés de 0 à 12 (be35cd63, 5e, automatisme du BO), le côté d'un carré d'aire donnée en cm² (9f33998e v1, 6e), arrondir au dixième (e75cb1a3 v1, v3, 6e)."),
]

# Modèles publiés repris sans erreur prévue : erreurs prévues ajoutées dans le lot (numéros depuis 0).
COMPLETER = {
 '22d947f4': "v1 (hypoténuse entière : AB + AC ; AB² + AC² sans racine ; √(AC² − AB²)) ; v2 (côté entier : BC − AC ; √(BC² + AC²) ; BC² − AC² sans racine) ; v5 (valeur exacte : √(AB + AC) ; AB + AC ; √(AC² − AB²)) — v0 est un choix",
 '207d451a': "v1 (côté d'un carré d'aire n, encadrement : n ÷ 4 encadré ; m − 1 et m ; m + 1 et m + 2) — v2 est un choix",
 '4df558f0': "v1, v2 (√(a²) et √((−a)²) : −a ; a² ; « n'existe pas » non saisissable, donc 2a ou a ÷ 2) — v0 et v3 non retenues",
 '8b6f9e98': "v1, v2, v3 (mauvaise branche prise ; les deux branches appliquées ; nombre saisi recopié) — v0 et v4 sont des choix",
}

ECARTES = {
 '22d947f4 v9, v10': "racine carrée simplifiée (« un entier si c'est possible, sinon une racine simplifiée ») : hors du programme de 4e",
 '58f04074 v5, v6': "cône et pyramide : chapitre 15 (pyramides et cônes), en fin d'année",
 '4df558f0 v0, v3': "(√a)² et √a × √a : ce6c3465 les pose déjà, avec ses erreurs prévues",
 '70449b92 (3e)': "problèmes de racine carrée (côté d'un carré, valeur exacte) : niveau suivant ; 207d451a v1 en tient lieu",
 'a81d1cdc (3e)': "Pythagore ou trigonométrie : niveau suivant",
 '6c9c9649, c3db6174, 78c8b506 (4e)': "conditions (4-065) : déjà dans « Tester un signe · Algorithmes » du chapitre 1",
}

PLUS_LOIN = "Le BO ne liste aucune démonstration pour ces points (ni Démonstrations, ni « Pour aller plus loin ») ; ses prolongements (√2 n'est pas décimal, repères historiques) ne sont pas des approfondissements. Une série Algorithmes, car le point 4-066 (écrire des instructions conditionnelles) est rattaché au chapitre."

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


if __name__ == '__main__':
    if '--total' in sys.argv:
        total()
        sys.exit(0)
    o = ["<h2>Découpage et composition</h2>",
         "<p>Chapitre 7 de 4e, 6 points : 4-019 (définition de la racine carrée), 4-020 (encadrer une racine carrée), 4-034 (théorème de Pythagore), 4-072 (réciproque et contraposée), 4-035 (logique : réciproque et contraposée), 4-066 (instructions conditionnelles, algorithmique). "
         "Deux parties, parce que la racine carrée (Nombres et calculs › Racines carrées › définition) et Pythagore (Géométrie › Théorème de Pythagore) n'ont aucun nœud commun : un bilan commun serait sans notion. Racine carrée d'abord : Pythagore s'en sert. Chaque groupe est rangé sous le nœud de ses points, avec un nom de groupe ; la série Algorithmes est sous « instructions conditionnelles ». Titres : <i>4e · &lt;groupe&gt; · &lt;type&gt;</i> ; bilans : <i>4e · &lt;partie&gt; · Bilan</i>.</p>",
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
    o.append(f"</ul><p>{html.escape(PLUS_LOIN)}</p><h2>Les modèles publiés retenus</h2>")
    print("\n".join(o))
