# Chantier `series-seconde-reels` — séries « Je vérifie que j'ai compris », Nombres réels (2de)

## Reprendre ici

_Mis à jour le 2026-12-12, découpage et composition proposés._

- **État** : découpage et composition proposés sur une seule page (validations 1 et 2 réunies) · **Prochaine
  action** : après la validation, phase 0 du lot des 19 modèles · **En attente de David** : verdicts de la page
  à cocher et réponses aux 3 questions · **Pièges en cours** : modèle de chapitre en `draft`, 0 chapitre de classe
  lié · **Worktree / branche** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-12)

- Modèle de chapitre **« Situer et encadrer un nombre : les nombres réels »**, `ce0c5746-a661-42fa-9cd2-9e5f38aaec5e`,
  grades `2`, statut `draft`. Chapitres de classe liés : **0**. Aucune série rattachée.
- 33 points reliés (ADR 0055) : Nombres réels 2-243 à 259, 420 à 422 (dont démonstrations 255, 256 ; algorithme
  257 ; approfondissements 258, 259) ; vocabulaire ensembliste 2-201, 403, 202, 404, 405, 203, 204, 407 ; logique
  2-210, 408, 217 ; automatismes 2-502, 503.
- Arbre : branche « Ensembles » (notion « Ensembles de nombres » : appartenance et inclusion, intervalles, ℕ ℤ 𝔻 ℚ ℝ,
  nombres irrationnels ; notion « Opérations sur les ensembles ») ; « Fonction valeur absolue » (définition et
  distance, équations et inéquations) ; « Décimaux : numération » (encadrement, arrondis et ordres de grandeur) ;
  Logique (et, ou, non ; par l'absurde) ; Algorithmique (boucle bornée, pour 2-257).

## Inventaire (prod, publiés, 2026-12-12)

Chaque point a 1 à 5 modèles publiés de 2de : 54 modèles lus variation par variation (export dans le scratchpad).
Aucun modèle de cours (cartes, définitions de 𝔻 et ℚ, notations d'intervalles, encadrement, chiffres
significatifs), aucune Méthode. Deux modèles sans point : `37b3a637` (|x − a| > r), `896125d8` (plusieurs valeurs
absolues). Alerte de la page brute : `3b0a04c0` (placer un réel) a des graduations à 11-15 px sur téléphone.
Préparation : modèles publiés de 5e (droite graduée, comparer), 4e (racines carrées, rationnel), 3e (inéquations).

## Découpage et composition (validations 1 et 2, proposées le 2026-12-12)

Données : [`questions/series-seconde-reels-composition.py`](questions/series-seconde-reels-composition.py)
(23 séries + 3 de Préparation, modèles × quantité, à écrire, notes, écartés). Page à cocher, une fiche par série :
https://claude.ai/artifact/RjhaECxJjUkBaCr9E281sM (capacité `db`, page brute de `page-a-cocher.ts` sur 57 modèles,
regroupée par série par un script jetable du scratchpad).

| Partie                                   | Groupe                         | Notion                         | Types                                       |
| ---------------------------------------- | ------------------------------ | ------------------------------ | ------------------------------------------- |
| Ensembles de nombres                     | Ensembles et symboles          | Ensembles (branche)            | Cours · Applications                        |
| Ensembles de nombres                     | ℕ, ℤ, 𝔻, ℚ, ℝ                  | Ensembles de nombres           | Cours · Applications                        |
| Ensembles de nombres                     | Démonstrations du cours        | nombres irrationnels           | Démonstrations                              |
| Ensembles de nombres                     | —                              | Ensembles (branche)            | Bilan                                       |
| Ensembles de nombres                     | Pour aller plus loin           | ℕ, ℤ, 𝔻, ℚ, ℝ                  | Applications (hors bilan)                   |
| Droite numérique, intervalles, val. abs. | Droite numérique               | ℕ, ℤ, 𝔻, ℚ, ℝ                  | Applications                                |
| Droite numérique, intervalles, val. abs. | Intervalles                    | intervalles                    | Cours · Applications                        |
| Droite numérique, intervalles, val. abs. | « Et », « ou » et intervalles  | et, ou, non                    | Applications                                |
| Droite numérique, intervalles, val. abs. | Valeur absolue et distance     | Fonction valeur absolue        | Cours · Méthodes · Applications             |
| Droite numérique, intervalles, val. abs. | —                              | Ensembles de nombres (Q3)      | Bilan                                       |
| Encadrer, arrondir, estimer              | Encadrements décimaux          | encadrement                    | Cours · Applications                        |
| Encadrer, arrondir, estimer              | Encadrer √2 par balayage       | encadrement                    | Algorithmes                                 |
| Encadrer, arrondir, estimer              | arrondis et ordres de grandeur | arrondis et ordres de grandeur | Cours · Méthodes · Applications · Problèmes |
| Encadrer, arrondir, estimer              | —                              | Décimaux : numération          | Bilan                                       |

23 séries, ~134 questions de l'existant (bilans compris), **19 modèles à écrire** : Cours (cartes et choix, 13),
Méthodes (4 : valeur absolue → distance → intervalle ; chiffres significatifs à garder, contrôler un résultat),
Problèmes (2 : arrondi adapté en géométrie, en physique). Écartés : |expression littérale| (hors programme), les
modèles de la fonction valeur absolue (ch. 10), deux doublons, entiers (ch. 3), boucles (ch. 5).

### Questions posées à David

1. Préparation : trois séries du collège (droite graduée et comparaison, 5e ; racines carrées et rationnels, 4e ;
   inéquations, 3e), `niveauxPreparation: ["5", "4", "3"]` ? Recommandation : oui.
2. Démonstrations : ouvrir la série par `d9a627e4` « Raisonner par l'absurde » ×2 (point 2-217 ; sinon dans aucune
   série) ? Recommandation : oui.
3. Bilan de la partie 2 (groupes dans trois branches, sans nœud commun) rangé sous « Ensembles de nombres » ?
   Recommandation : oui.

## Journal

- 2026-12-12 : chapitre retrouvé, 33 points relevés, 54 modèles de 2de et 11 du collège exportés et lus ;
  découpage et composition publiés sur une seule page.
