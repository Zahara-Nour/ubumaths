# Chantier « automatismes-lycee-fonctions » — automatismes officiels du lycée, bloc « fonctions et représentations »

> Quatrième bloc de la couverture des automatismes officiels de 2de, 1re et Tle, sur le modèle du bloc du calcul
> ([journal archivé](../automatismes-lycee-calcul/automatismes-lycee-calcul-progress.md)). Skill
> `automatismes` ; idées reprises d'ailleurs : rubrique « Fonctions et représentations » des automatismes de 1re
> (codes `1A-F`, 58 exercices), réservée le 2026-12-01 dans [idees-ailleurs-repartition.md](../../../wip/idees-ailleurs-repartition.md).

## Reprendre ici

_Mis à jour le 2026-12-01, chantier clos._

- **État** : bloc « fonctions et représentations » **publié** : 3 modèles neufs (N1, N2, N3), 23 variations sur
  14 publiés, 6 points de 2de renvoyés dans les listes de 1re et Tle · **Prochaine action** : aucune · **En
  attente de David** : rien (pas de fiche d'automatismes pour ce bloc) · **Pièges en cours** : aucun ·
  **Worktree / branche** : aucun.

## 1. Cadrage

Celui des automatismes du lycée, déjà tranché : [couvrir-un-niveau.md § 3, « Automatismes du
lycée »](../../../pratiques/couvrir-un-niveau.md) (2de, 1re et Tle d'un coup ; ligne du BO par ligne ; verdicts ✅
renvoi / ⚙ point neuf / hors programme / rien ; un seul niveau par modèle ; un seul gros lot ; fiche
d'automatismes hors chantier). Rien n'est recopié ici.

## 2. Relevé

En cours (2026-12-01) : [automatismes-lycee-fonctions-releve.md](automatismes-lycee-fonctions-releve.md)
(brouillon : rapports bruts des agents pour les 58 exercices `1A-F01` à `1A-F08`).

Mis en forme le 2026-12-01, ligne du BO par ligne. Vérifiés en prod : `17809937` (5 var. : deux ou trois
antécédents, un seul ou aucun, nombre de solutions), `6897aa8b` (algébrique, 3e), `7efd2e76` (dont deux droites),
`718b7183`, `ddc60d24` (abscisses négatives et fractionnaires), `9414e0a3` (toutes les écritures de F07-1),
`6e074f0e`, `39154ac5`, `bcfbf5f8`, `2a98fb0b` (2-280, sept listes).

## 3. Structure tranchée (David, 2026-12-01, « je te suis »)

- **S1 — renvois** : 2-338, 2-453 (L4), 2-350, 2-473 (L5), 2-439, 2-442 (L7) dans les six listes de 1re et Tle
  (comme 2-336, 2-349 : 1_SPE, 1_GEN, 1_TECHNO, T_SPE, T_COMP, T_TECHNO). Pas 2-313 (doublon par 1SPE-434),
  ni 2-441, ni 2-319. Question d'accès : à poser en phase 0.
- **S2 — modèles neufs** : N2 au-dessus ou en dessous (2-331), N3 famille d'une courbe (fonctions de
  référence), N4 signes de m et p. N1 « combiner deux images » devient des variations de `cc88ebd3` et
  `15ddcc75`.
- **S3 — F02-5** (image de −5/4 par un trinôme) : simple variation de `ddc60d24` (2-447 fait déjà calculer avec
  une abscisse fractionnaire, v3) ; aucun point ⚙ dans ce bloc (David, « je valide tout »).
- **S4 — lot** : 3 modèles neufs et environ 15 modèles publiés complétés.

## 4. Phase 0 (2026-12-01)

Page à cocher : <https://claude.ai/artifact/3R6gMxzSKUr6Lr2mHi6CR8> (base `verdicts`, une entrée par fiche) ;
copie : [automatismes-lycee-fonctions-fiches.md](automatismes-lycee-fonctions-fiches.md), générée avec la page
par `questions/automatismes-lycee-fonctions-fiches.py`. N1 au-dessus, sur ou en dessous (2-331, 3 var.) · N2
famille d'une courbe (2-327, 2 var.) · N3 signes de m et p (2-348, 3 var.) · P1 à P14 : 23 variations de 14
modèles publiés · R rien. Question d'accès : personne ne gagne d'accès (listes = contenu du BO, déjà publiques).
Vérifié en écrivant les fiches : `17809937` v2 couvre déjà « k au sommet », `5397c20f` v1 la parabole,
`f381c646` v2 « relier droites et équations » (F03-3, F03-4, F03-10).

Verdict de David (2026-12-01) : « je valide », les 18 fiches telles quelles, question d'accès comprise
(personne ne gagne d'accès). La base `verdicts` de la page est restée vide.

## 5. PR de référentiel (2026-12-01)

Migration `20261201100514_automatismes_lycee_fonctions_renvois.sql` : 2-338, 2-453, 2-350, 2-473, 2-439, 2-442
dans les six listes de 1re et Tle (36 lignes), gardes « présents, non archivés, sans référence », rollback en
commentaire. Prod relue par MCP avant : les six points actifs, 0 référence. Test
`automatismes-lycee-fonctions-renvois.test.ts` vu rouge sans l'`insert` (2 échecs), vert avec ; fixtures des
six seeds à jour, compteurs 1gen 155 → 161, ttechno 130 → 136. Bornes inchangées (rangées par point). Revues : `security-auditor` (Opus) et `code-reviewer`
(Sonnet), aucun finding.

PR #3551 mergée le 2026-12-01 ; `db:migrate` joué (seule migration en attente), 36 renvois vérifiés en prod par MCP.

## 6. Gros lot (2026-12-01)

- Worktree `../ubumaths-wt-automatismes-lycee-fonctions-lot`, branche `feat/automatismes-lycee-fonctions-lot`.
- Quatorze publiés réservés dans `idees-ailleurs-repartition.md` (390baca90b) et exportés de prod (lecture
  seule) : `scripts/questions/automatismes-lycee-fonctions-publies/`.
- Rangement des neufs (relevé MCP) : N1 (2-331) et N2 (2-327) sous « Fonctions > Généralités sur les fonctions >
  appartenance à une courbe » ; N3 (2-348) sous « Fonctions > Fonctions affines > variations et signe ».
- Quatre agents `pedagogy-expert` (Sonnet), un script chacun : `-neufs-a` (N1, N2), `-neufs-b` (N3),
  `-publies-a` (P1 à P7), `-publies-b` (P8 à P14).
- Rejoué par moi : 17 fichiers « importables » (`question:specs`), publiés comparés à un export frais (préfixe
  identique, seules `variations` et `testSpecs` changent, un coup de pouce par ajout). 3 + 23 variations.
- Essai en base locale : N1 à N3 créés en brouillon ; publiés joués par des copies brouillons (variations
  ajoutées seules, puis une copie par variation à dessin : 19). 19 aperçus regardés (`pnpm voir --chrome`) : justes,
  0 erreur de console (seule requête en échec : analytics de Vercel). ⚠️ Le shell de la session exportait
  `PUBLIC_SUPABASE_URL` distante : le serveur de dev hérite de l'environnement, qui prime sur `.env.local`.
  Serveur relancé par `env -u PUBLIC_SUPABASE_URL -u PUBLIC_SUPABASE_ANON_KEY -u SUPABASE_SERVICE_ROLE_KEY`.
- Revue `code-reviewer` (Opus), 1 860 tirages : corrigés par les auteurs : P14 v3 pente nulle à 71 % (rejets) et
  erreur « rapport de B » qui calculait ay/dx ; P13 v4 B hors du cadre (conditions de la v0) ; corrigés mineurs
  (N3 v2 « +0 », P3 v5 « 1x », P4 v11 « +7 ») ; P7 fenêtre resserrée ; libellé de spec P10.
- **À trancher par David** : `15ddcc75` a un délai de 20 s (une image) ; les v4 (deux images combinées) et v5
  (b inconnu puis f(d)) en demandent plus. Relever le délai du modèle, ou garder 20 s.
- Copies d'essai retirées de la base locale : 46 lignes au lieu de 33 (filtre de titre « [essai » / « [une »),
  donc 13 copies locales d'une autre session prises aussi (base locale seulement).
- Corrigé de P3 v5 pour m = 1 : étape du milieu retirée (« x − 6 = 0 ⟺ x = 6 »).
- #3556 mergée le 2026-12-01 (CI verte), worktree retiré.

## 7. Prod et migrations (2026-12-01)

- Worktree `../ubumaths-wt-automatismes-lycee-fonctions-rangement`, branche
  `chore/automatismes-lycee-fonctions-rangement`. Simulation `create-questions` contre la prod : 3 verts.
- David a lancé `create-questions --publier` : 0eb2056b (N1), 1be27ddc (N2), 272665a9 (N3), brouillons au
  niveau 1 ; ids commités.
- Migrations : `20261201125803_…_rangement_tags` (générée), `20261201125814_…_publies_contenu` (générée, 23
  variations sur 14 publiés), `20261201125844_…_niveaux` (à la main, gabarit du bloc des évolutions).
- Niveaux (relevé MCP, brouillons compris) : « appartenance à une courbe » a 2 à 4 → N1 5, N2 6 ; « variations et
  signe » a 1 à 5 → N3 6. Fichiers JSON aux mêmes niveaux.
- Test `questions-automatismes-lycee-fonctions-niveaux.test.ts` : 7 verts ; sans l'update, rouge (« rollback
  refusé : niveaux changés depuis la migration (0 sur 3) »). Tests des migrations générées : verts.
- Délai de `15ddcc75` : David garde 20 s (2026-12-01).
- `security-auditor` (2026-12-01) : 0 bloquant, 0 moyen. Mineurs, laissés tels quels (comportement des
  générateurs, déjà joué) : la garde des niveaux vérifie qu'un nœud est posé, pas lequel ; le contenu saute un
  modèle absent (14 présents, mesuré) ; le contenu met à jour `updated_at` des publiés ; atomicité par fichier
  supposée de `db push`. Aucun HTML, lien ni script dans les 23 variations.
- Migrations de données seules (aucun schéma) : `Doc-inchangée:` dans le commit.
- #3559 mergée le 2026-12-01, `db:migrate` (seules ces trois en attente), état vérifié par MCP : niveaux 5, 6, 6,
  nœuds et tags posés ; 74 variations sur les 14 publiés (51 + 23).

## 8. Relecture (2026-12-01)

- Séries de relecture des 14 publiés complétés, une par niveau (une série n'a qu'un niveau), délais des modèles :
  `scripts/series/{3,2,1_SPE}-relecture-automatismes-fonctions-publies.json` (3, 10 et 1 modèles), simulées contre
  la prod, enregistrées par David (`--publier`) : e1d4b408 (3e), b894f003 (2de), 92bfdf5c (1re spé).
- Brouillons relus par `/dev/modeles?point=2-331` (N1), `?point=2-327` (N2), `?point=2-348` (N3).
- David (2026-12-01) : « je valide les modeles ». Verdicts lus en base (MCP) sur les 17 : aucun « À revoir » ;
  seul verdict, `valide` sur 7efd2e76, daté du 2026-10-28 (antérieur au lot).
- #3562 mergée le 2026-12-01 (séries de relecture et journal), worktree retiré.

## 9. Publication (2026-12-01)

- David a lancé `garde-niveaux-tags.ts`, puis `publier-lot.ts` (simulation, puis `--publier`) : N1, N2, N3
  (0eb2056b, 1be27ddc, 272665a9) relus `published` par MCP.
- Répartition : les 14 modèles publiés réservés sont retirés (migration de contenu jouée avec #3559) ; rubrique
  1A-F « publiée (2026-12-01) ». Skill `automatismes` : blocs évolutions et fonctions marqués « (publié) ».

## 10. Clôture (2026-12-01)

- David : **pas de fiche d'automatismes pour ce bloc** ; go de la clôture.
- Versé dans `couvrir-un-niveau.md` § 3 : renvoi d'un point de 2de absent des listes de 1re et Tle, cas en
  plus d'une ligne couverte = variation d'un publié (délai gardé), fiche refusée ; § 8 : une série de
  relecture par niveau. Journal, relevé et fiches archivés ici ; scripts de lot restés dans
  `docs/wip/questions/`, comme ceux des blocs précédents.
