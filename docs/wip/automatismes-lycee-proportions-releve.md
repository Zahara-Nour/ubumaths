# Relevé — automatismes du lycée, bloc « proportions et pourcentages »

> Chantier `automatismes-lycee-proportions` ([journal](automatismes-lycee-proportions-progress.md)). Relevé du
> 2026-11-30 : prod en lecture seule (MCP) et rubrique « Proportions et pourcentages » des automatismes de 1re de
> l'autre plateforme (19 exercices, codes `1A-R01` à `1A-R03`, lus dans la copie locale par 2 agents, verdicts
> décisifs relus dans le code ; idées seulement). BO : `src/lib/server/programmes/transcriptions/2.md`
> § Automatismes (le bloc n'existe qu'en 2de ; 1_SPE, 1_GEN, 1_TECHNO le reprennent par « la liste de seconde »,
> T_SPE et T_COMP par celle de 1re ; T_TECHNO a sa propre puce « proportion d'une proportion », passe techno).

Verdicts proposés (à trancher en phase 0) : ✅ couvert · 🔗 **renvoi à ajouter** vers un point existant ·
🟡 variations d'un modèle publié · ❌ modèle neuf · ⚙ point neuf · 🚀 hors programme.

## Constat d'ensemble

1. **Le bloc n'a que deux lignes** (2de), et **un seul point d'automatisme** : 2-490 « Utiliser une proportion
   pour calculer le tout connaissant une partie » (1 modèle, `39b4823d`, 2 variations). Le reste des listes
   renvoie au collège : 5-086, 6-140 (calculer une proportion), 5-140, 6-141 (appliquer), 4-056 (calculer avec
   des pourcentages), 6-106 et 2-501 (écritures).
2. **Le point de 2de qui porte exactement ce bloc n'est référencé par aucune liste** : 2-375 « Exploiter la
   relation entre effectifs, proportions et pourcentages » (`5b3bef9f`, 5 variations : % d'un effectif, effectif
   d'un %, proportion décimale, % arrondi, trois catégories dont une en fraction). Même situation que 2-264,
   2-272… au bloc du calcul (renvois ajoutés, précédent C13 pour la liste 2).
3. 2-376 et 2-364 (pourcentages de pourcentages, `11f91d46`, `afbfa8c6`) ne sont pas dans le bloc de 2de ; seule
   T_TECHNO les vise (puce « proportion d'une proportion »). Les idées R03 les complètent sans toucher aux listes.
4. Les idées de l'autre plateforme sont surtout **plus fines sur les réflexes** : comparer des proportions écrites
   sous des formes différentes, comparer des « p % de N » proches, reconnaître l'opération qui calcule p % de N,
   remonter au tout par la **part complémentaire** (90 % sous l'eau, 35 m visibles).

## Ligne par ligne

### L1 — Calculer, appliquer, exprimer une proportion sous différentes formes (décimale, fractionnaire, pourcentage) — 2de

- **Renvois** : 5-086, 6-140 (calculer), 5-140, 6-141 (appliquer), 4-056, 6-106, 2-501 (exprimer) : sept listes
  (2, 1_SPE, 1_GEN, 1_TECHNO, T_SPE, T_COMP, T_TECHNO), sauf 6-141 (sans T_TECHNO).
- **Nos modèles** : collège `ade95ae4`, `35754c24`, `5c8a6da6`, six modèles 6-141, `f2ffb9fd`, `950cfa36`,
  `4f599434` ; 2de `23751c95` (2-501, 8 var.) ; non référencé : `5b3bef9f` (2-375).
- **Ailleurs** :
  - R01-1 (k sur n en %, 20 à 60 personnes) : ✅ `ade95ae4`, `35754c24`, `5c8a6da6` ; son cas « baisse de
    12 € sur 60 € » relève du bloc « évolutions ».
  - R01-2 (« p % de 150 vaut 15 : p ? ») : 🟡 `5b3bef9f` (formulation nue, inconnue p ; v0 pose la même chose en
    contexte).
  - R01-3 (choisir l'opération qui calcule 25 % de 480 : 25 × 480 / 100, 0,25 × 480, 480 / 4 ; pièges
    480 × 0,1 × 25, 480 / 25) : ❌ modèle neuf, case choix **à plusieurs bonnes réponses** (toutes les écritures
    justes sont à cocher : mieux que leur QCM à une seule).
  - R01-4 (élection : « le quart », « 20 % », « un tiers », le reste ; qui a le moins / le plus ?) : ❌ modèle
    neuf, comparer des proportions sous des formes différentes, reste compris.
  - R01-5 (le plus grand parmi 25 % de 72, 10 % de 193, 5 % de 350, 20 % de 95) : ❌ modèle neuf, valeurs
    calibrées proches (piège : le plus grand taux ne gagne pas).
  - R01-8 (trois catégories, une en effectif, une en fraction, % du reste) : ✅ `5b3bef9f` v4 (même idée).
  - R01-9 (même chose, réponse en fraction) : 🟡 `5b3bef9f` (proportion du reste en fraction irréductible).
- **Proposé** : 🔗 2-375 (sept listes : la puce est aussi au BO de T_TECHNO) · 🟡 `5b3bef9f` · ❌ trois modèles
  neufs (opération, comparer des proportions, comparer des « p % de N »).

### L2 — Utiliser une proportion pour calculer une partie connaissant le tout, ou le tout connaissant une partie — 2de

- **Renvois** : 2-490 (le tout, six listes, sans T_TECHNO : la puce n'est pas à son BO) ; « la partie » par les
  points de collège de L1 (5-140, 6-141).
- **Nos modèles** : `39b4823d` (2-490 : v0 proportion a/b, décimale ou %, b ∈ {4, 5, 8, 10, 20} ; v1 « les a/b
  d'un gâteau ») ; `4f599434` v2 (« t % d'un nombre valent v ») ; `5b3bef9f` v1 (p % d'un effectif) ; `cf85bd1b`
  (fraction d'une quantité, CM2).
- **Ailleurs** :
  - R02-1 (5 % de 800 élèves), R02-3 (40 élèves = 5 % : total ?), R02-2 (« 25 % de N vaut 60 »), R02-8 (200 =
    2/3 du total) : ✅ `0e4284e3` et ses frères, `39b4823d` v0, `4f599434` v2.
  - R01-6 (proportion 0,3 d'une boîte de 40 billes) : 🟡 `5b3bef9f` (partie par une proportion **décimale** ou
    **fractionnaire**, v1 n'a que le %).
  - R01-7 (12 profs = 20 % ; 30 % viennent à vélo : combien ?) : 🟡 `39b4823d` (deux parties, passer par le tout
    ou par le rapport des pourcentages).
  - R02-7 (90 % de l'iceberg sous l'eau, 35 m visibles : hauteur ?) : 🟡 `39b4823d` (**part complémentaire** :
    le taux donné n'est pas celui de la valeur connue ; 10/90, 25/75, 30/70, 40/60).
  - R02-4 cas 2 (une réduction de 25 % fait 12 € : prix avant ?) : 🟡 `39b4823d` (le tout par la réduction).
    Son cas 1 (40 % de maisons, 30 % de T3) : ✅ `afbfa8c6`.
- **Proposé** : 🔗 2-375 (six listes, comme 2-490) · 🟡 `39b4823d` (3 var.), `5b3bef9f` · pas de point ⚙ : 2-375
  porte déjà « la partie » au niveau de la 2de.

### Hors des deux lignes

- R03-1 (25 % de la journée, 80 % de ce temps : quel % de la journée ?) : ✅ `11f91d46` ; 🟡 variante « quelle
  expression calcule ce pourcentage ? » (0,25 × 80 %, pièges 80 % − 25 %, « ça dépend de la journée »).
- R03-2 (« un quart des élèves sont internes, parmi eux la moitié… ») : 🟡 `11f91d46` (proportions **écrites en
  mots**, tiers compris : réponse fraction, décimal ou % acceptés).
- R02-5 (tableau de proportionnalité 2 × 2), R02-6 (4 croissants à 6 € : 10 croissants ?) : collège (6-191 et
  voisins), hors des listes de lycée : rien.

## Ce que leur format fait et pas le nôtre

- Réponse « fraction, décimal ou % au choix » (R03-2) : nos règles d'équivalence acceptent déjà plusieurs
  écritures d'un même nombre ; à vérifier sur `%` à la phase 0 (forme de réponse de la case).
- Rien d'autre : leurs QCM se font chez nous en case choix (à plusieurs bonnes réponses pour R01-3).

## Questions de structure (pour David)

- **S1 — renvoi** : ajouter 2-375 (« effectifs, proportions et pourcentages », 2de) aux listes d'automatismes
  2, 1_SPE, 1_GEN, 1_TECHNO, T_SPE, T_COMP et T_TECHNO (la ligne L1 est au BO de T_TECHNO) ?
- **S2 — points ⚙** : aucun proposé (2-490 et 2-375 couvrent le niveau de la 2de). Les trois modèles neufs vont
  sur 2-375, niveau 2de.
- **S3 — lot** : 3 modèles neufs (opération de p % de N, comparer des proportions, comparer des p % de N) et
  environ 8 variations sur 3 publiés (`39b4823d`, `5b3bef9f`, `11f91d46`).
