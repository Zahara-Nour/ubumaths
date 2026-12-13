# Chantier `idees-6e-informatique` : rubrique « Pensée informatique » de 6e (6I1)

## Reprendre ici

_Mis à jour le 2026-12-13, après #3936 et `db:migrate`._

- **État** : migrations jouées en prod et vérifiées (3 brouillons rangés sur « Algorithmique > Préalgorithmique », 6-195 sur robot et lutin, tableur sans point ; a8ec4c14 6 variations / 21 specs, 94d75415 6 / 20) · **Prochaine action** : lire les verdicts de David (`question_template_reviews`, `reviewed_at` > 2026-12-13), corriger, puis `publier-lot.ts --dir scripts/questions/idees-6e-informatique-neufs` en simulation, David lance `--publier` ; tableau de répartition (rubrique publiée, réservations levées), versement du journal · **En attente de David** : relecture dans `/dev/modeles?noeud=3854295b-677f-44bc-9eb2-9b5c717c81c8` (5 modèles du nœud ; nouvelles variations : a8ec4c14 v4–v6, 94d75415 v5–v6) · **Pièges en cours** : aucun · **Worktree / branche** : aucun (corrections → nouveau worktree sur `origin/main`)

Page à cocher : https://claude.ai/artifact/4oxwtva7FgL8Fn1rzphoTP (Oui / Non / Autrement + note, collection `verdicts`).

## Phase 0 (2026-11-29)

