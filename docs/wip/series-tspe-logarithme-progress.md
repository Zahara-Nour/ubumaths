# Chantier `series-tspe-logarithme` — séries « Je vérifie que j'ai compris », Logarithme (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-13, composition proposée._

- **État** : découpage et composition proposés (validations 1 et 2 réunies), page à cocher publiée ·
  **Prochaine action** : après le « oui » de David, phase 0 du lot (3 neufs + erreurs prévues de 7 publiés) ·
  **En attente de David** : validation de la composition et réponses aux questions 1 à 5 · **Pièges en cours** :
  modèle de chapitre en `draft`, 0 chapitre lié · **Worktree / branche** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Ramener l'immense à l'échelle humaine : la fonction logarithme »**,
  `2012a7dd-eb5e-4dde-a42c-d2b23acc8e59`, grades `T_SPE`, `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée. Nom court du niveau : « Term Spé ».
- 21 points reliés : TSPE-303 (raisonner par équivalence) ; connaissances 438 (réciproque de exp), 439 (propriétés),
  440 et 593 (dérivée, variations), 441, 594, 442 (limites, courbe, lien avec exp), 443 (croissances comparées) ;
  capacités 444, 626 (transformer, ln et exp), 445, 595, 446, 596 (équations, inéquations), 447 (problèmes) ;
  démonstrations 448 (dérivée de ln), 449 (limite de x ln x en 0) ; algorithme 450 (Briggs) ;
  approfondissements 451 (x ↦ xᵃ), 452 ((1 + x/n)ⁿ).
- Arbre : Fonctions > Logarithmes (réciproque de l'exponentielle, courbe, propriétés algébriques, équations et
  inéquations, dérivée) ; Fonctions > Limites de fonctions (limites usuelles, croissances comparées) ;
  Fonctions > Dérivation > fonctions composées ; Logique > Raisonnements > par équivalence.
- Base : le chapitre Logarithme de Tle comp., fait le même jour (journal archivé
  `docs/archive/wip/series-tcomp-logarithme-progress.md`), dont les 15 modèles neufs `T_COMP` servent ici.

## Inventaire (prod, publiés, 2026-12-13)

Près de 70 publiés lus (nœuds du logarithme, points du chapitre, titres en ln, tous niveaux). **47 retenus** dans le bloc
(+ 8 de 1re spé en Préparation) ; écartés dans `ECARTES` du fichier de composition (logarithme décimal de Tle techno,
démonstrations de Tle comp. hors BO de spé, croissances comparées de exp du ch. 3, Brouncker du ch. 13, seuil
binomial du ch. 9…). Exporté dans le scratchpad (`export-question-templates.ts`).

Manquent, en croissances comparées seulement : une carte, une question de cours, une méthode.

**Sans erreur prévue** (`question:specs --template`, 55 modèles lus) — à compléter dans le lot : `2cef3442` (v1, v2),
`560effd0` (v1–v4), `8a28feb1` (v1, v3), `97309b20` (v1, v2), `f68e6a98` (v1), `043436d5` (v2), `2491dd75`
(v1–v3). Les autres retenus en ont déjà (complétés par les chantiers Tle comp. Logarithme et Tle spé Convexité).

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-tspe-logarithme-composition.py`](questions/series-tspe-logarithme-composition.py)
(séries, modèles × quantité, variations retenues, neufs N1–N3, notes, écartés). Page à cocher, une fiche par série :
https://claude.ai/artifact/TsUSqPNimGofoN8SZ5g32F (capacité `db`).

| Partie              | Groupes (rangement) · types                                                                                                                                                                                                            | Séries | À écrire |
| ------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. La fonction ln   | Définition de ln (réciproque de l'exponentielle) C A · Courbe de ln (courbe) C A · Limites de ln (limites usuelles) C A · Croissances comparées (croissances comparées) C M A Démo · Bilan (15, notion Fonctions)                      | 11     | 3        |
| 2. Calculer avec ln | Propriétés algébriques (propriétés algébriques) C M A · Équations et inéquations (équations et inéquations) M A P · Seuils (Logarithmes) M A P · Calculer un logarithme (propriétés algébriques) Algo · Bilan (15, notion Logarithmes) | 11     | 0        |
| 3. Dériver, étudier | Dérivée de ln (dérivée) C A Démo · Dérivée de ln u (fonctions composées) M A · Étudier une fonction avec ln (Logarithmes) M A P · Bilan (9, notion Fonctions) · Pour aller plus loin (Logarithmes) P, hors bilan                       | 10     | 0        |
| Préparation         | Calculer et résoudre avec l'exponentielle : `c24d21e1`, `e6b429b4`, `6137a555`, `49e4a5eb`, `d4c6df76`, `6fe11613`, `7179a3b5`, `6a5e58da` (1re spé)                                                                                   | 1      | 0        |

33 séries, 198 questions. **3 modèles à écrire** (`T_SPE`, TSPE-443) : N1 carte des croissances comparées de ln ;
N2 Cours, limite par croissances comparées (choix, 4 var.) ; N3 Méthode, « limite avec ln : quel outil ? »
(opérations, factoriser puis croissance comparée, croissance comparée, composition ; choix, 4 var.).

Séries au-delà de la dizaine : Définition de ln · Applications (11 : l'ensemble de définition, propre à la spé, a un
piège par variation) ; Équations et inéquations · Applications (11 : deux points du BO) ; bilans 1 et 2 (15).

Différences avec la Tle comp. : pas de démonstration de ln(ab), ln(1/a), (ln u)′ (hors BO de spé) ; ajout des
croissances comparées et de la limite de x ln x, de l'ensemble de définition, des limites par composition, du
raisonnement par équivalence, des transformations d'écritures exponentielles, des approfondissements xᵃ et
(1 + x/n)ⁿ ; Brouncker renvoyé au ch. 13 et le seuil binomial au ch. 9.

### Questions posées à David (recommandation : oui à chacune)

1. `niveauxAcceptes: ["T_COMP"]` pour 19 modèles de Tle comp. seule (dont les 15 neufs du jour), comme aux ch. 1, 3,
   5, 6 ?
2. Préparation « Calculer et résoudre avec l'exponentielle », `niveauxPreparation: ["1_SPE"]` ?
3. Groupe « Seuils » rangé sous « Logarithmes » (pas sous « seuil », branche Suites) : bilan de la partie 2 de notion
   « Logarithmes » ?
4. Écartés : Brouncker (ch. 13) et le seuil par la loi binomiale (ch. 9) ?
5. Groupe « Limites de ln » de notion « limites usuelles » (ses cartes, la Tle comp.), pas « courbe » où est rangé
   TSPE-441 ?

## Journal

- 2026-12-13 : chapitre pris (premier non coché du journal d'année), inventaire, composition et page à cocher.
