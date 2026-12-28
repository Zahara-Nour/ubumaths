# Chantier `notes-de-cours`

## Reprendre ici

_Mis à jour le 2026-12-28, avant la première PR._

- **État** : phase 0 validée par David, rien de codé · **Prochaine action** : migration et ses tests d'intégration (rouges d'abord), puis lecture de Drive, page élève, page prof · **En attente de David** : créer le compte robot Google (à guider pas à pas) · **Pièges en cours** : les connecteurs Google de claude.ai ne sont pas le compte de David, ne pas s'en servir · **Worktree / branche** : `../ubumaths-wt-notes-de-cours`, `feat/notes-de-cours`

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
