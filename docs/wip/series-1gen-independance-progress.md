# Chantier `series-1gen-independance` — séries « Je vérifie que j'ai compris », l'indépendance (1re générale)

## Reprendre ici

_Mis à jour le 2026-12-17, découpage et composition proposés._

- **État** : découpage et composition proposés (validations 1 et 2 réunies), page à cocher publiée ·
  **Prochaine action** : après le « oui » de David, phase 0 du lot (7 neufs) et des erreurs prévues (6 publiés) ·
  **En attente de David** : les quatre questions plus bas · **Pièges** : les modèles de chapitre de 1re G sont en
  brouillon, liés à aucun chapitre de classe · **Worktree** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-17)

- Modèle de chapitre **« Répéter une expérience : l'indépendance »**, `2410d7cc-4c64-4937-b38f-fce28f6cb667`,
  grades `1_GEN`, brouillon. Chapitres de classe liés : **0**. Aucune série rattachée. Nom court : « 1ère G ».
- 6 points reliés. Arbre : Probabilités › Probabilités conditionnelles (87b911ae) › indépendance (96c1d264) : 009,
  012, 047 ; › épreuves indépendantes successives (7f3ef718) : 010, 011, 046.
- BO (`1_GEN.md`, « Phénomènes aléatoires ») : probabilité conditionnelle (tableau croisé, arbre pondéré),
  indépendance (utiliser, justifier), répétition de n ⩽ 4 épreuves de Bernoulli identiques et indépendantes (arbre,
  probabilités). Ni variable aléatoire, ni schéma ni loi de Bernoulli, ni formule des probabilités totales nommée, ni
  algorithme exigible. Situations : tests médicaux, jeux (d'Alembert, passe-dix, Monty Hall), Fermat et Pascal.
- **Écart** : la capacité « calculer des probabilités conditionnelles à l'aide d'un tableau croisé ou d'un arbre
  pondéré » n'a **aucun point `1_GEN`** (question 2).

## Inventaire (prod, publiés, 2026-12-17)

94 candidats exportés (sous-arbre Probabilités conditionnelles, schéma de Bernoulli, évènements de 3e et 2de) et lus
variation par variation (scratchpad) ; 58 retenus, `question:specs` sur chacun : specs et tirages tous verts.

**Erreurs prévues absentes** (6 modèles retenus, variations retenues) : 22332630 (v1), 2f4f4ae0 (v1, v2),
36010981 (v1, v2, deux cases), 4bd92a32 (v1 à v3), 82e6baff (v2, quatre cases), fe6f5606 (v1, v2, trois cases).

Manquent : la carte et les Méthodes de l'indépendance (que comparer, quel calcul), tout le Cours et les Méthodes de
la répétition d'une épreuve de Bernoulli dans les mots du BO de 1re G (les cours publiés parlent de schéma, de loi
ou de variable aléatoire), un problème sur les jeux de hasard du BO.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-17)

Données : [`questions/series-1gen-independance-composition.py`](questions/series-1gen-independance-composition.py)
(séries, modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher par série :
https://claude.ai/artifact/1SkmnjeLzkHdPs8Dtm6WoR (capacité `db`).

| Partie                                          | Groupes · types (questions)                                                                                                                                     | Séries | À écrire |
| ----------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Probabilités conditionnelles et indépendance | Probabilité conditionnelle C (10 + carte) M (8) A (8) · Arbres pondérés C (10) M (9) A (10) P (7) · Indépendance C (10 + carte neuve) M (7) A (10) · Bilan (17) | 11     | 3        |
| 2. Répéter une épreuve                          | Deux épreuves indépendantes C (4) A (8) · Répétition d'une épreuve de Bernoulli C (4 + carte neuve) M (3) A (11) P (5) · Bilan (12)                             | 7      | 4        |
| Préparation                                     | Évènements et probabilités : 72267870 (carte) · 247fddd1 ×2 · 964ccd10 ×2 · cd2ffd9b ×2 · 2c0bc696 (3e, 2de)                                                    | 1      | 0        |

19 séries, 160 questions (script de la composition ; 3 cartes non comptées). **7 modèles à écrire** (`grades:
['1_GEN']`) : C1 carte de l'indépendance ; M1 que comparer pour justifier l'indépendance ; M2 quel calcul quand A
et B sont indépendants ; C2 carte de la répétition d'une épreuve de Bernoulli ; C3 vrai/faux sur la répétition ; M3
quel calcul (p^n, (1 − p)^n, 1 − (1 − p)^n, 3p(1 − p)²) ; P1 jeux de hasard (d'Alembert, Méré, QCM, contrôle).

Titres : groupes propres au chapitre, sans partie dans le titre (`1ère G · <groupe> · <type>`), aucun pris dans les
fichiers `1_GEN-*.json`. Rangement : Probabilité conditionnelle → Probabilités conditionnelles ; Arbres pondérés →
arbres pondérés ; Indépendance → indépendance ; bilan 1 → Probabilités conditionnelles (nœud commun) ; partie 2 et
son bilan → épreuves indépendantes successives.

Écartés : probabilités totales et partition nommées ; loi et schéma de Bernoulli, variables aléatoires ; modèles de
Terminale ; simulations Python ; tirages sans remise, Bayes ; doublons (liste dans le fichier de composition).

### Questions posées à David (2026-12-17)

1. Découpage et composition : oui ? Recommandation : oui.
2. Probabilités conditionnelles sans point `1_GEN` : garder leurs séries et inscrire le point manquant au registre
   des écarts ? Recommandation : oui.
3. `niveauxAcceptes` : `1_SPE`, `2`, `3` ; Préparation `niveauxPreparation: ["2", "3"]` ? Recommandation : oui.
4. Erreurs prévues des 6 publiés repris : dans ce chantier, avec une phase 0 à part ? Recommandation : oui.

## Journal

- 2026-12-17 : chapitre retrouvé (6 points, 0 série, 0 chapitre lié) ; 94 modèles exportés et lus, 58 retenus, specs
  vertes ; composition et page à cocher publiées.
