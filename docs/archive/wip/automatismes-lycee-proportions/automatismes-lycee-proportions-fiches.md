# Automatismes du lycée, proportions et pourcentages : les fiches (phase 0)

> Copie des fiches de la page à cocher (lien dans le [journal](automatismes-lycee-proportions-progress.md) § 4).
> Relevé : [automatismes-lycee-proportions-releve.md](automatismes-lycee-proportions-releve.md). Structure tranchée
> (§ 3) : renvoi 2-375 sur les sept listes, aucun point ⚙, lot élargi aux idées de collège.

Chaque variation : ses `testSpecs`, trois erreurs prévues par case (écriture ordinaire) et un coup de pouce.

## Modèles neufs

### N1 — Comparer des proportions écrites sous des formes différentes

- Proposé : Nouveau modèle de Seconde, 3 variations.
- Modèle : Nouveau : « Comparer des proportions écrites sous des formes différentes », niveau 2 · point : 2-375 Exploiter la relation entre effectifs, proportions et pourcentages (nœud « Statistiques > effectifs et fréquences »).
- Chez eux : R01-4 : élection, « le quart des électeurs a voté Léa, 20 % Hugo, un tiers Inès, le reste Karim : qui a le moins (le plus) de voix ? ». Leur correction met tout sur 60.
- Chez nous : Aucun modèle ne compare plusieurs proportions sous des formes mêlées. 5b3bef9f calcule une seule proportion, 23751c95 convertit une écriture sans comparer. Les tirages garantissent un plus grand et un plus petit uniques. Erreurs prévues : « un quart plus grand qu'un tiers » (dénominateurs comparés) ; le reste oublié ; effectifs comparés à la place des proportions.
- Variations :
  1. Élection à quatre candidats : deux parts en mots (un dixième à trois cinquièmes), un pourcentage (10 à 30 %), le reste. Qui a le plus de voix ?
  2. Même chose : qui a le moins de voix ?
  3. Deux classes : « 12 filles sur 30 » face à « 45 % de filles » ou « les 3/8 » : laquelle a la plus grande proportion de filles ? (valeurs différentes)
- Réponse : Case choix (prénoms, classes).

### N2 — Reconnaître les calculs qui donnent p % de N

- Proposé : Nouveau modèle de 4e, 2 variations.
- Modèle : Nouveau : « Reconnaître les calculs de p % de N », niveau 4 · point : 4-056 Calculer avec des pourcentages.
- Chez eux : R01-3 : « l'opération qui permet de calculer 25 % de 480 est… », un QCM à une seule bonne réponse parmi 25 × 480 / 100, 0,25 × 480, 480 / 4 et des écritures fausses.
- Chez nous : Tous nos modèles demandent la valeur, aucun ne fait reconnaître l'écriture. Chez nous : case choix à plusieurs bonnes réponses, il faut cocher toutes les écritures justes (mieux que leur QCM). Point 4-056 et pas 2-375 : 2-375 est rangé sous « Statistiques », et un tag doit être sur le nœud du modèle (« Pourcentages > calculs de pourcentages ») ou sur sa notion. 4-056 est déjà dans les sept listes. Erreurs prévues (les écritures fausses) : N / p ; N × 100 / p ; p × N × 0,1.
- Variations :
  1. p multiple de 5 (5 à 95), N multiple de 20 (120 à 600) : cocher les écritures justes parmi cinq (p × N / 100, p/100 × N, 0,p × N ; deux fausses)
  2. Taux simples (10, 20, 25, 50, 75 %) : les écritures justes comprennent aussi N / 10, N / 5, N / 4, N / 2, 3N / 4 ; fausses N / 25, N × 0,4…
- Réponse : Case choix, plusieurs bonnes réponses.

### N3 — Le plus grand (ou le plus petit) de quatre « p % de N »

