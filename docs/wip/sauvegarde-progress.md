# Chantier `sauvegarde` : sauvegarde automatique de la base, progression

## Reprendre ici

_Mis à jour le 2026-12-30, avant toute PR._

- **État** : phase 0 proposée le 2026-12-08, **pas validée** ; aucun code, aucun worktree. La base de
  prod n'a aujourd'hui aucune sauvegarde (offre gratuite de Supabase, rien de notre côté).
- **Prochaine action** : faire valider la phase 0 du lot A (section « Lot A »), puis ouvrir le
  worktree `sauvegarde` ; ensuite reposer les quatre questions ouvertes du lot B, une par message.
- **En attente de David** : validation de la phase 0, durée de conservation, mot de passe du
  chiffrement, Time Machine (section « Questions ouvertes »).
- **Pièges en cours** : la procédure à trois fichiers de septembre ne suffit plus telle quelle
  (section « Mesuré en prod ») ; elle n'a jamais été jouée contre la prod.
- **Worktree / branche** : aucun.

## Pourquoi

David va inscrire ses classes entières (élèves mineurs) et demande, le 2026-12-08, de quoi sauvegarder
régulièrement la base et la régénérer après un piratage. Point de départ : la procédure de
restauration testée en local le 2026-09-29,
[procedure-restauration.md](../pratiques/procedure-restauration.md). Chantier remis à plus tard par
David le jour même, journal créé à sa demande le 2026-12-24.

## Tranché par David (2026-12-08)

- Perte acceptable : **une journée** → une sauvegarde par nuit suffit.
- Offre Supabase : **gratuite** → aucune sauvegarde côté Supabase, pas de restauration à la minute.
  La sauvegarde du Mac mini sera le seul filet.
- Lieu : **le Mac mini seulement**, pas de seconde copie ailleurs.

## Mesuré en prod le 2026-12-08 (lecture seule)

- Base : 126 Mo. Fichiers déposés : 408 fichiers, 42 Mo, dans 5 compartiments (`chapter-documents`,
  `question-images`, `exercise-images`, `vip-card-images`, `parody-evaluations`).
- Tâches `pg_cron` : les 8 relevées dans la procédure de restauration, inchangées.
- ⚠️ **La procédure à trois fichiers ne suffit plus telle quelle** : `auth.users` porte 2
  déclencheurs du projet (`on_auth_user_created`, `guard_child_account_domain_trg`) et `storage`
  compte 30 règles d'accès (4 en septembre). La requête `extraire-hors-public.sql` prend aussi les
  déclencheurs de Supabase lui-même sur `storage.buckets` et `storage.objects`
  (`protect_*`, `enforce_*`, `wake_lifecycle_*`, `update_objects_updated_at`) : à filtrer, ne pas les
  rejouer.

## Recontrôlé le 2026-12-30 (prod en lecture seule, 348 migrations depuis le 2026-12-08)

- Base : **166 Mo** (126), 279 tables dans `public`, 99 comptes. Fichiers : 409, 42 Mo ; **8
  compartiments** dont 3 vides (`bug-report-screenshots`, `chat-attachments`, `message-attachments`).
- Inchangé : les 8 tâches `pg_cron`, les 2 déclencheurs de `auth.users`, les 30 règles de `storage`,
  aucun secret dans `vault`. Aucune migration récente ne crée de tâche, de schéma ni d'extension.
- ⚠️ **La politique de confidentialité (v1.9, § 7) parle des sauvegardes** : « jusqu'à leur
  remplacement par notre hébergeur ». Faux dès la première sauvegarde du Mac mini : la durée de
  conservation devient un engagement publié (politique, `registre-traitements.md`, `aipd-dpia.md`,
  `registre-sous-traitants.md`, qui disent encore « sauvegardes automatiques Supabase »).
