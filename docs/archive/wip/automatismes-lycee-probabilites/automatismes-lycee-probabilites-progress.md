# Chantier « automatismes-lycee-probabilites » — automatismes officiels du lycée, bloc « probabilités »

> Septième bloc de la couverture des automatismes officiels de 2de, 1re et Tle, sur le modèle du bloc du calcul
> ([journal archivé](../automatismes-lycee-calcul/automatismes-lycee-calcul-progress.md)) et du bloc
> des statistiques ([journal archivé](../automatismes-lycee-statistiques/automatismes-lycee-statistiques-progress.md)).
> Skill `automatismes` ; idées reprises d'ailleurs : rubrique « Probabilités » des automatismes de 1re (codes
> `1A-P`, 27 exercices), réservée le 2026-12-02 dans [idees-ailleurs-repartition.md](../../../wip/idees-ailleurs-repartition.md).

## Reprendre ici

_Mis à jour le 2026-12-02, chantier CLOS._

- **État** : bloc publié (16 variations sur 12 publiés en prod, 17 renvois), relecture validée, journal archivé ·
  **Prochaine action** : aucune · **En attente de David** : rien · **Pièges en cours** : aucun · **Worktree /
  branche** : aucun.

## 1. Cadrage

Celui des automatismes du lycée, déjà tranché : [couvrir-un-niveau.md § 3, « Automatismes du
lycée »](../../../pratiques/couvrir-un-niveau.md) (2de, 1re et Tle d'un coup ; ligne du BO par ligne ; verdicts ✅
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

Verdict de David (2026-12-02) : « je valide », les 12 fiches telles quelles, question d'accès comprise (personne
ne gagne d'accès).

## 5. PR de référentiel (2026-12-02)

Branche `feat/automatismes-lycee-probabilites`. Migration `20261201233723_automatismes_lycee_probabilites_renvois.sql` :
17 couples (point, liste), S1 à S3 ; gardes « quatre points présents et non archivés, aucun des 17 couples déjà
posé » ; rollback en commentaire, limité aux 17 couples (les renvois 1_GEN existants de 2-390 et 2-383 restent).
Pas de table temporaire (`db push` n'ouvre pas de transaction) : couples écrits en clair trois fois. Test
`automatismes-lycee-probabilites-renvois.test.ts` vu rouge sans l'insertion (2 échecs), vert avec ; fixtures des
six seeds (+17), compteur 1gen 165 → 166. Intégration ciblée : 8 fichiers, 39 tests verts.
Revues : `security-auditor` (0 bloquant, 0 moyen ; mineurs : `set local` sans effet sous `db push`, comme les
blocs précédents) et `code-reviewer` (prêt pour PR).
#3590 mergée le 2026-12-02 ; `migration list --linked` : seule celle-ci en attente ; `db:migrate` joué. Vérifié
en prod par MCP : 1SPE-340 dans 1_SPE, T_COMP, T_SPE ; 2-383 et 2-390 dans 1_GEN, 1_SPE, 1_TECHNO, T_COMP,
T_SPE ; 4-049 dans les six listes.

## 6. Gros lot (commencé le 2026-12-02)

- Worktree `../ubumaths-wt-automatismes-lycee-probabilites-lot`, branche `feat/automatismes-lycee-probabilites-lot`.
- 13 publiés réservés dans `idees-ailleurs-repartition.md` et exportés de prod (lecture seule) :
  `scripts/questions/automatismes-lycee-probabilites-publies/` (commit a609ffa9c2, non poussé).
- Trois agents `pedagogy-expert` (Sonnet), un script chacun : `-publies-a` (P1 à P3), `-publies-b` (P4 à P7),
  `-publies-c` (P8 à P10, O1 Venn à essayer avec le bloc `figure`).
- Rendus : A (6 variations), B (6), C (6, Venn fait avec le bloc `figure` : rectangle, deux cercles, textes).
- Décisions de David (2026-12-02) : 78dcb478 « (a + b)/d » retirée (le modèle est aussi en 6e, une variation ne
  se réserve pas à un niveau) ; 89e928a4 tableau de probabilités retiré (borne l2-10 du 2026-10-22, que la fiche
  P10 ne signalait pas : oubli de ma part). Les deux dans « Idées en attente » ; réservation de 89e928a4 levée.
- 78dcb478 v7 : numérateur demandé (« ?/d ») au lieu de la fraction : la fraction réductible juste (2/4) perdait un
  demi-point (`reducedFractions` se règle pour tout le modèle, qu'on ne touche pas).
- Lot ramené à 16 variations sur 12 modèles.
- Revue `code-reviewer` (Opus, 400 tirages par variation neuve recalculés depuis l'énoncé) : 0 bloquant ; à
  corriger : 78dcb478 v5, v6 nombres négatifs (le modèle est aussi en 6e, relatifs en 5e), 52796a6c v4 « 1 cartes » ;
  mineurs : 5ba712bc v4 singulier, 289a085b v6 coup de pouce toujours sur A, 0bcf9fae v5 égalité vraie lisible
  telle quelle (P_Ē(F) donnée), 247fddd1 v7 « quatre tirages ». Tout corrigé par les auteurs, rejoué par moi
  (b5d553fcf6) : 12 fichiers importables, toutes specs vertes. Gardé : pourcentages > 100 % dans 78dcb478 (la v0
  publiée a 120 %).
- Essai en base locale : 16 copies « ESSAI … vN » (une par variation), créées par David (le classifieur refuse
  `create-questions --publier`, même en local) ; aperçus capturés par `pnpm voir --chrome --ordi --compte admin`
  (port 5178), 0 erreur de console (seule requête en échec : analytics de Vercel). Venn bien dessiné (bloc
  `figure`). 9 aperçus relus et recalculés. 16 copies retirées ensuite (par id, titre « ESSAI », brouillon).
- ⚠️ Piège : le shell de Claude portait `PUBLIC_SUPABASE_URL` de la PROD (variable du processus, passe devant
  `.env.local`) : premier serveur arrêté, relancé par `env -u …` (mémoire `reference_env-local-base-locale`).
- PR #3599 ouverte (fichiers seuls), `pr:merger` lancé.
- #3599 mergée le 2026-12-02, worktree `-lot` retiré.

## 7. Prod et migration de contenu (2026-12-02)

- Worktree `../ubumaths-wt-automatismes-lycee-probabilites-rangement`, branche
  `chore/automatismes-lycee-probabilites-rangement`. Aucun modèle neuf : ni brouillon, ni rangement, ni niveaux.
- Migration `20261202072554_questions_automatismes_lycee_probabilites_publies_contenu.sql`, générée (16 variations
  sur 12 publiés, 0 corrigée, 89e928a4 inchangé). Test `migrations-contenu-publie.test.ts` : 679 verts.
- `security-auditor` : 0 bloquant, 0 moyen ; 36 empreintes de garde égales à la prod (MCP).
- Outils en prod : les 12 fichiers rejoués avec le code de `origin/production` (0.127.0, worktree détaché
  temporaire) : specs toutes vertes, tirages tous réussis. Rien d'absent de la prod n'est utilisé.
- #3601 mergée ; `migration list --linked` : seule celle-ci en attente ; `db:migrate` joué. Vérifié par MCP : 0bcf9fae
  5, 1b8ae7a8 4, 1cfc575d 4, 247fddd1 7, 289a085b 6, 4016b05c 3, 406224a9 5, 52796a6c 4, 5ba712bc 4, 78dcb478 7,
  b28ed4fa 9, d7507e78 3 variations (+16) ; 89e928a4 2 (inchangé) ; tous publiés.

## 8. Relecture (commencée le 2026-12-02)

- Worktree `../ubumaths-wt-automatismes-lycee-probabilites-relecture`, branche
  `chore/automatismes-lycee-probabilites-relecture`.
- Séries de relecture des 12 publiés complétés, une par niveau le plus bas du modèle :
  `scripts/series/{6,4,2,1_SPE}-relecture-automatismes-probabilites-publies.json` (1, 2, 7 et 2 modèles).
  `creer-serie` lit la prod même en simulation : commandes données à David.
- #3602 mergée le 2026-12-02, worktree `-relecture` retiré (ids des séries : b3650483 6e, c31de857 4e, c0474592 2de, 1786a344 1re spé, vérifiés en prod par MCP).
  Premier essai de David parti en base LOCALE (variable de la base locale restée exportée dans son shell par la
  commande de l'essai) : 6e et 4e créées en local, 2de et 1re spé refusées ; ids locaux retirés des fichiers ;
  commande refaite avec `unset` des variables Supabase.
- David (2026-12-02) : « je valide » la relecture. Verdicts lus en base (MCP, `question_template_reviews`) sur
  les 12 : aucun.

## 9. Publication

Rien à publier : aucun modèle neuf, les 16 variations sont en prod depuis la migration de contenu (§ 7). Table de
répartition : bloc « publiée » ; les 12 réservations levées.

## 10. Clôture (2026-12-02)

David : pas de fiche d'automatismes ; chantier clos. Cadrage versé dans `couvrir-un-niveau.md` § 3 (« Automatismes
du lycée » : modèle publié rangé à plusieurs niveaux, bornes relues avant la phase 0, renvois par couples (point,
liste), lot rejoué avec le code de production avant `db:migrate`). Journal, relevé et fiches archivés dans
`docs/archive/wip/automatismes-lycee-probabilites/`.