- Proposé : Nouveau modèle de 4e, 2 variations.
- Modèle : Nouveau : « Comparer des pourcentages de quantités », niveau 4 · point : 4-056 Calculer avec des pourcentages.
- Chez eux : R01-5 : « lequel est le plus grand ? » parmi 25 % de 72, 10 % de 193, 5 % de 350, 20 % de 95 (résultats tous entre 18 et 20).
- Chez nous : Rien chez nous ne compare des résultats proches. Le calcul mental passe par les raccourcis (÷ 4, ÷ 10, moitié de 10 %). Mêmes raisons qu'en N2 pour le point 4-056 (bornes : a % de c pour a = 50, 25, 10, 1 et 20 % de 120). Les quatre valeurs sont tirées distinctes, avec un écart d'au moins 0,5. Erreurs prévues : le plus grand taux choisi ; la plus grande quantité choisie ; 5 % calculé comme 50 %.
- Variations :
  1. Quatre « p % de N » (p parmi 5, 10, 20, 25, 50), résultats proches : le plus grand
  2. Même chose : le plus petit
- Réponse : Case choix.

## Variations de modèles publiés

### P1 — Le tout par la part complémentaire, par une réduction, par une autre part

- Proposé : 3 variations de 39b4823d.
- Modèle : 39b4823d Calculer le tout connaissant une partie (2 var.) · point : 2-490 (inchangé).
- Chez eux : R02-7 : 90 % d'un iceberg est sous l'eau et la partie visible mesure 35 m : hauteur totale ? (paires 10/90, 20/80, 25/75, 30/70, 40/60). R02-4 : une réduction de 25 % fait 12 € : prix avant ? R01-7 : 12 professeurs = 20 % ; 30 % viennent à vélo : combien ?
- Chez nous : 39b4823d donne toujours la proportion de la partie connue (v0 a/b, décimal ou % ; v1 gâteau). Ici, le taux donné n'est pas celui de la valeur connue. Erreurs prévues : 35 × 100 / 90 (taux donné appliqué à la valeur) ; 12 × 25 / 100 (la réduction prise pour le prix) ; 30 % de 12.
- Variations :
  1. Part complémentaire : « p % est sous l'eau (ou recyclé, ou dépensé…) ; l'autre partie vaut v » : le tout (p parmi 60, 70, 75, 80, 90)
  2. Une réduction (ou une hausse) de p % (10, 20, 25, 50) représente r € : le prix avant
  3. « v = p1 % du total ; combien font p2 % ? » (p2/p1 entier ou demi-entier)
- Réponse : Case nombre, unité après la case.

### P2 — Trouver le taux, appliquer une proportion décimale ou fractionnaire, le reste en fraction

- Proposé : 3 variations de 5b3bef9f.
- Modèle : 5b3bef9f Effectifs, proportions et pourcentages (5 var.) · point : 2-375 (inchangé).
- Chez eux : R01-2 : « p % de 150 vaut 15 : p ? ». R01-6 : la proportion de billes vertes est 0,3 sur 40 billes : combien ? R01-9 : 400 salariés, 80 cadres, les 2/5 sont techniciens : proportion d'employés, en fraction.
- Chez nous : 5b3bef9f (2-375) a le % d'un effectif, l'effectif d'un %, la proportion décimale, le % arrondi et trois catégories avec une réponse en % (v4, même idée que R01-8). Il manque l'inconnue p sans contexte, la proportion appliquée sous forme décimale ou fractionnaire, et la réponse en fraction. Erreurs prévues : 15 / 150 = 0,1 donné pour p ; le complément (28 billes au lieu de 12) ; fraction du reste non simplifiée (refusée pour la forme) ou 1 − 2/5 sans retirer les cadres.
- Variations :
  1. « p % de A vaut B : p = ? » (A de 50 à 400, p multiple de 5)
  2. Proportion décimale (0,1 à 0,9) ou fractionnaire (a/b, b parmi 4, 5, 8, 10) d'un effectif de 20 à 400 : combien ?
  3. Trois catégories, une en effectif, une en fraction : proportion de la troisième en fraction irréductible
