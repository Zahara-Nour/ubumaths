# Découpage et composition des séries de « Faire évoluer une quantité : les pourcentages » (4e)
# m = (id8, quantité[, variations]) ; « ecrire » = modèles à écrire (id provisoire, quantité ; 0 = carte) ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Sortie : l'introduction HTML de la page à cocher (python3 <ce fichier> > intro.html) ;
# `python3 <ce fichier> --total` : nombre de questions par série et total (jamais compté à la main).
import html
import sys

P1 = 'Calculer avec des pourcentages'
P2 = 'Le coefficient multiplicateur'
CP = 'calculs de pourcentages'
VP = 'variations en pourcentage'
G1 = "Pourcentage d'une quantité"
G2 = 'Retrouver le taux ou la quantité'
G3 = 'Traduire une évolution'
G4 = 'Calculer une évolution'
S = [
 # ---------- Partie 1 : Calculer avec des pourcentages ----------
 dict(p=P1, g=G1, r=CP, t='Cours', m=[], ecrire=[
  ("C1. Carte « t % en écriture décimale » : t % = t/100, s'écrit aussi en décimal (35 % = 0,35 ; 4,5 % = 0,045 ; 150 % = 1,5) ; t % de N = t/100 × N = 0,35 × N ; raccourcis : 100 % = N, 50 % = la moitié, 25 % = le quart, 10 % = le dixième, 1 % = le centième ; plus de 100 % de N, c'est plus que N ; t % de N = N % de t (20 % de 50 = 50 % de 20) — 4-056", 0),
  ("C2. Vrai ou faux, 4 var. : « 35 % de N, c'est 0,35 × N » (vrai) ; « 5 % = 0,5 » (faux : 0,05) ; « 150 % de 40, c'est 60 » (vrai) ; « 20 % de 50 = 50 % de 20 » (vrai) ; valeurs tirées — 4-056", 3)],
  note="1 carte + 3 questions : ce que la 4e ajoute à la 5e, l'écriture décimale du taux (t % = × 0,t), les taux à virgule et au-delà de 100 %, et l'échange des deux nombres."),
 dict(p=P1, g=G1, r=CP, t='Méthodes', m=[('723c3b0b', 2, [0, 1])], ecrire=[
  ("M1. Choix simple, 3 var., sans calcul : « Pour calculer 25 % de N de tête, on… » → divise N par 4 (pièges : divise par 25 ; enlève 25 ; multiplie par 25) ; « Pour calculer 4,5 % de N, on multiplie N par… » → 0,045 (pièges : 0,45 ; 4,5 ; 45) ; « Pour calculer 75 % de N de tête, on… » → prend le quart puis multiplie par 3 (pièges : enlève 75 ; divise par 75 ; divise par 3 puis multiplie par 4) — 4-056", 2)],
  note="4 questions, sans calcul : reconnaître les écritures qui donnent p % de N (723c3b0b, choix multiple, v0 et v1), puis choisir le raccourci ou le bon décimal (M1, neuf)."),
 dict(p=P1, g=G1, r=CP, t='Applications', m=[('4f599434', 2, [0, 1]), ('5c9f9111', 2, [0, 1])], ecrire=[
  ("A1. Taux décimaux, au-delà de 100 %, automatismes, 3 var. : t % de N avec t = 2,5 ; 12,5 ; 4,5 ; 0,5 ; t % de N avec t = 120, 150, 200, 250 ; a % de c avec a = 100, 50, 25, 10, 1 (automatisme du BO) ; trois erreurs prévues par case (0,t × N au lieu de 0,0t × N ; N × t sans ÷ 100 ; N ÷ t) — 4-056", 3)],
  note="7 questions : 1 % et t % d'un nombre (4f599434 v0, v1), comparer quatre pourcentages de tête (5c9f9111), puis les taux décimaux, au-delà de 100 % et les automatismes du BO (A1, neuf)."),
 dict(p=P1, g=G1, r=CP, t='Problèmes', m=[], ecrire=[
  ("P1. Problèmes en situation, 3 var. : Ana dépense 30 % de 60 €, Léo 60 % de 30 € : qui dépense le plus ? (choix : Ana, Léo, autant) ; un forfait de g Go dont t % sont utilisés : combien de Go restent ? (deux étapes : 100 − t %) ; du lait à 3,5 % de matières grasses : masse de matières grasses dans m g ; trois erreurs prévues par case numérique (la part utilisée au lieu du reste ; g − t ; 0,35 × m) — 4-056", 3)],
  note="3 questions : l'échange des deux nombres, un pourcentage du reste, un taux à virgule en contexte."),
 dict(p=P1, g=G2, r=CP, t='Cours', m=[], ecrire=[
  ("C3. Carte « retrouver le taux ou la quantité » : quel pourcentage de N représente p ? p ÷ N, écrit en pourcentage (18 sur 72 : 0,25, soit 25 %) ; si t % d'un nombre valent v, 1 % vaut v ÷ t et le nombre vaut v ÷ t × 100 (10 % valent 7 → le nombre est 70) ; exemple de l'automatisme du BO : 30 = ?/100 × 1 000 → 3 — 4-056", 0),
  ("C4. Vrai ou faux, 4 var. : « 15 sur 60, c'est 15 % » (faux : 25 %) ; « si 10 % d'un nombre valent 7, ce nombre est 70 » (vrai) ; « 30 = 3/100 × 1 000 » (vrai) ; « si 20 % d'un nombre valent 8, ce nombre est 8 × 20 » (faux : 40) ; valeurs tirées — 4-056", 3)],
  note="1 carte + 3 questions : les deux calculs « à l'envers » du chapitre (le taux, puis la quantité de départ), et leurs pièges."),
 dict(p=P1, g=G2, r=CP, t='Méthodes', m=[], ecrire=[
  ("M2. Choix simple, 3 var., sans calcul : « On connaît la part p et le total N. Pour trouver le pourcentage, on… » → calcule p ÷ N puis l'écrit en pourcentage (pièges : N ÷ p ; N − p ; p × 100) ; « t % d'un nombre valent v. Pour trouver ce nombre, on… » → calcule v ÷ t × 100 (pièges : v × t ÷ 100 ; v × t ; v + t) ; « 7 élèves sur 25 : le premier calcul pour trouver le pourcentage » → 7 ÷ 25 (pièges : 25 ÷ 7 ; 25 − 7 ; 7 × 25) — 4-056", 3)],
  note="3 questions, sans calcul : quel quotient pour le taux, quel calcul pour la quantité de départ."),
 dict(p=P1, g=G2, r=CP, t='Applications', m=[('4f599434', 1, [2])], ecrire=[
  ("A2. Quel pourcentage ?, 2 var. : p est quel pourcentage de N ? (N = 20, 25, 40, 50, 200, 400) ; c = ?/100 × N (automatisme du BO, N = 200, 500, 1 000) ; trois erreurs prévues par case (N ÷ p × 100, quotient inversé ; p ÷ N sans × 100 ; p recopié) — 4-056", 2),
  ("A3. Retrouver la quantité de départ, 2 var. : t % d'un nombre valent v (t = 4, 15, 35, 40, 60, 75) ; « n élèves, soit t % de la classe » : effectif de la classe ; trois erreurs prévues par case (v × t ÷ 100 ; v × t ; v × 100) — 4-056", 2)],
  note="5 questions : retrouver un nombre dont on connaît 10, 20, 25 ou 50 % (4f599434 v2), puis le taux (A2, neuf) et la quantité de départ avec un taux quelconque (A3, neuf)."),
 dict(p=P1, g=G2, r=CP, t='Problèmes', m=[], ecrire=[
  ("P2. Problèmes en situation, 3 var. : une réduction de r €, soit t % du prix : prix avant les soldes ; un sondage, p personnes sur N répondent oui : pourcentage ; un réservoir rempli à t % contient v L : capacité ; trois erreurs prévues par case (r × t ÷ 100 ; N ÷ p ; v × t) — 4-056", 3)],
  note="3 questions : la quantité de départ et le taux en contexte."),
 dict(p=P1, g=None, r=CP, t='Bilan',
  m=[('723c3b0b', 1, [0, 1]), ('4f599434', 1, [0, 1, 2]), ('5c9f9111', 1, [0, 1])],
  ecrire=[("C2", 1), ("M1", 1), ("A1", 1), ("P1", 1), ("C4", 1), ("M2", 1), ("A2", 1), ("A3", 1), ("P2", 1)],
  note="3 de l'existant + 9 neufs → 12 questions ; au moins une par série de la partie ; bilan rangé sous « calculs de pourcentages »."),
 # ---------- Partie 2 : Le coefficient multiplicateur ----------
 dict(p=P2, g=G3, r=VP, t='Cours', m=[('d727be44', 1, [2])], ecrire=[
  ("C5. Carte « le coefficient multiplicateur » : c'est le nombre par lequel on multiplie la valeur de départ pour obtenir la valeur d'arrivée (arrivée ÷ départ) ; augmenter de t %, c'est multiplier par 1 + t/100 (+ 20 % → × 1,2) ; diminuer de t %, c'est multiplier par 1 − t/100 (− 20 % → × 0,8) ; plus grand que 1 : hausse ; plus petit que 1 : baisse ; lire le taux : × 1,07 → + 7 %, × 0,65 → − 35 % — 4-058", 0),
  ("C6. Vrai ou faux, 4 var. : « augmenter de 20 %, c'est multiplier par 1,2 » (vrai) ; « diminuer de 30 %, c'est multiplier par 0,3 » (faux : 0,7) ; « multiplier par 0,95, c'est diminuer de 5 % » (vrai) ; « un prix passe de 50 € à 60 € : le coefficient multiplicateur est 10 » (faux : 1,2) ; valeurs tirées — 4-058", 3)],
  note="1 carte + 4 questions : la définition du BO, les deux traductions (4-057, 4-080), et hausse ou baisse selon le coefficient (d727be44 v2)."),
 dict(p=P2, g=G3, r=VP, t='Méthodes', m=[], ecrire=[
  ("M3. Choix simple, 3 var., sans calcul : « Pour trouver le coefficient d'une hausse de t %, on calcule… » → 1 + t/100 (pièges : t/100 ; 1 + t ; t × 100) ; « Pour savoir si multiplier par k est une hausse ou une baisse, on compare k à… » → 1 (pièges : 0 ; 100 ; 0,5) ; « Multiplier par 0,k. Pour trouver le taux de la baisse, on… » → calcule 1 − 0,k et l'écrit en pourcentage (pièges : lit 0,k comme le taux ; calcule 0,k − 1 ; multiplie 0,k par 100) — 4-057", 3)],
  note="3 questions, sans calcul : passer du taux au coefficient, et du coefficient au taux."),
 dict(p=P2, g=G3, r=VP, t='Applications', m=[('ccb51039', 4, [0, 2, 5, 6, 7]), ('76f5f143', 4, [0, 2, 5, 6])], ecrire=[],
  note="8 questions : hausse de t % → coefficient et coefficient → hausse (ccb51039 v0, v2, v5, v6, v7, taux à un chiffre et au-delà de 100 % compris), baisse de t % → coefficient et coefficient → baisse (76f5f143 v0, v2, v5, v6). Rien à écrire."),
 dict(p=P2, g=G4, r=VP, t='Méthodes', m=[], ecrire=[
  ("M4. 2 var., sans calcul : étapes à ranger du calcul d'un prix P après une baisse de t % (écrire t % en décimal → coefficient 1 − t/100 → multiplier P par le coefficient → conclure) ; choix « un prix passe de a € à b € ; pour trouver le pourcentage d'évolution, on commence par… » → calculer b ÷ a (pièges : b − a ; a ÷ b ; b − a, lu comme un pourcentage) — 4-080", 2)],
  note="2 questions, sans calcul : l'ordre du calcul avec le coefficient, et le premier calcul pour retrouver le taux."),
 dict(p=P2, g=G4, r=VP, t='Applications', m=[('ccb51039', 3, [1, 3, 4]), ('76f5f143', 3, [1, 3, 4]), ('d727be44', 2, [0, 1])], ecrire=[],
  note="8 questions : nouveau prix ou effectif après une hausse ou une baisse (ccb51039 et 76f5f143 v1, v4), taux d'une évolution de a à b (v3), coefficient d'une évolution de a à b (d727be44 v0, v1). Rien à écrire."),
 dict(p=P2, g=G4, r=VP, t='Problèmes', m=[], ecrire=[
  ("P3. Problèmes en situation, 4 var. : prix HT x €, TVA à 20 % : prix TTC ; un village de n habitants augmente de 2,5 % : nouvelle population ; un pull à P € : offre A − 20 %, offre B − 15 € : laquelle est la moins chère ? (choix : A, B, autant) ; un salaire de s € augmente de 3 % : nouveau salaire ; trois erreurs prévues par case numérique (× 0,2 ; x + 20 ; × 1,25 ou × 1,03 lu × 1,3) — 4-057", 4)],
  note="4 questions : le coefficient dans la vie courante (TVA, population, soldes, salaire)."),
 dict(p=P2, g=None, r=VP, t='Bilan',
  m=[('d727be44', 1, [0, 1, 2]), ('ccb51039', 2, [0, 1, 2, 3, 4, 5, 6, 7]), ('76f5f143', 2, [0, 1, 2, 3, 4, 5, 6])],
  ecrire=[("C6", 1), ("M3", 1), ("M4", 1), ("P3", 1)],
  note="5 de l'existant + 4 neufs → 9 questions ; au moins une par série de la partie ; bilan rangé sous « variations en pourcentage »."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["5"]).
PREPARATION = [
 dict(titre="Appliquer un pourcentage en 5e",
  m=[('ad17d4e6', 0), ('60f64b55', 0), ('950cfa36', 1, [2]), ('dfc918af', 1, [0, 1]), ('ade95ae4', 1, [0, 1, 2]), ('ef08a256', 1, [0, 1, 2]), ('5a6e1af9', 1, [0, 1])],
  note="2 cartes de Cours de 5e (appliquer un pourcentage quelconque ; exprimer une proportion en pourcentage) + 5 questions de 5e : 1 % puis p % (950cfa36 v2), p % de N (dfc918af), une proportion en pourcentage (ade95ae4), une réduction (ef08a256), une augmentation (5a6e1af9) : les deux dernières préparent le coefficient multiplicateur."),
]

# Modèles publiés repris sans erreur prévue : erreurs prévues ajoutées dans le lot (numéros depuis 0).
COMPLETER = {
 '4f599434': "v0 (1 % de c : c ÷ 10 ; c ÷ 1 000 ; c − 1) ; v2 (t % d'un nombre valent v : v × t ÷ 100 ; v × t ; v ÷ t) — v1 en a déjà",
}

ECARTES = {
 'e15a2da1, 2338ae38, ea1ada2e (3e)': "Cours, vrai ou faux et Méthode du coefficient multiplicateur de 3e : niveau suivant ; C5, C6, M3 et M4 sont écrits pour la 4e",
 '290dcf6f, 24f7a007 (3e)': "augmentation, diminution de 3e : niveau suivant ; ccb51039 et 76f5f143 (4e) couvrent les mêmes calculs",
 'Modèles de 2de (évolutions successives, réciproque, taux moyen)': "hors programme de 4e",
 '5e : e0d8749b, 15cd89e2, 011711ba, f1ea69cf, 46ee9412': "méthodes et problèmes de 5e déjà vus ; la Préparation reprend ce qui sert le chapitre",
 "6e : modèles « Calculer le pourcentage d'une quantité »": "niveau 6e",
}

PLUS_LOIN = "Le BO ne liste ni démonstration ni prolongement pour ces points, et aucun point de pensée informatique n'est rattaché au chapitre : ni Démonstrations, ni Algorithmes, ni « Pour aller plus loin »."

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


QUESTIONS = [
 "Deux parties (Calculer avec des pourcentages ; Le coefficient multiplicateur), deux groupes chacune, un bilan chacune ? Recommandation : oui (les deux nœuds du chapitre, « calculs de pourcentages » et « variations en pourcentage », n'ont en commun que « Proportionnalité »).",
 "Préparation « Appliquer un pourcentage en 5e » (2 cartes de 5e, 5 questions de 5e), niveauxPreparation : [\"5\"] ? Recommandation : oui.",
 "Erreurs prévues de 4f599434 v0 et v2 (le seul publié de 4e repris qui en manque), dans le même lot ? Recommandation : oui.",
 "Cours et Méthodes du coefficient multiplicateur écrits pour la 4e (C5, C6, M3, M4), plutôt que ceux de 3e (e15a2da1, 2338ae38, ea1ada2e) ? Recommandation : oui (le BO de 4e définit le coefficient ; ceux de 3e restent dans la série de 3e).",
]

if __name__ == '__main__':
    if '--total' in sys.argv:
        total()
        sys.exit(0)
    o = ["<h2>Découpage et composition</h2>",
         "<p>Chapitre 13 de 4e, 4 points : 4-056 (calculer avec des pourcentages), 4-057 (augmentation de t % → coefficient multiplicateur), 4-080 (diminution de t % → coefficient multiplicateur), 4-058 (définir le coefficient multiplicateur). "
         "Rangements lus en base : 4-056 sous Proportionnalité › Pourcentages › calculs de pourcentages ; 4-057, 4-080, 4-058 sous Proportionnalité › Évolutions › variations en pourcentage. Chaque groupe porte un nom de groupe ; titres : <i>4e · &lt;groupe&gt; · &lt;type&gt;</i> ; bilans : <i>4e · &lt;partie&gt; · Bilan</i>.</p>",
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
    o.append(f"</ul><p>{html.escape(PLUS_LOIN)}</p><h3>Questions</h3><ol>")
    o += [li(q) for q in QUESTIONS]
    o.append("</ol><h2>Les modèles publiés retenus</h2>")
    print("\n".join(o))
