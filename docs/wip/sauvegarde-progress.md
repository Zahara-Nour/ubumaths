# Chantier `sauvegarde` : sauvegarde automatique de la base, progression

## Reprendre ici

_Mis à jour le 2026-12-24, avant toute PR._

- **État** : phase 0 proposée le 2026-12-08, **pas validée** ; aucun code, aucun worktree. La base de
  prod n'a aujourd'hui aucune sauvegarde (offre gratuite de Supabase, rien de notre côté).
- **Prochaine action** : reposer à David les quatre questions ouvertes, une par message, puis ouvrir
  le worktree `sauvegarde`.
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

## Phase 0 proposée, PAS validée par David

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
