# Opération posée : QCM « Quelle opération est bien posée ? »

## Reprendre ici

_Mis à jour le 2026-12-10, relecture validée par David._

- **État** : 6 brouillons en prod, rangés et tagués (#3829) ; David : « je valide » (relecture, aucun verdict saisi en base) ; `publier-lot.ts` en simulation : 6 brouillons passent · **Prochaine action** : après la publication, vérifier `published` en base, puis clore le chantier (verser le durable dans `docs/systeme/`, archiver le journal) ; suite possible : lot `operation-placer` (outil 119) · **En attente de David** : `pnpm tsx scripts/questions/publier-lot.ts --dir scripts/questions/operation-bien-posee --publier` (depuis le dépôt principal) · **Pièges en cours** : aucun · **Worktree / branche** : aucun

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

## Lot de modèles : phase 0 (2026-12-10)

Six modèles, un par niveau et par opération, rangés comme les modèles « poser et calculer » déjà
publiés (même sous-notion, même point). Brouillons, niveau 1, réponse = case choix.

| Modèle                                     | Point   | Sous-notion                                                           |
| ------------------------------------------ | ------- | --------------------------------------------------------------------- |
| CE2 · Quelle addition est bien posée ?     | CE2-016 | Nombres et calculs > Entiers : addition et soustraction > calcul posé |
| CE2 · Quelle soustraction est bien posée ? | CE2-090 | idem                                                                  |
| CM1 · Quelle addition est bien posée ?     | CM1-050 | Nombres et calculs > Décimaux : calculs > addition                    |
| CM1 · Quelle soustraction est bien posée ? | CM1-165 | Nombres et calculs > Décimaux : calculs > soustraction                |
| 6e · Quelle addition est bien posée ?      | 6-114   | Nombres et calculs > Décimaux : calculs > addition                    |
| 6e · Quelle soustraction est bien posée ?  | 6-198   | Nombres et calculs > Décimaux : calculs > soustraction                |

Variations (de la plus simple à la plus dure) :

- **CE2 addition** : 345 + 27 ; 1 245 + 87 ; 1 245 + 387 + 56 (trois termes).
- **CE2 soustraction** : 345 − 27 ; 1 245 − 87 ; 2 031 − 456.
- **CM1 addition** : 12,5 + 3,75 ; 125,4 + 3,75 ; 25,06 + 7,3.
- **CM1 soustraction** : 12,5 − 3,75 ; 125,4 − 3,75 ; 25,06 − 7,3.
- **6e addition** : celles du CM1, plus un entier et un décimal (47 + 3,85) et trois décimales
  (12,345 + 6,7).
- **6e soustraction** : même chose (47 − 3,85 ; 12,345 − 6,7).

Choix : décimaux = trois grilles (bien posée, calée à gauche, calée à droite), mélangées ;
conditions : pas autant de chiffres avant la virgule, ni après (sinon une mauvaise grille redevient
la bonne). Entiers : le bloc n'a qu'une mauvaise grille (calée à gauche), voir L1.

Chaque variation : coup de pouce (« On pose unités sous unités ; avec des décimaux, virgule sous
virgule. »), correction qui dit pourquoi chaque mauvaise grille est fausse (« le 8 de 87 est sous
les centaines de 1 245 : il vaut 8 dizaines »). Pas d'erreurs prévues (case choix).

Question d'accès de la migration (nœud + tags) : personne ne lit rien de neuf (brouillons ; la
migration ne fait que ranger et taguer).

### Questions à David

- **L1** CE2 : avec des entiers il n'y a qu'une mauvaise grille, donc deux choix = une chance sur
  deux au hasard. Proposition : quatre grilles, deux calculs différents, chacun bien posé et calé à
  gauche, consigne « Coche les additions bien posées. » (deux à cocher). Recommandation : oui.
- **L2** Six modèles séparés (un par niveau) plutôt qu'un seul modèle CM1 + 6e ?
  Recommandation : six.
- **L3** Plages et variations ci-dessus. Recommandation : telles quelles.
- **L4** 6e : on garde l'entier et le décimal (47 + 3,85, 47 − 3,85), l'erreur la plus
  fréquente (47 calé à droite sous 3,85) ? Recommandation : oui.

### Décisions (David, 2026-12-10)

« Je valide » : L1 quatre grilles en CE2 (« Coche les … bien posées. »), L2 six modèles, L3 plages
telles quelles, L4 entier et décimal gardés en 6e. Corrigé en écrivant : la forme 12,5 + 3,75
donne deux mauvaises grilles identiques (autant de chiffres en tout : gauche = droite), vu par la
nouvelle `sonde-operations.ts` ; remplacée par 124,75 + 8,3 (CM1 : 25,06 + 7,3 ; 125,4 + 3,75 ;
124,75 + 8,3).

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
- 2026-12-10 — phase 0 du lot validée (L1 à L4) ; lot écrit (`docs/wip/questions/lot-operation-bien-posee.py`),
  `create-questions` en simulation vert (72 specs), `sonde-operations.ts` 0 problème sur 300 tirages,
  modèles créés en base locale et joués dans l'aperçu admin (CE2 quatre grilles, 6e trois grilles,
  réponse fausse et correction vues).
- 2026-12-10 — #3826 mergée (PR 2, fichiers du lot).
- 2026-12-10 — v0.140.0 en prod (#3824) ; brouillons créés en prod (David) ; migration de rangement générée.
- 2026-12-10 — #3829 mergée (rangement), `db:migrate` fait, 6 modèles rangés et tagués en prod ; relecture demandée à David.
- 2026-12-10 — David valide la relecture ; publication en simulation verte, à lancer par David.
