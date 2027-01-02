# Chantier `sauvegarde` : sauvegarde automatique de la base, progression

## Reprendre ici

_Mis à jour le 2027-01-02, jeton Supabase de la nuit (branche `fix/sauvegarde-jeton`)._

- **État** : lot A mergé (#4907). Lot B1 mergé (#4940) : sauvegarde chiffrée chaque nuit, ménage
  strict à 30 jours, répétition de restauration par semaine dans la pile de test fermée au réseau.
  Entrée « Sauvegarde » au menu admin (#4949) et page réorganisée en deux cartes, « Sauvegarde des
  banques » (#4957) : mergées, en prod au prochain `deploy:prod`. Pas vérifié : une vraie
  restauration depuis la page réorganisée. À trancher : aperçu avant restauration des exercices.
  Lot B2 pas commencé. Mot de passe rangé dans le trousseau (2026-12-31). Les nuits des 1er et 2 janvier
  ont échoué : sous launchd, sans `SUPABASE_ACCESS_TOKEN`, la CLI attendait une autorisation du
  trousseau. Corrigé par la PR de `fix/sauvegarde-jeton`. Pas encore vu : une nuit réussie.
- **À vérifier** : après le merge, `git pull` du dépôt principal (la nuit part de lui), puis la ligne
  « Sauvegarde de la base » du `pnpm nuit` suivant.
- **Prochaine action** : lot B2, la commande de restauration réelle et la fiche « piratage »
  (phase 0 validée). Il faut un second projet Supabase vide, que David seul peut créer.
- **En attente de David** : créer le second projet Supabase vide pour B2 (« plus tard », dit le
  2026-12-31).
- **Pièges en cours** : `--essai` lit la base locale ; `--essai --prod` lit les vraies données,
  seulement pour une raison dite à David. La politique v1.15 n'est en ligne qu'au prochain
  `deploy:prod`. La prod a un Supabase plus récent que la pile locale (`auth.one_time_tokens`).
- **Worktree / branche** : aucun (retirés au merge) ; B2 = nouveau worktree `ubumaths-wt-sauvegarde`.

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
- Phase 0 du lot A : **validée par David le 2026-12-30** (« oui, je valide, vas-y »). Comportements :
  deux sauvegardes séparées sur la page (exercices avec images ; modèles avec rangement, points et
  images) ; comptes affichés avant le téléchargement ; restauration avec `RESTAURER`, « garder » ou
  « remplacer », jamais de suppression, modèle supprimé revenu avec le même identifiant, image
  présente jamais touchée, bilan par catégorie ; « remplacer » annonce le nombre de modèles publiés
  touchés ; point ou nœud disparu → modèle revenu sans lui, signalé ; fichier abîmé, d'une autre
  banque ou trop gros → refus avant toute écriture ; échec en route → relancer finit sans doublon ;
  image illisible à la sauvegarde → échec avec son nom. Fiches (`worksheet_exercises`) hors lot A.
- Fait : pas de migration ; archive `.zip` assemblée dans le navigateur (la banque de modèles pèse
  ~45 Mo de texte, l'hébergeur plafonne à 4,5 Mo par requête) ; détail versé dans
  `docs/systeme/comptes-classes-ecoles.md` § « Admin : sauvegarde des exercices, réglages ».
- Vérifié à l'écran le 2026-12-30 (base locale, page réelle, Chrome sans tête) : sauvegarde de
  7 132 modèles et 254 images en 7 s (13,6 Mo) ; un modèle et une image supprimés exprès reviennent
  à l'identique ; archive des exercices : 532 exercices, 95 images ; 0 erreur de console.
- Revues du 2026-12-30, toutes traitées : accès des six routes testé par de vraies sessions ; tout
  le fichier validé avant le premier lot ; panne au milieu des rattachements → modèle neuf retiré
  et relançable ; points remis si « remplacer » est refusé ; marqueur de dossier vide ignoré et tout
  fichier du compartiment sauvegardé ; SVG remis seulement côté exercices ; page tolérante à un
  stockage illisible. Non fait, assumé : références relues à chaque lot (72 lots, mesuré court).
- **Tranché par David le 2026-12-30 : l'avertissement est gardé** (pas de refus). Rappel : l'audit de sécurité demandait de repasser chaque modèle restauré par
  le schéma de l'éditeur. Non fait : 2 modèles réels sur 7 132 (un publié à plus de 50 variations,
  un à énoncé vide) ne reviendraient plus. À la place, ils reviennent avec un avertissement dans le
  bilan. Si David préfère le refus, c'est `editorRefusal` dans `question-backup.ts` : passer de
  l'avertissement à l'échec.

## Phase 0 du lot B (nuit), validée par David le 2026-12-30

- Chaque nuit (tâche de nuit du Mac mini) : structure, données, objets hors `public` et fichiers
  déposés, dans un dossier daté et chiffré hors du dépôt ; contrôle que la sauvegarde n'est pas vide
  (comptes et lignes proches de la veille) ; échec → notification et rouge dans `pnpm nuit`, les
  sauvegardes précédentes intactes ; ménage automatique au-delà de la durée de conservation.
- Répétition (une commande à créer, rejouée chaque semaine) : restauration de la dernière sauvegarde dans
  une base isolée du Mac mini, comparaison table par table avec la prod.
- Restauration réelle : fiche pas à pas (maintenance, changement de toutes les clés, restauration,
  vérification, réouverture, déclaration à la CNIL sous 72 h si fuite) ; la commande qui écrit en prod
  est lancée par David, répétée d'abord sur un second projet Supabase gratuit vide.

## Lot B1 : sauvegarde de nuit et répétition (2026-12-31)

- **Tranché par David le 2026-12-31** : répétition dans la **pile de test existante** (pas de
  troisième base).
- **Découpage** (le mien, à dire à David) : B1 = sauvegarde de nuit, contrôle, ménage, répétition,
  docs et registres ; B2 = commande de restauration réelle (vers un projet Supabase) et fiche pas à
  pas « piratage ». B2 ne peut pas se prouver sans un second projet Supabase vide, que David crée.
- **Fait** : `pnpm sauvegarde` (`scripts/sauvegarde/`), étape 0 de `pnpm nuit`, doc
  [sauvegarde-de-nuit.md](../pratiques/sauvegarde-de-nuit.md), politique v1.15 (§ 7 : 30 jours),
  trois registres.
- **Trouvé à l'essai** (détail dans la doc) : la procédure de septembre ne se rejoue plus telle
  quelle (`COPY` sans ligne refusé sur `storage.buckets_vectors`, noms courts dans les définitions
  des déclencheurs, tables hors `public` plus nombreuses) ; la prod a une colonne de Supabase que
  la pile locale n'a pas (`auth.one_time_tokens.link_token_hash`).
- **Mesuré le 2026-12-31 sur la prod** (lecture seule, essai effacé) : 99 comptes, 314 tables,
  104 104 lignes, 409 fichiers, 64,2 Mo chiffrés, 2 min 38 répétition comprise.
- **Non vérifié** : le lancement par launchd d'une vraie nuit (trousseau, `gpg`).

## Questions ouvertes (à reposer, une par une)

1. ~~Valides-tu ces comportements ?~~ **Oui** (2026-12-30).
2. ~~Durée de conservation des sauvegardes ?~~ **30 jours** (2026-12-31). Engagement publié : à
   écrire dans la politique de confidentialité (§ 7) et les trois registres, dans la PR du lot B.
3. ~~Mot de passe du chiffrement ?~~ **Trousseau du Mac mini seul, pour l'instant** (2026-12-31). La
   copie hors du Mac mini : autre chantier, inscrit dans [futurs-chantiers.md](futurs-chantiers.md).
   Limite à écrire dans la fiche de restauration : Mac mini perdu = sauvegardes illisibles.
4. ~~Le Mac mini est-il lui-même sauvegardé ?~~ **Non, pas de Time Machine pour l'instant**
   (2026-12-31). Les sauvegardes de nuit n'existent donc qu'en un exemplaire : à écrire dans la fiche.

## Journal

- 2026-12-08 — Demande de David. État des lieux, mesures de prod en lecture seule, phase 0 proposée,
  trois points tranchés. David remet le chantier à plus tard.
- 2026-12-24 — Journal créé à la demande de David (les notes étaient dans la procédure de
  restauration et dans la liste des futurs chantiers).
- 2026-12-30 — Reprise. À la demande de David, recontrôle de ce qui a changé sur le site avant de
  répondre aux questions (section « Recontrôlé le 2026-12-30 »).
- 2026-12-30 — David demande une sauvegarde complète des deux banques : lot A (page admin) d'abord,
  lot B (nuit) après. Outil existant vérifié, phase 0 du lot A proposée.
- 2026-12-30 — Lot A : phase 0 validée, worktree ouvert, code, tests (unitaires et intégration),
  vérification de bout en bout sur la base locale, doc système, revues lancées.
- 2026-12-30 — PR #4907 mergée (lot A). Reste la question de l'éditeur, puis le lot B.
- 2026-12-30 — David tranche : un modèle que l'éditeur refuserait revient avec un avertissement.
  Recommandations données pour le lot B, ses quatre questions restent à poser une par une.
- 2026-12-31 — David valide la phase 0 du lot B et retient 30 jours de conservation. Restent le mot
  de passe du chiffrement et Time Machine.
- 2026-12-31 — David : mot de passe dans le trousseau du Mac mini seul pour l'instant, la suite dans
  un autre chantier (inscrit aux futurs chantiers).
- 2026-12-31 — David : pas de Time Machine sur le Mac mini. Les quatre questions du lot B sont
  tranchées, worktree `ubumaths-wt-sauvegarde-nuit` ouvert.
- 2026-12-31 — David : répétition dans la pile de test existante. Lot B1 codé, essai complet réussi
  sur la base locale puis sur la prod en lecture seule.
- 2026-12-31 — Revues de B1 traitées : blocages et délais des processus, ménage après la répétition,
  verrou, base de test fermée au réseau avant de recevoir les données (trouvé par l'audit), essai
  local par défaut. Reste la question des 30 jours, posée à David.
- 2026-12-31 — David tranche : **ménage strict à 30 jours**, quoi qu'il arrive (avant la sauvegarde,
  et seul quand elle est coupée). La politique garde « gardées 30 jours ».
- 2026-12-31 — Essais de la nuit qui ont restauré les vraies données dans la base de test avant sa
  fermeture au réseau : David tranche, **rien à déclarer**. Question close.
- 2026-12-31 — Mot de passe du chiffrement rangé par David dans le trousseau du Mac mini (élément
  vérifié présent, contenu non lu).
- 2026-12-31 — David ne trouve pas la page dans l'administration : elle n'a jamais eu d'entrée au menu. Entrée « Sauvegarde » ajoutée au menu admin (`dashboard-nav.ts`), vue à l'écran ; en prod au prochain `deploy:prod`.
- 2026-12-31 — David : le titre « Backup & Restauration des Corvées » ne dit pas ce que fait la page.
  Page réorganisée (validé par David) : titre « Sauvegarde des banques », deux cartes de même forme
  (`ExerciseBankBackup`, `QuestionBankBackup`), tuiles et bouton « Actualiser » retirés, JSON et SQL
  en « autres formats », libellés en français courant, bilan en phrases. Zone de dépôt remplacée
  par un bouton. Non fait, à trancher : aperçu avant restauration pour les exercices (route à créer).
