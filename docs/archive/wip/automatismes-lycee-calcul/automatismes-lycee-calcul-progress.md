# Chantier « automatismes-lycee-calcul » — automatismes officiels du lycée, bloc « calcul numérique et algébrique »

> Premier bloc de la couverture des **automatismes officiels** de 2de, 1re et Tle (dernier pan des programmes
> du lycée à couvrir en modèles). Démarches : [couvrir-un-niveau.md](../../../pratiques/couvrir-un-niveau.md) (skill
> `couvrir-niveau`, les besoins) et skill `idees-rubrique` (idées reprises d'ailleurs, rubrique « Calcul numérique
> et algébrique » des automatismes de 1re, réservée le 2026-11-30 dans
> [idees-ailleurs-repartition.md](../../../wip/idees-ailleurs-repartition.md)). Règles des automatismes : ADR 0020 (point ⚙),
> [arbre-des-notions.md](../../../systeme/programmes/arbre-des-notions.md). Bornes : `docs/systeme/programmes/bornes/lycee/`
> (2de, 1spe ; l1s-7 « activité mentale »). BO : `src/lib/server/programmes/transcriptions/{2,1_SPE}.md`
> § Automatismes.

## Reprendre ici

_Mis à jour le 2026-11-30, chantier clos._

- **État** : bloc « calcul numérique et algébrique » **publié** : 9 modèles neufs validés par David et publiés,
  27 variations sur 14 publiés, R1 et retags en prod (#3458, #3465, #3473) ; cadrage versé dans
  `docs/pratiques/couvrir-un-niveau.md` § 3 ; journal archivé · **Prochaine action** : aucune · **En attente de
  David** : rien (pas de fiche d'automatismes pour ce bloc) · **Worktree / branche** : aucun.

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
- **Verdict (David, 2026-11-30, « je valide »)** : les 24 fiches telles qu'écrites (page restée vide). Les 14
  modèles publiés de P1 à P14 sont réservés dans `idees-ailleurs-repartition.md`.

## 5. PR de référentiel (2026-11-30)

- Migration `20261130101520_automatismes_lycee_calcul_points_et_renvois` :
  - 2-501 écritures (notion « Décimaux : numération »), 2-502 ordre de grandeur et 2-503 vraisemblance (sous-notion
    « arrondis et ordres de grandeur »), rangs 52 à 54 de la 2de (les suivants descendent de trois) ;
  - 1SPE-438 « développer, factoriser, réduire » (notion « Algèbre > Calcul littéral »), rang 13 de la 1re spé,
    avant 1SPE-432 (les suivants descendent d'un rang) ;
  - références : 2-501 et 2-502 sur 2, 1_SPE, 1_GEN, 1_TECHNO, T_SPE, T_COMP, T_TECHNO (le BO de T_TECHNO a la
    puce) ; 2-503 sans T_TECHNO ; 1SPE-438 sur 1_SPE, T_SPE, T_COMP (comme 1SPE-251 : en prod, aucune liste ne
    vise un point d'un autre programme de 1re, donc rien pour 1_GEN et 1_TECHNO) ;
  - renvois (Q1) : mêmes listes que les renvois déjà posés sur la puce (2-264, 2-425, 2-262, 2-266 : six listes ;
    2-272, 2-260, 2-270, 3-013 : sept, T_TECHNO compris).
- Test `automatismes-lycee-calcul-points-et-renvois.test.ts` (19 cas) ; vu rouge en retirant les renvois
  T_TECHNO de la migration. Migration inscrite dans `later-migrations.ts` ; les tests des points 2-496 et 2-497
  défont d'abord ses rangs. Fixtures des sept seeds de lycée mises à jour par script.
- Bornes des quatre points dans `bornes/lycee/2de.*` et `1spe.*`.
- Revues : `security-auditor` sans finding bloquant ni moyen (personne ne gagne d'accès : tables déjà lues en
  entier par anon et authenticated ; les six tables qui visent un point sont gardées au rollback) ;
  `code-reviewer` sans bloquant. Suites données : garde des rangs au rollback, filtre `archived_at` retiré du
  rollback, compte global des autres références et cas « Décimaux : numération » archivée dans le test. Laissé :
  le rollback efface toutes les références des huit points pour ces listes (sûr tant que la garde de l'aller
  exige qu'il n'y en ait aucune avant) ; `points-lycee.csv` est un export figé (2-496 n'y est pas non plus).
- #3458 mergée le 2026-11-30 ; `db:migrate` le même jour (seule migration en attente), vérifié en prod : rangs
  2-501 à 2-503 = 52 à 54, 1SPE-438 = 13, 23 références des points neufs.

## 6. Point « développer » de 1re générale (David, 2026-11-30, « je valide »)

- **Pas de point propre à la 1re générale.** Son programme n'a ni forme canonique ni discriminant (second degré
  sous forme factorisée seulement) : un point ⚙ n'y porterait rien de plus que la Seconde, et sa liste renvoie
  déjà aux identités, à la distributivité et à 3-013, 2-262 (#3458).
- **1re techno : question laissée à la passe techno** (cadrage : le techno en dernier, sur ses différences).
  Son BO ajoute « factoriser, dans des cas simples, une expression du second degré connaissant au moins une de
  ses racines » ; si un point ⚙ s'y justifie, ce sera une petite migration additive à ce moment-là.

## 7. Gros lot (2026-11-30)

- Exports de prod (lecture seule) : `scripts/questions/automatismes-lycee-calcul-publies/` (P1 à P14) et
  `…-neufs/23751c95.json` (brouillon N1).
- Quatre agents `pedagogy-expert` (Sonnet), un script chacun : `-neufs-a` (N1 à N3, H1), `-neufs-b` (N4 à N6,
  H2, H3), `-publies-a` (P1 à P7), `-publies-b` (P8 à P14).
- Relevé en prod pour le rangement : 23751c95 sur « Décimaux : numération > forme fractionnaire », tagué 6-106 ;
  ca1a1201 et 9f01ca57 sur « … > arrondis et ordres de grandeur », tagués 2-254. Points : 2-501 sur la notion
  « Décimaux : numération », 2-502 et 2-503 sur la sous-notion « arrondis et ordres de grandeur » (règle du tag
  tenue), 1SPE-438 sur « Algèbre > Calcul littéral », 3-058 sur « Calcul littéral > identités remarquables »,
  4-052 sur la notion « Proportionnalité > Vitesse ». Ces trois retags ne passent pas par
  `migration-rangement.ts` (refus « déjà tagué autrement ») : migration de retag écrite à la main.
- Rejoué par moi : 23 fichiers verts (`question:specs --file`, anciennes specs des publiés comprises).
- Revue `code-reviewer` (Opus) : 7 défauts corrigés par les agents auteurs, rejoués par moi. 36a37542 v5 : la lettre
  `t` tirée heurtait la variable 0/1 (renommée `t0`) ; 34e569e7 v4 : `eval` réordonnait les termes (énoncé écrit
  sans `eval`) ; N4 v1 : `0,5x^2` refusé par la contrainte `form` sans le dire (consigne : « un coefficient non
  entier s'écrit en fraction ») ; N2 v4 : rapport des mantisses ramené entre 1 et 3 (cas ambigus) ; 0369c9ac v6 :
  erreur « exposants soustraits » sur m + 6 ; N6 : tirages où les erreurs prévues tombent sur des décimaux finis,
  erreur « division » remplacée ; 51f08367 v6 : coup de pouce et correction par comparaison, sans valeur exacte.
  Points tranchés par moi : messages d'erreur réécrits en maths (H1, N4) ; N4 v2 consigne « avec $x - a$ en
  facteur » ; H3 sans la promesse « sous la forme que tu veux » ; k = 1 rendu à P1 (fiche) ; collisions et
  décimaux sans fin écartés (P1 v4, P12) ; N3 v2 : objets tirés, l'unité juste varie.
- Écarts aux fiches gardés : N2 v1 « p/10 % » = « ÷10 » (même valeur, une seule entrée) ; N3 v2 trois cases choix
  dans une variation ; H1 v2 choix à quatre (1, −1, 0, « on ne peut pas savoir ») ; P8 N jusqu'à 9×10³ (sinon
  10⁰) ; P7 (1) à (3) case sur l'exposant ; P9 v1 sans bouton « impossible » (spec `incorrect` seule).
- **Écart du juge, à inscrire au registre** : la forme factorisée refuse en `bad_form` `(3−x)(−5x−3)` et
  `−(3−x)(5x+3)`, justes pour (x−3)(5x+3). Dépôt principal bloqué par l'index d'une autre session au moment de
  l'inscrire (2026-11-30).
- Essai en base locale : 8 brouillons créés, 23751c95 mis à jour ; aperçus N2, N3, N4, N5, N6, H1, H2, H3,
  23751c95 sans erreur de console (seule requête en échec : analytics de Vercel) ; P14 (0f673c27) et P3
  (51f08367) vus par une copie brouillon locale, retirée ensuite.
- #3465 mergée le 2026-11-30 (CI verte). V156 inscrit au registre (forme factorisée et facteurs opposés).

## 8. Prod et migrations (2026-11-30)

- David a lancé `create-questions --publier --mettre-a-jour` : 8 brouillons créés (62694d9b H1, 911fab6d H2,
  304f7238 H3, 76fad8ba N2, c1efaedb N3, 5d8d9436 N4, b3f6aaf8 N5, 1f44f932 N6), 23751c95 mis à jour
  (8 variations), vérifié en base.
- Niveaux posés au niveau 1 par les scripts (erreur : « niveaux numérotés dès l'écriture », couvrir-un-niveau
  § 9) : corrigés par la migration à la main, premier niveau libre du nœud (relevé MCP, brouillons compris) :
  N2 14, N3 15, N4 14, N5 13, N6 2, H1 13, H2 8, H3 3, 23751c95 13.
- Nœuds : N2, N3 « Décimaux : numération > arrondis et ordres de grandeur » (2-502, 2-503) ; N4 « Algèbre > Calcul
  littéral > factorisation » (1SPE-438, sur la notion) ; N5 « … > identités remarquables » (3-058) ; N6
  « Proportionnalité > Vitesse » (4-052, notion sans sous-notion) ; H1 « Nombres et calculs > Puissances :
  calculs » ; H2 « Algèbre > Équations : premier degré > ax + b = c » ; H3 « Algèbre > Calcul littéral > isoler une
  variable » (H sans point).
- Migrations : `20261130175529_…_rangement_tags` (générée), `20261130175859_…_publies_contenu` (générée, 27
  variations sur 14 publiés), `20261130180239_…_niveaux_et_retags` (à la main : niveaux des 9 brouillons ;
  ca1a1201 2-254 → 2-503, 9f01ca57 2-254 → 2-502, 23751c95 6-106 → 2-501). 6-106 et 2-501 sont tous deux sur la
  notion « Décimaux : numération » (23751c95 sur sa sous-notion « forme fractionnaire »).
- Test `questions-automatismes-lycee-calcul-niveaux-et-retags.test.ts` : 6 verts ; sans la migration, rouge
  (« rollback refusé : niveaux changés depuis la migration (0 sur 9) »). Tests des migrations générées : verts.
- Repéré au relevé : ea76da91 (3e, « Calculer astucieusement avec une identité remarquable ») a une variation
  (A + b)(A − b) guidée par la décomposition, proche de N5 v2 (sans aide) ; N5 v1 (n² − m²) est neuve. Signalé à
  David.
- `security-auditor` (2026-11-30) : 0 bloquant, 0 moyen. Mineurs sur la migration à la main : pas de verrou
  consultatif par modèle (une suppression de tag concurrente n'est pas bloquée, résultat final inchangé) ; pas de
  garde « 0 ou tous ». Contenu des publiés : préfixe exact, aucun HTML ni lien. À reprendre avant la PR.
- Mineurs repris (2026-11-30) : verrou `pg_advisory_xact_lock('question_template_points:'||id)` sur les 11
  modèles avant le `for update` ; garde « tout ou rien » (0 ou 9 pour les niveaux, 0 ou 3 pour les points).
  Test : nouveau cas « présent en partie » ; 7 verts ; sans la garde, ce cas est rouge.
- #3473 mergée et migrations jouées en prod le 2026-11-30 (`db:migrate`, seules ces trois en attente) ;
  état vérifié par MCP.

## 9. Publication (2026-11-30)

- David a validé le lot dans `/dev/modeles`, puis lancé `publier-lot.ts --publier` sur
  `automatismes-lycee-calcul-neufs` : les 9 modèles relus `published` par MCP, aux niveaux de la migration.
- Les 14 modèles publiés réservés (P1 à P14) sont retirés de `idees-ailleurs-repartition.md` ; rubrique « Calcul
  numérique et algébrique » notée publiée.
- ea76da91 (3e) proche de N5 v2 : sans réponse de David, laissé tel quel.
- Clôture (David, 2026-11-30) : « oui » ; fiche d'automatismes du bloc : « non ». Cadrage § 1 versé dans
  `couvrir-un-niveau.md` § 3 ; journal archivé.
