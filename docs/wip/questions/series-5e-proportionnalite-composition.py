# Découpage et composition des séries de « Raisonner sur des parts : proportionnalité et pourcentages » (5e)
# m = (id8, quantité[, variations retenues]) ; « ecrire » = modèles à écrire (id provisoire, quantité, texte) ;
# « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Lancer : python3 docs/wip/questions/series-5e-proportionnalite-composition.py [--json <sortie>]
#          → totaux (et la composition en JSON pour la page à cocher).
import json
import sys

P1, P2 = 'Reconnaître et utiliser la proportionnalité', 'Proportions et pourcentages'
G1, G2, G3, G4, G5 = ('Reconnaître une situation de proportionnalité', 'Proportionnalité et graphique',
                      'Le coefficient de proportionnalité', 'Exprimer une proportion en pourcentage',
                      'Appliquer un pourcentage')
CA, SP, CO, PC = ('caractérisation', 'Situations de proportionnalité', 'coefficient de proportionnalité',
                  'calculs de pourcentages')
S = [
 # ── Partie 1 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g=G1, r=CA, t='Cours', m=[('e289a547', 2, [0, 1])], ecrire=[
  ('C1', 1, "Carte « Reconnaître la proportionnalité dans un tableau » : on calcule, dans chaque colonne, le quotient (nombre du bas) ÷ (nombre du haut) ; tous égaux → proportionnalité, et ce quotient commun est le coefficient ; un seul différent → non ; exemple : 2 kg → 5 €, 4 kg → 10 €, 6 kg → 15 € (quotients 2,5) ; contre-exemple taxi — 5-090"),
  ('C2', 3, "Vrai ou faux, 3 var. (nombres tirés) : « si les quotients prix ÷ masse sont tous égaux, le prix est proportionnel à la masse » (vrai) ; « si les écarts entre les prix sont égaux, c'est un tableau de proportionnalité » (faux, contre-exemple tiré à montant fixe) ; « un seul quotient différent suffit pour dire que ce n'est pas proportionnel » (vrai) — 5-090")],
  note="1 carte + 5 questions : le critère de 5e (quotients égaux, C1, C2) et deux pièges de 6e : « l'une augmente quand l'autre augmente » et le taxi à prise en charge (e289a547 v0, v1)."),
 dict(p=P1, g=G1, r=CA, t='Méthodes', m=[('c1ff646a', 1), ('521bb830', 1)], ecrire=[
  ('M1', 1, "« Les étapes pour savoir si un tableau est de proportionnalité » : 3 étapes à ranger (calculer le quotient dans chaque colonne ; comparer les quotients ; conclure), tableau tiré — 5-090")],
  note="3 questions sans calcul : que vérifier (c1ff646a, 6e), un seul contre-exemple suffit (521bb830, 6e), puis l'ordre des gestes avec les quotients (M1)."),
 dict(p=P1, g=G1, r=CA, t='Applications', m=[('06df72fd', 3), ('570a6e6b', 2), ('496ac62e', 1), ('d01e97d6', 1)], ecrire=[],
  note="7 questions : situations concrètes du BO, prix, recettes, distances, échelles (06df72fd, 5e, ses trois variations), quotients à calculer puis conclure (570a6e6b, 5e, ses deux variations), tableaux à juger (496ac62e, d01e97d6, 6e). Rien à écrire."),
 dict(p=P1, g=G2, r=SP, t='Cours', m=[], ecrire=[
  ('C3', 1, "Carte « Proportionnalité et graphique » : chaque colonne du tableau donne un point (1re ligne en abscisse, 2e en ordonnée) ; une situation de proportionnalité est représentée par des points alignés avec l'origine ; des points alignés sur une droite qui ne passe pas par l'origine (taxi, abonnement) ou des points non alignés → pas de proportionnalité ; figure : deux droites — 5-141"),
  ('C4', 3, "Vrai ou faux, 3 var. : « des points alignés représentent toujours une situation de proportionnalité » (faux) ; « si le prix est proportionnel à la masse, le point (0 ; 0) est sur la droite » (vrai) ; « les points d'une situation de proportionnalité sont sur une droite qui passe par l'origine du repère » (vrai) — 5-141")],
  note="1 carte + 3 questions : le critère graphique et son piège (alignés, mais pas avec l'origine). Rien n'existe : les cartes de 6e ne parlent pas de graphique."),
 dict(p=P1, g=G2, r=SP, t='Méthodes', m=[], ecrire=[
  ('M2', 2, "Choix simple, 2 var. : « Pour savoir si ce graphique représente une situation de proportionnalité, que vérifie-t-on ? » (les points sont alignés et la droite passe par l'origine ; pièges : les points montent, les points sont alignés, le premier point est en (1 ; 1)) ; « Pour représenter ce tableau, quel point place-t-on pour la colonne (3 ; 12) ? » (abscisse 3, ordonnée 12 ; pièges : (12 ; 3), (3 ; 3), (0 ; 12)) — 5-141, 5-089 → un point : 5-141")],
  note="2 questions sans calcul : que regarder sur un graphique, et comment une colonne devient un point."),
 dict(p=P1, g=G2, r=SP, t='Applications', m=[('3838457d', 1, [0]), ('5ae1954a', 2), ('9567cb1d', 1), ('6191801f', 2)], ecrire=[
  ('A1', 2, "« Lire un graphique de proportionnalité », saisie, droite passant par l'origine dans un repère (masse → prix ; durée → distance), compléter un tableau de 2 cases (une valeur lue sur la grille, une calculée hors du graphique) ; 2 var. Erreurs prévues : abscisse et ordonnée échangées, la valeur d'à côté sur la grille, l'ajout au lieu de la multiplication pour la case hors graphique — 5-089")],
  note="8 questions : représenter par un tableau (3838457d v0, 6e) et par un graphique (5ae1954a, 5e, placer les points), reconnaître sur un graphique (9567cb1d, 6191801f, 5e : alignés avec l'origine, alignés sans l'origine, pas alignés), puis lire un graphique pour compléter un tableau (A1), qui manque."),
 dict(p=P1, g=G3, r=CO, t='Cours', m=[('d960edfb', 1, [0])], ecrire=[
  ('C5', 1, "Carte « Le coefficient de proportionnalité » : le nombre par lequel on multiplie la 1re grandeur pour obtenir la 2de ; il a un sens : prix unitaire (€ par kg), vitesse moyenne (km par h : 150 km en 2 h → 75 km/h), échelle (1 cm pour 500 m = 50 000 cm → 1/50 000) ; pour trouver la 2de grandeur on multiplie, pour trouver la 1re on divise — 5-088"),
  ('C6', 3, "Vrai ou faux, 3 var. (nombres tirés) : « 150 km en 2 h, c'est une vitesse moyenne de 75 km/h » (vrai) ; « 3 kg coûtent 12 € : le prix au kilo est 36 € » (faux) ; « à l'échelle 1/1 000, 1 cm sur le plan représente 10 m en vrai » (vrai) — 5-088")],
  note="1 carte + 4 questions : le coefficient dans les trois contextes du BO (prix unitaire, vitesse moyenne, échelle), et le sens de « le kilo » (d960edfb v0, 6e)."),
 dict(p=P1, g=G3, r=CO, t='Méthodes', m=[('0875dd5f', 1, [0])], ecrire=[
  ('M3', 2, "Choix simple, 2 var. : « Le prix est de 4 € le kilo. Pour trouver la masse achetée avec 18 €, que fait-on ? » (diviser 18 par 4 ; pièges : multiplier, soustraire, diviser 4 par 18) ; « Un car roule à 60 km/h. Pour trouver la distance parcourue en 3 h, que fait-on ? » (multiplier 60 par 3 ; pièges : diviser, ajouter, diviser 3 par 60) — 5-088"),
  ('M4', 2, "Choix simple, 2 var. : « Quel calcul donne le coefficient (le prix d'un kilo) ? » prix ÷ masse (pièges : masse ÷ prix, prix − masse, prix × masse) ; « Quel calcul donne la vitesse moyenne ? » distance ÷ durée (pièges : durée ÷ distance, distance × durée, distance − durée) — 5-088")],
  note="5 questions sans calcul : multiplier ou diviser par le coefficient (0875dd5f v0, 6e, échelle ; M3, prix et vitesse), et quel quotient donne le coefficient (M4)."),
 dict(p=P1, g=G3, r=CO, t='Applications', m=[('8a3191ce', 1), ('3838457d', 1, [1]), ('d960edfb', 1, [2])], ecrire=[
  ('A2', 2, "« Calculer une vitesse moyenne », saisie en km/h, 2 var. : durée entière (180 km en 3 h) ; durée en demi-heures ou en minutes simples (45 km en 30 min, 20 km en 15 min). Erreurs prévues : durée ÷ distance, distance × durée, la distance recopiée (v1 : la distance ÷ le nombre de minutes) — 5-088"),
  ('A3', 2, "« Compléter un tableau avec le coefficient », saisie, 3 cases : le coefficient puis deux valeurs (l'une par multiplication, l'autre par division), 2 var. : coefficient entier (prix au kilo) ; coefficient décimal (2,5 € le litre). Erreurs prévues par case : le coefficient inversé, la division au lieu de la multiplication (et l'inverse), l'ajout du coefficient — 5-088"),
  ('A4', 2, "« Trouver l'échelle d'un plan ou d'une carte », saisie, fraction 1/n, 2 var. : 1 cm pour n m (plan) ; 1 cm pour n km (carte). Erreurs prévues : 1/n sans conversion (1/5 au lieu de 1/500), une conversion de trop ou de moins (facteur 10), n/1 — 5-088")],
  note="9 questions : le coefficient d'un tableau (8a3191ce, 5e), le prix au kilo (3838457d v1, d960edfb v2, 6e), puis les trois contextes du BO, qui manquent en 5e : vitesse moyenne (A2), tableau complété avec le coefficient (A3), échelle (A4)."),
 dict(p=P1, g=G3, r=CO, t='Problèmes', m=[], ecrire=[
  ('P1', 2, "« Problème : quelle offre est la moins chère ? », choix nommé (« le paquet A », « le paquet B », « le même prix »), 2 var. : deux paquets de masses et de prix différents (500 g à 3 € contre 750 g à 4,20 €) ; deux bouteilles (1,5 L contre 2 L) ; jamais le même prix unitaire, l'offre la plus grosse pas toujours la moins chère — 5-088"),
  ('P2', 2, "« Problème : vitesse moyenne et durée », saisie, 2 var. : un cycliste roule à v km/h, quelle distance en t h (ou en 30 min) ; un train roule à v km/h, combien d'heures pour d km. Erreurs prévues : la division au lieu de la multiplication (et l'inverse), v + t, d − v — 5-088")],
  note="4 questions en contexte : comparer des prix unitaires et utiliser une vitesse moyenne. Rien n'existe en 5e."),
 dict(p=P1, g=None, r=SP, t='Bilan', m=[('06df72fd', 1, [0]), ('570a6e6b', 1, [0]), ('6191801f', 1), ('8a3191ce', 1)], ecrire=[
  ('C2', 1, ''), ('M1', 1, ''), ('C4', 1, ''), ('M2', 1, ''), ('A1', 1, ''), ('C6', 1, ''), ('M3', 1, ''), ('A2', 1, ''), ('A3', 1, ''), ('A4', 1, ''), ('P1', 1, ''), ('P2', 1, '')],
  note="16 questions, une par geste ; aucun programme ni démonstration. Notion : « Situations de proportionnalité » (nœud commun aux trois groupes)."),
 # ── Partie 2 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g=G4, r=PC, t='Cours', m=[('f6b91980', 2, [0, 1])], ecrire=[
  ('C7', 1, "Carte « Exprimer une proportion en pourcentage » : a sur b, c'est la fraction a/b ; on l'écrit avec le dénominateur 100, au besoin après l'avoir simplifiée ; exemple du BO : 12 sur 48 = 12/48 = 1/4 = 25/100 = 25 % ; élection : 6 voix sur 24 = 25 % — 5-086"),
  ('C8', 2, "Vrai ou faux, 2 var. (nombres tirés) : « 12 sur 48, c'est 12 % » (faux) ; « 18 sur 24, c'est 3/4, donc 75 % » (vrai) — 5-086")],
  note="1 carte + 4 questions : la proportion vue comme une fraction, simplifiée puis écrite sur 100 (C7, C8, le cas que la 6e ne fait pas : 48 n'est pas un diviseur de 100), et deux V/F de 6e (f6b91980 v0, v1)."),
 dict(p=P2, g=G4, r=PC, t='Méthodes', m=[('cd20df0e', 1)], ecrire=[
  ('M5', 2, "Choix simple, 2 var. : « Pour exprimer 12 sur 48 en pourcentage, que fait-on d'abord ? » (simplifier 12/48 en 1/4 ; pièges : calculer 48 − 12, écrire 12 %, multiplier 12 par 100) ; même question avec 21 sur 35 (3/5) — 5-086"),
  ('M6', 1, "« Les étapes pour exprimer une proportion en pourcentage » : 4 étapes à ranger (écrire la fraction ; la simplifier ; l'écrire avec le dénominateur 100 ; lire le pourcentage), nombres tirés — 5-086")],
  note="4 questions sans calcul : la méthode de 6e quand le total divise 100 (cd20df0e), puis simplifier d'abord quand il ne le divise pas (M5, M6)."),
 dict(p=P2, g=G4, r=PC, t='Applications', m=[('ade95ae4', 3), ('35754c24', 1), ('5c8a6da6', 1, [0]), ('8fd459da', 1, [1])], ecrire=[],
  note="6 questions : proportions à simplifier d'abord (ade95ae4, 5e, ses trois variations, élection du BO), total qui divise 100 ou multiple de 100 (35754c24, 5c8a6da6 v0, 6e), et une fraction écrite sur 100 puis en pourcentage (8fd459da v1, 6e). Rien à écrire."),
 dict(p=P2, g=G4, r=PC, t='Problèmes', m=[], ecrire=[
  ('P3', 2, "« Problème : les pourcentages d'une élection », saisie, tableau du BO (4 candidats, total tiré parmi 20, 24, 25, 40, 50), 4 cases (le pourcentage de chacun), 2 var. (élection, sondage sur les sports). Erreurs prévues par case : le nombre de voix recopié, voix ÷ total sans × 100, le pourcentage d'un autre total (voix ÷ 100) — 5-086"),
  ('P4', 2, "« Problème : quelle classe a la plus grande proportion ? », choix nommé (« la 5e A », « la 5e B », « autant »), 2 var. : 12 élèves sur 25 contre 15 sur 30 ; 9 sur 20 contre 14 sur 40 ; jamais égales, le plus grand nombre pas toujours la plus grande proportion — 5-086")],
  note="4 questions en contexte : l'élection du BO et comparer deux proportions. Rien n'existe en 5e."),
 dict(p=P2, g=G5, r=PC, t='Cours', m=[('e862989b', 2, [0, 1])], ecrire=[
  ('C9', 1, "Carte « Appliquer un pourcentage » : prendre p % de N, c'est multiplier N par p/100 (N × p ÷ 100) ; pourcentages de tête : 1 % (÷ 100), 10 % (÷ 10), 50 % (÷ 2), 25 % (÷ 4) ; 7 % de 300 = 7 × 3 = 21 ; exemple du BO : 25 % de 48 = 12 — 5-140"),
  ('C10', 2, "Vrai ou faux, 2 var. (nombres tirés) : « 1 % de 350, c'est 3,5 » (vrai) ; « 25 % de 48, c'est 48 ÷ 25 » (faux) — 5-140")],
  note="1 carte + 4 questions : la règle générale (C9, la 6e ne fait que les pourcentages usuels), 1 % (C10) et deux V/F de 6e (e862989b v0, v1 : 10 %, et le piège p % de N = N − p)."),
 dict(p=P2, g=G5, r=PC, t='Méthodes', m=[('da43d9e0', 2, [1, 2])], ecrire=[
  ('M7', 2, "Choix simple, 2 var. : « Pour calculer 7 % de 300, quel calcul fait-on ? » (300 × 7 ÷ 100 ; pièges : 300 ÷ 7, 300 − 7, 300 × 7) ; « Pour calculer 35 % de 60 » (60 × 35 ÷ 100 ; mêmes pièges) — 5-140"),
  ('M8', 1, "Choix simple : « Un jean coûte 60 €, il est soldé de 20 %. Quel calcul donne le prix payé ? » (60 − 20 % de 60 ; pièges : 60 − 20, 20 % de 60, 60 + 20 % de 60), nombres tirés — 5-085")],
  note="5 questions sans calcul : les pourcentages usuels de tête (da43d9e0 v1, v2, 6e : 25 %, 75 %), le calcul pour un pourcentage quelconque (M7) et le prix après une réduction (M8)."),
 dict(p=P2, g=G5, r=PC, t='Applications', m=[('950cfa36', 3), ('f2ffb9fd', 2, [0, 1])], ecrire=[
  ('A5', 2, "« Appliquer un pourcentage quelconque », saisie, « p % de N = ? », 2 var. : p de 1 à 99 et N multiple de 100 (7 % de 300) ; p usuel (25, 75, 20) et N qui n'est pas un multiple de 100 (25 % de 48, 20 % de 35). Erreurs prévues : N × p (sans ÷ 100), N ÷ p, N − p — 5-140")],
  note="7 questions : 1 % d'une quantité et passer par 1 % (950cfa36, 5e, ses trois variations), décomposer 60 % et 90 % (f2ffb9fd v0, v1, 6e), puis un pourcentage quelconque (A5)."),
 dict(p=P2, g=G5, r=PC, t='Problèmes', m=[('ef08a256', 2), ('f9e9637c', 1, [3])], ecrire=[
  ('P5', 2, "« Problème : une augmentation en pourcentage », saisie, 2 cases (montant de l'augmentation, nouveau prix), 2 var. : un abonnement augmente de 10 % ; un loyer de 5 %. Erreurs prévues : le pourcentage ajouté tel quel (N + p), la réduction au lieu de l'augmentation (N − p % de N), le montant de l'augmentation donné comme nouveau prix — 5-085")],
  note="5 questions en contexte : réductions de 10, 25 et 50 % (ef08a256, 5e), une proportion appliquée à une masse (f9e9637c v3, 6e, le sucre d'un yaourt), puis une augmentation (P5), qui manque."),
 dict(p=P2, g=None, r=PC, t='Bilan', m=[('cd20df0e', 1), ('ade95ae4', 1, [0]), ('da43d9e0', 1, [2]), ('950cfa36', 1, [2]), ('ef08a256', 1, [1])], ecrire=[
  ('C8', 1, ''), ('M5', 1, ''), ('M6', 1, ''), ('P3', 1, ''), ('P4', 1, ''), ('C10', 1, ''), ('M7', 1, ''), ('M8', 1, ''), ('A5', 1, ''), ('P5', 1, '')],
  note="15 questions, une par geste ; aucun programme ni démonstration. Notion : « calculs de pourcentages » (les deux groupes)."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["6"]).
