---
status: en cours
---

# Chantier `accueil-doc` — un accueil de la page Documentation utile à David

## Reprendre ici

_Mis à jour le 2026-12-20, phase 0 validée, rien codé._

- **État** : phase 0 validée par David (2026-12-20, « je valide tes propositions »). Rien codé.
- **Prochaine action** : lot 1 (doc seule, direct sur `main`) : `rubrique:` dans l'en-tête des
  docs publiées et titres en mots simples ; puis lot 2 (PR de code) : accueil, menu, page des
  améliorations, « À revérifier ». Vérifier d'abord le point ouvert « À revérifier en prod » ci-dessous.
- **En attente de David** : rien.
- **Pièges** : la page Documentation ne lit que les docs publiées (`verifie:`) ; l'index est produit
  au build par `scripts/docs-index/plugin.ts` (module sans dépendance `src/lib/server/doc-index.ts`).
- **Worktree** : `../ubumaths-wt-accueil-doc`, branche `feat/accueil-doc`.

## Le problème (2026-12-20)

L'accueil de `/dashboard/admin/docs` affiche `docs/README.md`, la carte écrite pour Claude
(`couvre:`, `verifie:`, tableau module → doc) : inutile à David. Le menu liste ~110 titres techniques
(« `pnpm math` — le terminal (`src/lib/math-terminal/`) ») en deux rubriques, Système et Pratiques.

## Décisions de David (2026-12-20, phase 0)

1. **Accueil pour David** ; la carte (`README.md`) reste joignable par un lien « Carte pour Claude »
   en bas de l'accueil.
2. **Rangement par l'en-tête** : chaque doc publiée de `systeme/` et `pratiques/` porte
   `rubrique: <slug>` ; une garde bloque (test + build) une doc publiée sans rubrique ou avec une
   rubrique inconnue. Les ADR vont d'office dans « Décisions ».
3. **Titres réécrits en mots simples** dans les docs elles-mêmes (le `# Titre`), un seul titre.
4. **Trois parties** : (a) la doc par rubrique, recherche en haut, chaque doc = titre + une ligne
   tirée de son « Ce que ça fait » ; le menu de gauche suit les mêmes rubriques ; (b) une page
   « Ce qu'on pourrait améliorer » : les listes « Ce qu'on pourrait améliorer » de tous les
   « En clair », par rubrique puis par doc ; (c) « À revérifier » : les docs dont le code a changé
   depuis leur `verifie:` (calcul de `pnpm docs:a-reverifier`), la plus touchée d'abord.
5. **Rubriques** (ordre) : Élèves et classes · Contenus (questions, exercices, cours, fiches) ·
   Jeux et motivation · Outils de maths (calculatrice, géométrie, Python…) · Le site public ·
   Sous le capot (base, serveur, connexion) · Comment Claude travaille (`pratiques/`) · Décisions (ADR).

## Comportements (phase 0)

- **Nominal** : l'accueil montre la recherche, puis les rubriques dans l'ordre ; dans chacune, les
  docs par titre, chacune avec sa ligne ; un clic ouvre la doc (inchangée). Le menu de gauche a les
  mêmes rubriques. Un lien mène à « Ce qu'on pourrait améliorer », un autre à la carte pour Claude.
- **Limites** : doc sans « En clair » (`base-de-donnees-tables.md`, ADR) → titre seul ; ligne longue
  → coupée au mot, « … » ; gras, liens, code de la ligne → texte simple ; rubrique sans doc publiée →
  absente ; doc sans liste d'améliorations → absente de cette page ; aucune doc à revérifier →
  « Toutes les docs sont à jour de leur code ».
- **Erreurs** : doc publiée sans `rubrique:` ou rubrique inconnue → le test et le build échouent en
  nommant la doc ; historique git absent au build → « À revérifier » dit « indisponible » sans casser
  la page.

## Point ouvert à vérifier avant le lot 2

- **« À revérifier » en prod** : `docs-a-reverifier` lit `git log` ; il n'y a pas de git au moment
  de la requête sur Vercel. Le calculer au build (plugin `docs-index`) : vérifier que le build Vercel a
  l'historique (clone superficiel ?). Sinon, le dire à David et proposer autre chose.

## Découpage

- **Lot 1 (doc, direct sur `main`)** : `rubrique:` sur les 75 docs publiées de `systeme/` et les 36
  de `pratiques/` ; titres en mots simples.
- **Lot 2 (PR)** : `doc-index` lit `rubrique:` + garde ; extraction de la ligne et des améliorations ;
  accueil ; menu ; page des améliorations ; « À revérifier » ; tests ; doc
  `systeme/page-documentation` (ou celle qui couvre ces routes) à jour ; rendu vu par `pnpm voir`.
