---
rubrique: sous-le-capot
couvre:
  - src/hooks.server.ts
  - src/app.d.ts
  - src/lib/server/supabase.ts
  - src/lib/server/auth.ts
  - src/lib/server/userProfileHandle.ts
  - src/lib/server/google-photo.ts
  - src/lib/server/accountStatusHandle.ts
  - src/lib/server/redirectHandle.ts
  - src/lib/server/class-signup-link.ts
  - src/lib/utils/class-signup-link.ts
  - src/lib/server/confirmation-welcome.ts
  - src/lib/utils/welcome-param.ts
  - 'src/lib/server/auth/**'
  - 'src/lib/server/middleware/**'
  - src/lib/server/adminElevation.ts
  - src/lib/server/reservedAreasHandle.ts
  - src/lib/server/elevation-redirect.ts
  - src/lib/server/serviceRoleClient.ts
  - src/lib/server/rateLimiter.ts
  - src/lib/server/local-login-rate-limit.ts
  - src/lib/server/response-floor.ts
  - src/lib/server/after-response.ts
  - src/lib/server/csrfHandle.ts
  - src/lib/server/referrer-policy.ts
  - src/lib/server/passwordPolicy.ts
  - src/lib/server/validateRedirectUrl.ts
  - src/lib/server/private-response.ts
  - src/lib/utils/session-cookies.ts
  - src/lib/server/validation/auth.ts
  - src/lib/utils/child-account.ts
  - src/lib/server/child-registration.ts
  - src/lib/server/child-password.ts
  - src/lib/server/student-email.ts
  - src/lib/email-templates/student-email-confirmation.ts
  - src/lib/email-templates/student-email-replaced.ts
  - src/lib/components/admin/StudentEmail.svelte
  - src/lib/server/passwordChangeHandle.ts
  - src/lib/email-templates/child-password-reset.ts
  - src/lib/server/validation/admin-elevation.ts
  - src/lib/server/google/oauth.ts
  - src/lib/server/google/encryption.ts
  - src/lib/config/google-login.ts
  - src/lib/config/google-classroom.ts
  - src/lib/components/UserAvatar.svelte
  - 'src/routes/(public)/auth/**'
  - 'src/routes/(protected)/+layout.server.ts'
  - 'src/routes/(protected)/dashboard/admin/+layout.server.ts'
  - 'src/routes/(protected)/dashboard/elevate/**'
  - 'src/routes/api/admin/elevate/**'
  - 'src/routes/api/admin/users/*/status/**'
  - 'src/routes/api/admin/users/*/password/**'
  - 'src/routes/api/admin/users/*/email/**'
  - 'src/routes/api/google/auth/**'
verifie: 2026-12-09
---

# Connexion, comptes et droits

> Remplace les 11 fichiers de [`auth/`](../archive/systeme-2026-06/auth/README.md) (juin 2026, archivés, antérieurs au modèle
> mono-professeur). En cas de désaccord, **cette page et le code font foi**.
>
> Revérifiée en entier le 2026-12-08 (`verifie:`).

## En clair

### Ce que ça fait

Cette partie de Chiphre répond à deux questions à chaque page ouverte : **qui est là**, et **qu'a-t-il
le droit de faire**. Il y a trois sortes de comptes : **le prof** (un seul), **l'admin** (un compte à
part) et **les élèves**. Les parents n'ont jamais de compte.

**Se connecter** : une adresse (ou un identifiant) et un mot de passe. La connexion par Google est
coupée depuis que Chiphre a quitté l'ancienne école. Une connexion dure au plus 30 jours ; ensuite,
il faut retaper son mot de passe.

<!-- capture: /auth/login zone="form:has(input[type=password])" -->

![Le formulaire de connexion, sur téléphone](images/auth-connexion.webp)

**Un compte élève naît de quatre façons** :

| Comment                                                                             | L'élève se connecte avec                                          | Le compte                                 |
| ----------------------------------------------------------------------------------- | ----------------------------------------------------------------- | ----------------------------------------- |
| Il s'inscrit seul, avec le **code de sa classe** (ou le lien, le QR code)           | son adresse (ou celle d'un parent), après un clic de confirmation | sert tout de suite, il est dans la classe |
| Un **parent l'inscrit** (« J'inscris mon enfant »), pour un enfant sans adresse     | un **identifiant** (`noelie042`) choisi par Chiphre               | sert tout de suite, il est dans la classe |
| L'**admin l'importe** dans ses classes, puis l'élève s'inscrit avec la même adresse | son adresse                                                       | sert tout de suite, déjà dans ses classes |
| L'**admin invite un parent** pour un cours particulier                              | un identifiant                                                    | sert tout de suite, dans sa classe        |

Un compte créé sans code de classe valable (les écrans ne le permettent plus, mais la porte existe
encore) reste **en attente** : l'élève voit « En attente d'approbation » tant que le prof ne l'a pas
approuvé.

Derrière l'identifiant d'un enfant, Chiphre garde une fausse adresse qui ne reçoit rien : aucun
courriel n'y part jamais. Tout ce qui concerne l'enfant part à l'adresse de son parent.

**Un élève à identifiant peut aussi avoir son adresse à lui**, facultative, à tout âge. Le parent la
donne en créant le compte (cours particulier), ou le prof l'écrit sur la fiche de l'élève ; jamais
l'élève. Elle ne sert à rien tant que l'élève n'a pas cliqué le lien reçu à cette adresse. Ensuite,
il se connecte au choix avec elle ou avec son identifiant, et « Mot de passe oublié » lui écrit à lui.

**Un élève inscrit avec son adresse reçoit un identifiant quand il passe en cours particulier**
(2026-12-28). Rien ne change pour lui : même mot de passe, et son adresse ouvre toujours son compte.
Son parent et lui reçoivent l'identifiant par courriel.

<!-- capture: /auth/register/parent -->

![« J'inscris mon enfant » : le parent crée le compte d'un enfant sans adresse](images/auth-inscription-parent.webp)

**L'accord des parents** (de la primaire à la Seconde) se règle à part : sans lui, une fois passé le délai laissé pour l'obtenir, l'élève peut tout
regarder mais rien de ce qu'il fait n'est enregistré. Voir
[le consentement parental](conformite/consentement-parental.md).

