# Chantier « automatismes-lycee-evolutions » — automatismes officiels du lycée, bloc « évolutions et variations »

> Troisième bloc de la couverture des automatismes officiels de 2de, 1re et Tle, sur le modèle du bloc du calcul
> ([journal archivé](../archive/wip/automatismes-lycee-calcul/automatismes-lycee-calcul-progress.md)). Skill
> `automatismes` ; idées reprises d'ailleurs : rubrique « Évolutions et variations » des automatismes de 1re
> (codes `1A-E`, 22 exercices), réservée le 2026-12-01 dans [idees-ailleurs-repartition.md](idees-ailleurs-repartition.md).

## Reprendre ici

_Mis à jour le 2026-12-01, lot publié._

- **État** : lot publié (8dbdf966, eb0a9cb2, 2b2fe947 `published`, vérifié par MCP) ; bloc « publiée » dans
  `idees-ailleurs-repartition.md` · **Prochaine action** : étape 10, clôture sur le go de David (cadrage nouveau
  versé dans `couvrir-un-niveau.md` s'il y en a, journal archivé dans `docs/archive/wip/automatismes-lycee-evolutions/`).
  **Après le 2026-12-02 04:00** : `../ubumaths-wt-cross-spawn-audit` (`fix/cross-spawn-audit`, override
  commité) : `git merge origin/main`, retirer `GHSA-ghv9-86vm-4v8m` de `auditConfig.ignoreGhsas`, `pnpm install`,
  commiter `pnpm-lock.yaml`, `pnpm audit --audit-level critical --prod` = 0, PR, merge · **En attente de David** :
  fiche d'automatismes du bloc, oui ou non ; go de clôture · **Pièges en cours** : pas d'exemption
  `minimumReleaseAgeExclude` pour cross-spawn (choix de David) · **Worktree / branche** :
  `../ubumaths-wt-cross-spawn-audit` (`fix/cross-spawn-audit`).

## 1. Cadrage

Celui des automatismes du lycée, déjà tranché : [couvrir-un-niveau.md § 3, « Automatismes du
lycée »](../pratiques/couvrir-un-niveau.md) (2de, 1re et Tle d'un coup ; ligne du BO par ligne ; verdicts ✅
renvoi / ⚙ point neuf / hors programme / rien ; un seul niveau par modèle ; un seul gros lot ; fiche
d'automatismes hors chantier). Rien n'est recopié ici.

## 2. Relevé

Fait le 2026-12-01 : [automatismes-lycee-evolutions-releve.md](automatismes-lycee-evolutions-releve.md) (une ligne
de 2de, quatre de 1re ; 22 exercices de l'autre plateforme lus par 2 agents, verdicts décisifs relus dans le code).
Les cinq lignes ont des modèles publiés (18) ; 2-366, 2-368, 2-478 et 2-365 (2de) ne sont dans aucune liste.

Questions de structure posées à David (S1 renvois, S2 aucun point ⚙, S3 taille du lot).

## 3. Structure tranchée (David, 2026-12-01)

- **S1 — renvois** : 2-366 (coefficient multiplicateur) dans les sept listes (2, 1_SPE, 1_GEN, 1_TECHNO, T_SPE,
  T_COMP, T_TECHNO) ; 2-368 (produit des coefficients) et 2-478 (inverse des coefficients) dans les six listes de
  1re et Tle. 2-365 (variation absolue) : rien. Question d'accès : personne ne lit rien de neuf.
- **S2 — aucun point ⚙** ; rien de hors programme.
- **S3 — lot** : 3 modèles neufs et environ 8 variations de publiés.

## 4. Phase 0 (2026-12-01)

Page à cocher : <https://claude.ai/artifact/9qVtRtvKsNjnV1u9KizctU> (base `verdicts`, une entrée par fiche) ;
copie : [automatismes-lycee-evolutions-fiches.md](automatismes-lycee-evolutions-fiches.md). N1 reconnaître les
calculs d'une valeur finale ou initiale (2-377, 4 var.) · N2 reconnaître le calcul de deux évolutions (2-378,
2 var.) · N3 plus haut, égal ou plus bas sans calcul (2-378, 3 var.) · P1 `ccb51039` (1) · P2 `c4372fd8` (1) ·
P3 `1c443c35` (1) · P4 `60fbf773` (2) · P5 `36abc642` (1) · P6 `7a763528` (1) · R rien.
**Verdict (David, 2026-12-01, « je valide »)** : les 10 fiches telles qu'écrites.

## 5. PR de référentiel (2026-12-01)

- Migration `20261201005115_automatismes_lycee_evolutions_renvois` : 2-366 dans les sept listes, 2-368 et 2-478
  dans les six listes de 1re et Tle (19 références) ; gardes (trois points présents, sans référence avant) ;
  rollback écrit.
- Test `automatismes-lycee-evolutions-renvois.test.ts` (7 cas) ; vu rouge en retirant T_TECHNO de 2-478 dans la
  migration (fichier restauré d'une copie). Migration inscrite dans `later-migrations.ts` ; fixtures des sept
  seeds de lycée complétées, comptes de 1gen (155) et ttechno (130). Aucun point neuf : bornes inchangées.
- Revues : `security-auditor` sans bloquant ni moyen (policies inchangées, lecture publique voulue : contenu du
  BO ; deux mineurs sans correction : `set local` sans effet sous `db push`, rollback qui efface aussi une
  référence ajoutée à la main plus tard, déjà dit dans la migration). `code-reviewer` sans défaut (fixtures,
  comptes 155 et 130, aucun autre test ne compte ces références ; `passe-points-lycee`, `scission`,
  `nettoyage-facettes` rejoués verts).

- #3520 mergée le 2026-12-01 (CI verte) ; `db:migrate` le même jour (seule migration en attente), vérifié par
  MCP : 2-366 dans sept listes, 2-368 et 2-478 dans six.

## 6. Gros lot (2026-12-01)

- Worktree `../ubumaths-wt-automatismes-lycee-evolutions`, branche `feat/automatismes-lycee-evolutions-lot`.
- Six publiés réservés dans `idees-ailleurs-repartition.md` (a5791c4ba8) et exportés de prod (lecture seule) :
  `scripts/questions/automatismes-lycee-evolutions-publies/` (ccb51039, c4372fd8, 1c443c35, 60fbf773, 36abc642,
  7a763528).
- Deux agents `pedagogy-expert` (Sonnet) : `-neufs.py` (N1 à N3) et `-publies.py` (P1 à P6).
- Rejoué par moi : 9 fichiers « importables », 0 spec rouge ; publiés : seuls `variations` et `testSpecs` changent,
  ajouts à la fin (comparés à un export frais).
- Écarts des agents : N1 v1-v2 fausse de plus « P ∓ t » (t € au lieu de t %) ; N1 v3-v4 t de 5 à 60 ; N2 v1
  coefficient du mauvais sens ajouté à la réserve ; N3 v3 second taux = réciproque ± 5 ; P3 troisième erreur
  « t retiré comme un nombre » (l'autre était la même que l'évolution contraire) ; P4 v5 pour ÷ 2, erreur « 50 » ;
  P5 erreur « moyenne des taux » ; P6 `requiredForm` fraction irréductible (le modèle n'en avait pas).
- Revue `code-reviewer` (Opus) : aucun bloquant. Corrigés : N1 v2 et N2 v1, deux fausses affichées pareil pour
  t = 50 (conditions + contrôle d'unicité des écritures affichées dans le script) ; P5 consigne `$?\,\%$` (v5
  seulement) ; P4 v5 erreur `e1` non signée ; P3 « village », musée et électricité × 10 ; docstring P6.
- **À trancher par David** : 36abc642 v1 à v3 (publiées) ont le même défaut que la v5 corrigée : « −36 » sans %
  refusé sans message. Non touchées.
- Essai en base locale : N1, N2, N3 créés en brouillon (ids locaux retirés des fichiers) ; les 6 publiés vus par
  des copies « (essai) », retirées ensuite. Aperçus admin des 9 (`pnpm voir`) : 0 erreur de console hors
  analytics de Vercel, rendu lu (N1, N3, P5).
- #3535 mergée le 2026-12-01 (CI verte).

## 7. Prod et migrations (2026-12-01)

- 36abc642 v1 à v3 (publiées) : consigne du taux `$?\,\%$` comme la v5, % sorti de la case et des specs (reco
  validée par David, « je te suis ») ; `corriger_36abc642_v1_v3()` dans le script des publiés, idempotente.
- David a lancé `create-questions --publier` (worktree de rangement) : 8dbdf966 N1, eb0a9cb2 N2, 2b2fe947 N3,
  brouillons de 2de au niveau 1, vérifiés par MCP.
- Nœuds (relevé MCP, ceux des publiés voisins) : N1 « Proportionnalité > Évolutions > variations en pourcentage »
  (2-377) ; N2, N3 « … > évolutions successives et réciproque » (2-378). Niveaux suivants des nœuds (brouillons
  compris) : N1 14, N2 12, N3 13 ; fichiers alignés.
- Migrations : `20261201062427_…_neufs_rangement_tags` et `20261201062430_…_publies_contenu` (générées ; 7
  variations ajoutées, 3 corrigées sur 36abc642), `20261201062445_…_niveaux` (à la main, d'après celle des
  proportions). Test `questions-automatismes-lycee-evolutions-niveaux` : 7 verts ; rouge en posant `avant` au lieu
  de `apres` (« lot incohérent : niveaux 0 sur 3 »), fichier restauré d'une copie. Tests des migrations générées :
  verts.
- `security-auditor` : 0 bloquant, 0 moyen. Mineurs laissés : contenu sans garde globale « 0 ou 6 présents » et
  rangement sans `status = 'draft'` (migrations générées, état prod conforme) ; `set local lock_timeout` sans
  effet sous `db push` (schéma déjà passé). 36abc642 : aucune réponse d'élève en prod ; une réponse enregistrée
  garde son verdict, la correction ne vaut que pour les suivantes.
- #3536 ouverte ; CI rouge sur « Security Audit » (cross-spawn 7.0.6 par `@vercel/functions` → `execa` 5, avis
  critique paru le 2026-12-01, Windows seulement). 7.1.2 publiée le 2026-11-29 03:57, refusée par
  `minimumReleaseAge` (3 jours) ; David : attendre (2026-12-01), pas d'exemption.
- David (2026-12-01) : procédure générale des failles écrite (`docs/pratiques/failles-de-dependances.md`) et
  règle 2 appliquée : avis ignoré par `auditConfig.ignoreGhsas`, daté (#3544).
- #3544 (avis cross-spawn ignoré jusqu'au correctif, `docs/pratiques/failles-de-dependances.md`) mergée ; #3536
  mergée le 2026-12-01 (CI verte). `db:migrate` : « inserted before » (une migration plus récente d'une autre
  session) → `--dry-run --include-all` (nos 3 seules) puis `--include-all`. Vérifié par MCP : 8dbdf966 niveau 14,
  eb0a9cb2 12, 2b2fe947 13, brouillons rangés et tagués 2-377 / 2-378 ; 6 publiés avec leurs variations ;
  36abc642 v1 à v3 en `$?\,\%$`, réponse sans %. Réservations des 6 publiés levées.

## 8. Relecture (2026-12-01)

Adresses données à David (variations ajoutées en fin de chaque modèle) : brouillons et publiés de 2-377
`/dev/modeles?point=2-377` (N1, c4372fd8, 1c443c35) ; de 2-378 `/dev/modeles?point=2-378` (N2, N3, 36abc642) ;
`?titre=Augmentation et coefficient multiplicateur` (ccb51039), `?titre=Calculer un taux d'évolution entre deux
valeurs` (60fbf773), `?titre=Coefficient multiplicateur réciproque` (7a763528).

- David : « je valide » (2026-12-01) ; aucun verdict en base pour les 9 modèles.

## 9. Publication (2026-12-01)

- David a lancé `garde-niveaux-tags.ts`, `publier-lot.ts` (simulation) puis `--publier` : 8dbdf966, eb0a9cb2,
  2b2fe947 `published` (niveaux 14, 12, 13), vérifié par MCP. Bloc « publiée » dans la table de répartition.
