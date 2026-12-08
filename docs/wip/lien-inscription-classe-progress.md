# Chantier `lien-inscription-classe`

## Reprendre ici

_Mis à jour le 2026-12-08, revues du second diff faites, PR ouverte._

- **État** : décisions 8 (« Nouveau code » avec confirmation) et 9 (code admin ≥ 8 caractères) codées, vérifiées à l'écran ; revues du diff `6a719c629d..HEAD` sans bloquant (cf. « Revues du second diff ») ; test `newJoinCode` renforcé (code écrit = code affiché, classe visée), rouge prouvé. `lint:fast` vert. PR ouverte, `pnpm pr:merger` en cours.
- **Prochaine action** : après le merge, verser le chantier (doc durable déjà dans `docs/systeme/auth.md` et `comptes-classes-ecoles.md`), archiver ce journal.
- **En attente de David** : hors code, le modèle « Confirm signup » dans Supabase à poser et tester.
- **Pièges en cours** : `titres-h1.svelte.test.ts` passe `data: { classLink: null }` à la page d'inscription · base locale : classe « 1SPE 1 » du prof local a reçu deux nouveaux codes (inscriptions refermées) · plafond IPv6 /64 = écart L152, à part.
- **Worktree / branche** : `../ubumaths-wt-lien-inscription-classe`, `feat/lien-inscription-classe`

## Revues du second diff (2026-12-08, `6a719c629d..HEAD`)

**Code** : aucun bloquant. Test `newJoinCode` ne vérifiait que la valeur du faux rpc → renforcé
(`update({ join_code })`, `eq('id', classId)`), rouge prouvé en cassant l'action. Pas de test
d'intégration « ancien code refusé » : `resolve_open_class_by_code` lit le `join_code` courant, vu
à l'écran ; suivi seulement si un cas réel le demande. Nits laissés : toast de succès même si le
rechargement échoue ; message d'unicité admin en anglais (antérieur).

**Sécurité** : aucun bloquant. M1 = plafond par IP exacte en IPv6 → déjà L152. Info : tout compte
`teacher` peut changer le code de toute classe (mono-professeur, comme `toggleRegistration`) ; à
revoir si un second prof arrive (Akadada). Codes tirés : 32 bits crypto, uniques.

## Revues du 2026-12-08

**Code (Sonnet)** : aucun bloquant. Action `?code=…&/register` correcte (SvelteKit prend la première
clé commençant par `/`) ; deux manques de tests (cf. Prochaine action).

**Sécurité (Opus)** : aucun bloquant. Sain : pas d'oracle entre classe fermée, archivée ou inconnue
(même réponse, une requête) ; XSS ; cache (`setHeaders` compatible) ; plafond fermé en panne ;
action d'inscription inchangée. Questions pour David :

- **Q1 (I1)** : sans « Régénérer », un code qui a fui se neutralise en fermant les inscriptions,
  mais **le même code revit à la réouverture** ; seul l'admin peut le changer. Garder la décision
  (dire dans l'écran que l'admin change le code) ou remettre un « Nouveau code » **avec
  confirmation** ?
- **Q2 (I2)** : l'admin peut choisir un code de 1 à 10 caractères (`joinCodeSchema`,
  `validation/admin.ts:115`) ; la page publique permet de sonder des codes devinables (« 1SPEA »).
  Imposer 8 caractères au moins aux codes saisis à la main ? (Prod : les 3 classes ouvertes ont des
  codes de 8 et 6 caractères hex.)
- **Q3 (M1)** : plafond par IP exacte ; en IPv6, un /64 change d'adresse à volonté (vrai aussi pour
  tous les plafonds existants). Regrouper l'IPv6 par /64 dans ce chantier ou à part ?
- Mineurs acceptés en l'état : code dans les journaux internes (URL) ; `/auth/register` hors
  `TOKEN_ROUTE_IDS` (pas de ressource tierce, pas de fuite).

## But

Inscrire une classe par un **lien qui contient le code** (`/auth/register?code=…`), à coller dans
l'ENT ou à projeter en QR code, au lieu de faire recopier le code.

