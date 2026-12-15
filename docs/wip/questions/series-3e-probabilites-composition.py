# Découpage et composition des séries de « Simuler pour prévoir : les probabilités » (3e)
# m = (id8, quantité[, variations]) ; « ecrire » = modèles à écrire (id provisoire, quantité) ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Sortie : l'introduction HTML de la page à cocher (python3 <ce fichier> > intro.html) ;
# `python3 <ce fichier> --total` : nombre de questions par série et total (jamais compté à la main).
import html
import sys

P1 = 'Réunion et intersection'
P2 = 'Fréquences et simulation'
P3 = 'Programmer une simulation'
G1 = 'A ou B, A et B'
G2 = 'Stabilisation des fréquences'
G3 = 'Simuler des épreuves indépendantes'
G4 = 'Simuler avec un programme'
R1 = 'événements'
R2 = 'fréquences'
R4 = 'Variables et instructions'
S = [
 # ---------- Partie 1 : réunion et intersection (3-033) ----------
 dict(p=P1, g=G1, r=R1, t='Cours', m=[('abd1eeb7', 1, [4])], ecrire=[
  ("C1. Carte « Réunion et intersection » : A ∩ B (« A et B ») est réalisé quand A et B le sont tous les deux ; A ∪ B (« A ou B ») quand l'un au moins l'est ; P(A ∪ B) + P(A ∩ B) = P(A) + P(B), donc P(A ∪ B) = P(A) + P(B) − P(A ∩ B) ; A et B incompatibles (A ∩ B impossible) : P(A ∪ B) = P(A) + P(B) ; exemple du dé à six faces (pair, multiple de 3) — 3-033", 0),
  ("C2. Vrai ou faux, 4 var. : on a toujours P(A ∪ B) = P(A) + P(B) (faux) ; si A et B sont incompatibles, P(A ∩ B) = 0 (vrai) ; P(A ∪ B) est inférieure ou égale à P(A) + P(B) (vrai) ; A ∩ B est réalisé dès que A est réalisé (faux) — 3-033", 2),
  ("C3. Choix simple, 2 var. : compléter la relation « P(A ∪ B) = P(A) + P(B) − … » (P(A ∩ B) ; pièges : P(A) × P(B), P(A ∪ B), 1) ; « P(A ∩ B) = … » à partir de P(A), P(B), P(A ∪ B) — 3-033", 1)],
  note="1 carte + 4 questions : lire ∩ et ∪ (abd1eeb7 v4, de 4e, la lecture des notations), la relation du BO, le cas des évènements incompatibles."),
 dict(p=P1, g=G1, r=R1, t='Méthodes', m=[], ecrire=[
  ("M1. Choix simple, 3 var., sans calcul : « On connaît P(A), P(B) et P(A ∩ B). Que peut-on calculer avec la relation ? » P(A ∪ B) ; on connaît P(A), P(B) et P(A ∪ B) → P(A ∩ B) ; A et B incompatibles, on connaît P(A) et P(B) → P(A ∪ B) = P(A) + P(B) (pièges : « rien », « P(A) × P(B) », « il manque P(A ∩ B) » quand A et B sont incompatibles) — 3-033", 2),
  ("M2. Choix simple, 2 var., tableau d'effectifs à double entrée : « Pour compter les issues de « A ou B », on additionne… » les trois cases de la ligne A et de la colonne B, la case commune une seule fois (pièges : la ligne et la colonne entières, case commune comptée deux fois ; la seule case commune ; tout le tableau) — 3-033", 1),
  ("M3. Étapes à ranger : calculer P(A ∪ B) pour un dé à douze faces (écrire A et B comme ensembles d'issues ; écrire A ∩ B ; calculer P(A), P(B), P(A ∩ B) ; appliquer P(A ∪ B) = P(A) + P(B) − P(A ∩ B)) — 3-033", 1)],
  note="4 questions : choisir la relation selon ce qu'on connaît, compter « A ou B » dans un tableau sans doubler la case commune, puis l'ordre des étapes."),
 dict(p=P1, g=G1, r=R1, t='Applications', m=[('abd1eeb7', 1, [1, 2]), ('cd2ffd9b', 6, [0, 1, 2, 3, 4, 5, 6])], ecrire=[],
  note="7 questions : écrire A ∩ B ou A ∪ B comme ensemble d'issues (abd1eeb7, de 4e, avant le calcul), puis la relation dans tous les sens (cd2ffd9b : P(A ∪ B), P(A ∩ B), P(A), dé à douze faces, « ou » exclusif, incompatibles, contraires). cd2ffd9b v0 à v3 sans erreur prévue : à compléter dans le lot."),
 dict(p=P1, g=G1, r=R1, t='Problèmes', m=[('2c0bc696', 3, [0, 1, 2, 3]), ('bfb21166', 3, [0, 1, 2, 3])], ecrire=[],
  note="6 questions : « et », « ou », « ou mais pas les deux » dans un tableau d'effectifs (volière, bouquet, garage, cité scolaire), puis jeux à deux épreuves (cartes, dé et urne, urne avec remise, deux dés). Rien à écrire."),
 dict(p=P1, g=None, r=R1, t='Bilan',
  m=[('abd1eeb7', 1, [1, 2]), ('cd2ffd9b', 2, [0, 1, 4, 5, 6]), ('2c0bc696', 1, [0, 1, 2, 3]), ('bfb21166', 1, [0, 1, 2, 3])],
  ecrire=[("C2", 1), ("C3", 1), ("M1", 1), ("M2", 1)],
  note="5 de l'existant + 4 neufs → 9 questions, au moins une par série. Aucun programme ni démonstration. M3 (étapes) laissée à sa série."),
 # ---------- Partie 2 : fréquences et simulation (3-035, 3-034) ----------
 dict(p=P2, g=G2, r=R2, t='Cours', m=[], ecrire=[
  ("C4. Carte « Stabilisation des fréquences » : fréquence = nombre de fois ÷ nombre de répétitions ; sur peu de répétitions, elle fluctue d'une série à l'autre ; quand le nombre de répétitions augmente, elle se stabilise autour de la probabilité ; on estime ainsi une probabilité qu'on ne sait pas calculer (punaise, dé truqué) ; exemple de tableau 10 / 100 / 1 000 / 10 000 lancers — 3-035", 0),
  ("C5. Vrai ou faux, 4 var. : sur 10 lancers d'une pièce, on obtient forcément 5 Pile (faux) ; plus on répète l'expérience, plus la fréquence est proche de la probabilité, en général (vrai) ; une fréquence observée sur 10 000 lancers est égale à la probabilité (faux) ; on peut estimer la probabilité qu'une punaise tombe pointe en haut en la lançant un grand nombre de fois (vrai) — 3-035", 2)],
  note="1 carte + 2 questions. La carte de 6e « Cours : fréquence et probabilité » (ee4f1c09) ouvre la Préparation ; celle-ci dit la stabilisation et l'estimation, ce que le BO de 3e ajoute."),
 dict(p=P2, g=G2, r=R2, t='Méthodes', m=[], ecrire=[
  ("M4. Choix simple, 2 var., sans calcul : « Pour estimer la probabilité qu'une punaise tombe pointe en haut, on… » la lance un grand nombre de fois et on calcule la fréquence (pièges : on la lance deux fois ; on dit 1/2, deux issues ; on ne peut pas) ; « Lequel des deux relevés donne la meilleure estimation ? » celui qui a le plus de lancers (pièges : celui dont la fréquence est la plus proche de 0,5 ; le premier ; les deux se valent) — 3-035", 2)],
  note="2 questions : estimer une probabilité par une fréquence, et sur combien de répétitions."),
 dict(p=P2, g=G2, r=R2, t='Applications', m=[('302655b9', 3, [0, 1, 2])], ecrire=[
  ("A1. Case, 2 var. : « On a lancé une punaise N fois, fréquence f de pointe en haut. Sur n lancers, combien de fois peut-on s'attendre à la voir pointe en haut, environ ? » (n × f, valeurs entières) ; « Un dé truqué donne 6 avec une fréquence f sur 10 000 lancers : estime la probabilité d'obtenir 6 » (f). Erreurs : N × f ; n ÷ f ; 1/6 au lieu de la fréquence ; f × 100 — 3-035", 2)],
  note="5 questions : où se stabilise la fréquence, quelle estimation est la meilleure, estimer à partir de 5 000 lancers (302655b9 ; v2 sans erreur prévue, à compléter), puis A1 (se servir de l'estimation : nombre de succès attendu)."),
 dict(p=P2, g=G3, r=R2, t='Cours', m=[], ecrire=[
  ("C6. Vrai ou faux, 4 var. : quand on lance deux dés, le résultat du premier ne change rien au second (vrai, épreuves indépendantes) ; deux tirages avec remise dans une urne sont indépendants (vrai) ; deux tirages sans remise sont indépendants (faux) ; une simulation de 1 000 lancers donne la probabilité exacte (faux) — 3-034", 2)],
  note="2 questions : ce que veut dire « indépendantes », ce que donne une simulation."),
 dict(p=P2, g=G3, r=R2, t='Méthodes', m=[('c7928fc7', 1, [0])], ecrire=[
  ("M5. Choix simple, 3 var., sans calcul : « Pour simuler le lancer d'une pièce, on tire au hasard… » un entier entre 1 et 2 (ou 0 et 1) ; un dé à six faces → entre 1 et 6 (pièges : entre 0 et 6, entre 1 et 7) ; une urne de 3 boules rouges et 2 vertes → un entier entre 1 et 5, rouge de 1 à 3 (pièges : entre 1 et 2, rouge et verte une chance sur deux ; entre 1 et 3) — 3-034", 2)],
  note="3 questions : choisir le tirage qui simule l'expérience (M5), puis deux épreuves (c7928fc7 v0 : deux dés, deux pièces)."),
 dict(p=P2, g=G3, r=R2, t='Applications', m=[('c7928fc7', 2, [1, 2]), ('b28ed4fa', 2, [2, 6])], ecrire=[],
  note="4 questions : la simulation confirme 1/4 (et non 1/3) pour deux Pile, une fréquence de somme proche de m/36 (c7928fc7), puis la probabilité qu'on confronte à la simulation, par le tableau des sommes de deux dés (b28ed4fa v2, v6, de 4e)."),
 dict(p=P2, g=None, r=R2, t='Bilan',
  m=[('302655b9', 1, [0, 1, 2]), ('c7928fc7', 1, [1, 2])],
  ecrire=[("C5", 1), ("M4", 1), ("A1", 1), ("C6", 1), ("M5", 1)],
  note="2 de l'existant + 5 neufs → 7 questions, au moins une par série. Rangé sous « fréquences », le rangement commun aux deux groupes. b28ed4fa (4e) laissé à sa série."),
 # ---------- Partie 3 : programmer une simulation (3-051) ----------
 dict(p=P3, g=G4, r=R4, t='Algorithmes', m=[], ecrire=[
  ("ALG1. Programme Scratch, choix simple, 3 var. : « Que simule ce programme ? » (« nombre aléatoire entre 1 et 6 » répété ; « entre 1 et 2 » ; somme de deux « nombre aléatoire entre 1 et 6 ») : le lancer d'un dé, d'une pièce, de deux dés et leur somme (pièges entre les trois, et « un dé à 12 faces » pour la somme) — 3-051", 2),
  ("ALG2. Programme Scratch, case, 2 var. : le programme lance un dé n fois (1 000, 10 000) et compte les 6 dans « compteur », puis dit compteur ÷ n : « Ce nombre est proche de … » (1/6 ≈ 0,17, case décimale au centième, tolérance du centième) ; même chose pour « Pile » (0,5). Erreurs : 6 ; 1/n ; n ÷ 6 — 3-051 (3-035 dans la correction)", 2),
  ("ALG3. Programme Scratch à compléter, choix simple, 2 var. : « Quel bloc mettre dans la condition pour compter les sommes égales à 7 ? » (« (a + b) = 7 » ; pièges : « a = 7 », « (nombre aléatoire entre 2 et 12) = 7 », qui ne simule pas deux dés) ; « pour compter les doubles » (« a = b ») — 3-051", 2)],
  note="6 questions : lire ce que simule un programme, ce que donne la fréquence qu'il affiche, compléter un programme qui simule deux épreuves. Lire et compléter, pas écrire : le bloc de programme à écrire n'a pas de nombre aléatoire. Hors bilan."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["4", "6"]).
PREPARATION = [
 dict(titre="Calculer une probabilité", m=[('9507c1eb', 1, [0]), ('e73b947f', 2, [0, 1, 2, 3]), ('247fddd1', 2, [0, 1, 2, 3]), ('b28ed4fa', 2, [0, 1, 3])],
  note="1 carte de 6e + 6 questions : probabilité d'un évènement (urne, dé, cartes, lettres), évènement contraire, deux épreuves (deux pièces, pièce et dé, arbre). De 4e, sauf la carte."),
 dict(titre="Fréquence et probabilité", m=[('ee4f1c09', 1, [0]), ('bb4dc318', 2, [0, 2]), ('17a469bb', 2, [0, 2])],
  note="1 carte de 6e + 4 questions : calculer une fréquence, fréquences proches des probabilités, fluctuation d'une série à l'autre (4e)."),
]

# Modèles publiés repris sans erreur prévue (variations retenues, numérotées depuis 0) : erreurs prévues ajoutées dans le lot.
COMPLETER = {
 'cd2ffd9b': "v0 à v3 : P(A) + P(B) sans retrancher P(A ∩ B) ; retrancher deux fois ; P(A) × P(B) ; v3 (« ou » exclusif) : P(A ∪ B) sans retirer l'intersection deux fois",
 'abd1eeb7': "v1, v2 (ensembles d'issues) : la réunion au lieu de l'intersection et inversement ; A seul",
 '302655b9': "v2 (estimer à partir de 5 000 lancers) : le nombre de fois k ; 1/2 ; k ÷ 1 000",
 'b28ed4fa': "Préparation et Applications, v0 à v3 (v2 : tableau des sommes) : nombre de cases favorables sans diviser ; 1/2 ; 1/nombre d'issues favorables",
 'e73b947f': "Préparation, v0 à v3 : favorables ÷ défavorables ; 1 ÷ favorables ; total ÷ favorables",
 '247fddd1': "Préparation, v0 à v3 : P(A) elle-même ; 1 + P(A) ; 100 − P(A) en décimal",
 'bb4dc318': "Préparation, v0 : l'effectif sans diviser ; 1/6 ; effectif ÷ 100",
}

ECARTES = {
 '6e99d291, d64ddd78 (3e, 3-051)': "programmes en blocs (chiffres, Syracuse, tortue) : rien d'aléatoire, déjà hors sujet des probabilités",
 'b28ed4fa v4 à v8 (4e)': "urnes, deux dés à quatre faces : la Préparation garde trois variations, les Applications deux",
 '5d0dc0e5, f4f0d076, 0d7dca16 (5e), modèles de 6e et de CM': "couverts par les modèles de 4e de la Préparation",
 '4d716358 (4e)': "écrire l'univers et un évènement : abd1eeb7 (A ∩ B, A ∪ B) suffit ici",
 '818ef381, 06af6d1b, 42d192c4 (6e)': "dé truqué, fréquence et probabilité en 6e : la carte ee4f1c09 et les modèles de 4e suffisent",
}

PLUS_LOIN = ("Prolongement du BO : « problème de l'erreur de D'Alembert » (il comptait trois issues pour deux lancers d'une pièce, "
             "et trouvait 2/3 pour « au moins un Pile » au lieu de 3/4). c7928fc7 v1 (Lina et ses deux pièces) en est déjà la forme "
             "moderne, dans les Applications. Proposition : pas de série « Pour aller plus loin » à part (voir question 4).")

RANGEMENT = ("Aucun modèle de ces notions rangé sous un autre chapitre. Les 15 neufs sont de 3e (grades ['3']), chacun sur le nœud de "
             "son point : 3-033 → « événements » (C1, C2, C3, M1, M2, M3) ; 3-035 → « fréquences » (C4, C5, M4, A1) ; 3-034 → "
             "« fréquences » (C6, M5) ; 3-051 → « Variables et instructions », la notion de l'Algorithmique (ALG1, ALG2, ALG3).")


def total():
    n_tot = 0
    for s in S:
        n = sum(e[1] for e in s['m']) + sum(e[1] for e in s['ecrire'])
        n_tot += n
        print(f"{s['g'] or s['p']:34} {s['t']:13} {n}")
    for p in PREPARATION:
        n = sum(e[1] for e in p['m'])
        n_tot += n
        print(f"Préparation · {p['titre']:30} {n}")
    cartes = sum(1 for s in S for e in s['ecrire'] if e[1] == 0)
    neufs = sum(1 for s in S if s['t'] != 'Bilan' for e in s['ecrire'])
    print('Total', n_tot, 'items (dont cartes de Préparation),', cartes, 'cartes neuves ;', neufs, 'modèles à écrire ;', len(S), 'séries du bloc')


def li(x):
    return f"<li>{html.escape(x)}</li>"


def mods(m):
    out = []
    for e in m:
        v = f", variations {', '.join(map(str, e[2]))}" if len(e) > 2 else ""
        out.append(f"<code>{e[0]}</code> ×{e[1]}{v}")
    return " · ".join(out)


QUESTIONS = [
 "Trois parties : « Réunion et intersection » (un groupe, « A ou B, A et B », rangé sous « événements »), « Fréquences et simulation » (« Stabilisation des fréquences » et « Simuler des épreuves indépendantes », tous deux sous « fréquences », où sont les deux points), « Programmer une simulation » (Algorithmes seuls, sous « Variables et instructions », sans bilan, comme « Boucle conditionnelle » au chapitre 12) ? Recommandation : oui.",
 "Algorithmes : des programmes Scratch à lire et à compléter (ALG1 à ALG3), pas à écrire, parce que le bloc de programme à écrire (« calcul ») n'a pas de nombre aléatoire ? Le bloc « nombre aléatoire » à écrire irait aux outils manquants. Recommandation : oui, et noter l'outil.",
 "Erreur de D'Alembert (prolongement du BO) : pas de série « Pour aller plus loin », c7928fc7 v1 la porte déjà dans les Applications ? Recommandation : oui.",
 "Préparation en deux séries, « Calculer une probabilité » (1 carte de 6e + 6 q.) et « Fréquence et probabilité » (1 carte de 6e + 4 q.), niveauxPreparation = [\"4\", \"6\"] ; dans le bloc, deux modèles de 4e (abd1eeb7, b28ed4fa), donc niveauxAcceptes = [\"4\"] ; erreurs prévues des publiés repris ajoutées dans le lot ? Recommandation : oui.",
]

if __name__ == '__main__':
    if '--total' in sys.argv:
        total()
        sys.exit(0)
    o = ["<h2>Découpage et composition</h2>",
         "<p>Chapitre 13 de 3e, 4 points : 3-033 (P(A ∪ B) + P(A ∩ B) = P(A) + P(B)), 3-034 (simuler des expériences aléatoires "
         "indépendantes), 3-035 (stabilisation des fréquences, lien fréquence ↔ probabilité), 3-051 (écrire un programme pour "
         "résoudre un problème : ici, simuler). Cinq modèles de 3e publiés sur les probabilités ; aucun Cours ni Méthode ; les deux "
         "modèles de 3-051 ne simulent rien. Titres : <i>3e · &lt;groupe&gt; · &lt;type&gt;</i> ; bilans : "
         "<i>3e · &lt;partie&gt; · Bilan</i>.</p>",
         "<h3>Questions</h3><ol>" + "".join(li(q) for q in QUESTIONS) + "</ol>",
         "<table><tr><th>Partie</th><th>Groupe</th><th>Notion</th><th>Type</th><th>Modèles publiés</th><th>À écrire</th><th>Recommandation</th></tr>"]
    for s in S:
        ecr = [e[0] + (f" ×{e[1]}" if s['t'] == 'Bilan' else '') for e in s['ecrire']]
        o.append("<tr>" + "".join(f"<td>{c}</td>" for c in [
            html.escape(s['p']), html.escape(s['g'] or '—'), html.escape(s['r']), s['t'], mods(s['m']) or '—',
            "<ul>" + "".join(li(x) for x in ecr) + "</ul>" if ecr else '—', html.escape(s['note'])]) + "</tr>")
    o.append("</table><h3>Préparation (niveaux 4 et 6)</h3><ul>")
    for p in PREPARATION:
        o.append(f"<li><b>{html.escape(p['titre'])}</b> : {mods(p['m'])} — {html.escape(p['note'])}</li>")
    o.append("</ul><h3>Publiés à compléter (erreurs prévues)</h3><ul>")
    o += [f"<li><code>{k}</code> : {html.escape(v)}</li>" for k, v in COMPLETER.items()]
    o.append("</ul><h3>Écartés</h3><ul>")
    o += [f"<li><code>{html.escape(k)}</code> : {html.escape(v)}</li>" for k, v in ECARTES.items()]
    o.append(f"</ul><p>{html.escape(PLUS_LOIN)}</p><p>{html.escape(RANGEMENT)}</p><h2>Les modèles publiés retenus</h2>")
    print("\n".join(o))
