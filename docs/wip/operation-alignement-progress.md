# Opération posée : QCM « Quelle opération est bien posée ? »

## Reprendre ici

_Mis à jour le 2026-12-10, après #3824._

- **État** : PR 1 mergée (#3824 : `cases: termes`, `alignement: gauche | droite`), pas encore en prod (`deploy:prod` par David) · **Prochaine action** : PR 2, lot de modèles QCM « Quelle addition / soustraction est bien posée ? » (CE2 entiers, CM1 et 6e décimaux), skill `couvrir-niveau` pour la forme du lot ; nouveau worktree depuis `origin/main` · **En attente de David** : rien · **Pièges en cours** : conditions des modèles = trois grilles différentes (entiers : longueurs différentes ; décimaux : ni autant de chiffres avant la virgule, ni autant après, ex. 125,4 + 3,75) ; modèles utilisables en prod seulement après le `deploy:prod` de #3824 (outil neuf) ; le lot `operation-placer` (outil 119) touchera le même bloc · **Worktree / branche** : aucun (retiré au merge) ; prochaine branche `feat/operation-alignement-modeles`

## But

Décidé par David le 2026-12-09 : aucun modèle ne fait placer les nombres d'une opération posée (la
grille arrive toujours alignée). Étape 1 (ce chantier) : un QCM « Quelle addition est bien
posée ? » entre des grilles bien et mal alignées. Étape 2 : le geste « placer les nombres »
(outil 119, lot `operation-placer`, `outils-manquants.md`).

Constat : le bloc ` ```operation ` aligne toujours juste, et en `cases: aucune` il montre le
résultat. Un choix de QCM ` ```choix ` peut contenir un bloc (clôture ```` du bloc choix).

## Phase 0 : comportements proposés

### Nominal

1. Un réglage `alignement: gauche | droite` pose l'opération **mal alignée exprès** :
   - `gauche` : chaque nombre commence à la première colonne (`1 245` puis `87` sous `1 2`) ;
   - `droite` : chaque nombre finit à la dernière colonne, virgule ignorée (`12,5` et `3,75` :
     le 5 sous le 5).
     Sans réglage : comme aujourd'hui (unités sous unités, virgule sous virgule).
2. Un réglage pour **ne montrer que les nombres** (ni résultat, ni retenues, ni cases), voir Q1.
3. Exemple de modèle (CM1), énoncé :

`````text
Quelle addition est bien posée ?

````choix
- ```operation
  calcul: 12,5 + 3,75
  cases: termes
  ```
- ```operation
  calcul: 12,5 + 3,75
  cases: termes
  alignement: gauche
  ```
- ```operation
  calcul: 12,5 + 3,75
  cases: termes
  alignement: droite
  ```
````
`````

### Limites

4. Deux nombres de même longueur (`45 + 37`) : les trois grilles seraient identiques. Le modèle
   l'évite par ses conditions ; le bloc ne refuse rien (voir Q3).
5. `alignement: gauche` avec un nombre dont la virgule tombe ailleurs : la virgule est dessinée
   où elle tombe (c'est l'erreur montrée).

### Erreurs (message à l'auteur)

6. `alignement:` sans `cases: termes` → refusé (« une opération mal posée ne se calcule pas »).
7. `alignement: droite` avec des **entiers** → refusé : des entiers calés à droite sont bien
   posés (« sans virgule, droite = bien aligné : utilise gauche »).
8. `alignement:` sur une multiplication ou une division → refusé (les facteurs sont déjà calés à
   droite, ce n'est pas l'erreur visée).
9. PDF : la même grille, mal alignée aussi.

## Questions à David

- **Q1** Nom du réglage qui ne montre que les nombres : `cases: termes` (nouvelle valeur à côté
  de `résultat` et `aucune`) ? Recommandation : oui.
- **Q2** Soustraction aussi (`52 − 7` calé à gauche) ? Recommandation : oui, même réglage.
- **Q3** Quand les nombres ont la même longueur, le bloc refuse-t-il `alignement:` (message à
  l'auteur) ou laisse-t-il passer ? Recommandation : laisser passer, le modèle s'en garde.
- **Q4** Premier lot de modèles : CE2 (entiers, `1 245 + 87`), CM1 et 6e (décimaux,
  `12,5 + 3,75`) ? Recommandation : les trois, addition et soustraction.

## Historique

- 2026-12-09 — chantier ouvert ; phase 0 écrite.
- 2026-12-10 — David : « je valide tes recos » → Q1 `cases: termes` ; Q2 soustraction aussi ; Q3
  le bloc laisse passer des nombres de même longueur ; Q4 premier lot CE2, CM1, 6e, addition et
  soustraction. PR 1 : parseur, scène (`buildTermsScene`), saisie seulement en `cases: résultat`
  (division comprise), `cases: termes` sans case pour le générateur, la série figée et le validateur
  de modèle, fiche du bloc, `docs/systeme/ubumark.md`. Précisé en codant : rangée du dessus non
  dessinée en `cases: termes` (rien à retenir) ; rangée du résultat gardée vide, sous le trait.
  Constat hors chantier : une opération à calculer placée dans un choix n'a jamais de case et le
  générateur ne la refuse pas (déjà sur `main`). Revue `code-reviewer` : rien de bloquant ; droite ou gauche peut redonner la bonne grille en décimaux (autant de décimales, ou autant de chiffres avant la virgule) : laissé passer comme en Q3, condition écrite dans la fiche du bloc et la doc, test ajouté. Tests rouges d’abord (17), puis verts ; rendu vu
  par capture Chromium (QCM A/B/C et entiers).
- 2026-12-10 — #3824 mergée (PR 1, bloc).
