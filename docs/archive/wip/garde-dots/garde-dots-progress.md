# Chantier `garde-dots`

## Reprendre ici

_Mis à jour le 2026-11-29, après #3421 : chantier clos, journal versé._

- **État** : clos, #3421 mergée ; garde (`src/lib/questions/validators/dots-command.ts`, lue par `checkTemplate`) ; 12 tests verts, revue faite ; doc `docs/systeme/questions.md` § 4 à jour.
- **Prochaine action** : aucune.
- **En attente de David** : rien.
- **Pièges en cours** : 35 fichiers de `scripts/questions/` portent encore `\dots` (copies pas fiables, cf. `dots-ldots`) : les réimporter tels quels sera refusé, c'est voulu.
- **Worktree / branche** : aucun (retirés par `pr:merger`).

---

## Historique

### 2026-11-29 — phase 0

Suite de `dots-ldots` (archivé) : rien n'empêchait un nouveau modèle de réintroduire `\dots`.

- Lieu : `checkTemplate` (publication d'un modèle seul ou par lot via `templatePublicationErrors`,
  scripts d'import). Pas `validateTemplate` : elle tourne aussi à la génération, un modèle touché
  ne donnerait plus de question du tout.
- Comportements : refus à la publication, raison unique qui nomme chaque endroit ; champs lus = tout
  ce qui s'affiche (titre, description, valeurs communes, options, variations, réponses attendues) ;
  specs ignorées ; `\ldots`, `\cdots`, `\vdots`, `\ddots`, `\dotsc`, `\dotsb` passent.
- Question « publication seule ou dès l'enregistrement d'un brouillon ? » : recommandation de Claude
  (publication seule), David : « je te suis ».

### 2026-11-29 — tests puis garde

- `check-template-dots.test.ts` : 6 rouges sans la garde (les 3 cas « passe » verts), puis 10 verts
  (dont la raison remontée par `templatePublicationErrors`).
- 19 fichiers de tests qui passent par `checkTemplate` / la publication : 1 527 verts.
- Revue `code-reviewer` (Sonnet) : 1 bloquant, la consigne (`exerciseInstruction`, affichée avant
  l'énoncé) n'était pas lue → ajoutée + test ; test du mot « dots » sans barre ajouté. 12 verts.
  Chemins de publication vérifiés : POST, PUT, publication par lot passent tous par
  `templatePublicationErrors`.
- `check:incremental` 0 erreur ; `types:cliquet` tenu.
- #3421 mergée (CI verte). Journal versé ; le durable est dans `docs/systeme/questions.md` § 4.
