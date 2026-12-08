# Chantier `lien-inscription-classe`

## Reprendre ici

_Mis à jour le 2026-12-08, avant la PR._

- **État** : code fini et commité sur la branche (lien `?code=`, classe + école affichées, champ caché, « Copier le lien » + QR, « Régénérer » retiré), doc système à jour (auth.md, comptes-classes-ecoles.md), tests ciblés verts, `check:incremental` 0 erreur, `types:cliquet` tenu, rendu vu par `pnpm voir` (lien valable, lien fermé, sans lien, page prof) et inscription réelle par le lien essayée en local (compte d'essai effacé, classe 1SPE-TEST refermée).
- **Prochaine action** : (1) relancer `security-auditor` (Opus) sur `git diff origin/main` — l'audit en cours a été perdu au `/clear` ; (2) traiter la revue de code : tests de `checkClassSignupLinkRateLimitByIP` (IP vide → refus ; `failClosed` passé à `true`) et test de rendu de `register/+page.svelte` (champ caché avec le code ; `invalid` / `limited` / `error` sans formulaire) ; mineur : corriger le commentaire du limiteur (la page ne se relit après un envoi raté que sans JS), dire dans comptes-classes-ecoles.md que fermer les inscriptions est la seule révocation côté prof ; (3) push, PR, `pnpm pr:merger`.
- **En attente de David** : poser le modèle « Confirm signup » dans Supabase et le tester (hors code, cf. conversation du 2026-12-07).
- **Pièges en cours** : `titres-h1.svelte.test.ts` doit passer `data: { classLink: null }` à la page d'inscription (corrigé) · serveur de dev arrêté.
- **Worktree / branche** : `../ubumaths-wt-lien-inscription-classe`, `feat/lien-inscription-classe`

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
- 2026-12-08 : code, tests, doc, vérification à l'écran ; revue de code : aucun bloquant, deux manques de tests (cf. Reprendre ici).
