# Découpage et composition des séries de « Transformer une expression : développer et factoriser » (4e)
# m = (id8, quantité[, variations]) ; « ecrire » = modèles à écrire (id provisoire, quantité ; 0 = carte) ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Sortie : l'introduction HTML de la page à cocher (python3 <ce fichier> > intro.html) ;
# `python3 <ce fichier> --total` : nombre de questions par série et total (jamais compté à la main).
import html
import sys

P1 = 'Développer et factoriser'
P2 = 'Formules et preuves'
DEV = 'développement'
FAC = 'factorisation'
CL = 'Calcul littéral'
DEV_V = [0, 2, 4, 6, 8, 12, 16, 17]
S = [
 # ---------- Partie 1 : Développer et factoriser ----------
 dict(p=P1, g='Développer', r=DEV, t='Cours', m=[], ecrire=[
  ("C1. Carte « développer » : développer, c'est transformer un produit en somme ; k(a + b) = ka + kb et k(a − b) = ka − kb ; on multiplie le facteur par CHAQUE terme de la parenthèse ; règle des signes pour un facteur négatif (−3(x − 5) = −3x + 15) ; x × x = x², 3x × 2x = 6x² ; on réduit ensuite si possible — 4-022", 0),
  ("C2. Vrai ou faux, 4 var. : 3(x + 4) = 3x + 4 (faux : le 4 aussi est multiplié) ; développer, c'est écrire un produit sous forme de somme (vrai) ; −2(x − 5) = −2x − 10 (faux : −2 × (−5) = +10) ; x(x + 3) = x² + 3x (vrai) ; nombres tirés — 4-022", 4)],
  note="1 carte + 4 questions : la définition, l'oubli du second terme, le signe, x × x = x². Rien de publié en Cours de 4e (ceux de 3e parlent de double distributivité)."),
 dict(p=P1, g='Développer', r=DEV, t='Méthodes', m=[], ecrire=[
  ("M1. Choix simple, 3 var., sans calcul : « Pour développer k(a + b), on… » → multiplie k par a, puis k par b, et on ajoute (pièges : multiplie k par a seulement ; ajoute k à a et à b ; multiplie a par b) ; « Dans −4(x − 3), le second produit est… » → (−4) × (−3), positif (pièges : −4 × 3 ; 4 × (−3) ; −4 − 3) ; « Pour développer et réduire 5(x + 2) + 3x, on… » → développe d'abord, puis regroupe les x (pièges : ajoute d'abord 2 + 3x ; multiplie 5 par 3x ; réduit d'abord 5 + 3) ; nombres tirés — 4-022", 3)],
  note="3 questions, sans calcul : chaque terme multiplié, le signe d'un produit, l'ordre développer puis réduire."),
 dict(p=P1, g='Développer', r=DEV, t='Applications', m=[('54107079', 8, DEV_V)], ecrire=[],
  note="8 questions (54107079, 4-022, 8 variations sur 18) : facteur positif, négatif, à droite, à gauche, facteur x (x(…) → x²), puis 2x(9x + 6) et 4(7 − x) + 6 à réduire. Écartés : 32a81f6f (les mêmes formes, nombres positifs seulement) et les variations voisines de 54107079."),
 dict(p=P1, g='Factoriser', r=FAC, t='Cours', m=[], ecrire=[
  ("C3. Carte « factoriser » : factoriser, c'est transformer une somme en produit ; ka + kb = k(a + b) et ka − kb = k(a − b) ; on repère le facteur commun k ; « le plus possible » : le plus grand facteur commun (12x + 18 = 6(2x + 3), pas 2(6x + 9)) ; un terme égal au facteur commun laisse 1 (5x + 5 = 5(x + 1)) ; on vérifie en développant — 4-070", 0),
  ("C4. Vrai ou faux, 3 var. : factoriser, c'est écrire une somme sous forme de produit (vrai) ; 7x + 7 = 7x (faux : 7(x + 1)) ; 2(6x + 9) est la factorisation la plus poussée de 12x + 18 (faux : 6(2x + 3)) ; nombres tirés — 4-070", 3)],
  note="1 carte + 3 questions : la définition, le 1 oublié, le plus grand facteur commun."),
 dict(p=P1, g='Factoriser', r=FAC, t='Méthodes', m=[], ecrire=[
  ("M2. Choix simple, 3 var., sans calcul : « Pour factoriser ka + kb, on cherche d'abord… » → le facteur commun aux deux termes (pièges : le plus grand des deux nombres ; la somme des coefficients ; la lettre seulement) ; « Pour vérifier une factorisation, on… » → développe le résultat et on compare avec l'expression de départ (pièges : remplace la lettre par 0 ; vérifie que le résultat contient une parenthèse ; refactorise le résultat) ; « Pour factoriser 6x + 15 le plus possible, on met en facteur… » → 3, le plus grand diviseur commun de 6 et 15 (pièges : 6 ; x ; 15) ; nombres tirés — 4-070", 3)],
  note="3 questions, sans calcul : repérer le facteur commun, vérifier en développant, le plus grand facteur commun."),
 dict(p=P1, g='Factoriser', r=FAC, t='Applications', m=[('3abfcd7b', 2, [0, 1, 2, 3]), ('d7f2568a', 2, [0, 1, 2, 3]), ('dac2e771', 2, [0, 1, 2, 3]), ('11607586', 1, [0, 1]), ('2120ce5f', 2, [0, 1, 2, 3])], ecrire=[],
  note="9 questions, du plus simple au plus poussé : le plus grand facteur commun (3abfcd7b), factoriser k(x + b) (d7f2568a), le 1 qui reste (dac2e771), le plus possible (11607586), un facteur avec la lettre, ky(…) (2120ce5f v0–v3 ; v4–v7, avec y², écartées : même geste). Écartés : 39c5bcfa (redit 3abfcd7b) et les modèles de 5e (Préparation)."),
 dict(p=P1, g='Calculer astucieusement', r=CL, t='Problèmes', m=[], ecrire=[
  ("P1. Problèmes, 2 var. : calcul mental 23 × 101 = 23 × 100 + 23 × 1 (case : le résultat) ; un rectangle de largeur k et de longueur x + b, partagé en deux : aire = k(x + b) = kx + kb (case : l'aire développée) ; nombres tirés ; trois erreurs prévues par case — 4-022", 2),
  ("P2. Problèmes, 2 var. : calcul mental 37 × 8 + 37 × 2 = 37 × 10 (case : le résultat) ; k objets à a € et k objets à b € : prix total k × a + k × b = k(a + b) (case : le prix) ; nombres tirés ; trois erreurs prévues par case — 4-070", 2)],
  note="4 questions : la distributivité sert à calculer vite et à lire une aire ou un prix de deux façons. Rien de publié en 4e ; groupe rangé sous « Calcul littéral » (développer et factoriser)."),
 dict(p=P1, g=None, r=CL, t='Bilan',
  m=[('54107079', 2, DEV_V), ('3abfcd7b', 1, [0, 1, 2, 3]), ('d7f2568a', 1, [0, 1, 2, 3]), ('dac2e771', 1, [0, 1, 2, 3]), ('2120ce5f', 1, [0, 1, 2, 3])],
  ecrire=[("C2", 1), ("M1", 1), ("C4", 1), ("M2", 1), ("P1", 1), ("P2", 1)],
  note="6 de l'existant + 6 neufs → 12 questions ; au moins une par série de la partie ; bilan rangé sous « Calcul littéral », nœud commun de « développement » et « factorisation »."),
 # ---------- Partie 2 : Formules et preuves ----------
 dict(p=P2, g='Pairs, impairs et aires', r=CL, t='Cours', m=[('9a06de2e', 2, [0, 1]), ('050c8807', 1, [3])], ecrire=[
  ("C5. Carte « produire une formule » : n entier ; 2n est pair, 2n + 1 est impair ; n et n + 1 sont consécutifs ; 3n est un multiple de 3 ; l'aire d'un triangle de base b et de hauteur h est b × h ÷ 2 ; tester une formule : la calculer pour des valeurs simples, vérifier l'unité (une aire est un produit de deux longueurs) — 4-021", 0)],
  note="1 carte + 3 questions : quelle expression est toujours paire, toujours impaire (9a06de2e v0, v1), quelle formule pour l'aire d'un triangle (050c8807 v3) : trois « À savoir » à choix, donc en Cours."),
 dict(p=P2, g='Pairs, impairs et aires', r=CL, t='Méthodes', m=[], ecrire=[
  ("M3. Choix simple, 3 var., sans calcul : « Pour tester une formule d'aire proposée, on… » → la calcule pour des valeurs dont on connaît l'aire (pièges : vérifie qu'elle contient toutes les lettres ; la développe ; compte ses termes) ; « Une formule d'aire s'écrit a + b. Elle est fausse car… » → une aire est un produit de deux longueurs (pièges : elle est trop courte ; elle n'a pas de parenthèse ; a et b sont des lettres) ; « Pour écrire un nombre impair quelconque, on écrit… » → 2n + 1 avec n entier (pièges : n + 1 ; 3n ; 2n − 2) ; lettres tirées — 4-075", 3)],
  note="3 questions, sans calcul : tester la vraisemblance d'une formule (le mot du BO), et écrire un nombre impair."),
 dict(p=P2, g='Pairs, impairs et aires', r=CL, t='Applications', m=[('9a06de2e', 3, [2, 3, 4]), ('050c8807', 3, [0, 1, 2, 4])], ecrire=[],
  note="6 questions : le pair suivant, l'impair suivant, réfuter « n + 1 est impair » (9a06de2e v2–v4, 4-021) ; l'aire d'un triangle (hauteur intérieure, extérieure), d'une maison, la formule appliquée (050c8807, 4-075)."),
 dict(p=P2, g='Démontrer avec des lettres', r=CL, t='Cours', m=[], ecrire=[
  ("C6. Carte « démontrer avec des lettres » : des exemples ne prouvent pas une propriété générale ; un seul contre-exemple suffit à la réfuter ; pour démontrer, on nomme le nombre quelconque (n entier), on écrit l'expression, on la transforme (développer, réduire, factoriser) et on conclut : 2 × (…) est pair, 3 × (…) est un multiple de 3 — 4-023", 0),
  ("C7. Vrai ou faux, 3 var. : vérifier une propriété sur trois exemples suffit à la démontrer (faux) ; un seul contre-exemple suffit à prouver qu'une affirmation est fausse (vrai) ; pour tout entier n, 2(n + k) est pair (vrai) ; nombres tirés — 4-023", 3)],
  note="1 carte + 3 questions : exemple ou preuve, contre-exemple, ce que dit un facteur 2."),
 dict(p=P2, g='Démontrer avec des lettres', r=CL, t='Méthodes', m=[('c18da717', 2, [2, 3, 4, 5])], ecrire=[
  ("M4. Choix simple, 3 var., sans calcul : « Pour prouver que N est un multiple de k, on cherche à l'écrire… » → k × (un entier) (pièges : k + (un entier) ; avec n = k ; N ÷ k pour une valeur) ; « Pour prouver que la somme de deux nombres impairs est paire, on les écrit… » → 2n + 1 et 2m + 1, n et m entiers (pièges : 3 et 5 ; n et n + 1 ; 2n et 2m) ; « Pour prouver que deux programmes de calcul donnent toujours le même résultat, on… » → écrit chacun en fonction de x et on compare les expressions réduites (pièges : les essaie avec 1, 2 et 3 ; compare leurs nombres d'étapes ; les essaie avec 0) ; nombres tirés — 4-023", 3)],
  note="5 questions : quel contre-exemple réfute une affirmation (c18da717, 5e, v2–v5 ; v0, v1 redisent la même affirmation), puis M4 : comment écrire ce qu'on veut prouver."),
 dict(p=P2, g='Démontrer avec des lettres', r=CL, t='Démonstrations', m=[('43c4f21f', 5, [0, 1, 2, 3, 4])], ecrire=[
  ("D1. Étapes à ranger, 3 var. : la somme de deux entiers consécutifs est impaire (n + (n + 1) = 2n + 1) ; la somme de deux impairs est paire ((2n + 1) + (2m + 1) = 2(n + m + 1)) ; deux programmes donnent le même résultat (k(x + a) − ka = kx) ; nombres tirés — 4-023", 3)],
  note="8 questions, du point 4-023 (utiliser le calcul algébrique pour produire des démonstrations) : les cinq étapes publiées (43c4f21f) puis trois démonstrations à remettre dans l'ordre (D1). Hors bilan."),
 dict(p=P2, g=None, r=CL, t='Bilan',
  m=[('9a06de2e', 2, [0, 1, 2, 3, 4]), ('050c8807', 2, [0, 1, 2, 4]), ('c18da717', 1, [2, 3, 4, 5])],
  ecrire=[("M3", 1), ("C7", 1), ("M4", 1)],
  note="5 de l'existant + 3 neufs → 8 questions ; au moins une par série de la partie, sauf Démonstrations (aucune démonstration dans un bilan) ; C7 et M4 parlent de la démarche sans la faire."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["5"]).
PREPARATION = [
 dict(titre="Réduire, développer et factoriser en 5e",
  m=[('ee9256c0', 2, [0, 1, 3, 4]), ('378f7535', 2), ('08a3f943', 1, [3, 4, 5]), ('d4679e2d', 1), ('9231b54b', 1, [0, 1, 2, 3])],
  note="7 questions de 5e, sans Cours (le chapitre 11 de 5e, calcul littéral, n'est pas fait) : somme ou produit (ee9256c0), réduire une somme (378f7535), x × x et 3 × x × x (08a3f943 v3–v5, l'automatisme x × x = x² du BO de 4e), développer et factoriser sans relatifs (d4679e2d, 9231b54b v0–v3)."),
]

# Modèles publiés de 4e repris sans erreur prévue : erreurs prévues ajoutées dans le lot (numéros depuis 0).
COMPLETER = {
 '54107079': "v0, v2, v4, v6, v8, v12, v16, v17 (second terme oublié, k(a + b) = ka + b ; signe du second produit ; x × x pris pour 2x)",
 '3abfcd7b': "v0–v3 (un diviseur commun plus petit ; le coefficient de la lettre ; le terme constant)",
 'd7f2568a': "v0–v3 (facteur gardé dans la parenthèse, 2(2z + 18) ; second terme non divisé ; signe changé)",
 'dac2e771': "v0–v3 (le 1 oublié, a(bc) ; 0 au lieu de 1 ; terme non divisé)",
 '11607586': "v0, v1 (facteur commun non maximal ; second terme non divisé ; signe changé)",
 '2120ce5f': "v0–v3 (la lettre oubliée en facteur ; le nombre seul ; y² mal divisé)",
 '9a06de2e': "v2, v3 (2n + 1 au lieu de 2n + 2 ; 2n + 2 au lieu de 2n + 3 ; n + 1) — v0, v1, v4 sont des choix",
 '050c8807': "v0, v1, v2, v4 (b × h sans le ÷ 2 ; b + h ; dans la maison, le toit compté en entier) — v3 est un choix",
 '43c4f21f': "v0, v2 (3n ; 3n + 2 ; terme constant oublié dans le programme) — v1, v3, v4 sont des choix",
}

ECARTES = {
 '32a81f6f (4e)': "Développer : les mêmes formes que 54107079, nombres positifs seulement",
 '39c5bcfa (4e)': "Trouver le plus grand facteur commun : redit 3abfcd7b",
 '2120ce5f v4–v7': "factoriser 36y² + 48 : le même geste que v0–v3, avec y² ; quatre variations suffisent",
 'c18da717 v0, v1': "« n² est plus grand que n » deux fois : v2–v5 varient les affirmations",
 'modèles de 3e (développement, factorisation, opposé)': "double distributivité, facteur (x + 3) : niveau suivant",
 'réduction, substitution (4e, 5e)': "554496dd, 8af22815 (4e et 5e, sans point) : la Préparation garde réduire et x × x ; la substitution sert au chapitre des équations (tester une valeur)",
}

PLUS_LOIN = "Le BO ne liste ni démonstration précise ni approfondissement : la série Démonstrations vient du point 4-023 (« utiliser le calcul algébrique pour produire des démonstrations »). Pas d'Algorithmes : aucun point de pensée informatique n'est rattaché au chapitre (conjecturer au tableur, 4-026, est au chapitre 10)."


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
         "<p>Chapitre 8 de 4e, 5 points : 4-022 (développer avec la distributivité simple), 4-070 (factoriser), 4-021 (formules : pairs et impairs), 4-075 (formules : aires), 4-023 (démontrer avec le calcul algébrique). "
         "Deux parties : on apprend à transformer une expression (développer, factoriser), puis on s'en sert pour écrire des formules et prouver des propriétés générales (3n + 3 = 3(n + 1)). Tout est sous « Calcul littéral » ; chaque groupe est rangé sous le nœud de ses points (« développement », « factorisation », sinon « Calcul littéral »). "
         "Titres : <i>4e · &lt;groupe&gt; · &lt;type&gt;</i> ; bilans : <i>4e · &lt;partie&gt; · Bilan</i>. Aucun titre ne reprend ceux du chapitre 6 (« Écrire une formule »).</p>",
         "<table><tr><th>Partie</th><th>Groupe</th><th>Notion</th><th>Type</th><th>Modèles publiés</th><th>À écrire</th><th>Recommandation</th></tr>"]
    for s in S:
        ecr = [e[0] + (f" ×{e[1]}" if e[1] and '.' not in e[0][:4] else '') for e in s['ecrire']]
        o.append("<tr>" + "".join(f"<td>{c}</td>" for c in [
            html.escape(s['p']), html.escape(s['g'] or '—'), html.escape(s['r']), s['t'], mods(s['m']) or '—',
            "<ul>" + "".join(li(x) for x in ecr) + "</ul>" if ecr else '—', html.escape(s['note'])]) + "</tr>")
    o.append("</table><h3>Préparation (niveau 5)</h3><ul>")
    for p in PREPARATION:
        o.append(f"<li><b>{html.escape(p['titre'])}</b> : {mods(p['m'])} — {html.escape(p['note'])}</li>")
    o.append("</ul><h3>Publiés de 4e à compléter (erreurs prévues)</h3><ul>")
    o += [f"<li><code>{html.escape(k)}</code> : {html.escape(v)}</li>" for k, v in COMPLETER.items()]
    o.append("</ul><h3>Écartés</h3><ul>")
    o += [f"<li><code>{html.escape(k)}</code> : {html.escape(v)}</li>" for k, v in ECARTES.items()]
    o.append(f"</ul><p>{html.escape(PLUS_LOIN)}</p><h2>Les modèles publiés retenus</h2>")
    print("\n".join(o))
