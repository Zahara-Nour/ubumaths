# Chantier « automatismes-lycee-probabilites » — automatismes officiels du lycée, bloc « probabilités »

> Septième bloc de la couverture des automatismes officiels de 2de, 1re et Tle, sur le modèle du bloc du calcul
> ([journal archivé](../archive/wip/automatismes-lycee-calcul/automatismes-lycee-calcul-progress.md)) et du bloc
> des statistiques ([journal archivé](../archive/wip/automatismes-lycee-statistiques/automatismes-lycee-statistiques-progress.md)).
> Skill `automatismes` ; idées reprises d'ailleurs : rubrique « Probabilités » des automatismes de 1re (codes
> `1A-P`, 27 exercices), réservée le 2026-12-02 dans [idees-ailleurs-repartition.md](idees-ailleurs-repartition.md).

## Reprendre ici

_Mis à jour le 2026-12-02, phase 0 envoyée._

- **État** : relevé fait, structure tranchée (§ 3), fiches publiées (§ 4) · **Prochaine action** : lire les
  verdicts de la page à cocher, puis PR de référentiel (renvois S1 à S3) · **En attente de David** : verdicts de
  la phase 0 · **Pièges en cours** : aucun · **Worktree / branche** :
  `../ubumaths-wt-automatismes-lycee-probabilites`, `docs/automatismes-lycee-probabilites`.

## 1. Cadrage

Celui des automatismes du lycée, déjà tranché : [couvrir-un-niveau.md § 3, « Automatismes du
lycée »](../pratiques/couvrir-un-niveau.md) (2de, 1re et Tle d'un coup ; ligne du BO par ligne ; verdicts ✅
renvoi / ⚙ point neuf / hors programme / rien ; un seul niveau par modèle ; un seul gros lot ; fiche
d'automatismes hors chantier). Rien n'est recopié ici.

## 2. Relevé

Fait le 2026-12-02 : [automatismes-lycee-probabilites-releve.md](automatismes-lycee-probabilites-releve.md). Six
lignes (quatre en 2de, deux en 1re), toutes renvoyées et couvertes ; 9 exercices couverts, 17 cas en plus
(variations de 13 publiés), aucun modèle neuf, aucun hors programme, aucun point ⚙. À essayer : diagramme de
Venn (P06-3, bloc `figure`) et réponse ouverte « fraction de dénominateur d dans ]0 ; 1[ » (P01-3). Trois
renvois possibles : 1SPE-340, 4-049, 2-390 (et 2-383).

## 3. Structure tranchée (David, 2026-12-02)

- **S1 — probabilités totales** : 1SPE-340 ajouté aux listes 1_SPE, T_SPE, T_COMP (pas 1_GEN : le BO ne le met
  qu'en 1re spé, « pas un attendu » en 2de, `2.md` l. 663).
- **S2 — deux épreuves** : 4-049 ajouté aux six listes (2, 1_SPE, 1_GEN, 1_TECHNO, T_SPE, T_COMP).
- **S3 — harmonisation** : 2-390 (notation $P_A(B)$) et 2-383 (tableau croisé d'effectifs), présents dans 1_GEN
  seulement, ajoutés à 1_SPE, 1_TECHNO, T_SPE, T_COMP.
- Aucun point ⚙, aucun modèle neuf, rien hors programme.

## 4. Phase 0 (2026-12-02)

Page à cocher : <https://claude.ai/artifact/9TjJ4cmusghWgbYp8PrqGp> (base `verdicts`, une entrée par fiche) ;
copie : [automatismes-lycee-probabilites-fiches.md](automatismes-lycee-probabilites-fiches.md), générée avec la
page par `questions/automatismes-lycee-probabilites-fiches.py` (gabarit : page de la phase 0 des statistiques).
P1 à P10 : 17 variations de 12 modèles publiés · O1 diagramme de Venn (variation de `289a085b`, si le bloc
`figure` le dessine, sinon outil manquant) · R rien. P01-3 se juge par nos règles (`ensemble` + `rulesSuffice`) :
pas d'outil manquant. Question d'accès : personne ne gagne d'accès (listes = contenu du BO, déjà lisibles par tous).

Verdict de David : en attente.
