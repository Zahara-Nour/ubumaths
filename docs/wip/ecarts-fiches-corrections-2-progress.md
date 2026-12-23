# Lot ecarts-fiches-corrections-2 — les corrections d'une fiche distribuée (L241, L242)

## Reprendre ici

_Mis à jour le 2026-12-23, après #4509._

- **État** : L241 corrigé et mergé (#4509), en ligne au prochain `deploy:prod`. L242 reproduit, pas corrigé.
- **Prochaine action** : dès la réponse à Q2, PR 2 = migration de L242 (le déclencheur copie les réglages au lieu de
  les déplacer), avec le test rouge à reprendre : `git show 340df4dc59` (`versions-fiche-ancien-membre.test.ts`).
- **En attente de David** : Q2, comportements B6 à B8 (posée le 2026-12-23).
- **À la clôture** : L241 au registre et dans « Attend David » (`deploy:prod`), comme les autres correctifs mergés.
- **Pièges** : `versions-fiche-affectations.test.ts` attend l'ancien comportement (réglages déplacés, effacés) : à
  adapter. MCP Supabase refusé (session sans jeton, L240) : comptes en prod non refaits.
- **Worktree / branche** : retirés après #4509 ; à recréer (`../ubumaths-wt-ecarts-fiches-corrections-2`).

## Constat (2026-12-23)

- **L241** : la case « Activer la consultation en ligne » (`WorksheetAssignmentForm.svelte`) n'écrit que
  `show_corrections`. Dans la route de copie de l'élève et ses modules de correction, ce champ ne sert qu'aux
  corrections : l'élève lit sa fiche en ligne, case cochée ou non.
  - Décochée (défaut), puis mode « Programmé » ou « Immédiat » : `getCorrectionReleaseStatus` ignore le champ, le prof
    lit « Visibles », l'élève ne reçoit rien. « Publier » (mode manuel) l'allume, donc marche.
  - En modification, la décocher alors que les corrections sont publiées les coupe, sans le dire.
- **L242** : reproduit dans `tests/integration/versions-fiche-ancien-membre.test.ts` (« reste masquée pour l'ancien
  membre »). Le déclencheur `worksheet_assignment_move_settings` déplace le réglage sur la ligne de la v2 ; Léa, qui lit
  la v1, retombe sur le défaut « visible ». Tom (v2) : toujours masquée.
- **Prod** : relevé du 2026-12-22 (chantier `corrections-fiches`) : 12 distributions, 9 corrections libérées, 3 coupées.

## Comportements proposés (à valider)

L241 (Q1, **validés par David le 2026-12-23**) :

- **B1** La case disparaît du formulaire ; la fiche reste lisible en ligne, comme aujourd'hui.
- **B2** Mode « Immédiat » enregistré : l'élève voit les corrections. « Programmé » : à la date choisie.
- **B3** Mode « Manuel » : rien avant « Publier », comme aujourd'hui.
- **B4** « Visibles » s'affiche seulement si l'élève les reçoit.
- **B5** Distributions existantes : rien ne s'ouvre tout seul ; il faut un geste du prof. Modifier le titre ou les dates
  ne touche plus aux corrections.

L242 (Q2) :

- **B6** Correction masquée avant le changement de version : elle reste masquée pour l'ancien membre.
- **B7** Il garde les réglages du jour du changement ; ceux que le prof change ensuite valent pour la nouvelle version.
- **B8** Exercice absent de la nouvelle version, puis revenu : réglage par défaut (Q14, inchangé).

Piste L242 : le déclencheur copie les réglages au lieu de les déplacer (migration additive : fonction remplacée).
Question d'accès : personne ne lit plus qu'avant ; l'ancien membre ne lit plus une correction masquée.

Revue des deux PR : `code-reviewer` + `security-auditor`.

## PR 1 (L241) : revues et vérification à l'écran (2026-12-23)

- `code-reviewer` et `security-auditor` : rien de bloquant. Corrigé après leur passage :
  - dates : le champ rouvert affichait l'heure UTC ; enregistrer avançait la publication programmée (et « Disponible à
    partir de », « Visible jusqu'au » dans le formulaire) d'une ou deux heures. `toDatetimeLocal` ;
  - aperçu « vue élève » du prof : le badge suit la date, pas l'interrupteur seul ;
  - « Masquer » : un refus de la base n'est plus annoncé comme fait.
- Laissé : une date passée restée en base est préremplie en mode « Programmé » (elle se voit, il faut « OK »).
- À l'écran (base locale, comptes fictifs) : « Immédiat » coupé, élève 0 correction sur 11, prof « Masquées » ; « OK »,
  prof « Visibles », élève 11 sur 11 et badge ; modification de la distribution, corrections inchangées.
