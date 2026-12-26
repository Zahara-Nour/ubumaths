# Découpage et composition des séries de « Comparer des séries : moyenne, médiane, étendue » (4e)
# m = (id8, quantité[, variations]) ; « ecrire » = modèles à écrire (id provisoire, quantité ; 0 = carte) ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Sortie : l'introduction HTML de la page à cocher (python3 <ce fichier> > intro.html) ;
# `python3 <ce fichier> --total` : nombre de questions par série et total (jamais compté à la main).
import html
import sys

P1 = 'Calculer les indicateurs'
P2 = 'Interpréter et comparer'
MOY = 'moyenne'
MED = 'médiane'
ETE = 'étendue'
IND = 'Indicateurs'
S = [
 # ---------- Partie 1 : Calculer les indicateurs ----------
 dict(p=P1, g='Moyenne', r=MOY, t='Cours', m=[], ecrire=[
  ("C1. Carte « la moyenne pondérée » : moyenne = somme des valeurs ÷ effectif total ; avec un tableau d'effectifs ou un diagramme en barres, chaque valeur compte autant de fois que son effectif : (x₁ × n₁ + x₂ × n₂ + …) ÷ (n₁ + n₂ + …) ; des coefficients jouent le rôle des effectifs ; la moyenne est entre la plus petite et la plus grande valeur, mais n'est pas forcément une valeur de la série ; un exemple chiffré — 4-039", 0),
  ("C2. Vrai ou faux, 3 var. : avec un tableau d'effectifs, on divise par le nombre de valeurs différentes (faux : par l'effectif total) ; la moyenne est toujours comprise entre la plus petite et la plus grande valeur (vrai) ; une note de coefficient 2 compte comme deux notes de coefficient 1 (vrai) — 4-039", 3)],
  note="1 carte + 3 questions : la formule avec effectifs, la division par l'effectif total, les coefficients. Aucun Cours de moyenne publié en 4e ni en 5e."),
 dict(p=P1, g='Moyenne', r=MOY, t='Méthodes', m=[], ecrire=[
  ("M1. Choix simple, 3 var., sans calcul : tableau d'effectifs (notes 8, 12, 15, effectifs 3, 5, 2) « pour la moyenne, on calcule… » → (8 × 3 + 12 × 5 + 15 × 2) ÷ 10 (pièges : (8 + 12 + 15) ÷ 3 ; (8 × 3 + 12 × 5 + 15 × 2) ÷ 3 ; (3 + 5 + 2) ÷ 3) ; notes à coefficients 1, 2, 3 → (p × 1 + q × 2 + r × 3) ÷ 6 (pièges : ÷ 3 ; (p + q + r) ÷ 3 ; (p + q + r) ÷ 6) ; diagramme en barres → la hauteur d'une barre est l'effectif de la valeur écrite dessous (pièges : la valeur ; le rang ; le total) ; nombres tirés — 4-039", 3)],
  note="3 questions, sans calcul : quel calcul pour une série à effectifs, à coefficients, lue sur un diagramme."),
 dict(p=P1, g='Moyenne', r=MOY, t='Applications', m=[('c2497d96', 6, [0, 1, 2, 3, 4, 5])], ecrire=[],
  note="6 questions (c2497d96, 4-039, toutes ses variations) : tableau d'effectifs, diagramme en barres, données brutes répétées, coefficients, arrondi au dixième, note à obtenir pour une moyenne donnée."),
 dict(p=P1, g='Médiane', r=MED, t='Cours', m=[('e8990535', 1, [0])], ecrire=[
  ("C3. Carte « la médiane d'une petite série » : on range les valeurs dans l'ordre croissant ; effectif impair : la valeur du milieu, autant de valeurs avant qu'après (7 valeurs → la 4e) ; effectif pair : on prend la moyenne des deux valeurs du milieu (8 valeurs → moyenne des 4e et 5e) ; au moins la moitié des valeurs sont inférieures ou égales à la médiane, au moins la moitié supérieures ou égales — 4-040, 4-077", 0),
  ("C4. Vrai ou faux, 3 var. : pour trouver la médiane, on range d'abord les valeurs (vrai) ; la médiane est toujours une valeur de la série (faux : 8 valeurs, moyenne des deux du milieu) ; la médiane et la moyenne d'une série sont toujours égales (faux) — 4-040", 3)],
  note="1 carte + 4 questions : ranger d'abord, effectif pair ou impair, médiane ≠ moyenne, et ce que dit une médiane (e8990535 v0, « Quelle affirmation est vraie ? » : un À savoir à choix, donc en Cours)."),
 dict(p=P1, g='Médiane', r=MED, t='Méthodes', m=[], ecrire=[
  ("M2. Étapes à ranger, 2 var. (effectif impair, pair) : ranger les valeurs dans l'ordre croissant ; compter les valeurs ; repérer la valeur du milieu (ou les deux valeurs du milieu) ; conclure (cette valeur, ou la moyenne des deux) — 4-040", 2),
  ("M3. Choix simple, 2 var., sans calcul : « 7 valeurs rangées : la médiane est… » → la 4e valeur (pièges : la 3e ; la 3,5e ; la moyenne des 7 valeurs) ; « 10 valeurs rangées : la médiane est… » → la moyenne des 5e et 6e valeurs (pièges : la 5e ; la 5,5e ; la moyenne de la première et de la dernière) — 4-040", 2)],
  note="4 questions, sans calcul : l'ordre des étapes, puis la place de la médiane selon l'effectif."),
 dict(p=P1, g='Médiane', r=MED, t='Applications', m=[('b2908d52', 3, [0, 1, 2]), ('e8990535', 1, [1])], ecrire=[],
  note="4 questions : série rangée, série à ranger, effectif pair (b2908d52, 4-040) ; combien de valeurs au moins au-dessus de la médiane (e8990535 v1, 4-077)."),
 dict(p=P1, g='Étendue', r=ETE, t='Cours', m=[], ecrire=[
  ("C5. Carte « l'étendue » : étendue = plus grande valeur − plus petite valeur ; avec un tableau d'effectifs, on prend les valeurs, pas les effectifs ; l'étendue mesure la dispersion : plus elle est grande, plus les valeurs sont dispersées ; deux séries de même moyenne peuvent avoir des étendues très différentes — 4-041, 4-078", 0),
  ("C6. Vrai ou faux, 3 var. : l'étendue d'un tableau d'effectifs se calcule avec les effectifs (faux) ; deux séries de même moyenne ont la même étendue (faux) ; une étendue nulle veut dire que toutes les valeurs sont égales (vrai) — 4-078", 3)],
  note="1 carte + 3 questions : la définition, valeurs et non effectifs, ce que mesure l'étendue."),
 dict(p=P1, g='Étendue', r=ETE, t='Méthodes', m=[], ecrire=[
  ("M4. Choix simple, 2 var., sans calcul : « Dans un tableau d'effectifs, pour l'étendue, on soustrait… » → la plus petite valeur de la plus grande (pièges : le plus petit effectif du plus grand ; la première valeur de la dernière, sans regarder si elles sont rangées ; 0 de la plus grande valeur) ; « Pour savoir quelle classe a les notes les plus dispersées, on compare… » → leurs étendues (pièges : leurs moyennes ; leurs médianes ; leurs effectifs) — 4-041, 4-078", 2)],
  note="2 questions, sans calcul : valeurs ou effectifs, quel indicateur pour la dispersion."),
 dict(p=P1, g='Étendue', r=ETE, t='Applications', m=[('4604b429', 4, [0, 1, 2, 3]), ('e4d9eb0f', 2, [0, 1])], ecrire=[],
  note="6 questions : étendue de données brutes, d'un tableau d'effectifs, d'un diagramme en barres, d'une courbe (4604b429, 4-041) ; quel groupe est le plus dispersé, retrouver la plus haute note (e4d9eb0f, 4-078)."),
 dict(p=P1, g='Avec le tableur', r=IND, t='Applications', m=[('5c092e43', 5, [0, 1, 2, 3, 4])], ecrire=[],
  note="5 questions (5c092e43, 4-045) : formule de la moyenne, de la médiane, de l'étendue (=MAX−MIN), le nombre affiché, une autre feuille. Une formule de tableur n'est pas un programme : gardée dans le bilan, comme en 3e."),
 dict(p=P1, g=None, r=IND, t='Bilan',
  m=[('c2497d96', 2, [0, 1, 2, 3, 4, 5]), ('b2908d52', 1, [0, 1, 2]), ('e8990535', 1, [1]), ('4604b429', 2, [0, 1, 2, 3]), ('e4d9eb0f', 1, [0, 1]), ('5c092e43', 1, [0, 1, 2, 3, 4])],
  ecrire=[("C2", 1), ("M1", 1), ("C4", 1), ("M3", 1), ("C6", 1), ("M4", 1)],
  note="8 de l'existant + 6 neufs → 14 questions ; au moins une par série de la partie ; bilan rangé sous « Indicateurs », nœud commun de « moyenne », « médiane » et « étendue »."),
 # ---------- Partie 2 : Interpréter et comparer ----------
 dict(p=P2, g='Valeur extrême', r=IND, t='Cours', m=[], ecrire=[
  ("C7. Carte « une valeur extrême » : ajouter une valeur très grande (ou très petite) change beaucoup la moyenne, peu la médiane (elle se décale au plus d'une demi-place) ; l'étendue augmente ; pour donner une idée de la valeur « habituelle » d'une série qui a une valeur extrême (salaires avec celui du patron), la médiane convient mieux que la moyenne — 4-042", 0),
  ("C8. Vrai ou faux, 3 var. : ajouter une valeur très grande à une série change beaucoup sa moyenne (vrai) ; … change beaucoup sa médiane (faux) ; dans une entreprise où le patron gagne beaucoup plus que les autres, la médiane des salaires donne une meilleure idée du salaire habituel que la moyenne (vrai) — 4-042", 3)],
  note="1 carte + 3 questions : moyenne sensible, médiane robuste, quel indicateur choisir."),
 dict(p=P2, g='Valeur extrême', r=IND, t='Applications', m=[('410c104b', 3, [0, 1, 2])], ecrire=[],
  note="3 questions (410c104b, 4-042) : la nouvelle moyenne, la nouvelle médiane, l'indicateur qui change le plus."),
 dict(p=P2, g='Comparer deux séries', r=IND, t='Méthodes', m=[], ecrire=[
  ("M5. Choix simple, 3 var., sans calcul : « Pour comparer la régularité de deux joueurs, on compare… » → leurs étendues (pièges : leurs moyennes ; leurs meilleurs scores ; leurs nombres de parties) ; « Pour comparer le niveau habituel de deux séries qui ont une valeur extrême, on compare… » → leurs médianes (pièges : leurs moyennes ; leurs étendues ; leurs plus grandes valeurs) ; « Pour savoir quelle équipe a marqué le plus de points en tout, avec des nombres de matchs différents, on calcule… » → moyenne × nombre de matchs pour chacune (pièges : on compare les moyennes ; on compare les médianes ; on compare les étendues) — 4-044", 3)],
  note="3 questions, sans calcul : quel indicateur pour quelle question (régularité, niveau habituel, total)."),
 dict(p=P2, g='Comparer deux séries', r=IND, t='Problèmes', m=[('3afa8d97', 3, [0, 1, 2]), ('10559df3', 3, [0, 1, 2])], ecrire=[
  ("P1. Problème, 2 var. : deux classes, un tableau d'effectifs des notes pour chacune (v1 : un tableau et un diagramme en barres) ; cases : la moyenne de A, la moyenne de B ; trois erreurs prévues par case (moyenne des valeurs sans les effectifs ; somme pondérée divisée par le nombre de valeurs différentes ; moyenne des effectifs) — 4-044", 2)],
  note="8 questions : meilleure moyenne, lire un tableau d'indicateurs, plus grande médiane (3afa8d97, 4-044) ; même moyenne, même médiane ? et une valeur effacée (10559df3, 4-040) ; puis P1 : comparer deux séries à effectifs, où la moyenne pondérée sert."),
 dict(p=P2, g='Problèmes avec les indicateurs', r=IND, t='Problèmes', m=[('7bb351d0', 3, [0, 1, 2])], ecrire=[
  ("P2. Problème, 2 var. : un tableau d'effectifs (v1 : un diagramme en barres) dont un effectif est effacé, l'effectif total est donné ; cases : l'effectif manquant, puis la moyenne ; trois erreurs prévues par case (effectif : le total seul, la somme des effectifs connus ; moyenne : sans les effectifs, divisée par le nombre de valeurs, avec l'effectif manquant oublié) — 4-043", 2)],
  note="5 questions : note à obtenir, somme des notes, moyenne de deux groupes (7bb351d0, 4-043) ; P2 : l'effectif manquant (automatisme du BO de 4e) au service d'une moyenne."),
 dict(p=P2, g=None, r=IND, t='Bilan',
  m=[('410c104b', 1, [0, 1, 2]), ('3afa8d97', 1, [0, 1, 2]), ('10559df3', 1, [0, 1, 2]), ('7bb351d0', 1, [0, 1, 2])],
  ecrire=[("C8", 1), ("M5", 1), ("P1", 1), ("P2", 1)],
  note="4 de l'existant + 4 neufs → 8 questions ; au moins une par série de la partie."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["5"]).
PREPARATION = [
 dict(titre="Moyenne et fréquences en 5e",
  m=[('c73289f0', 2, [0, 1]), ('087c7c9c', 1, [0, 1]), ('8190200a', 1, [0, 1, 2]), ('21ebfb57', 2, [0, 2])],
  note="6 questions de 5e, sans Cours (le chapitre 12 de 5e, statistiques, n'est pas fait) : moyenne de quelques valeurs, entière ou non (c73289f0, 087c7c9c, automatisme du BO de 4e), ce que dit une moyenne (8190200a), une fréquence en fraction et en pourcentage (21ebfb57 v0, v2, automatisme du BO de 4e)."),
]

# Modèles publiés repris sans erreur prévue : erreurs prévues ajoutées dans le lot (numéros depuis 0).
COMPLETER = {
 'c2497d96 (4e)': "v3, coefficients (moyenne sans les coefficients ; somme pondérée ÷ 3 ; somme pondérée non divisée)",
 'e4d9eb0f (4e)': "v1, la plus haute note (l'étendue seule ; la plus basse moins l'étendue ; l'étendue moins la plus basse)",
 '410c104b (4e)': "v0, nouvelle moyenne (l'ancienne moyenne ; somme des sept ÷ 6 ; moyenne de l'ancienne moyenne et de la valeur ajoutée) ; v1, nouvelle médiane (l'ancienne médiane, moyenne des deux du milieu ; la valeur ajoutée ; la 4e valeur de la liste non rangée)",
 '7bb351d0 (4e)': "v1, somme des notes (la moyenne seule ; moyenne + nombre d'élèves ; moyenne ÷ nombre d'élèves)",
 'c73289f0 (5e, Préparation)': "v0, v1 (la somme non divisée ; somme ÷ (n − 1) ; la valeur du milieu)",
 '087c7c9c (5e, Préparation)': "v0, v1 (la somme non divisée ; le quotient tronqué à l'unité ; somme ÷ (n + 1))",
 '21ebfb57 (5e, Préparation)': "v0, v2 (l'effectif seul ; le total sur l'effectif ; l'effectif sur le total des autres)",
}

ECARTES = {
 'modèles de 3e (médiane par effectifs cumulés, quartiles, boîte)': "2eef19dd, f9145921, f51430d2, 96992ea8… : rang (N + 1)/2 et effectifs cumulés, niveau suivant ; les cartes C3 et C4 disent la médiane à la manière de 4e (petite série, données brutes)",
 'modèles de 2de (moyenne, médiane, comparer)': "séries en classes, linéarité, écart interquartile : hors programme de 4e",
 '273050b8 (5e)': "compter des effectifs : la Préparation garde la moyenne et la fréquence, les deux automatismes du BO de 4e qui servent ici",
}

PLUS_LOIN = "Le BO ne liste ni démonstration ni approfondissement (un prolongement historique, Kersseboom, sans exercice) : pas de série Démonstrations ni « Pour aller plus loin ». Pas d'Algorithmes : aucun point de pensée informatique n'est rattaché au chapitre ; le tableur (4-045) est une série Applications."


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
         "<p>Chapitre 9 de 4e, 9 points : 4-039 (moyenne pondérée), 4-040 et 4-077 (médiane, l'interpréter), 4-041 et 4-078 (étendue, l'interpréter), 4-042 (valeur extrême), 4-043 (problèmes), 4-044 (comparer deux séries), 4-045 (tableur). "
         "Deux parties : on apprend à calculer chaque indicateur (moyenne, médiane, étendue, au tableur), puis on s'en sert pour interpréter et comparer (valeur extrême, deux séries, problèmes). Tout est sous « Indicateurs » ; chaque groupe est rangé sous le nœud de ses points (« moyenne », « médiane », « étendue », sinon « Indicateurs ») et porte son nom de groupe (pas de « moyenne » en minuscule entre des groupes nommés). "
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