## Décisions de David (2026-12-07 / 2026-12-08)

1. Le lien est `/auth/register?code=<code de la classe>`.
2. Code dans le lien → **le champ « Code de classe » n'est pas affiché** (« bruit inutile ») : le
   code voyage caché avec le formulaire.
3. La page affiche **le nom de la classe et celui de l'école**, pour que l'élève vérifie qu'il a
   le bon lien.
4. **Question d'accès tranchée (oui)** : toute personne qui a le lien ou le code d'une classe
   **aux inscriptions ouvertes** lit, sans compte, le nom de la classe et celui de l'école. Une
   classe fermée ou un code inconnu ne révèlent rien (même message). Nombre d'affichages limité
   par réseau.
5. Page des classes du prof : boutons **« Copier le lien »** et **« QR code »** à côté du code.
6. **Le bouton « Régénérer » est retiré** (un clic sans confirmation tuait tous les liens
   distribués ; fermer les inscriptions suffit contre un code qui a fui ; l'admin peut toujours
   changer le code d'une classe).
7. Hors chantier : le lien pour l'inscription par le parent (`/auth/register/parent`).
8. **(Q1, 2026-12-08) Bouton « Nouveau code » avec confirmation** sur la page des classes du prof
   (remplace l'ancien « Régénérer » à un clic) : fenêtre « Les liens et QR codes déjà distribués ne
   marcheront plus. Les élèves déjà inscrits ne sont pas touchés. Créer un nouveau code ? »
   (composant de dialogue, jamais `confirm()` du navigateur) ; l'action vérifie les lignes rendues
   (`.select()`), comme l'ancienne `regenerateJoinCode`.
9. **(Q2) Codes saisis à la main par l'admin : 8 caractères au moins** (`joinCodeSchema`,
   `src/lib/server/validation/admin.ts`), pour les codes saisis à partir de maintenant ; codes
   existants inchangés ; pas de migration.
10. **(Q3) IPv6 /64 des plafonds par IP : chantier à part**, à inscrire au registre des écarts
    (touche tous les plafonds du site).

## Phase 0 — comportements (validés)

**Nominal**

- Le prof, dans « Mes classes », clique « Copier le lien » → `https://www.chiph.re/auth/register?code=8B237F`
  dans le presse-papiers ; « QR code » → la fenêtre du QR de ce lien (projetable, PNG, SVG).
- L'élève ouvre le lien : « Tu t'inscris dans la classe **1re spé A** du **Lycée Voltaire** »,
  puis prénom, nom, adresse, mot de passe, CGU ; pas de champ de code. « Créer mon compte » →
  même suite qu'aujourd'hui (courriel de confirmation).

**Limites**

- Lien d'une classe fermée, archivée ou d'un code inconnu → « Ce lien d'inscription n'est plus
  valable : demande-en un nouveau à ton professeur. », sans formulaire, sans rien révéler.
- Classe fermée entre l'ouverture de la page et l'envoi → l'envoi est refusé et la page montre le
  même message.
- Sans `?code=` → la page d'aujourd'hui, champ du code compris.
- Code mal formé dans l'adresse (trop long) → traité comme un lien plus valable.

**Erreurs**

- Trop d'affichages depuis le même réseau → « Trop de tentatives depuis ce réseau. Réessayer dans
  1 heure. », sans formulaire.
- Panne de la base pendant la lecture de la classe → « Impossible de vérifier ce lien pour
  l'instant. Réessayer dans quelques minutes. », sans formulaire.

## Journal

- 2026-12-08 : worktree ouvert, phase 0 écrite d'après la conversation.
- 2026-12-08 : code, tests, doc, vérification à l'écran ; revue de code : aucun bloquant, deux manques de tests ; audit de sécurité : aucun bloquant, 3 questions pour David (§ Revues).
- 2026-12-08 : corrections des revues, décisions 8 (Nouveau code avec confirmation) et 9 (8 caractères), L152 au registre, vérification à l'écran.