- ⚠️ **Effacements** (chantier conformité, décembre) : suppression de compte, purges du dimanche,
  effacements nocturnes des jeux, 6 tâches planifiées du site (`vercel.json`). Une restauration fait
  revenir ce qui a été effacé depuis la sauvegarde : la fiche doit rejouer les purges et les
  suppressions de compte demandées entre-temps.
- La base change en continu (tâches toutes les 10 min et toutes les heures) : la répétition ne peut
  pas comparer à la prod du moment, seulement aux comptes relevés à l'heure de la sauvegarde.
- Hors de la base, donc hors sauvegarde : les notes de cours (Drive du prof, ADR 0061). Sa clé de
  compte de service s'ajoute aux clés à changer après un piratage.
- Ne pas confondre avec « Sauvegarde / restauration de la banque d'exercices » de l'admin
  (`admin/exercise-backup.ts`) : autre outil, exercices seulement.

## Lot A (décidé par David le 2026-12-30) : les deux banques sur la page admin, AVANT la nuit (lot B)

- Demande : sauvegarde **complète** de la banque d'exercices, et aussi de la banque de modèles de
  questions. Ordre tranché : A (bouton sur `/dashboard/admin/backup`) d'abord, B (sauvegarde de nuit
  du Mac mini + commande qui extrait une banque) après.
- Vérifié le 2026-12-30 : la sauvegarde admin des exercices (`admin/exercise-backup.ts`) emporte les
  1 269 exercices, toutes leurs versions, la note hors programme et le rangement ; **pas les
  images** (`exercise-images`, 95 fichiers, 4,5 Mo), ni les fiches. Restauration : `skip` ou
  `replace`, jamais de suppression.
- Modèles de questions : **aucun outil**. 7 308 modèles (7 173 publiés), 7 546 rattachements
  (`question_template_points`), nœud de rangement, 254 images (`question-images`, 8,1 Mo).
  `export-question-templates.ts` : par identifiants, sans rangement, sans restauration ;
  `backup-questions.sh` : périmé.
- Phase 0 du lot A : proposée à David le 2026-12-30, **pas validée**.

## Phase 0 du lot B (nuit) proposée, PAS validée par David

- Chaque nuit (tâche de nuit du Mac mini) : structure, données, objets hors `public` et fichiers
  déposés, dans un dossier daté et chiffré hors du dépôt ; contrôle que la sauvegarde n'est pas vide
  (comptes et lignes proches de la veille) ; échec → notification et rouge dans `pnpm nuit`, les
  sauvegardes précédentes intactes ; ménage automatique au-delà de la durée de conservation.
- Répétition (une commande à créer, rejouée chaque semaine) : restauration de la dernière sauvegarde dans
  une base isolée du Mac mini, comparaison table par table avec la prod.
- Restauration réelle : fiche pas à pas (maintenance, changement de toutes les clés, restauration,
  vérification, réouverture, déclaration à la CNIL sous 72 h si fuite) ; la commande qui écrit en prod
  est lancée par David, répétée d'abord sur un second projet Supabase gratuit vide.

## Questions ouvertes (à reposer, une par une)

1. Valides-tu ces comportements ?
2. Durée de conservation des sauvegardes (proposé : 30 jours) ?
3. Mot de passe du chiffrement : trousseau du Mac mini + une copie chez David ?
4. Le Mac mini est-il lui-même sauvegardé (Time Machine) ?

## Journal

- 2026-12-08 — Demande de David. État des lieux, mesures de prod en lecture seule, phase 0 proposée,
  trois points tranchés. David remet le chantier à plus tard.
- 2026-12-24 — Journal créé à la demande de David (les notes étaient dans la procédure de
  restauration et dans la liste des futurs chantiers).
- 2026-12-30 — Reprise. À la demande de David, recontrôle de ce qui a changé sur le site avant de
  répondre aux questions (section « Recontrôlé le 2026-12-30 »).
- 2026-12-30 — David demande une sauvegarde complète des deux banques : lot A (page admin) d'abord,
  lot B (nuit) après. Outil existant vérifié, phase 0 du lot A proposée.
