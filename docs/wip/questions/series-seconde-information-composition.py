# Découpage et composition des séries de « Mesurer une hausse ou une baisse : l'information chiffrée » (2de)
# m = (id8, quantité[, variations retenues, depuis 0]) ; « ecrire » = modèles à écrire ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# « compléter » = modèle publié retenu sans erreur prévue sur une case d'écriture (complété dans le lot).
P1, P2 = 'Proportions', 'Évolutions'
S = [
 # ── Partie 1 ──────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g='Proportions et pourcentages', r='Pourcentages', t='Cours', m=[], ecrire=[
  "Carte « Proportion » : proportion d'une partie dans un tout p = n/N, comprise entre 0 et 1 ; trois écritures (3/4 = 0,75 = 75 %) ; n = p × N (la partie) ; N = n ÷ p (le tout) ; un pourcentage dit une proportion (« 30 % des élèves ») ou une évolution (« + 30 % ») — 2-375, 2-501",
  "Vrai ou faux : « une proportion peut dépasser 100 % » (faux), « 0,4 = 4 % » (faux), « 12 élèves sur 48, c'est 25 % » (vrai), « si 30 % des élèves sont 60 élèves, il y a 200 élèves » (vrai), « 3/8 = 37,5 % » (vrai) (vrai/faux, 5 var.) ×2 — 2-375"],
  note="3 questions, toutes neuves : aucun Cours de proportion en 2de ni au collège."),
 dict(p=P1, g='Proportions et pourcentages', r='Pourcentages', t='Méthodes', m=[('723c3b0b', 1)], ecrire=[
  "Que calcule-t-on ? on connaît la partie et le tout → la proportion n/N ; on connaît la proportion et le tout → la partie p × N ; on connaît la proportion et la partie → le tout n ÷ p ; 40 % des élèves sont internes, 25 % des internes sont en 2de → le produit 0,4 × 0,25 (pièges : N ÷ n, p × n, l'addition 40 % + 25 %) (choix simple, 4 var.) ×3 — 2-490"],
  note="4 questions : les écritures de p % de N (4e, choix multiple) ; le neuf demande le calcul à faire, sans le faire."),
 dict(p=P1, g='Proportions et pourcentages', r='Pourcentages', t='Applications',
  m=[('23751c95', 2, [4, 5, 6, 7]), ('5b3bef9f', 3, [3, 4, 5, 6, 7]), ('7650255d', 2), ('39b4823d', 3)], ecrire=[],
  note="10 questions : changer d'écriture (décimale, fraction, pourcentage, 2-501) ; effectifs, proportions et pourcentages (2-375) ; comparer des proportions écrites autrement ; le tout connaissant une partie (2-490). 23751c95 sans v0 à v3, 5b3bef9f sans v0 à v2 : pas d'erreur prévue, et redits par les variations gardées."),
 dict(p=P1, g='Pourcentage de pourcentage', r='calculs de pourcentages', t='Cours', m=[('11f91d46', 1, [5])], ecrire=[
  "Vrai ou faux : « 50 % de 40 %, c'est 20 % » (vrai), « 50 % de 40 %, c'est 90 % » (faux), « 10 % de 10 %, c'est 1 % » (vrai), « 20 % des filles sont internes : 20 % des élèves sont des filles internes » (faux), « la proportion d'une partie d'une partie est le produit des proportions » (vrai) (vrai/faux, 5 var.) ×2 — 2-364"],
  note="3 questions : deux vrai/faux neufs et « quelles expressions calculent la part de l'exposé ? » (choix multiple de 11f91d46)."),
 dict(p=P1, g='Pourcentage de pourcentage', r='calculs de pourcentages', t='Applications',
  m=[('11f91d46', 2, [2, 3, 4]), ('afbfa8c6', 2)], ecrire=[],
  note="4 questions : proportion de proportion en fractions (et la réciproque), effectifs (2-364, 2-376). afbfa8c6 à compléter (v0, v1) ; 11f91d46 sans v0, v1 (pas d'erreur prévue, redits par v2, v3)."),
 dict(p=P1, g=None, r='Pourcentages', t='Bilan',
  m=[('23751c95', 1, [4, 5, 6, 7]), ('5b3bef9f', 2, [3, 4, 5, 6, 7]), ('7650255d', 1), ('39b4823d', 2), ('723c3b0b', 1), ('11f91d46', 1, [2, 3, 4]), ('afbfa8c6', 1)], ecrire=[],
  note="9 de l'existant + 3 neufs évaluables (vrai/faux des proportions, Méthode, vrai/faux du pourcentage de pourcentage) → 12. Rangé sous « Pourcentages », nœud commun aux deux groupes."),
 # ── Partie 2 ──────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g='Comparer par une différence ou un rapport', r='comparaison et encadrement', t='Cours', m=[], ecrire=[
  "Carte « Comparer deux nombres » : a − b > 0 ⇔ a > b ; pour a, b > 0 : a/b > 1 ⇔ a > b ; la différence dit « combien de plus » (variation additive), le rapport « combien de fois plus » (variation multiplicative) ; a/b = 1,2 : a est 20 % plus grand que b — 2-264, 2-425",
  "Vrai ou faux : « a − b = 3, donc a est 3 fois plus grand que b » (faux), « a/b = 0,8 avec a, b > 0, donc a < b » (vrai), « a/b > 1, donc a > b, quels que soient a et b » (faux), « a/b = 1,5 : a est 50 % plus grand que b » (vrai), « a − b < 0, donc a < b » (vrai) (vrai/faux, 5 var.) ×2 — 2-277, 2-428"],
  note="3 questions, toutes neuves."),
 dict(p=P2, g='Comparer par une différence ou un rapport', r='comparaison et encadrement', t='Méthodes', m=[], ecrire=[
  "Différence ou rapport ? « combien d'euros de plus ? » → la différence ; « combien de fois plus d'habitants ? » → le rapport ; comparer 7/9 et 5/6 → la différence ; comparer 3 × 10⁸ et 4 × 10⁹ → le rapport ; comparer x² + 9 et 6x → la différence (c'est (x − 3)²) (pièges : le rapport pour « de plus », la différence pour « fois plus », le rapport de deux nombres de signe inconnu) (choix simple, 5 var.) ×3 — 2-276, 2-427"],
  note="~3 questions, sans calcul : choisir la comparaison selon la question posée."),
 dict(p=P2, g='Comparer par une différence ou un rapport', r='comparaison et encadrement', t='Applications',
  m=[('9660771f', 3), ('d8b9e814', 2, [2, 3]), ('3326ea25', 1, [4])], ecrire=[],
  note="6 questions : comparer par la différence (fractions, identité (x − k)², racines) et par le rapport (entiers, puissances de 0,x), différence de deux fractions. d8b9e814 sans v0, v1 (pas d'erreur prévue)."),
 dict(p=P2, g='Comparer par une différence ou un rapport', r='comparaison et encadrement', t='Problèmes',
  m=[('5ffcde13', 2), ('313ae1a2', 2), ('52516a54', 2), ('1d25a492', 2)], ecrire=[],
  note="8 questions : comparer deux tarifs, deux distances (différence), deux hauteurs, deux villes (rapport) ; interpréter une différence, un rapport en pourcentage (2-277, 2-428). Les quatre à compléter."),
 dict(p=P2, g='Variation absolue, coefficient multiplicateur, taux', r='variations en pourcentage', t='Cours', m=[], ecrire=[
  "Carte « Évolution d'une grandeur » : de V₁ à V₂ : variation absolue V₂ − V₁, coefficient multiplicateur V₂/V₁, taux d'évolution (V₂ − V₁)/V₁ ; coefficient = 1 + taux ; augmenter de 5 % = multiplier par 1,05, diminuer de 5 % = multiplier par 0,95 ; hausse ⇔ coefficient > 1 — 2-365, 2-366, 2-367",
  "Vrai ou faux : « une hausse de 150 % multiplie par 2,5 » (vrai), « une baisse de 120 % est possible » (faux), « multiplier par 0,3, c'est baisser de 30 % » (faux), « un taux de −20 % donne le coefficient 0,8 » (vrai), « doubler, c'est augmenter de 200 % » (faux) (vrai/faux, 5 var.) ×2 — 2-366",
  "Proportion ou évolution ? « 30 % des élèves sont internes » → proportion ; « les prix ont augmenté de 3 % » → évolution ; « la part des filles est de 52 % » → proportion ; « le nombre d'abonnés a baissé de 12 % » → évolution (choix simple, 4 var.) ×1 — 2-367 (le BO : « distinguer si un pourcentage exprime une proportion ou une évolution »)"],
  note="4 questions, toutes neuves."),
 dict(p=P2, g='Variation absolue, coefficient multiplicateur, taux', r='variations en pourcentage', t='Méthodes', m=[('8dbdf966', 2)], ecrire=[
  "Quel calcul ? on connaît V₁ et le taux t → V₂ = V₁ × (1 + t) ; on connaît V₂ et t → V₁ = V₂ ÷ (1 + t) ; on connaît V₁ et V₂ → t = (V₂ − V₁)/V₁ ; le prix a doublé → t = 100 % (pièges : V₁ = V₂ × (1 − t), diviser par V₂, t = V₂ − V₁) (choix simple, 4 var.) ×3 — 2-377"],
  note="5 questions : quelles écritures donnent le nouveau prix, le prix d'avant (choix multiple) ; le neuf demande le calcul, sans le faire."),
 dict(p=P2, g='Variation absolue, coefficient multiplicateur, taux', r='variations en pourcentage', t='Applications',
  m=[('e12e58cb', 1), ('d98aa53a', 1), ('2562438e', 1), ('e05bb79b', 1), ('de146ac1', 1, [0]), ('60fbf773', 2, [0, 1, 2, 3]), ('c4372fd8', 2), ('1c443c35', 2)], ecrire=[],
  note="11 questions : coefficient d'une hausse, d'une baisse et l'inverse (quatre modèles d'une variation) ; variation absolue ; taux entre deux valeurs ; appliquer une évolution ; retrouver la valeur initiale. Une de plus qu'une dizaine : les quatre passages taux ↔ coefficient sont l'automatisme 2-366. À compléter : e12e58cb, d98aa53a, 2562438e, e05bb79b, de146ac1 (v0), c4372fd8 (v0, v1), 1c443c35 (v0, v1)."),
 dict(p=P2, g='Variation absolue, coefficient multiplicateur, taux', r='variations en pourcentage', t='Problèmes',
  m=[('45c55dcc', 2), ('de146ac1', 1, [1]), ('60fbf773', 1, [4, 5])], ecrire=[],
  note="4 questions : lire des taux sur un graphique ; la plus forte hausse, en euros ou en pourcentage ; « a doublé », « multiplié par x » → taux."),
 dict(p=P2, g='Évolutions successives et réciproque', r='évolutions successives et réciproque', t='Cours', m=[('2b2fe947', 1, [0])], ecrire=[
  "Carte « Évolutions successives et réciproque » : deux évolutions de coefficients c₁ puis c₂ → coefficient global c₁ × c₂ ; évolution réciproque → coefficient 1/c ; + t % puis − t % ne ramène pas au départ ; −20 % se compense par +25 % (1/0,8 = 1,25) — 2-368, 2-478",
  "Vrai ou faux : « +10 % puis +20 %, c'est +30 % » (faux), « +50 % puis −50 % ramène au départ » (faux), « −20 % puis +25 % ramène au départ » (vrai), « le coefficient global est le produit des coefficients » (vrai), « la réciproque d'une hausse de 10 % est une baisse de 10 % » (faux) (vrai/faux, 5 var.) ×2 — 2-378"],
  note="4 questions : la carte, deux vrai/faux, « + t % puis − t % : plus haut, égal ou plus bas ? » (choix de 2b2fe947)."),
 dict(p=P2, g='Évolutions successives et réciproque', r='évolutions successives et réciproque', t='Méthodes',
  m=[('eb0a9cb2', 2), ('2b2fe947', 1, [1, 2])], ecrire=[
  "Quelle démarche ? taux global de deux évolutions → multiplier les coefficients ; taux qui ramène au départ → l'inverse du coefficient ; n hausses de t % → (1 + t)ⁿ ; second taux connaissant le global et le premier → diviser les coefficients (pièges : ajouter les taux, l'opposé du taux, n × t) (choix simple, 4 var.) ×2 — 2-379"],
  note="5 questions : écritures du prix final (choix multiple), comparer au départ sans calcul ; le neuf demande la démarche."),
 dict(p=P2, g='Évolutions successives et réciproque', r='évolutions successives et réciproque', t='Applications',
  m=[('2dec310f', 2), ('36abc642', 3), ('7a763528', 2), ('bbd511cb', 2), ('8b59ca4b', 2)], ecrire=[],
  note="11 questions : coefficient global, taux global (hausse-baisse, deux hausses, deux baisses, second taux), coefficient et taux réciproques, évolution répétée (aussi en contexte : salaire, capital, espèce protégée). À compléter : 2dec310f, 36abc642 (v0 à v2), 7a763528 (v0, v1), bbd511cb, 8b59ca4b (v0, v1)."),
 dict(p=P2, g="Répéter une évolution avec une boucle", r='boucle bornée', t='Algorithmes',
  m=[('2ffa6d80', 2), ('333c2268', 2)], ecrire=[],
  note="4 questions : les deux points de boucle bornée du chapitre (2-222, 2-226) : exécuter une boucle for (somme, x = q × x : une évolution répétée), puis l'écrire (somme, capital au bout de n années, puissance). Lire puis écrire : une progression. 2ffa6d80 à compléter."),
 dict(p=P2, g=None, r='Évolutions', t='Bilan',
  m=[('9660771f', 1), ('d8b9e814', 1, [2, 3]), ('5ffcde13', 1), ('52516a54', 1), ('1d25a492', 1),
     ('8dbdf966', 1), ('e12e58cb', 1), ('2562438e', 1), ('60fbf773', 1, [0, 1, 2, 3]), ('c4372fd8', 1), ('1c443c35', 1), ('45c55dcc', 1),
     ('2b2fe947', 1, [1, 2]), ('eb0a9cb2', 1), ('2dec310f', 1), ('36abc642', 1), ('7a763528', 1), ('bbd511cb', 1), ('8b59ca4b', 1)], ecrire=[],
  note="19 de l'existant + 7 neufs évaluables (trois vrai/faux, « proportion ou évolution ? », trois Méthodes) → 26. Aucun programme (ni 2ffa6d80, ni 333c2268). Rangé sous « Évolutions » : le groupe « Comparer » est rangé sous Algèbre, sans nœud commun avec les deux autres (question 2)."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["4", "3"]) : modèles publiés du collège.
