# Chantier `notes-de-cours`

## Reprendre ici

_Mis à jour le 2026-12-28, après #4778._

- **État** : #4778 mergée, migration jouée en prod ; tout est vérifié avec un FAUX Drive, rien encore contre le vrai · **Prochaine action** : dans un worktree neuf, mettre la clé (base64) dans `.env.local` sous `GOOGLE_NOTES_SERVICE_ACCOUNT_KEY`, essayer avec « Élève test », puis la clé sur Vercel · **En attente de David** : copier la clé du compte robot sur le Mac mini (`~/chiphre-notes-cle.json`), partager « Élève test » en Lecteur avec `chiphre-notes` ; plus tard la clé sur Vercel et `deploy:prod` · **Pièges en cours** : `~/Downloads` est illisible par Claude (macOS) ; ne jamais afficher la clé ; les connecteurs Google de claude.ai ne sont pas le compte de David · **Worktree / branche** : aucun (retirés au merge)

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
