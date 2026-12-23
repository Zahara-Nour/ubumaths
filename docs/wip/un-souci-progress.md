# un-souci — signaler un problème en deux gestes

## Reprendre ici

_Mis à jour le 2026-12-23, export sans nom ni e-mail._

- **État** : les quatre parties (#4479, #4484, #4486, #4490, #4495) et l'export sans nom ni e-mail
  (branche `feat/un-souci-export-anonyme`) sont faits, pas déployés
- **Prochaine action** : aucune à coder ; clore le chantier si David le dit (versement, archive)
- **En attente de David** : « clôt-on le chantier ? » ; `pnpm deploy:prod` quand il le décide
- **Pièges** : l'auteur relit son signalement → un modèle caché ne s'écrit jamais dans
  `session_context` ; nouvelle conversation → `PRIVATE_SEGMENTS` ou `data-capture="exclude"` ; nouvelle
  carte à deux faces → `data-capture-flip` et `data-capture-face` ; `test:verifs` : filtre
  `'verifs/un-souci'`, car « un-souci » seul lance TOUT si le worktree porte ce nom
- **Pas essayé** : image sur un vrai iPhone ; Grand Prix et Czar à l'écran (tests automatiques seulement)
- **Worktree** : aucun

## Pourquoi

Ouverture prochaine du site à tous les élèves. Constat du 2026-12-23 : formulaire trop long
(titre, description de 20 caractères), bouton absent hors du tableau de bord, et envoi peu fiable.
En un an, 6 signalements écrits à la main en prod, aucune capture.

Défauts relevés : l'adresse de la page restait celle du premier signalement (`$derived` sans
dépendance réactive) ; les erreurs des 10 dernières secondes, encore en file dans le navigateur,
arrivaient au journal après le signalement et n'y étaient pas jointes ; une adresse de plus de
500 caractères faisait refuser l'envoi ; les actions disaient `.flex` au lieu du bouton.

## Phase 0 (validée par David le 2026-12-23)

1. **Bouton « Un souci ? »** dans la barre du haut, partout, pour tout compte connecté, page
   d'erreur comprise ; dans la ligne « Quitter » en séance. L'insecte flottant disparaît. Les
   « Signaler » des fiches, du Grand Prix, du Czar et des messages ne changent pas.
2. **Envoi** : phrase facultative et trois boutons (« Ça ne marche pas », « Erreur dans
   l'exercice », « Autre ») ; chacun envoie aussitôt. Titre composé tout seul.
3. **Part tout seul** : page réellement affichée sans code secret, version du site, navigateur,
   écran, erreurs des dernières secondes comprises, dernières actions lisibles sans texte saisi ni
   nom d'élève ; dans un exercice, lequel et la réponse en cours. Une ligne l'annonce.
4. **Limites** : image ratée → envoi sans elle ; messagerie et chat → jamais d'image ; connexion
   coupée → panneau ouvert, phrase gardée ; double appui → un envoi ; plafond → message clair.
5. **Accès** : personne ne gagne de lecture. L'admin reçoit deux données de plus (image, réponse en
   cours), effacées avec le signalement.

## Phase 0 bis — question et correction (validée par David le 2026-12-23)

Constat : une correction ne joint ni modèle ni réponse ; en contrôle, Grand Prix et Czar, seul le début de
l'énoncé part ; la page de l'admin n'affiche rien de tout cela (export seulement).

1. **En correction** : modèle, tirage exact, réponse validée case par case, réponse attendue, verdict affiché.
2. **La bonne question** : chaque correction a son lien « Un souci avec cette correction ? ».
3. **Modèle caché** (contrôle, Grand Prix, Czar) : retrouvé par le serveur, montré à l'admin seul.
4. **Page de l'admin** : tout cela, et « Rejouer cette question » (même tirage, réponse de l'élève).
5. **Limites** : information manquante → le signalement part quand même ; carte de révision écrite par
   l'élève : pas concernée.

Accès : personne ne lit plus de signalements qu'avant ; l'admin y voit en plus réponse validée, verdict
et modèle caché.

## Découpage

1. Bouton, panneau, envoi fiable (+ migration : phrase courte ou vide acceptée).
2. Exercice et réponse en cours.
3. Image de la page, retirable, après essai sur de vraies pages avec formules.
4. Question et correction, pour déboguer (phase 0 bis).

## Journal

### 2026-12-23 — partie 1

