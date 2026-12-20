# Chantier `doc-en-clair` — des docs lisibles par David

## Reprendre ici

_Mis à jour le 2026-12-20, après le lot `programmes/` (sous-dossiers de `systeme/` finis)._

- **État** : « En clair » écrits et illustrés : carnet (2), `comptes-classes-ecoles` (1),
  `evaluations` (2), `cours-et-chapitres` (4), `fiches-et-pdf` (3), `questions` (3),
  `exercices` (4), `atelier` (3), `srs` (3), `analytique-prof` (3), `outils-prof` (1),
  `tableaux-de-bord-et-navigation` (2), `messagerie-et-moderation` (2),
  `organisation-et-documents` (1), `export-competences` (1), `jeux-et-economie` (3), `conduite`
  (0 : pas d'écran à elle), `descente` (1), `grand-prix` (3), `bataille-czar` (3),
  `buddy-palotins` (1), `mathoux` (2), `univers-chiphre` (4), `calculatrice` (1), `grapheur` (1), `dictionnaire` (1), `simulateur-moyennes` (1), `blockly` (1), `tuteur-ia` (1),
  `guides-calculatrices` (1), `qr-codes` (1), `statistiques` (2), `carte-des-fonctionnalites` (3), `page-erreur` (3, #4239), `contexte-de-calcul` (0 : pas d'écran), `auth` (3), `surveillance-des-erreurs` (3), `editeur-riche` (2), `seo` (1), `grandeurs` (1), `atelier-syntaxe` (0 : la console ne se photographie pas), `architecture-generale` (0 : pas d'écran), `ubumark` (2), `pnpm-math` (0 : pas d'écran), `base-de-donnees` (0 : pas d'écran), `realtime` (0 : écrans déjà illustrés ailleurs), `coquille-et-caches` (1), `serveur` (1), `utilitaires-et-demos` (3), `conformite/violation-de-donnees` (0 : pas d'écran), `conformite/aipd-dpia` (1), `conformite/consentement-parental` (2), `conformite/registre-traitements` (0 : pas d'écran), `conformite/audit-trail` (1), `conformite/rgpd` (1), `conformite/README` (0 : pas d'écran), `conformite/registre-sous-traitants` (0 : pas d'écran), `pratiques/signaler-depuis-la-page` (0 : bouton masqué des captures), `pratiques/prevenir-david` (0 : notification sur l'iPhone), `pratiques/voir-une-page` (0 : l'outil sort des images de pages déjà illustrées ailleurs), `pratiques/alertes-machine` (0 : notification sur l'iPhone), `pratiques/base-de-donnees` (0 : pas d'écran), `pratiques/tester-sur-un-autre-appareil` (1 : boutons des comptes fictifs), `pratiques/shtam-articles` (1 : encadré « Le vrai du faux » d'un article court ; celui du Czar dépasse l'écran), `pratiques/claude-md-pourquoi` (0 : pas d'écran), `pratiques/failles-de-dependances` (0 : pas d'écran), `pratiques/qualite` (0 : pas d'écran), `pratiques/core-web-vitals` (0 : le relevé est une issue GitHub), `pratiques/safari-webkit-tdz` (0 : pas d'écran, doc restée en anglais), `pratiques/commandes` (0 : pas d'écran), `pratiques/composants-ui` (1 : bouton « Retour aux decks » au-dessus du titre), `pratiques/corrections-redaction` (0 : base locale sans modèle de question), `pratiques/couvrir-un-niveau` (0 : base locale sans modèle de question), `pratiques/css-color-tokens` (0 : règles d'écriture du code, pas d'écran à elles), `pratiques/enonces-redaction` (0 : base locale sans modèle de question ; exemple de fiche en bloc de texte), `pratiques/environnement-de-dev` (0 : pas d'écran), `pratiques/evaluations` (0 : fiches d'évaluation déjà illustrées par la doc système `evaluations`), `pratiques/fiches-exercices` (0 : fiches déjà illustrées par la doc système `fiches-et-pdf`), `pratiques/git-workflow` (0 : pas d'écran), `pratiques/mesures-mac-mini` (0 : pas d'écran), `pratiques/notation-unites` (0 : l'Atelier aux grandeurs déjà illustré par la doc système `grandeurs`), `pratiques/observabilite-erreurs-prod` (0 : page des erreurs déjà illustrée par `surveillance-des-erreurs`, relevé Vercel hors du site), `pratiques/procedure-restauration` (0 : pas d'écran), `pratiques/registre-des-ecarts` (0 : le registre est un fichier, `pnpm ecarts` sort au terminal), `pratiques/rls-echecs-silencieux` (0 : pas d'écran), `pratiques/skills-claude` (0 : pas d'écran), `pratiques/svelte-typescript` (0 : pas d'écran), `pratiques/nouveau-defi` (1 : page des Comptes de Mère Ubu sans compte ; la grille demande un clic), `pratiques/tache-de-nuit` (0 : pas d'écran), `pratiques/tests` (0 : pas d'écran), `pratiques/warning-svelte` (0 : pas d'écran), `pratiques/worktrees` (0 : pas d'écran), `mathast/` (1 : vitrine de la Structure d'une expression ; README complet, 6 courts), `python/` (1 : Playground ; README complet, 5 courts), `geometrie/` (2 : vitrine, bibliothèque des constructions ; README complet, 2 courts). ·
  **Prochaine action** : sous-dossiers de `systeme/` finis (`mathast/`, `python/`,
  `geometrie/`, `programmes/`). Recompter le découpage contre ce qui est fait, puis proposer de
  clore (versement du journal, retrait des worktrees ci-dessous). ·
  **En attente de David** : accord pour clore et retirer les worktrees ; D62 (qui peut taguer). ·
  **Pièges** : classes locales aux noms non fictifs (dont « 1SPE 1 », retenue d'office par
  l'accueil du prof et présente dans le travail d'`eleve01` sur ordinateur) → Seconde Locale
  seulement, sinon une `zone=` qui l'évite ; une `zone=` plus haute que l'écran sort blanche ;
  regarder chaque image ; compte `eleve` = `eleve01` ; données locales hors seed listées dans
  `pratiques/captures-de-la-doc.md` ; rendu de la page Documentation : `pnpm voir
/dashboard/admin/docs/systeme/<doc> --compte admin --ordi --chrome` ; une capture ne clique pas
  (classe retenue par le navigateur : page des avertissements non photographiable) ; Palotins et
  Mathoux flottants masqués sur toute capture (`data-hors-capture`), un SVG nu ne se photographie
  pas ; exercice Blocs fictif `b10c0000-…-0001` créé en base locale (déclaré dans `captures-de-la-doc.md`) ; base locale sans aucun modèle de question (calculatrice dans une question non
  photographiable) ; la course
  `9a000000-…-0001` en salle d'attente occupe la Seconde Locale (la bataille finie
  `c2a20000-…-0001` y a été insérée en `session_replication_role = replica`). ·
  une page d'erreur se photographie avec `statut=404` (option ajoutée au lot page-erreur) ;
  « En clair » = jusqu'au `##` suivant : tout encadré ou tableau placé après lui s'affiche déplié (corrigé pour carnet et AIPD au lot consentement) ;
  un lien `/atelier?a=0…` porte les valeurs rangées en LaTeX (`90\unit{km/h}`), pas tapées (`90 km/h` → algèbre) ;
  **Worktree / branche** : aucun en cours. Pour la suite, en
  créer un neuf (`docs/doc-en-clair-<doc>`) depuis `origin/main`. Restes à retirer avec l'accord
  de David en fin de chantier : worktrees `ubumaths-wt-doc-en-clair-tache-de-nuit`, `-nouveau-defi`, `-svelte-ts`, `-skills`, `-rls`, `-registre-ecarts`, `-restauration`, `-observabilite`, `-notation-unites`, `-mesures-mac`, `-git-workflow`, `-fiches-exercices`, `-evaluations-pratiques`, `-environnement`, `-enonces`, `-css-tokens`, `-couvrir-un-niveau`, `-corrections-redaction`, `-composants-ui`, `-commandes`, `-safari`, `-cwv`, `-qualite`, `-failles`, `-claude-md`, `-shtam`, `-lien`, `-pratiques-bdd`, `-alertes-machine`, `-voir`, `-prevenir`, `-signaler`, `-conformite-fin`, `-rgpd`, `-audit-trail`, `-registre-traitements`, `-consentement`, `-aipd`, `-violation`, `-utilitaires`, `-serveur`, `-coquille-et-caches`, `-realtime`, `-base-de-donnees`, `-pnpm-math`, `-ubumark`, `-architecture`, `-atelier-syntaxe`, `-grandeurs`, `-seo`, `-editeur-riche`, `-surveillance`, `-auth`, `-contexte-de-calcul`, `-carte`, `-statistiques`, `-qr-codes`, `-guides-calculatrices`, `-tuteur-ia`, `-blockly`, `-simulateur`, `-dictionnaire`, `-grapheur`, `-calculatrice`, `-univers`, `-mathoux`, `-buddy-palotins`, `-bataille-czar`, `-grand-prix`, `-descente`, `-conduite`, `-jeux`,
  `-export-competences`,
  `-organisation`, `-messagerie`, `-tableaux-de-bord`, `-outils-prof`, `-analytique-prof`, ancien
  `ubumaths-wt-doc-en-clair` (`docs/doc-en-clair-fiches`), dossier
  `ubumaths-wt-doc-en-clair-exercices`, branche `docs/doc-en-clair-cahier`.

## Demande de David (2026-12-14)

« J'ai feuilleté la doc : c'est destiné à qui ? À moi ou à toi ? Tu as besoin de docs complètes pour
travailler, mais moi j'ai besoin de docs lisibles et sans aller trop loin dans la technique. Pour
l'instant, je considère que les pages sont illisibles pour moi. »

Choix : **option 1**, une partie pour David en tête de chaque doc, la page Documentation n'affiche
qu'elle, la technique reste dessous, repliée. Pas forcément concise : claire mais assez détaillée pour
savoir :

- ce que fait l'appli, partie par partie ;
- les décisions d'architecture et leurs raisons ;
- comment utiliser les différentes parties ;
- les améliorations qu'on pourrait apporter.

Écartée : une doc à part (`docs/guide/`), deux textes à tenir d'accord par sujet.

## Phase 0 — proposition (2026-12-14)

- **Titre** : « En clair » (pas « En bref » : la partie n'est pas courte).
- **Quatre sous-parties, toujours dans cet ordre** : Ce que ça fait · Comment s'en servir (par
  personne : prof, élève, parent, admin) · Les décisions et pourquoi · Ce qu'on pourrait améliorer.
- **Règles d'écriture** : vocabulaire de l'écran et de CONTEXT.md ; aucun nom de fichier, de table, de
  fonction, de code d'écart ; une date quand une décision en a une ; les améliorations viennent des
  limites connues, des ADR et du registre des écarts, jamais inventées.
- **Page** (PR) : « En clair » affiché ; le reste sous un bloc replié « Détails techniques ».
- **Tenue à jour** : la skill `doc-a-jour` relit l'« En clair » quand elle touche une doc.

Questions :

- **Q1** — la forme de l'exemple ci-dessous convient-elle (longueur, ton, niveau de détail) ?
- **Q2** — ordre : les parties que David utilise comme prof d'abord ?
- **Q3** — `pratiques/` (comment on travaille ensemble) : un « En clair » aussi, ou seulement `systeme/` ?

## Réponses de David (2026-12-14)

- **Q1, Q2, Q3** : oui (forme de l'exemple, prof d'abord, `pratiques/` aussi).
- **Ajout de David** : des images (captures) bien choisies pour illustrer.
- **Q4 et découpage** : validés (« oui »), avec relance de session avant de commencer.

## Captures — proposition (2026-12-14)

- **Q4** — captures **refaites par une commande** : la doc dit ce qu'elle montre (page, compte
  fictif, téléphone ou ordinateur) ; `pnpm doc:captures` refait toutes les images quand l'écran
  change, depuis le serveur de dev du worktree et la base locale (comme `pnpm voir`). Prof en format
  ordinateur, élève et parent en format téléphone. Images compressées ; publiques comme tout le
  dépôt (données fictives seulement).

## Découpage (2026-12-14, validé par David)

1. **PR A — la page** : « En clair » affiché, le reste replié sous « Détails techniques » ; images
   des docs affichées (poids embarqué mesuré).
2. **PR B — `pnpm doc:captures`** : images déclarées dans les docs, refaites depuis le serveur de dev
   du worktree.
3. **Lots d'écriture** (doc seule, commits sur `main`, en parallèle de A) : parties du prof d'abord
   (classes, évaluations, cahier, cours, fiches), puis le reste de `systeme/`, puis `pratiques/`.
   Chaque « En clair » confronté au code ; captures ajoutées une fois B mergée.

## Exemple : `systeme/carnet-de-liaison.md`

### Ce que ça fait

Le carnet de liaison permet aux parents de suivre le travail de leur enfant **sans créer de compte**.
Chaque parent (deux au plus par élève) reçoit par courriel un lien personnel vers une page qui montre :

- le prénom de l'enfant ;
- une case par semaine depuis la rentrée, qui dit combien de jours il a travaillé : 0, 1, 2 ou 3,
  4 et plus (jamais le nombre exact, ni les jours) ;
- le nombre de révisions en retard ;
- les évaluations faites ou non (jamais la note) ;
- les liens du cahier de texte et du cours de sa classe.

L'élève voit exactement la même page dans son Cabinet (« Tes parents voient cette page »), avec la
liste des courriels envoyés à ses parents.

Les parents ne reçoivent pas un bilan chaque semaine. Un courriel part **seulement quand quelque chose
cloche** : une évaluation pas faite une semaine après l'échéance, des révisions en retard depuis
longtemps, plusieurs jours de classe sans travail. Au plus un par semaine, et rien pendant les
vacances, sauf pour une évaluation à rendre. Une fois par trimestre, un courriel **positif** part s'il
y a du vrai à dire (« a travaillé régulièrement », « révisions à jour »). Un parent de deux enfants
reçoit un seul courriel qui parle des deux.

Tout se compte depuis la rentrée, ou depuis l'arrivée de l'élève dans la classe ; un changement de
classe en cours d'année ne remet rien à zéro.

### Comment s'en servir

**Le prof** — bouton « Carnet de liaison » de la liste des classes :