PREPARATION = [
 dict(titre='Proportionnalité et pourcentages en 6e',
  m=[('dabfc4a5', 1), ('057a1424', 1, [0]), ('3cfccd63', 1, [0]), ('33d2cad7', 1, [0]), ('52b7b516', 1), ('f9e9637c', 1, [0]), ('892540a1', 1), ('0e4284e3', 1)],
  note="2 cartes + 6 questions : les trois procédures (carte), linéarité additive, retour à l'unité, compléter un tableau de proportionnalité, le sens d'un pourcentage (carte, puis « sur 100 »), 10 % et 50 % d'un nombre ; tous de 6e, avec erreurs prévues pour les saisies."),
]

ECARTES = {
 '24a8e2b1, c1a54695 (5e)': "échelle (1/n) sans erreur prévue, c1a54695 sans correction ; A4 (neuf) les remplace avec erreurs prévues et correction",
 'ae7a332e (5e)': "coefficient fractionnaire, couples écrits en lignes : « de la première ligne à la deuxième » s'y lit de travers ; 8a3191ce garde le cas entier",
 '40a9edf0 (5e)': "« Caractériser graphiquement la proportionnalité » (5-099) : relié au ch. 14 (fonctions)",
 'cartes 6e 1843ccd9, e39bbc4f, 73f8782c, 5465dec6, 278487f5, f68cfe27': "sans le critère des quotients, le graphique, le coefficient ou le total quelconque ; C1, C3, C5, C7, C9 les remplacent (dabfc4a5 et 52b7b516 vont en Préparation)",
 'quatrième proportionnelle, linéarité (6e : 447b5613, 4b080eed, 057a1424, 3cfccd63, e0ccaf84, d1aac3e8, 17eefe40)': "geste de 6e : en Préparation (057a1424, 3cfccd63), pas dans le bloc",
 'échelle 6e (52bf3fb9, 5e4e5e9d, 2a976308, c4c39f2c, 7ca80535)': "longueur réelle et longueur sur la carte (6e) ; le bloc garde l'échelle comme coefficient (A4, 0875dd5f)",
 'CM1, CM2 (833b120a, 90d6612d, 1dd68bdd, 5343077e)': "niveau CM, couvert par la 6e",
 '4e, 3e (ratio, vitesse, variations en pourcentage)': "niveaux suivants",
}

