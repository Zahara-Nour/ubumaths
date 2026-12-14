# Découpage et composition des séries de « Résumer une série : médiane et quartiles » (3e)
# m = (id8, quantité[, variations]) ; « ecrire » = modèles à écrire (id provisoire, quantité) ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Sortie : l'introduction HTML de la page à cocher (python3 <ce fichier> > intro.html) ;
# `python3 <ce fichier> --total` : nombre de questions par série et total (jamais compté à la main).
import html
import sys

P1 = 'Médiane et quartiles'
S = [
 dict(p=P1, g='Effectifs cumulés', r='fréquences cumulées', t='Applications', m=[('6acde723', 4)], ecrire=[],
  note="4 questions : effectif cumulé d'une valeur (tableau avec ou sans la ligne des cumulés), « au moins k », « moins de k » (6acde723, ses 4 variations)."),
 dict(p=P1, g='Médiane', r='médiane', t='Cours', m=[('e8990535', 1, [0])], ecrire=[
  ("C1. Carte « La médiane » : valeur qui partage la série rangée en deux groupes de même effectif ; au moins la moitié des valeurs sont inférieures ou égales à la médiane, au moins la moitié supérieures ou égales ; N impair : la valeur de rang (N + 1)/2 ; N pair : la moyenne des valeurs de rangs N/2 et N/2 + 1 ; avec un tableau d'effectifs, on lit le rang dans les effectifs cumulés — 3-056", 0),
  ("C2. Vrai ou faux, 3 var. : on range les valeurs avant de chercher la médiane (vrai) ; la médiane est toujours une valeur de la série (faux) ; remplacer la plus grande valeur par une plus grande encore change la médiane (faux) — 3-056", 3)],
  note="1 carte + 4 questions : le sens de la médiane (« au moins la moitié… », e8990535, 4e, variation 0 ; la 1 demande un calcul)."),
 dict(p=P1, g='Médiane', r='médiane', t='Méthodes', m=[], ecrire=[
  ("M1. Trouver la médiane d'une série donnée par un tableau d'effectifs : 4 étapes à ranger (effectif total N ; rang de la médiane ; effectifs cumulés croissants ; première valeur dont l'effectif cumulé atteint ce rang), 2 var. (N impair, N pair) — 3-056", 2),
  ("M2. « L'effectif total est 30 (ou 25). La médiane est… » choix simple, 2 var. : la moyenne des 15e et 16e valeurs (la 13e) ; pièges : la 15e, la 15,5e, la valeur du milieu du tableau — 3-056", 2)],
  note="4 questions, aucune ne fait le calcul."),
 dict(p=P1, g='Médiane', r='médiane', t='Applications', m=[('96992ea8', 5), ('410c104b', 1, [1])], ecrire=[],
  note="6 questions : médiane d'un tableau d'effectifs ou d'un diagramme en barres, N pair et impair (96992ea8, ses 5 variations), médiane après l'ajout d'une valeur extrême (410c104b, 4e, variation 1)."),
 dict(p=P1, g='Quartiles', r='quartiles', t='Cours', m=[], ecrire=[
  ("C3. Carte « Les quartiles » : Q1 est la plus petite valeur de la série telle qu'au moins 25 % des valeurs lui sont inférieures ou égales ; Q3, de même avec 75 % ; rang de Q1 : N/4 arrondi à l'entier supérieur (3N/4 pour Q3) ; Q1 et Q3 sont des valeurs de la série — 3-029", 0),
  ("C4. Vrai ou faux, 3 var. : Q1 est toujours une valeur de la série (vrai) ; environ la moitié des valeurs sont entre Q1 et Q3 (vrai) ; Q3 − Q1 est l'étendue de la série (faux) — 3-029", 3)],
  note="1 carte + 3 questions."),
 dict(p=P1, g='Quartiles', r='quartiles', t='Méthodes', m=[], ecrire=[
  ("M3. « L'effectif total est 30. Q1 est la valeur de rang… » choix simple, 2 var. (Q1 : 8, car 30/4 = 7,5 arrondi au-dessus ; Q3 : 23, car 3 × 30/4 = 22,5) ; pièges : arrondi au-dessous (7, 22), la moyenne des deux rangs voisins, le rang de la médiane — 3-029", 2)],
  note="2 questions."),
 dict(p=P1, g='Quartiles', r='quartiles', t='Applications', m=[('acaa7317', 4)], ecrire=[],
  note="4 questions : Q1, Q3 d'un tableau d'effectifs, d'un diagramme en barres, d'une liste (acaa7317, ses 4 variations)."),
 dict(p=P1, g='Boîte à moustaches', r='boîte à moustaches', t='Cours', m=[('1bd7378d', 1, [3])], ecrire=[
  ("C5. Carte « La boîte à moustaches » : les cinq valeurs (minimum, Q1, médiane, Q3, maximum) sur un axe gradué ; la boîte va de Q1 à Q3, un trait à la médiane, les moustaches jusqu'au minimum et au maximum ; chacune des quatre parties contient environ un quart des valeurs ; étendue = maximum − minimum ; écart interquartile = Q3 − Q1 — 3-030", 0),
  ("C6. Vrai ou faux, 2 var. : la partie la plus longue de la boîte contient le plus de valeurs (faux) ; environ la moitié des valeurs sont dans la boîte (vrai) — 3-062", 2)],
  note="1 carte + 3 questions : C6 et « quelle phrase est juste ? » sur une boîte donnée (1bd7378d, variation 3)."),
 dict(p=P1, g='Boîte à moustaches', r='boîte à moustaches', t='Méthodes', m=[], ecrire=[
  ("M4. Construire la boîte à moustaches d'une série donnée par un tableau d'effectifs : 4 étapes à ranger (minimum et maximum ; effectifs cumulés ; Q1, médiane, Q3 par leurs rangs ; tracer l'axe, la boîte et les moustaches) — 3-030", 1)],
  note="1 question."),
 dict(p=P1, g='Boîte à moustaches', r='boîte à moustaches', t='Applications',
  m=[('1bd7378d', 5, [0, 1, 2, 5, 6]), ('9a9026fc', 3)], ecrire=[],
  note="8 questions : lire médiane, quartiles, étendue, écart interquartile, pourcentage sur une boîte (1bd7378d, variations 0, 1, 2, 5, 6), construire la boîte depuis les indicateurs, une liste, un tableau d'effectifs (9a9026fc, ses 3 variations)."),
 dict(p=P1, g='Avec le tableur', r='Indicateurs', t='Applications', m=[('5c092e43', 5)], ecrire=[],
  note="5 questions : formule de la moyenne, de la médiane, de l'étendue, nombre affiché (5c092e43, 4e et 3e, ses 5 variations)."),
 dict(p=P1, g='Comparer deux séries', r='Indicateurs', t='Problèmes',
  m=[('1bd7378d', 1, [4]), ('3afa8d97', 2, [1, 2]), ('410c104b', 1, [2])], ecrire=[
  ("P1. Deux classes, deux tableaux d'effectifs (ou un tableau et un diagramme en barres) : médiane de chaque classe (2 cases), 2 var. — 3-056", 1),
  ("P2. Sélection d'un club : la boîte à moustaches des temps de N nageurs est donnée ; on garde ceux dont le temps est inférieur ou égal à Q1 : au moins combien de nageurs sont gardés ? (N/4 arrondi au-dessus), 2 var. (N = 40, N = 30) — 3-062", 1)],
  note="6 questions : comparer deux classes sur leurs boîtes (1bd7378d, variation 4), sur leurs indicateurs et leurs médianes (3afa8d97, 4e, variations 1 et 2), l'indicateur qui change le plus après une valeur extrême (410c104b, 4e, variation 2), puis P1 et P2 en contexte."),
 dict(p=P1, g=None, r='Statistiques', t='Bilan',
  m=[('6acde723', 1), ('96992ea8', 2), ('acaa7317', 2), ('1bd7378d', 2, [0, 1, 2, 5, 6]), ('9a9026fc', 1), ('5c092e43', 1)],
  ecrire=[("C2", 1), ("M1", 1), ("M2", 1), ("C4", 1), ("M3", 1), ("C6", 1), ("M4", 1), ("P1", 1), ("P2", 1)],
  note="9 de l'existant + les 9 neufs évaluables de la partie (cartes exclues) → 18 questions ; une au moins par notion (effectifs cumulés, médiane, quartiles, boîte, tableur). Le tableur est une formule, pas un programme : gardé (question 2)."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["4"]).
PREPARATION = [
 dict(titre="Moyenne, médiane, étendue", m=[('c2497d96', 2, [0, 1, 2]), ('b2908d52', 2, [0, 1, 2]), ('4604b429', 2, [0, 1, 2])],
  note="6 questions de 4e : moyenne d'un tableau d'effectifs ou d'un diagramme, médiane d'une petite série (impaire, paire), étendue (les automatismes de 3e du BO)."),
]

# Modèles publiés repris sans erreur prévue (variations retenues, numérotées depuis 0) : erreurs prévues ajoutées dans le lot.
COMPLETER = {
 '6acde723': "variations 0, 1, 2",
 '96992ea8': "variations 0, 1, 2",
 'acaa7317': "variations 0, 1, 2 (deux cases)",
 '1bd7378d': "variations 0, 1, 2 (deux cases pour la 1)",
 '5c092e43': "variation 3",
 'b2908d52': "variations 0, 1 (Préparation)",
 '4604b429': "variations 0, 1, 2 (Préparation)",
 'c2497d96': "variations 0, 1, 2 (Préparation)",
}

ECARTES = {
 '82ba1365': "interpréter un quartile (2de) : niveau suivant ; C4 et la carte C3 le disent à la mesure de la 3e",
 '6b2b7055 · b73677c8': "écart interquartile et boîtes comparées (2de) : niveau suivant ; 1bd7378d (variations 4, 5) le fait en 3e",
 '3c411c3b': "médiane après ajout ou retrait (2de) : 410c104b (4e) le fait",
 '10559df3 · e4d9eb0f · 7bb351d0': "même moyenne et même médiane ; interpréter l'étendue ; problèmes de moyenne (4e) : indicateurs de 4e, hors des points du chapitre",
 'b2908d52 · 4604b429 · c2497d96': "médiane d'une petite série, étendue, moyenne (4e) : en Préparation, pas dans les séries du chapitre",
}

PLUS_LOIN = "Le BO ne donne pas de prolongement pour les statistiques : pas de série « Pour aller plus loin »."


def total():
    neufs = {}
    for s in S:
        for e in s['ecrire']:
            if isinstance(e[0], str) and '.' in e[0][:4]:
                neufs[e[0].split('.')[0]] = e[1]
    n_tot = 0
    for s in S:
        n = sum(e[1] for e in s['m']) + sum(e[1] for e in s['ecrire'])
        n_tot += n
        print(f"{s['g'] or 'Bilan':22} {s['t']:13} {n}")
    for p in PREPARATION:
        n = sum(e[1] for e in p['m'])
        n_tot += n
        print(f"Préparation · {p['titre']:30} {n}")
    print('Total', n_tot)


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
         "<p>Chapitre 6 de 3e, 6 points : 3-028 (effectifs cumulés croissants), 3-056 (médiane), 3-029 (quartiles), 3-030 et 3-062 (construire, lire une boîte à moustaches), 3-032 (tableur : moyenne, médiane, étendue). "
         "Une seule partie. Titres : <i>3e · &lt;groupe&gt; · &lt;type&gt;</i> ; bilan : <i>3e · Médiane et quartiles · Bilan</i>.</p>",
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
