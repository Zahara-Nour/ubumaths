# Chantier `fiches-continuite-tspe` — fiches d'exercices « Continuité », Terminale spécialité

## Reprendre ici

_Mis à jour le 2026-12-02, fiches rédigées et vérifiées, simulation OK (commit f1b79409dd, pas encore poussé)._

- **État** : 2 fiches rédigées (technique 12 ex. / 6 sections, applications 6 ex. / 5 sections), `assert_all` verts (72 + 82), `check:ubumark` 0, `fiche:verifier` 0 débord, pages relues ; simulation du script OK.
- **Prochaine action** : relecture `code-reviewer` du script, puis `--publier` **sur accord de David**, `regen-depuis-base` (§ 2.6), ids dans la doc § 1, push + PR.
- **En attente de David** : accord pour `--publier` (écrit en prod 18 exercices + 2 fiches brouillons).
- **Pièges en cours** : noms de l'arbre en apostrophe droite ; `git add -f` des sources prend aussi les sorties (désindexer png/pdf/typ).
- **Worktree / branche** : `../ubumaths-wt-fiches-continuite-tspe` · `feat/fiches-continuite-tspe`.

## Décisions (David, 2026-12-02)

- Grade `T_SPE`. Rangement dans l'arbre : branche Fonctions → notion **Continuité** (`923c4069`),
  sous-notions existantes : continuité en un point (`27cfa383`), lecture graphique, valeurs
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
