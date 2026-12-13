# Chantier `series-tcomp-continuite` — séries « Je vérifie que j'ai compris », Continuité et variations (Tle comp.)

## Reprendre ici

_Mis à jour le 2026-12-13, avant la première PR._

- **État** : découpage et composition proposés (validations 1 et 2 réunies), page à cocher publiée ·
  **Prochaine action** : réponse de David aux 3 questions ci-dessous, puis phase 0 du lot (13 modèles) ·
  **En attente de David** : validation de la composition et des questions 1 à 3 · **Pièges en cours** : ln
  n'est vu qu'au ch. 4 (variations à écarter, cf. question 1) · **Worktree / branche** : aucun (journal sur
  `main`) ; worktree `../ubumaths-wt-series-tcomp-continuite` au premier fichier hors `docs/`.

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Résoudre f(x) = k sans formule : continuité et variations »**,
  `d6391a1e-2620-49c9-8f44-c81f635d71cd`, grades `T_COMP`, `draft`. Chapitres de classe liés : **0**. Aucune
  série rattachée. Nom court du niveau : « Term Comp ».
- 30 points reliés : connaissances TCOMP-333, 219, 220, 221, 334, 335, 336, 337, 222, 339, 223, 340, 341, 228,
  343 ; capacités 229, 230, 231, 378, 232, 233, 234, 235, 379, 237, 344 ; démonstration 347 ; algorithmes 243,
  348, 349. BO : continuité et limites en **approche intuitive**, opérations admises, comparaison et composition
  « en contexte » seulement ; réciproque illustrée par carré, racine, exp, ln. **ln est au ch. 4** (répartition
  du journal d'année) : tout modèle qui le demande est écarté ici.
- Arbre : Limites de fonctions (limites usuelles, asymptotes, opérations, limite en un point) ; Continuité
  (continuité en un point, valeurs intermédiaires, encadrement d'une solution, fonction réciproque) ; Dérivation
  (fonctions composées, opérations, variations et extremums) ; Fonction exponentielle (propriétés algébriques,
  équations et inéquations) ; Généralités (variations, TCOMP-232).

## Inventaire (prod, publiés, 2026-12-13)

Chaque point a au moins un modèle publié (43 modèles tagués, 82 candidats lus variation par variation, Tle comp.,
Tle spé et 1re spé). Manquent : cours des asymptotes et des dérivées de composées, presque toutes les Méthodes
propres au chapitre, un tableau de variation complet sans ln ni croissances comparées, des équations et
inéquations exponentielles qui passent par l'équation fonctionnelle (celles de Tle demandent ln).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-13)

Données : [`questions/series-tcomp-continuite-composition.py`](questions/series-tcomp-continuite-composition.py)
(37 séries + 1 de Préparation, modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher,
une fiche par modèle rangée par série : https://claude.ai/artifact/2weK5MGxUT5N9oejBmaEAd (capacité `db`).

| Partie                                  | Groupes (rangement)                                                                                                                                                                                                                        | Séries | À écrire |
| --------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------ | -------- |
| 1. Limites de fonctions                 | Limites des fonctions de référence (limites usuelles) C A · Limites et asymptotes (Limites de fonctions) C A · Calculer des limites (Limites de fonctions) C M A P · Bilan (16)                                                            | 9      | 3        |
| 2. Continuité et valeurs intermédiaires | Continuité (continuité en un point) C A · Théorème des valeurs intermédiaires C M A P · Exploiter le tableau de variation (Fonctions) M A · Encadrer une solution M A Algo · Fonction réciproque C A · Bilan (29, notion Fonctions)        | 15     | 3        |
| 3. Dérivées et exponentielle            | Dériver une composée C M A Démo · Étudier une fonction (variations et extremums) C M A · Équation fonctionnelle de l'exponentielle (propriétés algébriques) C M A · Équations et inéquations avec exp C M A · Bilan (27, notion Fonctions) | 14     | 7        |
| Préparation                             | Dérivées et variations (rappels de 1re) : `74d77343` ×3, `8997f7c6` ×2, `17f64f63` ×2, `2b382069` ×2, `83b1f614`                                                                                                                           | 1      | 0        |

38 séries, **13 modèles à écrire** : cours des asymptotes (carte + vrai/faux), méthode « calculer une limite »,
méthodes f(x) ⩽ k et « balayage, dichotomie ou Newton », carte de la réciproque, cours des composées (carte +
vrai/faux), méthode « quelle formule », tableau de variation complet, méthode et deux applications des
équations et inéquations exponentielles par l'équation fonctionnelle.

### Questions posées à David

1. **Variations retenues** dans une ligne de série : le schéma de l'appli les accepte (`variations`), mais
   `versLigneSerie` (`scripts/lib/serie-fichier.ts`) ne les transmet pas. Une petite PR d'outil (la ligne et son
   test) permet d'écarter x − cos x (`bb7dc033`), eˣ − x en +∞ (`b838be78`) et (ln x + a)² (`9eec2c3e`).
   Recommandation : oui. Sinon : retirer ces trois modèles et écrire un « dériver u² » sans ln (14 à écrire).
2. `niveauxAcceptes: ["1_SPE", "T_SPE"]` ? Recommandation : oui.
3. Préparation « Dérivées et variations (rappels de 1re) », 10 questions, `niveauxPreparation: ["1_SPE"]` ?
   Recommandation : oui.

## Journal

- 2026-12-13 : chapitre pris (premier non coché du journal d'année), inventaire, composition et page à cocher.
