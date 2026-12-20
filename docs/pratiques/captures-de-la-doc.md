---
couvre:
  - 'scripts/doc-captures/**'
verifie: 2026-12-18
---

# `pnpm doc:captures` : les images de la doc, refaites par une commande

> Une doc illustrée d'une capture d'écran dit **ce que montre l'image** ; quand l'écran change,
> `pnpm doc:captures <doc>` la refait. Les images sont des fichiers du dépôt, à côté de la doc
> (dossier `images/` de la doc), embarqués au build et affichés par la page Documentation : rien en
> base de données. Chantier `doc-en-clair` (PR B).

## En clair

### Ce que ça fait

Une image de la doc n'est pas collée à la main : la doc dit, juste au-dessus de l'image, quelle page
photographier et avec quel compte fictif. La commande ouvre chaque page sur le serveur de dev,
connectée à la base locale, et réécrit l'image. Le prof est photographié sur un écran d'ordinateur,
l'élève sur un téléphone, dans un navigateur réglé en français (dates en jj/mm/aaaa, heure de Paris). Les boutons flottants, les Mathoux et le bandeau des notifications sont
masqués.

### Comment s'en servir

Dans un worktree, serveur de dev lancé : `pnpm doc:captures carnet-de-liaison` refait les images du
carnet ; sans nom, toutes. **Regarder chaque image avant de la commiter** : le dépôt est public.

### Décisions

- Les images vivent dans le dépôt, à côté de la doc, pas dans la base : elles changent avec la doc,
  dans le même commit, et GitHub les montre aussi.
- Pages du parent : plus tard (aucun compte parent fictif ; le parent n'ouvre ses pages que par un
  lien).

## Déclarer une capture

Un commentaire HTML (invisible sur GitHub et sur la page Documentation) juste au-dessus de l'image,
des lignes vides permises entre les deux :

```markdown
<!-- capture: /dashboard/teacher/classes/44444444-4444-4444-8444-444444444444/carnet compte=prof -->

![Le carnet de liaison d'une classe, côté prof](images/carnet-prof.webp)
```

- **Page** (obligatoire, en premier) : chemin du site, commençant par un seul `/` ; paramètres
  `?…` gardés.
- **`compte=`** `prof`, `eleve` ou `admin` : les comptes fictifs de `pnpm voir`
  (`src/lib/dev/local-accounts.ts`). Sans compte : page publique.
- **`format=`** `ordi` (1440 × 900) ou `telephone` (iPhone 15, double densité : 780 px de large).
  Par défaut : `ordi` pour prof et admin, `telephone` sinon.
