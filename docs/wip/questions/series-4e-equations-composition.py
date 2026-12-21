# Découpage et composition des séries de « Trouver l'inconnue : les équations du premier degré » (4e)
# m = (id8, quantité[, variations]) ; « ecrire » = modèles à écrire (id provisoire, quantité ; 0 = carte) ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Sortie : l'introduction HTML de la page à cocher (python3 <ce fichier> > intro.html) ;
# `python3 <ce fichier> --total` : nombre de questions par série et total (jamais compté à la main).
import html
import sys

P1 = 'Résoudre une équation'
P2 = 'Mettre en équation et conjecturer'
EQ = 'Équations : premier degré'
AXB = 'ax + b = c'
AXBC = 'ax + b = cx + d'
S = [
 # ---------- Partie 1 : Résoudre une équation ----------
 dict(p=P1, g="Solution d'une équation", r=EQ, t='Cours', m=[], ecrire=[
  ("C1. Carte « équation et solution » : une équation est une égalité où figure une inconnue, notée $x$ ; elle a deux membres ; une solution est un nombre qui, mis à la place de $x$, rend l'égalité vraie ; pour tester un nombre, on le remplace dans chaque membre (entre parenthèses s'il est négatif), on calcule chaque membre séparément, on compare ; un exemple : 3 est solution de 2x + 1 = 7 — 4-024", 0),
  ("C2. Vrai ou faux, 3 var. : 3 est solution de 2x + 1 = 7 (vrai) ; pour tester un nombre, il suffit de calculer le membre de gauche (faux : on calcule les deux membres) ; −2 est solution de x × x = 4 (vrai) — 4-024", 3)],
  note="1 carte + 3 questions : ce qu'est une solution, et comment la tester (automatisme du BO de 4e : « tester si un nombre vérifie une égalité »). Aucun Cours d'équation publié en 4e ni en 5e."),
 dict(p=P1, g="Solution d'une équation", r=EQ, t='Applications', m=[('fd20acd6', 2, [0, 1])], ecrire=[
  ("A1. Choix simple, 2 var. : « Parmi ces nombres, lequel est solution de 3x − 4 = 2x + 1 ? » (v0 : ax + b = c ; v1 : ax + b = cx + d), quatre nombres tirés, dont un seul solution (pièges : l'opposé de la solution ; la solution de l'équation avec un signe changé ; le nombre qui rend vrai un seul membre) — 4-024", 2)],
  note="4 questions : calculer les deux membres puis conclure, avec ax + b = cx + d et avec x² (fd20acd6, de 3e, déjà rangé sous « Équations : premier degré », trois erreurs prévues par case) ; A1 : choisir la solution parmi quatre nombres."),
 dict(p=P1, g='Équations en une étape', r=AXB, t='Cours', m=[], ecrire=[
  ("C3. Carte « une opération pour trouver x » : on garde l'égalité vraie en faisant la même opération sur les deux membres ; x + b = c → on soustrait b ; x − b = c → on ajoute b ; ax = c → on divise par a (a ≠ 0), la solution est c/a, entière ou non ; x/a = c → on multiplie par a ; on vérifie en remplaçant — 4-024", 0),
  ("C4. Vrai ou faux, 3 var. : pour résoudre x + 5 = 2, on ajoute 5 aux deux membres (faux) ; diviser les deux membres par un même nombre non nul garde les mêmes solutions (vrai) ; 3x = 7 n'a pas de solution car 7 n'est pas un multiple de 3 (faux : x = 7/3) — 4-024", 3)],
  note="1 carte + 3 questions : la même opération sur les deux membres, et la solution en fraction (automatismes du BO de 4e : ax = c et x + b = c)."),
 dict(p=P1, g='Équations en une étape', r=AXB, t='Méthodes', m=[], ecrire=[
  ("M1. Choix simple, 4 var., sans calcul : « Pour trouver x, on… » ; x + 7 = 3 → soustrait 7 aux deux membres (pièges : ajoute 7 ; soustrait 3 ; divise par 7) ; −4x = 12 → divise les deux membres par −4 (pièges : par 4 ; ajoute 4 ; soustrait 12) ; x/5 = 2 → multiplie les deux membres par 5 (pièges : divise par 5 ; soustrait 5 ; multiplie le seul membre de gauche) ; 9 − x = 4 → soustrait 9 puis prend l'opposé (pièges : soustrait 4 ; divise par 9 ; ajoute 9) ; nombres tirés — 4-024", 4)],
  note="4 questions, sans calcul : quelle opération pour chaque forme."),
 dict(p=P1, g='Équations en une étape', r=AXB, t='Applications', m=[('53b5e68d', 2, [0, 1, 2, 3]), ('6a60ed10', 1, [0, 1]), ('4466d293', 1, [0, 1]), ('d80e2e02', 1, [0, 1])], ecrire=[],
  note="5 questions : ax = b à solution entière, relatifs compris (53b5e68d), à solution en fraction (6a60ed10), x/a = b (4466d293), a − x = b (d80e2e02). Quatre publiés de 4e sans erreur prévue : complétés dans le lot."),
 dict(p=P1, g='Résoudre ax + b = c', r=AXB, t='Cours', m=[], ecrire=[
  ("C5. Carte « résoudre ax + b = c » : deux étapes ; on enlève b des deux membres (ax = c − b), puis on divise les deux membres par a ; exemple : 3x + 5 = 17, 3x = 12, x = 4 ; on vérifie : 3 × 4 + 5 = 17 ; avec un a négatif, le signe compte : −2x = 6 donne x = −3 — 4-024", 0),
  ("C6. Vrai ou faux, 3 var. : pour résoudre 3x + 5 = 17, on soustrait 5 au seul membre de gauche (faux) ; la solution de 2x + 3 = 4 est 1/2 (vrai) ; −2x = 6 donne x = 3 (faux) — 4-024", 3)],
  note="1 carte + 3 questions : les deux étapes, le signe de a, une solution en fraction."),
 dict(p=P1, g='Résoudre ax + b = c', r=AXB, t='Méthodes', m=[], ecrire=[
  ("M2. Choix simple, 3 var., sans calcul : « Quelle est la première étape ? » ; 4x − 3 = 9 → ajouter 3 aux deux membres (pièges : soustraire 3 ; diviser par 4 le seul x ; soustraire 9) ; 7 − 2x = 1 → soustraire 7 aux deux membres (pièges : ajouter 7 ; diviser par 2 ; soustraire 1) ; x/3 + 2 = 5 → soustraire 2 aux deux membres (pièges : multiplier par 3 le seul x ; diviser par 3 ; ajouter 2) ; nombres tirés — 4-024", 3),
  ("M3. Étapes à ranger, 2 var. (3x + 5 = 17 ; 7 − 2x = 1, nombres tirés) : soustraire b aux deux membres ; réduire (3x = 12) ; diviser les deux membres par a ; écrire la solution ; vérifier en remplaçant — 4-024", 2)],
  note="5 questions, sans calcul : la première étape, puis l'ordre des étapes."),
 dict(p=P1, g='Résoudre ax + b = c', r=AXB, t='Applications', m=[('c81c5852', 3, [0, 1, 3]), ('dcf060e6', 3, [0, 1, 2, 3, 4, 5, 6, 7])], ecrire=[],
  note="6 questions : ax + b = c (c81c5852 v0, v1, trois erreurs prévues), ax/b = c (v3) ; ax + b = 0 sous huit écritures, signes compris (dcf060e6, sans erreur prévue : complété dans le lot). c81c5852 v2 (x/u = v) laissé : il double 4466d293."),
 dict(p=P1, g='Résoudre ax + b = cx + d', r=AXBC, t='Cours', m=[], ecrire=[
  ("C7. Carte « résoudre ax + b = cx + d » : on regroupe les x dans un membre en soustrayant cx aux deux membres (ax − cx + b = d), puis on se ramène à ax + b = c ; avec des parenthèses, on développe d'abord ; exemple : 5x − 2 = 3x + 8, 2x − 2 = 8, 2x = 10, x = 5 ; on vérifie dans les deux membres : 23 = 23 — 4-025", 0),
  ("C8. Vrai ou faux, 3 var. : dans 5x − 2 = 3x + 8, soustraire 3x aux deux membres donne 2x − 2 = 8 (vrai) ; on peut faire passer 3x dans l'autre membre sans changer son signe (faux) ; pour 2(x + 3) = x + 1, on commence par développer 2(x + 3) (vrai) — 4-025", 3)],
  note="1 carte + 3 questions : regrouper les x, le signe, développer d'abord."),
 dict(p=P1, g='Résoudre ax + b = cx + d', r=AXBC, t='Méthodes', m=[], ecrire=[
  ("M4. Choix simple, 3 var., sans calcul : « Quelle est la première étape ? » ; 5x − 2 = 3x + 8 → soustraire 3x aux deux membres (pièges : diviser par 5 ; soustraire 5x au seul membre de gauche ; ajouter 3x) ; 3(x − 1) = 2x + 4 → développer 3(x − 1) (pièges : diviser par 2 ; ajouter 1 ; soustraire 3) ; 4 − x = 2x + 7 → ajouter x aux deux membres (pièges : soustraire x ; diviser par 2 ; soustraire 7 au seul membre de droite) — 4-025", 3),
  ("M5. Étapes à ranger, 2 var. (5x − 2 = 3x + 8 ; 3(x − 1) = 2x + 4, nombres tirés) : (développer) ; regrouper les x dans un membre ; regrouper les nombres dans l'autre ; diviser par le coefficient de x ; vérifier dans les deux membres — 4-025", 2)],
  note="5 questions, sans calcul : la première étape, puis l'ordre des étapes."),
 dict(p=P1, g='Résoudre ax + b = cx + d', r=AXBC, t='Applications', m=[('779ee55a', 3, [0, 1, 2]), ('8c173562', 1, [0])], ecrire=[],
  note="4 questions : ax + b = cx + d, avec k(ax + b), avec k − (ax + b) (779ee55a, trois erreurs prévues) ; une de plus à solution entière (8c173562, sans erreur prévue : complété dans le lot)."),
 dict(p=P1, g=None, r=EQ, t='Bilan',
  m=[('fd20acd6', 1, [0, 1]), ('53b5e68d', 1, [0, 1, 2, 3]), ('6a60ed10', 1, [0, 1]), ('c81c5852', 2, [0, 1, 3]), ('dcf060e6', 1, [0, 1, 2, 3, 4, 5, 6, 7]), ('779ee55a', 2, [0, 1, 2])],
  ecrire=[("C2", 1), ("C4", 1), ("M1", 1), ("C6", 1), ("M2", 1), ("C8", 1), ("M4", 1)],
  note="8 de l'existant + 7 neufs → 15 questions ; au moins une par série de la partie ; rangé sous « Équations : premier degré », nœud commun de « ax + b = c » et « ax + b = cx + d »."),
 # ---------- Partie 2 : Mettre en équation et conjecturer ----------
 dict(p=P2, g='Mettre en équation', r=AXBC, t='Cours', m=[], ecrire=[
  ("C9. Carte « mettre un problème en équation » : choisir l'inconnue et dire ce qu'elle représente (« x est le nombre de séances ») ; exprimer les quantités de l'énoncé en fonction de x ; écrire l'équation qui traduit l'énoncé ; la résoudre ; vérifier que la solution convient (dans l'énoncé, pas seulement dans l'équation) ; conclure par une phrase — 4-071", 0),
  ("C10. Vrai ou faux, 3 var. : il faut dire ce que représente x (vrai) ; si l'équation donne x = 7,5 pour un nombre de séances, c'est la réponse (faux : la solution ne convient pas au problème) ; on vérifie la réponse dans l'énoncé (vrai) — 4-071", 3)],
  note="1 carte + 3 questions : les étapes, et la solution qui doit convenir au problème."),
 dict(p=P2, g='Mettre en équation', r=AXBC, t='Méthodes', m=[('5e2db3d1', 2, [0, 2])], ecrire=[
  ("M6. Étapes à ranger, 1 var. (tarifs de cinéma, nombres tirés) : choisir l'inconnue ; exprimer chaque tarif en fonction de x ; écrire l'équation ; la résoudre ; vérifier ; conclure par une phrase — 4-071", 1),
  ("M7. Choix simple, 2 var., sans calcul : exprimer une quantité en fonction de x ; « la longueur dépasse la largeur de 3 cm ; x est la largeur ; la longueur est… » → x + 3 (pièges : 3x ; x − 3 ; 3) ; « un père a 40 ans ; dans x ans, il aura… » → 40 + x (pièges : 40x ; 40 − x ; x) — 4-071", 2)],
  note="5 questions, sans calcul : quelle équation traduit l'énoncé (5e2db3d1 v0, v2, choix), exprimer en fonction de x, l'ordre des étapes."),
 dict(p=P2, g='Mettre en équation', r=AXBC, t='Problèmes', m=[('5e2db3d1', 3, [1, 3, 4]), ('bf8a9d2d', 4, [0, 1, 2, 3, 4, 5])], ecrire=[],
  note="7 questions : tarifs, nombre pensé, cuves (5e2db3d1 v1, v3, v4, sans erreur prévue : complété dans le lot) ; âges, entiers consécutifs, paniers, roues, périmètres (bf8a9d2d, 4e et 3e, erreurs prévues)."),
 dict(p=P2, g='Conjecturer avec le tableur', r=EQ, t='Applications', m=[], ecrire=[
  ("T1. Lire un tableau de tableur, 2 var. : colonne A les valeurs de x (0 à 8), B = 3x + 5, C = 7x − 3 (nombres tirés) ; v0 : « pour quelle valeur de x les deux colonnes sont égales ? » (case x, solution entière) ; v1 : solution non entière, « la solution est entre ? et ? » (deux cases : les deux entiers qui l'encadrent, là où l'écart change de signe) ; trois erreurs prévues par case — 4-026", 2),
  ("T2. Choix simple, 2 var. : « x est dans la cellule A2. Quelle formule écrire en B2 pour calculer 3x + 5 ? » → =3*A2+5 (pièges : =3A2+5 ; =3*x+5 ; 3*A2+5 sans =) ; « … pour l'écart entre les deux membres ? » → =B2-C2 (pièges : =B2=C2 ; =B-C ; =C2+B2) — 4-026", 2)],
  note="4 questions : chercher la solution dans une feuille de calcul, exacte ou encadrée (approchée, comme le dit le BO), et écrire la formule. Une formule de tableur n'est pas un programme : gardée dans le bilan, comme au chapitre 9."),
 dict(p=P2, g='Chercher une solution par un programme', r=EQ, t='Algorithmes', m=[], ecrire=[
  ("AL1. Lire un programme (pseudo-code, comme les Algorithmes de 4e) : « x prend la valeur 0 ; répéter jusqu'à ce que 3 × x + 5 = 7 × x − 3 : x prend la valeur x + 1 ; dire x » ; 2 var. (« Qu'affiche le programme ? », case ; « Que cherche ce programme ? », choix : la solution entière de l'équation / la plus grande valeur / … ) — 4-026", 2),
  ("AL2. Compléter un programme, 2 var., choix : la condition d'arrêt (« répéter jusqu'à ce que … ») pour 2x + 9 = 5x ; le pas (0,1 au lieu de 1) pour une solution non entière — 4-026", 2)],
  note="4 questions : un programme qui essaie x = 0, 1, 2… jusqu'à l'égalité (BO : « à l'aide d'un algorithme »). Hors bilan (règle : pas d'algorithme dans un bilan)."),
 dict(p=P2, g=None, r=EQ, t='Bilan',
  m=[('5e2db3d1', 2, [0, 1, 2, 3, 4]), ('bf8a9d2d', 2, [0, 1, 2, 3, 4, 5])],
  ecrire=[("C10", 1), ("M6", 1), ("M7", 1), ("T1", 1), ("T2", 1)],
  note="4 de l'existant + 5 neufs → 9 questions ; sans les Algorithmes ; 5e2db3d1 en un seul item (choix et résolution), le schéma refuse un modèle deux fois dans une série."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["5"]).
PREPARATION = [
 dict(titre="Équations et égalités à trou de 5e",
  m=[('b5fb27b0', 2, [0, 1, 2, 3]), ('aca32223', 1, [0, 1]), ('1cd9dc60', 1, [0, 1, 2]), ('d4668b2d', 1, [0, 1, 2])],
  note="5 questions de 5e, sans Cours (le chapitre d'équations de 5e n'a pas de Cours publié) : x + a = b avec des relatifs (b5fb27b0), ax = b (aca32223), quelle équation traduit le problème (1cd9dc60, d4668b2d)."),
]

# Modèles publiés repris sans erreur prévue : erreurs prévues ajoutées dans le lot (numéros depuis 0).
COMPLETER = {
 '53b5e68d (4e)': "v0 à v3, ax = b entier (b − a ; a × b ; −b, le signe oublié)",
 '6a60ed10 (4e)': "v0, v1, ax = b en fraction (a/b renversée ; b − a ; le quotient arrondi à l'unité)",
 '4466d293 (4e)': "v0, v1, x/a = b (b/a ; b − a ; −ab, le signe changé)",
 'd80e2e02 (4e)': "v0, v1, a − x = b (a + b ; b − a ; −(a − b))",
 'dcf060e6 (4e)': "v0 à v7, ax + b = 0 (le signe de la solution changé ; a/b renversée ; −b − a)",
 '8c173562 (4e)': "v0, ax + b = cx + d (signe d'un des nombres changé ; (a − b)/(c + d) ; (a + b)/(c − d))",
 '5e2db3d1 (4e)': "v1, v3, v4, cases à écrire (signe changé en regroupant ; différence des nombres non divisée ; division par la somme des coefficients)",
 'b5fb27b0 (5e, Préparation)': "v0 à v3, x + a = b (b + a ; a − b ; −(b − a))",
 'aca32223 (5e, Préparation)': "v0, v1, ax = b (b − a ; a × b ; a/b)",
}

ECARTES = {
 'e32c95b0, 53834a24 (4e)': "doublons de dcf060e6 et de c81c5852 (mêmes énoncés, moins de variations, sans erreur prévue)",
 '0b6d749f, a5d4c3ee, 6bc8108f, 07a51f8f (4e)': "égalités à trou sur les relatifs (chapitre 1) et doublons de d80e2e02 et 4466d293 (un seul tirage, sans erreur prévue)",
 '2bdb3db6 (4e)': "« Racine d'une fonction affine » : la fonction affine est au programme de 3e",
 'modèles de 2de (834c734f, 206a24c4, 70e48e00, bb72d7d0, 1474f433, 911fab6d, c178b28c, 7560468d)': "ensemble des solutions S = {…}, équivalence, équations sans solution ou à une infinité de solutions : niveau suivant ; M1, M2, M4, C2, C4 disent la même chose à la manière de 4e",
 'modèles de 3e (analyse-synthèse, produit nul, x² = a, inéquations)': "chapitre de 3e ; seul fd20acd6 (tester une solution) est repris",
}

PLUS_LOIN = "Le BO de 4e ne liste ni démonstration ni approfondissement pour les équations : pas de série Démonstrations ni « Pour aller plus loin ». Une série Algorithmes, parce que 4-026 parle d'algorithme ; le tableur est une série Applications."

def total():
    n_tot = 0
    for s in S:
        n = sum(e[1] for e in s['m']) + sum(e[1] for e in s['ecrire'])
        n_tot += n
        print(f"{s['p'][:12]:12} {s['g'] or 'Bilan':34} {s['t']:15} {n}")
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
         "<p>Chapitre 10 de 4e, 4 points : 4-024 (ax + b = c), 4-025 (ax + b = cx + d), 4-071 (mettre en équation), 4-026 (conjecturer avec un algorithme ou un tableur) ; plus les automatismes du BO de 4e (ax = c, x + b = c, tester si un nombre vérifie une égalité). "
         "Deux parties : on apprend à résoudre (ce qu'est une solution, une étape, ax + b = c, ax + b = cx + d), puis on s'en sert (mettre un problème en équation, chercher une solution au tableur ou par un programme). Tout est sous « Équations : premier degré » ; chaque groupe est rangé sous le nœud de ses points (« ax + b = c », « ax + b = cx + d », sinon « Équations : premier degré ») et porte son nom de groupe. "
         "Titres : <i>4e · &lt;groupe&gt; · &lt;type&gt;</i> ; bilans : <i>4e · &lt;partie&gt; · Bilan</i>. Aucun titre ne reprend ceux des chapitres de 4e déjà faits.</p>",
         "<table><tr><th>Partie</th><th>Groupe</th><th>Notion</th><th>Type</th><th>Modèles publiés</th><th>À écrire</th><th>Recommandation</th></tr>"]
    for s in S:
        ecr = [e[0] + (f" ×{e[1]}" if e[1] and '.' not in e[0][:4] else '') for e in s['ecrire']]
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
    o.append(f"</ul><p>{html.escape(PLUS_LOIN)}</p><h2>Les modèles publiés retenus</h2>")
    print("\n".join(o))