PREPARATION = [
 dict(titre='Pourcentages et coefficient multiplicateur (4e, 3e)', m=[('5c9f9111', 1), ('ccb51039', 2, [3, 4, 5, 6, 7]), ('76f5f143', 2, [3, 4, 5, 6])],
  note="5 questions : comparer des pourcentages de quantités sans calculatrice ; augmenter, diminuer de t % ↔ multiplier par 1 ± t ; nouvelle valeur, taux entre deux valeurs. Variations gardées : celles qui ont leurs erreurs prévues."),
]

QUESTIONS = [
 "Emprunter un modèle de 4e (723c3b0b, « Reconnaître les calculs qui donnent p % de N », en Méthodes), niveauxAcceptes: [\"4\"] ? Recommandation : oui.",
 "Bilan de la partie Évolutions sous « Évolutions » : le groupe « Comparer par une différence ou un rapport » est rangé sous Algèbre › Inégalités, sans nœud commun avec les évolutions. Recommandation : oui, « Évolutions » (deux groupes sur trois, et le titre du chapitre).",
 "Groupe « Proportions et pourcentages » rangé sous la notion « Pourcentages » (ses points sont rangés sous « effectifs et fréquences », « calculs de pourcentages » et « Décimaux : numération », sans nœud commun) ? Recommandation : oui.",
 "Série Python « Répéter une évolution avec une boucle » dans la partie Évolutions (aucun bilan ne la reprend) ? Recommandation : oui.",
 "Préparation : une série du collège, niveauxPreparation: [\"4\", \"3\"] ? Recommandation : oui.",
]
