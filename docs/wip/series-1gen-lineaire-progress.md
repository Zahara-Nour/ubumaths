# Chantier `series-1gen-lineaire` — séries « Je vérifie que j'ai compris », la variation linéaire (1re générale)

## Reprendre ici

_Mis à jour le 2026-12-15, découpage et composition proposés._

- **État** : découpage et composition proposés sur une page à cocher · **Prochaine action** : à la validation, phase 0
  du lot (12 modèles neufs) et des erreurs prévues (21 modèles publiés) · **En attente de David** : les 4 questions
  ci-dessous · **Pièges en cours** : 0 chapitre de classe lié au modèle · **Worktree / branche** : aucun (journal
  sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Ajouter la même quantité : la variation linéaire »**, `33488b06-ef58-4d3c-9c89-6e6e63759c65`,
  grades `1_GEN`. Chapitres de classe liés : **0**. Aucune série rattachée. Nom court du niveau : « 1ère G ».
- 15 points reliés : 013 à 021, 048 à 051 (variation linéaire), 063, 064 (automatismes droites).
- Arbre : Suites › Suites arithmétiques (015, 018, 049) › définition (013), › terme général (014) ; Suites ›
  Généralités › représentation graphique (016, 019, 050) ; Fonctions affines › expression et droite (020, 051), ›
  coefficient directeur et ordonnée à l'origine (064) ; Géométrie repérée › équations de droites (063) ; Suites ›
  Modèles d'évolution (017, 048), › seuil (021).
- BO (`1_GEN.md`, « Variation linéaire ») : ni démonstration ni algorithme ; pas de somme de termes ; notation `u(n)`
  avant `u_n` ; fonctions affines « travail succinct », sens de variation mis en parallèle avec les suites ;
  situations : intérêts simples, motifs en T ou en croix, Celsius-Fahrenheit, offre et demande, impôt par morceaux,
  niveau des océans.

## Inventaire (prod, publiés, 2026-12-15)

Chaque point a au moins un modèle publié `1_GEN` (22 modèles). Les Cours et Méthodes viennent de 1re spé
(`series-1spe-suites`), de 1re techno, de 2de et de 3e. 55 modèles retenus, exportés et lus variation par variation
(scratchpad). Specs et tirages : tous verts (`question:specs --template`).

**Erreurs prévues absentes** (21 modèles retenus, à compléter dans le lot) : 7703e625, 7247dbb0, 337d31c3, 8ed02829,
a8b51d16, 74333045, 45da9678, c23840b6, 1315d326, 0af4bf32, 98c3f740, 8d4e5302, e17ce5be, 89594aa7, 05edc72b,
7d6cf480 (v3 seule), eb9517ed, bd27e002, 65e96f31 (v1), 373fc5b4, 103cf8d9. Détail des cases :
`question:specs`, seulement sur les variations retenues.

Manquent : le sens de variation d'une fonction affine en Cours, le discret et le continu, la croissance linéaire
sans géométrique, les Méthodes de modélisation et de seuil, les contextes du BO (Celsius-Fahrenheit, océans, offre
et demande), le seuil d'une fonction affine et en contexte.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-15)

Données : [`questions/series-1gen-lineaire-composition.py`](questions/series-1gen-lineaire-composition.py) (séries,
modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher par série :
https://claude.ai/artifact/TFHedX93xq3CwVAKQhGBgu (capacité `db`).

| Partie                               | Groupes · types                                                                                            | Séries | À écrire |
| ------------------------------------ | ---------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Suites arithmétiques              | Définition et sens de variation C M A · Terme de rang n C M A · Représentation des termes C A · Bilan (20) | 9      | 1        |
| 2. Fonctions affines                 | Droite d'une fonction affine C M A · Coefficient directeur C M A · Bilan (13)                              | 7      | 1        |
| 3. Modéliser une croissance linéaire | Reconnaître et modéliser C M P · Seuil M A P · Bilan (18)                                                  | 7      | 10       |
| Préparation                          | Fonctions affines et inéquations : 15ddcc75 · 9414e0a3 · 75439740 · ab668c94                               | 1      | 0        |

24 séries, 182 questions (script de la composition ; 4 cartes non comptées). **12 modèles à écrire** (`grades:
['1_GEN']`) : C1 sens de variation d'une fonction affine, C2 discret ou continu, C3 croissance linéaire vrai/faux,
M1 terme de rang donné, M2 suite ou fonction affine, M3 relevé linéaire, M4 seuil (étapes), A1 seuil d'une fonction
affine, P1 Celsius-Fahrenheit, P2 niveau des océans, P3 offre et demande, P4 seuil en contexte.

Écartés : sommes de termes (hors programme), démonstrations, algorithmes, les modèles qui parlent de taux constant ou
de géométrique (ch. 4), doublons.

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. `niveauxAcceptes` : `1_SPE`, `1_TECHNO`, `2`, `3` (Cours et Méthodes empruntés) ; Préparation
   `niveauxPreparation: ["3", "2"]` ? Recommandation : oui.
3. Erreurs prévues des 21 modèles publiés repris : les écrire dans ce chantier, avec une phase 0 à part ?
   Recommandation : oui.
4. L'impôt sur le revenu (fonction affine par morceaux, situation du BO) : écarté, ou une série « Pour aller plus
   loin » de la partie 3 ? Recommandation : écarté (situation, pas contenu exigible).

## Journal

- 2026-12-15 : chapitre retrouvé, 15 points, 55 modèles retenus exportés et lus ; composition et page publiées.
