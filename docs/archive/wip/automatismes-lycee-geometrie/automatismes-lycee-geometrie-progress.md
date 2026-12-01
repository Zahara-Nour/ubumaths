# Chantier « automatismes-lycee-geometrie » — automatismes officiels du lycée, bloc « géométrie »

> Cinquième bloc de la couverture des automatismes officiels de 2de, 1re et Tle, sur le modèle du bloc du calcul
> ([journal archivé](../automatismes-lycee-calcul/automatismes-lycee-calcul-progress.md)) et du bloc
> des fonctions ([journal archivé](../automatismes-lycee-fonctions/automatismes-lycee-fonctions-progress.md)).
> Skill `automatismes` ; idées reprises d'ailleurs : rubrique « Géométrie » des automatismes de 1re (codes `1A-G`,
> 29 exercices), réservée le 2026-12-01 dans [idees-ailleurs-repartition.md](../../../wip/idees-ailleurs-repartition.md).

## Reprendre ici

_Mis à jour le 2026-12-01, après #3575. Chantier CLOS._

- **État** : bloc publié (N1 b30c4428 publié, 20 variations sur 12 publiés en prod), relecture validée,
  journal archivé · **Prochaine action** : aucune · **En attente de David** : rien · **Pièges en cours** :
  aucun · **Worktree / branche** : aucun.

## 1. Cadrage