# Modèles publiés repris sans erreur prévue (à compléter dans le lot).
SANS_ERREUR = {'950cfa36': 'v1 à v3 (4 cases)', 'ade95ae4': 'v1 à v3', '8a3191ce': 'v1'}


def total(series):
    q = cartes = 0
    for s in series:
        for it in s['m']:
            q += it[1]
        for (_, n, txt) in s['ecrire']:
            if s['t'] == 'Cours' and txt.startswith('Carte'):
                cartes += n
            else:
                q += n
    return q, cartes


def a_ecrire():
    vus = {}
    for s in S:
        for (i, n, txt) in s['ecrire']:
            if txt:
                vus[i] = (s, txt)
    return vus


CARTES_PUBLIEES = {'dabfc4a5', '52b7b516'}

if __name__ == '__main__':
    q, c = total(S)
    prep_c = sum(1 for p in PREPARATION for it in p['m'] if it[0] in CARTES_PUBLIEES)
    prep_q = sum(it[1] for p in PREPARATION for it in p['m']) - prep_c
    print(f'{len(S)} séries typées + {len(PREPARATION)} de Préparation ; {q} questions + {c} cartes dans le bloc ;'
          f' {len(a_ecrire())} modèles à écrire ; Préparation : {prep_q} questions + {prep_c} cartes')
    for s in S:
        qs, cs = total([s])
        print(f"  {s['p'][:12]:12} · {(s['g'] or '—')[:40]:40} · {s['t']:12} {qs:3} q {cs} c")
    if '--json' in sys.argv:
        sortie = sys.argv[sys.argv.index('--json') + 1]
        series = []
        for s in S:
            qs, cs = total([s])
            series.append(dict(p=s['p'], g=s['g'], r=s['r'], t=s['t'], n=qs + cs,
                               m=[list(it) for it in s['m']],
                               ecrire=[f"{i} ×{n}" + (f" : {txt}" if txt else ' (voir plus haut)') for (i, n, txt) in s['ecrire']],
                               note=s['note']))
        for p in PREPARATION:
            series.append(dict(p='Préparation', g=p['titre'], r=None, t='Préparation',
                               n=sum(it[1] for it in p['m']), m=[list(it) for it in p['m']], ecrire=[], note=p['note']))
        json.dump(dict(series=series, ecartes=ECARTES, sansErreur=SANS_ERREUR), open(sortie, 'w'), ensure_ascii=False, indent=1)
