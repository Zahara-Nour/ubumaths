# Découpage et composition des séries de « Comparer par un rapport : ratios et grandeurs quotients » (4e)
# m = (id8, quantité[, variations]) ; « ecrire » = modèles à écrire (id provisoire, quantité ; 0 = carte) ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Sortie : l'introduction HTML de la page à cocher (python3 <ce fichier> > intro.html) ;
# `python3 <ce fichier> --total` : nombre de questions par série et total (jamais compté à la main).
import html
import sys

P1 = 'Grandeurs quotients'
P2 = 'Rapports et ratios'
VI = 'Vitesse'
RA = 'ratio'
SP = 'Situations de proportionnalité'
G1 = 'Grandeurs quotients'
G2 = 'Rapport et ratio'
G3 = 'Quatrième proportionnelle'
G4 = 'Partage proportionnel'
S = [
 # ---------- Partie 1 : Grandeurs quotients ----------
 dict(p=P1, g=G1, r=VI, t='Cours', m=[], ecrire=[
  ("C1. Carte « grandeur quotient » : le quotient de deux grandeurs (vitesse = distance ÷ durée, débit = volume ÷ durée, masse volumique = masse ÷ volume, prix au kilo, densité de population) ; son unité se lit « par » (km/h : kilomètres par heure ; on écrit aussi km·h⁻¹) ; les trois formules v = d ÷ t, d = v × t, t = d ÷ v ; une durée en heures et minutes se convertit en heures décimales (1 h 30 min = 1,5 h) — 4-052", 0),
  ("C2. Vrai ou faux, 4 var. : « 80 km/h veut dire 80 km parcourus en une heure » (vrai) ; « 1 h 30 min = 1,30 h » (faux : 1,5 h) ; « pour trouver la durée, on multiplie la distance par la vitesse » (faux : on divise) ; « 1 m/s = 3,6 km/h » (vrai : 3 600 m en une heure) ; valeurs tirées — 4-052", 4)],
  note="1 carte + 4 questions : ce qu'est une grandeur quotient et son unité, les trois formules, et les deux pièges de conversion (heures décimales, m/s ↔ km/h)."),
 dict(p=P1, g=G1, r=VI, t='Méthodes', m=[], ecrire=[
  ("M1. Choix simple, 4 var., sans calcul : « On connaît la distance et la vitesse. Pour trouver la durée, on… » → divise la distance par la vitesse (pièges : multiplie ; divise la vitesse par la distance ; soustrait) ; « … la vitesse et la durée ; pour la distance… » → multiplie (pièges : divise d par t ; additionne ; divise t par v) ; « Un trajet dure 45 min et la vitesse est demandée en km/h. D'abord… » → écrire 45 min en heures : 0,75 h (pièges : 0,45 h ; diviser par 100 ; rien à convertir) ; « Pour passer de m/s à km/h, on… » → multiplie par 3,6 (pièges : divise par 3,6 ; multiplie par 1 000 ; divise par 60) — 4-052", 4),
  ("M2. Étapes à ranger, 1 var. : convertir v km/h en m/s (« v km en 1 h » → « v × 1 000 m en 1 h » → « 1 h = 3 600 s » → « v × 1 000 ÷ 3 600 m en 1 s ») ; v tiré parmi 18, 36, 54, 72, 90, 108 — 4-052", 1)],
  note="5 questions, sans calcul : quelle formule selon ce qu'on cherche, convertir la durée avant de calculer, et l'ordre d'une conversion d'unité composée."),
 dict(p=P1, g=G1, r=VI, t='Applications', m=[('6b44d220', 1, [0]), ('1f44f932', 3, [0, 1, 2]), ('1dd4d0ea', 2, [0, 2, 3])], ecrire=[
  ("A1. Distance ou durée, 2 var. : une voiture roule à v km/h pendant h h m min (30, 15 ou 45 min) : distance = ? (v × durée en heures) ; un randonneur parcourt d km à v km/h : durée = ? h ? min ; trois erreurs prévues par case (minutes lues comme centièmes d'heure : 1 h 30 = 1,3 h ; v ÷ d au lieu de d ÷ v ; d × v) — 4-052", 2),
  ("A2. km/h et m/s, 2 var. : v km/h = ? m/s (v multiple de 18) ; w m/s = ? km/h (× 3,6) ; trois erreurs prévues par case (÷ 3,6 et × 3,6 inversés ; × 1 000 sans diviser par 3 600 ; ÷ 60 au lieu de ÷ 3 600) — 4-052", 2)],
  note="10 questions : vitesse moyenne (6b44d220), trois grandeurs quotients en contexte (1f44f932 : vitesse en minutes, débit L/min → m³/h, masse volumique), trois conversions d'unités composées (1dd4d0ea v0, v2, v3), puis distance et durée avec des heures et minutes (A1) et km/h ↔ m/s (A2), absents du publié. Écartés de 1dd4d0ea : v1 (km/h en km/s, 3 600 ou 7 200 seulement), v4 et v5 (m/ms, unité sans usage au collège)."),
 dict(p=P1, g=G1, r=VI, t='Problèmes', m=[('ae994710', 1, [0, 1])], ecrire=[
  ("P1. Problèmes en situation, 4 var. : densité de population, quelle ville est la plus peuplée au km² ? (choix : A, B, autant ; piège : la plus peuplée en tout) ; consommation de c L aux 100 km, litres pour un trajet de d km ; une piscine de V m³ remplie à q m³/h, durée en heures ; un guépard à g m/s et une voiture à v km/h, lequel va le plus vite ? (choix, après conversion) ; trois erreurs prévues par case numérique (c × d sans ÷ 100 ; c ÷ d × 100 ; q ÷ V ; V × q) — 4-052", 4)],
  note="5 questions : le prix au kilo, grandeur quotient en contexte (ae994710, 5e : quel paquet est le moins cher), puis quatre grandeurs quotients de la vie courante (P1, neuf : habitants/km², L/100 km, m³/h, comparer m/s et km/h)."),
 dict(p=P1, g=None, r=VI, t='Bilan',
  m=[('6b44d220', 1, [0]), ('1f44f932', 1, [0, 1, 2]), ('1dd4d0ea', 1, [0, 2, 3]), ('ae994710', 1, [0, 1])],
  ecrire=[("C2", 1), ("M1", 2), ("M2", 1), ("A1", 1), ("A2", 1), ("P1", 1)],
  note="4 de l'existant + 7 neufs → 11 questions ; au moins une par série de la partie ; bilan rangé sous « Vitesse »."),
 # ---------- Partie 2 : Rapports et ratios ----------
 dict(p=P2, g=G2, r=RA, t='Cours', m=[], ecrire=[
  ("C3. Carte « rapport et ratio » : le rapport de a à b est le quotient a ÷ b (« a est k fois plus grand que b ») ; un ratio a : b compare deux quantités (2 : 3 = « 2 parts pour 3 parts ») ; l'ordre compte (2 : 3 n'est pas 3 : 2) ; un ratio se simplifie comme une fraction (12 : 18 = 2 : 3) ; dans le ratio 2 : 3, la première quantité est les 2/5 du total ; un ratio peut avoir trois nombres (1 : 2 : 3) — 4-053", 0),
  ("C4. Vrai ou faux, 4 var. : « le rapport de 12 à 4 est 3 » (vrai) ; « les ratios 2 : 3 et 3 : 2 disent la même chose » (faux : l'ordre compte) ; « 8 : 12 = 2 : 3 » (vrai) ; « filles et garçons dans le ratio 2 : 3 : les filles sont les 2/3 de la classe » (faux : 2/5) ; valeurs tirées — 4-053", 4)],
  note="1 carte + 4 questions : rapport, ratio, ordre, simplification, et le piège le plus courant (2 : 3 lu comme la fraction 2/3 du total)."),
 dict(p=P2, g=G2, r=RA, t='Méthodes', m=[], ecrire=[
  ("M3. Choix simple, 3 var., sans calcul : « Pour comparer deux sirops dans les ratios 1 : a et 2 : b, on… » → ramène les deux à une même quantité de sirop (pièges : compare les différences ; compare a et b ; compare les sommes) ; « Pour simplifier le ratio 12 : 18, on… » → divise les deux nombres par le même nombre (pièges : soustrait le même nombre ; divise seulement le premier ; on ne peut pas) ; « Dans le ratio a : b, la part de la première quantité dans le total est… » → a ÷ (a + b) (pièges : a ÷ b ; b ÷ a ; a ÷ (a × b)) — 4-053", 3)],
  note="3 questions, sans calcul : comparer deux ratios, simplifier, passer du ratio à la part du total."),
 dict(p=P2, g=G2, r=RA, t='Applications', m=[('342cff76', 3, [0, 1, 2])], ecrire=[
  ("A3. Écrire et simplifier un ratio, 3 var. : situation → ratio simplifié (« 150 g de beurre pour 250 g de farine : ratio beurre : farine = ? : ? ») ; simplifier un ratio de trois nombres (18 : 24 : 30 = ? : ? : ?) ; ratio → fraction du total (filles : garçons = 3 : 5, fraction de filles = ?) ; trois erreurs prévues par case (ordre inversé ; non simplifié ; 3/5 au lieu de 3/8) — 4-053", 3)],
  note="6 questions : rapport d'effectifs, « k fois » dans les deux sens, comparer deux mélanges (342cff76 v0–v2), puis écrire, simplifier et lire un ratio (A3, neuf)."),
 dict(p=P2, g=G2, r=RA, t='Problèmes', m=[], ecrire=[
  ("P3. Problèmes en situation, 2 var. : une pâte à crêpes, farine : lait dans le ratio 1 : 2 (ou 2 : 5), on a f g de farine, combien de lait ? ; une maquette au ratio 1 : n (l'échelle est un ratio), longueur réelle d'un objet de ℓ cm sur la maquette, en mètres ; trois erreurs prévues par case (ratio inversé ; f + écart au lieu de × ; unité non convertie) — 4-053", 2)],
  note="2 questions : le ratio dans une recette et dans une échelle de maquette ; le partage a sa propre série plus bas."),
 dict(p=P2, g=G3, r=SP, t='Cours', m=[], ecrire=[
  ("C5. Carte « égalités de rapports et quatrième proportionnelle » : deux suites de nombres sont proportionnelles quand les rapports sont égaux (x₁ ÷ y₁ = x₂ ÷ y₂ = …), on dit aussi qu'elles sont dans le même ratio ; si a ÷ b = c ÷ d, alors a × d = b × c (produits en croix) ; la quatrième proportionnelle x de a, b, c (a ÷ b = c ÷ x) vaut b × c ÷ a — 4-054", 0),
  ("C6. Vrai ou faux, 4 var. : « si a/b = c/d, alors a × d = b × c » (vrai) ; « 2, 3, 5 et 6, 9, 15 sont proportionnels » (vrai) ; « ajouter le même nombre à a et à b garde le rapport a/b » (faux) ; « dans a/b = c/x, x = a × c ÷ b » (faux : x = b × c ÷ a) ; valeurs tirées — 4-054", 4)],
  note="1 carte + 4 questions : proportionnalité dite par des rapports égaux, les produits en croix, et les deux pièges (additionner, mauvaise diagonale)."),
 dict(p=P2, g=G3, r=SP, t='Méthodes', m=[], ecrire=[
  ("M4. 3 var., sans calcul : étapes à ranger d'un calcul de quatrième proportionnelle par le produit en croix (écrire l'égalité des rapports → égaler les produits en croix → isoler x → calculer) ; choix « dans le tableau a | b / c | ?, le nombre manquant est… » → b × c ÷ a (pièges : a × c ÷ b ; a × b × c ; b + c − a) ; choix « 4 kg coûtent 10 €, prix de 6 kg : quelle procédure ? » contre « 7 kg coûtent 17,50 €, prix de 3 kg » → produit en croix ou retour à l'unité quand aucun coefficient simple ne se voit (pièges : additionner ; il manque une donnée) — 4-055", 3)],
  note="3 questions, sans calcul : l'ordre du produit en croix, la bonne diagonale, et quand le produit en croix sert (les procédures de 6e restent possibles)."),
 dict(p=P2, g=G3, r=SP, t='Applications', m=[('21c79ea0', 3, [0, 1, 2]), ('44a3062b', 4, [0, 1, 2, 3, 4, 5])], ecrire=[],
  note="7 questions : égalités de rapports et ratio a : b : c (21c79ea0 v0–v2 : y, c, « sont-ils dans le ratio ? »), puis quatrième proportionnelle dans un tableau ou une égalité de quotients (44a3062b, 4 tirages parmi 6 variations). Rien à écrire."),
 dict(p=P2, g=G3, r=SP, t='Problèmes', m=[], ecrire=[
  ("P4. Problèmes en situation, 2 var. : une voiture consomme c L pour d km, combien pour d' km (aucun coefficient simple) ; change de monnaie, 1 € = t $ (décimal), combien d'euros pour s $ (arrondi au centime) ; trois erreurs prévues par case (mauvaise diagonale ; écart ajouté ; s × t au lieu de s ÷ t) — 4-055", 2)],
  note="2 questions : la quatrième proportionnelle quand les nombres ne se prêtent pas au calcul mental."),
 dict(p=P2, g=G4, r=RA, t='Méthodes', m=[], ecrire=[
  ("M5. 2 var., sans calcul : étapes à ranger d'un partage de N dans le ratio a : b (compter les parts a + b → valeur d'une part N ÷ (a + b) → part de chacun) ; choix « partager N dans le ratio 2 : 3, la première part est… » → les 2/5 de N (pièges : les 2/3 de N ; N ÷ 2 ; N − 3) — 4-059", 2)],
  note="2 questions, sans calcul : l'ordre d'un partage proportionnel, et le piège du 2/3."),
 dict(p=P2, g=G4, r=RA, t='Applications', m=[('0c5f6039', 2, [0, 1])], ecrire=[
  ("A5. Partage à l'envers, 2 var. : Inès et Tom dans le ratio a : b, Inès reçoit x €, part de Tom = ? et total = ? ; deux parts dans le ratio a : b diffèrent de d €, total = ? ; trois erreurs prévues par case (x × b ÷ a inversé ; x + b ; d × (a + b)) — 4-059", 2)],
  note="4 questions : partage à deux et à trois (0c5f6039 v0, v1), puis partage à l'envers (A5, neuf : une part connue, ou l'écart)."),
 dict(p=P2, g=G4, r=RA, t='Problèmes', m=[('0c5f6039', 1, [2])], ecrire=[
  ("P5. Problèmes en situation, 2 var. : un béton ciment : sable : gravier dans le ratio 1 : 2 : 3, masse de sable pour m kg de béton ; une prime partagée selon les heures travaillées (h₁ et h₂ heures), part de chacun ; trois erreurs prévues par case (partage égal ; m ÷ 2 ; ratio lu comme fraction 2/3) — 4-059", 2)],
  note="3 questions : la tombola partagée selon les mises (0c5f6039 v2), le béton et la prime (P5, neuf)."),
 dict(p=P2, g=None, r=SP, t='Bilan',
  m=[('342cff76', 1, [0, 1, 2]), ('21c79ea0', 1, [0, 1, 2]), ('44a3062b', 1, [0, 1, 2, 3, 4, 5]), ('0c5f6039', 1, [0, 1])],
  ecrire=[("C4", 1), ("M3", 1), ("A3", 1), ("P3", 1), ("C6", 1), ("M4", 1), ("P4", 1), ("M5", 1), ("A5", 1), ("P5", 1)],
  note="4 de l'existant + 10 neufs → 14 questions ; au moins une par série de la partie ; bilan rangé sous « Situations de proportionnalité », nœud commun à « ratio » et « quatrième proportionnelle »."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["5", "6"]).
PREPARATION = [
 dict(titre="Coefficient, quotients et « par » en 5e",
  m=[('1843ccd9', 0), ('8658f28c', 0), ('2f031150', 0), ('d960edfb', 1, [1]), ('961e9745', 1, [0, 1]), ('a1096194', 1, [0]), ('570a6e6b', 1, [0, 1]), ('3cfccd63', 1, [1])],
  note="3 cartes de Cours (« prix au kilo », « par minute », 6e ; le coefficient de proportionnalité, 5e ; reconnaître la proportionnalité avec les quotients, 5e) + 5 questions : « par minute » (d960edfb v1, 6e), vitesse moyenne en km/h (961e9745, 5e), le coefficient, prix d'un kilo (a1096194 v0, 5e), quotients égaux (570a6e6b, 5e), retour à l'unité dans une recette (3cfccd63 v1, 6e)."),
]

# Modèles publiés repris sans erreur prévue : erreurs prévues ajoutées dans le lot (numéros depuis 0).
COMPLETER = {
 '6b44d220': "v0 (vitesse = d ÷ t : d × t ; t ÷ d ; d recopiée)",
 '1dd4d0ea': "v0 (km/h → m/h : × 100 ; ÷ 1 000 ; recopié) ; v2 (m/s → km/s : × 1 000 ; ÷ 100 ; recopié) ; v3 (m/s → m/h : × 60 ; × 1 000 ; ÷ 3 600) — v1, v4, v5 hors des séries",
 '342cff76': "v0 (rapport filles/garçons : inversé ; filles/total ; différence) ; v1 (AB = k × CD : 1/k ; a − c ; CD = ? × AB : k ; c − a) — v2 est un choix",
 '21c79ea0': "v0 (y : x + q − p, écart ajouté ; p × q ÷ x, mauvaise diagonale ; x recopié) ; v1 (c : a + r − p ; a × p ÷ r ; q × k, mauvais rapport) — v2 est un choix",
 '0c5f6039': "v0 (part d'Inès : N ÷ 2, partage égal ; N × a ÷ b, ratio lu comme fraction ; part de Tom) ; v1 (N ÷ 3 ; N ÷ n ; part d'un autre) ; v2 (G ÷ 2 ; la mise recopiée ; part de Noé)",
}

ECARTES = {
 '1dd4d0ea v1, v4, v5': "km/h en km/s (3 600 ou 7 200 seulement), m/s ↔ m/ms : conversions sans usage au collège ; A2 (km/h ↔ m/s) les remplace",
 'b9cd5fca (5e)': "vitesse, distance et durée en heures entières : A1 (neuf) le fait avec des heures et minutes, au niveau de 4e",
 'd1aac3e8, 17eefe40 (6e)': "choisir une procédure, retour à l'unité en étapes : niveau 6e ; M4 reprend la question avec le produit en croix",
 '2de : 1c2ae50a, 0e065a78, b752e9ac, d8b9e814, 313ae1a2, 1d25a492': "comparer par une différence ou un rapport : modèles de Seconde, niveau suivant",
 '4f599434, 5c9f9111, 723c3b0b, d727be44, ccb51039, 76f5f143 (4e)': "pourcentages et coefficient multiplicateur : chapitre 13",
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
 "Deux parties (Grandeurs quotients ; Rapports et ratios), un bilan chacune ? Recommandation : oui (les vitesses et unités composées d'un côté, les rapports, ratios et partages de l'autre ; « Vitesse » et « Situations de proportionnalité » n'ont en commun que « Proportionnalité »).",
 "Préparation « Coefficient, quotients et « par » en 5e » (3 cartes de 6e et 5e, 5 questions de 6e et 5e), niveauxPreparation : [\"5\", \"6\"], et ae994710 (5e) en Problèmes de la partie 1, niveauxAcceptes : [\"5\"] ? Recommandation : oui.",
 "Erreurs prévues des cinq publiés de 4e repris qui n'en ont pas (6b44d220 v0 ; 1dd4d0ea v0, v2, v3 ; 342cff76 v0, v1 ; 21c79ea0 v0, v1 ; 0c5f6039 v0–v2), dans le même lot ? Recommandation : oui.",
]

if __name__ == '__main__':
    if '--total' in sys.argv:
        total()
        sys.exit(0)
    o = ["<h2>Découpage et composition</h2>",
         "<p>Chapitre 12 de 4e, 5 points : 4-052 (grandeurs quotients, avec ou sans unités), 4-053 (comparer par un rapport ou un ratio), 4-054 (proportionnalité par des égalités de rapports ou un ratio), 4-055 (quatrième proportionnelle), 4-059 (partage proportionnel). "
         "Rangements lus en base : 4-052 sous Proportionnalité › Vitesse ; 4-053, 4-054, 4-059 sous Proportionnalité › Situations de proportionnalité › ratio ; 4-055 sous … › quatrième proportionnelle. Chaque groupe porte un nom de groupe ; titres : <i>4e · &lt;groupe&gt; · &lt;type&gt;</i> ; bilans : <i>4e · &lt;partie&gt; · Bilan</i>.</p>",
         "<table><tr><th>Partie</th><th>Groupe</th><th>Notion</th><th>Type</th><th>Modèles publiés</th><th>À écrire</th><th>Recommandation</th></tr>"]
    for s in S:
        ecr = [e[0] + (f" ×{e[1]}" if e[1] and '.' not in e[0][:4] else '') for e in s['ecrire']]
        o.append("<tr>" + "".join(f"<td>{c}</td>" for c in [
            html.escape(s['p']), html.escape(s['g'] or '—'), html.escape(s['r']), s['t'], mods(s['m']) or '—',
            "<ul>" + "".join(li(x) for x in ecr) + "</ul>" if ecr else '—', html.escape(s['note'])]) + "</tr>")
    o.append("</table><h3>Préparation (niveaux 5 et 6)</h3><ul>")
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