1. **Activer** le carnet pour la classe ; la page annonce d'avance combien de courriels vont partir.
2. Régler les **seuils** des alertes (combien de jours de retard ou d'inactivité).
3. **« Envoyer les liens manquants »** : les parents déjà connus (consentement parental) reçoivent
   leur lien ; les adresses à confirmer reçoivent une demande de confirmation.
4. Par élève : voir où en est chaque adresse (à confirmer, confirmée, rejetée par la messagerie…),
   ajouter une adresse, renvoyer la confirmation, envoyer un nouveau lien, **retirer** une adresse
   fausse, **couper le partage** (par exemple un élève majeur qui le demande).

Ensuite, rien à faire : chaque jour vers 17 h (18 h l'été), Chiphre envoie les liens aux nouveaux
arrivés et les alertes.

**L'élève** — entrée « Carnet de liaison » du menu : voir sa page, les courriels partis, ajouter
l'adresse d'un parent.

**Le parent** :

1. Il reçoit « Confirmer mon adresse » (sauf si l'adresse vient du consentement parental : elle est
   déjà confirmée). Il peut aussi répondre « Je ne suis pas le parent ».
2. Après confirmation, il reçoit son lien par courriel ; à garder.
3. « Ne plus recevoir ces courriels » en un clic : la page reste ouverte.
4. Lien perdu : page « J'ai perdu mon lien » ; un nouveau lien arrive, l'ancien ne marche plus.

**L'admin** — page des tâches planifiées : lancer le passage du jour à la main.

### Les décisions et pourquoi

Décidé le 2026-11-16 (ADR 0040), complété ensuite :

- **Pas de compte parent** : trop lourd, et la règle d'octobre est que le parent ne voit rien du compte
  de l'enfant. À rediscuter pour l'offre payante.
- **Un lien par parent**, pas un par famille : on peut couper l'un sans l'autre, et on sait d'où
  vient une fuite.
- **Des courriels sur alerte seulement**, pas de bilan hebdomadaire : les familles sont déjà
  submergées.
- **Jamais les notes** : elles relèvent de l'offre payante et ouvriraient une nouvelle question de
  confidentialité.
- **L'élève ne peut pas cacher son carnet** : l'autorité parentale court jusqu'à 18 ans. Un élève
  majeur demande au prof de couper le partage ; pas d'arrêt automatique à 18 ans, qui obligerait à
  enregistrer la date de naissance.
- **Ni temps passé** (mal mesuré : un onglet ouvert compterait comme du travail), **ni avertissements
  de comportement** (mal compris hors de la classe).
- **« Retirer une adresse » sert à corriger une adresse fausse**, pas à écarter un parent : un parent
  qui a l'autorité parentale a le droit d'être informé.
- **Accepté le 2026-11-16** : un nouveau lien annule l'ancien avant l'envoi du courriel ; si l'envoi
  échoue, le parent attend le renvoi (le prof voit « dernier envoi en échec »). Une gêne, sans fuite.
- **Un seul courriel par parent et par jour** (2026-11-24), même avec deux enfants.

### Ce qu'on pourrait améliorer

- Les **élèves hors classe** n'ont pas de carnet.
- Un **nouveau type de travail** n'apparaît dans le carnet que si on l'y ajoute exprès.
- Retirer une adresse ou couper le partage **ne ferme pas les liens du cahier et du cours** que le
  parent a déjà vus : il faut que le prof les renouvelle.
- Dans un courriel qui parle de deux enfants, le « Se désabonner » de la messagerie n'arrête que le
  **premier** ; les autres s'arrêtent par leur propre bouton.
- Un parent de deux enfants dont les alertes tombent des jours différents peut recevoir **deux
  courriels dans la semaine**.
- L'historique des courriels est effacé au bout d'**un an** : ni l'élève ni le prof ne voient les
  plus anciens.
- Plus tard, avec l'offre payante : les notes, un compte parent.

## PR A — comportements (2026-12-14)

**Nominal**

- Une doc qui a une section `## En clair` (titre exact, n'importe où, d'habitude juste sous le
  titre) : la page montre le titre, la date de revérification, puis le texte de « En clair » (ses
  `###` compris) ; tout le reste (intro technique, autres sections, code décrit, sommaire) est dans
  un bloc replié « Détails techniques ».
- Le sommaire ne liste que les titres de la partie technique ; les ancres restent uniques sur toute
  la page, dans l'ordre du fichier (comme GitHub).
- Une image `![texte](images/x.webp)` écrite dans une doc publiée (chemin relatif à la doc, comme
  sur GitHub) est embarquée au build et affichée (chargement différé), en format png, jpg, webp,
  avif ou gif.

**Limites**

- Doc sans « En clair » : affichée comme aujourd'hui, rien de replié en plus.
- Section « En clair » vide : traitée comme absente.
- Une adresse `#ancre` qui vise la partie technique ouvre le bloc replié.
- Une image dans un bloc de code n'est pas une image (pas embarquée).

**Erreurs**

- Image non embarquée (doc non publiée, fichier hors de `systeme/` `pratiques/` `adr/`, adresse
  externe, SVG — un SVG ouvert seul peut porter du script) : un lien vers le fichier sur GitHub, avec
  le texte de l'image ; jamais une image cassée ni une adresse externe (CSP `img-src 'self'`).
- Image référencée mais absente du disque : pas importée (sinon toute la page tombe, revue du
  2026-12-14), avertissement du plugin au build, lien au rendu.

## PR A — fait (2026-12-14)

- Code : `parseMarkdown` rend `enClair` à part ; `DocArticle.svelte` replie le reste sous « Détails
  techniques » (ancre `#…` → ouvert) ; plugin `virtual:docs-index` : `DOC_IMAGES` (`?url`) des images
  citées par les docs publiées ; une image non embarquée devient un lien. Skill `doc-a-jour` : § 3 ter
  (relire l'« En clair »). Doc : `systeme/surveillance-des-erreurs.md` (rendu).
- Vu à l'écran (`pnpm voir`, admin, iPhone WebKit et ordinateur Chrome) avec un « En clair » et une
  image d'essai, non commités : texte seul, image affichée, « Détails techniques » fermé en bas ;
  `#le-jeton` l'ouvre. 0 erreur de console.
- **Poids mesuré** (build avec une image de 235 Ko) : l'image sort dans les fichiers statiques ET
  dans la fonction Vercel (l'adaptateur y copie tout asset importé côté serveur, comme les avatars
  et les polices KaTeX). Fonction : 96 Mo, plafond 250 Mo. Une centaine de captures webp de ~80 Ko
  ≈ +8 Mo : acceptable ; PR B compresse (webp) pour rester bas.

## En clair du carnet — confronté au code du carnet (2026-12-14)

22 affirmations exactes. À corriger avant le commit sur `main` :

**Fausses**

1. « Envoyer les liens manquants » n'envoie aucune demande de confirmation : il crée les adresses
   des consentements accordés (déjà confirmées), confirme d'office celles en attente qu'un
   consentement couvre, et envoie un lien aux adresses confirmées qui n'en ont pas. La demande de
   confirmation part quand le prof ajoute l'adresse (« Envoyer la confirmation ») ou la renvoie
   (« Renvoyer la confirmation », 3 envois au plus).
2. Évaluation : l'alerte part dès l'échéance passée (évaluation pas rendue) ; au-delà d'une semaine
   de retard elle n'alerte plus (fenêtre de rattrapage, pas un délai d'attente).
3. Page parent : « J'ai perdu le lien de mon carnet » (bouton « Recevoir un nouveau lien »).
4. Admin : page « CRON Jobs », bouton « Relancer ce job ».

**Imprécises**

5. Évaluations : celles des 5 dernières semaines et à venir (plus celles sans échéance non faites
   de l'année), faites ou non ; la régularité, elle, compte depuis la rentrée.
6. Réglages : interrupteur « Une évaluation n'est pas faite à son échéance », « Révisions en retard
   depuis (jours) » (7), « Aucun travail depuis (jours) » (15, min 3, jours de classe hors
   vacances), interrupteur « Un message positif en fin de trimestre » (se coupe par classe).
7. Trimestriel : dans les 30 jours après la fin du trimestre, hors vacances ; « régulier » = un jour
   actif dans au moins 2 semaines de classe sur 3 ; phrases réelles « a travaillé régulièrement ce
   trimestre », « Ses révisions sont à jour ».
8. « Au plus un par semaine » : par adresse et par élève (6 j 12 h), trimestriel compris ; un seul
   courriel pour deux enfants seulement dans un même passage.
9. Bouton exact : « Je ne suis pas le parent de cet élève ».
10. Envoi de lien en échec : le passage du lendemain réessaie tout seul ; le prof voit « dernier
    envoi en échec » en attendant.
11. Historique : l'élève ne voit que les 30 derniers courriels ; effacés au bout d'un an ; le prof
    n'a pas de liste.

**Fait (2026-12-14)** : les 11 corrections appliquées, « En clair » inséré sous le titre de
`systeme/carnet-de-liaison.md` (libellés de l'écran revérifiés par grep : « Envoyer la confirmation »,
« Renvoyer la confirmation », « Retirer cette adresse », « Je ne suis pas le parent de cet élève »).

## PR B — `pnpm doc:captures` (2026-12-14)

- Phase 0 : David suit mes recommandations (« je suis tes recos ») : déclaration `<!-- capture: … -->`
  au-dessus de l'image, prof en ordinateur, élève en téléphone, `zone=`, refus hors base locale ;
  pages du parent plus tard. Images = fichiers du dépôt à côté de la doc, pas la base (réponse à
  sa question, déjà décidé en PR A).
- Code : `scripts/doc-captures/{logique,index}.ts`, `scripts/voir/navigateur.ts` (partagé avec
  `pnpm voir`), attribut `data-hors-capture` (Signaler, bug, Mathoux, Palotins, bandeau des
  notifications). Doc : `pratiques/captures-de-la-doc.md`.
- Vu : les 2 captures du carnet (48 et 39 Ko), propres ; refus vérifiés en vrai (page sans compte →
  connexion, zone absente) ; zone valide.
- Trouvé : la base locale porte des classes aux noms non fictifs (créées à la main) → seulement des
  pages de la classe « Seconde Locale ».
- Revue `code-reviewer` (Sonnet) : aucun bloquant (garde de base locale, cible locale, écriture sous
  `docs/` vérifiées) ; corrigé : une erreur de Playwright n'arrête plus la série, blocs de code
  fermés par la même clôture, option répétée refusée, doublons à la casse près.

## Lot classes — `comptes-classes-ecoles.md` (2026-12-14)

- « En clair » écrit sous le titre, confronté au code de « Mes Bataillons », de la carte
  « Groupes », des pages admin (classes, composition, écoles, utilisateurs, import, cours
  particuliers) et de la question d'âge. Corrigé pendant la confrontation : l'élévation demande le
  mot de passe de **l'admin** ; l'import rattache aussitôt un élève qui a déjà un compte ; le prof
  peut annuler la réponse d'âge (page des consentements) ; « Mode Test » est en haut des pages du
  prof, sur ordinateur seulement.
- Améliorations relevées (limites constatées dans le code ou la doc, aucune inventée) : codes de
  classe inconnus ignorés en silence à l'import, UAI absent de l'import d'écoles par tableur, page
  des écoles en partie en anglais, suppression d'un créneau par la fenêtre du navigateur, renvoi
  d'invitation dont le courriel échoue, groupes seulement manuels.
- **Pas de capture** : « Mes Bataillons » ouvre l'onglet de la première classe par ordre
  alphabétique (en local : une classe aux noms non fictifs, avec ses élèves) et affiche tous les
  noms de classes dans la barre d'onglets. Question à David : (a) petite PR, la page lit
  `?classe=<id>` pour ouvrir un onglet, et la capture vise la Seconde Locale avec une `zone=` qui
  exclut la barre ; (b) renommer en local les classes non fictives (base locale seulement) ; (c) pas
  d'image pour cette doc.
- **Réponse de David (2026-12-14)** : « je suis tes recos » → (a). Fait : `initialClassTab`
  (`?classe=<id>`, sinon la première classe ; testé), capture de l'en-tête de la Seconde Locale
  (8 Ko, regardée : aucune autre classe, compte fictif). Un premier essai sur l'onglet entier était
  coupé en bas (le tableau de bord défile dans un cadre de la hauteur de l'écran) : limite écrite
  dans `captures-de-la-doc.md`. Revue : aucune (correctif d'UI < 30 lignes sans logique).

## Lot évaluations — `evaluations.md` (2026-12-15)

- « En clair » écrit sous l'intro, confronté au code : menu du prof (« Séries », « Contrôles en
  ligne », « Observations »), cartes et onglets des contrôles, page « Nouveau contrôle » (en deux
  temps : « Suivant », puis récapitulatif, « Enregistrer en brouillon » / « Publier »), page
  d'assignation, résultats, observations (« Créer et déclarer le périmètre », « Saisir en séance »,
  « Enregistrer la saisie »), niveaux de compétence (Insuffisante, Fragile, Satisfaisante, Très
  bonne maîtrise), presques évaluations (« Zygomatics », « Ajouter une parodie d'évaluation »),
  mode test (« Mode Test », « Affichage : Étudiants réels »). Raisons des décisions : seulement
  celles écrites (ADR 0001, 0015, 0035 ; journal archivé `series-formes-progress.md`, Q24, Q33-Q37 :
  dates seules, aucune raison écrite, donc aucune donnée).
- Améliorations relevées dans le code : page de dépôt des presques évaluations sans lien dans le
  menu ; pas de bouton d'essai du contrôle ; suppression d'une assignation par `confirm()` ;
  libellés (genres, majuscules, « Étudiants ») ; niveau en code (« T_SPE ») ; L192 (cahier).
- Captures : page d'attente « En classe » (lien public, modèle `0e39dbfb…` posé par migration,
  15 Ko) ; « Nouveau contrôle » (22 Ko). Toutes deux regardées : aucun nom d'élève.
- Trouvé : le champ de date sortait en `mm/dd/yyyy` ; ni `locale` du contexte ni `--lang` ne
  suffisent avec le Chromium allégé de Playwright, seul le Chromium complet (`channel: 'chromium'`)
  - `--lang=fr-FR` l'écrit en `jj/mm/aaaa` (essai isolé, 4 variantes). `doc:captures` seulement ;
    `pnpm voir` inchangé.
- Trouvé hors lot : le seed de la série de démonstration ne crée plus rien (points `2-089`… absents)
  → L196 au registre (commit sur `main`).
- Rendu vu sur la page Documentation (admin, ordinateur) : texte, tableau des formes, images ; 0
  erreur de console. Revue : aucune (doc + réglage de lancement < 30 lignes sans logique).

## Lot cahier + cours — `cours-et-chapitres.md` (2026-12-15)

- Une seule doc pour le cahier, Mon cours et le programme : un « En clair » pour les trois (les lots
  « cahier » et « cours » du découpage sont donc faits ensemble). Confronté au code : menu
  (« Mes cours », « Cahier de textes », « Programme », « Avancement »), page de la semaine, page de
  séance (« Contenu de la séance », « Travail à faire », « À rendre pour », « Publier immédiatement
  (visible par les élèves) », « Programme travaillé »), composants `Cited*` (« L'ouvrir à la
  classe », « Le donner à la classe »), « Mon travail » de l'élève (5 sections, case « Fait »),
  plan du chapitre (menu « Ajouter » : Objectif, **Corvée**, Fiche, Document, Série, Exercice
  Blocs), `PublicationToggle`, liens de consultation, raccourcis « Ajouter au cahier de texte »
  (fiche, exercice, Blocs, Python, construction, série, carte d'un contrôle).
- Données locales créées pour les captures (Seconde Locale, base locale seulement) : emploi du
  temps mardi, jeudi, vendredi (`day_of_week` : dimanche = 0, essai à 1 = lundi corrigé) ; séance
  publiée du 2026-12-15 (`c6fe8e9d…`, encadrés Cours + Exercices, 2 travaux) ; `eleve01` ajouté à
  la classe et déclaré « 15 ans ou plus » (sinon question d'âge et « Période de grâce » à l'écran).
- Captures (4, regardées, aucun nom réel ; « Prof Local » = compte fictif) : semaine du cahier
  (8 Ko), séance lue par l'élève (38 Ko), une section du plan d'un chapitre (7 Ko), cahier de
  l'élève (37 Ko). Abandonnées : l'éditeur de séance (références en texte brut, UUID à l'écran) et
  le plan entier (zone trop haute, coupée).
- Pièges écrits dans `pratiques/captures-de-la-doc.md` : compte `eleve` hors Seconde Locale ;
  captures sur données hors seed.
- Trouvé : la page Documentation de cette doc plantait (`each_key_duplicate`) sur un chemin en
  double dans `couvre:` → doublon retiré, fragilité de la page au registre (**L197**) ; libellés
  (accents du tableau des objectifs, « Cahier de texte(s) », « Gestion des cours », « Seconde
  Locale- 2nde ») → **V289**.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte et images, 0 erreur de
  console. Revue : aucune (doc seule).

## Lot fiches — `fiches-et-pdf.md` (2026-12-15)

- « En clair » écrit sous l'intro, confronté au code par un agent en lecture seule (Sonnet) :
  7 fausses corrigées (création sans langue ni notions : elles se règlent sur la fiche ; examen
  blanc imprime aussi durée, points et total ; bouton « Nouvelle assignation », fenêtre
  « Distribuer la fiche » ; le moment de la correction se règle après la création, « Manuel » /
  « Immediat » / « Programme » ; trois boutons de l'élève « Non fait » / « OK » / « A revoir » ;
  « Repasser en brouillon » existe ; QR code et pied de page propres à deux styles), imprécisions
  reprises (libellés exacts, choix du PDF de l'élève, « Modifier l'assignation », « Corvées
  individualisées » à la création seulement). Améliorations : registre (V255, V273, L157, L158,
  L190, L191, E64) et ADR 0011, aucune inventée.
- Données locales créées (Seconde Locale, base locale seulement) : distribution `b94eac0e…` de
  « Second degré · Applications » (correction immédiate), séance publiée du 2026-12-08 qui cite la
  fiche, lien de partage `DocCaptureSecondeLocale` (le jeton doit faire 16 à 64 caractères
  alphanumériques, sans tiret).
- Captures (3, regardées, aucun nom réel) : première page du PDF par le lien public du cahier
  (l'aperçu se fabrique seul à l'ouverture ; `format=ordi`, en téléphone l'image était floue ;
  54 Ko), cartes « Informations » et « Options » de la fiche (13 Ko), fiche sur le téléphone de
  l'élève (29 Ko).
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : tableau, texte, images ; 0
  erreur de console. Revue : aucune (doc seule).

## Lot questions — `questions.md` (2026-12-15)

- Ordre de la suite de `systeme/` choisi par la session (« go » de David sans choix) : ce que le
  prof et l'admin utilisent d'abord, voir « Reprendre ici ».
- « En clair » écrit sous l'intro, d'après un relevé des libellés de l'écran (agent Sonnet, lecture
  seule), puis confronté au code par un second agent : 10 points corrigés, dont un faux de fond
  (une réponse juste qui ne respecte pas la forme demandée est « Faux », pas « ½ point » ;
  « ½ point » = écriture admise mais pas la meilleure, ou réponse en partie bonne) ; « jusqu'à »
  dix questions dans Automaths ; Grand Prix corrigé par le serveur (ADR 0052) ; coup de pouce
  seulement en Saisie, Flash-cards et révision ; « Export PDF » de « Ma série » retiré des
  actions (factice) ; E108 donné comme à confirmer. Améliorations : registre (V254, V272, L182,
  M65, V284, V288, E108, L194, L195, D35, T45, V290) et libellés relevés dans le code.
- Trouvé hors lot : « Export PDF » de « Ma série » n'ouvre qu'une alerte « Fonctionnalité à
  venir » → **V290** au registre.
- Captures (3, regardées, aucun nom réel) : une question en Saisie sur le téléphone de l'élève
  (lien de série à un modèle, `graine=7`, 14 Ko), la carte « Énoncé » de l'éditeur (10 Ko ; la
  carte des variations et la page entière sortaient blanches hors de l'écran), la page de
  relecture `/dev/modeles` (46 Ko). Modèle : « Développer (a + b)² et (a − b)² » (`18e2afca…`,
  publié, données de la base locale).
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte et images, 0 erreur de
  console. Revue : aucune (doc seule).

## Lot exercices — `exercices.md` (2026-12-15)

- Nouveau worktree `ubumaths-wt-doc-en-clair-exercices` : l'ancien a des fichiers non suivis
  (copies identiques à `main`) qui bloquent la fusion d'`origin/main`, et rien ne s'y supprime
  sans l'accord de David.
- « En clair » écrit sous l'intro, d'après un relevé des libellés de l'écran (agent Sonnet, lecture
  seule), puis confronté au code par un second agent : aucune fausse, 8 imprécisions reprises
  (liens de partage aussi pour un exercice public ; « Ajouter au cahier de texte » : classe,
  séance, « Pour le », « L'ouvrir à la classe » cochée d'office ; suppression refusée hors
  brouillon, pas « fiche publiée » ; curseur et « Régénérer » de la page publique sous condition ;
  « Donner » liste tous les envois ; « 0/N terminé » de V285 donné comme à confirmer). Vérifiés
  exacts : mode des valeurs tirées réglable nulle part à l'écran (`on_demand` à la création) ;
  solution toujours visible sur la page élève hors fiche.
- Améliorations : registre (V285, L192, L193, D33) et relevé des libellés (vocabulaire,
  accents, « Rookie / Scout / Boss », « Seed », « Token invalide »).
- Trouvé hors lot : **V291** (page élève sur téléphone : « Marquer comme complété » coupé,
  « 1_SPE »), **V292** (liste : colonne des actions coupée, accord, bouton dans un bouton),
  **L198** (supprimer un exercice d'une fiche au brouillon l'en retire sans le dire).
- Donnée locale créée (base locale seulement) : affectation `dc0e0000-…-0e01` de « Convexité de la
  fonction exponentielle » (`47730c10-…`, public, à `teacher@local.test`) à `eleve01`, échéance
  2026-12-18.
- Captures (4, regardées, aucun nom réel) : liste « Banque de Corvées » (46 Ko), barre des
  versions (9 Ko), exercice donné sur le téléphone de l'élève (38 Ko, montre V291), page publique
  sur téléphone (44 Ko).
- Rendu vu sur la page Documentation (admin, ordinateur, Chromium par `pnpm voir --chrome`) :
  texte et images, 0 erreur de console. Revue : aucune (doc seule).

## PR #4125 — une image de la doc s'ouvre en grand (2026-12-15)

- Demande de David en regardant le lot exercices. `parseMarkdown` met chaque image embarquée dans
  un bouton « Agrandir l’image : … » ; `DocArticle.svelte` l'ouvre dans une fenêtre (95 % × 85 %
  de l'écran, texte en légende). Vu à l'écran (Playwright Chromium) : clic, clavier, Échap, 0
  erreur. Revue `code-reviewer` (Sonnet) : rien de bloquant. Mergée.

## Lot atelier — `atelier.md` (2026-12-15)

- Worktree `ubumaths-wt-doc-en-clair-atelier`. « En clair » écrit sous l'intro d'après un relevé
  des libellés (agent Sonnet), puis confronté au code par un second agent : 5 affirmations
  reprises (Annuler n'annule pas tout : réglages, zoom, onglet, console, 100 étapes ; message de
  taille du lien, pas une fenêtre ; « Garder » ajoute à l'atelier personnel, noms changés dits ;
  « Repartir de zéro » confirmé ; `.convertir` marche alors que le bouton est grisé) et les
  imprécisions (atelier de passage pour `?a=`, `?f=` et Python, une seule copie mise de côté,
  confirmations de Charger et du rejeu, seuils téléphone, Calculatrice du menu ≠ `/calc`).
- Trouvé hors lot : **V295** (libellés « Calcul » restés, « Intersection: », « Convertir » grisé).
- Captures (3, regardées, aucun nom, sans compte) : vue Graphe de `/grapheur?f=x^3-3x` (31 Ko),
  atelier reçu par lien avec la console (33 Ko), téléphone (34 Ko). Liens `?a=` forgés (JSON
  brut, préfixe `0`) : aucune donnée de base nécessaire.
- Rendu vu sur la page Documentation (admin, ordinateur, Chromium) : texte et images, 0 erreur.
  Revue : aucune (doc seule).

## Lot srs — `srs.md` (2026-12-15)

- Worktree `ubumaths-wt-doc-en-clair-srs`. « En clair » écrit sous l'intro d'après un relevé des
  libellés (agent Sonnet), puis confronté au code par un second agent : 1 fausse (le suivi d'un
  élève côté prof montre le signal en icône, nom au survol, à côté des réussites corrigées et
  déclarées, pas du verdict d'acquisition) et 13 imprécisions reprises (Bataille contre le Czar
  nourrit aussi la mémoire ; « Réveiller » mène au Programme seulement si une carte est due ;
  récompense : séances de paquet seulement, cap compté sur la journée toutes activités, XP sous
  plafond, gidouilles même sans XP ; une réaction du Palotin par séance ; questions de cours par
  leur chapitre si une série publiée les contient ; groupes « En apprentissage » et « Acquise »
  définis ; motif « sans jamais se tromper » ; copie du prof = mémoire partagée ; page des
  attributions sans lien ; « Rétention : 90% » encore affiché ; QCM décidé le 2026-11-21).
- Trouvé hors lot : **V296** (« Mes Révisions » : paquets de chapitre en « URI too long » à 339
  modèles en local ; prod : 244 au plus), **L200** (paquet du prof attribué jamais vu comme
  attribué : `is_assigned` lu sur la source), **D54** (« Mes Révisions » de l'élève sans aucun
  lien d'entrée, en attente de David). Vu à la lecture, non inscrit : l'assignation insère une
  mémoire « new » par carte, refusée par l'unicité dès qu'un élève connaît un modèle (journalisé,
  sans effet visible).
- Captures (3, regardées, aucun nom) : Programme de `eleve01` sur téléphone (40 Ko), séance
  « À remédier » (25 Ko), « Gestion des decks SRS » du prof (34 Ko, montre L200). Données du seed
  seulement.
- Rendu vu sur la page Documentation (admin, ordinateur, Chromium) : texte et images, 0 erreur.
  Revue : aucune (doc seule).

## Lot analytique-prof — `analytique-prof.md` (2026-12-15)

- Worktree `ubumaths-wt-doc-en-clair-analytique-prof`. « En clair » écrit sous l'intro d'après un
  relevé des libellés (agent Sonnet), raisons des décisions tirées des journaux archivés
  (`regularite`, `taux-par-point`, `suivi-eleve`, `erreurs-frequentes`), puis confronté au code par un
  second agent : 1 inexacte (« aucune date » : vrai du suivi seulement ; la page de classe montre des
  semaines et la date de dernière tentative d'un observable) et 6 imprécisions reprises (pied de
  colonne = À remédier + À renforcer ; sources et contenu de l'onglet Erreurs ; taux compté par la
  source, la liste des séries n'est qu'un exemple ; régularité : flash-cards et révisions comprises ;
  « Dernière saisie » pour toute la classe ; statut « Non rendu, contrôle archivé »).
- Trouvé hors lot : **V298** (mode projection : vrais noms dans la liste du « Détail par Galopin »,
  le survol des cases, les fenêtres « Voir » ; « Galopin 1 » quel que soit l'élève dans la
  Surveillance), **V299** (libellés : « l'Galopin », « Analytics » / « Acquisition », jargon FSRS,
  reviews, flags…).
- Donnée locale créée (base locale seulement) : `eleve04`, `eleve12`, `eleve20` (Seconde, seed, avec
  réponses) ajoutés à la Seconde Locale ; ils restent aussi dans « 2DE 3 », classe locale non
  photographiée.
- Captures (3, regardées, aucun nom réel) : grille points × élèves (24 Ko), régularité (15 Ko), suivi
  de `eleve04` (43 Ko). Zones par `[data-slot=card]:has-text('…')`.
- Rendu vu sur la page Documentation (admin, ordinateur, Chromium) : texte et images, 0 erreur.
  Revue : aucune (doc seule).

## Lot outils-prof — `outils-prof.md` (2026-12-15)

- Worktree `ubumaths-wt-doc-en-clair-outils-prof`. « En clair » écrit sous l'intro d'après un relevé
  des libellés (agent Sonnet), puis confronté au code par un second agent : 3 imprécisions reprises
  (export SVG = page en cours seulement ; sauvegarde du navigateur une minute après la dernière
  modification et à la fermeture, seul le dernier tableau se rouvre, les neuf autres dans
  « Fichiers » ; l'élève voit les tableaux kanban de sa classe s'il tape l'adresse). Une
  « fausse » rejetée : l'agent comptait six couleurs dans `WhiteboardToolbar`, qui n'est pas
  montée ; la barre affichée (`FloatingToolbar`) en a trois.
- Trouvé hors lot : **V302** (libellés du tableau blanc : « Whiteboard », accents manquants,
  « Feutre » / « Marqueur », « Page 1/0 », nom de fichier par `prompt()`). Vu, non inscrit (déjà
  dans la doc technique) : le kanban n'a de garde que la connexion.
- Capture (1, regardée, aucun nom) : le tableau blanc à l'ouverture, fenêtre « Choisir un modèle »
  (25 Ko). Une capture ne clique pas : pas d'image du tableau en usage.
- Rendu vu sur la page Documentation (admin, ordinateur, Chromium) : texte et image, 0 erreur.
  Revue : aucune (doc seule).

## Lot tableaux-de-bord — `tableaux-de-bord-et-navigation.md` (2026-12-15)

- Worktree `ubumaths-wt-doc-en-clair-tableaux-de-bord`. « En clair » écrit sous l'intro d'après
  le code (barre latérale, trois accueils, actions rapides, mode test), raisons tirées de
  `archive/wip/sidebar-reorg-progress.md` et des commits (2026-05-24, 2026-08-26, 2026-09-15,
  2026-10-12), puis confronté au code par un agent (Sonnet) : 9 imprécisions reprises (mode test
  sur ordinateur seulement, jamais chez un prof de test ; cloche sur ordinateur seulement ; fourmi
  quand le signalement est activé ; rappel du Palotin refermable ; récompenses cumulées, seuls
  les avertissements par période ; actions rapides : classe ET période, bonus avec sa raison,
  les cartes VIP s'ouvrent, le score applique la sanction graduée ; roue grisée si classe vide ;
  nom de l'espace masqué sur téléphone). Dates des décisions vérifiées.
- Trouvé hors lot : **V303** (libellés : barre de l'admin en anglais, « Mon Cabinet » chez le
  prof et l'admin, « Ma Bataillon », « Étudiants réels », « Decks SRS », « Actions Rapides »,
  « Auto-refresh » ; liste des classes de l'accueil prof en select natif).
- Captures (2, regardées, aucun nom réel) : accueil élève sur téléphone (32 Ko, seule « Seconde
  Locale » visible) ; bandeau du prof (`zone=header`, 7 Ko). Écartées : accueil prof entier et
  accueil élève sur ordinateur, qui montraient la classe « 1SPE 1 ».

## Lot messagerie — `messagerie-et-moderation.md` (2026-12-15)

- « En clair » écrit sous l'intro, confronté au code : menu (« Messages » et sa pastille,
  « Conjurés », « Modération »), dossiers de la messagerie, onglets de « Gestion » (Signalements,
  Messages marqués, Restrictions actives, Historique), motifs de signalement, restrictions
  (« Muet », « Temporaire », « Ban »), page « Avertissements » (C, M, R, T, note sur 20,
  « Historique »), carte VIP qui retire 1 à 5 avertissements, page « Mes notifications ».
- Trouvé en relisant : toute la page « Modération » est refusée à l'admin (`requireRole` prof),
  pas seulement l'onglet « Messages marqués » : écrit tel quel, et ajouté aux améliorations.
- Améliorations : registre (V283, T43, T44, E104, L187) et limites de la doc ; aucune inventée.
- Captures (2, regardées, noms fictifs seulement) : boîte de réception du prof (49 Ko), page
  « Gestion » avec deux signalements (43 Ko). Abandonnée : la page des avertissements (classe lue
  dans le navigateur, la capture tombe sur une classe au nom non fictif).
- Trouvé hors lot : en-tête de la page Modération sans accents, titre en double, « Status » →
  **V304** au registre.
- Rendu vu sur la page Documentation (admin, Chrome) : texte et images, 0 erreur de console.
  Revue : aucune (doc seule).

## Lot organisation — `organisation-et-documents.md` (2026-12-15)

- Worktree `ubumaths-wt-doc-en-clair-organisation`. « En clair » écrit sous l'intro, confronté au
  code : libellés du pomodoro (« Démarrer », « Pause », « Reprendre », « Passer », « Réinitialiser »,
  « Réglages », « Avant pause longue », « Son de fin », « Notifications du navigateur »), page
  « Documents RAG » réservée au prof (le layout `dashboard/teacher` refuse l'admin), tuteur en
  pause (D21). Raisons : journal archivé du pomodoro (aucune raison écrite au choix « pas de
  base » : décision donnée sans pourquoi inventé), commits du 2026-08-30 (finding M6) et du
  2026-10-14 (modèles).
- Améliorations : registre (V113, V114, V115, L97, suspendus avec le tuteur) et limites de la doc.
- Trouvé hors lot : **V305** (titre « Documents RAG », aucun lien vers la page ; pomodoro sans menu
  pour le prof et l'élève).
- Capture (1, regardée, aucun nom) : le pomodoro à l'ouverture (19 Ko) ; la légende dit que les
  réglages sont sous l'écran.
- Rendu vu sur la page Documentation (admin, Chrome) : texte et image, 0 erreur de console.
  Revue : aucune (doc seule).

## Lot export-competences — `export-competences.md` (2026-12-15)

- Worktree `ubumaths-wt-doc-en-clair-export-competences`. « En clair » écrit sous l'intro,
  confronté au code : libellés de la page (« Options d'export », « Bataillon », « Période
  (étiquette) », « Disposition » Large / Longue, « Format des niveaux », « Colonnes
  optionnelles », « Télécharger CSV », « Aperçu »), menu « Export des compétences », bouton
  « Exporter les compétences » de l'analyse, garde prof seul. Raisons : étude et journal archivés
  (décisions du 2026-06-11), refus de l'admin (2026-10-11). En-tête : `verifie:` en double retiré.
- Améliorations : limites de la doc et « reste à faire » du journal archivé ; aucune inventée.
- Trouvé à la capture : **V306** (aperçu non trié alors que le CSV l'est ; « insuffisante » et
  « pas évalué » ont le même cercle vide), écrit aussi dans les améliorations.
- Données locales ajoutées (fictives, listées dans `pratiques/captures-de-la-doc.md`) : niveaux de
  compétences des cinq élèves de la Seconde Locale (aucun avant).
- Capture (1, regardée, noms fictifs seulement) : la page d'export de la Seconde Locale (50 Ko).
- Rendu vu sur la page Documentation (admin, Chromium) : texte et image, 0 erreur de console.
  Revue : aucune (doc seule).

## Lot jeux-et-economie — `jeux-et-economie.md` (2026-12-15)

- Ordre des parties de l'élève choisi par la session (« go » de David sans choix) : voir
  « Reprendre ici ».
- Worktree `ubumaths-wt-doc-en-clair-jeux`. « En clair » écrit sous l'intro d'après un relevé des
  libellés (agent Sonnet), puis confronté au code par un second agent : 3 fausses reprises
  (consentement : l'élève est en lecture seule, pas seulement privé d'achat et de vente ;
  classements aussi depuis 2048 et Mathémo ; pas de « coup d'avance » à 2048, vrais pouvoirs
  nommés) et 6 imprécisions (énigme réussie : 1 gidouille par jour, la valeur difficulté × 3/2/1
  ne compte que pour le bonus de la semaine, 9 au plus ; bonus « sans avertissement » refusé aussi
  après un retrait pour avertissement ; onglet « Demandes d'activation VIP » ; « Réessayer » aussi
  en attente du prof ; nom, description et moyenne des meilleures parties du tournoi ; le parent
  a accès aux jeux publics). Tirage « Carte VIP (3 gidouilles) » vérifié : pris sur le solde de
  l'élève.
- Trouvé en vérifiant l'agent : **L203** (validation à la main d'une énigme : toute la valeur,
  sans plafond du jour ni ligne au journal ; vu dans la base locale, `validate_riddle_attempt`),
  au registre et dans les améliorations.
- Améliorations : registre (V117, E21, E109, L172, L203) et relevé des libellés (Marketplace /
  Marche / Rewards / sans accents, catalogue sans présentation, classements et tournois hors du
  menu). Aucune inventée. Libellés déjà couverts par V303 pour l'admin ; ceux du Marché et des
  tournois non inscrits à part (cités dans la doc).
- Captures (3, regardées, aucun nom) : catalogue des jeux sans compte (`format=ordi` : sur
  téléphone les cartes vides ne disaient rien ; 23 Ko), boutique du Marché de `eleve01` sur
  téléphone (41 Ko), « Mon Inventaire » (31 Ko). Écartée : la page « Récompenses » du prof, qui
  ouvre sur la première classe (« 1SPE 1 » en local). Données du seed seulement.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte et images, 0 erreur de
  console. Revue : aucune (doc seule).

## Lot conduite — `conduite.md` (2026-12-15)

- Worktree `ubumaths-wt-doc-en-clair-conduite`. « En clair » écrit sous l'intro, confronté au code
  et aux décisions : ADR 0048 (trois étages, critère de David), complément du 2026-12-05 de l'ADR
  0049 (la calculatrice passe par la conduite, les trois réponses divergentes d'avant), précision
  du 2026-12-06 (questions des applications au registre direct), « Remplacer f ? » / « Remplacer
  f » / « Annuler » (`CalculsApp.svelte`), « seulement dans l'Atelier », 30 noms (`MAX_NAMES`).
  Le paragraphe technique d'ouverture est passé sous un titre « Le principe », pour rester dans
  les détails repliés.
- Améliorations : registre (V268, V253, M75), limite connue de l'aperçu sur l'Atelier, modules
  d'aide restés dans `atelier/` (journal archivé de `conduite-commune`). Aucune inventée.
- Capture : aucune. La conduite n'a pas d'écran, et une capture ne tape pas de ligne ; la doc
  renvoie à l'Atelier et à la calculatrice.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte et bloc replié, 0 erreur
  de console. Revue : aucune (doc seule).

## Lot descente — `descente.md` (2026-12-15)

- Worktree `ubumaths-wt-doc-en-clair-descente`. « En clair » écrit sous l'intro (passée sous un
  titre « En bref »), confronté au code (`CombatArena.svelte` : « Double dégâts sur cette Bête »,
  « Pas encore de question de … à ton niveau », « Tu as dévié : le coup est raté », « La Bête
  riposte », « Victoire ! », « La Bête l'emporte cette fois ») et au journal `navadra` (§ « Tranché »,
  phase 0 de la v1). Écarté au contrôle : « au lieu Descente » dans le suivi du prof (aucun
  libellé à l'écran, seulement la valeur en base) ; une raison inventée à « perdre ne coûte rien ».
- Améliorations : étapes 4 à 8 du découpage validé, bestiaire et noms des coups provisoires
  (relecture de David en attente au chantier `navadra`), triche (ADR 0001), après la v1. Aucune
  inventée.
- Trouvé à la capture : **V308** (« Tour 1· coup 1 sur 3 », espace manquante), au registre et dans
  les améliorations.
- Données locales ajoutées (fictives, listées dans `pratiques/captures-de-la-doc.md`) : la Bête
  `be570000-…-0001` d'`eleve01` (aucune Bête en local avant).
- Capture (1, regardée, aucun nom) : le combat sur téléphone (31 Ko).
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte et image, 0 erreur de
  console. Revue : aucune (doc seule).

## Lot grand-prix — `grand-prix.md` (2026-12-15)

- Worktree `ubumaths-wt-doc-en-clair-grand-prix`. « En clair » écrit sous l'intro d'après les
  libellés relevés dans les écrans (fenêtre de lancement, tableau, pages de l'élève) et les ADR
  0051, 0052, 0056 ; confronté au code par un agent Sonnet : aucune fausse, 3 imprécisions
  corrigées (au moins 120 questions tirées d'avance, puis reprise au début, pas un tour de plus ;
  auteur du rapport de signalement tranché le 2026-12-12 ; question sautée au premier signalement
  seulement). Ajouts : reprise après rechargement, retardataire refusé, traces gardées après un
  abandon, revue des questions effacée avec la course, place = celle de l'écurie.
- L'ADR 0052 dit « le prof voit qui est qui » (droits de la base), aucune page ne le montre :
  **voulu** (David, 2026-12-15) → passé dans « Les décisions et pourquoi », pas au registre.
- Améliorations : charge sur la base (journal `grand-prix-requetes`), salle d'attente oubliée,
  rapport sans la réponse de l'élève, V309. Aucune inventée.
- Trouvé à la capture : **V309** (« Tu cours pour l'écurie a · sandomir », `toLowerCase`), au
  registre et dans les améliorations.
- Données locales ajoutées (fictives, listées dans `pratiques/captures-de-la-doc.md`) : la course
  `9a000000-…-0001` en salle d'attente dans la Seconde Locale.
- Captures (3, regardées, aucun nom) : tableau en attente (26 Ko), « Rejoindre la course » sur
  téléphone (28 Ko), attente du départ d'`eleve01` (34 Ko). La fenêtre de lancement, la piste et
  le podium ne se photographient pas (clics, course partie).
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte et images, 0 erreur de
  console. Revue : aucune (doc seule).

## Lot bataille-czar — `bataille-czar.md` (2026-12-15)

- Worktree `ubumaths-wt-doc-en-clair-bataille-czar`. « En clair » écrit d'après les libellés des
  écrans (fenêtre de lancement, tableau, pages de l'élève), l'ADR 0056 et le journal archivé
  `boss` ; l'ancienne intro technique est passée sous « En bref ». Confronté au code par un agent
  Sonnet : 4 imprécisions corrigées (rechargement pendant l'attente : décompte repris, sans la
  correction ; une réponse fait avancer les révisions espacées, le paquet du programme seulement
  pour une question rattachée ; effacement vers 3-4 h, la nuit d'après pour une bataille finie
  moins de 2 h avant ; une bataille oubliée en attente empêche un Grand Prix, le prof y est ramené
  en relançant) et 3 précisions (refus de la carte côté panier seulement, série sans question
  refusée au lancement ; « N justes sur M », non classées sous 2 réponses ; resignalement).
- « Le prof voit qui a rejoint » (ADR 0056) : tranché autrement par David le 2026-12-13 (Q1 de la
  PR 3, boucliers sans nom) → dans « Les décisions et pourquoi ».
- Améliorations : adversaire unique « pour commencer », nom et adresse provisoires, bataille
  oubliée en attente, élève retiré de la classe qui joue jusqu'au bout (accepté à la revue de
  sécurité). Registre : aucun écart du Czar. Aucune inventée.
- Données locales ajoutées (fictives, listées dans `pratiques/captures-de-la-doc.md`) : la bataille
  finie `c2a20000-…-0001` (défaite, 3 PV sur 20) dans la Seconde Locale, quatre élèves du seed.
- Captures (3, regardées, aucun nom) : « Rejoindre la bataille » sur téléphone (25 Ko), tableau de
  fin, défaite (18 Ko), bilan d'`eleve01` (31 Ko). L'attente et la bataille en cours ne se
  photographient pas (salle d'attente du Grand Prix dans la classe ; sablier qui tourne).
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte et images, 0 erreur de
  console. Revue : aucune (doc seule).

## Lot buddy-palotins — `buddy-palotins.md` (2026-12-15)

- Worktree `ubumaths-wt-doc-en-clair-buddy-palotins`. « En clair » écrit sous l'intro d'après un
  relevé des libellés (agent Sonnet : widget, fiche, écusson, bandeau, quiz, changement, carte de
  fin de série, page du prof) et la doc technique (revérifiée le 2026-12-08, aucun changement de
  code depuis). Une erreur du relevé écartée (« jours sur 7 » : c'est bien « sur 3 »). Deux raisons
  que j'avais déduites retirées (Constance en semaines, phrases sans IA), aucune trace écrite.
- Confronté au code par un second agent Sonnet : 2 fausses (textes du quiz sans accents à l'écran ;
  V269 trop absolu : la révision ne montre aucune carte seulement si la panse était déjà pleine,
  vérifié dans `review-session-reward.ts`) et 10 imprécisions corrigées (paliers 50/100/300 hors
  plafond, aux 4ᵉ/8ᵉ/16ᵉ semaines seulement ; condition du forfait de révision ; jour en UTC ;
  plafond des 10 min pour les passages spontanés seulement ; « fête » après une activité, pas
  « parle » ; « Niv. moy. » ; manque de gidouilles bien dit d'avance ; règle de la question
  longtemps ratée ; classes actives seulement ; carte de fin aussi en Course, Contrôle blanc,
  Saisie ; record qui reste affiché).
- Trouvés : **V310** (« Niv. moy. » sur la page du prof, preuve rouge rejouée) et **V311**
  (changement de Palotin : un seul toast pour toute erreur du serveur), au registre et dans les
  améliorations. Améliorations aussi : V269, M78, M63, page de choix à refaire, rappels prévus,
  chrono en séance. Aucune inventée.
- Capture (1, regardée, aucun nom) : le bandeau « Ton Palotin, c'est Cotice » de `eleve01` sur
  téléphone, avec le visage de Cotice (10 Ko). Écartées : le Palotin flottant (masqué sur toute
  capture), sa fiche (un clic), la carte de fin (une série), le SVG seul (pas de `<head>` :
  `addStyleTag` échoue), la page du prof (toutes classes repliées, noms non fictifs dans la liste).
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte, image et bloc replié,
  0 erreur de console. Revue : aucune (doc seule).

## Lot mathoux — `mathoux.md` (2026-12-16)

- Worktree `ubumaths-wt-doc-en-clair-mathoux`. « En clair » écrit sous l'intro d'après la doc
  technique (revérifiée le 2026-12-08, aucun changement de code depuis), les libellés de la page et
  les décisions de `mathoux-conception.md` (§ 4, 7, 9 : collection par le travail, pas de loot box,
  Palotin seule voix, jamais rapetisser, tout le parcours).
- Confronté au code par un agent Sonnet : « Entraînement » est devenu « Contrôle blanc » (forme
  renommée le 2026-11-11 ; corrigé dans l'« En clair » et à la première mention technique, les
  autres mentions techniques gardent l'ancien nom) ; stade calculé classe par classe, le meilleur
  gardé ; moitié arrondie au-dessus ; « Faire grandir » complète avec les points acquis ; il
  disparaît quand « Réveiller » mène déjà au Contrôle blanc ; « Zzz » immobiles en animations
  réduites. Le reste vérifié exact.
- Améliorations : niveaux sans questions rattachées, nom propre perdu au renommage, nouvelle qui
  passe inaperçue, compteurs du prof en retard, Mathou endormi sans question, combats et Mathoux
  rares jamais construits. Registre : seul C65 (commentaires périmés, sans effet à l'écran), non
  repris. Aucune inventée.
- Captures (2, regardées, aucun nom) : la carte de Scalairon d'`eleve01` sur téléphone (chaton,
  cœur et nœud papillon, 8 Ko) ; la Chatterie d'`eleve01` vue par le prof, section « Fonctions »
  (26 Ko). Écartées : fenêtre « Décorer » et carte de fin de série (un clic, une série), onglet
  Mathoux du prof (liste de toutes les classes).
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte et images, 0 erreur de
  console. Revue : aucune (doc seule).

## Lot univers-chiphre — `univers-chiphre.md` (2026-12-16)

- Worktree `ubumaths-wt-doc-en-clair-univers`. « En clair » écrit sous l'intro d'après la doc
  technique (revérifiée le 2026-12-08, aucun changement de code de la zone depuis le 2026-11-21),
  les libellés des pages et les décisions de `chiffrement-progress.md` (2026-10-06, 07),
  `shtam-progress.md` (2026-10-05) et `almanach-progress.md`. Comptes du Shtam refaits au
  2026-12-16 : 24 parus, 30 programmés (jusqu'au 2027-03-29) ; date du jour calculée (12 Glaglavose,
  An 131 E.R.).
- Confronté au code par un agent Sonnet : outils de Décrypter complétés (affine, Hill ; aucun pour
  Atbash, scytale, Polybe) ; un article sans vrai du faux fait échouer la lecture des articles (pas
  « ne s'affiche pas ») ; plan du site en panne : glossaire aussi retiré ; date de l'Almanach dans
  l'en-tête de l'espace connecté. Le reste vérifié exact.
- Améliorations : récits des dépêches non relus (C13 en attente de David), progression des dépêches
  liée au navigateur, ancres « suite page N » qui glissent, décors de fête remis à plus tard, pans
  du Compendium en suspens. Aucune inventée.
- Captures (4, pages publiques, regardées) : la Dépêche n° 1 (ordinateur, 26 Ko), le haut de
  l'Almanach (téléphone, 31 Ko), la une du Shtam (ordinateur, 77 Ko), César ouvert sur Décrypter
  par `?decrypter=` (ordinateur, 67 Ko ; une capture ne clique pas, le lien ouvre l'onglet).
  Sur téléphone, l'article de la dépêche et l'onglet Décrypter sont plus hauts que l'écran (image
  coupée ou blanche) : passés en ordinateur.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte et images, 0 erreur de
  console. Revue : aucune (doc seule).

## Lot calculatrice — `calculatrice.md` (2026-12-16)

- Worktree `ubumaths-wt-doc-en-clair-calculatrice`. « En clair » écrit sous l'intro d'après la doc
  technique (revérifiée le 2026-12-08, aucun changement de code de la zone depuis) et les
  décisions 1 à 32 du journal archivé `calculatrice-progress.md` (dont Q10 : lettres et fonctions
  au collège, 2026-12-02).
- Confronté au code par un agent Sonnet : 2 fausses, corrigées aussi dans la partie technique (la
  case « Calculatrice » de l'éditeur est sous le menu « Intention », pas sous « Question de
  cours » ; Collège et Lycée toujours proposés, Lycée seulement coché d'office si tous les niveaux
  sont au lycée) et 8 imprécisions (simulation de 1 à 100 000, 3 touches en Statistiques, coupure
  à 1024 px et non ordinateur / téléphone, « 3 km = 3000 m », « Sur la courbe de f »,
  « (interpolation) » / « (extrapolation) », unité des angles non gardée, copie de la fraction
  d'une loi seulement courte). Le reste (~40 affirmations) vérifié exact.
- Améliorations : loi tapée dans Calculs non gardée au rechargement, aperçu du prof qui perd la
  calculatrice (non revérifié), ce qui est laissé pour un cas réel (classes de valeurs, circulaire,
  histogramme, z = ln y, escalier, ordre 2, Résoudre au collège), « Ouvrir dans l'Atelier », même
  pavé dans les réponses. Registre : seuls C62 et L206, sans effet à l'écran, non repris. Aucune
  inventée.
- Capture (1, regardée) : « Quelle calculatrice ? » de la page publique sur téléphone, recadrée
  (8 Ko). Écartées : la calculatrice ouverte (un clic sur Collège ou Lycée) ; dans une question
  (base locale sans modèle de question, et un clic).
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte et image, 0 erreur de
  console. Revue : aucune (doc seule).

## Lot grapheur — `grapheur.md` (2026-12-16)

- Worktree `ubumaths-wt-doc-en-clair-grapheur`. « En clair » écrit sous l'intro d'après la doc
  technique (revérifiée le 2026-12-08, aucun changement de code de la zone depuis) et ses
  décisions (couleurs, asymptotes unilatérales, plafonds V178, décision 26 de la calculatrice,
  ADR 0049). Le grapheur y est décrit comme la vue Graphe de l'Atelier, sans redire l'« En clair »
  de l'Atelier.
- Vu à l'écran avant d'écrire (`pnpm voir /grapheur?f=…`) : **V195 clos** (minimum de |x − 2|
  marqué, plus de fausse asymptote, ni sur |x − 2| ni sur « x^2-1 pour x < 2, 5-x sinon » ;
  corrigé par #3643 et #3653, ligne restée ouverte ; retiré de `ecarts-lots.md` et des
  améliorations de l'« En clair » de l'Atelier) ; **V313 inscrit** (fonction par morceaux : ni
  zéro ni extremum marqué).
- Confronté au code par un agent Sonnet : 4 fausses (f′ créée par « Dériver » en tirets, f″ en
  pointillés, pas une case ; cercle osculateur et longueur dans le panneau de réglages ouvert par
  tangente ou aire, pas dans le menu ; pas de bouton plein écran mais « Agrandir le graphe » ; les
  abscisses se règlent dans ce panneau) et des imprécisions (8 fonctions au plus par lien, libellés
  de l'export, message d'« Ajuster »). Le reste (22) vérifié exact.
- Améliorations : V313, équations d'asymptotes invisibles au doigt au-delà de 3, V267, D6,
  escalier non cadré, ordre 2 et sommes. Aucune inventée.
- Capture (1, regardée) : (x+1)/(x−1) et x²/4 − 2 sur ordinateur, zone `.graph-frame`, asymptotes
  `x = 1` et `y = 1` avec leurs étiquettes, zéros et intersections marqués (21 Ko).
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte et image, 0 erreur de
  console. Revue : aucune (doc seule).

## Lot dictionnaire — `dictionnaire.md` (2026-12-16)

- Worktree `ubumaths-wt-doc-en-clair-dictionnaire`. « En clair » écrit sous l'intro d'après la doc
  technique (revérifiée le 2026-12-08, aucun changement de code de la zone depuis) : dictionnaire
  par niveaux, glossaire, mots cliquables (masqués par défaut, mots récents, où jamais), éditeur du
  prof, décisions (ADR 0022, D43, adresse fixe, R1 à R6 du 2026-11-17, verbes de consigne, aucune
  trace).
- Vu à l'écran avant d'écrire : `/glossaire` (ordinateur), `/glossaire/carre-geometrie` et
  `/glossaire/mediane-statistique` (téléphone), onglet « Dictionnaire » du prof, `/dev/mots-cliquables`
  dans Chrome par `pnpm lien` (fiche de « carré » ouverte au niveau 6e). **V314 inscrit** : thèmes
  du glossaire sous leur nom technique (« operations », « racines-carrees »), « Niveau : » coupé.
  Piège : `pnpm voir` a photographié la page de test avant le rendu de `$5$` et `$25$` (vides à
  l'image, présents dans Chrome) ; Chrome n'atteint pas `localhost` du Mac mini, passer par
  `pnpm lien`.
- Confronté au code par un agent Sonnet : 1 fausse (« résous » n'est pas un verbe de consigne
  jamais souligné : c'est une notion ; remplacé par « trace », « justifie ») et 1 imprécise
  (question de cours : rien **d'office**, `{.def}` reste souligné). Le reste (~22) vérifié exact ;
  « 675 entrées » lu à l'écran.
- Améliorations : V314, E88, mot masqué non cliquable au doigt. Aucune inventée.
- Capture (1, regardée) : page « carré (géométrie) » du glossaire sur téléphone, ses définitions
  CP et CE2 (27 Ko).

## Lot simulateur-moyennes — `simulateur-moyennes.md` (2026-12-16)

- Worktree `ubumaths-wt-doc-en-clair-simulateur`. « En clair » écrit sous l'intro d'après la doc
  technique (vérifiée le 2026-12-11, aucun changement de code de la zone depuis) et le journal
  archivé `simulateur-moyennes-progress.md` (phase 0 et ses 4 choix, 2026-12-11).
- Vu à l'écran avant d'écrire (`pnpm voir /moyennes`, téléphone) : exemple 4/10 et 30/40, 11,5 et
  13,6, 0 erreur. Partie technique corrigée : le bloc de `/eleves` s'appelle « Sans compte, tout de
  suite », et rien d'autre dans l'appli ne mène à la page (ni barre de gauche ni tableau de bord).
- Confronté au code par un agent Sonnet : 1 fausse (les scénarios sont sous « Mes notes », pas sous
  les trois cartes) et 4 imprécisions (mention des coefficients dès un coefficient autre que 1,
  écart « inchangée » en gris, exemple seulement à la première ouverture, liste des lignes
  fausses). Le reste (~30) vérifié exact.
- Améliorations : aucune limite connue, registre muet sur la page ; dit tel quel, rien d'inventé.
- Capture (1, regardée) : les trois cartes sur ordinateur, zone `section[aria-labelledby='trois-facons']`
  (22 Ko). Écartée : la même sur téléphone (section plus haute que l'écran, coupée et sous
  l'en-tête).
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte et image, 0 erreur de
  console. Revue : aucune (doc seule).

## Lot blockly — `blockly.md` (2026-12-16)

- Worktree `ubumaths-wt-doc-en-clair-blockly`. « En clair » écrit sous l'intro d'après la doc
  technique (vérifiée le 2026-12-13, aucun changement de code de la zone depuis), l'ADR 0039 et les
  journaux archivés `blockly-playground` et `blockly-suites` : quatre pages (Blocs, La Tortue,
  Programmes de calcul, Exercices Blocs), l'exercice côté prof (départ figé, cas, exigences,
  donner, résultats), la tortue et le calcul dans une question.
- Vu à l'écran avant d'écrire : `/blocs`, `/tortue`, `/programmes-de-calcul` (ordinateur),
  `/blocs/exercices` (prof, téléphone). Base locale sans exercice Blocs : créé l'exercice public
  fictif `b10c0000-0000-4000-8000-000000000001` « Somme de 1 à n » (prof `teacher@local.test`,
  départ figé, 2 cas dont 1 caché, exigence boucle ; solution vérifiée par `problemesDeLaSolution`,
  départ seul refusé faute de boucle), déclaré dans `pratiques/captures-de-la-doc.md`.
- Confronté au code par un agent Sonnet : 4 fausses ou imprécises (cas caché « Pas encore », pas
  « raté » ; « Mon travail » n'est qu'une carte, essais et « Mes essais » sur la page de
  l'exercice, et seulement pour un exercice donné à son nom ; « Créer l'exercice » à la création ;
  dessin et pointillés pour la tortue seule, cadre et tableau pour le calcul), corrigées. Le reste
  (~55) vérifié exact.
- Améliorations : cas cachés devinables (limite assumée), blocs imposés et limite de blocs du
  calcul (futurs chantiers, 2026-11-16), E64. M77 et C45, sans effet à l'écran, non repris. Aucune
  inventée.
- Capture (1, regardée) : la page élève de l'exercice fictif sur ordinateur, écran d'ouverture
  (44 Ko). Écartées : les bacs à sable, vides à l'ouverture (une capture ne clique pas).
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte et image, 0 erreur de
  console. Revue : aucune (doc seule).

## Lot tuteur-ia — `tuteur-ia.md` (2026-12-17)

- Worktree `ubumaths-wt-doc-en-clair-tuteur-ia`. « En clair » écrit sous l'intro d'après la doc
  technique (revérifiée le 2026-12-08, aucun changement de code de la zone depuis), le registre
  (D21 : tuteur en pause depuis le 2026-11-03, sans interrupteur dans le code ; défauts suspendus
  avec lui) et les décisions T16, T18, H11.
- Vu à l'écran avant d'écrire : `/pere-ubu` et `/tuteur` (élève, téléphone), statistiques du
  tuteur (prof, ordinateur ; non vides en local grâce à une conversation du seed rattachée à une
  classe, toujours vides en prod, V31). La fenêtre d'exercice d'une feuille (tuteur à droite) ne
  s'ouvre que d'un clic : pas de capture.
- Confronté au code par un agent Sonnet : 4 imprécisions corrigées (message de quota propre à
  chaque limite ; bouton rond « ? » du téléphone, infobulle sans accent ; « Père Ubu » connue de
  Google par le plan du site ; Markdown accepté). Sa « fausse » écartée après lecture : le repli
  sans embeddings cherche directement sur `search_vector` (`search.ts:202`), il marche ; seule la
  RPC est en panne (L32, L154). Le reste (~40) vérifié exact.
- Améliorations : V31, L100, L94, L95, L33, L96, V113, L102, V114, T24, V112, coût non mesuré.
  Aucune inventée.
- Capture (1, regardée) : `/tuteur` élève sur ordinateur (31 Ko). Écartée : la même sur
  téléphone (compteurs coupés en bas).
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte et image, 0 erreur de
  console. Revue : aucune (doc seule).

## Lot guides-calculatrices — `guides-calculatrices.md` (2026-12-17)

- Worktree `ubumaths-wt-doc-en-clair-guides-calculatrices`. « En clair » écrit sous l'intro d'après
  la doc technique (revérifiée le 2026-12-08, aucun changement de code de la zone depuis) et le
  journal `guides-calculatrices-progress.md` (décisions du 2026-10-12). Registre muet sur les guides.
- Vu à l'écran avant d'écrire : `/calculatrices` et `/calculatrices/numworks/seconde` (téléphone).
  En local, les cartes non relues s'affichent (« Non relu sur la machine ») ; en prod tout est
  « Bientôt », NumWorks comprise (aucune séquence `verifiedOnDevice`), dit en clair. Aucun lien vers
  les guides depuis l'appli (dit dans « Comment s'en servir », pas en amélioration).
- Confronté au code par un agent Sonnet : 1 imprécision (« version 24 » : le bandeau « À partir de
  la version N » existe mais aucune carte NumWorks ne s'en sert) et 1 nuance (cachés à Google =
  hors plan du site + `noindex` quand rien à montrer), corrigées. Le reste (~30) vérifié exact.
- Améliorations : relecture sur machine, six autres modèles, guide du CM, captures du simulateur
  (licence à trancher). Aucune inventée.
- Capture (1, regardée) : la carte « Sur la courbe : image, zéro, intersection… » du guide NumWorks
  de Seconde, téléphone (48 Ko), étiquette « Non relu » dite dans la légende.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte et image, 0 erreur de
  console. Revue : aucune (doc seule).

## Lot qr-codes — `qr-codes.md` (2026-12-18)

- Worktree `ubumaths-wt-doc-en-clair-qr-codes`. « En clair » écrit sous l'intro d'après la doc
  technique (revérifiée le 2026-12-08, aucun changement de code de la zone depuis) et les phases 0
  `qr-codes`, `qr-codes-style` et `liens-courts` (décisions du 2026-10-19 et du 2026-11-19).
  Registre muet sur les QR (seul E92, clos).
- Vu à l'écran avant d'écrire : page « Classes » (prof, ordinateur), fenêtre du QR du glossaire
  (Chrome par `pnpm lien`, thème sombre : fond du QR bien blanc), fiche « Aide à l'écriture » ›
  « QR code » (prof). Aucun bloc ```qr ni lien court en base locale.
- Capture (1, regardée) : l'exemple « Avec légende » de l'Aide à l'écriture (11 Ko), sans donnée
  locale. Écartées : la fenêtre du bouton (une capture ne clique pas), le QR d'en-tête des fiches
  (56 px, déjà dans `fiches-et-pdf`), la carte de la classe (déjà dans `comptes-classes-ecoles`).
- Confronté au code par un agent Sonnet : 3 imprécisions corrigées (bouton QR de la classe à côté
  du code, pas dessous ; bouton de l'éditeur à icône seule, « Insérer un QR code » est
  l'infobulle ; « toujours `www.chiph.re` » vaut pour le bouton, un QR placé par l'auteur peut
  mener dehors). Le reste (~25) vérifié exact ; chat élève confirmé par `qr-restreint.test.ts`.
- Améliorations : QR vers un atelier enregistré et public, bouton QR d'une fiche, liens courts
  au-delà des séries, mesures du 2026-10-19 à refaire. Aucune inventée.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte et image, 0 erreur de
  console. Revue : aucune (doc seule).

## Lot statistiques — `statistiques.md` (2026-12-18)

- Worktree `ubumaths-wt-doc-en-clair-statistiques`. « En clair » écrit sous l'intro d'après la doc
  technique (revérifiée le 2026-12-08/09) : module de calcul sans écran à lui, présenté par ses
  usages (Atelier, calculatrice, blocs des documents). Décisions tirées du § Décisions et des
  conventions (quartiles du programme, σ par n, exact d'abord, D2, D8, références mpmath/R).
- Vu à l'écran avant d'écrire : « Aide à l'écriture » › « Graphiques statistiques » (prof,
  ordinateur) ; un atelier partagé avec une liste s'ouvre sur le graphe vide (une capture ne clique
  pas : pas de `.stats` photographiable).
- Captures (2, regardées) : exemple « Loi de probabilité » (dé, `E(X) = 7/2 = 3,5`, 12 Ko) et
  « Nuage de points avec ajustement affine » (25 Ko). Écartée : l'exemple « Loi binomiale », plus
  haut que l'écran (image coupée).
- Confronté au code par un agent Sonnet : 4 imprécisions corrigées (Student et khi-deux ne se
  tirent pas non plus, loi d'une somme limitée aux lois finies et à quatre familles ; `.stats`
  plafonné à 1 000 valeurs ; deux messages cités inexactement). Le reste (~40) vérifié exact.
- Améliorations : liste « plus tard » de lois-post-bac (D6, D8), tirages et sommes manquants,
  approximation d'une loi par tableau, V288, D6 (grapheur), points non vérifiés et M76. Aucune
  inventée.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte et images, 0 erreur de
  console. Revue : aucune (doc seule).

## Lot carte-des-fonctionnalites — `carte-des-fonctionnalites.md` (2026-12-18)

- Worktree `ubumaths-wt-doc-en-clair-carte`. « En clair » écrit sous l'intro : inventaire vu de
  celui qui arrive (sans compte, compte élève), entrée du visiteur (roue des publics, trois vues,
  Tour du Royaume, menu, « ? »), décisions (preuves, ce qu'on ne promet pas, argent, ton, parents,
  mouvement arrêté à une minute, plan du site gardé par un test).
- Vu à l'écran avant d'écrire (visiteur) : accueil et vue Parents sur téléphone, Tour du Royaume
  et Sandomir sur ordinateur ; 0 erreur de console.
- Partie technique remise d'accord avec le menu du 2026-12-09 : Glossaire dans le menu ; Upsilon,
  Tortue, Programmes de calcul, simulateur de moyennes hors du menu ; ligne Constructions ajoutée.
- Captures (3, regardées) : accueil sur téléphone (37 Ko), Tour du Royaume sur ordinateur (57 Ko),
  vue Parents sur téléphone (48 Ko). Textes d'image réduits à ce que l'image montre (ni carte, ni
  blocs sous le pli).
- Confronté au code par un agent Sonnet : 3 corrections (Python s'ouvre sans compte ; le « ? »
  n'existe que sur l'accueil, contenu du panneau ; menu différent selon le rôle) et 1 précision
  (Almanach par le Tour seul, simulateur par la vue Élève seule). ~38 affirmations exactes.
- Améliorations : pages hors menu, contrastes non remesurés, pas de carnet hors classe. Registre
  muet sur la zone. Aucune inventée.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte et images, 0 erreur de
  console. Revue : aucune (doc seule).

## Lot page-erreur — `page-erreur.md` (2026-12-18)

- Worktree `ubumaths-wt-doc-en-clair-page-erreur`. **PR, pas commit direct** : `pnpm doc:captures`
  refusait toute page en erreur (≥ 400) ; option `statut=` ajoutée (code attendu exactement, 400 à
  599), tests d'abord (rouges, puis 18 verts), `captures-de-la-doc.md` mise à jour.
- Vu à l'écran avant d'écrire : 404 sur téléphone et sur ordinateur (`/glosaire`, `/legal`), 500 de
  la démo, page « Page d'erreur : tous les cas » (admin).
- Captures (3, regardées) : 404 de `/legal` avec trois pages proposées (ordinateur, 79 Ko), 404 sur
  téléphone (116 Ko, bouton coupé en bas : le texte d'image le dit), 500 de la démo (75 Ko). La
  spirale de chiffres se compresse mal : images plus lourdes que d'habitude.
- Confronté au code par un agent Sonnet : tout exact ; ajouts tirés de son rapport (accès secret de
  l'opérateur pendant la maintenance, personne d'autre ne passe, admin compris ;
  `pnpm maintenance:status` ; heure de retour réglée à part). Journalisation : côté navigateur
  seulement.
- Améliorations : codes hors spirale non colorés, heure de retour absente de la 503 de
  l'application, lien cliqué pendant une coupure, échanges faits à la main hors « Connexion
  perdue », poids non remesuré. Registre muet sur la zone. Aucune inventée.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte, 3 images, « Détails
  techniques » replié, 0 erreur de console. Revue : `code-reviewer` (Sonnet) sur `statut=`.

## Lot contexte-de-calcul — `contexte-de-calcul.md` (2026-12-18)

- Worktree `ubumaths-wt-doc-en-clair-contexte-de-calcul`. « En clair » écrit sous l'intro d'après
  la doc technique et les ADR 0048 et 0049 : le registre ne retient rien, la mémoire de l'outil
  fabrique le contexte, contexte vide, refus de `:=` et `<-`, retrait du sac.
- Capture : aucune (pas d'écran) ; la doc renvoie à l'Atelier, la calculatrice et la conduite.
- Confronté au code par un agent Sonnet : 4 précisions reprises (`pnpm math` passe par la conduite ;
  `.vars` et `.fns` retirées du registre mais alias de `.valeurs` / `.fonctions` dans `pnpm math` ;
  phrases de `pnpm math` pour `.def` et `.clear`). Le reste exact.
- **Écarts périmés** (sonde de l'agent dans une session `pnpm math`) : V165 (`f(3)` répond 6 après
  `a = 2`, `a := 2` refusé d'une phrase) et V203 (loi sur un nom déjà pris refusée). Clos le 2026-12-18 sur l'accord de David (registre et `ecarts-lots.md`), « En clair » remis d'accord.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte, « Détails techniques »
  replié, 0 erreur de console. Revue : aucune (doc seule).

## Lot auth — `auth.md` (2026-12-18)

- Worktree `ubumaths-wt-doc-en-clair-auth`. « En clair » écrit d'après la doc technique : trois
  sortes de comptes, connexion, quatre naissances d'un compte élève (tableau), identifiant d'enfant,
  accord des parents (renvoi à `conformite/`), élévation, gestes de l'élève, du parent et du prof,
  décisions datées, améliorations tirées du registre (V319, V320, L212, L152), du report du
  2026-10-22 et de la CSP.
- Captures (3) : `/auth/login` sur téléphone, zone `form:has(input[type=password])` (le cadre entier
  montrerait les boutons des comptes fictifs du serveur de dev) ; `/auth/register/parent` ;
  `/dashboard/elevate` en prof, zone `[data-slot=card]`. Aucune donnée locale ajoutée.
- Confronté au code par un agent Sonnet : 5 précisions reprises (lecture seule seulement de la
  primaire à la Seconde et après le délai ; plafonds fermés en panne : aussi lien de classe,
  invitation, changement de mot de passe ; lien « sous le formulaire » ; lenteur : « on reste
  connecté », la saisie gardée non retrouvée par l'agent, retirée ; lien d'inscription au lieu de
  « lien d'accord », qui vaut aussi en 1re/Tle où il confirme l'adresse). Le reste exact.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte, tableau, 3 images,
  « Détails techniques » replié, 0 erreur de console. Revue : aucune (doc seule).

## Lot surveillance-des-erreurs — `surveillance-des-erreurs.md` (2026-12-18)

- Worktree `ubumaths-wt-doc-en-clair-surveillance`. « En clair » : trois boucles (erreurs relevées
  seules, signalements, blocages), mesures de vitesse, outils de l'admin autour (Documentation,
  Intégrité des données, `/dev`, recherche du prof) ; gestes de l'élève et de l'admin ; décisions
  datées ; améliorations tirées du registre (V321 neuf, V303, L178, D48, L175, L213) et du code
  (pas de notification à l'auteur, pas d'écran pour corriger un signalement en attente).
- Vu à l'écran avant d'écrire : « Monitoring des Erreurs », « Rapports de bugs » (admin),
  « Mes Signalements » (élève). **V321 ajouté** : gravité en anglais (« High », « Low »), titres et
  badges anglais sur les deux pages de l'admin.
- Captures (3, regardées) : `/dashboard/admin/errors` (40 Ko ; montre le journal local, URLs
  `localhost`) ; `/dashboard/bug-reports` en élève, zone de la liste ; `/dashboard/admin/bug-reports`
  (chiffres et configuration). Données locales ajoutées : deux signalements d'`eleve01`
  (`b06a0000-…-0001` et `-0002`), déclarés dans `captures-de-la-doc.md`.
- Confronté au code par un agent Sonnet : 8 précisions reprises (« Mes Signalements » menu élève
  seul ; aucun écran pour modifier un signalement en attente ; description ≥ 20 caractères ;
  recherche du prof : exercices, fiches, questions, évaluations, séries, chapitres, documents ;
  intégrité : élèves importés non activés ; plafond serveur 20/min ; « Marquer tous » = non
  résolues des filtres ; « Supprimer » = toutes les résolues ; « FAB », « freezes »). Le reste exact.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte, 3 images, « Détails
  techniques » replié, 0 erreur de console. Revue : aucune (doc seule).

## Lot editeur-riche — `editeur-riche.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-editeur-riche`, doc choisie par Claude à la demande de David
  (« choisis pour moi ») : la seule des 13 restantes avec un écran à elle. « En clair » : un seul
  éditeur partout, sections de la barre (T, ¶, +, Σ, ⋯) et barre selon l'endroit, collage,
  affichage restreint des textes d'élèves ; gestes du prof, de l'élève, de l'admin ; décisions
  datées ; améliorations tirées du registre.
- **Deux écarts neufs** : **V322** (couleur, souligné, indice, exposant, alignement du texte
  proposés par la barre mais perdus à l'enregistrement en markdown : mesuré par
  `tipTapToMarkdown`, « rouge souligné H2 x3 ==surligné== **gras** » ; à trancher) ; **V323**
  (infobulles sans accents, « Retour à TipTap »).
- Captures (2, regardées) : `/demo/editeur` (page publique, 34 Ko) ; séance du 15/12 de la
  Seconde Locale côté prof, zone de la première carte (24 Ko). Banc `/dev/editeur-riche` écarté
  (trop technique). Aucune donnée locale ajoutée.
- Confronté au code par un agent Sonnet : 6 précisions reprises (gomme et plein écran au tableau
  blanc ; « Activité » dans la séance seulement ; Entrée envoie aussi chez le tuteur, Maj+Entrée ;
  barre complète par défaut, 4 modèles pour un signalement ; menu ⋯ ; alignement « du texte »,
  celui des tableaux est gardé). Le reste exact.
- Vu en passant (non inscrit) : dans l'éditeur de la séance, les références s'affichent en texte
  brut (`[[chapter:<uuid>|…]]`) ; c'est le fonctionnement prévu (pastilles posées après), à
  signaler à David.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte, 2 images, « Détails
  techniques » replié, 0 erreur de console. Revue : aucune (doc seule).

## Lot seo — `seo.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-seo`, doc choisie par Claude après le « go » de David (petite,
  et ce que David voit : Google, aperçus de partage). « En clair » : titre, description, adresse
  officielle, image de partage ; plan du site ; pages interdites aux robots et pages à lien
  personnel en « ne pas garder » ; robots d'entraînement des IA fermés, de recherche ouverts ;
  données structurées ; les deux cases d'un exercice ; décisions datées (mémoire du chantier SEO) ;
  améliorations (canonique de la page d'exercice avant le premier coché, T47, données
  structurées reportées, auteur du Shtam, titres des outils).
- **Trois écarts neufs** : **T47** (page d'accord parental `/consent/<jeton>`, qui affiche le
  nom de l'enfant, sans aucun « ne pas garder » ni ligne de `robots.txt`, contrairement aux autres
  pages à jeton) ; **V324** (formulaire d'exercice sans accents : « Metadonnees », « Theme »,
  « eleves assignes … acceder ») ; **C71** (en-tête du plan du site : « seuls articles et
  exercices datés », périmé).
- Capture (1, regardée) : `/dashboard/teacher/contenu/exercices/new` en prof, zone des deux cases
  de visibilité (5 Ko). Aucune donnée locale ajoutée.
- Confronté au code par un agent Sonnet : 2 précisions reprises (pages à lien personnel non
  interdites par `robots.txt`, seulement « ne pas garder » ; test des titres limité aux pages
  fixes du plan). Le reste exact.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte, 1 image, « Détails
  techniques » replié, 0 erreur de console. Revue : aucune (doc seule).

## Lot grandeurs — `grandeurs.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-grandeurs`, doc choisie par Claude après le « go » de David
  (la plus proche de l'usage prof parmi les 11 techniques). « En clair » écrit d'après la doc
  technique et l'ADR 0026 : lire (un nombre, une espace, une unité), calculer (unité tapée, moins de
  chiffres, durées en h-min-s, conversion demandée), écrire (accords), corriger une case à unité ;
  gestes du prof (« Unité requise », « Unité imposée ») et de l'élève ; décisions datées ;
  améliorations tirées du registre (V295) et des limites de la doc technique.
- Exemples sondés dans `pnpm math` avant d'écrire : tous conformes.
- Capture (1, regardée) : `/atelier?a=…` (v = 90 km/h, t = 2 h 30 min, b = 3 min + 2 km en
  erreur), zone `aside.panneau .liste` (6 Ko). Premier essai avec les valeurs tapées (`90 km/h`) :
  lues en algèbre, faute du lien et non de l'Atelier (il range `90\unit{km/h}`). Une carte
  n'affiche pas la valeur calculée d'une autre (`d = v × t`) : exemple remplacé par le refus.
  Aucune donnée locale ajoutée.
- Confronté au code par un agent Sonnet : 2 précisions reprises (zéros finaux jugés seulement si
  la case le demande ; cocher « Unité requise » avant « Unité imposée ») et les apostrophes
  typographiques des messages. Le reste exact. Aucun écart neuf.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte, 1 image, « Détails
  techniques » replié, 0 erreur de console. Revue : aucune (doc seule).

## Lot atelier-syntaxe — `atelier-syntaxe.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-atelier-syntaxe`, doc choisie par Claude après le « go » de
  David (la plus proche de l'usage parmi les 10 techniques : la console de l'Atelier). « En clair » :
  l'espace qui veut dire « fois », le tableau des mots-clés, ordre libre, accents facultatifs,
  variable devinée, virgule décimale et point-virgule, phrases de refus, commandes de probabilités
  inchangées ; gestes de l'élève (point, modèle sous le champ, `.aide`), du prof ; décisions
  datées (2026-10-08, ADR 0046) ; améliorations.
- Exemples sondés dans `pnpm math` et dans l'Atelier (Chrome, par `pnpm lien`) avant d'écrire.
  **Deux écarts neufs** : **V325** (`.taylor e^x ordre 3 en 1` en décimales au lieu de e) ;
  **V326** (`pnpm math` écrit « Taylor series of… », « Primitive: {1/3}x^3 », pas la réponse de
  l'Atelier). Doc technique corrigée : `.asymptotes` et `.tangente` avec une lettre libre
  répondent maintenant « Le résultat dépend de a… » partout (la note du 2026-12-08 était périmée).
- Capture : aucune (`doc:captures` ne tape pas, et le lien d'un atelier n'emporte pas la console).
- Confronté au code par un agent Sonnet : 4 précisions reprises (apostrophe typographique ;
  modèle après l'espace qui suit le nom, l'exemple de la commande ; pied de `.aide` = principaux
  mots-clés et accents ; refus des fonctions sans parenthèses daté du 2026-10-14). Le reste exact.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte, tableau, « Détails
  techniques » replié, 0 erreur de console. Revue : aucune (doc seule).

## Lot architecture-generale — `architecture-generale.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-architecture`, doc choisie par Claude après le « go » de David
  (la plus utile à David parmi les 9 techniques : décisions d'ensemble). « En clair » : trois
  morceaux (navigateur, serveur, base, à Paris), les 13 contrôles d'une page dans l'ordre, trois
  sortes d'adresses (tableau), refus par défaut, premier affichage, connexion revérifiée, données
  de travail effacées d'un compte à l'autre, clics groupés des gidouilles ; gestes de David
  (`deploy:prod`, maintenance) ; décisions datées (ADR 0001, 0002, 0003, 0014, 0021, préchargement
  du 2026-10-11, garde des 100 Ko) ; améliorations (ADR 0014, limite Safari, droits fins page par
  page ; aucun écart ouvert sur la zone).
- Capture : aucune (pas d'écran) ; renvois à `auth` et `page-erreur`.
- Confronté au code par un agent Sonnet : 4 corrections reprises (« Serveur lent », pas
  « indisponible », base ou service de comptes ; cache des polices 30 j, le reste 1 j ; compte non
  approuvé : déconnexion, mot de passe, accord des parents, droits RGPD restent ouverts ; présence
  au plus une fois par jour, compte approuvé seulement) et 2 précisions (« +1 » / « −1 » ; `/dev` :
  le prof est envoyé vers l'élévation, `/aide-ecriture` « Accès réservé au professeur »). Le reste exact.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte, tableau, « Détails
  techniques » replié, 0 erreur de console. Revue : aucune (doc seule).

## Lot ubumark — `ubumark.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-ubumark`, doc choisie par Claude après le « go » de David (la
  notation qu'il écrit, la plus utile des 7 techniques restantes). « En clair » : la notation
  (formules en deux notations, grandeurs, couleurs, lexique, encadrés), les blocs qui dessinent
  rangés par niveau à titre indicatif, les gestes de réponse, le paramétrage des modèles, écran et
  PDF, bloc mal écrit, affichage restreint ; où l'écrire et l'apprendre (`/aide-ecriture/blocs`,
  `/demo/blocs`, `pnpm check:ubumark`) ; décisions (ADR 0004, 0017, 0033, 0042, 0044, énoncé masqué
  en évaluation notée) ; améliorations (V322, QCM à option geste, boîte à moustaches, `ranger` en
  liste, tests PDF).
- Captures : `/demo/blocs` (vitrine, public) et la zone « Essayer » de `/aide-ecriture/blocs/horloge`
  (prof ; `zone=` avec `:text-is`, que Playwright accepte).
- Confronté au code par un agent Sonnet : 5 corrections reprises (ADR 0044 ne tranche pas les
  lettres de fonction, il les met dans la version ; écran et PDF ne partagent la scène que pour la
  plupart des blocs ; `ranger` refusé seulement dans une liste ; `check:ubumark` ne couvre qu'une
  douzaine de blocs ; le QCM n'a pas de fiche d'aide, lois et simulations dans celle des
  statistiques) et 2 précisions (affichage restreint : formules douteuses en texte ; blocs sans
  valeur à cacher non masqués). Exemple ` ```horloge ` : `heure: 10 h 25` (`10:25` refusé).
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte, images, « Détails
  techniques » replié, 0 erreur de console. Revue : aucune (doc seule).

## Lot pnpm-math — `pnpm-math.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-pnpm-math`, doc choisie par Claude après le « go » de David
  (la plus courte des 6 techniques restantes). « En clair » : l'Atelier sans écran, trois façons de
  le lancer (tableau), mémoire des objets et exemple de séance (sorties relevées pour de bon),
  quatre mots de la séance, commandes de l'Atelier et différences dues à l'absence d'écran ;
  usages de David et de Claude ; décisions (ADR 0046, 0048, étapes B et D du chantier
  `registre-reference`) ; améliorations (V325, V326, V327, V328).
- **Deux écarts neufs**, vus en sondant : **V327** (`.simplifier` écrit « Simplified: … » dans
  `pnpm math`) ; **V328** (après `d = 5 km`, « d en m » répond « edmn », même conduite que l'Atelier).
- Capture : aucune (pas d'écran). Rendu : le bloc d'exemple débordait (réécrit en colonne, invite
  `math>`), et le paragraphe d'introduction technique s'affichait hors de « Détails techniques »
  (titre `## Principe` ajouté).
- Confronté au code par un agent Sonnet : 2 corrections reprises (le défaut trouvé en lançant
  `pnpm math` date du 2026-12-02, pas du 2026-12-05 ; `.aide` précédée d'un rappel des mots de la
  séance) et 3 précisions (`.exit`, `.q`, `.quitter` ; les huit commandes de l'écran seul ; « une
  commande sur deux »). Le reste exact.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte, tableau, exemple,
  « Détails techniques » replié, 0 erreur de console. Revue : aucune (doc seule).

## Lot base-de-donnees — `base-de-donnees.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-base-de-donnees`, doc choisie par Claude, « go » de David.
  « En clair » : l'armoire (256 tables, 17 domaines, à Paris) ; qui lit quoi (prof, admin, élève,
  école frontière, visiteur, serveur seul) ; opérations qui passent outre et leur garde-fou ;
  changements par fichiers joués partout ; gestes de David (question d'accès, accord avant perte,
  écriture en prod) ; décisions (ADR 0002, 0015, 0020, fermeture au visiteur du 2026-10-01 après
  l'audit d'août, succès du 2026-12-13) ; améliorations (T48, L221, L223, T44, M4 et trois limites).
- Capture : aucune (pas d'écran). Titre `## Principe` ajouté au-dessus de l'introduction technique.
- Confronté au code par un agent Sonnet (base locale interrogée) : 11 corrections reprises (Palotin
  lisible, écrit par le serveur seul ; évaluation notée : énoncé envoyé, graines et réponses
  gardées ; énigme du jour sans son texte ; constructions par opération dédiée ; écoles et liens de
  partage lisibles par le visiteur ; réglages lus par tout compte ; « compter les élèves d'une
  classe » n'existe pas → camarades de sa classe ; garde-fou : protection notée, pas toujours un
  contrôle d'appelant ; copie de départ non rejouée en prod ; L223 fausse les statistiques ; M4
  inutilisée par le code ; point cité par une séance ; 17 domaines). Le reste exact.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte, « Détails techniques »
  replié, 0 erreur de console. Revue : aucune (doc seule).

## Lot realtime — `realtime.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-realtime`, doc choisie par Claude (la plus courte des 4
  restantes), « go » de David. « En clair » : les sept endroits qui bougent sans recharger
  (tableau), présence des amis relue chaque minute, deux façons de prévenir une page, règle de
  sûreté (signal relu en base, canaux fermés, serveur seul au Grand Prix et au Czar) ; gestes du
  prof, de l'élève, de David (question d'accès, quota) et de Claude (cinq règles) ; décisions
  (canaux privés du 2026-10-04, T1 et T2 du 2026-11-03, notifications non filtrées, ADR 0051,
  0052, 0056, démineur hors registre) ; améliorations (présence hors de la page Amis, T3, accusés
  de lecture jamais émis, nettoyage des présences non planifié). Aucun écart ouvert dans la zone.
- Partie technique : les annonces du Czar étaient dites « PR 3 du chantier `boss` » alors
  qu'elles existent → décrites (événements, annonceur commun, écoute par le prof et l'élève).
- Capture : aucune (chat, troc, Grand Prix et Czar sont illustrés dans leurs propres docs).
- Confronté au code par un agent Sonnet : 3 corrections reprises (le petit chat d'un échange porte
  du texte, auteur lu en base ; le Grand Prix annonce des numéros d'écurie et le nom de la course,
  pas des noms d'écurie ; nettoyage des présences lancé ni par une migration ni par la tâche de
  nuit). Le reste exact.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte, tableau, « Détails
  techniques » replié, 0 erreur de console. Revue : aucune (doc seule).

## Lot coquille-et-caches — `coquille-et-caches.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-coquille-et-caches`, doc choisie par Claude, « go » de David.
  « En clair » : en-tête, barre de liens en groupes (Python, Whiteboard et Automaths selon le rôle),
  « ? » de l'accueil, chargement, messages, fenêtres empilées ; ajouts du tableau de bord (consentement
  et question d'âge dans l'espace élève, bandeau d'élévation dans l'administration) ; Lecture
  facilitée ; mémoire de l'onglet (tableau des durées, gain affiché tout de suite, relecture à
  l'échéance sauf périodes) ; classe et période retenues ; onglet ouvert pendant une mise en prod ;
  recherche, documents du tuteur, roue ; décisions (relecture du 2026-11-28, barre au bord du
  2026-12-02, rechargement du 2026-11-11) ; améliorations (V302, V305/D25, Joker jamais allumé,
  deux sortes de fenêtres, Firefox, E110).
- Capture : `coquille-accueil.webp` (accueil sans compte, ordinateur), regardée.
- Confronté au code par un agent Sonnet : 7 corrections reprises (Python et Automaths selon le
  rôle ; Joker jamais passé par une page ; roue seulement à l'accueil prof et aux cartes VIP ;
  départage par le plus court début du nom ; périodes non relues à l'échéance ; bandeau d'élévation
  dans l'administration seulement ; consentement et question d'âge dans l'espace élève seulement,
  pas sur l'accueil) et 4 précisions (retour en arrière : gidouilles et cartes ; seule la fenêtre de
  tirage ne se ferme pas, pendant l'animation ; Lecture facilitée dans le menu du téléphone ; page
  Documents sans lien). Partie technique : la ligne sur `Wheel.svelte` (accueil public, Automaths,
  visite du royaume) était fausse → corrigée (`AudienceWheel`, `BranchWheel`).
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte, tableau, « Détails
  techniques » replié, 0 erreur de console. Revue : aucune (doc seule).

## Lot serveur — `serveur.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-serveur`, doc suivante du bloc, « go » de David.
  « En clair » : environ 360 guichets ; contrôles de chaque demande avant le guichet (maintenance,
  session, redirections, compte non approuvé, mot de passe provisoire, présence, élévation, espaces
  réservés, CSRF, protections, erreurs et lenteurs) ; ordre d'un guichet ; droits de la personne
  d'abord, clé spéciale sur liste ; tableau des plafonds ; erreurs en français ; journaux masqués ;
  tableau des tâches planifiées en heure de Paris (hiver) ; gestes (élève et prof, admin, David
  `maintenance:on/off`, Claude) ; décisions (T8 du 2026-11-03, IPv6 par bloc L152, plafonds fermés,
  cron par secret, Zod en français) ; améliorations (V329, V303, L224, liste contrôlée en dev
  seulement, Zod anglais dans le navigateur, pg_cron hors dépôt).
- Capture : `serveur-taches-planifiees.webp` (`/dashboard/admin/cron`, admin, ordinateur), regardée.
- Écart neuf : **V329** (page des tâches planifiées en franglais et sans accents).
- Confronté au code par un agent Sonnet : 5 corrections reprises (compte non approuvé : aucun
  guichet, pas seulement aucune écriture ; mot de passe provisoire : tout compte marqué, posé par le
  prof ; résumé quotidien = la veille, classes qui avaient cours ; noms réels des pages « CRON Jobs »
  et « Monitoring des Erreurs », sans entrée de barre ; masquage des noms par champ seulement, IP
  masquées) et 1 message cité corrigé (« Trop de tentatives. Réessayer dans quelques minutes. »).
  Heures, plafonds, chaîne des contrôles, ADR : exacts.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte, tableaux, image, 0 erreur
  de console. Revue : aucune (doc seule).

## Lot utilitaires-et-demos — `utilitaires-et-demos.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-utilitaires`, dernière doc de `systeme/*.md`, « go » de David.
  « En clair » : tableau des trois espaces (vitrine, aide à l'écriture, mise au point) ; les 11
  vitrines, sans base sauf le dictionnaire, ouvertes aux moteurs ; aide à l'écriture (3 entrées,
  test des exemples) ; `/dev` (« Pages de dev », lien « Debug ») ; anciennes adresses ;
  numérotation des listes ; petits outils ; gestes (visiteur, prof, admin, David, Claude) ;
  décisions (trois espaces du 2026-10-24, aide au prof, vitrine sans base, robots, double contrôle,
  V120) ; améliorations (saisie naturelle à trancher, M55, flèches du diaporama au téléphone).
- Captures : `utilitaires-vitrine.webp` (`/demo`, sans compte), `utilitaires-aide-ecriture.webp`
  (`/aide-ecriture`, prof), `utilitaires-mise-au-point.webp` (`/dev`, admin), regardées.
  `/demo/blocs`, `/demo/editeur` et `/dev/modeles` étaient déjà photographiés ailleurs.
- Confronté au code par un agent Sonnet : 1 correction (le test du catalogue vérifie que chaque
  exemple est accepté par le parseur, pas son affichage) ; le reste exact.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : 0 erreur de console. Revue :
  aucune (doc seule).

## Lot violation-de-donnees — `conformite/violation-de-donnees.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-violation`, première doc de `conformite/` (la plus courte),
  « go » de David. « En clair » : ce qui compte comme violation (exemples propres à Chiphre),
  risque élevé présumé pour les mineurs ; les six temps de David (heure, contenir, évaluer, CNIL à
  72 h, familles, après) ; registre des violations hors du dépôt ; décisions (2026-11-03, risque par
  défaut, règle trop large = violation, registre privé) ; améliorations (T15, T14, T19, aucune
  trace des lectures).
- Capture : aucune (procédure humaine, pas d'écran à elle).
- Confronté au code par la session (pas d'agent : doc courte) : durées des liens (pièces jointes
  1 h, document de cours 60 s), maintenance (redéploiement, accès par lien secret), traces des
  écritures seules, page « Notifications système » de l'admin. **Correction de la partie
  technique** : la capture d'un signalement exporté expire en **24 h**, plus en 7 jours.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte, « Détails techniques »
  replié, 0 erreur de console. Revue : aucune (doc seule).

## Lot aipd-dpia — `conformite/aipd-dpia.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-aipd`, « go » de David. « En clair » : pourquoi l'analyse
  d'impact est obligatoire (mineurs + suivi du niveau), brouillon v0.5 non signé ; les six
  questions (données, lieux, durées, droits et consentement, protections, quatre risques) ; plan
  d'action et validation ; la politique de confidentialité comme version courte pour les familles ;
  gestes (David : relire, noter, signer ; revue à chaque nouveauté et tous les 3 ans ; Claude : ligne
  d'historique quand la confidentialité change) ; décisions (Paris, mono-professeur, classements
  d'école, pas de date de naissance, 30 jours glissants, le chat marque sans bloquer) ;
  améliorations (T15, T14, T49, plan d'action, tuteur IA en pause et T13, T19, volume).
- Capture : `aipd-protection-des-mineurs.webp` (`/legal/confidentialite`, sans compte, format
  ordinateur, partie 5), regardée. Au téléphone la partie dépasse l'écran et l'en-tête collant
  couvre son titre : format `ordi`.
- Écart neuf : **T49** (analyse de risque du carnet de liaison et des invitations de cours
  particulier absente de l'AIPD).
- Confronté au code par la session : règle du consentement (tout sauf 1re/terminale, 30 jours,
  dispense par l'âge en 2nde), purges (5 ans, 3 ans, 30 j, 60 j, signalements 90 j / 1 an),
  suppression réservée aux élèves et 1 par 24 h, session 30 jours, marketplace et amitiés en
  service, tuteur en pause (Groq inactif). Rien à corriger dans la partie technique.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte, image, « Détails
  techniques » replié, 0 erreur de console. Revue : aucune (doc seule).

## Lot consentement-parental — `conformite/consentement-parental.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-consentement`, « go » de David. « En clair » : qui est
  concerné (tout sauf 1re/terminale, niveau inconnu compris ; question d'âge en Seconde) ; 30 jours
  glissants, sauf l'enfant inscrit par son parent (limité dès la création) ; ce que l'accès limité
  retire et ce qu'il laisse (« retirer oui, agir non », annonces masquées, récompenses
  automatiques sautées) ; parcours du lien (7 jours, 5 envois, preuve : date, IP, navigateur) ;
  adresse figée, « Mot de passe oublié », carnet ; cours particuliers. Gestes du prof, de l'élève,
  du parent, de l'admin (qui ne peut pas envoyer). Décisions datées ; améliorations V330, V331, D60,
  pas de relance automatique, sous-titre « moins de 15 ans ».
- Captures : `consentement-page-du-parent.webp` (`/consent/<jeton>`, sans compte, téléphone : haut
  de la page seulement) et `consentement-compteurs-du-prof.webp` (`zone="main .grid"` : la page
  s'ouvre sur l'onglet de la première classe par ordre alphabétique, aux noms non fictifs en base
  locale). Demande fictive créée en base locale pour `student@local.test` (seul élève de la Seconde
  Locale sans autre classe : les autres sont aussi dans « 2DE 3 », rattachée à un lycée réel dont
  le nom s'afficherait), déclarée dans `captures-de-la-doc.md`. Images regardées.
- Écarts neufs : **V330** (« d'Chiphre »), **V331** (badge brut « not_required »), **D60**
  (dispense du prof sans écran).
- **Défaut de mise en page trouvé et corrigé** : la page Documentation prend pour « En clair » tout
  jusqu'au `##` suivant. Les encadrés placés entre l'« En clair » et ce titre s'affichaient dépliés,
  hors des « Détails techniques ». Section déplacée juste avant le `##` suivant dans
  `consentement-parental`, `aipd-dpia` (tableau du responsable) et `carnet-de-liaison` (encadré
  d'origine) ; les autres docs vérifiées par un balayage (rien après la liste des améliorations).
- Confronté au code : règle des niveaux, question d'âge (oui → dispensé, non → soumis et 30 jours),
  « Annuler la déclaration », statuts de la page du prof, envoi réservé au prof, 5 envois, jeton
  7 jours, case exigée, bandeaux de l'élève. Rien à corriger dans la partie technique.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte, deux images, « Détails
  techniques » replié, 0 erreur de console. Revue : aucune (doc seule).

## Lot registre-traitements — `conformite/registre-traitements.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-registre-traitements`, « go » de David. « En clair » : ce
  qu'est le registre (article 30, interne, montré à la CNIL) ; les neuf fiches résumées avec leurs
  durées ; les tableaux de reprise (prestataires, hors UE, protections, durées, mineurs, droits) ;
  gestes (David : en-tête, question du début, bases légales, contrats ; mise à jour à chaque nouvel
  usage ; Claude : registre et politique de confidentialité dans la même PR) ; décisions
  (responsable de traitement, base en France 2026-06-15, intérêt légitime du carnet 2026-11-17,
  audience sans cookie, signalements 90 jours 2026-12-19) ; améliorations (T14, T15, bases
  légales, T50, T13, T19, lignes « non vérifié »).
- Capture : aucune (document interne, pas d'écran à lui ; la politique de confidentialité est
  déjà illustrée au lot aipd).
- **Correction de la partie technique (v1.4)** : la purge des signalements du 2026-12-19 (D48)
  n'y était pas reportée — T7 et le tableau des durées disaient « aucune purge automatique »,
  maintenant 90 jours après traitement, 1 an au plus, tâche `bug-reports-retention` ; lien
  d'export 24 h (plus 7 jours) ; T6 « active en production » → en pause depuis le 2026-11-03 ;
  politique de confidentialité v1.7 ; `audit_logs` d'un compte supprimé (D50) ; ligne d'historique.
- Écart neuf : **T50** (accord des parents et invitations de cours particulier sans fiche au
  registre).
- Confronté au code : purges (`run_cleanup_expired_data`, `run_retention_c11` : 5 ans, tuteur
  1 an, préinscriptions 1 an ; messages 3 ans ; `audit_logs` 60 jours), tâches du site
  (`vercel.json`), TTL des captures (1 h, 24 h), tableau des durées de la politique v1.7, colonnes
  de `parental_consents` et `private_lesson_invitations`.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte, « Détails techniques »
  replié, 0 erreur de console. Revue : aucune (doc seule).

## Lot audit-trail — `conformite/audit-trail.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-audit-trail`, « go » de David. Titre en français (« Les
  journaux de la base : récompenses, modération, erreurs, écritures »). « En clair » : les quatre
  journaux (récompenses, modération, erreurs 30 jours, écritures 60 jours, pas les lectures) ;
  gestes (prof : journal d'un élève depuis Bataillons, accueil ou suivi, modération ; élève : ses
  fenêtres « Journal des… » et l'export ; admin : surveillance des erreurs, journal des écritures
  sans écran) ; décisions (journal commun rempli par la base 2025-11, écritures seules 2026-01-16,
  copies réduites 2026-09-02, prof retiré 2026-12-13, D50 2026-12-19, modération qui survit au
  message) ; améliorations (pas d'écran, IP et navigateur jamais remplis, pas d'index, journal des
  récompenses sans durée, accents).
- Capture : journal des récompenses d'`eleve01` côté prof (`audit-journal-recompenses-prof.webp`).
- **Correction de la partie technique** : D50 (`20261218235423`) n'y était pas — la doc disait
  encore « `delete_user_account` ne touche pas `audit_logs` » ; dernière définition de
  `run_cleanup_expired_data` (`20261218235423`, plus `20261121205833`).
- Écart neuf : **V333** (accents manquants sur la page du journal d'un élève, côté prof).
- Confronté au code : migrations postérieures au 2026-12-08 sur ces tables (seules
  `20261213092758`, `20261218233308` — insertion dans `gidouilles_activity`, schéma inchangé —
  et `20261218235423`) ; écrivains de `moderation_logs` (`log_moderation_action` : suppression
  de message, restriction, levée) ; lecteurs de `reward_events` (journal prof, fenêtres élève,
  export) ; `studentJournalHref`.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte, image, « Détails
  techniques » replié, 0 erreur de console. Revue : aucune (doc seule).

## Lot rgpd — `conformite/rgpd.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-rgpd`, « go » de David. Titre en français (« Le RGPD :
  l'audit de janvier 2026 et les droits des élèves »). « En clair » : document historique, état du
  jour dans le sommaire ; effacement (ce qui part, ce qui reste sans nom), export (tout compte),
  accord des parents, durées de la purge, travail du navigateur effacé, courriels aux parents
  seulement (capturés en local), pages publiques (politique v1.7) ; gestes (élève : partie
  « Compte » du profil, phrase à taper, 1 par 24 h ; prof : pas de suppression ; parent : sans
  compte ; admin) ; décisions (genre 2026-01-15, Brevo 2026-01-16 et Gmail retiré 2026-12-18,
  élèves seuls 2026-10-10, messages et économie 2026-10-10, réparation 2026-10-14, 5 ans 2026-10,
  navigateur 2026-10-13, réponse case par case 2026-11-11, clic du parent 2026-10-21, D50) ;
  améliorations (document à réduire, lectures non notées, cookies non `httpOnly`, restes après
  suppression, travail sans déconnexion, comptes prof/admin, accents).
- Capture : partie « Compte » de la page profil d'`eleve01` (`rgpd-compte-eleve.webp`).
- **Correction de la partie technique** : 23 routes sous `requireConsent` (plus 22 :
  `/api/vip-cards/exchange` manquait) ; politique de confidentialité en v1.7 ; historique qui
  disait le module Gmail encore présent (retiré le 2026-12-18, M73).
- Écart neuf : **V334** (accents manquants dans la fenêtre « Supprimer votre compte »).
- Confronté au code : routes `api/account/delete` (élève seul, 1 / 24 h, phrase) et
  `api/account/export` (tout rôle, 1 / h, format 1.4, tables exportées), page profil, fenêtre
  de suppression, liens légaux (`InfoPanel`, inscription, consentement), `GOOGLE_CLASSROOM_ENABLED`.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte, image, « Détails
  techniques » replié, 0 erreur de console. Revue : aucune (doc seule).

## Lot conformite-fin — `conformite/README.md`, `conformite/registre-sous-traitants.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-conformite-fin`, « go » de David. Fin de `docs/systeme/`.
- « En clair » du **README** : entrée du dossier (sept documents, en mots simples) ; bilan
  (janvier tient, base à Paris, erreurs nettoyées, trois trous refermés : export 2026-06-15,
  suppression 2026-10-14, effacement à 5 ans 2026-10-11 ; accord des parents) ; gestes ; décisions
  (comparer plutôt que réécrire, la base décide de l'accord 2026-10-10, 30 jours glissants
  2026-11-03, suppression élèves seuls, journaux courts 2026-05-24) ; améliorations (T14, T15,
  T49, T13, L217-L219, L214, L215, bilan trop long).
- « En clair » du **registre des sous-traitants** : les prestataires (base, site, Google, Brevo,
  Groq, pas branchés, services du navigateur) ; gestes (David : contrats et preuves, Groq ;
  nouveau prestataire = trois documents ensemble ; Claude) ; décisions (Paris, Brevo 2026-01-16
  puis élèves 2026-08-25, Gmail retiré 2026-12-18, texte libre tel quel, audience sans cookie,
  services du navigateur 2026-12-18) ; améliorations (T13, T15, D61, T46, L215, « non vérifié »,
  accents et tableau des transferts).
- Captures : aucune (documents internes, sans écran ; la politique de confidentialité est
  illustrée au lot aipd).
- **Corrections de la partie technique** : registre des sous-traitants v1.6 (§ 3.3 disait le scope
  `gmail.send` « encore demandé » et l'action « retirer » non cochée, alors que M73 l'a retiré le
  2026-12-18 ; § 3.5 tuteur en pause) ; README : index (états et versions réels), § 7 Gmail
  (« stratégie hybride » → retiré) et Groq (« actif » → branché, tuteur en pause).
- Écart neuf : **D61** (paquets Typst téléchargés depuis `packages.typst.org`, absents du registre
  et de la politique).
- Confronté au code : `GOOGLE_CLASSROOM_SCOPES` (sans Gmail), fonctions `send*Email` de Brevo,
  `redactSecretUrl`, `regions: ['cdg1']`, CSP (`connect-src`, `frame-src` : Wikipédia seulement
  dans une démo `/dev`), `fetchPackageRegistry`, avertissement du chat, historique du courriel de
  bienvenue (Brevo le 2026-08-25).
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte, « Détails techniques »
  replié, 0 erreur de console. Revue : aucune (doc seule).
- **Suite (« inscris-le », David)** : PR #4317 mergée, worktree retiré par `pr:merger` — Typst
  (`packages.typst.org`) inscrit au § 3.7 du registre des sous-traitants (v1.7) et dans la
  politique de confidentialité (§ 6.2, une phrase) ; D61 clos. Constat élargi : le compilateur
  principal (`$typst`) charge aussi les paquets, donc tout PDF à figure, courbe, tableau de
  variations, arbre ou axe gradué. En prod au prochain `deploy:prod`.

## Lot signaler — `pratiques/signaler-depuis-la-page.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-signaler`, « go » de David, doc choisie par Claude. Premier
  lot de `pratiques/`. « En clair » : le bouton du serveur de dev, ce qu'emporte un retour (page,
  écran, compte fictif, 50 dernières erreurs), pas d'image (Safari), `pnpm voir` à la place ;
  distinction avec « Signaler un problème » des tableaux de bord (prod, vers l'admin) ; gestes
  (David : signaler, puis « regarde mon retour » ; Claude : `pnpm retours`, `2`, `--liste`) ;
  décisions du 2026-11-22 (absent du build et garde de CI, refus hors base locale, bouclage
  seulement, case en haut, 200 retours) ; améliorations (pas d'image, erreurs depuis le
  chargement, dossier du serveur regardé, gêne des tests automatiques vue au tri de la nuit).
- Titre `## Utilisation` ajouté au-dessus du bloc de commandes de l'introduction.
- Capture : aucune (bouton `data-hors-capture`, case ouverte par un clic, qu'une capture ne fait
  pas).
- Confronté au code : `SignalerButton.svelte` (libellés, annonce, `isLocalSupabaseUrl`),
  `scripts/retours/` (`MAX_FILES` 200, `LIST_LENGTH` 10, refus du middleware), `feedback.ts`
  (50 erreurs, 2 000 caractères), layout racine (`import.meta.env.DEV`), étape « Bouton signaler
  absent du build » de `quality.yml`. Rien de faux dans la partie technique.
- Rendu vu sur la page Documentation (admin, ordinateur, Chrome) : texte, « Détails techniques »
  replié, 0 erreur de console. Revue : aucune (doc seule).

## Lot prevenir — `pratiques/prevenir-david.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-prevenir`, « go » de David, doc choisie par Claude (la plus
  courte, voisine de `signaler`). « En clair » : la notification « Claude a besoin de toi », les
  trois messages (exemple de session fictif `series-4e`), rien du contenu ne sort (ntfy.sh),
  jamais bloquant ; gestes (Claude : une commande avant le dernier message ; David : rien à
  régler) ; décisions du 2026-11-25 (R12 de `verifs-auto`) ; améliorations (oubli ou plantage,
  deux questions en 10 minutes = un message, date « 28/11 » refusée, session « sans nom »).
- Titre `## Utilisation` ajouté au-dessus du bloc de commandes de l'introduction.
- Capture : aucune (notification sur l'iPhone, pas d'écran du site).
- Confronté au code : `scripts/prevenir/logique.ts` (`message`, `CHEMIN_OU_ADRESSE`,
  `DELAI_DOUBLON_MS`, `nomDeSession`), `index.ts` (titre « Claude a besoin de toi », jamais
  bloquant). Essayé `--essai` : « 28 nov. » passe. Rien de faux dans la partie technique.
- Écart hors lot inscrit : **L227**, la skill `trier-nuit` (étape 5) appelle
  `pnpm prevenir question "…"` avec un texte, refusé (code 1) : David n'est pas prévenu. Au même
  commit, état « à faire » rétabli sur V284 et V288 (fermés au lot `blocs-telephone` sans ce
  champ, `pnpm ecarts ajouter` refusait tout le registre).

## Lot voir — `pratiques/voir-une-page.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-voir`, doc choisie par Claude à la demande de David
  (« choisis pour moi ») : courte, voisine de `signaler` et `prevenir`. « En clair » : image et
  compte rendu (erreurs de console, requêtes en échec), tableau des cinq façons de regarder, la
  page de son propre serveur ; gestes (Claude : serveur puis `pnpm voir`, lire tranches et compte
  rendu ; David : rien, l'iPhone par `pnpm lien` pour le reste) ; décisions du 2026-11-22 (pas
  Claude dans Chrome, iPhone et WebKit, jamais de serveur lancé, serveur local seulement, comptes
  fictifs sur base locale, tranches de 1 600 px, un pixel par pixel CSS) ; améliorations (pas de
  clic, bas de page faussé, coupure à 6 000 px, pas un vrai iPhone).
- Titre `## Utilisation` ajouté au-dessus du bloc de commandes de l'introduction.
- Capture : aucune. Rendu vérifié par `pnpm voir /dashboard/admin/docs/pratiques/voir-une-page
--compte admin --ordi --chrome` : 0 erreur, « Détails techniques » replié.
- Confronté au code : `scripts/voir/logique.ts` (`MAX_HEIGHT` 6000, `SLICE_HEIGHT` 1600, refus
  hors `localhost`), `navigateur.ts` (`DESKTOP` 1440 × 900, `IDLE_TIMEOUT` 10 s, `keepOnServer`),
  `index.ts` (iPhone 15 / iPhone SE, `scale: 'css'`), `src/lib/dev/local-accounts.ts`
  (`eleve01` puis `student`). Rien de faux dans la partie technique.

## Lot alertes-machine — `pratiques/alertes-machine.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-alertes-machine`, « prends la première » de David (première
  de `grep -L '^## En clair' docs/pratiques/*.md`). « En clair » : surveillance toutes les 5 min,
  prévient le plus souvent, n'agit seule que dans trois cas sûrs (serveur du dépôt principal,
  orphelins de test, ménage à 95 % de swap), RAS quotidien et worktrees en danger, exemple d'une
  alerte de swap ; gestes (David : la ligne du tableau, une phrase à une session, RAS absent =
  réinstaller ; Claude : `machine:bilan` d'abord, `--essai` avant de fermer) ; décisions (gel du
  2026-11-19, prévenir plutôt que fermer, ménage au bord du gel, ntfy sans rien de privé, rappel
  1 h / 1 jour, RAS même après alertes, worktrees en danger du 2026-11-20, historique 14 jours) ;
  améliorations (Mac gelé muet, sessions et navigateurs bloqués à la main, seuils de ce Mac, seuil
  de 10 vieilles sessions invisible).
- Pas de titre `## Utilisation` à ajouter : l'introduction n'a pas de bloc de commandes.
- Lien vers « Alerte par alerte » retiré au profit de « (sous « Détails techniques ») » : la
  section est dans le bloc replié, le lien ne menait à rien de visible.
- Capture : aucune (notification sur l'iPhone). Rendu vérifié par `pnpm voir
/dashboard/admin/docs/pratiques/alertes-machine --compte admin --ordi --chrome` : 0 erreur,
  « Détails techniques » replié.
- Confronté au code : `scripts/surveillance-machine.sh` (messages, `SEUIL_SWAP_POURCENT` 85,
  `SEUIL_MENAGE_SWAP` 95, `SURVEILLANCE_RAPPEL_MIN` 60, `RAPPEL_JOUR_MIN`, `SEUIL_SESSIONS_VIEILLES`
  10, historique 4 032 lignes = 14 jours, `SURVEILLANCE_HEURE_RAS` 9), `machine-commun.sh` (format
  « En tête » en Go), `menage-machine.sh` (20 % de CPU, 6 h, 5173 épargné). Rien de faux dans la
  partie technique.

## Lot pratiques-bdd — `pratiques/base-de-donnees.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-pratiques-bdd`, « go » de David sans choix : première de
  `grep -L '^## En clair' docs/pratiques/*.md`. « En clair » : base Postgres chez Supabase à
  Paris, migrations datées rejouables, règles d'accès (prof voit tout, élève le sien, école =
  frontière, visiteur rien), exemple supposé d'une colonne ajoutée ; gestes (Claude : question
  d'accès, test, `db:types`, `db:migrate` aux conditions ; David : trancher l'accès, « explique-moi
  cette migration », accord pour ce qui efface) ; décisions (Paris, pas de Dashboard, horodatage
  des 2026-10-13 et 2026-11-01, ajouter avant / retirer après, types depuis la branche et contrôle
  au `deploy:prod`, mono-professeur, `anon` sans droit depuis le 2026-10-01, tests authentifiés,
  `readAllRows` du 2026-11-04) ; améliorations (refus RLS muet, vieilles boucles, policies hors du
  contrôle des types, deux PR vertes = types faux).
- Pas de titre `## Utilisation` à ajouter : l'introduction n'a pas de bloc de commandes.
- Capture : aucune (pas d'écran). Rendu vérifié par `pnpm voir
/dashboard/admin/docs/pratiques/base-de-donnees --compte admin --ordi --chrome` : 0 erreur,
  « Détails techniques » replié.
- Confronté au code : `package.json` (CLI Supabase 2.120.0, scripts `db:*`), `supabase/config.toml`
  (`major_version = 17`, `max_rows = 1000`), 1 056 migrations dont la baseline, 619 archivées,
  733 tests d'intégration (« plus de 650 » reste vrai), `read-all-rows.ts`, `google-login.ts`,
  migration `20261001120000`. Rien de faux dans la partie technique.

## Lot commandes — `pratiques/commandes.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-commandes`, « go » de David sans choix : première de
  `grep -L '^## En clair' docs/pratiques/*.md`. « En clair » : une centaine de commandes rangées
  par usage, tour de rôle des gros process et de la base locale, exemple supposé de deux
  vérifications complètes simultanées ; gestes (David : mise en prod, maintenance, lien, retours,
  bilan de la nuit ; Claude : chercher ici, respecter les tours, port 5176+ en worktree) ;
  décisions (verrou du 2026-10-10, rapide/complète, mise en prod manuelle du 2026-10-10 et gel du
  quota du 2026-09-30, pas de `pnpm dev` dans le dépôt principal après le gel du 2026-11-19, port
  5173 du 2026-09-10, « oui » de `db:neuf`) ; améliorations (durées non remesurées, liste tenue à
  la main : `docs:check-refs` vérifie les commandes citées, rien ne vérifie qu'elles le sont
  toutes).
- Pas de bloc de commandes dans l'introduction ; l'encadré « Ports » qui la suivait passe sous un
  titre `## Ports`, donc dans « Détails techniques ».
- Capture : aucune (pas d'écran). Rendu vérifié par `pnpm voir
/dashboard/admin/docs/pratiques/commandes --compte admin --ordi --chrome` : 0 erreur,
  « Détails techniques » replié.
- Confronté au code : `package.json` (119 scripts ; manquent seulement des variantes citées en
  abrégé), `gros-process.sh` (exit 2, détenteur nommé), `garde-dev-depot-principal.sh` (gel du
  2026-11-19, 2,5 Go), `garde-commandes.py` (`--` devant le port, 5173, `kill:servers`),
  `db-neuf.sh` (« oui » / `--oui`), ADR 0021 (2026-10-10). Rien de faux dans la partie technique.

## Lot composants-ui — `pratiques/composants-ui.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-composants-ui`, « go » de David sans choix. « En clair » :
  briques communes de l'écran, exemple du « Retour aux séries » ; gestes (tous : mode sombre,
  taille du texte 75-150 % par 12,5 %, messages brefs 5 sur ordinateur / 1 au téléphone ; règles du
  bouton de retour selon la page, « Quitter », confirmations ; Claude : briques maison, destination
  dans l'adresse) ; décisions (`MySelect` du 2025-10-27 pour le rendu serveur, 44 px au toucher,
  `BackLink` du 2026-10-11 et sa garde, au-dessus du titre, rubriques éditoriales, croix « Fermer »
  et 44 px) ; amélioration : la règle 2 sans garde.
- **Écart inscrit : L228** — listes déroulantes et cases à cocher natives dans une quinzaine
  d'écrans hors `/dev` (tableau blanc, énigmes, import/export, Mode Test, messagerie,
  notifications, admin classes/questions/organisation, deck SRS, contenu exercices) ; l'accueil du
  prof était déjà dans V303. Preuve : un `grep` qui doit ne rien trouver.
- Capture : `composants-ui-bouton-retour.webp` (haut de `/dashboard/teacher/srs/decks/create`,
  prof, zone `main div.mb-6`, 6 Ko). Rendu vérifié par `pnpm voir
/dashboard/admin/docs/pratiques/composants-ui --compte admin --ordi --chrome` : 0 erreur,
  « Détails techniques » replié.
- Confronté au code : `MySelect`/`MyCheckbox` (44 px en `pointer: coarse`), `fontSize.svelte.ts`
  (0,75-1,5, pas 0,125), `AppToaster.svelte` (5 / 1), `BackLink.svelte` (`kind="quit"`), seul
  `history.back()` dans `+error.svelte`, 28 dossiers `ui/` comme listés. Rien de faux dans la
  partie technique.
- Vu en passant : « Creez », « gerez », « demineur » sans accents dans une dizaine de libellés du
  prof (dont « Nouvelle feuille ») ; inscrit au registre, V337.

## Lot corrections-redaction — `pratiques/corrections-redaction.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-corrections-redaction`, « go » de David sans choix : première de
  `grep -L '^## En clair' docs/pratiques/*.md`. « En clair » : correction écrite une fois pour le
  modèle, style (calcul aligné, prose à part), trois couleurs et leur rôle, exemple de `26 + 5`,
  outil qui rédige par familles ; gestes (élève : la couleur jamais seule ; David : retouche dans
  l'éditeur, feu vert avant `--publier` ; Claude : style, outil, feu vert) ; décisions (3 rôles du
  2026-09-29, noir et blanc, ADR 0042 du 2026-11-20 et ses 648 passages, mode A gardé le
  2026-09-30 car le moteur ignore le calcul réfléchi, domaine entier ≤ 20 000 sinon 5 000,
  publication tout ou rien) ; améliorations (deux styles et leurs déclencheurs, relancer l'outil
  pour un nouveau modèle R, pièges non rejoués).
- L'introduction (style et pièges) passe sous un titre `## Style maison`, donc dans « Détails
  techniques ».
- Capture : aucune (base locale sans modèle de question : aucune correction à l'écran). Rendu
  vérifié par `pnpm voir /dashboard/admin/docs/pratiques/corrections-redaction --compte admin
--ordi --chrome` : 0 erreur, « Détails techniques » replié.
- Confronté au code : `scripts/corrections/` (fichiers, lots, 6 scripts `corrections:*` de
  `package.json`), `colors.ts` (`primary` orange, bleu, vert), `sampling.ts` (20 000 / 5 000),
  `publish-gate.ts` (tout ou rien), `question-specs.ts` (`\textcolor`), ADR 0042, décision du
  2026-09-30 dans `archive/wip/corrections-strategies-progress.md`. Rien de faux dans la partie
  technique ; le nombre de 176 corrections relues reste non revérifié, comme la doc le dit.

## Lot couvrir-un-niveau — `pratiques/couvrir-un-niveau.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-couvrir-un-niveau`, enchaîné sans nouveau go. « En clair » :
  points du programme, modèle juste dans les limites du niveau, rangé et marqué ; modèles écrits en
  fichiers, brouillon, relecture, publication par David ; exemple supposé d'un point de 6e sans
  modèle ; gestes (David : phase 0, écritures en prod, relecture dans `/dev/modeles`, outils à
  trancher ; Claude : relevé, classes A-D, lots, migrations, comptage des verdicts, skill
  `couvrir-niveau`) ; décisions (ADR 0020, bornes, brouillon, `/dev/modeles` du 2026-11-20, tout
  ou rien, variations publiées ni retirées ni déplacées, outils inventés au CP, erreurs prévues et
  coup de pouce des 2026-11-21/22, automatismes ligne par ligne du 2026-11-30, chemin absolu
  après le 2026-11-29) ; améliorations (pièges par niveau non rejoués, page à cocher incomplète,
  anciens scripts de lot, anciens dossiers, chiffres du CP non revérifiés).
- L'introduction (encadré, but, chaîne de fabrication) reste en tête, donc dans « Détails
  techniques ».
- Capture : aucune (base locale sans modèle de question). Rendu vérifié par `pnpm voir
/dashboard/admin/docs/pratiques/couvrir-un-niveau --compte admin --ordi --chrome` : 0 erreur,
  « Détails techniques » replié.
- Confronté au code : `create-questions.ts` (brouillons, homonyme bloquant, `--malgre-homonyme`),
  `publier-lot.ts` (tout ou rien), page `/dev/modeles`, ADR 0020. Partie technique non relue
  ligne à ligne (737 lignes, `verifie: 2026-12-08`).

## Lot css-tokens — `pratiques/css-color-tokens.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-css-tokens`, enchaîné sans nouveau go. « En clair » : couleurs
  nommées dans `app.css`, clair et sombre ; nom faux = ligne jetée en silence ; exemple réel de la
  droite y = x du diagramme en escalier ; gestes (David : contrastes ; Claude : classes ou
  `var(--color-…)`, `.dark`, palette des 12 noms, mesure du rendu) ; décisions (un seul fichier,
  anciens noms supprimés le 2025-10-11 et dette soldée le 2026-10-04, D16/D17 du 2026-10-12, #684,
  4 couleurs × 2 traits, synonymes pour toujours, deux gardes) ; améliorations (élagage mesuré sur
  4.2.2 et non sur 4.3.5, cliquet devenu inutile, cas mixtes sans test).
- Capture : aucune (règles d'écriture du code). Rendu vérifié par `pnpm voir
/dashboard/admin/docs/pratiques/css-color-tokens --compte admin --ordi --chrome` : 0 erreur,
  « Détails techniques » replié.
- Confronté au code : `@custom-variant dark` (ligne 10 d'`app.css`), `@theme static`, teintes
  `#666666`/`#b25f00`, `ModeWatcher track defaultMode="system"`, 12 noms de `named-colors.ts`,
  baseline vide, job Lint de `quality.yml`, Tailwind 4.3.5 installé, aucun test du dépôt avec
  `mode-watcher-mode` (cas mixtes non rejoués).

## Lot enonces — `pratiques/enonces-redaction.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-enonces`, enchaîné sans nouveau go. « En clair » : énoncé au
  plus court, phrase à compléter, correction qui recopie l'énoncé ; exemples (image de 3 par f,
  « Calcule. » mise en commun, fiche en bloc de texte) ; gestes (David : règles et liste ; Claude :
  cinq règles, ce qui reste) ; garde (neuf refusé, en base averti) ; décisions (R2/R10 du
  2026-12-15, voix de Chiphre, 13 consignes, équations, affichage par support, reprise par lot) ;
  améliorations (528/4 052 à reprendre à l'étape 6, chantier à l'étape 3 ; éditeur du prof hors
  garde).
- Capture : aucune (base locale sans modèle de question). Rendu vérifié par `pnpm voir
/dashboard/admin/docs/pratiques/enonces-redaction --compte admin --ordi --chrome` : 0 erreur,
  « Détails techniques » replié ; l'introduction reste en tête, donc dans « Détails techniques ».
- Confronté au code : `COMMON_INSTRUCTIONS` (13), `statementStyleIssues` lu seulement par
  `scripts/create-questions.ts` (refus si `id === null`, avertissement sinon) ; état du chantier
  `corrections-modeles` lu dans son bloc « Reprendre ici » (étapes 1 à 3c mergées).

## Lot environnement — `pratiques/environnement-de-dev.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-environnement`, enchaîné sans nouveau go. « En clair » : carte
  Mac mini / GitHub / Vercel / Supabase ; trajet d'un changement en 4 étapes ; exemple supposé
  d'une correction fusionnée le matin, en ligne le soir ; gestes (David : mise en prod, alertes du
  Mac, `pnpm durees` ; Claude : verrous, ports, CI verte, prod en lecture seule) ; décisions (ADR
  0021 et ~45 constructions par jour, verrou unique car 4 à 6 Go par vérification, tsgo/CI
  classique, 3 jours d'âge minimal, CI allégée de novembre, pile de test à part du 2026-11-21,
  surveillance après le gel du 2026-11-19, `cdg1` et eu-west-3) ; améliorations (points hors
  dépôt non vérifiés, page longue qui recopie des outils ayant leur page, écarts
  `standard-version` et « guard 2/3 »).
- Capture : aucune (pas d'écran). Rendu vérifié par `pnpm voir
/dashboard/admin/docs/pratiques/environnement-de-dev --compte admin --ordi --chrome` : 0 erreur,
  « Détails techniques » replié ; l'encadré d'introduction reste en tête.
- Confronté au code : `vercel.json` (5 crons, `deploymentEnabled` sur `production` seule),
  `vite.config.ts` (`cdg1`), `dependabot.yml` (mensuel), `pnpm-workspace.yaml`
  (`minimumReleaseAge: 4320`), `.versionrc.json` (`standard-version`), `check-incremental.sh`
  (« guard 2 » et « guard 3 »), `gros-process.sh` (4 à 6 Go), contexte de l'ADR 0021. Partie
  technique non relue ligne à ligne (675 lignes, `verifie: 2026-12-08`).

## Lot evaluations-pratiques — `pratiques/evaluations.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-evaluations-pratiques`, enchaîné sans nouveau go. « En
  clair » : devoir sur table, sujets A et B, dossier du dépôt puis brouillon en prod ; exemple réel
  des probabilités conditionnelles de 1re spé ; gestes (David : relire les PDF, écrire en prod,
  barème et distribution ; Claude : dossier, calculs, `evaluation:verifier`, simulation) ;
  décisions (script commun, brouillon, pas de barème, anglais du 2026-12-07, tout ou rien,
  traduction jamais écrasée, aucun résultat commun) ; améliorations (script à part pour les
  évaluations tirées des modèles, sources perdues, aperçu et lettres-fonctions, titres français
  des PDF anglais).
- **Doc corrigée** : le tableau du § 5 oubliait `create-evaluation-second-degre-1spe.ts`
  (« Le parc aquatique », 2026-10-14, sources dans un dossier temporaire) et
  `create-evaluation-suites-1spe.ts` (2026-12-16, tirée des modèles, cadres de réponse) ;
  l'introduction disait que toutes les évaluations passent par le script commun. Les deux lignes
  sont ajoutées et l'introduction nuancée.
- Capture : aucune. Rendu vérifié par `pnpm voir /dashboard/admin/docs/pratiques/evaluations
--compte admin --ordi --chrome` : 0 erreur, « Détails techniques » replié.
- Confronté au code : `package.json` (3 commandes), `scripts/evaluations/` (`plan.ts` refuse le
  guillemet droit, `contenu.ts` `show_points: false`, `creer.ts` s'arrête hors prod), les cinq
  `scripts/create-evaluation-*.ts`, `data/evaluations/` (deux dossiers).

## Lot fiches-exercices — `pratiques/fiches-exercices.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-fiches-exercices`. « En clair » : fiche écrite hors de
  l'application, brouillon au nom de David ; trois genres (entraînement technique, applications,
  séries d'automatismes figées) ; exemple réel des fonctions affines de Seconde ; gestes (David :
  thème, contenu, écriture en prod, relecture et publication ; Claude : programme, conventions,
  agents, calculs, PDF, simulation, vérification depuis la base) ; décisions (hors de l'appli,
  brouillons, existants non modifiés, sections et illustrations du 2026-10-12, hors programme du
  2026-09-25, graine, Seconde et 1re du 2026-11-06, Opus, anglais, 1) a) i) du 2026-10-18, quatre
  couleurs du 2026-10-03, sources dans le dépôt) ; améliorations (pas de script commun comme pour
  les évaluations, sources perdues, thèmes restants).
- **Doc corrigée** : le tableau du § 1 disait « Automatismes : probabilités (1) » « à écrire en
  prod » (en base, `84b512df`, depuis le 2026-11-05 ; confronté à la prod en lecture seule) et
  oubliait « calcul algébrique (1) » `5210e1d7`, les quatre fiches d'automatismes de 2de entretenus
  en 1re (`9bd4bcc6`, `894f766e`, `f9608ee5`, `c9e0effd`) et
  `create-exercices-technique-second-degre.ts` ; le § 5 disait que le prof ne voit pas la cause
  d'un PDF en échec (affichée depuis V273, 2026-12-18 : retirée des améliorations).
- Écartée des améliorations : « fiches anciennes non rangées dans l'arbre » (reprise des
  catégories et notions du 2026-11-20 : pas sûr qu'il en reste).
- Capture : aucune. Rendu vérifié par `pnpm voir /dashboard/admin/docs/pratiques/fiches-exercices
--compte admin --ordi --chrome` : 0 erreur, « Détails techniques » replié.
- Confronté au code : `package.json` (`fiche:verifier`, `check:ubumark`, `question:specs`),
  `scripts/fiches/`, les 25 scripts cités (tous présents), `data/fiches/`, `PdfPreview.svelte`.

## Lot git-workflow — `pratiques/git-workflow.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-git-workflow`, enchaîné sans nouveau go. « En clair » : chemin
  d'un changement (worktree, PR, CI, fusion, mise en ligne sur demande de David), doc pure
  directe sur `main` ; exemple réel de #4335 (fusionnée, en attente de mise en ligne avec ~120
  changements) ; gestes (David : mise en ligne, réparation, confirmations ; Claude : PR fusionnées
  au vert, commit nommé, arrêt sur échec et ses quatre exceptions, tâche planifiée qui ne fusionne
  pas) ; décisions (PR du 2026-06-17, mise en ligne sur demande, doc directe, incidents des
  2026-10-13, 10-23/24, 11-01, ordre des migrations, aucune mention, noms interdits du
  2026-11-21) ; améliorations (règles de discipline seule, plancher du retour arrière non
  revérifié, durée de CI non remesurée).
- Doc juste : `package.json`, options de `deploy-prod.sh`, `garde-commandes.py` (refus cités),
  filtre `paths` de `quality.yml`, scripts des hooks ; seule retouche des fichiers couverts depuis
  le 2026-12-08 (7238f89a04, ports du hook) hors du sujet de la doc.
- Capture : aucune. Rendu vérifié par `pnpm voir /dashboard/admin/docs/pratiques/git-workflow
--compte admin --ordi --chrome` : 0 erreur, « Détails techniques » replié.

## Lot mesures-mac-mini — `pratiques/mesures-mac-mini.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-mesures-mac`. « En clair » : passage du portable 8 Go au
  Mac mini 24 Go, mesurer avant de lever les interdits ; exemple réel (`pnpm check` 82 s, swap 0,
  désormais permis) ; gestes (David décide règle par règle ; Claude remesure en trois temps,
  une grosse commande à la fois sous verrou) ; décisions (mesurer d'abord, grosses commandes une
  à la fois, deux contrôles déconseillés pour la limite de Node, `lint:fast` gardé pour sa
  durée, agents limités) ; améliorations (chiffres non remesurés depuis tsgo du 2026-10-10, pic
  total surestimé, commandes de l'époque).
- Doc juste : `gros-process.sh` (verrou `typecheck`, exit 2), plafond 4096 de
  `check-incremental.sh`, 8192 de `check` dans `package.json` ; durées actuelles prises dans
  `commandes.md`.
- Capture : aucune (pas d'écran).

## Lot notation-unites — `pratiques/notation-unites.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-notation-unites`, enchaîné sans nouveau go. « En clair » :
  grandeur entre crochets collée au nombre, exception de l'Atelier ; exemple (`{{eval:10[km]/1[h]}}`,
  refus longueur + durée) ; gestes (David auteur, Claude modèles, l'élève tape au clavier) ;
  décisions (unité déclarée, espace interdite du 2026-09-24, `kg/m.s`, `3[m]^2`, terme entier du
  2026-10-20, espaces entre chiffres, signe des températures, Atelier du 2026-10-11, `Ko`,
  pluriel du 2026-12-01, traduction avant affichage) ; améliorations (`/dev/champ-math`,
  `3[s^(-1)]`, `année`, `[[`).
- Doc juste : macro `\unit` propre de `/dev/champ-math` toujours là ; dernier changement de
  `src/lib/mathAST/units` le 2026-12-01 (pluriel, déjà dans la doc).
- Capture : aucune. Rendu vérifié par `pnpm voir` : 0 erreur, « En une ligne » rangée avec la
  technique.

## Lot observabilite — `pratiques/observabilite-erreurs-prod.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-observabilite`, enchaîné sans nouveau go. « En clair » :
  pannes silencieuses, trois filets (vérification du matin à 6 h UTC qui ouvre et referme son
  issue, table des erreurs, relevé Vercel à lire) ; exemple du classement des jeux (6 → 15
  septembre, `await parent()` manquant) ; gestes (David : tableau de bord Vercel, questions
  d'accès ; Claude : rituel après `db:migrate` et en début de session prod, tri, journal vide) ;
  décisions (journal vide du marché, jamais d'accès rendu à `anon`, rituel faute d'automatisation) ;
  améliorations (7 jours sans archive, rituel sans rappel, 12 pages non revérifiées, outils Vercel
  non remesurés).
- Doc juste : cron `0 6 * * *` et issue ouverte/refermée de `production-health.yml`, cron nocturne
  de `nightly-integration.yml`.
- Capture : aucune. Rendu vérifié par `pnpm voir` : 0 erreur.

## Lot restauration — `pratiques/procedure-restauration.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-restauration`, enchaîné sans nouveau go. « En clair » :
  sauvegarde qu'on sait restaurer, ancienne sauvegarde sans données, procédure à trois fichiers
  prouvée en local seulement ; exemple (deux fichiers → inscription sans profil, 21 échecs ; trois
  → 1 065 tests verts) ; gestes (David : les trois questions ouvertes de la doc, écriture prod ;
  Claude : pas d'usage prod avant « Reste à établir », tableau des tâches `pg_cron` à tenir) ;
  décisions (prouver la restauration, contrôle inverse, maintenance et tâches suspendues, dump
  jamais dans le dépôt) ; améliorations (jamais sur la prod, fichiers de Storage et configuration,
  sauvegardes Supabase non vérifiées, relevés prod du 2026-09-29).
- Les trois « Questions pour David » de la doc restent ouvertes (non reposées : hors du sujet du
  lot, signalées dans le compte rendu).
- Capture : aucune. Rendu vérifié par `pnpm voir` : 0 erreur.

## Lot registre-ecarts — `pratiques/registre-des-ecarts.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-registre-ecarts`, enchaîné sans nouveau go. « En clair » :
  une liste des défauts connus, une preuve par ligne (163 ouverts, 578 fermés le 2026-12-19) ;
  exemple V34 (test rouge tant que x + iy s'affiche iy + x, barré par la tâche de nuit) ; gestes
  (David : `/prendre-lot`, `pnpm ecarts lancer` jusqu'à 6 lots, écarts D et gestes de
  `verifications-manuelles.md` ; Claude : `ecarts ajouter` avant la fin de session, numéro jamais
  à la main, aucun écart dans une doc système) ; décisions (une liste, une preuve, « clos » =
  disparu pour les utilisateurs, barré jamais effacé, `ecarts-lots.md` à part) ; améliorations
  (preuves à la main, « Points non vérifiés » encore dans 12 docs système, commande verte à tort).
- Capture : aucune. Rendu vérifié par `pnpm voir` : 0 erreur.

## Lot rls — `pratiques/rls-echecs-silencieux.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-rls`, enchaîné sans nouveau go. « En clair » : un refus de
  la RLS rend « rien » au lieu d'une erreur ; exemple de l'amitié signalée que l'admin croyait
  supprimer (vérifié : `dashboard/admin/friendships/+page.server.ts` compte les lignes et rend
  403 sur zéro) ; gestes (David : question d'accès, et son miroir au retrait ; Claude : lire
  avant, compter les lignes écrites, colonnes protégées, fonctions `SECURITY DEFINER` gardées) ;
  décisions (zéro ligne pas neutre, chercher qui refait une garde, retrait aussi risqué qu'un
  ajout avec le cas `srs_cards`, garde-fou automatique) ; améliorations (colonnes sur trois
  tables seulement, aucune garde générale des lectures, durée du garde-fou non vérifiée).
- Capture : aucune. Rendu vérifié par `pnpm voir` : 0 erreur.

## Lot skills — `pratiques/skills-claude.md` (2026-12-19)

- Worktree `ubumaths-wt-doc-en-clair-skills`, enchaîné sans nouveau go. « En clair » : un skill
  = une marche à suivre pour Claude ; 16 dans le dépôt (tous présents dans la doc, vérifié contre
  `.claude/skills/`) + `llm-council` personnel ; exemple `/reprendre` ; gestes (David : taper le
  bon skill, « note-le dans le skill », écritures prod ; Claude : suivre le skill sans commande
  tapée, doc dans la même PR, skill vu à la session suivante) ; décisions (commandes retirées le
  2026-10-10, une porte par sorte de travail, modèles moins chers, prod à David) ; améliorations
  (ADR 0001 à 0010 reconstruites, `llm-council` hors dépôt).
- Capture : aucune. Rendu vérifié par `pnpm voir` : 0 erreur.

## Lot svelte-ts — `pratiques/svelte-typescript.md` (2026-12-20)

- Worktree `ubumaths-wt-doc-en-clair-svelte-ts`, enchaîné sans nouveau go. « En clair » :
  aide-mémoire de Claude pour le code des pages ; exemple de la recherche d'adresse perdue à
  l'envoi d'un formulaire (5 pages, relevé du 2026-11-20, `stayOnPage`) ; gestes (David : rien ;
  Claude : runes, pas de `any`, ordre du fichier, client de la requête, `enhance` du projet) ;
  décisions (une syntaxe, pas de client global, `enhance` maison, `pushState`/`replaceState`
  gardés) ; améliorations (4 points kit 3 non vérifiés, `invalidateAll` + `refreshAll` dans
  `cours/[classId]/+page.svelte` (vérifié), titre et liens aux noms anglais).
- Capture : aucune. Rendu vérifié par `pnpm voir` : 0 erreur.

## Lot nouveau-defi — `pratiques/nouveau-defi.md` (2026-12-20)

- Worktree `ubumaths-wt-doc-en-clair-nouveau-defi`, sur le go de David après `/reprendre`.
  Doc neuve (2026-12-19), absente de la page Documentation faute d'en-tête : revérifiée en
  entier contre le code (PR #4304 à #4338, `CHALLENGE_KINDS`, `ALLOWED_FENCES`, refus nommé,
  `ESSAIS_GRILLE = 300`, `RAYER_MIN_VALEURS = 5`, jamais 0, trait en diagonale, seuils 34 px,
  exclusion de la garde de complexité, `pnpm voir --petit`, verrou de `credit_daily_game_reward`,
  limite 20/min, export RGPD, fixture des fonctions definer), puis en-tête `couvre:` (4 fichiers)
  - `verifie: 2026-12-20`.
- « En clair » : marche à suivre pour ajouter un défi en quatre étapes ; exemple des Comptes ;
  gestes (David : choisir le défi, phases 0 dont les cinq questions de récréation, relecture,
  mises en prod ; Claude : ordre des étapes, cinq questions reposées, mesurer, téléphone,
  `CHALLENGE_KINDS` + test, victoire rejugée, deux revues) ; décisions (question puis jeu, ni
  jeux de classe ni Descente, pas d'aide, décor en récréation seulement, grille unique tirée
  d'une graine, classement au nombre de réussites dans l'école) ; améliorations (un seul essai,
  Épures hors de `CHALLENGE_KINDS` (vérifié), avancement de campagne dans le navigateur).
- Capture : 1 (`/games/comptes`, téléphone, sans compte) ; la grille elle-même demande un clic
  (aucune adresse ne l'ouvre), l'image montre la consigne et la campagne. Rendu vérifié par
  `pnpm voir` : 0 erreur.

## Lots tache-de-nuit, tests, warning-svelte, worktrees — `pratiques/` (2026-12-20)

- Worktree `ubumaths-wt-doc-en-clair-tache-de-nuit`, sur le go de David après `/reprendre`, un
  commit par doc. Lot nouveau-defi poussé sur `main` d'abord (attente de la fin d'un
  `deploy:prod`).
- `tache-de-nuit` : cinq étapes, bilan, tri du matin ; exemple des nuits mortes des 29-30
  novembre (WebKit à part depuis le 2026-12-05) ; décisions datées (une tâche, un script, pas de
  rejeu en prod, prévenir peu, tri sans seuil) ; améliorations (site construit, deux nuits
  mortes, décors datés). Vérifié contre `scripts/nuit/` (60 nuits, 5 000 / 20 000, lundi, 5190).
- `tests` : quatre sortes ; exemple du test d'accès sans compte connecté ; améliorations
  (couverture inerte, backlog, tests sautés). Compte d'intégration corrigé : ~650 → ~725.
- `warning-svelte` : trois sortes de mentions ; dette d'accessibilité ; comptes corrigés
  (~120 fichiers `state_referenced_locally`, `MySelect` sans nom 96 / 160).
- `worktrees` : copie par chantier, verrous du noyau ; `.claude` suivi : 34 fichiers.
- Capture : aucune. Rendu vérifié par `pnpm voir` (admin, ordi, Chrome) : 0 erreur pour les quatre.

## Sous-dossiers de systeme/ — recompte et forme (2026-12-20)

- Recompte du découpage (« le reste de `systeme/` ») : 45 docs des sous-dossiers sans « En clair »,
  toutes publiées sur la page Documentation : `mathast/` (7), `python/` (6), `geometrie/` (3),
  `programmes/` (28 dont 16 de bornes), `base-de-donnees-tables.md` (généré). Seul `conformite/`
  avait été fait.
- **Forme validée par David (2026-12-20)** :
  - `base-de-donnees-tables.md` : aucun « En clair » (régénéré par `pnpm db:types` ; le sien est
    dans `base-de-donnees.md`).
  - `mathast/`, `python/`, `geometrie/` : « En clair » complet (quatre parties) dans le `README`
    du dossier ; dans chaque autre doc, un « En clair » court (3-4 lignes : ce que la pièce fait
    pour David, renvoi au README).
  - `programmes/` : complet sur les docs lues comme prof (programmes par niveau, compétences,
    arbre des notions, transcriptions du BO) ; court sur chaque fichier de bornes et de générateurs.

## Lot mathast — `systeme/mathast/` (2026-12-20)

- Worktree `ubumaths-wt-doc-en-clair-mathast`. README : « En clair » complet (lire, calculer,
  juger, écrire ; correction valeur puis écriture, type d'erreur au prof, Atelier, modèles ;
  décisions ADR 0001/0015, 0006, 0007, 0012, 0024, 0032 ; améliorations : 35 écarts `mathAST`
  ouverts dont 15 visibles, Q29 `(eˣ)²`, bascule des modèles, conventions d'échec). Vérifié :
  `simplify/` absent, ADR et dates, message « Écris le nombre devant », panneau des types
  d'erreur (`EvaluationBreakdown`, `PointDetailsModal`).
- Courts : `convention-equivalence`, `panel-simplifications`, `pattern-matching`, `reciproque`,
  `structure-expression`, `tidy-spec`. Un « ci-dessous » d'« En clair » pointe dans les détails
  repliés : écrire « dans les détails techniques ».
- Capture : 1 (`/demo/structure`, ordinateur, sans compte). Rendu vérifié par `pnpm voir` (README
  et structure-expression, admin, ordi, Chrome) : 0 erreur.

## Lot python — `systeme/python/` (2026-12-20)

- Worktree `ubumaths-wt-doc-en-clair-python`. README complet : Playground (Serpentarium), Debug,
  bibliothèque (100 exemples), fichiers en ligne, Exercices Python, Notebooks (copie de l'élève) ;
  décisions (Pyodide, ADR 0010, un seul Python, paquets à la demande, copie du 2026-12-18 :
  avant, élève en lecture seule, V265) ; améliorations (L209 tests cachés lisibles, tentatives
  hors distribution, V316 « Non enregistré », Debug au clavier, modèles et PDF, pas d'écran
  d'assignation de fichier). Vocabulaire de l'écran : « Notebooks », « Exercices Python ».
- Courts : `architecture`, `components`, `executor-pattern`, `store`, `worker`. Bloc Python
  d'ubumark non relié à Pyodide (non vérifié) : pas cité.
- Capture : 1 (`/python`, ordinateur, sans compte ; `pnpm doc:captures systeme/python/README.md`,
  le nom court `python/README` est refusé). Rendu vérifié par `pnpm voir` : 0 erreur.

## Lot geometrie — `systeme/geometrie/` (2026-12-20)

- Worktree `ubumaths-wt-doc-en-clair-geometrie`. README complet : langage de figures (92
  instructions), bloc `figure`, figures dynamiques, constructions animées, figures du prof (menu
  « Figures », publiques lisibles sans compte), vue Géométrie de l'Atelier ; décisions (texte
  plutôt que dessin, SVG, exact d'abord, animation à part, ADR 0027, ADR 0004) ; améliorations
  (pas de création à la souris hors Atelier, pas de vérification de figure dans le moteur, deux
  fichiers énormes, aucun écart ouvert). Vérifié : pages d'aide géométrie non modifiables
  (`DslDemo`, figure manipulable), lecteur (étape précédente, vitesse).
- Courts : `constructions` (avec capture), `dsl-builtins`.
- Captures : 2 (`/demo/geometrie`, `/constructions`, ordinateur, sans compte). Rendu vérifié par
  `pnpm voir` (3 docs) : 0 erreur.

## Lot programmes — `systeme/programmes/` (2026-12-20)

- Worktree `ubumaths-wt-doc-en-clair-programmes`, branche `docs/doc-en-clair-programmes`, commit
  local non poussé. Faits : `arbre-des-notions` et `transcriptions-du-bo` (complets, capture
  `/dashboard/teacher/programme?grade=2&vue=texte`, compte prof) ; 11 fichiers de bornes et 5 intros
  de générateurs (courts ; les bornes n'ont pas d'en-tête : « En clair » avant le titre).
- **Constat 1** : aucune doc de `programmes/` n'a `verifie:` → non publiée (`isPublished`,
  `src/lib/server/doc-index.ts` : `systeme/` exige `verifie:`), `pnpm voir` rend 404. Le recompte
  du matin disait à tort « toutes publiées ». Les sous-dossiers déjà faits (`mathast/`, `python/`,
  `geometrie/`) ont `verifie:` et s'affichent.
- **Constat 2** : les 6 « programmes de suivi » (`2de`, `1re-spe`, `terminale-*`, `6e-programme-curriculum`)
  disent « ne fait plus foi » : ils ont amorcé l'ancienne génération (thème → objectif → point),
  dont les tables sont supprimées (CONTEXT.md, C5 étape 4).
- Choix restés à confirmer par David pour les transcriptions (tableaux du cycle 2, renvois
  d'illustration, 2de p. 5 et 9, titres techno) : ligne sortie des vérifications manuelles le
  2026-11-24 (84f27fc894), sans trace de réponse.
- Piège : un worktree créé sans `cp .env .env.local` fait échouer `pnpm dev` (`env_invalid`).
- **Décisions de David (2026-12-20)** : (1) revérifier `arbre-des-notions` et
  `transcriptions-du-bo` pour les publier (`verifie: 2026-12-20`), le reste de `programmes/` reste
  non publié avec son court ; (2) les 6 programmes de suivi archivés dans
  `docs/archive/programmes-de-suivi/` (README d'archive ; renvois mis à jour dans
  `correspondance-tspe-tcomp.md` et `data/fiches/continuite-tspe/CONVENTIONS.md` ; commentaires des
  migrations de seed laissés).
- Courts aussi : `cadre_evaluation_six_competences_mathematiques`, `college-competences`,
  `6e-competences` (remplacée par le référentiel collège), `correspondance-tspe-tcomp`.
- Revérification contre la prod (MCP lecture seule) : arbre 19 / 135 (+3 archivées) / 484 (+71) ✓ ;
  couverture remesurée (presque complète ; restent T_EXP 60/176, 1_TECHNO 115/143, T_TECHNO 73/92) ;
  **policies** : tags de modèles et d'exercices écrits par tout prof (`is_teacher_or_admin`), la doc
  disait admin seul / auteur → corrigée, question inscrite au registre (**D62**) ; tests et
  migrations cités présents ; vue BO (iframe, CSP `object-src 'none'`, `MarkdownRenderer`,
  `--color-curve-1`) ✓. Rendu des deux docs par `pnpm voir` : 0 erreur de console (seule requête en
  échec : le script d'analytique Vercel, bloqué en dev).
