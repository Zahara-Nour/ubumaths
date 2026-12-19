# Chantier `comptes-mere-ubu` : grille de nombres à rayer (outil n° 126)

Né de [jeux-mathematiques-idees.md](jeux-mathematiques-idees.md) (piste 1, « Les Comptes de Mère
Ubu », inspirée de Sumplete : s'inspirer de la mécanique, ne rien copier). Ligne n° 126 de
[outils-manquants.md](outils-manquants.md).

## Reprendre ici

_Mis à jour le 2026-12-19 : phase 0 validée par David, PR 1 à commencer._

- **État** : phase 0 **validée** (Q1 à Q4, recos suivies), rien de codé · **Prochaine action** :
  PR 1, le bloc ` ```rayer ` : tests rouges d'abord (moteur : tirage et solution unique ; parseur ;
  juge), puis le code, branché là où le labyrinthe l'est (générateur, juge, copie corrigée, série,
  éditeur riche, catalogue `block-catalog/rayer.ts`, PDF Typst) ; rendu vu par `pnpm voir --petit` ;
  revue `code-reviewer` en `model: opus` (correction des réponses) · **En attente de David** :
  rien · **Pièges** : suivre le labyrinthe pas à pas (journal
  [labyrinthe](../archive/wip/labyrinthe/labyrinthe-progress.md) § PR 1 : graine posée par le
  générateur, test « golden » qui fige le tirage, `expectedAnswerLatex` = une réponse juste) ;
  aucun retour en direct sur les totaux (Q3) · **Worktree / branche** :
  `../ubumaths-wt-comptes-mere-ubu`, `feat/comptes-mere-ubu`.

## Décisions de David (2026-12-19)

- **Un défi = un bloc de question** (option B de la note des jeux) : le défi est d'abord un type de
  question, que le prof met dans une série ; la réponse compte comme du travail (maîtrise,
  révisions, Mathoux, pansées), et le défi sert tel quel dans la Bataille contre le Czar, le Grand
  Prix et la Descente. Il est repris **ensuite** en récréation dans « Jeux ».
- **Collège d'abord**, et ce bloc comme **premier essai** de toute la chaîne.
- **Compendium** : rien n'y entre tant que le jeu de récréation n'est pas lancé.

## Phase 0 : le bloc

Besoin : une grille de nombres ; au bout de chaque ligne et sous chaque colonne, un total.
L'élève **raye** des nombres jusqu'à ce que chaque ligne et chaque colonne tombe juste. Le
calcul mental se fait en cherchant (« si je raye le 7, la ligne fait 6, mais la colonne ne tombe
plus juste »).

````text
Raye des nombres pour que chaque ligne et chaque colonne donne son total.

```rayer
grille: 4 x 4
nombres: relatifs de -9 à 9
rayer: oui
```
````

Le bloc **tire lui-même** la grille et les cases à rayer (une graine par question : chaque élève a
sa grille), calcule les totaux, et **vérifie qu'il n'y a qu'une seule façon de rayer** ; sinon il
retire. L'énoncé n'est jamais déguisé : le décor de Mère Ubu n'ira que dans le jeu de récréation.

**Cas normal.**

- L'élève touche une case : elle est barrée (nombre grisé, trait en travers). La retoucher la
  remet. Rien ne change dans les totaux pendant qu'il cherche (voir Q3).
- Juste si chaque ligne et chaque colonne, sans ses cases barrées, donne son total. Comme la
  solution est unique, c'est la grille attendue.
- Faux : les lignes et colonnes qui ne tombent pas juste sont marquées en rouge (comme la grille
  yohaku), et le corrigé montre la bonne grille, avec, pour chaque ligne, le calcul
  (« −3 + 5 + 4 = 6 »).
- Fiche PDF : la grille et ses totaux, l'élève barre au crayon ; le corrigé imprimé barre les
  bonnes cases. `solution: oui` : la grille déjà barrée, pour un cours.

**Limites.**

- Grille de 3 × 3 à 6 × 6 (carrée ou non). Sur téléphone, 6 colonnes et la colonne des totaux
  doivent tenir (cases d'au moins 34 px, comme le labyrinthe ; à vérifier avec `pnpm voir --petit`).
- Entre un quart et la moitié des cases à rayer ; chaque ligne et chaque colonne garde au moins
  une case (jamais un total vide) ; une ligne peut n'avoir rien à rayer.
- Tirage refait (avec une borne d'essais) tant que la solution n'est pas unique. Aucun total ne
  doit trahir la réponse (exemple : un total égal à la somme de toute la ligne dit « ne raye
  rien », c'est permis mais pas pour toutes les lignes).

**Erreurs d'auteur** (message dans l'éditeur, comme les autres blocs) : grille hors bornes,
`nombres:` inconnu ou bornes à l'envers, `rayer:` dans un item de liste ou une case à choix.

## Questions (validées le 2026-12-19 : recos suivies)

- **Q1 — Le nom du bloc.** Reco : ` ```rayer ` (le geste de l'élève, court), « Grille à rayer »
  dans le catalogue du prof. Autre choix : ` ```comptes `.
- **Q2 — Les nombres du départ.** Reco : **entiers** (de 1 à 9, ou bornes au choix), **relatifs**
  (5e, en lien avec les séries des relatifs en cours), **décimaux à un chiffre après la virgule**
  (6e). Plus tard, quand un point le demandera : fractions, et des **produits** au lieu de sommes
  (tables de multiplication).
- **Q3 — Voir ses totaux pendant qu'on cherche ?** Dans le jeu d'origine, un total s'allume quand
  sa ligne tombe juste. Reco : **non** dans la question, sinon l'appli fait le calcul à la place de
  l'élève et il gagne en essayant au hasard. À rouvrir pour le jeu de récréation, peut-être comme
  coup de pouce payé en gidouilles.
- **Q4 — Le découpage.** Reco :
  - **PR 1** : le bloc (tirage, solution unique, juge, écran, corrigé, PDF, catalogue, éditeur
    riche), comme le labyrinthe ;
  - **PR 2** : les modèles (5e relatifs ; 6e entiers et décimaux), avec relecture dans
    `/dev/modeles` ;
  - **plus tard, avec sa propre phase 0** : le jeu « Les Comptes de Mère Ubu » dans « Jeux »
    (campagne, « Compte du jour » commun à l'école, gidouille du jour, classement). Il touche aux
    gidouilles et aux classements, donc à la base : question d'accès et revue de sécurité à ce
    moment-là.

## Historique

- 2026-12-19 : chantier ouvert ; phase 0 écrite puis validée (Q1 `rayer`, Q2 entiers, relatifs,
  décimaux à un chiffre, Q3 pas de totaux en direct, Q4 PR 1 bloc, PR 2 modèles, jeu plus tard).