- Réponse : Case nombre ; fraction irréductible exigée pour la troisième.

### P3 — Proportion de proportion : en mots, et quelle expression la calcule

- Proposé : 2 variations de 11f91d46.
- Modèle : 11f91d46 Pourcentage d'un pourcentage (4 var.) · point : 2-364 (inchangé).
- Chez eux : R03-2 : « un quart des élèves sont internes ; parmi eux, la moitié sont des filles : quelle proportion des élèves ? » (fraction, décimal ou % acceptés). R03-1 : 25 % de la journée aux devoirs, 80 % de ce temps à l'exposé ; en QCM, l'expression qui calcule la part de la journée.
- Chez nous : 11f91d46 (2-364) écrit les proportions en % ou en fractions, jamais en mots, et ne fait jamais reconnaître l'expression. Chez nous, réponse sous la forme de son choix (fraction, décimal, %), jugée par la valeur. Erreurs prévues : 1/4 + 1/2 ; la proportion de départ (1/4) ; 80 % − 25 % ; « on ne peut pas savoir sans la durée ».
- Variations :
  1. Deux proportions en mots (un tiers, un quart, la moitié, trois cinquièmes, un dixième) : proportion du tout
  2. Quelle(s) expression(s) calcule(nt) la part du tout ? (0,25 × 80 %, 25 % × 0,8 justes ; 80 % − 25 %, 25 % + 80 %, « on ne peut pas savoir » fausses)
- Réponse : Case nombre (fraction, décimal ou %) ; case choix à plusieurs bonnes réponses.

### P4 — Tableau de proportionnalité à coefficient décimal (idée de collège)

- Proposé : 1 variation de 44a3062b.
- Modèle : 44a3062b Calculer une quatrième proportionnelle (5 var.) · point : 4-055 (inchangé).
- Chez eux : R02-5 : tableau 2 × 2, coefficient parmi 0,1 ; 0,2 ; 0,5 ; 1,5 ; 2,5 ; 3 ; 5 ; 10, abscisses de 20 à 50, une case quelconque manquante.
- Chez nous : Tu as demandé le lot plus large. Nos tableaux (4b080eed, 447b5613 en 6e ; 44a3062b en 4e) ne tirent que des entiers de 2 à 9 : il manque le coefficient décimal sur des nombres plus grands. Je le mets en 4e (quatrième proportionnelle, décimaux acceptés) plutôt qu'en 6e. Erreurs prévues : passage additif (+ au lieu de ×) ; coefficient appliqué à l'envers ; produit en croix inversé.
- Variations :
  1. Tableau 2 × 2, coefficient 0,2 ; 0,5 ; 1,5 ou 2,5, nombres de 20 à 50, case manquante tirée parmi les quatre
- Réponse : Case nombre (décimal accepté).

## Idées laissées

### R — Déjà couvert, ou ailleurs

- Proposé : Rien.
- Modèle : — · point : —.
- Chez eux : R01-1 (k sur n en %) : ade95ae4, 35754c24, 5c8a6da6. R01-8 (trois catégories, % du reste) : 5b3bef9f v4. R02-1, R02-3 (5 % de 800, le total d'après 5 %) : 0e4284e3 et ses frères, 39b4823d. R02-2 (« 25 % de N vaut 60 ») : 4f599434 v2. R02-8 (200 = les 2/3) : 39b4823d v0. R02-4 cas 1 (40 % de maisons, 30 % de T3) : afbfa8c6. R02-6 (4 croissants à 6 €, combien pour 10 ?) : 3cfccd63 v0, presque mot pour mot, et e0ccaf84.
- Chez nous : Le cas « une baisse de 12 € sur 60 €, quel pourcentage ? » de R01-1 relève du bloc « évolutions et variations » : il attend ce bloc.
- Réponse : —.
