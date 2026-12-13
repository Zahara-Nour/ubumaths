# Chantier `series-seconde-fonctions` — séries « Je vérifie que j'ai compris », Notion de fonction (2de)

## Reprendre ici

_Mis à jour le 2026-12-13, avant toute PR._

- **État** : découpage et composition proposés sur une seule page (validations 1 et 2) · **Prochaine action** :
  attendre la réponse de David aux 4 questions, puis phase 0 du lot des 16 modèles · **En attente de David** :
  validation de la page https://claude.ai/artifact/Tzt7LVrQUuUuE9uf7wo7W1 · **Pièges en cours** : modèle de
  chapitre en `draft`, 0 chapitre lié · **Worktree / branche** : aucun (ouvert au premier fichier hors `docs/`).

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Décrire une dépendance : la notion de fonction »**, `cba078c0-df82-4a8c-bc3f-8be528108081`,
  grades `2`, statut `draft`. Chapitres de classe liés : **0**. Aucune série rattachée.
- 19 points reliés (ADR 0055) : Représentation des fonctions 2-325, 326, 327, 331, 447, 495, 336, 448, 338, 452,
  453, 454 ; produit cartésien 2-205 ; algorithmique (fonctions Python) 2-229, 231, 416, 232 ; automatismes 2-491, 492. Aucune démonstration, aucun approfondissement.
- Arbre : notion « Généralités sur les fonctions » (sous-notions images et antécédents, ensemble de définition,
  appartenance à une courbe, équations et inéquations f(x) = k) ; « Fonctions Python » (Algorithmique) ; « produit
  cartésien » (Ensembles).

## Inventaire (prod, publiés, 2026-12-13)

22 modèles de 2de touchent ces points ou ces sous-notions, lus variation par variation, plus 13 du collège sous
« Généralités sur les fonctions » (3e, 4e, 5e). Aucun modèle de cours en 2de, aucune Méthode. **Aucun modèle** pour
2-452 et 2-454 (résoudre à l'aide d'un outil numérique). `af6aa5ef` (f(n + 1)) n'a pas de point.
Écartés vers d'autres chapitres : `2a249385`, `d86c9577` (f(x) = k par une fonction de référence), `1be27ddc`,
`5eec6d7d` (familles de courbes) → ch. 10 ; `4ce02817`, `f77e86cf` (Python moyenne, écart type) → ch. 9.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-seconde-fonctions-composition.py`](questions/series-seconde-fonctions-composition.py)
(15 séries + 2 de Préparation, modèles × quantité, à écrire, notes, écartés, questions). Page à cocher, une fiche
par série : https://claude.ai/artifact/Tzt7LVrQUuUuE9uf7wo7W1 (capacité `db`, page brute de `page-a-cocher.ts` sur
25 modèles, regroupée par série par un script jetable du scratchpad).

| Partie                            | Groupe                     | Notion                            | Types                           |
| --------------------------------- | -------------------------- | --------------------------------- | ------------------------------- |
| Fonction et courbe représentative | Images et antécédents      | images et antécédents             | Cours · Méthodes · Applications |
| Fonction et courbe représentative | Ensemble de définition     | ensemble de définition            | Cours · Applications            |
| Fonction et courbe représentative | Courbe représentative      | appartenance à une courbe         | Cours · Méthodes · Applications |
| Fonction et courbe représentative | Fonctions en Python        | Fonctions Python                  | Algorithmes                     |
| Fonction et courbe représentative | —                          | Généralités sur les fonctions     | Bilan (Q3)                      |
| Résoudre graphiquement, modéliser | Équations et inéquations   | équations et inéquations f(x) = k | Cours · Méthodes · Applications |
| Résoudre graphiquement, modéliser | Modéliser par une fonction | Généralités sur les fonctions     | Problèmes                       |
| Résoudre graphiquement, modéliser | —                          | Généralités sur les fonctions     | Bilan                           |

15 séries, ~103 questions (bilans compris), **16 modèles à écrire** : Cours (7 : 4 cartes, 3 vrai/faux), Méthodes (5 : image ou antécédent, sur un graphique et avec une formule ; quel calcul pour un point de la
courbe ; graphique / algébrique / outil numérique ; quelle partie lire pour f(x) < g(x)), Applications (2 : outil
numérique, 2-452 et 2-454), Problèmes (2 : grandeur en fonction du temps ; aire en fonction d'une longueur).
Préparation : « Image et antécédent » (3e) et « Formules et grandeurs » (5e, 4e), 5 questions chacune.

### Questions posées à David

1. Écarter vers le chapitre 10 les quatre modèles de fonctions de référence ? Recommandation : oui.
2. Emprunter deux modèles de 3e (`6897aa8b` en Cours, `7c7b7593` en Applications), `niveauxAcceptes: ["3"]` ?
   Recommandation : oui.
3. Bilan de la partie 1 rangé sous « Généralités sur les fonctions » (groupe Python rangé en Algorithmique, bilan
   sans programme) ? Recommandation : oui.
4. Préparation : deux séries du collège, `niveauxPreparation: ["5", "4", "3"]` ? Recommandation : oui.

## Journal

- 2026-12-13 : chapitre retrouvé, 19 points relevés, 22 modèles de 2de et 13 du collège lus ; découpage et
  composition publiés sur une seule page.
