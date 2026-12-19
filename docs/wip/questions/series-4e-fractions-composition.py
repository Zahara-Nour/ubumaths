# Découpage et composition des séries de « Prendre une part d'une part : multiplier des fractions » (4e)
# m = (id8, quantité[, variations]) ; « ecrire » = modèles à écrire (id provisoire, quantité) ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Sortie : l'introduction HTML de la page à cocher (python3 <ce fichier> > intro.html) ;
# `python3 <ce fichier> --total` : nombre de questions par série et total (jamais compté à la main).
import html
import sys

P1 = 'Simplifier et écrire un rationnel'
P2 = 'Multiplier des fractions'
S = [
 # ---------- Partie 1 : Simplifier et écrire un rationnel ----------
 dict(p=P1, g='Simplifier une fraction', r='simplification', t='Cours', m=[('47e9210d', 2, [0, 1])], ecrire=[
  ("C1. Carte « Simplifier une fraction » : on divise le numérateur et le dénominateur par un même nombre non nul, la fraction garde sa valeur ; 12/18 = (12 ÷ 6)/(18 ÷ 6) = 2/3 ; on peut simplifier en plusieurs fois (24/36 = 12/18 = 2/3) ; une fraction qu'on ne peut plus simplifier est irréductible ; critères de divisibilité par 2, 3, 5, 9 pour trouver un diviseur commun — 4-005", 0),
  ("C2. Vrai ou faux, 3 var. : 15/25 = 3/5 (vrai) ; simplifier, c'est soustraire le même nombre au numérateur et au dénominateur (faux) ; 12/18 = 6/9 : la fraction est irréductible (faux : on peut encore diviser par 3) ; nombres tirés — 4-005", 3)],
  note="1 carte + 5 questions : 47e9210d (3e, « la bonne façon de simplifier », choix) sert tel quel en 4e."),
 dict(p=P1, g='Simplifier une fraction', r='simplification', t='Méthodes', m=[], ecrire=[
  ("M1. Choix simple, 3 var., sans calcul : « Pour simplifier 42/56, par quel nombre diviser ? » → un diviseur commun de 42 et 56, ici 7 ou 14 (pièges : 6, qui ne divise pas 56 ; 2, puis s'arrêter ; 42 − 56) ; « Comment savoir que 3 divise 51 et 87 ? » → la somme des chiffres est un multiple de 3 (pièges : ils sont impairs ; ils se terminent par 1 et 7 ; 51 + 87 est pair) ; « On a écrit 24/36 = 12/18. Est-ce fini ? » → non, 12 et 18 ont encore 6 comme diviseur commun (pièges : oui, on a déjà simplifié une fois ; oui, 12 et 18 sont pairs ; non, il faut diviser par 2 seulement le numérateur) — 4-005", 3)],
  note="3 questions : choisir le diviseur commun, le critère, savoir quand s'arrêter."),
 dict(p=P1, g='Simplifier une fraction', r='simplification', t='Applications', m=[('d14fe0cf', 1), ('4f4a5c94', 1), ('90dca27a', 2, [0, 1])], ecrire=[],
  note="4 questions : simplifier par 2, 3 ou 5 (d14fe0cf), par un premier jusqu'à 11 (4f4a5c94), puis « le plus possible » en plusieurs étapes (90dca27a, 3e, v0 et v1 seulement : v2 divise par 13, 17 ou 19, v3 demande les décompositions de 3e)."),
 dict(p=P1, g='Nombre rationnel et opposé', r='définition', t='Cours', m=[('6ee07e5a', 1, [0])], ecrire=[
  ("C3. Carte « Nombre rationnel » : un nombre rationnel est le quotient de deux entiers relatifs a/b (b ≠ 0) ; b × a/b = a (7 × 3/7 = 3) ; un entier (−6 = −6/1) et un décimal (0,7 = 7/10) sont des rationnels, 1/3 n'est ni l'un ni l'autre ; opposé : −a/b = (−a)/b = a/(−b), et (−a)/(−b) = a/b — 4-006", 0),
  ("C4. Vrai ou faux, 3 var. : −2,5 est un nombre rationnel (vrai : −25/10) ; 1/3 est un nombre décimal (faux) ; 5 × 4/5 = 4 (vrai) ; nombres tirés — 4-006", 3),
  ("C5. Vrai ou faux, 3 var. : (−3)/4 = 3/(−4) (vrai) ; (−3)/(−4) est négatif (faux : signes identiques) ; l'opposé de 2/7 est 7/2 (faux : c'est l'inverse ; l'opposé est −2/7) ; nombres tirés — 4-007", 3)],
  note="1 carte + 7 questions : 6ee07e5a v0 (6e, « b × a/b = a ») est l'automatisme du BO."),
 dict(p=P1, g='Nombre rationnel et opposé', r='définition', t='Applications', m=[('70c52ae9', 2, [0, 1]), ('b2af6f39', 2, [0, 1]), ('c415d81d', 2, [2, 3])], ecrire=[],
  note="6 questions : entier, décimal ou ni l'un ni l'autre, écrire un décimal relatif en quotient (70c52ae9) ; placer le signe « − » devant la fraction (b2af6f39) ; compléter x × ?/x = y (c415d81d, 6e, v2 et v3 : l'automatisme « 7 × 3/7 = 3 »)."),
 dict(p=P1, g=None, r='Fractions : sens et écritures', t='Bilan',
  m=[('47e9210d', 1, [0, 1]), ('4f4a5c94', 1), ('90dca27a', 1, [1]), ('6ee07e5a', 1, [0]), ('70c52ae9', 1, [0]), ('b2af6f39', 1, [0, 1]), ('c415d81d', 1, [2, 3])],
  ecrire=[("C2", 1), ("M1", 1), ("C4", 1), ("C5", 1)],
  note="7 de l'existant + 4 neufs → 11 questions ; au moins une par série de la partie ; bilan rangé sous « Fractions : sens et écritures », nœud commun à « simplification » et « définition »."),
 # ---------- Partie 2 : Multiplier des fractions ----------
 dict(p=P2, g='Multiplier des fractions', r='multiplication', t='Cours', m=[], ecrire=[
  ("C6. Carte « Multiplier des fractions » : a/b × c/d = (a × c)/(b × d) ; pas de dénominateur commun à chercher ; le signe par la règle des signes ; simplifier avant de multiplier (6/35 × 14/9 : on décompose et on barre) ; un entier n = n/1 ; exemples 2/3 × 5/7 = 10/21, (−3/4) × 2/5 = −6/20 = −3/10 — 4-008", 0),
  ("C7. Vrai ou faux, 4 var. : 2/3 × 4/5 = 8/15 (vrai) ; pour multiplier deux fractions, on les met d'abord au même dénominateur (faux) ; 2/3 × 4/5 = 8/5 (faux : on multiplie aussi les dénominateurs) ; (−2/3) × (−4/5) est négatif (faux) ; nombres tirés — 4-008", 4)],
  note="1 carte + 4 questions."),
 dict(p=P2, g='Multiplier des fractions', r='multiplication', t='Méthodes', m=[], ecrire=[
  ("M2. Choix simple, 3 var., sans calcul : « Pour calculer 6/35 × 14/9 le plus simplement, on… » → simplifie avant de multiplier (6 et 9 par 3, 14 et 35 par 7) (pièges : met au même dénominateur ; multiplie en croix ; simplifie 6/35 seule, puis 14/9 seule) ; « (−3/4) × 5/(−2) : par quoi commencer ? » → le signe du produit (pièges : mettre au même dénominateur ; additionner les signes ; ignorer les signes) ; « 2/3 × 5 = ? : comment faire ? » → écrire 5 = 5/1, donc multiplier seulement le numérateur (pièges : multiplier aussi le dénominateur par 5 ; 2/15) — 4-008", 3)],
  note="3 questions, sans calcul."),
 dict(p=P2, g='Multiplier des fractions', r='multiplication', t='Applications', m=[('f4e3c18f', 1), ('f705befd', 2, [0, 1]), ('25b78a6f', 1), ('4bbe387a', 2, [0, 1]), ('23b29a15', 2, [0, 1, 2, 3])], ecrire=[],
  note="8 questions : produit simple (f4e3c18f), avec des signes (f705befd), avec simplification du résultat (25b78a6f), en remarquant la simplification (4bbe387a), puis le facteur manquant avec des relatifs (23b29a15)."),
 dict(p=P2, g="Fraction d'une fraction", r="fraction d'une quantité", t='Cours', m=[('b7b0cfb6', 2, [0, 1]), ('ece43e92', 1)], ecrire=[
  ("C8. Carte « Fraction d'une fraction » : prendre a/b d'un nombre, c'est le multiplier par a/b (« de » se traduit par « × ») ; 2/3 de 3/5 = 2/3 × 3/5 = 6/15 = 2/5 ; le schéma : 3 colonnes sur 5, puis 2 lignes sur 3 de ces colonnes, 6 cases sur 15 ; 3/4 de 20 € = 15 € — 4-009", 0),
  ("C9. Vrai ou faux, 3 var. : 1/2 de 1/3, c'est 1/6 (vrai) ; 2/3 de 3/5, c'est 2/3 + 3/5 (faux) ; les 3/4 d'une quantité sont plus petits que cette quantité (vrai) ; nombres tirés — 4-009", 3)],
  note="1 carte + 6 questions : b7b0cfb6 v0 et v1 et ece43e92 (6e, « de » se traduit par « × ») sont l'automatisme du BO."),
 dict(p=P2, g="Fraction d'une fraction", r="fraction d'une quantité", t='Méthodes', m=[], ecrire=[
  ("M3. Choix simple, 2 var., sans calcul : « Les 2/3 des élèves sont demi-pensionnaires, les 3/4 des demi-pensionnaires mangent du pain. Quelle fraction des élèves mange du pain ? On calcule… » → 3/4 × 2/3 (pièges : 3/4 + 2/3 ; 3/4 − 2/3 ; 2/3 ÷ 3/4) ; « Pour représenter 2/3 de 3/5 d'un rectangle, on… » → partage en 5 colonnes, en prend 3, puis partage en 3 lignes et prend 2 lignes dans ces colonnes (pièges : colorie 2/3 puis 3/5 du rectangle entier ; colorie 2 + 3 cases sur 15 ; partage en 3 + 5 = 8 parts) — 4-074", 2)],
  note="2 questions, sans calcul."),
 dict(p=P2, g="Fraction d'une fraction", r="fraction d'une quantité", t='Applications', m=[('a635df43', 2, [0, 1]), ('63a06b04', 3, [0, 1, 3]), ('c9c3a8a3', 1, [1])], ecrire=[],
  note="6 questions : calculer a/b de c/d (a635df43 v0, v1), colorier puis lire une fraction d'une fraction sur une grille ou une bande (63a06b04 v0, v1, v3 ; v2, « une part d'une bande », est de 6e), fraction d'un entier en fraction (c9c3a8a3 v1, 6e)."),
 dict(p=P2, g="Fraction d'une fraction", r="fraction d'une quantité", t='Problèmes', m=[('a635df43', 1, [2]), ('eede19fb', 3, [0, 1, 2]), ('1764d709', 2, [0, 1])], ecrire=[],
  note="6 questions : demi-pensionnaires de 4e (a635df43 v2), une partie d'une partie : fraction, aire, aire de départ (eede19fb, 3e) ; une partie, puis une partie du reste (1764d709, 3e)."),
 dict(p=P2, g=None, r='Fractions : calculs', t='Bilan',
  m=[('f705befd', 1, [0, 1]), ('25b78a6f', 1), ('23b29a15', 1, [0, 1, 2, 3]), ('ece43e92', 1), ('a635df43', 1, [0, 1]), ('63a06b04', 1, [1]), ('eede19fb', 1, [0, 1, 2]), ('1764d709', 1, [0, 1])],
  ecrire=[("C7", 1), ("M2", 1), ("C9", 1), ("M3", 1)],
  note="8 de l'existant + 4 neufs → 12 questions ; au moins une par série de la partie ; bilan rangé sous « Fractions : calculs », nœud commun à « multiplication » et « fraction d'une quantité »."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["6"]).
PREPARATION = [
 dict(titre="Fractions de 6e : quotient et fraction d'un nombre",
  m=[('87122074', 0), ('9c28439b', 0), ('6fdcdda1', 2, [2, 3]), ('378aa770', 2, [0, 1]), ('9293eb9a', 1, [0, 1]), ('0be55013', 1, [0])],
  note="2 cartes de cours (la fraction, un quotient ; prendre une fraction d'un nombre) puis 6 questions de 6e : écrire un quotient en fraction, multiplier une fraction par un entier, fraction d'une quantité. Aucun modèle de 5e d'égalité de fractions n'est publié (chapitre « Fractions » de 5e pas encore fait)."),
]

# Modèles publiés repris sans erreur prévue (variations retenues, numérotées depuis 0) : erreurs prévues ajoutées dans le lot.
COMPLETER = {
 'd14fe0cf, 4f4a5c94': "v0 (simplification d'un seul côté ; division par un nombre différent en haut et en bas ; fraction de départ recopiée)",
 '90dca27a': "v0 (3e : simplification incomplète ; numérateur et dénominateur échangés)",
 '70c52ae9': "v1 (−x = ?/10 : signe oublié ; x × 10 sans le signe… ; virgule mal placée)",
 'b2af6f39': "v0, v1 (signe oublié ; « − » sur les deux termes ; fraction inversée)",
 'f4e3c18f, f705befd, 25b78a6f, 4bbe387a': "produits (dénominateur commun gardé ; produit en croix ; somme au lieu du produit ; signe faux ; non simplifié quand il faut)",
 '23b29a15': "v0 à v3 (produit au lieu du quotient ; signe ; division à l'envers)",
 'a635df43': "v0 à v2 (somme au lieu du produit ; produit en croix ; non simplifié en v1)",
 '63a06b04': "v1 et v3 (somme a/b + c/d ; les a/b de la figure entière)",
}

ECARTES = {
 'e8de8b81 (Compléter une multiplication à trou, positifs)': "doublon de 23b29a15, qui fait la même chose avec des relatifs",
 '37ffa268 (Cours 3e : irréductible ?)': "91/65 demande le diviseur 13 : niveau 3e",
 'f15363a0, cd02a2c3, 9ffa1a39, 2e1902bf (3e)': "irréductible par les décompositions en facteurs premiers : 3e",
 '90dca27a v2, v3': "diviser par 13, 17, 19 ; décompositions : 3e",
 '63a06b04 v2': "une part d'une bande : 6e",
 '93998734 (Problèmes avec des fractions, 3e)': "sommes et différences de fractions : chapitre 4 (problèmes avec toutes les opérations)",
 'modèles de 6e de fraction d’une quantité (d8ee2108, 2c122b51, 8ffdbdb1)': "6e : seuls les plus utiles vont en Préparation",
}

PLUS_LOIN = "Pas d'approfondissement du BO pour ces points, ni de démonstration ni d'algorithme : pas de série « Pour aller plus loin », ni Démonstrations, ni Algorithmes."


def total():
    n_tot = 0
    for s in S:
        n = sum(e[1] for e in s['m']) + sum(e[1] for e in s['ecrire'])
        n_tot += n
        print(f"{s['p'][:12]:12} {s['g'] or 'Bilan':28} {s['t']:15} {n}")
    for p in PREPARATION:
        n = sum(e[1] for e in p['m'])
        n_tot += n
        print(f"Préparation · {p['titre'][:38]:38} {n}")
    cartes = sum(1 for s in S for e in s['ecrire'] if e[1] == 0) + sum(1 for p in PREPARATION for e in p['m'] if e[1] == 0)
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
         "<p>Chapitre 2 de 4e, 6 points : 4-005 (simplifier une fraction), 4-006 (nombre rationnel), 4-007 (opposé d'un rationnel), 4-008 (produit de rationnels), 4-009 (fraction d'une fraction, d'un nombre, d'une quantité), 4-074 (la représenter par un schéma). "
         "Deux parties : Simplifier et écrire un rationnel (bilan sous « Fractions : sens et écritures ») ; Multiplier des fractions (bilan sous « Fractions : calculs »). Titres : <i>4e · &lt;groupe&gt; · &lt;type&gt;</i> ; bilans : <i>4e · &lt;partie&gt; · Bilan</i>. "
         "Le BO ne liste ni démonstration ni algorithme pour ces points.</p>",
         "<table><tr><th>Partie</th><th>Groupe</th><th>Notion</th><th>Type</th><th>Modèles publiés</th><th>À écrire</th><th>Recommandation</th></tr>"]
    for s in S:
        ecr = [e[0] + (f" ×{e[1]}" if e[1] and '.' not in e[0][:4] else '') for e in s['ecrire']]
        o.append("<tr>" + "".join(f"<td>{c}</td>" for c in [
            html.escape(s['p']), html.escape(s['g'] or '—'), html.escape(s['r']), s['t'], mods(s['m']) or '—',
            "<ul>" + "".join(li(x) for x in ecr) + "</ul>" if ecr else '—', html.escape(s['note'])]) + "</tr>")
    o.append("</table><h3>Préparation (niveau 6)</h3><ul>")
    for p in PREPARATION:
        o.append(f"<li><b>{html.escape(p['titre'])}</b> : {mods(p['m'])} — {html.escape(p['note'])}</li>")
    o.append("</ul><h3>Publiés à compléter (erreurs prévues)</h3><ul>")
    o += [f"<li><code>{k}</code> : {html.escape(v)}</li>" for k, v in COMPLETER.items()]
    o.append("</ul><h3>Écartés</h3><ul>")
    o += [f"<li><code>{html.escape(k)}</code> : {html.escape(v)}</li>" for k, v in ECARTES.items()]
    o.append(f"</ul><p>{html.escape(PLUS_LOIN)}</p><h2>Les modèles publiés retenus</h2>")
    print("\n".join(o))