- Tests d'abord : 10 rouges côté serveur ; 4 rouges en intégration **sans la migration**
  (`23514`), verts avec. Écran vérifié sur petit téléphone (barre du haut, séance, page d'erreur) :
  `e2e/verifs/un-souci-ecran.spec.ts`, `signaler-revision-ecran.spec.ts`.
- **Séances sur ordinateur aussi** : une série couvre l'en-tête du site, le bouton est donc dans la
  ligne « Quitter » sur tous les écrans, plus seulement au téléphone.
- **Capture choisie à la main retirée** du panneau (jamais utilisée) ; la route reste, pour la partie 3.
- Clics : le texte d'un bouton n'est repris que s'il est dans une liste fermée, car il peut porter
  le nom d'un camarade.

### 2026-12-23 — revues

- **Sécurité** : `page_url` laissait passer le lien « nouveau mot de passe de l'enfant » (`?u=…&t=…`),
  l'objet d'un message privé et la recherche du prof → **liste blanche** de paramètres. Le titre d'une
  page à paramètre pouvait nommer un élève → adresse générique à la place. Export : texte de l'auteur
  cité, pour qu'il ne passe pas pour une consigne donnée à Claude Code.
- **Code** : chaque partie du contexte est écartée seule ; vieux message d'échec effacé à la fermeture.
- **Assumé** : chargement à froid d'une révision, le bouton de la barre est visible un instant en plus
  de celui de « Quitter » (le serveur ne sait pas ce que la page contient) ; si le chargement du site
  lui-même échoue (compte inconnu), la page d'erreur n'a pas de bouton ; vues plein écran choisies
  (Python, tableau blanc, présentation d'un notebook) : en sortir pour signaler.

### 2026-12-23 — partie 2

- Branché dans les composants communs (`QuestionCard`, `FlashCard`, `ExerciseDisplay`, fenêtre d'un
  exercice de fiche, page d'un exercice Python), pas page par page. Aucune migration : le contexte est
  du JSON.
- **Relevé à l'ouverture du panneau**, pas à l'envoi : en contrôle blanc le chrono continue, et le
  signalement portait sinon la question suivante.
- Plusieurs questions à l'écran : la dernière touchée, sinon toutes les visibles (4 au plus) plutôt
  qu'un choix au hasard.
- Pas déclarées : cartes de révision personnelles (contenu écrit par l'élève) et jeux ; la page suffit.
- **Revues** : sans `checkVisibility` (iOS 16), le panneau ne s'ouvrait plus → repli, et un relevé en
  panne n'empêche jamais de signaler. En contrôle, Grand Prix et Czar, le modèle est caché : tout était
  jeté alors que le panneau l'annonçait → le début de l'énoncé part à la place. L'export relit `work`
  par le schéma (un compte peut insérer un signalement sans la route) ; version du site et navigateur
  neutralisés aussi.
- Au registre : T58, T59, L246 (antérieurs). Filtre de `test:verifs` : `e2e/verifs/un-souci-`, car
  `un-souci` seul correspond au nom du worktree et lance toute la suite.

### 2026-12-23 — partie 3

- **Essai d'abord** (8 pages réelles, téléphone simulé) : `@zumer/snapdom` retenu, 0,1 à 0,35 s contre
  jusqu'à 7 s pour les deux autres ; formules, champ de maths et clavier fidèles, Safari compris.
- Image prise à l'ouverture, cochée d'avance, montrée en petit ; elle part après le signalement,
  seulement si elle a été montrée.
- **Trouvé à l'écran, pas par les tests** : le masquage des champs couvrait aussi la réponse en maths
  (MathLive rend son champ éditable) ; test ajouté avec un vrai `math-field`.
- **Revue de sécurité** : la conversation du tuteur, à côté d'un exercice, était photographiée →
  `data-capture="exclude"` sur le composant. L'image pas encore montrée ne part plus.
- Sans image : messagerie, chat, tuteur, modération, notifications, échanges, liste des signalements.
- Confidentialité : politique v1.8 § 3.4 (vouvoiement de la page), registre T7, AIPD.

### 2026-12-23 — textes tapés visibles

- Masquer tous les textes tapés était un choix de la session, pas de David ; tranché par lui : c'est
  trop (une recherche sans résultat était illisible sur l'image). Restent masqués les mots de passe
  seuls, même affichés (`data-secret`). Panneau, politique § 3.4, registre et AIPD accordés.

### 2026-12-23 — export sans nom ni e-mail

- L'export pour Claude Code ne donne que le rôle (« élève », « prof », « admin ») ; la route ne lit
  plus nom ni e-mail. Test d'abord : 3 rouges, puis verts. Revue et audit sans finding bloquant.
- Reste, antérieur : adresse complète des requêtes lentes → écart T60. Texte libre non filtré : dit
  dans la doc.

### Confidentialité — phrase à publier

> Quand tu signales un problème avec « Un souci ? », nous recevons ton nom, la page, tes derniers
> clics, ton navigateur, la taille de ton écran et, dans un exercice, la question affichée et ta
> réponse en cours. Seul l'administrateur du site les lit.

Publiée avec la partie 3, image comprise (politique v1.8, § 3.4).