Celui des automatismes du lycée, déjà tranché : [couvrir-un-niveau.md § 3, « Automatismes du
lycée »](../../../pratiques/couvrir-un-niveau.md) (2de, 1re et Tle d'un coup ; ligne du BO par ligne ; verdicts ✅
renvoi / ⚙ point neuf / hors programme / rien ; un seul niveau par modèle ; un seul gros lot ; fiche
d'automatismes hors chantier). Rien n'est recopié ici.

Le bloc « Géométrie » n'existe que dans les automatismes de 2de (cinq lignes, `2.md` l. 221 à 227) ; les
programmes de 1re et de Tle n'en ont pas. La 1re et la Tle l'atteignent par les renvois de leurs listes.

## 2. Relevé

Fait le 2026-12-01 : [automatismes-lycee-geometrie-releve.md](automatismes-lycee-geometrie-releve.md). Cinq
lignes (2de seulement), toutes couvertes et renvoyées dans les six listes générales ; 11 exercices couverts, 17
cas en plus (variations de 12 publiés), G03-2 (valeurs exactes à 30°, 45°, 60°) hors programme possible ; aucun
point ⚙. Vérifiés en prod : `cfb4c692` (π ≈ 3,14 seulement), `fdd849f5` (aucune unité mélangée), `57c73be1`
(arrondis seulement), `22d947f4` (exact pour l'hypoténuse seule, v5), `ed662be1` (angles seulement).

## 3. Structure tranchée (David, 2026-12-01)

- **S1 — renvois** : 2-249 (lire l'abscisse d'un réel) et 2-250 (placer un réel) ajoutés aux **sept** listes
  (2, 1_SPE, 1_GEN, 1_TECHNO, T_SPE, T_COMP, T_TECHNO). Question d'accès : à poser en phase 0.
- **S2 — hors programme** : un modèle neuf de niveau 2de, sans point, pour les meilleurs : longueur exacte dans
  un triangle rectangle avec un angle de 30°, 45° ou 60° (G03-2).
- **S3 — lot** : les 17 cas en plus en variations de 12 publiés, un seul gros lot ; G03-10 (deux triangles
  rectangles qui partagent l'hypoténuse) en variation de `22d947f4`. Aucun point ⚙.

## 4. Phase 0 (2026-12-01)

Page à cocher : <https://claude.ai/artifact/LUwjsLiZdhsZyXd6Eyj2g3> (base `verdicts`, une entrée par fiche) ;
copie : [automatismes-lycee-geometrie-fiches.md](automatismes-lycee-geometrie-fiches.md), générée avec la page
par `questions/automatismes-lycee-geometrie-fiches.py` (gabarit : page de la phase 0 des fonctions). N1 longueur
exacte avec un angle de 30°, 45° ou 60° (hors programme, 3 var.) · P1 à P12 : 20 variations de 12 modèles publiés
· R rien. Question d'accès : personne ne gagne d'accès (listes = contenu du BO, déjà lisibles par tous).

Verdict de David (2026-12-01) : « je valide tes recos », les 14 fiches telles quelles, question d'accès comprise
(personne ne gagne d'accès). La base `verdicts` de la page est restée vide.

## 5. PR de référentiel (2026-12-01)

Worktree `../ubumaths-wt-automatismes-lycee-geometrie`, branche `feat/automatismes-lycee-geometrie`. Migration
`20261201143242_automatismes_lycee_geometrie_renvois.sql` : 2-249 et 2-250 dans les sept listes (14 lignes), gardes
« présents, non archivés, sans référence », rollback en commentaire. Prod relue par MCP avant : les deux points
actifs, dans aucune liste. Test `automatismes-lycee-geometrie-renvois.test.ts` vu rouge sans l'`insert` (2
échecs), vert avec ; fixtures des sept seeds, compteurs 1gen 161 → 163, ttechno 136 → 138. Intégration ciblée :
9 fichiers, 42 tests verts. Revues : `security-auditor` (0 bloquant, 0 moyen ; mineur laissé tel quel, comme
pour les fonctions : le rollback efface toutes les références des deux points, dit en commentaire) et
`code-reviewer` (aucun finding).

#3565 mergée le 2026-12-01 ; `db:migrate` joué (seule migration en attente, relevé par `migration list
--linked`), 14 renvois vérifiés en prod par MCP (2-249 et 2-250 dans les sept listes).

## 6. Gros lot (commencé le 2026-12-01)

- Worktree `../ubumaths-wt-automatismes-lycee-geometrie-lot`, branche `feat/automatismes-lycee-geometrie-lot`.
- Douze publiés réservés dans `idees-ailleurs-repartition.md` (3a29d38eaf) et exportés de prod (lecture seule,
  nombres de variations identiques à la prod) : `scripts/questions/automatismes-lycee-geometrie-publies/`
  (commit 3ae6bc99d4, non poussé). ⚠️ Export : une lecture Supabase s'arrête à 1 000 lignes ; filtrer par plage
  d'id, pas sur tous les publiés.
- Rangement de N1 (relevé MCP) : « Géométrie > Trigonométrie du triangle rectangle > calcul de longueurs »
  (nœud de 57c73be1), sans point (hors programme).
- Quatre agents `pedagogy-expert` (Sonnet), un script chacun : `-neufs` (N1), `-publies-a` (P1 à P4),
  `-publies-b` (P5 à P9), `-publies-c` (P10 à P12).
- Rejoué par moi : 13 fichiers « importables » (456 specs), publiés comparés à l'export (préfixe identique,
  seules `variations` et `testSpecs` changent). 3 + 20 variations.
- Essai en base locale : 23 copies brouillons « [essai] … vN » (une par variation), 23 aperçus regardés
  (`pnpm voir --chrome --ordi --compte admin`), 0 erreur de console (seule requête en échec : analytics de
  Vercel). Corrigé par moi (c7863b2) : fdd849f5 v10-v11 unité de BC coupée et AB sous un trait ; disque, la
  longueur du diamètre écrite sur la moitié droite (lue comme un rayon) ; valeurs « au centième » sans deux
  décimales (« ≈ 11 »). ⚠️ Le shell exporte `PUBLIC_SUPABASE_URL` distante : `unset` avant `.env.local`, et
  serveur par `env -u …` (port 5178).
- Revue `code-reviewer` (Opus), 2 300 tirages : 0 bloquant. Renvoyé aux auteurs : P1 v8 et P2 v6 acceptent
  le décimal (fraction exigée) ; N1 « 8 × √3 » à ½ point, écart mal écrit ; P4 v12 largeur > longueur ; P11 v9
  fraction à ½ point et erreur stockée arrondie ; P7 v3 réponses > 10 000π ; mineurs (P8 fraction non réduite,
  P5 « côté droit », P1 v9 erreur absurde pour a = 0, P10 v10 « √19 = √19 », P2 v6 phrase qui désamorce
  le piège, variété de P8 et P9).
- Corrigé par les auteurs, rejoué par moi : 13 fichiers importables, 460 specs vertes, préfixes intacts.
  Écarts gardés : P1 v8 et P2 v6 acceptent le décimal de même valeur (−2,4 pour −12/5) : un motif de forme
  ne gère qu'un signe, et le signe est tiré (la v1 publiée n'impose aucune forme) ; P7 v3 diamètre de 2 à
  4 dm (fiche : 2 à 6), pour rester sous 10 000π (11 tirages) ; P8 v7 couples d'unités non rééquilibrés ;
  P8 erreur « unités non converties » écrite `n/1 π` quand elle est entière (valeur juste).
- Copies d'essai retirées de la base locale (23 lignes, par id).
- #3571 mergée le 2026-12-01 (CI verte), worktree `-lot` retiré.

## 7. Prod et migrations (2026-12-01)

- Worktree `../ubumaths-wt-automatismes-lycee-geometrie-rangement`, branche
  `chore/automatismes-lycee-geometrie-rangement`.
- Commande donnée à David (brouillon de N1 seulement ; les publiés passent par la migration de contenu) :
  `pnpm tsx scripts/create-questions.ts --dir /Users/david/Coding/js/ubumaths-wt-automatismes-lycee-geometrie-rangement/scripts/questions/automatismes-lycee-geometrie-neufs --publier`
- David a lancé `create-questions --publier` : b30c4428 (N1), brouillon au niveau 1 ; id commité.
- Migrations : `20261201161232_…_rangement_tags` (générée), `20261201161243_…_publies_contenu` (générée, 20
  variations sur 12 publiés, 0 corrigée), `20261201161251_…_niveaux` (à la main, gabarit des fonctions).
- Niveau (relevé MCP, brouillons compris) : « calcul de longueurs » n'a que 1e018c93 au niveau 1 → N1 au
  niveau 2 (fichier JSON aussi).
- Test `questions-automatismes-lycee-geometrie-niveaux.test.ts` : 6 verts ; sans l'update, rouge (« lot
  incohérent : niveaux 0 sur 1 »). Tests des migrations générées : verts (3 fichiers, 1 044 tests).
- `security-auditor` (2026-12-01) : 0 bloquant, 0 moyen. Mineurs corrigés : un pluriel en commentaire, ordre
  des rollbacks écrit (niveaux avant rangement). Contenu : 20 variations ajoutées à la fin, aucun HTML, lien
  ni script ; personne ne gagne d'accès.
- #3573 mergée le 2026-12-01 (merge retenu pendant un `deploy:prod`, relancé après), `migration list --linked` :
  seules ces trois en attente ; `db:migrate` joué. Vérifié par MCP : b30c4428 brouillon, niveau 2, « calcul
  de longueurs », sans tag ; les 12 publiés ont 6, 11, 4, 7, 3, 3, 9, 5, 6, 8, 9, 12 variations (+ 20).

## 8. Relecture (2026-12-01)

- Worktree `../ubumaths-wt-automatismes-lycee-geometrie-relecture`, branche
  `chore/automatismes-lycee-geometrie-relecture`.
- Séries de relecture des 12 publiés complétés, une par niveau, délais des modèles :
  `scripts/series/{2,3,4,5,6}-relecture-automatismes-geometrie-publies.json` (2, 2, 2, 4 et 2 modèles).
  `creer-serie` lit la prod même en simulation : refusé au mode auto, commande donnée à David.
- Brouillon N1 relu par `/dev/modeles?titre=Longueur exacte avec un angle remarquable`.
- Séries enregistrées par David : 5d66406b (2de), d621811c (3e), f4382af6 (4e), dc58f4b2 (5e), 9d2f1090 (6e).
- David (2026-12-01) : « je valide ». Verdicts lus en base (MCP) sur les 13 : aucun.
- #3575 mergée le 2026-12-01 (séries de relecture et journal), worktree retiré.

## 9. Publication (2026-12-01)

- David a lancé `garde-niveaux-tags.ts`, puis `publier-lot.ts` (simulation, puis `--publier`) : N1
  (b30c4428) relu `published`, niveau 2, par MCP.
- Répartition : les 12 publiés réservés sont retirés (migration de contenu jouée avec #3573) ; rubrique 1A-G
  « publiée (2026-12-01) ». Skill `automatismes` : bloc géométrie marqué « (publié) ».

## 10. Clôture (2026-12-01)

- David : pas de fiche d'automatismes ; clôture validée. Rien de neuf à verser dans `couvrir-un-niveau.md`
  (cadrage inchangé). Journal, relevé et fiches archivés ici ; scripts laissés dans `docs/wip/questions/`.
