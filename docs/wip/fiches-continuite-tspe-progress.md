# Chantier `fiches-continuite-tspe` — fiches d'exercices « Continuité », Terminale spécialité

## Reprendre ici

_Mis à jour le 2026-12-02, fiches publiées en prod (brouillons), PR en cours._

- **État** : fiches en prod, brouillons : technique `cfc5339b` (12 ex.), applications `bdd6939a` (6 ex.) ; 18 exercices rangés, 18 versions ; regen depuis la base : 12 PDF compilés, 0 débord.
- **Prochaine action** : PR du script, des sources, des outils et de la doc ; merge ; puis versement (journal archivé, chantier clos).
- **En attente de David** : relecture des deux brouillons dans l'appli et publication.
- **Pièges en cours** : aucun.
- **Worktree / branche** : `../ubumaths-wt-fiches-continuite-tspe` · `feat/fiches-continuite-tspe`.

## Décisions (David, 2026-12-02)

- Grade `T_SPE`. Rangement dans l'arbre : branche Fonctions → notion **Continuité** (`923c4069`),
  sous-notions existantes : continuité en un point (`27cfa383`), lecture graphique (archivée : T01 rangé
  sous continuité en un point), valeurs
  intermédiaires (`5e07bbe6`), fonction réciproque (vide : hors programme), encadrement d'une solution.
  Suites récurrentes et dichotomie : notion Continuité seule.
- `exercises.topic` (colonne encore lue) : « Continuité ».
- **Continuité seule**, pas de section « Rappels » sur les limites.
- Plan validé tel quel (voir ci-dessous).

## Inventaire en base (prod, lecture seule, 2026-12-02)

- Aucune fiche de continuité ; fiches T_SPE existantes : « Préparation Bac Blanc 1 », « Préparation à
  l'évaluation sur le calcul intégral ».
- Aucun exercice consacré à la continuité (7 exercices T_SPE citent « continue » en hypothèse : intégrales, BAC).
- Modèles de questions publiés (pas des exercices, non repris) : 10393ff9, 7ea93a82, 1c4204c4, ec4fa70f.

## Plan validé

**Entraînement technique** : S1 continuité en un point · S2 dérivable ⇒ continue · S3 TVI ·
S4 cas strictement monotone · S5 encadrer une solution · S6 suites u(n+1) = f(u(n)).

**Applications** : S1 étude complète (f(x) = k, encadrement, contexte) · S2 suite récurrente
(√(2 + u)) · S3 dichotomie (Python) · S4 prolongement par continuité · S5 tarif par morceaux.

Détail exercice par exercice : `data/fiches/continuite-tspe/CONVENTIONS.md` et les briefs.

## Journal

- 2026-12-02 : inventaire, cadrage, plan validé, worktree ouvert.
- 2026-12-02 : rédaction par 2 agents Opus ; écarts relus (aucune donnée fausse ; escalier de A03
  avancé avant la récurrence). Retouches : titres de section sans formule (petites capitales
  illisibles), tableau de dichotomie à 4 colonnes (débordait), points A/B retirés du graphique du
  saut. Outils : `rendu-fiche.ts` lit `generic.txt` ; `debord.py` en-tête 180 pt (faux débord du
  filet du corrigé). Script `create-continuite-tspe.ts` : catégorie + notion des fiches, sous-notion
  des exercices, contenu en version 1.
- 2026-12-02 : accord de David pour `--publier`. 1er essai refusé par la base (« lecture graphique »
  archivée), tout défait, 0 reste vérifié ; T01 → continuité en un point, script filtre les archivés.
  2e essai : fiches `cfc5339b-7d07-4324-bed8-c1a1d4bce8a0` et `bdd6939a-4f0e-4b66-8131-f24c5d8d1354`.
