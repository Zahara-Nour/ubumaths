# Chantier `ecarts-lancer` — `pnpm ecarts lancer`, plusieurs `/prendre-lot` en parallèle

## Reprendre ici

_Mis à jour le 2026-12-05, avant l'ouverture de la PR._

- **État** : commande, tests, skill et doc écrits ; essai réel (`--essai`) juste ; revue faite.
- **Prochaine action** : revue, PR, merge.
- **En attente de David** : rien.
- **Pièges en cours** : aucun.
- **Worktree / branche** : `../ubumaths-wt-ecarts-lancer` · `chore/ecarts-lancer`.

## Demande et décisions (David, 2026-12-05)

- Une commande comme `pnpm outils lancer`, pour lancer plusieurs `/prendre-lot` en parallèle.
- « Je ne veux rien avoir à faire » : la commande range d'abord (session Claude attendue).
- Validé : nom `pnpm ecarts lancer` ; Notes avec « attend » = lot sauté, avec « mathAST » = lot
  mathAST ; `formatdate` garde sa règle (seul, en dernier : 82 fichiers touchés) ; la skill
  continue un lot réservé par la commande et ne range pas ; `/prendre-lot --ranger`.

## Fait

- `scripts/lots/effets.ts` : git, worktree, tmux, communs à `pnpm outils` (repris tel quel).
- `scripts/ecarts/lancer/{logique,index}.ts`, tests `scripts/__tests__/ecarts-lancer.test.ts`.
- Le vrai fichier a montré `\|` dans une note (`mathast-commandes`) : découpe sur les `|` non
  échappés.
- Essai (`pnpm ecarts lancer --essai`) le 2026-12-05 : à ranger V213 V214 V215 ; `variations`
  sauté (attend C10b) ; pris `divers`, `fiches-2`, `evaluations`.
- Revue `code-reviewer` (sans bloquant) : fenêtre de rangement fermée aussi à l'expiration
  (sinon elle bloquait le lancement suivant), titre mathAST en `##` ou `###`, identifiant cité
  comme dans la skill ; doc : l'attente ne vérifie que la citation, `formatdate` retenu par un lot
  qui attend.
