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

_Mis à jour le 2026-11-30, phase 0 posée (aucune PR)._

- **État** : 24 fiches de phase 0 publiées sur une page à cocher (§ 4) · **Prochaine action** : lire les verdicts
  (`ArtifactData list verdicts`, les compter, croiser chaque fiche), puis worktree, migration des renvois et des 4
  points ⚙ (§ 3), gros lot · **En attente de David** : les verdicts de la page
  <https://claude.ai/artifact/Rwad6b7NVmKHH3iuJeDisL> · **Pièges en cours** : ne jamais écrire le nom de l'autre
  plateforme ; écritures en prod → David (`!`) ; vérifier en base les règles du tag (ADR 0020) avant la migration,
  R1 compris ; codes des points ⚙ et rangs d'affichage relevés en prod juste avant (précédent :
  `20261129104855_idees_2de_probabilites_points_automatismes`) ; réserver les 14 modèles publiés de P1 à P14 dans
  `idees-ailleurs-repartition.md` avant d'y toucher · **Worktree / branche** : aucun.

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

## 4. Phase 0 (2026-11-30)

Page à cocher : <https://claude.ai/artifact/Rwad6b7NVmKHH3iuJeDisL> (base `verdicts`, une entrée par fiche).
Modèles relus en prod avant les fiches : la rubrique « calcul littéral » de 2de (publiée le 2026-11-29) couvre
déjà une bonne part des 🟡 du relevé (c1c9cfc3 résistances en parallèle, ec690625 littéral pur, bb3b8e76
ax² = bx et (ax + b)² − c², ac9579d6 (x − c)² = k, 834c734f k − (ax + b), a5f9a809 n/(m − c/d), 9c51a729,
a1f649aa, f3665dda, 3c235b93) : ces idées ne reviennent pas.

- **Points ⚙ et modèles neufs** : N1 brouillon 23751c95 + 4 var. (moins de 1 %, décimal > 1 en fraction,
  sommes de fractions décimales ; tag 6-106 → ⚙ écritures) · N2 ordre de grandeur (4 var.) · N3 vraisemblance
  (3 var.) · N4 développer/factoriser de 1re (4 var., niveau 1_SPE) · N5 identités en calcul mental (3-058,
  niveau 3, 2 var.) · N6 conversions dans une grandeur quotient (4-052, niveau 4, 3 var.).
- **Rangement** : R1 ca1a1201 → ⚙ vraisemblance, 9f01ca57 → ⚙ ordre de grandeur (tous deux sur 2-254 aujourd'hui).
- **Variations de publiés** (27 sur 14 modèles) : P1 d8b9e814 (2), P2 9660771f (1), P3 51f08367 (2), P4 aece0612
  (1), P5 3e4a8f6c (1), P6 46b95c39 (1), P7 777c5d31 exposant littéral (4), P8 0369c9ac (1), P9 36a37542 (4),
  P10 34e569e7 (2), P11 ec690625 (3), P12 c1c9cfc3 (3), P13 bb3b8e76 (1), P14 0f673c27 (1 : réponse non unique
  devenue case choix à plusieurs bonnes réponses, aucun outil manquant).
- **Hors programme, sans point** : H1 énigmes de puissances (3), H2 raisonner sans tout résoudre (2), H3 somme
  d'inverses (2).
- Question d'accès : personne ne gagne d'accès.
