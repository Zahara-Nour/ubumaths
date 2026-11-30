# Chantier « automatismes-lycee-calcul » — automatismes officiels du lycée, bloc « calcul numérique et algébrique »

> Premier bloc de la couverture des **automatismes officiels** de 2de, 1re et Tle (dernier pan des programmes
> du lycée à couvrir en modèles). Démarches : [couvrir-un-niveau.md](../pratiques/couvrir-un-niveau.md) (skill
> `couvrir-niveau`, les besoins) et skill `idees-rubrique` (idées reprises d'ailleurs, rubrique « Calcul numérique
> et algébrique » des automatismes de 1re, réservée le 2026-11-30 dans
> [idees-ailleurs-repartition.md](idees-ailleurs-repartition.md)). Règles des automatismes : ADR 0020 (point ⚙),
> [arbre-des-notions.md](../systeme/programmes/arbre-des-notions.md). Bornes : `docs/systeme/programmes/bornes/lycee/`
> (2de, 1spe ; l1s-7 « activité mentale »). BO : `src/lib/server/programmes/transcriptions/{2,1_SPE}.md`
> § Automatismes.

## Reprendre ici

_Mis à jour le 2026-11-30, relevé fait et questions de structure tranchées (aucune PR)._

- **État** : cadrage (§ 1) et structure (§ 3) tranchés par David ; relevé écrit (§ 2) · **Prochaine action** :
  phase 0 = une fiche par idée du relevé (point, sous-notion, variations, plages, forme de réponse), page à cocher
  (artefact `db`) ; puis worktree, migration des renvois et des 4 points ⚙ (§ 3), gros lot · **En attente de
  David** : rien · **Pièges en cours** : ne jamais écrire le nom de l'autre plateforme ; écritures en prod → David
  (`!`) ; vérifier en base les règles du tag (ADR 0020) avant la migration ; codes des points ⚙ et rangs
  d'affichage relevés en prod juste avant (précédent : `20261129104855_idees_2de_probabilites_points_automatismes`)
  · **Worktree / branche** : aucun.

## 1. Cadrage (David, 2026-11-30)

Mesure en prod (MCP, lecture seule, 2026-11-30) : **toutes** les références d'automatismes du lycée ont déjà au
moins un modèle publié (2 : 102/102 ; 1_SPE : 159/159 ; T_SPE : 170/170 ; T_COMP : 163/163 ; seul trou :
1TECHNO-012, référencé par T_TECHNO). Environ deux sur trois n'en ont qu'un (1_SPE : 110/159), souvent écrit pour
le collège. Le critère « point sans modèle » ne trouve donc rien : on travaille **ligne du BO par ligne**.

- **Unité de travail** : un bloc du BO (calcul numérique et algébrique, proportions, évolutions, fonctions et
  représentations, géométrie, statistiques, probabilités), **traité d'un coup pour 2de, 1re et Tle** (la 1re reprend
  la liste de 2de, décision C16 ; T_SPE et T_COMP reprennent celle de 1re spé, décision A1). Une session par bloc
  possible. Le techno (1_TECHNO, T_TECHNO) en dernier, sur ses différences seules (« activité mentale » = modalité,
  l1t-3).
- **Verdicts d'une ligne** : ✅ le renvoi suffit (modèles du point antérieur, ou modèle neuf du niveau de ce point,
  dans ses bornes) · ⚙ **point neuf** dans le programme qui contient la ligne (2de si elle y est, sinon 1re), quand
  la ligne demande plus que le point antérieur : **texte différent, ou difficulté plus grande** (dans les bornes du
  lycée et les limites du calcul mental, l1s-7) ; on cherche d'abord un point antérieur à scinder ; le renvoi au
  point de collège reste · **hors programme** : modèle sans point qui pousse plus loin, surtout pour les meilleurs
  élèves, à proposer sans hésiter · rien.
- **Niveaux des modèles** : **un seul niveau par modèle** (sauf tags de niveaux différents) : celui de son point, ou
  celui de la classe visée s'il est hors programme. Les niveaux suivants passent par les renvois des listes
  d'automatismes, jamais par des niveaux ajoutés. Modèles de collège réutilisés : inchangés.
- **Cahier de texte** : il ne montre ni les automatismes d'une classe ni leurs modèles → `outils-manquants.md`
  n° 108, chantier à part ; les modèles n'en dépendent pas.
- **Fiches d'automatismes** (séries figées, chantier `automatismes-1spe`) : hors de ce chantier ; un bloc publié est
  signalé à David, qui décide de sa fiche.

## 2. Relevé

Fait le 2026-11-30 : [automatismes-lycee-calcul-releve.md](automatismes-lycee-calcul-releve.md) (12 lignes de 2de,
2 de 1re ; 127 exercices de l'autre plateforme lus par 4 agents, verdicts relus).

Questions de structure posées à David avant les fiches :

- **Q1** : ajouter des renvois des lignes d'automatismes vers des points de 2de existants (2-260, 2-270, 2-262,
  2-272, 2-264, 2-425, 2-266) et vers 3-013 (double distributivité) ?
- **Q2** : points ⚙ proposés : L4 écritures (2de), L5 ordre de grandeur (2de), L9 développer au niveau de la 1re
  (1re) ; L6 vraisemblance : renvoi à 5-001, point ⚙ ou transversal ? Exposant littéral (L3) : 2-260 ou ⚙ de 1re ?
- **Q3** : taille du premier lot.

## 3. Structure tranchée (David, 2026-11-30, « je valide tout »)

- **Q1 — renvois ajoutés** (migration additive) des lignes d'automatismes vers des points existants : 2-260, 2-270
  (puissances), 2-262 (calcul littéral), 2-272 (fractions), 2-264, 2-425 (comparer), 2-266 (inéquation), 3-013
  (double distributivité, ligne « développer »). Pour les listes 1_SPE, T_SPE, T_COMP : renvoi vers un point
  antérieur ; pour la liste 2 : auto-référence (précédent C13). Question d'accès : personne ne lit rien de neuf
  (tranchée avec Q1).
- **Q2 — points ⚙** (texte de la ligne du BO, rubrique « Automatismes > Calcul numérique et algébrique ») :
  - 2de : « Passer d'une écriture d'un nombre à une autre » (pourcentages < 1 %, décimaux > 1, écriture
    scientifique ; porte le brouillon `23751c95`) ; « Estimer un ordre de grandeur » (puissances de 10,
    pourcentages) ; « S'assurer de la vraisemblance, de la cohérence d'un résultat » (placer la virgule par
    estimation, grandeur ou unité vraisemblable, résultat incohérent ; pas 5-001, hors de ses bornes) ;
  - 1re : « Développer, factoriser, réduire une expression algébrique simple » au niveau de la 1re (forme
    canonique développée, A² − B² de binômes, facteur commun non apparent).
  - Repris par les listes suivantes comme 2-497 (1_SPE, 1_GEN, 1_TECHNO, T_SPE, T_COMP selon les listes qui
    contiennent la ligne : à relever dans les BO).
- **Exposant littéral** : sur 2-270 (décision l2-6 : toutes les règles) pour les calculs directs ((3ⁿ)², 2ⁿ + 2ⁿ) ;
  énigmes (4ⁿ + 4ⁿ = 2¹³, (−1)ⁿ⁺³) hors programme, sans point.
- **Q3 — un seul gros lot** pour tout le bloc (environ 15 modèles neufs, une dizaine de modèles publiés complétés).