- **`zone=`** sélecteur CSS (entre guillemets s'il a des espaces) : seule la première partie qui
  y répond est photographiée. Sans zone : l'écran tel qu'il s'affiche à l'ouverture, pas la page
  entière.
  ⚠️ Les tableaux de bord défilent dans un cadre de la hauteur de l'écran : une zone plus haute que
  ce cadre est coupée en bas (2026-12-14, onglet entier de « Mes Bataillons »). Viser une partie
  plus petite.
- **`statut=`** un code d'erreur de 400 à 599 : la page doit répondre **ce code exactement**
  (photographier la page d'erreur, cf. [page-erreur.md](../systeme/page-erreur.md)). Sans lui, une
  page qui répond une erreur est refusée.
- **Image** : un `.webp` sous `docs/systeme/`, `docs/pratiques/` ou `docs/adr/`, chemin relatif à
  la doc. Une image sans déclaration (schéma fait à la main) n'est pas touchée.

## Ce qu'elle fait

```bash
pnpm doc:captures                       # toutes les captures déclarées
pnpm doc:captures carnet-de-liaison     # celles d'une doc (nom court, ou chemin sous docs/)
pnpm doc:captures --essai               # la liste, sans rien photographier
pnpm doc:captures --port 5177           # si deux serveurs tournent dans le worktree
```

1. Lit les déclarations des docs demandées. Une déclaration fautive (pas d'image derrière, page
   d'un autre site, option inconnue, image qui n'est pas un `.webp` sous `docs/`) ou une image
   déclarée deux fois (cherchée dans **toutes** les docs) : liste des fautes avec doc et ligne,
   **aucune image refaite**.
2. Trouve le serveur de dev de **ce worktree** (comme `pnpm voir`, sans jamais en lancer) et
   **refuse** si rien ne prouve qu'il vise la base locale, compte ou pas.
3. Chromium dans les deux formats (WebKit de Playwright peut faire tomber la session graphique du
   Mac mini, cf. [tache-de-nuit.md](tache-de-nuit.md)), le Chromium **complet**
   (`channel: 'chromium'`) lancé en `--lang=fr-FR`, contexte `fr-FR` et heure de Paris : la version
   allégée de Playwright écrit un champ de date en `mm/dd/yyyy` quelle que soit la langue demandée
   (vu le 2026-12-15) ; une connexion par couple compte × format.
4. Pour chaque capture : page ouverte, calme réseau, polices ; éléments `data-hors-capture`
   masqués ; image écrite en webp (qualité 80) à côté de la doc. Une capture du carnet pèse
   ~40-50 Ko.

## Échecs (l'image n'est pas écrite, les autres continuent, sortie 1)

- La page répond une erreur (≥ 400) sans `statut=`, ou un autre code que celui de `statut=`, ou
  lève une exception.
- La page renvoie vers la connexion : `compte=` manquant.
- `zone=` ne répond à rien de visible en 5 s.

## Données fictives seulement

La base locale peut porter des classes créées à la main, aux noms qui ne sont pas ceux des données
de remplissage. Photographier des pages **d'une classe fictive** (« Seconde Locale »,
`44444444-4444-4444-8444-444444444444`, de `supabase/seed/dev_accounts.sql`) plutôt que des listes
de toutes les classes, et **regarder chaque image** avant le commit.

⚠️ Le compte `eleve` est d'abord `eleve01@local.test` (celui de `pnpm db:neuf`), qui n'est **pas**
dans la Seconde Locale : une page d'élève de cette classe y sort vide (« Aucune séance publiée »)
sans erreur. Sur sa base locale, l'ajouter à la classe ; s'il vient d'y entrer, la question d'âge
et le bandeau « Période de grâce » couvrent l'écran : le déclarer « 15 ans ou plus » en local
(`profiles.age_declaration`). Vu le 2026-12-15.

⚠️ Certaines captures visent des données de la base locale **absentes du seed** (chapitre d'essai
`e9e00000-…-e8`, séance `c6fe8e9d-…`, série `e56e750e-…` ; pour les fiches : distribution
`b94eac0e-…` de « Second degré · Applications » à la Seconde Locale, séance du 2026-12-08 qui
cite cette fiche, lien de partage du cahier `DocCaptureSecondeLocale` ; pour les exercices :
affectation `dc0e0000-…-0e01` de l'exercice `47730c10-…` à `eleve01` ; pour l'analytique :
`eleve04`, `eleve12` et `eleve20` membres de la Seconde Locale ; pour l'export des compétences :
des niveaux de compétences fictifs pour les élèves de la Seconde Locale ; pour la Descente : la
Bête `be570000-0000-4000-8000-000000000001` d'`eleve01`, ordinaire, de Nombrilie, sur un point de
Seconde, avec 120 points de vie et un départ trois jours plus tard, à redater ; pour le Grand Prix :
la course `9a000000-0000-4000-8000-000000000001` « Second degré », en salle d'attente dans la
Seconde Locale, code `KXR7`, trois écuries et quatre cavaliers (`eleve01` et `eleve20` dans A,
`eleve04` dans B, `eleve12` dans C) ; pour Blockly : l'exercice Blocs public
`b10c0000-0000-4000-8000-000000000001` « Somme de 1 à n » (collège, du prof `teacher@local.test`),
départ « mettre somme à 0 » et « afficher somme » figés, cas n = 4 → 10 visible et n = 10 → 55
caché, exigence boucle. ⚠️ Une salle d'attente occupe la classe : une Bataille contre
le Czar ne s'y lance pas tant qu'elle existe ; pour la Bataille contre le Czar : la bataille
`c2a20000-0000-4000-8000-000000000001` « Second degré », **finie** (défaite, 3 PV sur 20) dans la
Seconde Locale, avec les mêmes quatre élèves (`eleve01` : 5 coups, 2 erreurs). Une bataille finie
ne bloque pas la classe, mais la règle d'une partie ouverte refuse de l'insérer tant que la course
attend : insérée avec `set local session_replication_role = replica` ; pour la surveillance des
erreurs : deux signalements d'`eleve01`, `b06a0000-0000-4000-8000-000000000001` « Correction
illisible à la question 3 », en attente, et `…-0002` « Le chrono ne s'arrête pas », résolu avec
une réponse) ; pour le consentement parental : la demande d'id `c0e5e000-0000-4000-8000-000000000001`, jeton `c0e5e000-0000-4000-8000-0000000000a1`, en attente jusqu'au 2027-12-31, de `student@local.test` (seul élève de la Seconde Locale sans autre classe : une classe rattachée à un lycée réel en afficherait le nom), adresse `parent.student@example.test`) : sur une base neuve, la
commande les déclare en échec. Les recréer, fictives, dans la Seconde Locale, puis corriger la déclaration.

## Masquer un élément

Un élément qui n'a rien à faire sur une image de doc porte `data-hors-capture` dans son composant :
aujourd'hui le bouton « Signaler » du serveur de dev, le bouton des signalements de bug, les
Mathoux et Palotins flottants, le bandeau des notifications.

## Limites connues (chantier doc-en-clair)

- **Une capture ne clique pas** : un écran qu'aucune adresse n'ouvre (une grille de jeu derrière un
  bouton, une page des avertissements qui dépend de la classe retenue par le navigateur) ne se
  photographie pas. Photographier l'écran d'avant, ou s'en passer.
- **La classe retenue par le navigateur** : l'accueil du prof retient d'office une classe locale
  (dont « 1SPE 1 », nom non fictif), qui apparaît aussi dans le travail d'`eleve01` sur ordinateur.
  Viser la Seconde Locale par l'adresse, ou une `zone=` qui l'évite.
- **Un SVG nu** (une figure seule, sans la page autour) ne se photographie pas.
- **Une doc d'un sous-dossier** se désigne par son chemin sous `docs/`
  (`pnpm doc:captures systeme/python/README.md`) : le nom court (`python/README`) est refusé.
- **Un worktree neuf** a besoin de `.env` et `.env.local` (copiés du dépôt principal) : sans eux,
  `pnpm dev` s'arrête (`env_invalid`) et il n'y a rien à photographier.

_Vérifié le 2026-12-20._

## Code

`scripts/doc-captures/logique.ts` (déclarations, docs demandées, options ; testé par
`scripts/__tests__/doc-captures.test.ts`) · `scripts/doc-captures/index.ts` (pilotage du
navigateur, vérifié en lançant la commande) · `scripts/voir/navigateur.ts` (connexion, attente,
garde de la base locale, partagés avec `pnpm voir`).
