# Découpage et composition des séries de « Calculer ses chances : les probabilités » (4e)
# m = (id8, quantité[, variations]) ; « ecrire » = modèles à écrire (id provisoire, quantité ; 0 = carte) ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Sortie : l'introduction HTML de la page à cocher (python3 <ce fichier> > intro.html) ;
# `python3 <ce fichier> --total` : nombre de questions par série et total (jamais compté à la main).
import html
import sys

P1 = 'Décrire le hasard'
P2 = 'Calculer une probabilité'
P3 = "Répéter l'expérience"
P4 = 'Programmer une simulation'
EV = 'événements'
PS = 'probabilité simple'
EA = 'Expériences aléatoires'
FR = 'fréquences'
VI = 'Variables et instructions'
G1 = 'Univers et évènements'
G2 = 'Contraire, réunion, intersection'
G3 = "Probabilité d'un évènement"
G4 = 'Évènement contraire'
G5 = 'Deux épreuves'
G6 = 'Fréquences et probabilités'
G7 = 'Fluctuation des fréquences'
G8 = 'Simuler avec un programme'
S = [
 # ---------- Partie 1 : Décrire le hasard ----------
 dict(p=P1, g=G1, r=EV, t='Cours', m=[('4d716358', 1, [3])], ecrire=[
  ("C1. Carte « univers, issue, évènement » : l'univers est l'ensemble de toutes les issues ; un évènement est un ensemble d'issues, écrit entre accolades ; il est réalisé quand l'issue obtenue est dedans ; exemple du dé : univers {1 ; 2 ; 3 ; 4 ; 5 ; 6}, « obtenir un nombre pair » = {2 ; 4 ; 6} — 4-046", 0),
  ("C2. Vrai ou faux, 4 var. : « un évènement est un ensemble d'issues » (vrai) ; « on lance un dé : l'univers est {6} » (faux) ; « on obtient 5 : l'évènement {4 ; 5 ; 6} est réalisé » (vrai) ; « {3} n'est pas un évènement, il n'a qu'une issue » (faux) — 4-046", 2)],
  note="1 carte + 3 questions : le vocabulaire de 5e, avec ce que la 4e ajoute, l'univers et l'écriture entre accolades."),
 dict(p=P1, g=G1, r=EV, t='Applications', m=[('4d716358', 3, [0, 1, 2])], ecrire=[
  ("A1. Choisir l'univers qui convient, choix simple, 3 var. : une urne de 3 boules rouges et 2 vertes, on note la couleur → {rouge ; verte} (pièges : {3 ; 2} ; {rouge} ; {rouge et verte}) ; deux pièces, on note le nombre de Pile → {0 ; 1 ; 2} (pièges : {1 ; 2} ; {Pile ; Face} ; {2}) ; deux dés, on note la somme → les entiers de 2 à 12 (pièges : de 1 à 12 ; de 1 à 6 ; de 0 à 12) — 4-046", 2)],
  note="5 questions : écrire l'univers et un évènement d'un dé ou d'une roue (4d716358 v0 à v2), puis l'univers quand on note autre chose qu'un numéro (A1, neuf)."),
 dict(p=P1, g=G2, r=EV, t='Cours', m=[('abd1eeb7', 1, [4])], ecrire=[
  ("C3. Carte « contraire, réunion, intersection » : le contraire de A contient les issues qui ne sont pas dans A ; A ∩ B (« A et B »), celles qui sont dans les deux ; A ∪ B (« A ou B »), celles qui sont dans l'un au moins ; ∅ est l'évènement impossible ; exemple du dé : A pair, B multiple de 3 — 4-047", 0),
  ("C4. Vrai ou faux, 4 var. : « A ∪ B contient les issues qui sont dans A et dans B à la fois, et rien d'autre » (faux) ; « A et son contraire n'ont aucune issue commune » (vrai) ; « A ∩ B = ∅ : A et B ne peuvent pas se réaliser ensemble » (vrai) ; « dans A ∪ B, on écrit deux fois les issues communes » (faux) — 4-047", 2)],
  note="1 carte + 3 questions : lire les trois notations (abd1eeb7 v4), puis leur sens."),
 dict(p=P1, g=G2, r=EV, t='Méthodes', m=[], ecrire=[
  ("M1. Traduire une phrase, choix simple, 3 var., sans calcul : « l'un au moins des deux évènements se réalise » → A ∪ B ; « les deux se réalisent » → A ∩ B ; « A ne se réalise pas » → le contraire de A (pièges : les deux autres notations, et ∅) — 4-047", 2)],
  note="2 questions, sans calcul : passer du français à la notation."),
 dict(p=P1, g=G2, r=EV, t='Applications', m=[('abd1eeb7', 4, [0, 1, 2, 3])], ecrire=[],
  note="4 questions : écrire le contraire, A ∩ B, A ∪ B et un évènement impossible, avec un dé à douze faces. Rien à écrire, erreurs prévues à ajouter en v0 et v3."),
 dict(p=P1, g=G2, r=EV, t='Problèmes', m=[], ecrire=[
  ("P1. Les dossards, 3 var. : dix joueurs numérotés de 1 à 10, la liste des gauchers et celle des capitaines d'équipe données par leurs numéros ; écrire l'ensemble « gaucher ou capitaine », « gaucher mais pas capitaine », « ni gaucher ni capitaine » ; trois erreurs prévues par case (l'autre opération ; une seule des deux listes ; le contraire) — 4-047", 2)],
  note="2 questions : combiner contraire, réunion et intersection dans une situation où les listes ne se devinent pas."),
 dict(p=P1, g=None, r=EV, t='Bilan',
  m=[('4d716358', 2, [0, 1, 2]), ('abd1eeb7', 2, [0, 1, 2, 3])],
  ecrire=[("C2", 1), ("A1", 1), ("C4", 1), ("M1", 1), ("P1", 1)],
  note="4 de l'existant + 5 neufs → 9 questions ; au moins une par série de la partie."),
 # ---------- Partie 2 : Calculer une probabilité ----------
 dict(p=P2, g=G3, r=PS, t='Cours', m=[], ecrire=[
  ("C5. Carte « probabilité d'un évènement » : quand toutes les issues ont la même probabilité, P(A) = nombre d'issues de A ÷ nombre total d'issues ; P(A) est entre 0 et 1 ; P(∅) = 0 ; la probabilité de l'univers est 1 ; en général, P(A) est la somme des probabilités de ses issues — 4-048", 0),
  ("C6. Vrai ou faux, 4 var. : « la probabilité d'un évènement impossible est 0 » (vrai) ; « P(A) = 1,2 est possible » (faux) ; « deux issues, donc une chance sur deux pour chacune » (faux) ; « les probabilités de toutes les issues ont pour somme 1 » (vrai) — 4-048", 2)],
  note="1 carte + 2 questions : la notation P(A) et la formule de l'équiprobabilité, avec sa condition."),
 dict(p=P2, g=G3, r=PS, t='Méthodes', m=[], ecrire=[
  ("M2. Choix simple, 3 var., sans calcul : peut-on utiliser « favorables ÷ total » ? dé équilibré → oui, punaise → non, les issues n'ont pas la même chance ; les lettres du mot « ALEATOIRE » sur des cartons, que compte-t-on au dénominateur ? → les cartons (pièges : les lettres différentes ; les voyelles ; les 26 lettres) — 4-048", 2)],
  note="2 questions, sans calcul : vérifier que les issues ont la même chance, puis savoir ce qu'on compte."),
 dict(p=P2, g=G3, r=PS, t='Applications', m=[('e73b947f', 5, [0, 1, 2, 3, 4])], ecrire=[],
  note="5 questions : urne, dé, jeu de cartes, lettres d'un mot, roulette. Rien à écrire."),
 dict(p=P2, g=G3, r=PS, t='Problèmes', m=[], ecrire=[
  ("P2. Remonter de la probabilité à l'urne, 3 var. : N boules, probabilité de tirer une rouge donnée → nombre de rouges ; r boules rouges et une probabilité donnée → nombre total de boules ; combien de boules rouges ajouter pour que la probabilité devienne 1/2 ; trois erreurs prévues par case — 4-048", 3)],
  note="3 questions : utiliser la formule à l'envers, ce que ni la 5e ni les Applications ne demandent."),
 dict(p=P2, g=G4, r=PS, t='Cours', m=[], ecrire=[
  ("C7. Carte « l'évènement contraire » : non A se réalise quand A ne se réalise pas ; P(non A) = 1 − P(A) ; exemple du dé : ne pas obtenir 6, 1 − 1/6 = 5/6 ; « au moins un » a pour contraire « aucun » — 4-079", 0),
  ("C8. Vrai ou faux, 4 var. : « P(A) + P(non A) = 1 » (vrai) ; « le contraire de « obtenir 6 » est « obtenir 1 » » (faux) ; « le contraire de « obtenir au moins un Pile » est « n'obtenir aucun Pile » » (vrai) ; « si P(A) = 0,3 alors P(non A) = 0,3 » (faux) — 4-079", 2)],
  note="1 carte + 2 questions : la relation et la façon de dire un contraire."),
 dict(p=P2, g=G4, r=PS, t='Méthodes', m=[], ecrire=[
  ("M3. Choix simple, 3 var., sans calcul : le contraire de « obtenir un nombre supérieur ou égal à k » → « strictement inférieur à k » (pièges : « inférieur ou égal à k » ; « égal à k ») ; le contraire de « toutes les boules sont rouges » → « l'une au moins n'est pas rouge » (piège : « aucune n'est rouge ») ; pour « ne pas tirer le 7 » parmi 50 jetons, le plus rapide → 1 − P(tirer le 7) — 4-079", 3)],
  note="3 questions, sans calcul : formuler le contraire, et reconnaître quand il fait gagner du temps."),
 dict(p=P2, g=G4, r=PS, t='Applications', m=[('247fddd1', 4, [0, 1, 2, 3])], ecrire=[],
  note="4 questions : contraire d'une probabilité décimale, d'une fraction, avec un dé, avec un sac. Rien à écrire."),
 dict(p=P2, g=G4, r=PS, t='Problèmes', m=[('247fddd1', 3, [4, 5, 6])], ecrire=[],
  note="3 questions : la roulette, gagner / nul / perdre, « au moins une fois » contre « jamais ». Rien à écrire."),
 dict(p=P2, g=G5, r=EA, t='Cours', m=[], ecrire=[
  ("C9. Carte « deux épreuves » : on écrit toutes les issues dans un tableau ou un arbre ; une issue est un couple, dans l'ordre (Pile puis Face n'est pas Face puis Pile) ; une pièce et un dé : 2 × 6 = 12 issues ; on compte celles qui conviennent — 4-049", 0),
  ("C10. Vrai ou faux, 4 var. : « deux pièces : trois issues de même chance, deux Pile, deux Face, un de chaque » (faux) ; « deux dés : 36 issues » (vrai) ; « deux dés : la somme 7 a plus de chances que la somme 12 » (vrai) ; « une pièce et un dé : 2 + 6 = 8 issues » (faux) — 4-049", 2)],
  note="1 carte + 2 questions : l'ordre compte, et on multiplie les nombres d'issues."),
 dict(p=P2, g=G5, r=EA, t='Méthodes', m=[], ecrire=[
  ("M4. 3 var. : étapes à ranger pour la probabilité d'une somme avec deux dés (faire le tableau → compter toutes les cases → compter celles qui conviennent → écrire le quotient) ; choix : combien de lignes et de colonnes pour une pièce et un dé → 2 et 6 ; choix : une urne de 2 rouges et 1 verte, deux tirages avec remise, comment avoir des issues de même chance → numéroter les boules (pièges : écrire rouge et verte ; ne compter que les couleurs) — 4-049", 2)],
  note="2 questions, sans calcul : construire le tableau des issues et s'assurer qu'elles ont la même chance."),
 dict(p=P2, g=G5, r=EA, t='Applications', m=[('b28ed4fa', 5, [0, 1, 2, 3, 8])], ecrire=[],
  note="5 questions : deux pièces, une pièce et un dé, la somme de deux dés (tableau donné), une pièce et une urne (arbre donné), deux dés à quatre faces (tableau à faire). Rien à écrire."),
 dict(p=P2, g=G5, r=EA, t='Problèmes', m=[('b28ed4fa', 4, [4, 5, 6, 7])], ecrire=[],
  note="4 questions : deux tirages avec remise, deux urnes choisies par une pièce, somme, produit ou écart de deux dés, deux dés différents. Rien à écrire."),
 dict(p=P2, g=None, r=EA, t='Bilan',
  m=[('e73b947f', 1, [0, 1, 2, 3, 4]), ('247fddd1', 2, [0, 1, 2, 3, 4, 5, 6]), ('b28ed4fa', 3, [0, 1, 2, 3, 4, 5, 6, 7, 8])],
  ecrire=[("C6", 1), ("M2", 1), ("P2", 1), ("C8", 1), ("M3", 1), ("C10", 1), ("M4", 1)],
  note="6 de l'existant + 7 neufs → 13 questions ; rangé sous « Expériences aléatoires », le nœud commun aux trois groupes."),
 # ---------- Partie 3 : Répéter l'expérience ----------
 dict(p=P3, g=G6, r=FR, t='Cours', m=[], ecrire=[
  ("C11. Carte « deux distributions » : la distribution des fréquences vient de l'expérience (effectif ÷ nombre de répétitions) ; la distribution des probabilités vient du calcul ; on les compare sur deux diagrammes en barres de même échelle ; sur beaucoup de répétitions, elles se ressemblent sans être égales — 4-050", 0),
  ("C12. Vrai ou faux, 4 var. : « les fréquences changent si on recommence l'expérience, les probabilités non » (vrai) ; « la somme des fréquences est 1 » (vrai) ; « la probabilité se calcule avec les résultats obtenus » (faux) ; « sur 1 000 lancers, les fréquences sont égales aux probabilités » (faux) — 4-050", 2)],
  note="1 carte + 2 questions : distinguer ce qu'on observe de ce qu'on calcule."),
 dict(p=P3, g=G6, r=FR, t='Méthodes', m=[], ecrire=[
  ("M5. Choix simple, 2 var., sans calcul : on a les effectifs de 200 lancers et les probabilités ; avant de comparer, on… → divise chaque effectif par 200 (pièges : multiplie les probabilités par 6 ; compare les effectifs aux probabilités ; divise par 6) ; pour voir si un dé est équilibré, on compare la hauteur de chaque barre des fréquences à… → 1/6 (pièges : 1/2 ; 1 ; la barre voisine) — 4-050", 2)],
  note="2 questions, sans calcul : comparer des nombres de même nature."),
 dict(p=P3, g=G6, r=FR, t='Applications', m=[('bb4dc318', 3, [0, 1, 2])], ecrire=[
  ("A2. Comparer deux diagrammes, 3 var. : le diagramme des fréquences et celui des probabilités d'une même roue (secteurs inégaux) ; pour quelle couleur l'écart est-il le plus grand ? (choix) ; quel est l'écart pour la couleur donnée ? (case, trois erreurs prévues) ; lequel des trois diagrammes de fréquences vient de cette roue ? (choix) — 4-050", 3)],
  note="6 questions : fréquence d'une face, dé truqué, simulation de 1 000 lancers (bb4dc318), puis ce que dit le BO, comparer les deux diagrammes (A2, neuf : aucun modèle ne le demande)."),
 dict(p=P3, g=G7, r=FR, t='Cours', m=[], ecrire=[
  ("C13. Carte « la fluctuation » : on refait la même série de n répétitions, les fréquences changent ; un écart à la probabilité ne prouve pas que la pièce est truquée ; exemple : quatre séries de 50 lancers d'une pièce, 0,46 ; 0,54 ; 0,5 ; 0,42 — 4-051", 0),
  ("C14. Vrai ou faux, 4 var. : « deux séries de 50 lancers donnent toujours la même fréquence » (faux) ; « une fréquence de 0,46 sur 50 lancers prouve que la pièce est truquée » (faux) ; « deux groupes peuvent trouver des fréquences différentes sans erreur » (vrai) ; « après cinq Face de suite, Pile a plus de chances » (faux) — 4-051", 2)],
  note="1 carte + 2 questions. La stabilisation quand le nombre de lancers grandit reste en 3e, comme dans le BO."),
 dict(p=P3, g=G7, r=FR, t='Applications', m=[('17a469bb', 3, [0, 1, 2])], ecrire=[],
  note="3 questions : trois groupes et leur pièce, deux simulations du même dé, le hasard ne compense pas. Rien à écrire."),
 dict(p=P3, g=None, r=FR, t='Bilan',
  m=[('bb4dc318', 1, [0, 1, 2]), ('17a469bb', 1, [0, 1, 2])],
  ecrire=[("C12", 1), ("M5", 1), ("A2", 1), ("C14", 1)],
  note="2 de l'existant + 4 neufs → 6 questions ; au moins une par série de la partie."),
 # ---------- Partie 4 : Programmer une simulation ----------
 dict(p=P4, g=G8, r=VI, t='Algorithmes', m=[], ecrire=[
  ("ALG1. Scratch, choix simple, 2 var. : compléter la condition d'un programme qui lance un dé 1 000 fois et compte les nombres supérieurs ou égaux à 5 (« résultat > 4 » ; pièges : « résultat > 5 » ; « résultat = 5 » ; « compteur > 4 ») ; compléter le tirage qui simule une roue à 8 secteurs (nombre aléatoire entre 1 et 8 ; pièges : 0 et 8 ; 1 et 7 ; 1 et 6) — 4-068", 2),
  ("ALG2. Scratch, une case, 2 var. : un programme tire 1 000 fois un nombre entre 1 et 10 et compte ceux qui sont inférieurs à 4 : le compteur affiché est proche de… → 300 ; la fréquence affichée est proche de… → 0,3 ; trois erreurs prévues par case — 4-068", 2),
  ("ALG3. Écrire le programme en rangeant ses lignes, 2 var. : lancer une pièce 100 fois et afficher le nombre de Pile (mettre compteur à 0 → répéter 100 fois → tirer 1 ou 2 → si c'est 1, ajouter 1 → après la boucle, dire compteur) ; même chose avec un dé et le 6 — 4-068", 2)],
  note="6 questions. L'élève complète, lit et range : le bloc de programme à écrire n'a pas de nombre aléatoire (outil n° 125, à faire). Pas de bilan pour cette partie."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["5"]).
PREPARATION = [
 dict(titre="Le hasard en 5e",
  m=[('c62697f1', 0), ('18f354de', 0), ('a3d686e2', 0), ('0d7dca16', 1, [2]), ('5d0dc0e5', 2, [0, 1]), ('f4f0d076', 1, [0]), ('573e296b', 1, [1])],
  note="3 cartes de Cours de 5e (vocabulaire du hasard ; calculer une probabilité ; répéter une expérience) + 5 questions de 5e : les issues d'un évènement (0d7dca16 v2), une probabilité en fraction (5d0dc0e5), en décimal (f4f0d076 v0), une fréquence (573e296b v1)."),
]

# Modèles publiés repris sans erreur prévue : erreurs prévues ajoutées dans le lot (numéros depuis 0).
COMPLETER = {
 '4d716358': "v0 (univers : une issue oubliée ; le 0 en trop ; le nombre de faces seul) ; v1 et v2 (évènement : le contraire ; une issue oubliée ; une issue en trop)",
 'abd1eeb7': "v0 (contraire de A : A lui-même ; B ; le contraire de B) ; v3 (A ∩ B vide : A ∪ B ; A ; B) — v1 et v2 en ont déjà",
}

ECARTES = {
 '3e : 72267870, 964ccd10, 67cefcc5, ff9aafea, cd2ffd9b, 2c0bc696, bfb21166': "la relation P(A ∪ B) + P(A ∩ B) = P(A) + P(B) est de 3e (3-033)",
 '3e : 6df4332a, b13443bb, 84f79eda, 302655b9, 6f76aeac': "la stabilisation des fréquences est de 3e (3-035)",
 '3e : 9f4ddef8, 10e7dfde, 2e131398, 57d6c759, c7928fc7': "simulations de 3e, avec deux dés ; ALG1 à ALG3 restent sur une seule épreuve",
 'f91149f2, 81bacf03 (4e, 4-068)': "photocopies, livraison, tortue : rien d'aléatoire, déjà placés avec les programmes de calcul",
 '5e et 6e : les autres modèles de probabilité et de fréquence': "déjà vus ; la Préparation reprend ce qui sert le chapitre",
}

PLUS_LOIN = "Le BO ne liste ni démonstration ni prolongement pour ces points : ni Démonstrations, ni « Pour aller plus loin »."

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
    neufs = sum(1 for s in S for e in s['ecrire'] if '.' in e[0][:5])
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
 "Quatre parties (Décrire le hasard ; Calculer une probabilité ; Répéter l'expérience ; Programmer une simulation), avec un bilan pour chacune des trois premières ? Recommandation : oui (la quatrième n'a que des programmes, qu'un bilan ne contient pas).",
 "Programmes Scratch à compléter, à lire et à ranger, sans attendre l'outil n° 125 (nombre aléatoire dans le bloc de programme à écrire) ? Recommandation : oui, comme en 3e.",
 "Préparation « Le hasard en 5e » (3 cartes et 5 questions de 5e), niveauxPreparation : [\"5\"] ? Recommandation : oui.",
 "Erreurs prévues de 4d716358 (v0 à v2) et de abd1eeb7 (v0, v3), dans le même lot ? Recommandation : oui.",
]

