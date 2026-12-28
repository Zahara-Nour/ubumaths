# Chantier `notes-de-cours`

## Reprendre ici

_Mis à jour le 2026-12-28, à l'ouverture de la première PR._

- **État** : code, tests, doc et registres faits (ADR 0061), revue et audit corrigés, parcours prof et élève vérifié à l'écran avec un FAUX Drive · **Prochaine action** : merger, jouer la migration (`db:migrate`), puis essai avec le vrai Drive · **En attente de David** : créer le compte robot (Google Cloud), mettre sa clé dans `.env.local` puis sur Vercel (`GOOGLE_NOTES_SERVICE_ACCOUNT_KEY`), lui partager « Élève test » ; `deploy:prod` · **Pièges en cours** : rien n'a encore été essayé contre le vrai Google ; les connecteurs Google de claude.ai ne sont pas le compte de David · **Worktree / branche** : `../ubumaths-wt-notes-de-cours`, `feat/notes-de-cours`

## Demande de David (2026-12-24)

Les notes écrites sur tablette (GoodNotes) pour les élèves particuliers, lisibles en PDF dans leur
espace, sans stockage dans Supabase : les fichiers restent dans le Google Drive de David.

## Décisions

- **Un dossier Drive par élève**, rempli par la sauvegarde automatique de GoodNotes (PDF). Essai de
  David concluant (2026-12-28).
- **Compte robot** (compte de service Google) : David lui partage en « Lecteur » les seuls dossiers
  d'élèves, jamais le dossier « Goodnotes » entier. Sa clé reste sur le serveur.
- **Rubrique à part**, pas un chapitre : « Notes de cours », au-dessus des chapitres.
- **Visible aussitôt** arrivée dans Drive, avec « Masquer » pour le prof (validé le 2026-12-28).
- Supabase ne garde que l'association classe ↔ dossier et les notes masquées.

## Phase 0 (validée le 2026-12-28)

**Accès** : l'élève ACTIF d'une classe lit les PDF du dossier associé à cette classe ; à part lui, le
prof et l'admin seulement. Le lien du cours sans compte ne montre pas ces notes.

**Élève, « Mes cours »** : note modifiée le plus récemment en haut, avec sa date ; les sous-dossiers
servent de titres ; ouvrir ou télécharger, sans compte Google.

**Prof, page de la classe** : choisir un dossier parmi ceux partagés avec le robot, voir son contenu,
confirmer ; un dossier pour une seule classe ; « Masquer » / « Réafficher » ; dissocier (les notes
quittent Chiphre et restent dans Drive).

**Limites et erreurs** : aucun dossier associé → pas de rubrique ; dossier vide → « Pas encore de
notes » ; Google en panne ou partage retiré → « Notes indisponibles pour l'instant », le reste de la
page marche ; élève retiré → plus d'accès ; fichier autre qu'un PDF → ignoré.

## Points techniques

- À chaque ouverture, revérifier que le fichier est bien dans le dossier de la classe et non masqué.
- Envoyer le PDF au fil de l'eau : Vercel refuse les réponses non diffusées de plus de 4,5 Mo.
- Registre RGPD (sous-traitants, traitements) à compléter dans la même PR.

## Historique

- 2026-12-28 : première PR. Constats de l'audit corrigés : un dossier associé à une autre classe,
  rangé dans celui-ci, n'est jamais ouvert ; 30 ouvertures par minute. Revue : un gros PDF n'est plus
  coupé à 50 s, le choix du dossier est oublié après association.

## À vérifier avec le vrai Drive

- Masquer une note, la modifier sur la tablette : reste-t-elle masquée ? (Le masquage suit
  l'identifiant du fichier ; si GoodNotes recrée le PDF, il faudra masquer par nom.)
- Une note de plus de 4,5 Mo s'ouvre-t-elle en prod ?
