---
title: Lot d'écarts python-2
date: 2026-12-20
status: en cours
---

# Lot d'écarts `python-2`

## Reprendre ici

- **État** : L210, V316 et L209 (option B) corrigés, tests rouges puis verts, doc à jour, commités sur la branche. Revues `code-reviewer` + `security-auditor` lancées le 2026-12-20.
- **Prochaine action** : traiter les findings des revues, pousser, ouvrir la PR, `pnpm pr:merger`, puis clore le lot (registre, `ecarts-lots.md` : L209 reste ouvert dans « Suspendus » pour la partie « vraiment secret »).
- **En attente de David** : rien.
- **Pièges** : `docs:check-a-jour` exige `Doc-inchangée:` pour `components.md` (fait dans le commit de doc).
- **Worktree** : `../ubumaths-wt-ecarts-python-2`, branche `fix/ecarts-python-2`.

## Écarts

### V316 — « Non enregistré » dès l'ouverture d'un carnet

Cause : l'effet d'autosave de `NotebookView.svelte` part d'une empreinte vide
(`previousCellsHash = ''`). Au premier passage, les cellules du carnet chargé
diffèrent de cette empreinte vide : il appelle `markModified()` et programme une
sauvegarde. Le carnet s'affiche donc « Non enregistré », puis s'enregistre
5 secondes plus tard sans que personne n'ait rien changé (date de modification
avancée à chaque ouverture).

Phase 0 posée le 2026-12-20 (ouvert → heure du dernier enregistrement, rien
n'est enregistré ; on tape → « Non enregistré » puis autosave ; lecture seule
inchangée). David : « je te suis ». Corrigé : l'effet d'autosave prend l'empreinte
du carnet chargé comme référence quand l'id du carnet change. Test de rendu
`carnet-ouvert-non-modifie.svelte.test.ts` (rouge : « Non enregistré » ; vert),
avec le cas « je tape → autosave ».

### L210 — clonage d'un modèle d'élève par l'API

Corrigé : la route lit le rôle de l'auteur et applique `filterGalleryTemplates` ;
modèle d'élève ou auteur illisible → 404 comme un modèle introuvable. Test rouge
puis vert (`from-template/[templateId]/__tests__/server.test.ts`).

### L209 — tests cachés non secrets

Les tests cachés ne peuvent être secrets que si on les fait tourner hors du
navigateur de l'élève, donc Python côté serveur : déclaré NO-GO le 2026-08-27
(`docs/archive/wip/python-server-recheck-progress.md`). Question posée à David :
(A) Python côté serveur ; (B) boucher seulement la fuite par l'espace de noms
(test caché dans un espace de noms jetable) et suspendre le reste ; (C) tout suspendre.
Recommandation : B. David, le 2026-12-20 : « je te suis ».

Corrigé (B) : `runUnitTestBehavior` appelle la fonction dans un `dict()` jetable
et compare dans un second ; rien n'est plus injecté dans le namespace de l'élève.
Test réel Pyodide « L209 » (`exercise-validation-real.svelte.test.ts`) : rouge
(1764 ressortait par l'erreur du test visible), puis vert. La partie « tests
vraiment secrets » reste ouverte, à ranger dans « Suspendus » à la clôture.
