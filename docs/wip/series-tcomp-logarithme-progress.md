# Chantier `series-tcomp-logarithme` — séries « Je vérifie que j'ai compris », Logarithme (Tle comp.)

## Reprendre ici

_Mis à jour le 2026-12-13, composition validée._

- **État** : composition et questions 1 à 5 validées par David (« je valide ») · **Prochaine action** : écrire la
  phase 0 du lot (15 neufs N1…N15 de la composition + erreurs prévues des 36 publiés), la proposer à David ·
  **En attente de David** : rien (la phase 0 n'est pas encore écrite) · **Pièges en cours** : aucun ·
  **Worktree / branche** : aucun (journal sur `main`) ; page à cocher https://claude.ai/artifact/LcMCQ8LMB4MUBoyU6vvASE.

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Résoudre quand l'inconnue est en exposant : le logarithme »**,
  `4d366932-a465-4c44-b969-b1fa00e60012`, grades `T_COMP`, `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée. Nom court du niveau : « Term Comp ».
- 15 points reliés : connaissances TCOMP-338 (limites), 224 (réciproque de exp), 225 (courbe), 226 (équation
  fonctionnelle), 227 (dérivée), 342 (ln u) ; capacités 236 (transformer), 238 (équation), 345 (inéquation), 239
  (seuil) ; démonstrations 240, 346, 241, 242 ; algorithme 244 (Briggs).
- Arbre : Fonctions > Logarithmes (réciproque de l'exponentielle, courbe, propriétés algébriques, équations et
  inéquations, dérivée) ; Fonctions > Limites de fonctions > limites usuelles ; Fonctions > Dérivation > fonctions
  composées ; Suites > Modèles d'évolution > seuil.
- BO : thème d'étude « Approche historique de la fonction logarithme », exemples d'algorithme Briggs et Brouncker
  (ln 2).

## Inventaire (prod, publiés, 2026-12-13)

47 candidats exportés (`export-question-templates.ts`, scratchpad) et lus variation par variation : les 33 modèles
publiés des nœuds du logarithme et des points du chapitre (tous niveaux), plus ceux que les chapitres 1 à 3 ont
renvoyés au ch. 4 (e49adb14, 723779c8, 7f13ca89, 50feeefd, ae42147e, 9b1aab7c, 66f033c1, f0a6ec4e, f8d3aff1,
4ee9a359) et les modèles à ln d'autres nœuds. **41 retenus** (dont 10 de 1re spé pour la Préparation), écartés
listés dans `ECARTES` (logarithme décimal de Tle techno, croissances comparées et xᵃ de Tle spé, ajustement : ch. 5…).

Manquent : toutes les cartes (définition, courbe, limites, propriétés, dérivées), toutes les Méthodes, un problème
de durée avant un seuil, un problème de seuil d'évolution à taux fixe, un problème d'optimisation avec ln.

**Erreurs prévues** (lecture des `expectedErrors` de l'export, variations retenues seulement) : **36 des 41 retenus**
n'en ont pas sur au moins une case — à compléter dans le lot : 14036c68 1a57c0a4 28ede1b8 2d8d1efd 2fdb4844 3eb2a96c
49e4a5eb 4ee9a359 50feeefd 6137a555 66f033c1 6a5e58da 6fe11613 7179a3b5 723779c8 74b103a8 7c8b341b 7f13ca89 86c59a05
8d478fb8 9ad36217 9b1aab7c 9de80159 a6b6db45 ae42147e b52763c5 baf6dc34 c24d21e1 d3301f2d d4c6df76 e36e6b45 e49adb14
e6b429b4 f1963ef2 f455700a ffd5c051. À confirmer par `question:specs` au lot.

Rangés sous un chapitre antérieur : 723779c8 (opérations sur les dérivées) et 7f13ca89 (variations et extremums),
de Tle spé et Tle comp. Recommandation : ne pas les déplacer (question 5).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-13)

Données : [`questions/series-tcomp-logarithme-composition.py`](questions/series-tcomp-logarithme-composition.py)
(29 séries + 1 de Préparation, modèles × quantité, variations retenues, à écrire N1…N15, notes, écartés). Page à
cocher, une fiche par modèle rangée par série : https://claude.ai/artifact/LcMCQ8LMB4MUBoyU6vvASE (capacité `db`).

| Partie              | Groupes (rangement) · types                                                                                                                                                                                  | Séries | À écrire |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------ | -------- |
| 1. La fonction ln   | Définition de ln (réciproque de l'exponentielle) C A · Courbe de ln (courbe) C A · Limites de ln (limites usuelles) C A · Bilan (11, notion Fonctions)                                                       | 7      | 4        |
| 2. Calculer avec ln | Propriétés de ln (propriétés algébriques) C M A Démo · Équations et inéquations avec ln M A P · Seuils (seuil) M A P · Calculer un logarithme (propriétés algébriques) Algo · Bilan (14, notion Logarithmes) | 13     | 7        |
| 3. Dériver, étudier | Dérivée de ln (dérivée) C A Démo · Dérivée de ln u (fonctions composées) M A Démo · Étudier une fonction avec ln (Logarithmes) M A P · Bilan (9, notion Fonctions)                                           | 10     | 4        |
| Préparation         | La fonction exponentielle (rappels de 1re) : `c24d21e1`, `e36e6b45`, `e6b429b4`, `6137a555`, `49e4a5eb`, `d4c6df76`, `3eb2a96c`, `6fe11613`, `7179a3b5`, `6a5e58da`                                          | 1      | 0        |

30 séries, 180 questions, **15 modèles à écrire** : cartes N1 (définition), N3 (courbe), N4 (limites), N5
(propriétés), N12 (dérivées) ; cours N2 (définition, choix) ; méthodes N6 (quelle propriété), N7 (résoudre, étapes),
N8 (inéquation : ln ou exp, sens), N10 (seuil qⁿ, étapes), N13 (quelle formule de dérivée), N14 (variations, étapes) ;
problèmes N9 (durée avant un seuil), N11 (seuil d'une évolution à taux fixe), N15 (optimiser avec ln).

Une série dépasse la dizaine : Équations et inéquations avec ln · Applications (11), qui porte deux points du BO.

### Questions posées à David

1. Série Algorithmes « Calculer un logarithme » : Briggs (TCOMP-244) et Brouncker (exemple du thème historique).
   Recommandation : oui.
2. `niveauxAcceptes: ["T_SPE"]` (86c59a05, 99326dee, 28ede1b8, 4ee9a359, f455700a, baf6dc34, 4f95bcc7).
   Recommandation : oui.
3. Préparation « La fonction exponentielle (rappels de 1re) », `niveauxPreparation: ["1_SPE"]`. Recommandation : oui.
4. Notion des bilans : parties 1 et 3 → « Fonctions » ; partie 2 → « Logarithmes » (les seuils sont rangés sous
   Suites). Recommandation : oui.
5. 723779c8 et 7f13ca89 restent rangés sous Dérivation. Recommandation : oui.

### Réponse de David (2026-12-13)

« je valide » : composition validée ; **1. oui** (série Algorithmes Briggs et Brouncker) ; **2. oui**
(`niveauxAcceptes: ["T_SPE"]`) ; **3. oui** (Préparation, `niveauxPreparation: ["1_SPE"]`) ; **4. oui** (bilans :
Fonctions, Logarithmes, Fonctions) ; **5. oui** (723779c8 et 7f13ca89 non déplacés).

## Journal

- 2026-12-13 : chapitre pris (premier non coché du journal d'année), inventaire, composition et page à cocher.
- 2026-12-13 : composition et questions 1 à 5 validées (« je valide ») ; phase 0 du lot à écrire.