if __name__ == '__main__':
    if '--total' in sys.argv:
        total()
        sys.exit(0)
    o = ["<h2>Découpage et composition</h2>",
         "<p>Chapitre 14 de 4e, 8 points : 4-046 (univers, évènement, notations d'ensembles), 4-047 (contraire, réunion, intersection, ensemble vide), 4-048 (probabilité d'un évènement), 4-079 (évènement contraire), 4-049 (deux épreuves), 4-050 (distributions des fréquences et des probabilités), 4-051 (fluctuation), 4-068 (écrire un programme simple). "
         "Rangements lus en base : 4-046, 4-047 sous « événements » ; 4-048, 4-079 sous « probabilité simple » ; 4-049 sur la notion « Expériences aléatoires » ; 4-050, 4-051 sous « fréquences » ; 4-068 sous Algorithmique › « Variables et instructions ». Titres : <i>4e · &lt;groupe&gt; · &lt;type&gt;</i> ; bilans : <i>4e · &lt;partie&gt; · Bilan</i>.</p>",
         "<style>.compo{border-collapse:collapse;width:100%}.compo th,.compo td{border:1px solid var(--line);padding:6px 8px;vertical-align:top;text-align:left}.compo ul{margin:0;padding-left:1.1em}.compo tr:first-child{display:none}.compo,.compo tbody,.compo tr,.compo td{display:block;width:auto}.compo tr{border:1px solid var(--line);margin:0 0 12px;padding:8px}.compo td{border:0;padding:3px 0;overflow-wrap:anywhere}.compo td:nth-child(2),.compo td:nth-child(4){font-weight:700}</style>",
         "<table class='compo'><tr><th>Partie</th><th>Groupe</th><th>Notion</th><th>Type</th><th>Modèles publiés</th><th>À écrire</th><th>Recommandation</th></tr>"]
    for s in S:
        ecr = [e[0] + (f" ×{e[1]}" if e[1] and '.' not in e[0][:5] else '') for e in s['ecrire']]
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
