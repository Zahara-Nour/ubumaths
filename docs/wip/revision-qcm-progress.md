# Révision en QCM — journal

## Reprendre ici

- **État** : chantier ouvert le 2026-12-17, **rien fait** : ni relevé, ni phase 0, ni code.
- **Prochaine action** : relevé (ce qui existe déjà, combien de modèles publiés ont des erreurs
  prévues en prod, MCP Supabase en lecture), puis **phase 0** : comportements et questions à David,
  en mots simples avec un exemple. Ne rien coder avant ses réponses.
- **En attente de David** : rien encore.
- **Pièges** : le QCM des séries existe déjà (idée 4 d'`idees-format`) : le reprendre, ne pas le
  refaire. La saisie en révision vient d'être livrée (#4196) : bâtir dessus.
- **Worktree** : `../ubumaths-wt-revision-qcm`, branche `feat/revision-qcm`.

## Origine

Demande de David (2026-12-17) après le chantier `revision-saisie` (#4196, mergé le 2026-12-16), qui
a ajouté « Lancer en flash-cards » / « Lancer en mode saisie » aux révisions. L'ancien futur
chantier s'intitulait « Révision espacée en saisie (ou en QCM) » : reste le QCM.
Journal du chantier précédent : [revision-saisie](../archive/wip/revision-saisie-progress.md).

## Ce qui est déjà décidé (pour les séries, idée 4 d'`idees-format`)

Journal : [idees-format § Idée 4](../archive/wip/idees-format/idees-format-progress.md).

- Une case à **erreurs prévues** peut se répondre en QCM : la bonne réponse et jusqu'à 3 erreurs
  prévues, mélangées, sans doublon de valeur ; cliquer une erreur prévue affiche son message.
- QCM seulement pour une question à **une seule case** ; **2 erreurs prévues au moins**, sinon la
  question reste en saisie ; l'auteur peut interdire (« Jamais en QCM », `neverChoice`).
- Réussite en QCM = **demi-réussite** pour la mémoire de révision (`answered_as_choice`).
- Code et doc : `mayBeChoice(variation)`, `docs/systeme/questions.md` (vers les lignes 2498-2560),
  `docs/systeme/srs.md` (« Une réponse en QCM… est une demi-réussite », note ⁴).

## Ce que fait la révision aujourd'hui

- `ReviewLaunchButtons.svelte` (deux liens), `?mode=saisie` lu par `reviewModeOf`
  (`src/lib/navigation/return-links.ts`), `ReviewSession.svelte` (`answerMode` `flash` / `typing`).
- La note part de `/api/srs/review/submit` (ou du chapitre), avec `withHelp` pour la
  demi-réussite ; rien encore pour « répondu en QCM ».

## Questions probables de la phase 0 (à confirmer par le relevé)

- Troisième bouton « Lancer en QCM », ou QCM proposé dans le mode saisie quand la question s'y
  prête ?
- Question sans erreurs prévues assez nombreuses dans une séance en QCM : en saisie, ou en
  flash-card ?
- Demi-réussite : comment le `submit` de la révision la reçoit-il (comme `withHelp`, ou un champ à
  part) ?
