# Découpage et composition des séries de « Trouver toutes les solutions : équations et inéquations » (3e)
# m = (id8, quantité[, variations]) ; « ecrire » = modèles à écrire (id provisoire, quantité) ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Sortie : l'introduction HTML de la page à cocher (python3 <ce fichier> > intro.html) ;
# `python3 <ce fichier> --total` : nombre de questions par série et total (jamais compté à la main).
import html
import sys

P1 = 'Équations'
P2 = 'Inéquations'
P3 = 'Conditions composées'
S = [
 # ---------- Partie 1 : Équations ----------
 dict(p=P1, g='Équation produit nul', r='produit nul', t='Cours', m=[], ecrire=[
  ("C1. Carte « Équation produit nul » : un produit est nul si et seulement si l'un au moins de ses facteurs est nul ; (x − 2)(x + 5) = 0 ⇔ x − 2 = 0 ou x + 5 = 0 ⇔ x = 2 ou x = −5, S = {2 ; −5} ; la règle ne vaut que pour un produit égal à 0 ; sinon, tout passer dans un membre et factoriser (x² = 3x ⇔ x(x − 3) = 0) — 3-015", 0),
  ("C2. Vrai ou faux, 4 var. : (x − 3)(x + 1) = 0 a pour solutions 3 et −1 (vrai) ; (x − 3)(x + 1) = 5 équivaut à x − 3 = 5 ou x + 1 = 5 (faux) ; x(x + 4) = 0 n'a qu'une solution, −4 (faux, 0 aussi) ; (2x − 1)² = 0 n'a qu'une solution (vrai) — 3-015", 4)],
  note="1 carte + 4 questions."),
 dict(p=P1, g='Équation produit nul', r='produit nul', t='Méthodes', m=[], ecrire=[
  ("M1. « Quelle première étape ? » choix simple, 3 var. : (x + 2)(3x − 1) = 0 → écrire x + 2 = 0 ou 3x − 1 = 0 (pièges : développer, diviser par x + 2) ; x² − 5x = 0 → factoriser par x (pièges : diviser par x, écrire x² = 5x puis x = 5) ; (x + 1)(x − 2) = (x + 1)(2x + 3) → tout passer dans le membre de gauche, puis factoriser par x + 1 (piège : diviser par x + 1, qui perd la solution −1) — 3-015", 3)],
  note="3 questions, sans calcul."),
 dict(p=P1, g='Équation produit nul', r='produit nul', t='Applications', m=[('2ab49a6f', 8, [0, 1, 2, 3, 4, 5, 6, 7])], ecrire=[],
  note="8 questions, une par variation : facteurs x − p, ax + b, décimaux, x(ax + b), facteur commun à trouver, ax² + bx (factoriser par x), a²x² − b² (identité), (ax + b)² = 0."),
 dict(p=P1, g='Équation produit nul', r='produit nul', t='Problèmes', m=[('2ab49a6f', 1, [8])], ecrire=[
  ("P1. Problème de nombres, une case S = {…}, 2 var. : « Je pense à un nombre ; son carré est égal à k fois ce nombre » (x² = kx, S = {0 ; k}) ; « J'ajoute a au nombre, je multiplie le résultat par le nombre de départ ; j'obtiens b fois le nombre de départ » (x(x + a) = bx, S = {0 ; b − a}) — 3-015", 2)],
  note="3 questions : le programme de calcul (2ab49a6f, variation 8), puis P1 (mettre en équation, factoriser, produit nul)."),
 dict(p=P1, g='Analyse et synthèse', r='Équations : premier degré', t='Cours', m=[], ecrire=[
  ("C3. Carte « Raisonner par analyse-synthèse » : analyse : on suppose que x est solution et on en déduit les valeurs possibles ; synthèse : on vérifie que chaque valeur trouvée est bien solution, et qu'elle convient au problème (une longueur est positive, un nombre de personnes est entier) ; vérifier, c'est remplacer x dans chaque membre ; exemple : un côté x avec (x + 3)(4 − x) = 0 : analyse x = −3 ou x = 4 ; synthèse : −3 ne convient pas, x = 4 — 3-017", 0),
  ("C4. Vrai ou faux, 3 var. : une valeur trouvée à l'analyse est toujours une solution du problème (faux) ; pour vérifier que 2 est solution, on remplace x par 2 dans les deux membres (vrai) ; si les deux membres ont la même valeur pour x = 2, alors 2 est solution (vrai) — 3-017", 3)],
  note="1 carte + 3 questions."),
 dict(p=P1, g='Analyse et synthèse', r='Équations : premier degré', t='Méthodes', m=[], ecrire=[
  ("M2. 2 var. : ranger les étapes de la résolution d'un problème (choisir l'inconnue ; mettre en équation ; résoudre l'équation : analyse ; vérifier que chaque valeur convient : synthèse ; conclure) ; choix simple « On cherche une longueur et l'équation donne 4 et −3. Que conclure ? » → la longueur est 4, −3 ne convient pas (pièges : les deux ; −3 car il est plus petit ; aucune) — 3-017", 2)],
  note="2 questions, sans calcul."),
 dict(p=P1, g='Analyse et synthèse', r='Équations : premier degré', t='Applications', m=[], ecrire=[
  ("A1. Tester si un nombre est solution : valeur du membre de gauche, valeur du membre de droite (deux cases), puis « solution ou non » (choix), 2 var. : ax + b = cx + d avec x tiré ; x² − bx = c (x négatif tiré : (−3)² et −3² confondus). Erreurs : −x² au lieu de x², priorité oubliée (a × x + b calculé (a + b)x), signe de c × x — 3-017", 2)],
  note="2 questions (4 cases à nombre)."),
 dict(p=P1, g='Analyse et synthèse', r='Équations : premier degré', t='Problèmes', m=[('bf8a9d2d', 3, [0, 1, 2, 3, 4, 5])], ecrire=[
  ("P2. Carré et rectangle, une case, 2 var. : carré de côté x + a, rectangle de côtés x + a et 2x − b ; « pour quelle valeur de x ont-ils la même aire ? » : (x + a)(a + b − x) = 0, x = −a ne convient pas (côté nul), x = a + b. Erreurs : S = {−a ; a + b} (synthèse oubliée), −a, a − b — 3-015, 3-017", 2)],
  note="5 questions : trois problèmes mis en équation où l'on vérifie que la solution convient (âges, entiers consécutifs, paniers, parking, triangle, rectangle : bf8a9d2d, 4e et 3e), puis P2 (une solution à écarter)."),
 dict(p=P1, g=None, r='Algèbre', t='Bilan',
  m=[('2ab49a6f', 3, [0, 1, 3, 4, 5, 6, 7, 8]), ('bf8a9d2d', 1, [0, 1, 2, 3, 4, 5])],
  ecrire=[("C2", 1), ("M1", 1), ("P1", 1), ("C4", 1), ("M2", 1), ("A1", 1), ("P2", 1)],
  note="4 de l'existant + 7 neufs évaluables (cartes exclues) → 11 questions ; au moins une par série des deux groupes."),
 # ---------- Partie 2 : Inéquations ----------
 dict(p=P2, g='Par le calcul', r='ax + b < c', t='Cours', m=[], ecrire=[
  ("C5. Carte « Inéquation ax ⩾ b » : une solution est un nombre qui rend l'inégalité vraie ; une inéquation a en général une infinité de solutions ; diviser les deux membres par un nombre positif garde le sens, par un nombre négatif le change ; 3x ⩾ 12 ⇔ x ⩾ 4 ; −2x < 6 ⇔ x > −3 ; sur une droite graduée, crochet tourné vers les solutions si le nombre est compris (⩾, ⩽), tourné vers l'extérieur sinon — 3-014", 0),
  ("C6. Vrai ou faux, 4 var. : 5 est solution de 3x ⩾ 12 (vrai) ; −2x < 6 équivaut à x < −3 (faux) ; 4x > 8 et x > 2 ont les mêmes solutions (vrai) ; 4 est solution de 3x > 12 (faux) — 3-014", 4)],
  note="1 carte + 4 questions."),
 dict(p=P2, g='Par le calcul', r='ax + b < c', t='Méthodes', m=[], ecrire=[
  ("M3. Choix simple, 3 var. : « Pour résoudre −4x ⩾ 20, on… » → divise par −4 et change le sens (pièges : divise sans changer le sens, ajoute 4, change le sens parce que 20 est positif) ; « 3x < −12 » → divise par 3, sens inchangé (piège : change le sens parce que −12 est négatif) ; « Quel dessin pour x ⩾ 4 ? » → 4 compris, crochet vers la droite (pièges : 4 exclu, vers la gauche) — 3-014", 3)],
  note="3 questions, sans calcul."),
 dict(p=P2, g='Par le calcul', r='ax + b < c', t='Applications', m=[('24aff7b0', 3), ('06601c87', 3)], ecrire=[],
  note="6 questions : résoudre ax ⩾ b, a positif, négatif, solution fractionnaire (24aff7b0) ; résoudre puis représenter sur la droite graduée (06601c87)."),
 dict(p=P2, g='Par le calcul', r='ax + b < c', t='Problèmes', m=[], ecrire=[
  ("P3. Mettre en inéquation, une case (nombre entier), 3 var. : places de cinéma à p € avec B € (px ⩽ B, nombre de places au plus, arrondi inférieur) ; ascenseur, charge 630 kg, personnes de 80 kg ; économiser m € par semaine pour atteindre S € (mx ⩾ S, au moins, arrondi supérieur). Erreurs : arrondi dans le mauvais sens, B − p, le quotient décimal recopié — 3-014", 3)],
  note="3 questions."),
 dict(p=P2, g='Graphiquement', r='ax + b < c', t='Méthodes', m=[('f63c8200', 1, [1])], ecrire=[
  ("M4. Choix simple, 2 var. : « On a tracé la droite d'équation y = ax et l'horizontale y = b. Les solutions de ax ⩾ b sont les abscisses des points de la droite… » → situés sur l'horizontale ou au-dessus (pièges : au-dessous ; les ordonnées ; le seul point d'intersection) ; même question pour ax < b avec a négatif — 3-057", 2)],
  note="3 questions : lire f(x) ⩽ 6 (f63c8200, variation 1, du chapitre 7), puis M4."),
 dict(p=P2, g='Graphiquement', r='ax + b < c', t='Applications', m=[('320f5ac7', 2), ('77500c81', 2)], ecrire=[],
  note="4 questions : résoudre ax ⩾ b avec la droite y = ax et l'horizontale (320f5ac7, a positif, négatif), puis f(x) ⩽ k pour une fonction linéaire (77500c81, du chapitre 7)."),
 dict(p=P2, g=None, r='ax + b < c', t='Bilan',
  m=[('24aff7b0', 2), ('06601c87', 1), ('320f5ac7', 1)],
  ecrire=[("C6", 1), ("M3", 1), ("P3", 1), ("M4", 1)],
  note="4 de l'existant + 4 neufs → 8 questions ; par le calcul, sur la droite graduée, graphiquement."),
 # ---------- Partie 3 : Conditions composées (algorithmes, sans bilan) ----------
 dict(p=P3, g='Conditions composées', r='instructions conditionnelles', t='Algorithmes', m=[('9f9bddbd', 6), ('a63f24b7', 2, [0, 2])], ecrire=[],
  note="8 questions : lire des conditions « et », « ou » en Scratch, choisir celle d'un encadrement strict, déplacements du lutin (9f9bddbd) ; écrire une condition composée en blocs : entre a et b compris, pair et plus grand que a (a63f24b7, variations 0 et 2)."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["4"]).
PREPARATION = [
 dict(titre="Équations du premier degré", m=[('c81c5852', 1, [0, 1]), ('779ee55a', 1, [0]), ('779ee55a', 1, [1, 2]), ('5e2db3d1', 1, [2])],
  note="4 questions de 4e : ax + b = c, ax + b = cx + d, avec des parenthèses, mettre un problème en équation (« je pense à un nombre »)."),
]

# Modèles publiés repris sans erreur prévue (variations retenues, numérotées depuis 0) : erreurs prévues ajoutées dans le lot.
COMPLETER = {
 '2ab49a6f': "variations 0 à 8",
 '24aff7b0': "variations 0 à 2",
 '320f5ac7': "variations 0, 1",
 'c81c5852': "variations 0, 1 (Préparation)",
 '779ee55a': "variation 0 (Préparation)",
 '5e2db3d1': "variation 2 (Préparation ; 3 et 4, hors séries, complétées dans la foulée)",
}

ECARTES = {
 'a63f24b7 v1, v3': "multiples de 3 ou 5, ni multiple de 2 ni de 3 : reste de la division, loin des inéquations ; v0 et v2 suffisent",
 '3806ee3d (Résoudre x² = a)': "chapitre 12 (racine carrée) ; 2ab49a6f v6 fait a²x² − b² = 0 par l'identité",
 '2ab49a6f v2 dans le bilan': "décimaux : déjà en Applications, le bilan garde les autres formes",
 'équations ax + b = c de 4e (dcf060e6, e32c95b0, 53834a24…)': "automatisme de 3e rangé au chapitre 4 (3-011) ; en Préparation par c81c5852 et 779ee55a seulement",
 'cours et méthodes de 2de (bb72d7d0, 3cf9da89, 13bd1001, e7cb67d5, 2f757541…)': "niveau suivant, non repris",
}

PLUS_LOIN = "Pas de prolongement du BO pour ces points (Sophie Germain : chapitre 4) : pas de série « Pour aller plus loin »."


def total():
    n_tot = 0
    for s in S:
        n = sum(e[1] for e in s['m']) + sum(e[1] for e in s['ecrire'])
        n_tot += n
        print(f"{s['p'][:12]:12} {s['g'] or 'Bilan':22} {s['t']:13} {n}")
    for p in PREPARATION:
        n = sum(e[1] for e in p['m'])
        n_tot += n
        print(f"Préparation · {p['titre']:30} {n}")
    cartes = sum(1 for s in S for e in s['ecrire'] if e[1] == 0)
    print('Total', n_tot, 'questions, plus', cartes, 'cartes')


def li(x):
    return f"<li>{html.escape(x)}</li>"


def mods(m):
    out = []
    for e in m:
        v = f", variations {', '.join(map(str, e[2]))}" if len(e) > 2 else ""
        out.append(f"<code>{e[0]}</code> ×{e[1]}{v}")
    return " · ".join(out)


if __name__ == '__main__':
    if '--total' in sys.argv:
        total()
        sys.exit(0)
    o = ["<h2>Découpage et composition</h2>",
         "<p>Chapitre 8 de 3e, 5 points : 3-015 (équation produit nul), 3-017 (analyse-synthèse dans une résolution d'équation), 3-014 et 3-057 (résoudre ax ⩾ b par le calcul, graphiquement), 3-048 (conditions composées). "
         "Trois parties : Équations (bilan rangé sous « Algèbre », seul nœud commun à « produit nul » et « Équations : premier degré ») ; Inéquations (bilan sous « ax + b &lt; c ») ; Conditions composées (algorithmes, sans bilan, comme « Variables en programmation » au chapitre 4). Titres : <i>3e · &lt;groupe&gt; · &lt;type&gt;</i> ; bilans : <i>3e · Équations · Bilan</i>, <i>3e · Inéquations · Bilan</i>.</p>",
         "<table><tr><th>Partie</th><th>Groupe</th><th>Notion</th><th>Type</th><th>Modèles publiés</th><th>À écrire</th><th>Recommandation</th></tr>"]
    for s in S:
        ecr = [e[0] + (f" ×{e[1]}" if e[1] and '.' not in e[0][:4] else '') for e in s['ecrire']]
        o.append("<tr>" + "".join(f"<td>{c}</td>" for c in [
            html.escape(s['p']), html.escape(s['g'] or '—'), html.escape(s['r']), s['t'], mods(s['m']) or '—',
            "<ul>" + "".join(li(x) for x in ecr) + "</ul>" if ecr else '—', html.escape(s['note'])]) + "</tr>")
    o.append("</table><h3>Préparation (niveau 4)</h3><ul>")
    for p in PREPARATION:
        o.append(f"<li><b>{html.escape(p['titre'])}</b> : {mods(p['m'])} — {html.escape(p['note'])}</li>")
    o.append("</ul><h3>Publiés à compléter (erreurs prévues)</h3><ul>")
    o += [f"<li><code>{k}</code> : {html.escape(v)}</li>" for k, v in COMPLETER.items()]
    o.append("</ul><h3>Écartés</h3><ul>")
    o += [f"<li><code>{html.escape(k)}</code> : {html.escape(v)}</li>" for k, v in ECARTES.items()]
    o.append(f"</ul><p>{html.escape(PLUS_LOIN)}</p><h2>Les modèles publiés retenus</h2>")
    print("\n".join(o))
