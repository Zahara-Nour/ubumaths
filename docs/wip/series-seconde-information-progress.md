# Chantier `series-seconde-information` — séries « Je vérifie que j'ai compris », Information chiffrée (2de)

## Reprendre ici

_Mis à jour le 2026-12-13, découpage et composition proposés._

- **État** : découpage et composition proposés sur une seule page (validations 1 et 2) · **Prochaine action** : après le
  « oui » de David, phase 0 du lot (14 neufs, 19 publiés à compléter) · **En attente de David** : validation du découpage,
  de la composition et des 5 questions · **Pièges en cours** : modèle de chapitre en `draft`, lié à aucune classe ·
  **Worktree / branche** : aucun (ouvert au premier fichier hors `docs/`).

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Mesurer une hausse ou une baisse : l'information chiffrée »**,
  `35bbd2f5-fc0d-48f7-a1df-c6549c407873`, grades `2`, statut `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée.
- 21 points reliés (ADR 0055) : proportions 2-501 (« Décimaux : numération »), 2-490, 2-364, 2-376 (« calculs de
  pourcentages »), 2-375 (« effectifs et fréquences ») ; comparaisons 2-264, 425, 276, 427, 277, 428 (« comparaison et
  encadrement », Algèbre › Inégalités) ; évolutions 2-365, 366, 367, 377 (« variations en pourcentage »), 2-368, 478,
  378, 379 (« évolutions successives et réciproque ») ; boucle bornée 2-222, 226.
- BO : aucune démonstration ni exemple d'algorithme pour cette partie ; « les élèves doivent distinguer si un
  pourcentage exprime une proportion ou une évolution ».

## Inventaire (prod, publiés, 2026-12-13)

~45 modèles lus variation par variation (export dans le scratchpad) : 2de, 3e, 4e, Tle techno. **Chaque point a au
moins un modèle publié de 2de.** **Aucun Cours** (ni en 2de ni au collège) ; Méthodes : seulement des « quelles
écritures donnent… » à choix multiple (`723c3b0b` 4e, `8dbdf966`, `eb0a9cb2`, `2b2fe947`).
Laissés : `c7840c10` (ranger carrés et cubes → ch. 10), `51f08367` (fractions à 1), `ea999fe0` (démonstration
√(ab) ⩽ (a + b)/2 → ch. 7), indices base 100 (Tle techno), collège sauf la Préparation.

Publiés retenus **sans erreur prévue** sur une case d'écriture (`question:specs`, variations depuis 0) : `afbfa8c6`
(v0, v1), `5ffcde13`, `313ae1a2`, `52516a54` (case 2), `1d25a492` (v0 case 2, v1), `e12e58cb`, `d98aa53a`,
`2562438e`, `e05bb79b`, `de146ac1` (v0), `c4372fd8` (v0, v1), `1c443c35` (v0, v1), `2dec310f`, `36abc642` (v0 à v2),
`7a763528` (v0, v1), `bbd511cb`, `8b59ca4b` (v0, v1), `2ffa6d80` : **19 à compléter**. Écartés pour la même raison
quand d'autres variations les couvrent : v0 à v3 de `23751c95`, v0 à v2 de `5b3bef9f`, v0, v1 de `11f91d46` et de
`d8b9e814`.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-seconde-information-composition.py`](questions/series-seconde-information-composition.py)
(19 séries + 1 de Préparation, modèles × quantité, variations, à écrire, notes, questions). Page à cocher, une fiche
par modèle dans l'ordre des séries : https://claude.ai/artifact/1roV6Cqf36BwD9RWJ1zBBb (capacité `db`, page brute de
`page-a-cocher.ts` sur 36 modèles, regroupée par un script jetable du scratchpad).

| Partie      | Groupe                                              | Notion                               | Types                                    |
| ----------- | --------------------------------------------------- | ------------------------------------ | ---------------------------------------- |
| Proportions | Proportions et pourcentages                         | Pourcentages                         | Cours · Méthodes · Applications          |
| Proportions | Pourcentage de pourcentage                          | calculs de pourcentages              | Cours · Applications                     |
| Proportions | —                                                   | Pourcentages                         | Bilan (12)                               |
| Évolutions  | Comparer par une différence ou un rapport           | comparaison et encadrement           | Cours · Méthodes · Applications · Probl. |
| Évolutions  | Variation absolue, coefficient multiplicateur, taux | variations en pourcentage            | Cours · Méthodes · Applications · Probl. |
| Évolutions  | Évolutions successives et réciproque                | évolutions successives et réciproque | Cours · Méthodes · Applications          |
| Évolutions  | Répéter une évolution avec une boucle               | boucle bornée                        | Algorithmes                              |
| Évolutions  | —                                                   | Évolutions                           | Bilan (26)                               |

**14 modèles à écrire** : 4 cartes (proportion ; comparer deux nombres ; évolution d'une grandeur ; évolutions
successives et réciproque), 5 vrai/faux (proportions ; pourcentage de pourcentage ; comparer ; évolution ; évolutions
successives), 1 « proportion ou évolution ? », 4 Méthodes (que calcule-t-on ? ; différence ou rapport ? ; quel calcul
d'évolution ? ; quelle démarche pour des évolutions successives ?). Préparation : « Pourcentages et coefficient
multiplicateur (4e, 3e) » (5 questions).

### Questions posées à David

1. Emprunter `723c3b0b` (4e, « Reconnaître les calculs qui donnent p % de N », en Méthodes), `niveauxAcceptes: ["4"]` ?
   Recommandation : oui.
2. Bilan de la partie Évolutions sous « Évolutions » (le groupe « Comparer » est rangé sous Algèbre › Inégalités, sans
   nœud commun) ? Recommandation : oui.
3. Groupe « Proportions et pourcentages » rangé sous la notion « Pourcentages » (ses points sont sous trois nœuds sans
   nœud commun) ? Recommandation : oui.
4. Série Python « Répéter une évolution avec une boucle » dans la partie Évolutions (aucun bilan ne la reprend) ?
   Recommandation : oui.
5. Préparation : une série du collège, `niveauxPreparation: ["4", "3"]` ? Recommandation : oui.

## Journal

- 2026-12-13 : chapitre retrouvé, 21 points relevés, ~45 modèles lus ; découpage et composition publiés sur une seule
  page.