**Le prof devient admin un moment** en tapant le mot de passe du compte admin (l'« élévation ») :
il garde sa connexion de prof, et l'accès admin s'arrête tout seul au bout d'une heure, ou dès
qu'il se déconnecte.

<!-- capture: /dashboard/elevate compte=prof zone="[data-slot=card]" -->

![« Accès administration » : le prof tape le mot de passe de l'admin](images/auth-elevation.webp)

### Comment s'en servir

**L'élève** :

- **Se connecter** : « Adresse email ou identifiant », puis « Mot de passe ».
- **S'inscrire** : « Créer un compte », puis le code de la classe, son prénom, son nom, son
  adresse et un mot de passe (8 caractères au moins, avec trois sortes de caractères parmi
  minuscules, majuscules, chiffres et symboles). Avec le lien ou le QR code donné par le prof, il
  n'a pas de code à taper : la page montre le nom de la classe et de l'école. Il reçoit ensuite un
  courriel, dont il doit cliquer le lien avant de pouvoir se connecter.
- **Changer son mot de passe** : sur son profil, « Changer mon mot de passe » (l'ancien est demandé).
- **Mot de passe oublié** : lien de la page de connexion. Le lien part à l'adresse du compte ; pour
  un compte à identifiant, il part à l'adresse personnelle de l'élève s'il l'a confirmée, sinon au
  parent.
- **Confirmer son adresse** : ouvrir le lien du courriel (valable 7 jours), taper son identifiant
  (il est dans le courriel reçu par le parent ; sinon, le demander au prof), puis « Confirmer mon
  adresse ».

**Le parent** :

- **« J'inscris mon enfant »** (lien sous le formulaire de « Créer un compte ») : code de la classe (déjà connu
  s'il vient du lien ou du QR code donné par le prof), prénom de
  l'enfant, son mot de passe, l'adresse du parent. L'écran affiche l'identifiant de l'enfant ; un
  courriel le redonne, avec le lien pour donner son accord. De la primaire à la Seconde, l'enfant est en lecture seule dès sa
  création, et tant que le parent n'a pas cliqué ce lien.
- **Mot de passe oublié de l'enfant** : « Mot de passe oublié » avec l'identifiant de l'enfant. Le
  lien arrive au parent (s'il a déjà cliqué le lien reçu à l'inscription) et vaut une heure ; il choisit le
  nouveau mot de passe sans jamais entrer dans le compte de l'enfant.

**Le prof** :

- **Un élève a oublié son mot de passe** : page des utilisateurs, panneau de l'élève,
  « Réinitialiser le mot de passe ». Un mot de passe provisoire (`Tigre-Lune-47`) s'affiche **une
  seule fois** ; l'élève devra en choisir un autre à sa prochaine connexion.
- **Donner ou changer l'adresse d'un élève** : page des utilisateurs, panneau de l'élève, « Adresse de
  l'élève ». Un courriel lui demande de la confirmer ; d'ici là, rien ne change. On peut renvoyer le
  courriel, annuler la demande, ou retirer l'adresse d'un compte à identifiant. Si le parent a donné
  une adresse qui sert déjà à un autre compte, c'est ici que le prof l'apprend.
- **Les comptes en attente** : page des utilisateurs, « En attente d'approbation », « Approuver » ou
  « Refuser l'inscription ».
- **Le code et le lien d'inscription** de chaque classe : page des classes (voir
  [comptes, classes et écoles](comptes-classes-ecoles.md)).
- **Passer en admin** : entrée « Administration » du menu ; Chiphre demande le mot de passe de
  l'admin.

### Les décisions et pourquoi

- **Un seul prof, un admin à part** (ADR 0002, 2026-06-17) : le prof ne se donne jamais de droits
  admin ; il emprunte ceux du compte admin, pour une heure au plus, et seulement dans la connexion
  où il a tapé le mot de passe. Un élève qui se connecte ensuite sur le même ordinateur n'hérite de
  rien.
- **Un enfant sans adresse a un identifiant** (2026-10-21) : un enfant de primaire ou de collège
  peut avoir un compte sans boîte mail. Le parent reçoit tout ; il ne se connecte jamais au compte de
  l'enfant, même pour changer son mot de passe.
- **Confirmer demande l'identifiant** (2026-12-27) : si l'adresse a été mal tapée, c'est un inconnu qui
  reçoit le lien ; il pourrait ensuite demander un nouveau mot de passe et entrer dans le compte. Le
  courriel ne dit pas l'identifiant. Après 5 essais, le lien ne marche plus et la fiche le dit au prof,
  qui peut le renvoyer. Un compte sans identifiant n'a rien à demander : c'est son ancienne adresse
  qui est prévenue du changement ; si c'est un inconnu, le prof remet l'ancienne **et** donne un mot de
  passe provisoire (il ferme toutes les connexions).
- **L'adresse de l'élève est la sienne, pas celle du parent** (2026-12-27) : la même adresse que le
  parent est refusée. Le parent ne lit pas à l'écran qu'une adresse sert déjà à un autre compte : il
  apprendrait qui est inscrit.
- **Un compte sans code de classe attend l'approbation du prof** (2026-10-10) : avant, il entrait
  d'office.
- **Le même message quand la connexion échoue**, que le compte existe ou non (« Identifiants
  invalides. Tu viens de t'inscrire ? Clique d'abord le lien reçu par mail. ») : personne ne peut
  tester si une adresse a un compte.
- **Des plafonds de tentatives** assez larges pour une classe entière qui se connecte depuis le
  réseau du lycée (100 essais par quart d'heure et par réseau, 2026-12-11 : 5 avait bloqué le prof
  devant sa classe), mais 3 échecs de suite par adresse. Si la base qui les compte tombe en panne,
  la connexion reste ouverte ; l'élévation admin, l'inscription par un parent ou par le lien
  d'une classe, l'invitation d'un parent par l'admin et le changement de mot de passe, eux, se
  ferment.
- **Une lenteur ne déconnecte plus personne** (2026-12-11) : quand le serveur est lent, la page dit
  « Le serveur est lent, réessaie dans un instant » ; on reste connecté. Avant, une base
  lente pendant un Grand Prix avait déconnecté dix élèves et le prof.
- **Une connexion dure 30 jours au plus**, au lieu de 400 par défaut.
- **L'ancien mot de passe est exigé** pour le changer depuis le profil, mais seulement par l'écran
  (risque accepté par David le 2026-10-21) : le fermer tout à fait enverrait un code à la fausse
  adresse des enfants. Qui tient la connexion a déjà le compte ; le prof et le parent peuvent
  réinitialiser.
- **Connexion Google et Google Classroom coupées**, mais leur mécanique est gardée pour plus tard.

### Ce qu'on pourrait améliorer

- **« Mot de passe oublié » est cassé en prod** (écart V319) : le lien du courriel ramène l'élève
  sur une page sans formulaire. Le correctif attend un réglage du modèle de courriel dans Supabase,
  par David. En attendant, le prof réinitialise.
- **Le bouton « Réinitialiser le mot de passe » n'apparaît pas** pour un élève trouvé par la
  recherche de la page des utilisateurs (écart V320).
- **Reporté** (2026-10-22) : l'élève qui s'inscrit seul donnerait lui-même l'adresse de son parent,
  le lien d'accord partant après l'approbation du prof. Aujourd'hui, c'est le prof qui saisit cette
  adresse.
- La protection des pages contre les scripts injectés reste large (scripts « en ligne » permis) ;
  la resserrer demanderait un chantier, non ouvert.

## À quoi ça sert

Savoir **qui** fait une requête (connexion, session) et **ce qu'il a le droit de faire**
(rôle, statut du compte, élévation admin). Vocabulaire du domaine — Professeur, Admin, Élève,
École, Classe, Élève hors-classe — : [CONTEXT.md](../../CONTEXT.md#les-personnes-et-les-frontières).

Trois rôles (`profiles.role`, enum `user_role`) :

| Rôle      | Qui                                                                              |
| --------- | -------------------------------------------------------------------------------- |
| `teacher` | Le professeur **unique** (verrou base : trigger `enforce_single_teacher`).       |
| `admin`   | Un compte **distinct**, rejoint par le prof via l'**élévation** (voir plus bas). |
| `student` | Les élèves, mineurs, sous RGPD.                                                  |

Le mot « auth » recouvre **deux processus sans rapport** — ne jamais les confondre :

| Processus                         | Ce que c'est                                                                              | Donne une session ? |
| --------------------------------- | ----------------------------------------------------------------------------------------- | ------------------- |
| **Connexion** (Supabase Auth)     | Un utilisateur se connecte : e-mail (ou identifiant) + mot de passe (Google : désactivé). | **Oui**             |
| **Autorisation Google Classroom** | Le prof autorise Chiphre à appeler les API Google (OAuth 2.0 + PKCE). Désactivée.         | **Non**             |

Deux callbacks différents : `/auth/callback` (connexion Google) ≠ `/api/google/auth/callback` (Classroom).

## Vue d'ensemble : les parcours d'un élève

Trois questions **indépendantes**, à ne pas mélanger :

1. **Le compte** : avec quoi l'élève se connecte (vraie adresse ou identifiant).
2. **Le statut** : le prof doit-il approuver le compte avant qu'il serve (§ « Le statut du compte ») ?
3. **Le consentement parental** : faut-il l'accord d'un parent pour l'accès complet (§ « Consentement parental ») ?

### Comment naît un compte élève

| Situation                                             | Écran                                                                                                                                                 | Connexion                                                                                  | Statut                                          |
| ----------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ | ----------------------------------------------- |
| **A. Élève seul, code de classe valide**              | « Je m'inscris » `/auth/register`                                                                                                                     | son adresse + mot de passe (après le clic de confirmation reçu à cette adresse)            | **approuvé** d'office, inscrit dans la classe   |
| **A′. Même chose avec l'adresse d'un parent**         | « Je m'inscris »                                                                                                                                      | l'adresse **du parent** sert d'adresse de connexion ; c'est lui qui reçoit la confirmation | approuvé d'office                               |
| **B. Parent pour un enfant sans adresse**             | « J'inscris mon enfant » `/auth/register/parent`                                                                                                      | **identifiant** (`noelie042`) + mot de passe choisi par le parent ; aucune confirmation    | approuvé d'office, inscrit dans la classe       |
| **B′. Parent invité par l'admin (cours particulier)** | lien du courriel `/auth/register/invitation/[token]`                                                                                                  | **identifiant** + mot de passe choisi par le parent                                        | approuvé, dans sa classe, accord du parent noté |
| **C. Sans code de classe valide**                     | aucun : « Je m'inscris » refuse un code absent ou faux (400) ; reste un `signUp` GoTrue direct, ou un code fermé entre la vérification et la création | son adresse                                                                                | **en attente** : bloqué jusqu'à l'approbation   |
| **D. Élève importé par l'admin**                      | import admin, puis inscription avec la même adresse                                                                                                   | son adresse                                                                                | approuvé, déjà dans ses classes                 |

Google est coupé (`GOOGLE_LOGIN_ENABLED`). Derrière l'identifiant du cas B, une adresse fictive
`…@eleves.chiph.re` qui ne reçoit rien : aucun courriel n'y part jamais (§ « Le domaine fictif »).

### Le consentement parental

**Concernés** : tout niveau **sauf 1re et terminale** (primaire, collège, 2nde et niveau inconnu
compris ; question d'âge en 2nde). Le prof peut dispenser un élève. **Sans consentement**, l'élève
est en **lecture seule** : il consulte, mais **rien de ce qu'il fait n'est enregistré**. Le
consentement couvre la collecte de ses données d'activité (RGPD art. 8), pas seulement le social :
`requireConsent` (403) ferme exercices terminés, révisions, énigmes, exercices Python, scores et
pouvoirs des jeux, messages, chat, marché, cartes VIP, achats d'avatars et de décorations ; la base garde en plus messages, marché et
démineur (`guard_read_only_author`, voir [conformite/](conformite/consentement-parental.md)).

| Situation       | Avant la lecture seule                        | Comment le lien part au parent                                                              |
| --------------- | --------------------------------------------- | ------------------------------------------------------------------------------------------- |
| **A, A′, C, D** | **30 jours** d'accès complet (délai de grâce) | **le prof** saisit l'adresse du parent dans sa page des consentements et envoie le lien     |
| **B**           | **aucun** : lecture seule dès la création     | **automatiquement** : un seul courriel au parent, avec l'identifiant de l'enfant et le lien |

Le lien `/consent/[token]` recueille le consentement (case explicite). En 1re/Tle par l'écran du
parent (cas B), le même lien sert seulement à **confirmer l'adresse du parent**. Le parent n'a
**jamais de compte** et ne voit rien du compte de l'enfant.

### Mot de passe oublié

| Compte                                         | Qui peut le remettre                                                                                                                                                                     |
| ---------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Adresse réelle** (A, A′, C, D)               | l'élève : « Mot de passe oublié » envoie le lien **à l'adresse du compte** (donc au parent en A′)                                                                                        |
| **Identifiant**, adresse personnelle confirmée | **l'élève** : « Mot de passe oublié » avec l'identifiant ou cette adresse → lien à son adresse                                                                                           |
| **Identifiant** (B), sinon                     | **le parent** : « Mot de passe oublié » avec l'identifiant → lien à son adresse, **seulement s'il a déjà cliqué son lien de consentement** ; sinon rien ne part, le prof prend le relais |
| **Tous**                                       | **le prof** : « Réinitialiser » dans le panneau de l'élève → mot de passe provisoire affiché une fois, à changer à la connexion suivante                                                 |
| **Tous**                                       | **l'élève** connecté : « Changer mon mot de passe » sur son profil (ancien mot de passe exigé)                                                                                           |

**Reporté** (2026-10-22) : dans les cas A et C, l'élève donnerait lui-même l'adresse de son
parent à l'inscription, le lien partant après approbation du prof (§ « Inscription par le
parent », fin). Aujourd'hui, c'est le prof qui saisit cette adresse.

Détail de chaque chemin dans les sections qui suivent ; règle du consentement :
[conformite/](conformite/README.md).

## Carte du code

| Fichier                                           | Rôle                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| ------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `src/hooks.server.ts`                             | Chaîne des handles (ordre ci-dessous) ; `securityHeadersHandle` ; `userProfileHandle` vit dans `src/lib/server/userProfileHandle.ts`, `csrfHandle` vit dans `src/lib/server/csrfHandle.ts`, `redirectHandle` dans `src/lib/server/redirectHandle.ts`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `src/lib/server/supabase.ts`                      | Handle Supabase : `locals.supabase` (cookies SSR) et `locals.safeGetSession()`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `src/lib/server/auth.ts`                          | Pour les **pages** : `loadUserProfile` (trouvé / absent / indisponible), `requireUserOrRedirect(user)` (redirige), `requireRole(profile, …)`, `hasRole`, `hasAnyRole`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `src/lib/server/middleware/auth.ts`               | Pour les **API** : `requireAuth(locals)` (réutilise `locals.profile`, déjà lu par le hook pour le même utilisateur vérifié, sans le relire ; lecture de secours sinon ; 401 sans session, 403 sans profil, 503 « réessaie » si le serveur d’authentification ou la lecture du profil tombe en panne), `requireRole`, `requireRoles`, `requireAdmin`, `adminContext` (même règle, `null` au lieu d'un 403) ; types `UserRole`, `Profile`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `src/lib/server/adminElevation.ts`                | Élévation : cookie `ubu-admin-elevation`, `createAdminClient`, `createEphemeralAuthClient`, `adminElevationHandle`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `src/lib/server/serviceRoleClient.ts`             | `createServiceRoleClient()` — contourne la RLS ; liste `ALLOWED_SERVICE_ROLE_PATHS` (avertissement **en dev seulement**) ; ex. pièces jointes de la messagerie, signées après contrôle RLS ; sauvegarde des exercices, privés du prof compris, après `requireAdmin` (`admin/backup-access.ts`) ; style d'une fiche pour l'élève destinataire (`worksheet-styles.ts`) ; contenu des lignes d'une fiche, correction comprise, lu pour l'élève ou le visiteur d'un lien après son contrôle d'accès (`line-contents.ts`) ; Bêtes de La Descente écrites pour l'élève de la session (`descente/spawn.ts`), combat et trace au lieu `descente` (`descente/combat.ts`, `skill-attempts/record-attempt.ts`) ; mesures de performance (`web-vitals/reception.ts`, `web-vitals/releve.ts`) ; solution et cas cachés d'un exercice Blocs, lus pour vérifier après la lecture de l'exercice sous la RLS (`api/blockly-exercises/[id]`, `[id]/verifier`) ; Grand Prix : tables et fonctions `grand_prix_*` réservées au serveur, après vérification de l'utilisateur (`grand-prix/http.ts`, ADR 0052) ; Bataille contre le Czar, même règle, fonctions `czar_*` (`czar/http.ts`, ADR 0056) ; lien de l'agenda personnel du professeur, illisible par tout compte, lu après `requireRoles` pour l'identifiant de la session (`busy-calendars.ts`). |
| `src/lib/server/rateLimiter.ts`                   | Limites persistantes (RPC `check_and_increment_rate_limit`, table `rate_limits`) : login, inscription (100 par heure et par IP : une classe de 35 élèves s'inscrit depuis le réseau de l'établissement ; 3 par heure et par adresse), reset, changement de mot de passe (seau par compte), élévation, OAuth, invitations de cours particulier (20 par heure et par admin, [comptes-classes-ecoles.md](comptes-classes-ecoles.md#admin--cours-particuliers)). Une limite « par IP » compte l'IPv4 entière, l'IPv6 par /64, plus un compteur par /48 au seuil dix fois plus large (L224 ; règle dans [serveur.md](serveur.md)). `response-floor.ts` : durée plancher d'une réponse neutre ; `after-response.ts` : envoi après la réponse (`waitUntil`).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `src/lib/server/middleware/rateLimit.ts`          | Garde de débit des API (`account/delete`, `search`…) : 429 au-delà de la limite, compte **en base** via `rateLimiter.ts`. `releaseRateLimit` rend le quota d'une action qui a échoué (`account/export`).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `src/lib/server/validation/auth.ts`               | Zod : `loginFormSchema`, `registerFormSchema`, `requestPasswordResetSchema` (adresse ou identifiant), `updatePasswordSchema`, `parentSetChildPasswordSchema`…                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `src/lib/server/passwordPolicy.ts`                | `validatePasswordPolicy`, appliquée par les schémas d'inscription et de changement de mot de passe.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `src/lib/utils/child-account.ts`                  | Compte d'un enfant inscrit par son parent : `CHILD_ACCOUNT_DOMAIN` (`eleves.chiph.re`), `normalizeLoginIdentifier` (identifiant → adresse fictive), `isChildAccountEmail` (garde des envois), `childLoginBase` / `pickChildLoginId` / `childAccountEmail` (choix de l'identifiant), `childLoginIdOf` (adresse fictive → identifiant, pour l'affichage).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `src/lib/server/child-registration.ts`            | Inscription par le parent : `createChildAuthUser` (compte Auth seul : identifiant libre, clé service, marque `child_account` et marques serveur en plus par `appMetadata` ; aussi pour l'invitation de cours particulier, qui y pose `private_lesson_invitation_id`), `createChildAccount` (le même, dans la classe d'un code), `createParentRequest` / `markParentEmailSent` (demande `parental_consents` ; seule l'empreinte du lien est écrite, T52), `deleteChildAccount`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `src/lib/server/child-password.ts`                | Mots de passe des élèves : `findChildResetTarget` / `createChildResetToken` / `setChildPasswordFromToken` (lien du parent), `setProvisionalPassword` / `generateProvisionalPassword` (prof), `verifyCurrentPassword`, `mustChangePassword`, `isFreshEmailLinkSession`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `src/lib/server/student-email.ts`                 | Adresse personnelle de l'élève : demande, confirmation, annulation, retrait, purge ; `resolveLoginEmail` (connexion par cette adresse).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `src/lib/server/passwordChangeHandle.ts`          | Handle : mot de passe provisoire à changer avant tout (`app_metadata.must_change_password`).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `src/lib/email-templates/child-password-reset.ts` | Courriel au parent : lien vers `/auth/reset-password/parent?u=<compte>&t=<jeton maison>`, envoyé par `sendChildPasswordResetEmail` (Brevo).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `src/lib/server/validateRedirectUrl.ts`           | Anti open-redirect pour les paramètres `next`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `src/lib/server/private-response.ts`              | `enforcePrivacy` (`mustStayPrivate` puis `makePrivate`) : pas de cache partagé, CDN compris, pour une réponse connectée ou qui pose un cookie.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `src/lib/server/auth/cron.ts`                     | `verifyCronAuth(request)` : `Bearer <CRON_SECRET>` seul pour `/api/cron/*` (`x-vercel-cron`, falsifiable, n'ouvre plus rien).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `src/lib/server/web-vitals/releve.ts`             | `isReleveToken` : `Bearer <WEB_VITALS_RELEVE_TOKEN>` pour `GET /api/web-vitals/releve` seule (relevé mensuel du workflow GitHub `web-vitals.yml`, sans session) ; comparaison à temps constant ; variable absente ou de moins de 32 caractères → route fermée (503), sans arrêter le site (`releveTokenEnvSchema` de `env.ts`).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `src/lib/server/carnet/rejets.ts`                 | `isBrevoWebhookToken` : `Bearer <BREVO_WEBHOOK_SECRET>` pour `POST /api/webhooks/brevo` seule (retours de Brevo après l'envoi, sans session) ; comparaison à temps constant ; variable absente ou de moins de 32 caractères → route fermée (503), comme le jeton du relevé.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `src/lib/server/auth/auth-error-fr.ts`            | `authErrorToFrench` : messages GoTrue traduits.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `src/lib/server/middleware/consent.ts`            | `requireConsent(profile, action)` — voir [conformite/](conformite/).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `src/lib/server/middleware/student-access.ts`     | `verifyTeacherStudent`, `verifyTeacherStudentWithRole`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `src/lib/config/google-login.ts`                  | `GOOGLE_LOGIN_ENABLED = false`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `src/lib/config/google-classroom.ts`              | `GOOGLE_CLASSROOM_ENABLED = false`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `src/lib/server/google/oauth.ts`, `encryption.ts` | Classroom : `getAuthUrl`, `exchangeCodeForTokens`, `refreshAccessToken`, `revokeAccess` ; `encryptToken`/`decryptToken`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `src/app.d.ts`                                    | Type de `App.Locals` (`user`, `profile`, `supabase`, `safeGetSession`, `requestId`, `adminSupabase?`, `adminElevation?`).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |

Routes :

| Route                                                           | Rôle                                                                                                                                                                                                                                                                                                                           |
| --------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `(public)/auth/login`                                           | Actions `login` (e-mail + mot de passe) et `googleSignIn` (refusée : drapeau à `false`).                                                                                                                                                                                                                                       |
| `(public)/auth/register`                                        | Inscription autonome d'un élève par **code de classe**.                                                                                                                                                                                                                                                                        |
| `(public)/auth/register/parent`                                 | « J'inscris mon enfant » : le parent crée le compte d'un enfant sans adresse (identifiant).                                                                                                                                                                                                                                    |
| `(public)/auth/confirm`                                         | Lien e-mail (`verifyOtp`) : confirmation d'inscription → `/dashboard?bienvenue=1` (message « Ton adresse est confirmée », avec la classe, montré une fois : `#lib/server/confirmation-welcome.ts`), `recovery` → `/auth/update-password` ; lien déjà utilisé ou expiré (`otp_expired`) → connexion avec un message qui le dit. |
| `(public)/auth/callback`                                        | Retour de la connexion Google (refusé tant que `GOOGLE_LOGIN_ENABLED` est `false`).                                                                                                                                                                                                                                            |
| `(public)/auth/reset-password`, `update-password`               | Mot de passe oublié (adresse ou identifiant) / nouveau mot de passe (aussi « Changer mon mot de passe » du profil, `?depuis=profil`, et changement obligatoire).                                                                                                                                                               |
| `(public)/auth/reset-password/parent`                           | Lien du parent : il choisit le mot de passe de l'enfant **sans session** ; l'ouverture ne consomme pas le jeton, l'envoi du formulaire si.                                                                                                                                                                                     |
| `(public)/auth/confirm-email/[token]`                           | Lien de l'élève : il confirme son adresse personnelle par un bouton, sans session.                                                                                                                                                                                                                                             |
| `(public)/auth/pending-approval`                                | Écran d'attente d'un compte `pending`.                                                                                                                                                                                                                                                                                         |
| `(public)/auth/logout`                                          | `POST` → `signOut()`, révoque et efface l'élévation admin → `/`. Côté navigateur, `submitLogoutForm` et la page d'attente d'approbation effacent d'abord les données de travail de l'élève (T17, [conformite/rgpd.md](conformite/rgpd.md)).                                                                                    |
| `(protected)/+layout.server.ts`                                 | Garde de groupe des **pages** protégées (session, profil, statut, consentement).                                                                                                                                                                                                                                               |
| `(protected)/dashboard/admin/+layout.server.ts`                 | Garde de la section admin (élévation ou vrai admin ; deux préfixes ouverts au prof).                                                                                                                                                                                                                                           |
| `(protected)/dashboard/elevate`                                 | Écran de saisie du mot de passe admin.                                                                                                                                                                                                                                                                                         |
| `api/admin/elevate`, `api/admin/elevate/revoke`                 | Pose / retire l'élévation.                                                                                                                                                                                                                                                                                                     |
| `api/admin/search-users/pending`, `api/admin/users/[id]/status` | Approbation des comptes (prof **et** admin, via `requireRoles`) ; le prof n'approuve que des comptes d'élèves (403 sinon, T40).                                                                                                                                                                                                |
| `api/admin/users/[id]/password`                                 | `POST` : mot de passe provisoire d'un **élève approuvé** (prof ou admin ; `verifyTeacherStudent`, puis statut lu : `pending`/`rejected` → 409), rendu une fois, `Cache-Control: no-store`.                                                                                                                                     |
| `api/google/auth/{connect,callback,disconnect,status}`          | Autorisation Google Classroom (prof seulement).                                                                                                                                                                                                                                                                                |

`/login` n'existe pas : `redirectHandle` (`src/lib/server/redirectHandle.ts`) le renvoie en 308
vers `/auth/login` (tests : `src/routes/__tests__/login-redirect.test.ts`,
`src/lib/server/__tests__/redirectHandle.test.ts`). Même filet pour `/cas`, retirée :
`/cas` et `/cas/` mènent à `/atelier` en 308, query string comprise. Même filet pour les pages de
démo et de debug rangées sous `/dev` (table `MOVED_PAGES` : `/test-saisie`, `/test-cadres`,
`/test-erreur`, `/test-structure`, `/slides/*`, `/demo/theme-test`, `/demo/vip-cards-demo`,
`/dashboard/admin/debug/*`…), sous `/aide-ecriture` (`/geometry-demo/*`, `/demo/trig-circle-demo`)
ou sous `/constructions/essais` (`/construction-demo`), sous-pages et query string comprises ;
`/test-font` seulement à l'adresse exacte, ses images restant sous `static/test-font/`.

## Processus 1 — la connexion (Supabase Auth)

### La chaîne de handles

`hooks.server.ts` enchaîne, **dans cet ordre** (chacun lit ce que le précédent a posé) :

1. `requestIdHandle` — `locals.requestId`, en-tête `X-Request-ID`.
2. `maintenanceHandle` — avant Supabase, pour marcher base gelée.
3. `supabaseHandle` — `locals.supabase` et `locals.safeGetSession`.
4. `redirectHandle` — anciennes routes, dont `/login`, `/cas` et les pages déplacées sous `/dev`.
5. `userProfileHandle` — `locals.user` puis `locals.profile`.
6. `accountStatusHandle` — compte non approuvé : 403 sur toute API et toute écriture (voir « Le statut du compte »).
7. `passwordChangeHandle` — mot de passe provisoire à changer : pages → `/auth/update-password`, API et écritures → 403 (voir « Mots de passe des élèves »).
8. `studentPresenceHandle` — élève connecté au compte approuvé, toute page hors `/api/*` : présence du jour notée au client service, au plus une fois par jour et par instance (mémoire locale, sans cookie) ; sert au « tu m'as manqué » du Palotin ([buddy-palotins.md](buddy-palotins.md#retour-apres-une-longue-absence-2026-10-21)).
9. `adminElevationHandle` — `locals.adminSupabase`, `locals.adminElevation`.
10. `reservedAreasHandle` (`src/lib/server/reservedAreasHandle.ts`) — espaces réservés, par identifiant de route : `/dev` admin seul (vrai compte admin ou prof élevé ; prof non élevé → `/dashboard/elevate?redirect=…`), `/aide-ecriture` prof seul (un vrai compte admin reçoit 403) ; visiteur → `/auth/login` (401 en écriture), sinon 403. Dans le hook et non dans un layout : ni les loads de page parallèles ni les actions n'y échappent. ⚠️ En navigation côté client, le hook ne tourne que si le navigateur demande `__data.json` : chaque espace a donc son `+layout.server.ts`, qui force cette requête et refait le contrôle (`checkReservedArea`). Un load universel (`+page.ts`) ou une requête Supabase faite dans le navigateur n'y passent pas : **aucune donnée sensible par là sous `/dev`**.
11. `csrfHandle` — `Origin` doit correspondre à `Host` pour POST/PUT/PATCH/DELETE. Un appel sans `Origin` ni `Host` (appel interne) passe, de même le webhook `/api/webhooks/brevo` sans `Origin` (serveur à serveur, gardé par son secret ; `SERVER_WEBHOOK_PATHS`). **Les deux protections CSRF sont gardées, c'est voulu** (décision de David du 2026-11-03, écart T9) : le contrôle `csrf` de SvelteKit (options de `sveltekit()`, `vite.config.ts`) ne vérifie que les corps de formulaire (`application/x-www-form-urlencoded`, `multipart/form-data`, `text/plain`) et, depuis SvelteKit 3, les requêtes **sans `Content-Type`** — une mutation d'une autre origine, ou sans `Origin`, est alors refusée (403) ; `csrfHandle` couvre en plus les requêtes JSON des routes d'API. Ne pas retirer l'un en le croyant redondant.
12. `securityHeadersHandle` — CSP, HSTS (prod), `X-Frame-Options`, `Referrer-Policy` (`strict-origin-when-cross-origin`, mais `strict-origin` sur les pages dont l'adresse porte un jeton : carnet, invitation, cours particulier, cahier, consentement parental, agenda du professeur ; liste dans `src/lib/server/referrer-policy.ts`, écart L148), `Cache-Control: private, no-store` si connecté ou cookie posé, consignes des caches de CDN (`CDN-Cache-Control`, `Vercel-CDN-Cache-Control`, qui passent avant `Cache-Control`) retirées (`makePrivate`). **`'unsafe-eval'` reste dans `script-src`, c'est voulu** (décision de David du 2026-11-03, écart T6, mesuré en local) : le WASM du compilateur Typst (wasm-bindgen) appelle `new Function` (`return 0`, `return true`, `path ⟂ return path`…) et `'wasm-unsafe-eval'` seul le casse (`EvalError`). Le limiter aux pages PDF ne tient pas : la CSP est fixée au premier chargement du document, et la navigation côté client garde celle de la page de départ (12 routes chargent Typst). Le gain serait d'ailleurs faible tant que `'unsafe-inline'` reste : un script injecté n'a pas besoin d'`eval`. Le vrai levier serait des nonces à la place de `'unsafe-inline'` (futur chantier, non ouvert). Autres appels à `eval` repérés, à corriger si l'on retire un jour `'unsafe-eval'` : les défis navadra (`challenge-variables.ts`) et Plotly (prendre `plotly-strict`). Le worker Pyodide n'est pas soumis à la CSP de la page (le bac à sable JavaScript de Blockly, retiré le 2026-11-16, l'était aussi ; ADR 0039).
13. `errorMonitoringHandle` — erreurs et requêtes lentes (> 3 s) vers `error_logs` ; au plus une
    ligne de requête lente toutes les 10 s par serveur, qui compte les autres
    (`skipped_since_last`, `slowRequestGate.ts`) : une écriture par requête lente aggravait une
    base déjà lente (2026-12-11).

### Session et cookies SSR

- `locals.supabase` est un client `@supabase/ssr` qui lit et écrit les cookies `sb-*`.
  Leur `maxAge` est **plafonné à 30 jours** (le défaut de la bibliothèque est 400 jours),
  **côté serveur comme côté navigateur** : `capSessionCookieOptions`
  (`src/lib/utils/session-cookies.ts`) dans le `setAll` du serveur, et `browserCookieMethods`
  pour le client navigateur de `+layout.ts`. La bibliothèque ignore un `cookieOptions.maxAge`
  (elle le remet à 400 jours) : le plafond ne peut vivre que dans nos `setAll`. Sans celui du
  navigateur, un rafraîchissement de session fait par le navigateur réécrivait le cookie pour
  400 jours (finding A1). Ils portent aussi l'attribut **`Secure`** en HTTPS : le serveur par le
  défaut de SvelteKit, le navigateur par `browserCookieMethods` (la bibliothèque ne le met pas ;
  écart V264, 2026-12-18).
- `safeGetSession()` appelle **`auth.getUser()`** (vérification auprès du serveur d'auth,
  délai max 15 s, **25 s quand le jeton est en cours de renouvellement** : appel
  `/auth/v1/token?grant_type=refresh_token` parti, vu par le `global.fetch` du client, et son
  cookie pas encore posé). Jeton refusé ou absent → `{ user: null }` ; délai dépassé, réseau coupé ou
  serveur d'auth en 5xx (`isAuthServerUnavailable`) → `{ user: null, unavailable: true }`.
  **Jamais `getSession()`** : elle lit le cookie sans le vérifier.
  **Une seule vérification par requête** : la première réponse (celle du hook) est gardée et
  rendue à tous les appels suivants de la même requête (pages, layouts, `requireAuth`, journal
  des erreurs), jamais d'une requête à l'autre. Avant le 2026-12-12, chaque appel redemandait au
  serveur d'auth ; un second appel pendant une lenteur rendait « pas connecté » et la page
  renvoyait vers la connexion. Conséquence : après un changement de session (connexion, déconnexion,
  nouveau mot de passe), **rediriger** ; ne jamais relire `safeGetSession()` dans la même requête.
- `userProfileHandle` (`src/lib/server/userProfileHandle.ts`) charge le profil par
  `loadUserProfile` (`select('*')` sur `profiles`, délai max 10 s), qui distingue trois issues :
  - **trouvé** → `locals.profile` ;
  - **absent** (la base répond, aucune ligne) → journalisé (`profile_not_found`), `signOut()`,
    redirection `/auth/login?error=…` ;
  - **indisponible** (délai, erreur de la base) — ou session `unavailable` → **503
    « Le serveur est lent, réessaie dans un instant », sans déconnexion** (`profile_unavailable`
    journalisé ; JSON `{ error, message }` sous `/api/` et pour `__data.json` ; échec d'action
    `{ type: 'failure', status: 503, data: { error, message } }` pour un formulaire envoyé par
    JavaScript (`x-sveltekit-action`, ou `accept` sans `text/html`) : la page affiche le message
    et **garde la saisie** ; petite page HTML « Réessayer » sans script ailleurs, formulaire sans
    JavaScript compris ; `Retry-After`, `Cache-Control: no-store`). Ce 503
    est rendu par le hook, sans `resolve` : il **recopie les `Set-Cookie`** que `getUser()` a pu
    poser en rafraîchissant le jeton (`pendingAuthCookieHeaders`, `supabase.ts`) ; sans eux, le
    navigateur rejouerait un refresh token déjà consommé et la session serait révoquée.
    Un rafraîchissement encore en cours à 15 s est attendu jusqu'à 25 s en tout (2026-12-12) ;
    **limite connue** : au-delà, il finit après la réponse, SvelteKit refuse son cookie
    (`cookies_set_after_response`) et la session peut être révoquée (panne longue du serveur
    d'auth). Un formulaire dont la page n'affiche ni `form.error` ni `form.message` (ni
    `result.data` dans son `enhance`) reçoit l'échec sans le montrer ; la saisie reste.
    Avant le 2026-12-11, un délai dépassé valait « absent » : une base lente pendant un Grand Prix
    a déconnecté dix élèves et le prof.
- `+layout.server.ts` (racine) transmet `user`, `profile` et les cookies `sb-*` au client ;
  `+layout.ts` crée le client navigateur avec un **`import()` dynamique** de `@supabase/ssr`
  (bug TDZ de Safari : [safari-webkit-tdz](../pratiques/safari-webkit-tdz.md)) et réagit à
  `onAuthStateChange` par `invalidate('supabase:auth')` — on ne fait jamais confiance à la
  session reçue côté client, on redemande au serveur.

### Les chemins d'entrée

- **Boutons des comptes fictifs (serveur de dev seulement)** : sous le formulaire de `/auth/login`,
  trois boutons envoient un compte fictif de la base locale à la même action `login`. Chargés sous
  `import.meta.env.DEV`, absents du build (garde de CI « Comptes fictifs absents du build ») ; ni
  route ni chemin d'authentification nouveau →
  [tester-sur-un-autre-appareil.md](../pratiques/tester-sur-un-autre-appareil.md#se-connecter-sans-rien-taper).
- **E-mail + mot de passe** (`/auth/login`, action `login`) : Zod → limite par IP (100 essais
  / 15 min : une classe et son prof se connectent depuis le même réseau d'établissement ; 5
  bloquait le prof devant sa classe le 2026-12-11) **et** par e-mail (3 échecs de suite / 15 min : une connexion réussie remet le compteur de
  l'adresse à zéro, `clearLoginRateLimitByEmail`) →
  `signInWithPassword` côté serveur (les cookies sont posés par le handle). Les deux
  limites sont **levées sous `pnpm dev` depuis la boucle locale** (`127.0.0.1`, `::1`,
  `::ffff:127.0.0.1`, formes exactes) : `skipsLoginRateLimit(dev, ip)`
  (`local-login-rate-limit.ts`). `dev` n'est vrai dans aucun build, donc la prod garde la
  limite ; pas de variable d'environnement, qu'on pourrait recopier sur Vercel. Le limiteur
  OAuth n'est pas concerné. Tout client relayé par un tunnel ou un proxy local (`ssh -L`,
  ngrok, cloudflared) arrive en `127.0.0.1` et échappe donc aussi au limiteur : **ne jamais
  exposer `pnpm dev` par un tunnel public**. Toute
  erreur rend le **même** message « Identifiants invalides. Tu viens de t'inscrire ? Clique d'abord le lien reçu par mail. » (pas d'énumération des comptes ; le rappel vise l'élève qui se connecte avant d'avoir confirmé son adresse).
  Le champ « Adresse email ou identifiant » accepte aussi l'**identifiant** d'un enfant inscrit
  par son parent (`noelie042`) : une saisie sans `@` est ramenée à `[a-z0-9]` (sans accent ni
  majuscule) puis changée en `noelie042@eleves.chiph.re` par `loginFormSchema`
  (`normalizeLoginIdentifier`). Le formulaire réaffiche la saisie brute, jamais l'adresse fictive.
  **Retour à la page demandée** : une page qui envoie à `/auth/login?redirectTo=<chemin>` (duel,
  Père Ubu, exercices Blockly) y est rejointe après la connexion. Le formulaire porte
  `redirectTo` dans un champ caché (son action `?/login` efface la query de la page) ;
  `destinationAfterLogin` le passe à `validateRedirectUrl` et retombe sur `/dashboard` pour un
  chemin absent, trop long (> 2 048), avec un caractère interdit dans l'en-tête `Location`
  (contrôle, ou non encodé hors latin-1 comme `€` : `redirect()` lèverait, erreur 500) ou vers un autre site (`//…`, `https://…`, `/\…`). Seuls les
  chemins passent : une adresse absolue, même du site, aussi (son chemin peut redevenir `//…`). Même
  règle pour un utilisateur déjà connecté qui ouvre la page de connexion (V332, tests :
  `login-redirection.test.ts`).
- **Google** : `googleSignIn` et `/auth/callback` sont **coupés côté serveur** tant que
  `GOOGLE_LOGIN_ENABLED` vaut `false` (la plateforme a quitté le domaine Google Workspace de
  l'ancienne école). La plomberie reste : domaine `@voltairedoha.com` imposé, profil manquant
  créé par le client service (`student`, `pending`, sans école), `next` passé par
  `validateRedirectUrl`. La photo n'est retenue que si elle est servie par Google
  (`googlePhotoUrl`, `src/lib/server/google-photo.ts`) ; elle est posée par le client service, et
  seulement si `avatar_url` est vide (la base refuse toute écriture de l'avatar par le compte
  connecté, et un avatar porté de la boutique n'est jamais écrasé).
- **Mot de passe oublié** : `/auth/reset-password` (Zod, limites IP + e-mail, réponse neutre
  rendue après une **durée plancher de 2 s** sur tous les chemins — `waitForResponseFloor` —
  pour que le temps ne trahisse pas un enfant à parent confirmé ; pour un identifiant d'enfant,
  la recherche du parent et l'envoi Brevo partent **après la réponse**, par `runAfterResponse`
  (`src/lib/server/after-response.ts`, `waitUntil` de `@vercel/functions` : un Brevo lent ne
  dépasse plus le plancher) → e-mail → `/auth/confirm?type=recovery` → `/auth/update-password`. Le champ accepte aussi
  l'identifiant d'un enfant, ou son adresse personnelle : le lien part alors à l'**élève** (adresse
  confirmée), sinon au **parent** (voir « Mots de passe des
  élèves »), jamais à l'adresse fictive.

### Le domaine fictif `eleves.chiph.re`

Un enfant sans adresse a un compte Supabase à l'adresse `<identifiant>@eleves.chiph.re`. Ce
domaine ne reçoit rien : il est **absent du DNS** (NXDOMAIN, vérifié le 2026-10-21). Un
enregistrement « null MX » (`MX 0 .`) chez OVH est une précaution **facultative** (David,
2026-10-21) : il ne servirait que si un futur joker `*.chiph.re` faisait exister le domaine. **Aucun courriel ne part vers ce domaine** : `sendEmail` (Brevo, donc
bienvenue et consentement) le refuse, `/auth/reset-password` ne le transmet pas à GoTrue (le
lien part au parent par Brevo), `/auth/register` refuse une telle adresse.

**La base réserve le domaine au serveur** (`20261021220000_domaine_fictif_reserve_au_serveur`) :
le trigger de contrainte `guard_child_account_domain_trg` sur `auth.users` refuse toute adresse
`@eleves.chiph.re` sans `app_metadata.child_account = true`, marque que seule la clé service
pose. Un `signUp` GoTrue direct ne peut donc pas squatter un identifiant. Il est **différé**
(vérifié au commit) : GoTrue insère le compte puis écrit ses `app_metadata` par un UPDATE dans
la même transaction, qu'un trigger BEFORE INSERT ne verrait pas. Un `/auth/v1/recover` direct sur
une adresse fictive ne part nulle part (domaine absent du DNS). Chantier :
[inscription-parent](../archive/wip/inscription-parent-progress.md).

### L'adresse personnelle de l'élève

Chantier `parcours-inscription` (2026-12-27), dans `src/lib/server/student-email.ts`. Table
`student_emails` (voir [base-de-donnees.md](base-de-donnees.md)) : l'adresse confirmée et la demande en
attente ; jeton de 32 octets gardé haché, 7 jours, une demande par élève (la nouvelle remplace).

- **Demander** : `requestStudentEmail`, appelée par l'étape finale de `redeemInvitation` (saisie du
  parent) ou par `POST /api/admin/users/[id]/email` (prof ou admin, 5 envois par heure et par élève).
  Refusée si c'est l'adresse d'un parent (`isSameMailbox`), déjà la sienne, ou prise
  (`student_email_is_taken` : `auth.users`, `profiles`, `student_emails`). Prise et saisie par le
  parent : gardée sans lien (`pending_taken`), la fiche le dit au prof. Aucun
  compte connecté ne lit cette colonne : le parent a le mot de passe du compte qu'il vient de créer.
- **Confirmer** : `/auth/confirm-email/[token]` (publique). L'ouvrir ne confirme rien, il faut le
  bouton ; aucune session n'est ouverte. Les refus sont refaits au clic.
  - **Identifiant exigé** d'un compte à identifiant (`checkLoginId`), 5 essais par lien
    (`confirm_attempts`, remis à zéro par un renvoi). L'essai est compté **avant** la comparaison, par une
    écriture gardée sur le compteur lu : des envois simultanés n'en gagnent pas. `?identifiant=1` dans le
    lien ne sert qu'à montrer le champ d'emblée ; le serveur l'exige sans lui.
  - Compte **à identifiant** : l'adresse du compte reste fictive ; l'adresse confirmée est un second
    nom de connexion. `resolveLoginEmail` (RPC `resolve_student_login_email`, service role) la traduit
    en adresse du compte à la connexion et au « Mot de passe oublié » ; en panne, la saisie passe
    telle quelle. Une adresse confirmée remplacée par une autre est prévenue (`sendStudentEmailReplaced`).
  - Compte **à vraie adresse** : la nouvelle remplace l'ancienne dans `auth.users` puis `profiles` ;
    profil en échec → l'ancienne est remise et le lien resservira. L'ancienne adresse est prévenue
    (`sendStudentEmailReplaced`), sans dire la nouvelle.
- **Compte à vraie adresse qui reçoit un identifiant** (cours particulier) :
  `src/lib/server/private-lessons/login-id.ts` en fait un compte à identifiant comme les autres. L'adresse,
  déjà confirmée à l'inscription, est rangée dans `student_emails` (sinon refus), puis `auth.users` et
  `profiles` prennent l'adresse fictive ; un échec défait tout. Marque `reset_to_student_only`
  (`app_metadata`) : « Mot de passe oublié » n'écrit **jamais** au parent de ce compte, même si l'adresse de
  l'élève est retirée (le prof donne alors un mot de passe provisoire). Le parent connaît l'identifiant, et
  son adresse a pu être mal tapée. Un ancien compte Google, sans mot de passe, en choisit un par « Mot de
  passe oublié ». Voir
  [comptes-classes-ecoles.md § Admin : cours particuliers](comptes-classes-ecoles.md#admin--cours-particuliers).
- **Annuler, retirer** : `DELETE …/email?pending=1` (la demande seule) ou `DELETE …/email` (l'adresse
  aussi, compte à identifiant).
- **Compte ouvert après coup avec l'adresse d'un élève** : `/auth/register` le refuse sans le dire (même
  réponse neutre, 2026-12-28) ; un `signUp` GoTrue direct reste possible. Une fois **confirmé**, ce compte l'emporte à la connexion (sinon il serait
  inaccessible) et l'élève garde son identifiant ; non confirmé, il ne change rien (sinon n'importe
  qui couperait la connexion d'un élève).
- **Limite de connexion par adresse** : elle compte ce qui est **tapé**, jamais le compte trouvé. Un
  compteur commun dirait, par son blocage, que telle adresse est celle de tel identifiant.
- **Purge** : une demande jamais confirmée part 30 jours après son échéance
  (`purgeStaleStudentEmails`, cron `invitations-cours-particulier`).

### Mots de passe des élèves

Trois recours (chantier [inscription-parent](../archive/wip/inscription-parent-progress.md), PR 3,
décisions R1-R4 du 2026-10-21), dans `src/lib/server/child-password.ts` :

- **L'élève** à identifiant dont l'adresse personnelle est confirmée : le lien part à **lui**, à tout
  âge (`recipient: 'student'`, `&pour=eleve` : la page le tutoie), par le même chemin que ci-dessous.
- **Le parent** d'un enfant à identifiant, sinon : « Mot de passe oublié » avec l'identifiant →
  `findChildResetTarget` prend la demande `parental_consents` **la plus récente, hors passage en
  cours particulier** : le lien reste au parent qui a inscrit l'élève (décision de David,
  2026-12-28 ; s'il change d'adresse, mot de passe provisoire). L'accord d'un passage se reconnaît à
  `created_at = consent_given_at` (une seule transaction, `apply_private_lesson_transfer`). Le lien ne
  part que si la demande est `granted` (adresse confirmée, R1), ou si ce parent a accepté le passage
  depuis la **même** adresse, sinon rien (réponse neutre, le prof
  reste le recours). Le jeton est **à nous**, jamais un jeton de GoTrue : celui de
  `auth.admin.generateLink`, présenté à `/auth/confirm` ou `/auth/v1/verify`, ouvrirait une
  session sur le compte de l'enfant (audit de la PR 3, B1). `createChildResetToken` tire 32
  octets aléatoires et ne garde que leur empreinte SHA-256 et l'échéance (1 h) dans
  `app_metadata.password_reset` de l'enfant (écrit par la clé service seulement ; une nouvelle
  demande remplace la précédente). Brevo envoie au parent le lien `?u=<compte>&t=<jeton>`
  (`sendChildPasswordResetEmail`). La page `/auth/reset-password/parent` valide le lien par Zod
  (`childResetLinkSchema` : uuid, jeton base64url de 20 à 128 caractères) ; son ouverture ne
  consomme rien (les antivirus ouvrent les liens). À l'envoi du formulaire,
  `setChildPasswordFromToken` relit le compte dans GoTrue, refuse un compte qui n'est pas un
  enfant (`app_metadata.child_account`), compare l'empreinte en temps constant, puis change le
  mot de passe par la clé service et efface le jeton — **aucune session n'est ouverte : le
  parent n'est jamais connecté au compte de l'enfant** (R2, décision 8). Un mot de passe refusé
  par GoTrue (`weak_password`) laisse le jeton intact : le parent réessaie. L'adresse d'une
  demande `granted` ne peut plus être réécrite par le prof (`updateParentEmail` → 409, audit
  M1) : le lien ne part qu'à l'adresse que le parent a confirmée.
- **Le prof** (ou l'admin) : bouton « Réinitialiser le mot de passe » du panneau d'un élève
  approuvé (`/dashboard/admin/users`, `StudentPasswordReset.svelte`) → `POST
/api/admin/users/[id]/password` → `setProvisionalPassword` : mot de passe lisible
  (`Tigre-Lune-47`, ~20 bits, conforme à toute politique) rendu **une fois**, jamais stocké ni
  journalisé, avec la marque `app_metadata.must_change_password = true`. Cible : un élève
  seulement, jamais un prof, un admin ni soi-même (R4, `verifyTeacherStudent`).
- **L'élève** : « Changer mon mot de passe » sur `/dashboard/profile` → `/auth/update-password`,
  qui exige l'**ancien** mot de passe (`verifyCurrentPassword`, client jetable ; borné par Zod ;
  seau dédié `checkPasswordChangeRateLimitByUser`, 5 essais / 15 min par compte, distinct de
  la connexion) sauf au retour d'un lien de courriel de moins d'une heure (`amr` = `otp`,
  `isFreshEmailLinkSession`) ou avec un mot de passe provisoire. Le bouton n'est montré
  qu'aux comptes à mot de passe (`hasPasswordLogin` : fournisseur `email`) ; un compte Google
  seul n'a pas d'ancien mot de passe à donner. Le profil d'un enfant affiche
  « Identifiant : noelie042 » au lieu de l'adresse fictive.
  **Garde d'interface seulement** (audit M2, risque accepté par David le 2026-10-21) : qui
  tient une session ouverte peut appeler `supabase.auth.updateUser` depuis la console sans
  l'ancien mot de passe. L'option « Secure password change » de GoTrue fermerait ce chemin,
  mais enverrait un code à l'adresse fictive des enfants. Qui tient la session a déjà le
  compte ; le prof et le parent peuvent réinitialiser.

**Changement obligatoire (R3)** : tant que la marque vaut `true`, `passwordChangeHandle` renvoie
chaque page vers `/auth/update-password` et répond 403 aux API et écritures (restent ouverts :
`update-password`, `logout`, `/api/errors/log`, `/api/web-vitals`). `locals.user` vient de `getUser()` : la marque se
lit à jour. Le changement par l'élève la lève par la clé service (`app_metadata` ne lui est pas
modifiable), en deux essais ; si les deux échouent, la page dit que le mot de passe est bien
changé et d'en choisir un autre si elle revient (le même serait refusé, `same_password`). Le
parent qui choisit le mot de passe la lève aussi. La fenêtre du prof ne se ferme pas pendant la
requête : fermée, le provisoire serait appliqué sans être vu.

**Sessions** (mesuré en local, 2026-10-21) : un changement par la clé service
(`auth.admin.updateUserById` avec `password` : prof, parent) **ferme toutes les sessions** de
l'élève ; un changement par l'élève (`auth.updateUser`) garde la sienne et ferme les autres ; une
mise à jour de `app_metadata` seule n'en ferme aucune.

## Profils, statuts et création de compte

### Le statut du compte

`profiles.status` (enum `user_status` : `pending | approved | rejected`) :

- `(protected)/+layout.server.ts` est **deny-by-default** : `pending` → `/auth/pending-approval` ;
  tout autre statut que `approved` → `signOut()` + `/auth/login?error=Accès refusé.` — mais il ne
  garde que les **pages**.
- **`accountStatusHandle`** (`src/lib/server/accountStatusHandle.ts`, dans le hook juste après le
  chargement du profil ; B6, 2026-10-10) : un compte non approuvé reçoit **403 sur toute API et
  toute écriture** (actions de formulaire comprises). Le test porte sur `event.route.id`, jamais sur
  le chemin brut (SvelteKit route sur le chemin décodé : `/%61pi/…` atteint `/api/…`). Restent
  ouverts : déconnexion, connexion, inscription, `update-password`, `/consent/[token]`,
  `/api/errors/log`, `/api/web-vitals` (mesures de performance anonymes, la route ne se sert pas
  de la session), `/api/account/export` et `/api/account/delete` (droits RGPD). La suppression
  d'un élève par l'admin (`/api/admin/users/[id]/delete`, client service, liste blanche de
  `serviceRoleClient.ts`) passe par `requireAdmin`.
- **La base ignore le statut, par décision** (David, 2026-10-11) : avec son jeton, un compte en
  attente garde via PostgREST ce qu'a un élève sans école ni classe — écrire ses propres données,
  écrire au prof. Aucun accès à un mineur (amitiés et conversations bornées à l'école ; données de
  jeu privées depuis le 2026-10-11). Garder le statut dans chaque policy coûterait cher pour un gain
  faible ; le garde du hook ferme l'application.
- Le prof et l'admin listent les comptes en attente via `api/admin/search-users/pending` et
  approuvent ou refusent via `api/admin/users/[id]/status` (motif dans `rejection_reason`).
  À l'approbation, l'élève reçoit une notification (`user_approved`) ; s'il est déjà inscrit dans
  des classes (inscriptions actives : une classe quittée n'est pas citée), le professeur en reçoit une aussi (`student_approved`, ciblée par rôle `teacher`,
  avec un lien vers le courriel de bienvenue).

### Qui crée le profil

**Le trigger `on_auth_user_created`** (sur `auth.users`) exécute `handle_new_user()`
(`SECURITY DEFINER`, dernière définition : `supabase/migrations/20261106164739_boutique_avatars.sql`, qui y ajoute `google_avatar_url`).
Trois branches, dans cet ordre :

1. **Code de classe** dans les métadonnées (`class_code`) — l'inscription autonome :
   résolu **dans le trigger** par `resolve_open_class_by_code()` (classe active **et**
   `registration_open`, hors de l'école de cours particuliers, où aucun code n'inscrit). Trouvé → profil `student` **`approved`**, école et niveau hérités de la
   classe, ligne `class_members`, acceptation des CGU dans `terms_acceptances`. Non trouvé →
   profil `student` **`pending`**, sans classe.
2. **Élève pré-importé** (`pending_students` non activé, même e-mail) — import par l'admin
   (`dashboard/admin/import-students`) : profil pré-rempli **`approved`**, inscrit dans ses
   `class_ids`, ligne `pending_students` marquée activée.
3. **Défaut** : `student`, **toujours `pending`** (B7, décision de David du 2026-10-10 ; avant :
   `approved` d'office hors `@voltairedoha.com`) — un `signUp` GoTrue direct ou une première
   connexion Google sans code ni pré-inscription attend l'approbation du prof. Migration
   `20261015090400`, test `tests/integration/inscription-sans-code-en-attente.test.ts`.

Le trigger **ne lit jamais** `role`, `status`, `school_id` ni `grade` dans les métadonnées
(contrôlées par l'attaquant). Il **avale ses erreurs** (`RAISE WARNING`) : un compte peut donc
rester sans profil — d'où la déconnexion de `userProfileHandle`.

### Inscription autonome (`/auth/register`)

Zod (`registerFormSchema`, politique de mot de passe, CGU obligatoires) → limites par IP
(une classe entière partage l'IP de l'école) **et** par e-mail → vérification du code par
`resolve_open_class_by_code` via le **client service** (la fonction n'est accordée qu'à
`service_role` : pas d'énumération des codes par PostgREST) → `signUp` avec `class_code`,
`firstname`, `lastname`, `terms_version` → réponse neutre « vérifie ta boîte mail ».
**Prérequis de configuration Supabase** : « Confirm email » activé ; sinon `signUp` rend une
session et l'action redirige vers `/dashboard`.

**Lien d'inscription d'une classe** (`/auth/register?code=<code>`, chantier
`lien-inscription-classe`, 2026-12-08) : le `load` lit le code de l'adresse par
`lookupClassSignupLink` (`src/lib/server/class-signup-link.ts`) — plafond par réseau
(`checkClassSignupLinkRateLimitByIP`, 200 / h, **fermé** en cas de panne ; un code mal formé ne le
consomme pas), puis `resolve_open_class_by_code` et lecture du nom de la classe et de l'école par
le client service. La page montre la classe et l'école et **cache le champ du code**, qui part en
champ caché ; l'action garde le code dans l'adresse (`?code=…&/register`). Classe fermée,
archivée ou code inconnu → « Ce lien d'inscription n'est plus valable… », sans formulaire et sans
rien révéler ; plafond atteint ou panne → leur message, sans formulaire. Réponse en
`Cache-Control: private, no-store`. **Question d'accès tranchée par David (2026-12-08)** : qui a
le code d'une classe **ouverte** lit, sans compte, le nom de la classe et celui de l'école.
L'écran du parent (`/auth/register/parent?code=…`) lit le même lien, avec les mêmes règles
(2026-12-27) : passer de l'un à l'autre garde la classe, le parent ne recopie pas le code.
Le code ne part ni vers l'analytique de Vercel ni dans le journal des erreurs : `redactSecretUrl`
le remplace par `[code]` (L280).

### Inscription par le parent (`/auth/register/parent`)

Pour un enfant sans adresse. Le parent donne code de classe, prénom de l'enfant (seul :
minimisation), mot de passe de l'enfant, son adresse et les CGU (`parentRegisterFormSchema`).
Limite par IP → code vérifié par `resolve_open_class_by_code` avant toute création → plafond par
adresse du parent (`checkChildSignupRateLimitByParentEmail`, 5 / 24 h, **fermé** en cas de panne,
clé `mailboxKey` : sans `+tag` ni points Gmail ; compté après le code, qu'un code mal tapé ne
consomme pas) → plafond de la classe (`checkChildSignupRateLimitByClass`, 5 / 24 h, seau
atomique pris juste avant la création, **fermé** en cas de panne ; 6e → 429 « Trop d'inscriptions
dans cette classe aujourd'hui… ». Pas un comptage des comptes en base : des inscriptions simultanées liraient le même
compte — audit de #1597) → `createChildAccount` :
identifiant `prenom` + 3 chiffres au hasard (4 si les 1 000 sont pris ; les comptes plus anciens
à 2 chiffres gardent le leur), compte créé par
`auth.admin.createUser` (adresse fictive confirmée d'office, `app_metadata.child_account`), profil
créé par `handle_new_user` comme pour l'élève seul (une classe fermée entre-temps → compte
supprimé). Le serveur retire ensuite le délai de grâce que la règle commune donne à tout nouveau
compte (30 jours d'accès complet) : **lecture seule jusqu'au clic du parent** (Q2). Le prénom
n'admet que lettres, espaces, tirets et apostrophes (il part dans le sujet du courriel). Puis une demande `parental_consents` en attente pour l'adresse du parent (sans elle,
l'inscription est annulée) et **un seul courriel** (`sendChildRegistrationEmail`) : identifiant +
lien `/consent/[token]`. Le lien recueille le consentement (case explicite) ou, en 1re/Tle,
confirme seulement l'adresse. Courriel en échec : le compte reste, l'écran le dit, le prof renvoie
le lien. L'écran final affiche l'identifiant. Le parent n'a **aucun compte**.

### Invitation de cours particulier (`/auth/register/invitation/[token]`)

Pour un élève invité par l'admin, quel que soit son âge (chantiers `invitation-cours-particulier` et
`parcours-inscription`) : le
parent ouvre le lien reçu par courriel, voit le prénom de l'enfant déjà écrit, choisit le mot de
passe, coche CGU et accord du parent (même texte à tout âge), et peut donner l'adresse de l'élève
(facultative, voir « L'adresse personnelle de l'élève »). Le serveur crée en clé service le compte (`createChildAuthUser`,
**sans** code de classe : la classe naît inscriptions fermées, que `handle_new_user` refuserait ;
le profil, créé en attente par la branche « défaut », est passé `approved` par le serveur), la
classe (ou l'adhésion à la classe choisie par l'admin), l'adhésion, les CGU et le consentement accordé, puis marque l'invitation utilisée ; tout
est défait si une étape échoue. Le lien vaut **7 jours**, sert **une seule fois** (l'admin peut le
renvoyer ou l'annuler tant qu'il n'a pas servi) ; une invitation finie est effacée 30 jours après,
et un compte resté orphelin (création interrompue) est supprimé par le cron de nuit. Déroulé, garde contre la double validation et contre
l'annulation : [comptes-classes-ecoles.md § Admin : cours particuliers](comptes-classes-ecoles.md#admin--cours-particuliers).
Le jeton est dans le chemin : `<meta name="referrer" content="strict-origin">`, l'origine sans le
chemin (`no-referrer` refusait le formulaire envoyé sans JavaScript, écart E98), et le même
en-tête `Referrer-Policy: strict-origin` posé par `hooks.server.ts` (`referrerPolicyFor`,
`src/lib/server/referrer-policy.ts` : la balise seule laissait partir les ressources placées
avant elle, écart L148), `X-Robots-Tag: noindex`,
`Cache-Control: private, no-store`, chemin masqué par `redactSecretUrl` ; il ne redescend pas dans
les données de la page. Pas de redirection d'un visiteur connecté : rien ne touche à sa session.

**Élève qui a déjà un compte** (S3, 2026-12-27) : la même page ne demande que l'accord du parent
(action `accept`), sans mot de passe ni CGU, et ne montre pas l'identifiant. Le compte et le mot de
passe restent. Ce parent ne devient **pas** le destinataire de « mot de passe oublié » : le lien reste au
parent qui a inscrit l'élève (§ Mots de passe des élèves). Si celui-ci n'a pas confirmé son adresse
avant le passage, le prof ne peut plus lui renvoyer de demande (un accord existe : 409) ; recours :
mot de passe provisoire. Contre les essais d'identifiants, `checkPasswordResetRateLimitByEmail` limite
aussi à 10 demandes par jour tous les identifiants d'un même prénom, avec la même réponse neutre.

Côté prof : la page des classes affiche le code, le copie, copie le lien d'inscription
(`classSignupPath`, `src/lib/utils/class-signup-link.ts`) ou l'ouvre en QR code
(`QrCodeButton`), ouvre/ferme les inscriptions (`toggleRegistration`) et crée un **nouveau code**
(`newJoinCode`) **après une fenêtre de confirmation** (« Les liens et QR codes déjà distribués ne
marcheront plus. Les élèves déjà inscrits ne sont pas touchés. »). Décisions de David du
2026-12-08 : l'ancien « Régénérer » à un clic tuait tous les liens distribués sans prévenir ; un
code qui a fui se neutralise en fermant les inscriptions, ou se remplace par « Nouveau code ».
L'admin peut aussi changer le code d'une classe dans sa page des classes (8 à 10 caractères pour
un code saisi à la main, `JOIN_CODE_MIN_LENGTH` : un code court se devinerait sur la page du
lien).

**Reporté (2026-10-22, David)** : sur `/auth/register` (élève seul), un champ « adresse d'un
parent » distinct de celui de l'élève, dont le lien de consentement ne partirait qu'après un clic
du prof sur **Approuver** (décision 10, PR 4 du chantier, jamais faite). Aujourd'hui le prof
saisit l'adresse du parent dans sa page des consentements, et un élève peut s'inscrire avec
l'adresse de son parent comme adresse de connexion. Comportements et question d'accès déjà
tranchée (Q6 : adresse lue par le prof et l'admin seulement) :
[journal archivé](../archive/wip/inscription-parent-progress.md).

### Consentement parental

`(protected)/+layout.server.ts` calcule `consentStatus` (`getConsentStatus`, `src/lib/utils/consent.ts`)
et les API sensibles appellent `requireConsent` ; **la base garde aussi** messages, marché et
démineur par un trigger sur l'auteur (`has_full_access`). Tout le reste (niveaux concernés, période de
grâce, jeton `/consent/[token]`, déclaration d'âge) : **[conformite/](conformite/)**.

### Ce que la base garantit sur `profiles`

- **Pas d'auto-promotion** : la policy « Users can update own profile » fige `role`, `status`,
  `school_id`, l'avatar (`avatar_url`, `google_avatar_url`, `worn_avatar`) et interdit
  d'augmenter `gidouilles` ; le trigger `guard_profile_role_change`
  refuse tout changement de `role` par un non-admin, quelle que soit la policy.
- **Pas d'auto-création** : l'INSERT sur `profiles` est réservé à `service_role`
  (`20261001200000_profil_cree_par_le_serveur.sql`) ; les seuls créateurs sont le trigger et le
  callback Google.
- **Pas de lecture anonyme** (`20260902094000_security_profiles_anon_read.sql`) ni de lecture
  « tout le monde » (`20260915580000_retrait_profils_lisibles_par_tous.sql`). Restent : soi,
  camarades actifs, amis, auteur d'une demande d'ami en attente, co-participants de tournoi (consentement parental valide requis), tous les élèves pour le prof
  (`is_my_student` ≡ `is_teacher_or_admin()`), tout pour l'admin (`is_admin`), les comptes
  `pending` pour le prof et l'admin.

## Élévation admin

Le prof garde **sa** session (`role = 'teacher'`). Pour agir en admin, il saisit le **mot de
passe du compte admin** ; le jeton du prof n'acquiert jamais de pouvoir admin.

1. `POST /api/admin/elevate` (prof ou admin connecté) : Zod (`adminElevateSchema`, mot de passe
   seul) → limites dédiées (`checkElevationRateLimitByIP` / `ByEmail`, distinctes du login) →
   e-mail de l'admin retrouvé côté serveur **par le client service** (aucune policy ne montre le
   profil admin au prof : sans lui, l'élévation échouait en 500 — B5, 2026-10-10) → `signInWithPassword` sur un client **éphémère**
   (`createEphemeralAuthClient` : ne persiste rien, n'écrit aucun cookie) → rôle `admin`
   relu en base → cookie posé.
2. **Cookie `ubu-admin-elevation`** : base64url de
   `{ adminUserId, accessToken, expiresAt, elevatedBy }` — `elevatedBy` = le compte dont la session
   s'est élevée ; l'élévation ne vaut que pour **cette** session (2026-10-10),
   `httpOnly`, `secure` hors dev, **`SameSite=Strict`**, durée ≤ 1 h (celle du jeton d'accès,
   **sans** jeton de rafraîchissement). Pas de chiffrement : l'intégrité vient de la signature
   du JWT, revérifiée à chaque requête. Le nom ne commence pas par `sb-` : `@supabase/ssr`
   l'ignore et la racine ne le transmet pas au client.
3. `adminElevationHandle` ne travaille que sous `/dashboard/admin*`, `/api/admin*`, `/dev`
   (pages de dev, gardées par l'élévation : `reservedAreasHandle`) et les routes d'écriture
   admin restées hors de `/api/admin` (`ADMIN_WRITE_API_PREFIXES` : `/api/questions/templates`,
   `/api/errors/bulk-resolve`, `/api/errors/delete-resolved`, `/api/bug-reports/config`). Elles vérifiaient `requireRole(locals, 'admin')`, qui lit le rôle
   du compte **connecté** (toujours `teacher` en mode administration) : 403 au prof élevé
   (2026-11-11). Sans cookie, le handle rend la main avant toute requête ; `/api/errors/log` et
   les listes publiques et anonymes des modèles (`/api/questions/templates/all` et `/series`,
   `PUBLIC_TEMPLATES_LIST_PATHS`), appelés par tous, restent hors périmètre. _Vérifié le 2026-12-09._
   **Sans session, ou avec la session d'un autre compte que `elevatedBy`, jamais d'élévation** :
   le cookie est effacé, le jeton n'est pas vérifié (poste partagé : logout, session expirée,
   élève connecté ensuite sur le même navigateur ; constat B4, 2026-10-10). Sinon : décode,
   `getUser(token)`, compare l'identifiant, relit `role = 'admin'`, puis pose
   `locals.adminSupabase` (client dont la RLS s'exécute en tant qu'admin) et
   `locals.adminElevation = { active, adminUserId, expiresAt }`.
4. `requireAdmin(locals)` rend `{ supabase, adminUserId }` : le client d'élévation s'il est
   actif, sinon `locals.supabase` pour un vrai login admin ; 401 sans session (même élevé),
   sinon 403
   « Élévation admin requise ». **Les écritures privilégiées utilisent le `supabase` rendu.**
   `adminContext(locals)` applique la même règle sans lever d'erreur (`null` sinon) : pour une
   route ouverte à tous qui en fait plus pour l'admin, comme la liste des signalements (L178,
   2026-12-19).
5. `POST /api/admin/elevate/revoke` **et `POST /auth/logout`** : `signOut()` best-effort du
   jeton admin, puis effacement du cookie. Sinon, expiration naturelle (≤ 1 h) puis nouvelle
   saisie.

La section `/dashboard/admin` redirige un prof non élevé vers `/dashboard/elevate?redirect=…`
(retour borné à `/dashboard/admin/*` et `/dev/*`, sans segment `.`/`..` ni `\` : `safeElevationRedirect`,
`src/lib/server/elevation-redirect.ts`), sauf `friendships` et `users`, ouverts au prof.
Un élève reçoit 403.

## Processus 2 — l'autorisation Google Classroom

Désactivée (`GOOGLE_CLASSROOM_ENABLED = false` : points d'entrée de l'interface masqués, et
toute route `/api/google/**` répond 403 par `assertGoogleClassroomEnabled()` — sauf
`auth/disconnect`, pour révoquer, et `auth/status`, en lecture ; B8, test
`src/routes/api/google/__tests__/interrupteur-google.test.ts`), plomberie conservée. `api/google/auth/connect` (prof) crée un `state` et un vérificateur PKCE,
stockés en cookies `httpOnly` (`google_oauth_state`, `google_code_verifier`) ; `callback`
vérifie le `state`, échange le code, chiffre les jetons (`encryptToken`, AES-256-GCM, clé
`GOOGLE_TOKEN_ENCRYPTION_KEY`) et les range dans `google_integrations`. Ce n'est **pas** une
connexion : aucune session n'est créée.

## Invariants de sécurité

1. **L'identité vient de `getUser()`**, jamais de `getSession()` ni du cookie brut.
2. **Le rôle vient de `profiles`**, jamais du JWT ni des métadonnées d'inscription.
3. **Seul `approved` entre** dans `(protected)` ; tout statut inconnu est refusé.
4. **Le pouvoir admin vit dans un état parallèle** (`locals.adminSupabase`) ; on ne modifie
   jamais `profile.role` pour élever.
5. **Le client service contourne la RLS** : seulement quand la base refuse légitimement
   l'écriture à l'utilisateur, **après** le contrôle d'identité de la route, et en
   l'ajoutant à `ALLOWED_SERVICE_ROLE_PATHS`. Lectures anonymes par le service : le document du
   lien du cours (`(public)/cours/[token]/document/[id]`, ADR 0025), où la garde est le jeton,
   vérifiée par une fonction SQL que seul le service role exécute ; de même le carnet de liaison
   (`lib/server/carnet/`, ADR 0040), après la forme du jeton et la limite de débit par IP ;
   l'invitation de cours particulier (`get_private_lesson_invitation`, garde : le jeton) et le
   lien d'inscription d'une classe (`lookupClassSignupLink`, garde : le code et le plafond par
   réseau). Le fichier d'un document de chapitre
   (`api/documents/[id]`, ADR 0029) se lit aussi par le service, après la lecture de sa ligne
   avec le client de l'utilisateur (RLS : chapitre visible, document publié).
6. **Pas d'énumération** : login, inscription et reset rendent le même message que le compte
   existe ou non.
7. **Les limites de débit échouent ouvertes** (`rateLimiter.ts` : erreur RPC → autorisé) —
   choix assumé : une panne de la table ne bloque pas les connexions d'une classe. Exceptions,
   fermées en cas de panne (`failClosed`) : élévation admin, inscription par le parent (par
   adresse du parent et par classe), lien d'inscription d'une classe, invitations de cours
   particulier, changement de mot de passe (seau par compte).
8. **Les redirections venues de l'URL** (`next`, `redirect`) passent par `validateRedirectUrl`
   ou une liste blanche équivalente. L'appelant donne la page de repli : `/dashboard` partout,
   avec `?bienvenue=1` après une inscription confirmée (`/auth/confirm`, V350).
9. **Rien n'est envoyé au domaine fictif** `eleves.chiph.re` (`isChildAccountEmail`).
10. **Le parent n'a jamais de session sur le compte de l'enfant** : son lien porte un jeton
    maison (empreinte dans `app_metadata`), jamais un jeton de GoTrue ; le mot de passe est
    changé par la clé service, sans session (`setChildPasswordFromToken`).

## Comment étendre

**Une page protégée** : la placer sous `src/routes/(protected)/` — la garde de groupe gère
session, profil et statut. Pour un rôle :

```typescript
import { requireRole } from '#lib/server/auth.ts';

export const load = async ({ locals }) => {
	requireRole(locals.profile, 'teacher'); // 403 sinon
	// …
};
```

⚠️ Une garde de `+layout.server.ts` **ne protège pas les actions de formulaire** d'un
`+page.server.ts` (SvelteKit ne rejoue pas les `load` du layout avant une action) :
chaque action refait sa garde (`requireRole(locals, …)` du middleware).

**Une API** (`+server.ts`) : rien ne la garde par défaut, elle se garde elle-même :

```typescript
import { requireRole, requireAdmin } from '#lib/server/middleware/auth.ts';

export const POST: RequestHandler = async ({ locals, request }) => {
	const { user, profile } = await requireRole(locals, 'teacher'); // 401 / 403
	// ou : const { supabase, adminUserId } = await requireAdmin(locals);
	// puis Zod sur request.json(), puis requireConsent si action élève restreinte
};
```

Attention aux deux modules homonymes : `#lib/server/auth.ts` (pages, prend `user`/`profile`,
**redirige**) et `#lib/server/middleware/auth.ts` (API, prend `locals`, **relit le profil**, rend
401/403). Toujours vérifier lequel est importé.

**Une route admin** : sous `/dashboard/admin/` ou `/api/admin/` (sinon le handle d'élévation
ne s'y exécute pas : l'ajouter à `ADMIN_WRITE_API_PREFIXES`), garde `requireAdmin` — jamais
`requireRole(locals, 'admin')`, qui refuse le prof en mode administration —, écritures avec le
client rendu.

**Une policy sur `profiles`** : poser d'abord la question d'accès à David (CLAUDE.md), tests
d'intégration obligatoires, et relire [rls-echecs-silencieux](../pratiques/rls-echecs-silencieux.md).

## Tests

| Où                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | Quoi                                                                                                                                                        |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `src/lib/server/__tests__/adminElevation.test.ts`, `adminElevationHandle.test.ts`                                                                                                                                                                                                                                                                                                                                                                                                                                                        | Cookie (encode/décode/expiration) ; handle : pas d'élévation sans session.                                                                                  |
| `src/lib/server/__tests__/reservedAreasHandle.test.ts`, `elevation-redirect.test.ts`                                                                                                                                                                                                                                                                                                                                                                                                                                                     | `/dev` et `/aide-ecriture` par compte (visiteur, élève, prof, prof élevé, admin) ; retour d'élévation borné.                                                |
| `src/routes/(public)/auth/logout/__tests__/logout.test.ts`                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | Le logout efface et révoque l'élévation.                                                                                                                    |
| `src/lib/utils/__tests__/session-cookies.test.ts`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | Plafond de 30 jours (400 → 30 j, effacement `Max-Age=0` intact) ; écriture navigateur sur `document.cookie`.                                                |
| `src/routes/api/admin/elevate/__tests__/elevate.test.ts`, `revoke/__tests__/revoke.test.ts`                                                                                                                                                                                                                                                                                                                                                                                                                                              | Endpoints d'élévation.                                                                                                                                      |
| `src/lib/server/middleware/__tests__/requireAdmin.test.ts`, `student-access.test.ts`                                                                                                                                                                                                                                                                                                                                                                                                                                                     | Gardes API.                                                                                                                                                 |
| `src/lib/server/__tests__/csrfHandle.test.ts`, `private-response.test.ts`, `validateRedirectUrl.test.ts`, `rateLimiter.test.ts`, `local-login-rate-limit.test.ts`                                                                                                                                                                                                                                                                                                                                                                        | Défenses transverses.                                                                                                                                       |
| `src/lib/server/auth/__tests__/cron.test.ts`, `auth-error-fr.test.ts`                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | Secret cron, messages traduits.                                                                                                                             |
| `src/routes/(public)/auth/{login,reset-password,update-password}/__tests__/`                                                                                                                                                                                                                                                                                                                                                                                                                                                             | Formulaires publics ; connexion par identifiant (`login-identifiant.test.ts`).                                                                              |
| `src/lib/utils/__tests__/child-account.test.ts`, `src/lib/server/email/__tests__/brevo-domaine-fictif.test.ts`                                                                                                                                                                                                                                                                                                                                                                                                                           | Identifiant → adresse fictive, choix de l'identifiant ; aucun envoi vers le domaine fictif.                                                                 |
| `src/routes/(public)/auth/register/parent/__tests__/`, `tests/integration/inscription-par-le-parent.test.ts`, `tests/integration/domaine-fictif-reserve-au-serveur.test.ts`                                                                                                                                                                                                                                                                                                                                                              | Inscription par le parent ; domaine fictif réservé au serveur.                                                                                              |
| `src/routes/(public)/auth/register/invitation/[token]/__tests__/`, `tests/integration/invitations-cours-particuliers-parent.test.ts`                                                                                                                                                                                                                                                                                                                                                                                                     | Invitation de cours particulier : page du parent, création complète et retour arrière.                                                                      |
| `src/lib/server/__tests__/child-password.test.ts`, `passwordChangeHandle.test.ts`, `tests/integration/mots-de-passe-eleves.test.ts`, `src/routes/(public)/auth/reset-password/{__tests__/identifiant-enfant.test.ts,parent/__tests__/}`, `src/routes/(public)/auth/update-password/__tests__/changer-mon-mot-de-passe.test.ts`, `src/routes/api/admin/users/[id]/password/__tests__/`, `src/lib/components/admin/__tests__/StudentPasswordReset.svelte.test.ts`, `src/routes/(protected)/dashboard/{profile,teacher/consent}/__tests__/` | Mots de passe des élèves : cible du parent (R1), jeton sans session (R2), provisoire et marque (R3), ancien mot de passe exigé, cible élève seulement (R4). |
| `tests/integration/adresse-personnelle-eleve.test.ts`, `src/routes/(public)/auth/confirm-email/[token]/__tests__/`, `src/routes/api/admin/users/[id]/email/__tests__/`, `src/lib/components/admin/__tests__/StudentEmail.svelte.test.ts`                                                                                                                                                                                                                                                                                                 | Adresse personnelle : droits, demande, confirmation, connexion, retrait, purge ; fiche de l'élève                                                           |
| `src/routes/__tests__/login-redirect.test.ts`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | `/login` → `/auth/login`.                                                                                                                                   |
| `tests/integration/admin-elevation.test.ts`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | Le client admin agit bien en tant qu'admin sous RLS.                                                                                                        |
| `tests/integration/student-self-registration.test.ts`, `security-signup-anchor.test.ts`                                                                                                                                                                                                                                                                                                                                                                                                                                                  | `handle_new_user`, code de classe.                                                                                                                          |
| `tests/integration/profile-insert-role-guard.test.ts`, `role-guard-functions.test.ts`, `security-authz-guards.test.ts`, `profiles-columns.test.ts`, `database/profile-triggers.test.ts`                                                                                                                                                                                                                                                                                                                                                  | RLS et triggers de `profiles`.                                                                                                                              |
| `tests/integration/consentement-*.test.ts`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | Consentement (voir conformite/).                                                                                                                            |
| `e2e/auth/` (`login`, `logout`, `protected-routes`)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Parcours navigateur.                                                                                                                                        |

Commandes : `pnpm test:server <fichier>`, `pnpm test:integration` (Supabase local). Aucun
test unitaire ne couvre `(protected)/+layout.server.ts`. `userProfileHandle`,
`loadUserProfile` et `isAuthServerUnavailable` : `src/lib/server/__tests__/userProfileHandle.test.ts`
(trois issues du profil, 503 sans déconnexion).

## Décisions

- [ADR 0002](../adr/0002-mono-professeur-ecole-frontiere-sociale.md) — mono-professeur, admin
  distinct joint par élévation, école = frontière sociale.
- [ADR 0003](../adr/0003-donnees-hebergees-en-ue.md) — données (dont Auth) hébergées en UE.
- Décisions sans ADR, toujours en vigueur : `getUser()` seul ; rôle lu en base ; import
  dynamique de `@supabase/ssr` ; limites de débit fail-open, sauf celles de l'invariant 7, dont l'élévation admin, fermée en cas de panne de la base
  ou d'IP / e-mail absent (B8 : une panne n'ouvre pas le forçage du mot de passe admin) ; élévation sans jeton de
  rafraîchissement, fuite ≤ 1 h acceptée ; connexion Google et Classroom coupées par drapeau,
  plomberie gardée. Historique : [élévation](../archive/wip/admin-elevation-progress.md),
  [mono-prof](../archive/wip/single-teacher-refactor.md),
  [inscription autonome](../archive/wip/student-self-registration-progress.md).

## Photos Google : jamais affichées

Depuis le 2026-12-28 (décision de David), aucune photo `googleusercontent.com` n'est montrée :
`displayedAvatarUrl` (`src/lib/utils/avatar.ts`), appelée par `src/lib/components/UserAvatar.svelte`, l'écarte,
et l'élève a l'avatar de la boutique qu'il porte, sinon l'image de son rôle. Pourquoi : la connexion Google est
coupée, ces photos ne suivent plus, et Google rend une silhouette barrée, en réponse 200, quand la photo
n'existe plus. Les liens des élèves inscrits à cette date sont effacés de la base (profil, compte, audit) par la migration `20261228130154`, et ceux de l'audit des comptes supprimés par `20261228163946` ; si Google est réactivé, `/auth/callback` et `handle_new_user` en réécriront ; Chiphre n'a jamais eu copie des images. Tout avatar passe par
`UserAvatar`, jamais par les primitives Shadcn.

## Glossaire technique

| Terme              | Sens                                                                                           |
| ------------------ | ---------------------------------------------------------------------------------------------- |
| `getUser()`        | Vérifie le jeton auprès du serveur d'auth Supabase (requête réseau). Source d'identité.        |
| `getSession()`     | Lit la session dans le cookie **sans** vérification. Jamais pour autoriser.                    |
| Cookies `sb-*`     | Jetons d'accès et de rafraîchissement de la session, gérés par `@supabase/ssr`.                |
| GoTrue             | Le serveur d'auth de Supabase (`/auth/v1/*`).                                                  |
| RLS                | Row Level Security : filtre Postgres par ligne ; un refus rend **zéro ligne**, pas une erreur. |
| `SECURITY DEFINER` | Fonction SQL exécutée avec les droits de son propriétaire (contourne la RLS).                  |
| Client service     | Client Supabase à clé `service_role` : contourne toute la RLS.                                 |
| OTP / `token_hash` | Jeton à usage unique des liens e-mail (confirmation, récupération).                            |
| PKCE, `state`      | Protections OAuth : vérificateur lié à la demande, anti-CSRF du retour.                        |
| Élévation          | État admin temporaire posé par cookie, parallèle à la session du prof.                         |