| Fiche | Idée                                                                                          | Recommandation                    | Point      |
| ----- | --------------------------------------------------------------------------------------------- | --------------------------------- | ---------- |
| F1    | Où arrive le robot : flèches, avance-pivote, sens final, « note la couleur » (figure + A à D) | nouveau modèle, 4 variations      | 6-195 (?)  |
| F2    | Quel tracé fait le lutin (programme Scratch, 4 tracés A à D)                                  | nouveau modèle, 3 variations      | 6-195      |
| F3    | Boucle exécutée à la main, quels programmes tracent un segment, un carré de périmètre P       | 3 variations de a8ec4c14          | 6-196      |
| F4    | Chemin imposé du robot en avance-pivote (couloir de cases grises), idée du bus                | 2 variations de 94d75415          | 6-197      |
| F5    | Formules simples de tableur (suite évolutive, double, moitié, volume, chaîne d'opérations)    | nouveau modèle sans point, 4 var. | sans point |
| F6    | Robot à exécuter, toucher la case d'arrivée                                                   | outil n° 104 (ne bloque rien)     | —          |
| F7    | Formule de tableur jugée en la recalculant                                                    | outil n° 105 (ne bloque rien)     | —          |
| R     | Positions successives en liste, « reculer », coordonnées Scratch, polygones / rebours         | rien                              | —          |

Questions posées : F1, 6-195 (« résultat pour un nombre de départ » lu comme un exemple) ou 6-194 ;
F5, sans point en 6e ou idée en attente pour la 5e / 4e. F3 : la session `idees-3e-algorithmique` avait
proposé 5-106 pour 6I1B-6 ; je propose 6-196.

Question d'accès de la migration : personne ne gagne d'accès, on range des modèles.

## Décisions (2026-12-13)

- David valide la phase 0 : les 7 fiches selon mes recommandations ; **F1 sur 6-195** ; **F5 en modèle
  neuf sans point** (sous-notion d'informatique de 6e). Aucun verdict n'a été enregistré sur la page à
  cocher : la validation est dans la conversation.
- Les outils proposés en F6 et F7 sont livrés depuis la phase 0 : n° 104 (`executer:` et `couleurs:` du
  bloc ` ```robot `, l'élève touche la case d'arrivée, #3463) et n° 105 (bloc ` ```tableur `, formule
  jugée en la recalculant, #3490). Comme la phase 0 le prévoyait, ils remplacent les figures A à D
  (F1 v1, v2, v4 ; F3 v4) et les choix de formules (F5 v2 à v4). Le n° 103 (erreurs prévues sur une case
  texte, #3444) est livré aussi.

## Historique

- 2026-11-29 : rubrique 6I1 réservée (seule libre en 6e), worktree créé. Relevé des 10 exercices dans la
  copie locale ; nos modèles relevés en prod (6-194 à 6-197, 6-210, robots de CM, tableur de 4e et 3e) ;
  blocs ` ```robot `, ` ```scratch `, ` ```choix ` lus dans la doc. Outils n° 104 et 105 notés. Page à
  cocher publiée.
- 2026-12-13 : phase 0 validée par David (F1 sur 6-195, F5 sans point) ; a8ec4c14 et 94d75415 réservés
  (1444badaff). Outils n° 103, 104, 105 livrés depuis la phase 0 (#3444, #3463, #3490, tous dans
  `origin/production`) : F1 v1, v2 en robot à exécuter ; a8ec4c14 v4 sur cases colorées (`couleurs:`) ; F5
  v2 à v4 en bloc ` ```tableur `. Lot écrit (`docs/wip/questions/idees-6e-informatique-{neufs,publies}.py`) :
  scènes tirées et vérifiées en Python (robot dans le quadrillage, couloirs sans raccourci, quatre tracés
  distincts), choisies par une variable `p`. Écarts à la phase 0 : les erreurs prévues ne vont pas sur une
  case choix (refus de `checkTemplate`) → leurs messages passent dans le corrigé (« Pièges ») ; robot et
  tableur jugent eux-mêmes (messages du bloc) ; F5 v3 en quatre colonnes (somme de trois prix, volume,
  prix + livraison) ; F3 v5, v6 à programmes de forme fixe, l'ordre mélangé par la case choix.
  `question:specs` : 20/20, 9/9, 23/23, 21/21, 20/20 vertes, tous tirages réussis. Essai en base locale :
  une copie par variation ajoutée (16), `pnpm voir --chrome` : 0 erreur de console, rendus relus (boucle du
  robot sur cases colorées, programmes Scratch dans un choix, couloir en escalier, tableur à deux
  cellules) ; F2 corrigé (nom des points de départ masqué, lettres alignées). Copies locales supprimées (21).
- 2026-12-13 : #3931, CI rouge (shard serveur 1) sur deux tests du corpus : (1) liste blanche
  (`student-answer-safety.render`) : une réponse attendue écrite en chaîne `{{if:p==…}}` → les indices des
  cases choix passent par des variables (`j`, `j1` à `j3`), comme dans les autres modèles ; (2) garde de
  complexité (`answer-complexity-corpus`) : l'attendu d'une case tableur (JSON de la feuille, 157
  caractères) mesuré alors qu'en prod il est jugé avant la garde (`answer-validator.ts`, construire
  `tableur` avant `isAnswerTooComplex`, et case de type texte) → `tableur` ajouté aux cases exemptées du
  test, comme le robot (premier modèle de tableur du corpus).
- 2026-12-13 : #3931 mergée (CI verte après le correctif). Worktree de rangement ouvert sur `origin/main`.
- 2026-12-13 : David crée les 3 brouillons en prod (4cdf6959, 363058b7, 54fd68a7 ; ids écrits dans le worktree de
  rangement). Migrations générées : rangement (2 tags 6-195, tableur sans tag, nœud « Algorithmique >
  Préalgorithmique ») et contenu (+3 variations à a8ec4c14, +2 à 94d75415, 0 corrigée). Tests
  `migrations-rangement-tags` et `migrations-contenu-publie` verts ; 10 échecs avec les deux migrations vidées.
- 2026-12-13 : `security-auditor` : aucun finding bloquant (écritures bornées aux 5 modèles, gardes de contenu
  exact, variations ajoutées à la fin seulement, aucun accès gagné ni perdu). Non bloquants : verrou bref de
  la coupure du trigger (borné par `lock_timeout`), rollback du rangement qui retire les tags sans revérifier
  (gabarit commun). Index des fixtures laissé par lint-staged remis d'accord avec le commit.

- 2026-12-13 : #3936 mergée ; `migration list --linked` : nos 2 seules en attente ; `db:migrate` joué. Vérifié en
  prod : nœud, tags (6-195 ×2, tableur sans point), a8ec4c14 6 var / 21 specs, 94d75415 6 / 20, publiés.
