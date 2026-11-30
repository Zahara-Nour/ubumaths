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

_Mis à jour le 2026-11-30, relevé fait (aucune PR)._

- **État** : cadrage tranché par David (§ 1) ; rubrique réservée ; relevé écrit (§ 2) · **Prochaine action** :
  phase 0 (fiches par idée, page à cocher) une fois tranchées les questions de structure du § 2 · **En attente de
  David** : questions Q1 à Q3 du § 2 · **Pièges en cours** : ne jamais
  écrire le nom de l'autre plateforme ; écritures en prod → David (`!`) · **Worktree / branche** : aucun (relevé en
  lecture seule, sur `main`).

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
