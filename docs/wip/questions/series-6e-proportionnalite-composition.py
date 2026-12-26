# Découpage et composition des séries de « Passer d'une quantité à l'autre : la proportionnalité » (6e)
# m = (id8, quantité[, variations retenues, numérotées depuis 0]) ; « ecrire » = modèles à écrire ;
# « neufs » = modèles neufs repris une fois dans un bilan ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = bilan).
# Arbre : « Proportionnalité » (57453fce) › « Situations de proportionnalité » (4c009853) › « caractérisation »
# (026bc8f6) ; « Proportionnalité › Échelle d'une carte » (059b0190) ; « Nombres et calculs › Entiers :
# multiplication › triple et tiers » (0b3a8645, automatisme 6-211).
import json
import sys

P1 = 'Reconnaître une situation de proportionnalité'
P2 = 'Calculer avec la proportionnalité'
P3 = 'Les échelles'
DEF, OUI_NON = 'Définition de la proportionnalité', 'Proportionnel ou pas ?'
TIERS, TABLEAU, PROC = 'Double, moitié, tiers, quart', 'Tableau de proportionnalité', 'Choisir une procédure'
ECH = "Échelle d'une carte"

S = [
 # ── Partie 1 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g=DEF, r='caractérisation', t='Cours', m=[('c26597b4', 2), ('d960edfb', 1, [0]), ('376e7768', 1, [0])], ecrire=[
  "C1. Carte : deux grandeurs proportionnelles (quand l'une est multipliée ou divisée par un nombre, l'autre aussi ; on passe de l'une à l'autre en multipliant toujours par le même nombre) ; exemple des cahiers — 6-189",
  "C2. Carte : « prix au kilo », « par minute », « par personne » = la valeur pour 1 ; c'est le nombre par lequel on multiplie (3 € le kilo : 2 kg coûtent 2 × 3 €) — 6-189",
  "C3. Vrai ou faux, 3 var. : « 4 € le kilo : 1 kg coûte 4 € » (vrai, prix tiré) ; « si le prix est proportionnel à la masse, 2 kg de plus coûtent 2 € de plus » (faux) ; « quand la masse est multipliée par 3, le prix est multiplié par 3 » (vrai) ×2 — 6-189"],
  note="2 cartes + 6 questions. c26597b4 (effet d'une multiplication, d'une division), d960edfb v1 (« 3 € le kilo signifie… ») et 376e7768 v1 (quelles sont les deux grandeurs ?) sont des « À savoir » à choix : en Cours."),
 dict(p=P1, g=DEF, r='caractérisation', t='Applications', m=[('d960edfb', 2, [1, 2]), ('376e7768', 1, [1])], ecrire=[],
  note="3 questions : battements du cœur par minute, prix au kilo (d960edfb v2, v3), relier grandeur et unité (376e7768 v2). Courte : le reste du sens se travaille dans les autres groupes."),
 dict(p=P1, g=OUI_NON, r='caractérisation', t='Cours', m=[], ecrire=[
  "C4. Carte : reconnaître une situation de proportionnalité (multiplier l'une multiplie l'autre par le même nombre) et ce qui ne l'est pas : âge et taille, prix avec une prise en charge ou un abonnement, prix d'un lot en promotion ; un seul contre-exemple suffit — 6-190",
  "C5. Vrai ou faux, 3 var. : « quand l'une augmente, l'autre augmente : elles sont proportionnelles » (faux) ; « taxi : 3 € de prise en charge puis 2 € par km ; le prix est proportionnel à la distance » (faux) ; « dans un tableau de proportionnalité, on passe d'une ligne à l'autre en multipliant toujours par le même nombre » (vrai) ×2 — 6-190"],
  note="1 carte + 2 questions : le piège « les deux augmentent donc c'est proportionnel »."),
 dict(p=P1, g=OUI_NON, r='caractérisation', t='Méthodes', m=[], ecrire=[
  "M1. « Pour savoir si ce tableau est un tableau de proportionnalité, que faire ? » choix simple : chercher par quel nombre on multiplie chaque nombre de la 1re ligne pour obtenir celui du dessous et vérifier que c'est toujours le même (pièges : vérifier que les nombres augmentent ; vérifier que les écarts sont égaux ; ne regarder qu'une colonne) ×1 — 6-190",
  "M2. « Pour montrer qu'une situation n'est pas une situation de proportionnalité, que suffit-il ? » choix simple : trouver un seul cas où l'une est multipliée par un nombre et l'autre non (pièges : montrer que ça marche pour deux cas ; essayer tous les cas ; montrer que les deux grandeurs n'augmentent pas) ×1 — 6-190"],
  note="2 questions : la démarche avant de l'appliquer (496ac62e, 3838457d v3)."),
 dict(p=P1, g=OUI_NON, r='caractérisation', t='Applications', m=[('5600e665', 2), ('06df72fd', 2, [0, 1]), ('496ac62e', 2), ('3838457d', 1, [2])], ecrire=[],
  note="7 questions : peut-on le calculer ? (5600e665, situations de la vie courante, proportionnelles ou non), cocher les situations proportionnelles (06df72fd v1, v2), un tableau l'est-il ? (496ac62e, oui et non), lequel des trois tableaux l'est (3838457d v3)."),
 dict(p=P1, g=None, r='caractérisation', t='Bilan', m=[('c26597b4', 1), ('d960edfb', 2, [0, 1]), ('376e7768', 1, [0]), ('5600e665', 1), ('06df72fd', 1, [2]), ('496ac62e', 1), ('3838457d', 1, [2])], ecrire=[],
  neufs=['C3', 'C5', 'M1', 'M2'],
  note="8 de l'existant + les 4 neufs évaluables de la partie (C3, C5, M1, M2) → 12."),
 # ── Partie 2 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g=TIERS, r='triple et tiers', t='Cours', m=[('7981dab0', 1, [0])], ecrire=[
  "C6. Carte : double, triple, quadruple (× 2, × 3, × 4) ; moitié, tiers, quart (÷ 2, ÷ 3, ÷ 4) ; « 12 est le tiers de 36 », « 36 est le triple de 12 » ; « 4 fois plus » = × 4, « 4 fois moins » = ÷ 4 — 6-211"],
  note="1 carte + 1 question (7981dab0 v1, « quel mot manque ? », un « À savoir » à choix). L'automatisme du BO qui sert la linéarité."),
 dict(p=P2, g=TIERS, r='triple et tiers', t='Applications', m=[('7981dab0', 3, [1, 2, 3])], ecrire=[],
  note="3 questions : compléter « … est le tiers de ? » (v2), le tiers ou le quart d'un entier (v3), d'un décimal (v4)."),
 dict(p=P2, g=TABLEAU, r='Situations de proportionnalité', t='Cours', m=[], ecrire=[
  "C7. Carte : le tableau de proportionnalité (une ligne par grandeur, avec son nom et son unité ; on passe d'une ligne à l'autre en multipliant par le même nombre, flèche « × 3 » ; on cherche un nombre manquant par « 2 fois plus », « 3 fois moins » ou la valeur pour 1 ; écriture « prix(3 kg) = 6 € ») — 6-192",
  "C8. Vrai ou faux, 3 var. : « dans un tableau de proportionnalité, on écrit le nom et l'unité de chaque grandeur » (vrai) ; « si on double un nombre de la 1re ligne, on double celui du dessous » (vrai) ; « si on ajoute 2 à un nombre de la 1re ligne, on ajoute 2 à celui du dessous » (faux) ×2 — 6-192"],
  note="1 carte + 2 questions. Le BO écarte le « produit en croix » : la carte ne le donne pas."),
 dict(p=P2, g=TABLEAU, r='Situations de proportionnalité', t='Applications', m=[('3838457d', 2, [0, 1]), ('4b080eed', 2, [0, 2]), ('33d2cad7', 2)], ecrire=[],
  note="6 questions : mettre l'énoncé en tableau (3838457d v1), trouver le nombre qui multiplie (v2), nombre manquant (4b080eed v1, v3), tableau à compléter par sommes, doubles, × 10 (33d2cad7, 2 des 3)."),
 dict(p=P2, g=PROC, r='Situations de proportionnalité', t='Cours', m=[], ecrire=[
  "C9. Carte : trois procédures (linéarité × : 3 fois plus de cahiers, 3 fois plus cher ; linéarité + : le prix de 5 = le prix de 2 + le prix de 3 ; retour à l'unité : le prix d'un cahier d'abord) ; choisir d'après les nombres ; garder les unités dans les calculs — 6-191",
  "C10. Vrai ou faux, 3 var. : « connaissant le prix de 2 et de 3 cahiers, on trouve celui de 5 en ajoutant les deux prix » (vrai) ; « 3 cahiers coûtent 6 €, donc 5 cahiers coûtent 8 € » (faux, nombres tirés) ; « le retour à l'unité, c'est calculer d'abord la valeur pour 1 » (vrai) ×2 — 6-191"],
  note="1 carte + 2 questions : le piège additif (« 2 de plus, donc 2 € de plus »)."),
 dict(p=P2, g=PROC, r='Situations de proportionnalité', t='Méthodes', m=[], ecrire=[
  "M3. « 4 cahiers coûtent 6 €. Pour trouver le prix de N cahiers, quelle procédure est la plus simple ? » choix simple, 3 var. : N = 12 → multiplier par 3 ; prix de 3 et de 4 donnés, N = 7 → additionner ; N = 3 (5 cahiers à 7,50 €) → passer par le prix d'un cahier (pièges : les deux autres procédures ; ajouter la différence des nombres de cahiers au prix), nombres tirés ×3 — 6-191",
  "M4. « Retour à l'unité » : 3 étapes à ranger (calculer la valeur pour 1 en divisant ; la multiplier par la quantité voulue ; écrire la réponse avec son unité), contexte tiré ×1 — 6-191"],
  note="4 questions : choisir la procédure d'après les nombres, sans calculer (le BO : « la procédure la mieux adaptée aux nombres »)."),
 dict(p=P2, g=PROC, r='Situations de proportionnalité', t='Applications', m=[('3cfccd63', 3, [0, 1, 3]), ('057a1424', 3, [0, 2, 3]), ('e0ccaf84', 3, [1, 5, 6])], ecrire=[],
  note="9 questions, trois par procédure : retour à l'unité (prix, recette, tableau par le prix d'un cahier), linéarité additive (somme, « une fois et demie », combien de cahiers), linéarité multiplicative (combien en acheter, en combien de temps, prix décimal). Plus longue qu'une dizaine : chaque procédure a ses trois cas."),
 dict(p=P2, g=None, r='Situations de proportionnalité', t='Bilan', m=[('7981dab0', 1, [2]), ('3838457d', 1, [1]), ('4b080eed', 1, [0, 2]), ('33d2cad7', 1), ('3cfccd63', 1, [1]), ('057a1424', 1, [0]), ('e0ccaf84', 1, [6])], ecrire=[],
  neufs=['C8', 'C10', 'M3', 'M4'],
  note="7 de l'existant + les 4 neufs évaluables de la partie (C8, C10, M3, M4) → 11. Notion à trancher : le groupe « Double, moitié, tiers, quart » est rangé sous « Nombres et calculs », sans nœud commun avec « Situations de proportionnalité » ; recommandation : le bilan sous « Situations de proportionnalité »."),
 # ── Partie 3 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P3, g=ECH, r=ECH, t='Cours', m=[], ecrire=[
  "C11. Carte : l'échelle d'un plan ou d'une carte (« 1 cm représente 500 m » : longueurs sur la carte et réelles proportionnelles ; réelle = longueur sur la carte × ce que représente 1 cm ; sur la carte = réelle ÷ ce que représente 1 cm ; même unité avant de diviser ; échelle graphique) ; figure — 6-193",
  "C12. Vrai ou faux, 3 var. : « 1 cm représente 2 km : 3 cm représentent 6 km » (vrai, nombres tirés) ; « 1 cm représente 5 km : 10 km sont représentés par 50 cm » (faux) ; « sur une même carte, une route deux fois plus longue est tracée deux fois plus longue » (vrai) ×2 — 6-193"],
  note="1 carte + 2 questions."),
 dict(p=P3, g=ECH, r=ECH, t='Méthodes', m=[], ecrire=[
  "M5. « 1 cm représente N km. Pour trouver la longueur réelle (ou sur la carte), que faire ? » choix simple, 2 var. : multiplier / diviser par N (pièges : l'inverse ; ajouter N ; mesurer sur la carte), nombres tirés ×2 — 6-193",
  "M6. « 1 cm représente 2 km. Pour savoir quelle longueur représente 500 m, que faire d'abord ? » choix simple : écrire 500 m en km (pièges : diviser 500 par 2 ; multiplier 500 par 2 ; c'est impossible), nombres tirés ×1 — 6-193"],
  note="3 questions : multiplier ou diviser, et les unités, avant de calculer."),
 dict(p=P3, g=ECH, r=ECH, t='Applications', m=[('52bf3fb9', 3, [0, 4, 6]), ('5e4e5e9d', 3, [0, 4, 6])], ecrire=[],
  note="6 questions : longueur réelle (en dm, en km, d'après une échelle graphique) et longueur sur la carte (deux unités, échelle graphique)."),
 dict(p=P3, g=None, r=ECH, t='Bilan', m=[('52bf3fb9', 2, [0, 6]), ('5e4e5e9d', 2, [4, 6])], ecrire=[],
  neufs=['C12', 'M5', 'M6'],
  note="4 de l'existant + les 3 neufs évaluables de la partie (C12, M5, M6) → 7. Une partie d'un seul groupe : un bilan court."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["CM1", "CM2"]).
