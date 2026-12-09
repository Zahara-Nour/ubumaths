# Opération posée : QCM « Quelle opération est bien posée ? »

## Reprendre ici

_Mis à jour le 2026-12-09, phase 0 écrite._

- **État** : phase 0 écrite, rien codé · **Prochaine action** : réponses de David aux questions Q1 à Q4, puis tests rouges · **En attente de David** : Q1 à Q4 · **Pièges en cours** : le lot `operation-placer` (outil 119) touchera le même bloc après ce chantier · **Worktree / branche** : `../ubumaths-wt-operation-alignement` / `feat/operation-alignement`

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
3. Exemple de modèle (CM1) :

   `````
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
   `````

   ```

   ```

### Limites

4. Deux nombres de même longueur (`45 + 37`) : les trois grilles seraient identiques. Le modèle
   l'évite par ses conditions ; le bloc ne refuse rien (voir Q3).
5. `alignement: gauche` avec un nombre dont la virgule tombe ailleurs : la virgule est dessinée
   où elle tombe (c'est l'erreur montrée).

### Erreurs (message à l'auteur)

6. `alignement:` sans `cases: termes` → refusé (« une opération mal posée ne se calcule pas »).
   6 bis. `alignement: droite` avec des **entiers** → refusé : des entiers calés à droite sont bien
   posés (« sans virgule, droite = bien aligné : utilise gauche »).
7. `alignement:` sur une multiplication ou une division → refusé (les facteurs sont déjà calés à
   droite, ce n'est pas l'erreur visée).
8. PDF : la même grille, mal alignée aussi.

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
