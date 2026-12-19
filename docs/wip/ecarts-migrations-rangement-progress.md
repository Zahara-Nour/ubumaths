# Lot d'écarts `migrations-rangement` (L199, C69)

## Reprendre ici

- **État** : L199 (1) corrigé (garde « encore en brouillon », test rouge puis vert) ; L199 (2)
  faux, à clore sans code ; C69 corrigé (générateur + les deux migrations de déplacement citées).
  Rien de mergé.
- **Prochaine action** : la réponse de David sur L199 (3), puis PR.
- **En attente de David** : L199 (3), voir « Question » ci-dessous.
- **Pièges** : `tests/helpers/database/migration-rollback.ts` refuse tout contrôle de transaction
  dans un rollback en commentaire (un `commit;` validerait la transaction du test).
- **Worktree** : `../ubumaths-wt-ecarts-migrations-rangement`, branche
  `fix/ecarts-migrations-rangement`.

## Vérification des écarts (2026-12-19)

- **L199 (1)** réel : la garde de `sqlRangement` ne regardait pas `status`. Ajout du refus
  « modèles plus en brouillon depuis le relevé » ; test d'intégration du cas synthétique (les
  fixtures rejouent des migrations déjà en prod, écrites avant la garde).
- **L199 (2)** faux : `classification_nodes_sibling_name_key` n'est pas partiel (nom unique parmi
  les frères, archivés compris). Le chemin désigne un seul nœud ; le filtre `archived_at` dans le
  rollback ne lèverait aucune ambiguïté et empêcherait de défaire un modèle dont le nœud a été
  archivé depuis.
- **C69** confirmé (journaux archivés : « une transaction implicite par fichier »). Commentaire
  réécrit dans le générateur et dans 20261214113828, 20261215101717 (commentaire seul, rien ne
  change en base). Les migrations plus anciennes qui portent la même phrase restent telles
  quelles : histoire, plus copiées.

## Question (L199 (3))

Un rollback en commentaire désactive le trigger `updated_at`, puis le réactive. Collé en partie
dans l'éditeur SQL, il peut laisser le trigger éteint. Le registre propose `BEGIN`/`COMMIT` dans
le bloc ; la règle du dépôt l'interdit (le bloc se joue dans la transaction de l'appelant).
