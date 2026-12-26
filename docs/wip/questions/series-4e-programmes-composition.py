# Découpage et composition des séries de « Suivre et remonter un calcul : les programmes de calcul » (4e)
# m = (id8, quantité[, variations]) ; « ecrire » = modèles à écrire (id provisoire, quantité ; 0 = carte) ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Sortie : l'introduction HTML de la page à cocher (python3 <ce fichier> > intro.html) ;
# `python3 <ce fichier> --total` : nombre de questions par série et total (jamais compté à la main).
import html
import sys

P1 = 'Programmes de calcul'
P2 = 'Relier deux grandeurs'
GF = 'Généralités sur les fonctions'
S = [
 # ---------- Partie 1 : Programmes de calcul ----------
 dict(p=P1, g='Appliquer un programme de calcul', r=GF, t='Cours', m=[], ecrire=[
  ("C1. Carte « appliquer un programme de calcul » : on fait les étapes dans l'ordre, chacune sur le résultat de la précédente ; « multiplier le résultat par 3 » porte sur tout le résultat : avec le nombre choisi x, « multiplier par 2, ajouter 5, multiplier le résultat par 3 » donne (2x + 5) × 3, et non 2x + 5 × 3 ; un nombre négatif s'écrit entre parenthèses ((−4) × 2, (−3)²) ; avec une lettre, le résultat est une expression — 4-060", 0),
  ("C2. Vrai ou faux, 4 var. : « choisir x, ajouter a, multiplier par b » donne x + a × b (faux : (x + a) × b) ; « choisir x, ajouter a, élever au carré » donne (x + a)² (vrai) ; appliqué à −k, « multiplier par 2, ajouter 1 » donne 2 × (−k) + 1 (vrai) ; « ajouter 5 puis multiplier par 2 » et « multiplier par 2 puis ajouter 5 » donnent toujours le même résultat (faux) ; nombres tirés — 4-081", 4)],
  note="1 carte + 4 questions : l'ordre des étapes, les parenthèses quand une étape porte sur tout le résultat, le nombre négatif."),
 dict(p=P1, g='Appliquer un programme de calcul', r=GF, t='Méthodes', m=[], ecrire=[
  ("M1. Choix simple, 3 var., sans calcul : « Pour écrire en fonction de x le résultat de « multiplier par a, ajouter b, multiplier le résultat par c », on écrit… » → (a x + b) × c (pièges : a x + b × c ; a x + b + c ; a × b × c × x) ; « Pour appliquer « ajouter a, élever au carré » au nombre −k, on calcule… » → (−k + a)² (pièges : −k + a² ; (−k)² + a ; −(k + a)²) ; « Pour savoir lequel de deux programmes donne le plus grand résultat pour le nombre n, on… » → applique chacun à n, puis compare les résultats (pièges : compare les nombres des étapes ; prend celui qui a le plus d'étapes ; applique le premier à n et le second au résultat) ; nombres tirés — 4-060", 3)],
  note="3 questions, sans calcul : la traduction avec parenthèses, l'ordre sur un nombre négatif, la comparaison de deux programmes."),
 dict(p=P1, g='Appliquer un programme de calcul', r=GF, t='Applications', m=[('edcc194a', 4, [0, 1, 2, 3]), ('15dd2a0f', 4, [0, 1, 2, 3])], ecrire=[],
  note="8 questions : à un nombre (edcc194a : relatif, carré, décimal, comparer deux programmes, 4-060) puis à la lettre x (15dd2a0f : expression, forme développée, choix de l'expression, « soustraire le nombre choisi », 4-081). Deux modèles seulement, mais chacun tire ses 4 variations différentes."),
 dict(p=P1, g='Remonter un programme de calcul', r=GF, t='Cours', m=[], ecrire=[
  ("C3. Carte « remonter un programme de calcul » : on part du résultat et on défait les étapes dans l'ordre inverse, la dernière d'abord ; chaque étape se défait par l'opération réciproque (ajouter 5 ↔ soustraire 5 ; multiplier par 3 ↔ diviser par 3) ; on vérifie en appliquant le programme au nombre trouvé — 4-061", 0),
  ("C4. Vrai ou faux, 3 var. : pour défaire « multiplier par a », on soustrait a (faux : on divise par a) ; pour remonter, on défait d'abord la première étape (faux : la dernière) ; pour défaire « soustraire a », on ajoute a (vrai) ; nombres tirés — 4-061", 3)],
  note="1 carte + 3 questions : l'ordre inverse et l'opération réciproque."),
 dict(p=P1, g='Remonter un programme de calcul', r=GF, t='Méthodes', m=[('bd2aa548', 1, [2])], ecrire=[
  ("M2. Choix simple, 3 var., sans calcul : « On a multiplié par a, puis ajouté b, et on obtient r. Le nombre de départ est… » → (r − b) ÷ a (pièges : r ÷ a − b ; (r + b) ÷ a ; r × a − b) ; « On a ajouté a, multiplié par b, soustrait c, et on obtient r » → (r + c) ÷ b − a (pièges : (r − c) ÷ b − a ; (r + c) × b − a ; r ÷ b + c − a) ; « On a divisé par a, puis soustrait b » → (r + b) × a (pièges : r × a + b ; (r − b) × a ; (r + b) ÷ a) ; nombres tirés — 4-061", 3)],
  note="4 questions, sans calcul : « que faire en premier ? » (bd2aa548 v2, un choix : il va en Méthodes), puis M2, le calcul qui remonte le programme, à deux et trois étapes."),
 dict(p=P1, g='Remonter un programme de calcul', r=GF, t='Applications', m=[('bd2aa548', 3, [0, 1, 3])], ecrire=[],
  note="3 questions : remonter deux étapes, trois étapes, une division (bd2aa548 v0, v1, v3, nombres de départ relatifs). Pas plus : trois questions qui comptent."),
 dict(p=P1, g='Programmer avec une variable', r='variables et affectation', t='Algorithmes', m=[('20cb9b55', 3, [0, 1, 4]), ('01109f75', 2, [0, 2]), ('25991652', 1, [0, 1, 2]), ('d43fda5a', 2, [0, 1, 2])], ecrire=[],
  note="8 questions, du point 4-067 (manipuler une variable) : faire tourner un programme (20cb9b55 v0 score, v1 doublement, v4 l'instruction qui manque), l'écrire en blocs (01109f75 v0 prix, v2 bactéries), la spirale de la tortue (25991652), modifier un programme (d43fda5a, laissé hors de la Translation pour ce chapitre, cf. journal d'année). Faire tourner puis écrire : une progression, on garde les deux. Écartés : 20cb9b55 v2, v3 (compteur de 6 au dé : une condition, pas une variable de calcul) et 01109f75 v1 (table de multiplication, une boucle)."),
 dict(p=P1, g=None, r=GF, t='Bilan',
  m=[('edcc194a', 2, [0, 1, 2, 3]), ('15dd2a0f', 2, [0, 1, 2, 3]), ('bd2aa548', 2, [0, 1, 2, 3])],
  ecrire=[("C2", 1), ("M1", 1), ("C4", 1), ("M2", 1)],
  note="6 de l'existant + 4 neufs → 10 questions ; au moins une par série de la partie, sauf Algorithmes (règle : aucun programme dans un bilan) ; bilan rangé sous « Généralités sur les fonctions »."),
 # ---------- Partie 2 : Relier deux grandeurs ----------
 dict(p=P2, g='Écrire une formule', r=GF, t='Cours', m=[], ecrire=[
  ("C5. Carte « une formule » : quand une grandeur dépend d'une autre, une formule donne l'une en fonction de l'autre ; P(n) se lit « P de n » : c'est la valeur de P pour n (P(3) = prix de 3 places), pas P × n ; une part payée une seule fois s'ajoute, une part payée par unité se multiplie : P(n) = 8n + 2 ; une quantité qui diminue se soustrait : V(t) = 200 − 5t ; pour trouver la formule, on écrit le calcul pour un nombre précis (10 places), puis on remplace ce nombre par la lettre — 4-062", 0),
  ("C6. Vrai ou faux, 3 var. : P(3) est le prix de 3 places (vrai) ; P(3) veut dire P × 3 (faux) ; une place à a €, plus b € de frais payés une fois : P(n) = (a + b)n (faux : a n + b) ; nombres tirés — 4-062", 3)],
  note="1 carte + 3 questions : la notation P(n), la part fixe et la part par unité."),
 dict(p=P2, g='Écrire une formule', r=GF, t='Méthodes', m=[], ecrire=[
  ("M3. Choix simple, 3 var., sans calcul : « Pour trouver la formule du prix de n places, on peut d'abord… » → écrire le calcul du prix de 10 places, puis remplacer 10 par n (pièges : additionner tous les nombres de l'énoncé ; multiplier chaque nombre de l'énoncé par n ; essayer des formules au hasard) ; « Les frais de b € se paient une seule fois. Dans la formule, b… » → s'ajoute, sans être multiplié par n (pièges : est multiplié par n ; se soustrait ; ne compte pas) ; « La cuve perd a litres par minute. Dans la formule, a t… » → se soustrait du volume de départ (pièges : s'ajoute au volume de départ ; multiplie le volume de départ ; remplace le volume de départ) ; nombres tirés — 4-062", 3)],
  note="3 questions, sans calcul : passer par un exemple, la part fixe, la quantité qui diminue."),
 dict(p=P2, g='Écrire une formule', r=GF, t='Applications', m=[('cb545bd7', 7, [0, 1, 2, 3, 4, 5, 6])], ecrire=[],
  note="7 questions, un seul modèle (cb545bd7, 4-062) dont les 7 variations sont 7 situations : taxi, aire et périmètre d'un rectangle, réservoir, cinéma (choix), abonnés, facture d'eau."),
 dict(p=P2, g='Formule, tableau et graphique', r=GF, t='Cours', m=[], ecrire=[
  ("C7. Carte « formule, tableau, graphique » : trois façons de dire comment une grandeur dépend d'une autre ; le tableau donne quelques valeurs calculées par la formule ; sur le graphique, la grandeur de départ se lit sur l'axe horizontal, la grandeur qui en dépend sur l'axe vertical ; le point (3 ; P(3)) représente « pour 3, P vaut P(3) » ; pour placer un point, on calcule d'abord la valeur par la formule — 4-064", 0),
  ("C8. Vrai ou faux, 3 var. : sur le graphique du prix en fonction du nombre de places, le nombre de places se lit sur l'axe horizontal (vrai) ; le point (2 ; k) veut dire que k places coûtent 2 € (faux) ; le tableau et la formule P(n) = a n + b donnent le même prix pour n = 2 (vrai) ; nombres tirés — 4-064", 3)],
  note="1 carte + 3 questions : les axes, le sens d'un point, l'accord entre formule et tableau."),
 dict(p=P2, g='Formule, tableau et graphique', r=GF, t='Méthodes', m=[], ecrire=[
  ("M4. Choix simple, 3 var., sans calcul : « Pour placer le point du graphique pour n = k, on… » → calcule P(k), puis place le point d'abscisse k et d'ordonnée P(k) (pièges : place le point d'abscisse P(k) et d'ordonnée k ; place le point (k ; k) ; place le point (0 ; P(k))) ; « Pour lire sur le graphique le volume au bout de k minutes, on… » → part de k sur l'axe horizontal, monte jusqu'à la courbe et lit l'ordonnée (pièges : part de k sur l'axe vertical ; lit le volume au départ ; lit la plus grande valeur) ; « Pour compléter le tableau de valeurs de P(h) = a h + b, on… » → remplace h par chaque valeur du tableau dans la formule (pièges : ajoute a d'une case à l'autre en partant de b ; multiplie la première valeur par h ; recopie a et b) ; nombres tirés — 4-063", 3)],
  note="3 questions, sans calcul : placer un point, lire une valeur, remplir un tableau. Le deuxième piège du tableau (ajouter a d'une case à l'autre) n'est faux que si les valeurs ne se suivent pas : les tirages le garderont (h = 1, 3, 6)."),
 dict(p=P2, g='Formule, tableau et graphique', r=GF, t='Applications', m=[('46ca97e7', 4, [0, 1, 2, 3]), ('e678f1d0', 5, [0, 1, 2, 3, 4])], ecrire=[],
  note="9 questions : placer les points d'un graphique depuis une formule ou un tableau, choisir le graphique (46ca97e7, 4-063) ; compléter un tableau, lire un graphique, choisir la formule ou le tableau, sens de variation (e678f1d0, 4-064). Un peu plus d'une dizaine n'est pas nécessaire : 9."),
 dict(p=P2, g=None, r=GF, t='Bilan',
  m=[('cb545bd7', 2, [0, 1, 2, 3, 4, 5, 6]), ('46ca97e7', 1, [0, 1, 2, 3]), ('e678f1d0', 2, [0, 1, 2, 3, 4])],
  ecrire=[("C6", 1), ("M3", 1), ("C8", 1), ("M4", 1)],
  note="5 de l'existant + 4 neufs → 9 questions ; au moins une par série de la partie ; bilan rangé sous « Généralités sur les fonctions »."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["5"]).
PREPARATION = [
 dict(titre='Programmes de calcul et formules de 5e',
  m=[('eca43ba8', 2, [0, 1, 2, 3, 4, 5]), ('091c2784', 2, [0, 1, 2]), ('2cc9db57', 2, [0, 1, 2, 3]), ('5e4f9ecf', 1, [0, 1, 2])],
  note="7 questions de 5e : ce que représente 2n, n², n + 1 (eca43ba8, choix) ; traduire un programme en une expression avec parenthèses (091c2784) ; écrire une formule reliant deux grandeurs (2cc9db57) ; remplir un tableau de valeurs à partir d'une formule (5e4f9ecf). Aucun Cours de 5e sur ces notions : à ajouter en tête quand il existera."),
]

# Modèles publiés repris sans erreur prévue : erreurs prévues ajoutées dans le lot (numéros depuis 0).
COMPLETER = {
 'edcc194a': "v2 (départ décimal : 4 × 2,5 mal calculé ; −a oublié ; × 3 sur le seul dernier terme) — v0, v1 en ont déjà ; v3 est un choix",
 'bd2aa548': "v3 (on multiplie puis on ajoute dans l'ordre : r × a + b ; r ÷ a + b ; (r − b) × a) — v0, v1 en ont déjà ; v2 est un choix",
 '15dd2a0f': "v0, v1, v3 (parenthèses oubliées : a x + b × c ; c seulement sur a x ; a c x + b ; v3 : « soustraire le nombre choisi » oublié ou soustrait de b seul)",
 'cb545bd7': "v2 (périmètre : x + x + a ; 2x + a ; 2(x + a) écrit 2x + a) — les autres en ont, v4 est un choix",
 '20cb9b55': "v0, v1 (une itération de trop ou de moins ; s0 oublié ; a × 2 × k au lieu de a × 2ᵏ) — v4 est un choix ; v2, v3 écartées",
 '2cc9db57, 5e4f9ecf (5e, Préparation)': "seulement si David le veut (question 3) : 2cc9db57 v0 à v3 (k + n ; n seul ; part fixe multipliée) ; 5e4f9ecf v0 à v2 (2 × c pour c² ; une case décalée)",
}

ECARTES = {
 '554496dd (4e)': "substituer dans une expression à nombres négatifs : calcul littéral (chapitre 8), sans point de ce chapitre",
 '9815bed5, 6f196b0c, 11aa8848, 091c2784 seul (5e)': "écrire le double, le carré… et substituer : Préparation limitée à 7 questions, eca43ba8 dit la même chose en choix",
 '57bf8629, 6bf5ca7e, 4cf28652 (5e, Algorithmes)': "programmes de calcul en blocs de 5e : 01109f75 et d43fda5a, de 4e, les remplacent",
 '98f54315, 42881663 (CM2)': "exécuter un programme de calcul : couvert par edcc194a",
 '7c7b7593, 6ad254b4 (3e)': "image par une formule, formule-tableau-courbe : niveau suivant, pas emprunté",
}

PLUS_LOIN = "Le BO ne liste ni démonstration ni approfondissement pour ces points : ni Démonstrations, ni « Pour aller plus loin ». Une série Algorithmes, car un point du chapitre est d'algorithmique (4-067, manipuler une variable). Pas de Problèmes : les situations à modéliser (taxi, réservoir, facture) sont les Applications de « Écrire une formule »."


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
         "<p>Chapitre 6 de 4e, 7 points : 4-060 (appliquer un programme à un nombre), 4-081 (à une variable), 4-061 (remonter un programme), 4-062 (produire une formule), 4-063 (représenter par un graphique), 4-064 (formule, graphique et tableau traduisent la dépendance), 4-067 (manipuler une variable, algorithmique). "
         "Deux parties : Programmes de calcul ; Relier deux grandeurs. Les six points de fonctions sont rangés sur le même nœud, « Généralités sur les fonctions », sans sous-notion qui leur convienne : toutes les séries y sont rangées, avec un nom de groupe ; la série Algorithmes est sous « variables et affectation ». Titres : <i>4e · &lt;groupe&gt; · &lt;type&gt;</i> ; bilans : <i>4e · &lt;partie&gt; · Bilan</i>.</p>",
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