PREPARATION = [
 dict(titre='La proportionnalité au CM1 et au CM2', m=[('833b120a', 1, [0]), ('90d6612d', 1, [1]), ('5343077e', 2, [0, 2]), ('1dd68bdd', 1, [1])],
  note="5 questions : proportionnel ou pas, dans une phrase (833b120a v1) et avec des prix (90d6612d v2) ; linéarité au CM2 (5343077e v1, v3 : croissants, farine et œufs) ; prix de croissants (1dd68bdd v2)."),
]

# Modèles publiés retenus sans erreur prévue sur une case (question:specs, variations depuis 0) : à compléter.
ERREURS_A_ECRIRE = {
 '3838457d v0, v1': "tableau rempli d'après l'énoncé (3 cases), coefficient (1 case)",
 '4b080eed v0, v2': "nombre manquant dans un tableau, 2e ligne et 1re ligne",
 '7981dab0 v1': "compléter « … est le tiers de ? »",
 'd960edfb v1, v2': "battements en n minutes, prix au kilo",
 'e0ccaf84 v1, v5': "combien en acheter, en combien de temps",
 '52bf3fb9 v0, v4': "longueur réelle en dm, en km",
 '5e4e5e9d v0, v4': "longueur sur la carte",
 '5343077e v0, v2': "linéarité au CM2 (Préparation)",
 '1dd68bdd v1': "prix de croissants au CM1 (Préparation)",
}

ECARTES = {
 '447b5613': "nombre manquant, tableau vertical : doublon de 4b080eed",
 'd01e97d6': "tableau de proportionnalité ou non, vertical : doublon de 496ac62e",
 '4343af4c': "périmètre du disque proportionnel au diamètre : ch. 10 (point 6-145)",
 'd79ea0bc': "schéma en barres « n fois plus » : ch. 11",
 '35754c24, 5c8a6da6': "pourcentages : ch. 8",
 '570a6e6b, 40a9edf0, 6191801f, 9567cb1d, 5ae1954a': "quotients et graphiques (5e) : hors programme de 6e",
 '7b0b17fd, 3437286f, edc5d7d4': "double, moitié (CM2) : couverts par 7981dab0 ; 3437286f déjà dans la Préparation du ch. 4",
}

if __name__ == '__main__':
  json.dump(dict(series=S, preparation=PREPARATION, ecartes=ECARTES, sans_erreur=ERREURS_A_ECRIRE),
            sys.stdout, ensure_ascii=False, indent=1)
