---
rubrique: sous-le-capot
couvre:
  - src/routes/+layout.svelte
  - 'src/routes/(protected)/+layout.svelte'
  - 'src/routes/(protected)/dashboard/{admin,student,teacher}/*'
  - 'src/lib/components/{Header,EasyReadingToggle,Sidebar,InfoPanel,FlipCard,Wheel}.svelte'
  - src/lib/components/wheel-landing.ts
  - src/lib/navigation/public-nav-items.ts
  - 'src/lib/components/{skeleton,modals}/**'
  - 'src/lib/stores/{studentDashboardCache,teacherDashboardCache,selectedClass,selectedPeriod,activity,mobile,easyReading,modalStack}.svelte.ts'
  - 'src/lib/types/{student-cache,teacher-cache,cache-context}.ts'
  - src/lib/utils/cache-sync.ts
  - src/lib/utils/app-version.ts
  - src/lib/utils/barre-de-defilement-au-bord.ts
  - src/lib/utils/defilement-des-pages.ts
  - 'src/routes/(protected)/dashboard/teacher/{recherche,documents}/**'
verifie: 2026-12-08
---

# Ce qui entoure les pages, et les caches

> Revérifiée en entier le 2026-12-08 (`verifie:`). Une section mise à jour porte sa date (« _Vérifié le AAAA-MM-JJ._ »).

## En clair

### Ce que ça fait

La **coquille**, c'est tout ce qui entoure une page sans être la page : l'en-tête, la barre de
liens, les messages qui s'affichent un instant, les fenêtres qui s'ouvrent par-dessus. Elle
comprend aussi la **mémoire de l'onglet** qui évite de redemander au serveur, à chaque page, les
classes du prof ou les gidouilles de l'élève.

**Hors du tableau de bord** (accueil, outils, Shtam…), on voit :

- un **en-tête** : la gidouille et « Chiphre » (retour à l'accueil), l'avatar (vers le tableau de
  bord) ou le bouton « Connexion », et sur ordinateur la taille du texte, la Lecture facilitée, le
  thème clair ou sombre et le plein écran ;
- sur ordinateur, une **barre d'icônes à gauche**, en groupes séparés par un trait : Accueil ·
  Automaths, Jeux · Python, Blocs, Exercices Blocs · Calculatrice, Atelier, Chiffrement,
  Constructions, Glossaire, Tableau blanc · Shtam, Zygomatics. Python n'apparaît
  qu'à l'élève et au prof, Tableau blanc qu'au prof ; « Automaths » mène le prof et l'admin au
  catalogue. Le lien de la page ouverte est surligné. Sur téléphone, les mêmes liens sont dans un
  menu, avec le thème, la taille du texte, la Lecture facilitée et, connecté, « Mon cabinet » et
  « Déconnexion » ;
- sur l'accueil seulement, un **« ? » flottant** en bas à droite : à propos, démonstrations,
  données personnelles, conditions d'utilisation, éditeur, version.

<!-- capture: / format=ordi -->

![L'accueil sur ordinateur, sans compte : l'en-tête avec « Chiphre » et le bouton « Connexion », la barre d'icônes à gauche en groupes, et le « ? » en bas à droite](images/coquille-accueil.webp)

**Partout** : une barre fine en haut de l'écran pendant qu'une page se charge (hors tableau de
bord, la page est remplacée un instant par sa silhouette grise), les **messages** en haut à droite
(cinq au plus, un seul sur téléphone), et les **fenêtres empilées** (cartes VIP, bonus, Démineur) :
une fenêtre peut en ouvrir une autre, et la fermer ramène à la précédente.

**Dans le tableau de bord**, l'en-tête et la barre du tableau de bord remplacent ceux-là
([tableaux-de-bord-et-navigation.md](tableaux-de-bord-et-navigation.md)). La coquille y ajoute,
selon le compte :

- dans les pages de l'espace élève (pas sur l'accueil), le bandeau qui demande le consentement des
  parents quand il est requis et pas encore donné ; et, pour un élève de Seconde dont le
  consentement est requis et qui n'a pas encore répondu, la question de son âge (une fenêtre qu'il
  peut fermer : elle revient à la visite suivante) ;
- dans les pages d'administration, chez un prof qui a pris les droits d'administration, un bandeau
  ambre « Mode administration · expire dans… » avec « Quitter le mode admin ».

**La Lecture facilitée** (icône livre ouvert, à côté de la taille du texte) passe le texte des
pages en police Luciole, plus espacée (lettres, mots, lignes), formules comprises ; l'en-tête et
les menus ne changent pas. Éteinte par défaut, elle est retenue par le navigateur.

**La mémoire de l'onglet** garde, le temps d'une visite :

| Pour    | Ce qui est gardé                                                       | Relu au bout de        |
| ------- | ---------------------------------------------------------------------- | ---------------------- |
| l'élève | ses gidouilles, bonus et cartes VIP ; ses avertissements ; son Palotin | 10 minutes             |
| le prof | les élèves d'une classe                                                | 2 heures               |
| le prof | les récompenses et les avertissements des élèves d'une classe          | 10 minutes             |
| le prof | ses classes                                                            | 24 heures              |
| le prof | les périodes de l'année                                                | 1 heure (voir dessous) |

Un gain s'affiche **tout de suite**, sans attendre le serveur (une carte tirée, des gidouilles
dépensées) ; s'il échoue, les écrans des gidouilles et des cartes VIP reviennent en arrière. À
l'échéance, la mémoire relit toute seule ce qu'elle avait, sans vider l'écran ; seules les périodes
ne sont pas relues ainsi : elles reviennent au chargement suivant des données de la page. Rien n'est écrit sur l'appareil : fermer l'onglet ou
se déconnecter efface tout.

**La classe et la période choisies par le prof** sont, elles, retenues par le navigateur : en
revenant, il retrouve sa classe. Une classe supprimée est remplacée par la première de la liste ;
sans période retenue, c'est la période en cours.

**Un onglet resté ouvert pendant une mise en production** garde l'ancien code. Toutes les cinq
minutes, il regarde si une nouvelle version est sortie ; si oui, le prochain clic sur un lien (ou
Précédent / Suivant) recharge la page en entier, sur le nouveau code.

Deux pages du prof vivent aussi dans cette zone : la **recherche** (un mot de deux lettres au moins
ou un tag ; 50 résultats au plus), et la page des **documents du tuteur IA**. La **roue** qui tire
un élève au sort (accueil du prof, cartes VIP) en fait partie : deux élèves de même prénom y sont
départagés par le début du nom, une lettre si elle suffit, plus sinon (« Léa M. » et « Léa P. »,
mais « Léa Ma. » et « Léa Mo. »).

### Comment s'en servir

**Le visiteur et l'élève** naviguent par la barre de gauche (ordinateur) ou le menu (téléphone).
Au clavier, le premier Tab fait apparaître « Aller au contenu », qui saute l'en-tête et la barre.
Les fenêtres se ferment par Échap ou un clic à côté (sauf le tirage de cartes VIP, pendant son
animation) ; au
clavier, Tab reste dans la fenêtre ouverte. Une **barre de défilement** apparaît au bord droit dès
que la souris s'en approche : l'élève qui ne sait pas faire défiler à deux doigts peut la tirer.

**Le prof** choisit sa classe et sa période une fois ; elles le suivent de page en page et d'une
visite à l'autre sur le même navigateur. Après avoir ajouté une classe, il la voit aussitôt. Il
cherche dans ses ressources par la page Recherche (loupe de sa barre ; mots, types, tags).

**L'admin** arrive sur une page d'accueil de la section qui l'invite à choisir dans le menu. Un
prof qui prend les droits d'administration voit le compte à rebours de son bandeau ; un vrai compte
admin n'a pas de bandeau.

**David** n'a rien à régler. Après un `pnpm deploy:prod`, les onglets ouverts passent d'eux-mêmes
au nouveau code au clic suivant, au plus tard cinq minutes après.

**Claude** ajoute un lien public dans **une seule liste**, lue à la fois par la barre de gauche et
par le menu du téléphone ; jamais dans l'un des deux seulement.

### Les décisions et pourquoi

- **Deux en-têtes, pas un** : hors tableau de bord, la coquille publique ; dedans, celle du tableau
  de bord, qui a ses propres liens par rôle. Une seule liste de liens publics pour l'ordinateur et
  le téléphone, pour qu'ils ne divergent plus.
- **La mémoire de l'onglet ne s'écrit jamais sur l'appareil** : un ordinateur partagé en classe ne
  garde rien d'un élève, et un autre compte sur le même onglet repart d'une mémoire vide (la
  déconnexion recharge la page).
- **Un échec de lecture n'est jamais gardé** : réseau coupé, l'écran montre la dernière valeur
  connue, et la lecture suivante redemande au serveur ; une liste vide par erreur n'efface pas les
  classes du prof.
- **Relecture toute seule à l'échéance** (suivie par David le 2026-11-28, étendue ensuite au Palotin
  et à la mémoire du prof) : avant, une donnée trop vieille disparaissait de l'écran au premier
  recalcul. Un onglet caché ne relit rien ; il rattrape en revenant au premier plan.
- **Un gain affiché tout de suite repart pour une durée pleine** : sinon il s'effaçait à l'échéance
  de l'ancienne lecture, faite avant le gain.
- **Barre de défilement au bord, pas permanente** (choix de David, 2026-12-02) : la barre de macOS
  n'apparaît qu'en défilant, et une élève restait bloquée sur une carte agrandie.
- **Fenêtres empilées accessibles au clavier et au lecteur d'écran** : le clavier entre dans la
  fenêtre, n'en sort pas, et revient à la carte touchée à la fermeture ; le reste de la page est
  rendu muet pendant ce temps.
- **Rechargement au clic suivant après une mise en production, jamais en pleine action** (cas réel
  du 2026-11-11 : une page plantait sur un onglet d'avant la mise en prod) : ni un envoi de
  formulaire ni un passage commandé par la page ne rechargent, pour ne pas couper un élève au
  milieu d'un exercice.
- **La partie du prof refuse l'admin** : un compte admin n'entre pas dans les pages du prof, même
  si une page semble l'autoriser.

### Ce qu'on pourrait améliorer

- **La page des documents du tuteur IA** s'intitule « Documents RAG » (mot technique) et aucun
  lien n'y mène : on n'y arrive que par son adresse. David a choisi de la laisser ainsi tant que le
  tuteur est suspendu (2026-11-24).
- **La case « Joker »** de la roue (elle complète un nombre impair d'élèves ; si elle sort,
  personne n'est désigné) existe, mais aucune page ne l'allume.
- **Deux sortes de fenêtres** coexistent : la pile (cartes VIP, bonus, Démineur) et les fenêtres
  ordinaires du reste de l'appli, qui ne se comportent pas tout à fait pareil au clavier.
- **La barre de défilement au bord** n'a pas été vérifiée sous Firefox, qui ne lit pas ces règles.
- **La Lecture facilitée** : le test qui la vérifie à l'écran est rouge (le bouton n'est pas trouvé),
  à regarder.

## À quoi ça sert

Tout ce qui entoure une page sans être la page :

- le **layout racine** (`src/routes/+layout.svelte`) : lien d'évitement, toasts, pile de modales,
  barre de chargement, en-tête et barre latérale **publics** ;
- le layout du groupe `(protected)` et les **layouts par rôle** sous `/dashboard/{admin,student,teacher}` ;
- les **caches des tableaux de bord** (élève, prof), remplis par ces layouts et lus par les pages ;
- les stores transverses : classe et période choisies, pile de modales, taille d'écran, compteurs.

Déjà documenté ailleurs, et seulement cité ici :

- en-tête, barre latérale et zone de contenu **du tableau de bord**, accueils :
  [tableaux-de-bord-et-navigation.md](tableaux-de-bord-et-navigation.md) ;
- `load` racine, client Supabase, contrainte TDZ de Safari, motif optimiste :
  [architecture-generale.md](architecture-generale.md) ;
- gardes `(protected)/+layout.server.ts` et `dashboard/admin/+layout.server.ts`, élévation admin :
  [auth.md](auth.md) ;
- notifications, présence, realtime du layout du tableau de bord : [realtime.md](realtime.md) ;
- page d'erreur (toute erreur levée par ces layouts y arrive) : [page-erreur.md](page-erreur.md) ;
- Palotin (quiz, widget) : [buddy-palotins.md](buddy-palotins.md) ; bandeau de consentement :
  [conformite/consentement-parental.md](conformite/consentement-parental.md).

_Vérifié le 2026-12-08._

## Ce que voit l'utilisateur

**Hors tableau de bord** (accueil, outils publics, `/shtam`…) :

- au premier Tab, un lien « Aller au contenu », caché hors focus, qui mène au `<main>` ;
- un en-tête (`Header`) : gidouille et « Chiphre » (lien vers `/`), « Un souci ? » pour un compte
  connecté (signaler un problème, [surveillance-des-erreurs.md](surveillance-des-erreurs.md) ; son panneau est posé
  par le layout racine, chargé pour un compte connecté seulement), avatar (lien vers
  `/dashboard`) ou bouton « Connexion » (contour dans la couleur d'accent, pas de rouge : le rouge
  est pour les erreurs et les suppressions), et sur ordinateur taille du texte, « Lecture
  facilitée », thème, plein écran. Un trait fin le sépare de la page, sans ombre ;
- sur ordinateur (`md` et plus), une barre d'icônes à gauche (`Sidebar`), en groupes séparés par
  un trait (`section` de chaque lien, `groupNavItems`) : Accueil | Automaths, Jeux | Python (élève,
  prof), Blocs, Exercices Blocs | Calculatrice, Atelier, Chiffrement, Constructions, Glossaire, Tableau blanc (prof) |
  Shtam, Zygomatics. Libellés sur une ligne, survol sans agrandissement de l'icône. Sur une fenêtre trop basse, cette barre défile seule (`overflow-y-auto`) :
  si elle débordait, le cadre `overflow-hidden` qui la porte défilerait tout seul au focus d'un
  champ et la page resterait décalée (V228) ;
- sur mobile, le menu ouvre un tiroir (`Sheet`) avec les mêmes liens et les mêmes traits, le thème, la taille du
  texte et, connecté, « Mon cabinet » et « Déconnexion » ;
- sur `/` seulement, le bouton « Infos et confidentialité » : une icône « ? » seule, flottante en
  bas à droite, sans bande de pied de page (`InfoPanel`, règle
  `showsInfoButton` de `src/lib/utils/footer.ts`) : à propos, démonstrations (`/demo`), données
  personnelles, CGU, éditeur,
  copyright, version.

**Partout** : une barre fine en haut de l'écran pendant une navigation, les toasts en haut à
droite (cinq visibles au plus ; une seule, la plus récente, au téléphone : `AppToaster`), et les modales de la pile (cartes VIP, historiques, Démineur).

**Dans le tableau de bord** : l'en-tête et la barre latérale du tableau de bord remplacent ceux du
layout racine. En plus, selon le rôle :

- **élève** : bandeau de consentement si besoin, question d'âge (élèves de 2nde) ; le Palotin
  (quiz, maison, écusson, passages) est monté par le layout racine, `PalotinPresence`
  ([buddy-palotins.md](buddy-palotins.md#maison-et-passages-2026-11-11)) ;
- **admin par élévation** (un prof qui a élevé ses droits) : bandeau ambre collant « Mode
  administration · expire dans mm:ss » et bouton « Quitter le mode admin ». Un vrai compte admin
  n'a pas de bandeau ;
- `/dashboard/admin` : une page d'index minimale (« Sélectionnez une section dans le menu… »).

_Vérifié le 2026-12-08._

### Réglage « Lecture facilitée »

Interrupteur (`EasyReadingToggle`, icône livre ouvert) à côté de la taille du texte : en-tête,
layout du tableau de bord, tiroir mobile, menu mobile de l'en-tête, page profil. Visible par tous,
éteint par défaut, gardé dans le navigateur sous `easyReading` (`easyReading.svelte.ts`).
Allumé : classe `lecture-facilitee` sur `<html>`, et `app.css` passe le texte de `<main>` en
Luciole (titres et `.exercise-content` compris), lettres +0,02 em, mots +0,08 em, lignes 1,75 rem
× taille du texte ; l'en-tête et les menus gardent Inter. Les formules passent au jeu Luciole Math
(`switchMathFonts('luciole')`, cf. [utilitaires-et-demos.md](utilitaires-et-demos.md)). Police
absente → repli sur Inter. Crédit des polices : section « Polices » de `/a-propos`.
Les lignes plus espacées valent aussi pour les `p` / `li` du tableau de bord qui portent une
classe `text-xs` à `text-xl` (leurs règles `.dashboard-content .text-*` l'emportaient) : même
facteur 7/6. Un petit script inline de `app.html` pose la classe avant le premier affichage
(pas de passage Inter → Luciole au chargement) ; les formules basculent quand le store démarre.

_Vérifié le 2026-12-08._

## Comment c'est construit

_Vérifié le 2026-12-08._

### Les layouts, de haut en bas

| Fichier                                          | Ce qu'il fait                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| ------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `src/routes/+layout.svelte`                      | CSS globales, analytics Vercel (import dynamique, échec silencieux sous Brave ; `beforeSend` masque le jeton des adresses `/carnet/…`, `src/lib/utils/analytics-redact.ts`), `ModeWatcher`, `AppToaster`, `ModalStackRenderer`, `MathKeyboardClose` (bouton « Fermer le clavier » au-dessus du clavier MathLive, voir [questions.md](questions.md)), catalogue des cartes VIP (`initializeTemplates`), niveau du lecteur pour les mots cliquables (`provideReaderGrade`, voir [dictionnaire.md](dictionnaire.md)), Palotin de l'élève connecté (`PalotinPresence`, import dynamique, monté **après** la page pour passer devant le calque de la séance plein écran, voir [buddy-palotins.md](buddy-palotins.md#maison-et-passages-2026-11-11)), route de la page affichée notée pour les mesures de performance (`afterNavigate` → `noteWebVitalsRoute`, identifiant de route et jamais l'adresse) et chronomètre des changements de page (`beforeNavigate` → `noteNavigationStart`, `afterNavigate` → `noteNavigationEnd`, mesure `NAV`), voir [surveillance-des-erreurs.md](surveillance-des-erreurs.md), bouton « Signaler » (`SignalerButton`, serveur de dev seulement, absent du build). |
| `src/routes/(protected)/+layout.svelte`          | Aucun habillage. Monte `PomodoroEffects` (sonnerie et annonce des changements de phase du pomodoro) pour tout utilisateur connecté. Remplit le magasin `consent` (boutons grisés sans consentement parental) à partir de `data.consentStatus`, pour toutes les pages protégées.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `dashboard/+layout.svelte`                       | Habillage du tableau de bord : [tableaux-de-bord-et-navigation.md](tableaux-de-bord-et-navigation.md).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `dashboard/student/+layout.server.ts`            | Refuse tout autre rôle que `student` (403). Lit les récompenses (`gidouilles`, `bonus`, `vip_cards`) et le Palotin (pour le cache). La Constance perdue et le retour à fêter sont lus après l'affichage par `GET /api/student/buddy/presence`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `dashboard/student/+layout.svelte`               | Remplit le cache élève au montage ; consentement, question d'âge.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `dashboard/teacher/+layout.server.ts`            | Refuse tout autre rôle que `teacher`, **admin compris** (403). Lit les classes (`getTeacherClassesWithCounts`) et les périodes de l'année active.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `dashboard/teacher/+layout.svelte`               | Remplit le cache prof au montage, choisit une classe et une période par défaut, précharge élèves, récompenses et avertissements de la classe choisie.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `dashboard/admin/+layout.server.ts`              | Garde de la section : [auth.md § Élévation admin](auth.md#élévation-admin).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `dashboard/admin/+layout.svelte`, `+page.svelte` | Bandeau d'élévation et index de la section.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |

Un échec de lecture dans les deux `load` élève et prof n'interrompt pas la page : il est journalisé
et remplacé par une valeur vide (classes `[]` côté prof ; côté élève, récompenses `null` et Palotin `undefined`, qui ne sont pas versés au cache). Côté prof, le
`load` rend en plus `classesLoaded` (vrai seulement si la lecture des classes a réussi) : des
classes `[]` après un échec ne purgent pas le cache et ne vident pas la classe retenue.

_Vérifié le 2026-12-08._

### Un en-tête et une barre latérale publics, pas ceux du tableau de bord

Le layout racine teste `page.url.pathname.startsWith('/dashboard')` (`isDashboardRoute`). Hors
tableau de bord, il rend `Header` et `Sidebar`, son `<main>` défile et porte l'ancre
`contenu-principal`. Sous `/dashboard`, il ne rend ni l'un ni l'autre, cède l'ancre au `<main>` du
layout du tableau de bord et ne masque plus la page pendant une navigation : c'est ce layout-là qui
pose son propre squelette.

**Barre de défilement au bord droit.** Les deux `<main>` qui défilent (racine et tableau de bord)
portent l'attache `barreAuBord` (`#lib/utils/barre-de-defilement-au-bord.ts`). Souris ou trackpad
seulement (`@media (hover: hover) and (pointer: fine)` dans `app.css`) : leur barre est invisible et
se montre quand le curseur arrive dans les 24 px du bord droit (on peut alors la tirer) ou pendant un
défilement, puis se cache 1 s après. Pourquoi : la barre superposée de macOS n'apparaît qu'en
défilant, et une élève qui ne sait pas défiler à deux doigts restait bloquée sur une carte agrandie.
Pas de barre permanente (choix de David, 2026-12-02). Les règles visent `[data-barre-au-bord]`, que
pose l'attache : un élément sans elle garde la barre du système. Firefox n'est pas concerné (il ne
lit pas `::-webkit-scrollbar`, non vérifié le 2026-12-08) ; aucun `scrollbar-color` / `scrollbar-width` sur ces `<main>`, sinon
Chrome ignore ces règles.

**Où s'ouvre une page.** Le site défile dans ces deux `<main>`, pas dans la fenêtre, la seule que
SvelteKit remet en haut et mémorise. Le layout racine appelle donc `gererLeDefilementDesPages`
(`#lib/utils/defilement-des-pages.ts`, décision de David du 2026-12-27) :

- une page neuve, ou la page suivante d'une liste (seul `page` change dans l'adresse), s'ouvre en haut ;
- « Précédent » et « Suivant » du navigateur retrouvent la page là où on l'avait laissée (`snapshot`
  de `$app/navigation`, une position par entrée de l'historique), un rechargement aussi ; si une liste arrive après
  l'affichage, la position est rendue quand la page est assez haute (5 s au plus, un geste arrête) ;
- un filtre ou un onglet qui change l'adresse sans changer de page ne fait rien bouger ;
- un lien vers une ancre présente dans la page y mène ; « Précédent » après une ancre de la **même**
  page ne ramène pas à la position d'avant (SvelteKit ne garde alors que celle de la fenêtre).

`BackLink` est un lien ordinaire : il ouvre la page parente en haut. Une liste qui charge sa page
suivante par `fetch` appelle `remonterEnHaut` elle-même (banque d'exercices, documents) ; un tableau paginé au milieu d'une page
(modération, signalements) reste en place. ⚠️ Réécrire l'adresse à
la main se fait avec `history.replaceState(history.state, …)`, jamais `{}` : sans les repères que
SvelteKit y range, « Précédent » change l'adresse sans changer la page.

_Vérifié le 2026-12-27._

Les liens publics vivent dans une seule liste, `#lib/navigation/public-nav-items.ts` : `Sidebar`
(barre, grand écran) et le tiroir mobile de `Header` la lisent toutes les deux. Un lien s'ajoute
là, jamais dans un des deux composants. Le lien surligné suit la même règle des deux côtés,
`isNavItemActive` du même fichier : l'adresse du lien, ou une adresse qui commence par elle + `/`
(un article du Shtam surligne « Le Shtam ») ; « Accueil » seulement sur `/`. Quand un lien plus
précis de la même liste correspond aussi, lui seul est surligné (`autres`, les adresses du menu :
sous `/blocs/exercices`, « Exercices Blocs » et pas « Blocs »). Les liens réservés
(`roles`) et l'adresse propre à un rôle (`hrefByRole` : « Automaths » mène le prof et l'admin au
catalogue, l'élève et le visiteur au travail libre) passent par `navItemsForRole`. « Calculatrice » (`/calculatrice`) est ouverte à tous, comme l'Atelier.

Le lien « Aller au contenu » (`+layout.svelte`, WCAG 2.4.1) est le premier élément
focusable. Il est caché par une translation (`-translate-y-[200%]`, `focus:translate-y-0`), pas
par `sr-only focus:not-sr-only` : choix fait quand `app.css` redéfinissait `.sr-only` hors couche,
ce qui annulait les variantes Tailwind. Ce doublon est retiré (écart V29) : `sr-only sm:not-sr-only`
affiche bien les libellés sur grand écran (`src/lib/__tests__/sr-only-variantes.svelte.test.ts`).
Test du lien : `src/lib/__tests__/accessibilite-k19.test.ts`.

Pendant une navigation hors tableau de bord, la page passe à `opacity-0` et un squelette la
recouvre, choisi par `getSkeletonType` (`src/lib/utils/skeleton-detector.ts`) : `SkeletonDashboard`,
`SkeletonList`, `SkeletonForm` ou `SkeletonPage`.

_Vérifié le 2026-12-08._

### Les caches de tableau de bord

Deux singletons en mémoire, un par rôle :

| Cache                                    | Entrées et durée de vie                                                                                 | Clé                                       |
| ---------------------------------------- | ------------------------------------------------------------------------------------------------------- | ----------------------------------------- |
| `studentCache` (`studentDashboardCache`) | récompenses (10 min), avertissements (10 min), Palotin (10 min)                                         | unique, sauf avertissements : `periodId`  |
| `teacherCache` (`teacherDashboardCache`) | élèves d'une classe (2 h), récompenses (10 min), avertissements (10 min), classe (24 h), périodes (1 h) | `classId`, `classId:periodId`, `schoolId` |

Les types sont dans `src/lib/types/student-cache.ts` et `teacher-cache.ts`. Ils vivent en mémoire de
l'onglet, rien dans `localStorage`. Les entrées sont des `$state` ou des `SvelteMap` : une page qui
les lit dans un `$derived` se met à jour quand le cache change.

**Remplissage**, trois voies :

1. **Hydratation par le layout**, dans un `$effect` qui se rejoue quand les données du layout
   sont relues (`refreshAll()` après une action de formulaire) : `hydrateRewards`, `hydrateBuddy`
   (élève, `student/+layout.svelte`) ; `hydrateAllClasses`, `setPeriods` (prof,
   `teacher/+layout.svelte`). Seule une donnée **neuve** (autre référence que la dernière versée)
   est réécrite : `data` change aussi quand un layout parent est relu, et réécrire l'ancienne
   lecture effacerait les mises à jour optimistes faites depuis. Test :
   `src/lib/components/__tests__/ecarts-coquille.svelte.test.ts` (« une classe ajoutée »). D'autres
   pages hydratent aussi : `TeacherDashboard` (classes lues dans `/api/teacher/classes` et périodes
   dans `/api/teacher/periods` si le cache est vide), `teacher/classes` (classes), `PalotinPresence`,
   `PalotinQuiz`, `ChangePalotinModal` et `buddy-gain.ts` (Palotin).
2. **Lecture paresseuse** : `getRewards()`, `getWarnings(periodId)`, `getStudentBasic(classId)`,
   `getStudentRewards(classId)`, `getStudentWarnings(classId, periodId)` rendent l'entrée si elle a
   moins que son TTL, sinon appellent l'API (`/api/student/*`, `/api/classes/[id]/{students,gidouilles,warnings}`)
   et la stockent. Le layout prof les déclenche dans deux `$effect`, à chaque changement de classe
   ou de période choisie (`teacher/+layout.svelte`).

   **Un échec de lecture n'est jamais stocké** (réseau coupé, réponse HTTP en erreur). Les
   `fetch*` privés rendent alors `null` ; le getter rend la dernière valeur en cache si elle existe,
   **même expirée**, sinon la valeur vide (`[]`, `SvelteMap` vide, 0 gidouille), sans
   écrire le cache ni rafraîchir l'horodatage : l'accès suivant relit l'API. Une réponse réussie
   mais vide (0 gidouille, classe sans élève) est stockée normalement. Tests :
   `src/lib/stores/__tests__/teacherDashboardCache.test.ts` (« Échec réseau : jamais stocké ») et
   `studentDashboardCache-echecs.test.ts`.

3. **Mise à jour optimiste** : `update{Gidouilles,Bonus,VipCards,Warnings}Optimistic`,
   `updateBuddyXpOptimistic`, `updateBuddyConstanceOptimistic` (semaine et jours travaillés de la
   Constance Royale). Celles des récompenses (`update{Gidouilles,Bonus,VipCards}Optimistic`,
   `addVipCardOptimistic`) font repartir l'échéance de l'entrée (`fetchedAt` à maintenant) : sinon
   le gain disparaîtrait avec l'ancienne lecture. Chez le prof, c'est l'entrée de toute la classe
   qui repart. Les autres gardent leur horodatage. Test :
   `src/lib/stores/__tests__/cache-optimiste-echeance.test.ts`.

**Lecture synchrone** pour l'affichage : `get*Sync()` (élèves, récompenses, avertissements,
classes, Palotin) rend la **dernière valeur connue**, même arrivée à échéance (`null` ou `[]`
seulement si rien n'a été lu) ; `hasStudentsCached(classId)` est vrai dès qu'une liste a été lue.
`getRewardsMapReactive(classId)` rend la `SvelteMap` de même. Seules les périodes
(`getPeriodsSync`) rendent encore `null` passé leur heure.

**Relecture à l'échéance (les deux caches)** : à la fin de sa durée de vie, une entrée déjà lue
est relue toute seule : chez l'élève, récompenses, avertissements et Palotin
(`GET /api/student/buddy`, `src/lib/utils/student-buddy-fetch.ts`) ; chez le prof, élèves,
récompenses, avertissements et classes (`GET /api/teacher/classes`, puis `hydrateAllClasses`) (`armRefresh`, une minuterie par entrée, réarmée à
chaque écriture). L'écran garde l'ancienne valeur jusqu'à l'arrivée de la nouvelle ; une relecture
en échec ne touche pas au cache et réessaie une minute plus tard. Une relecture dont l'entrée a
changé pendant qu'elle était en route (gain optimiste, hydratation, lecture refaite) est jetée. Un onglet caché ne relit pas : il relit, au retour sur l'onglet
(`visibilitychange`), les entrées arrivées à échéance pendant l'absence. Une invalidation annule la
relecture programmée. Navigateur seulement. Comportement suivi par David le 2026-11-28 (écart L43),
étendu au Palotin et au cache prof (écart L141). Tests :
`src/lib/stores/__tests__/studentDashboardCache-relecture.svelte.test.ts`,
`teacherDashboardCache-relecture.svelte.test.ts`.

**Purge des classes** : `hydrateAllClasses(classes)` reçoit la liste **complète** des classes du
prof et retire du cache celles qui n'y sont plus (supprimées, désactivées) ; une liste vide vide le
cache des classes. Le layout prof ne l'appelle que si `classesLoaded` ; `TeacherDashboard` après une
lecture réussie de `/api/teacher/classes`.

**Invalidation** : `invalidate*()` vide une entrée ; la lecture suivante relit l'API. Appels réels :
`invalidateRewards` après une action sur les cartes VIP ou au marché (`marketplace.svelte.ts`,
`StudentVipCardsModal`, `VipCardUseDialog`, `marketplace/trade/[id]`). Aucun autre
`invalidate*` (`invalidateAll`, `invalidateClass`, `invalidatePeriods`…) n'est appelé.

**Ce qui vide vraiment un cache, c'est le rechargement de la page.** La déconnexion soumet un vrai
formulaire `POST /auth/logout` (`submitLogoutForm`, `src/lib/utils/auth.ts`) et la bascule du mode
test fait `window.location.reload()` (`TestModeToggle.svelte`) : les deux repartent d'un module neuf,
donc d'un cache vide. Un autre compte sur le même onglet ne voit pas le cache du précédent.

_Vérifié le 2026-12-08._

### `cache-sync` : un composant partagé entre élève et prof

Un même composant (tirage, échange, boutique de cartes VIP ; inventaire ; énigme) peut agir pour
l'élève ou pour le prof sur un élève. Il reçoit un `CacheContext`
(`src/lib/types/cache-context.ts`) : `{ type: 'student' }` ou `{ type: 'teacher', classId, studentId }`.
`src/lib/utils/cache-sync.ts` aiguille vers le bon cache : `syncVipCards`, `syncGidouilles`,
`rollbackGidouilles` (le même delta, de signe opposé). Utilisateurs : `VipCardActivationButton`,
`StudentVipCardsModal`, `VipCardShopSection`, `VipCardDrawModal`, `VipCardExchangeModal`,
`VipCardChooseModal`, `AvatarShopSection`, `ChatterieDecorer`, `student/riddles/[id]`, `student/inventory`. Test : `src/lib/utils/__tests__/cache-sync.test.ts`.

_Vérifié le 2026-12-08._

### Classe et période choisies (prof)

`selectedClass.svelte.ts` et `selectedPeriod.svelte.ts` : un identifiant en `$state`, recopié dans
`localStorage` (`teacher_selected_class_id`, `teacher_selected_period_id`) et relu au premier
appel. Le layout prof choisit la **période en cours** si aucune n'est retenue. Pour la classe, il
appelle `reconcileSelectedClass(ids)` à chaque liste neuve quand `classesLoaded` : un identifiant retenu
qui figure dans la liste est gardé ; sinon (aucun, ou classe supprimée) il est remplacé par la
**première classe**, ou vidé (`localStorage` compris) si le prof n'en a aucune. Cet effet est
déclaré avant les `$effect` de préchargement : la correction a lieu avant qu'ils lisent la classe.
Test : `src/lib/stores/__tests__/selectedClass-verification.test.ts`. `TeacherDashboard` (page
`/dashboard`, hors layout prof) fait de même après une lecture réussie de `/api/teacher/classes`,
et recopie la classe corrigée dans sa copie locale (celle du sélecteur).

_Vérifié le 2026-12-08._

### La pile de modales

`modalStack` (`src/lib/stores/modalStack.svelte.ts`) empile des `{ component, props, onReturn,
canDismiss }`. `ModalStackRenderer`, monté une fois dans le layout racine, n'affiche que le sommet,
avec un fond cliquable et un `z-index` de `1000 + profondeur`. Clic sur le fond ou Échap : `pop()`,
sauf si `canDismiss === false`. `pop()` appelle l'`onReturn` de la modale retirée. Le renderer
garde une copie du sommet (`modalSnapshot`) pour que le fondu de sortie ait encore un composant à
rendre.

Clavier et lecteur d'écran (écart V73) : à l'ouverture, le renderer retient l'élément qui avait le
clavier, met le clavier sur le premier élément focusable de la fenêtre, fait tourner Tab et Maj+Tab
dedans, et met `inert` sur les autres enfants de son parent (le reste du layout racine), sauf les
zones `aria-live` (les toasts, que les fenêtres émettent). À la fermeture, il retire `inert` et rend
le clavier à l'élément retenu. Le fond est un frère de la fenêtre, pas son parent. Le conteneur ne
prend `role="dialog"` que si la fenêtre n'en porte pas déjà un (la plupart, titrés par
`aria-labelledby`). Fenêtre empilée (écart V140) : la fenêtre d'en dessous est démontée au push et
recréée au pop. Au push, le renderer retient le rang (parmi les éléments focusables) de l'élément
qui avait le clavier dans la fenêtre d'en dessous ; au retour, il rend le clavier à l'élément de
même rang (la carte touchée), sinon au premier.

Les ouvertures passent surtout par `src/lib/utils/vip-card-modals.ts` et `bonus-modals.ts` ;
aussi par le Démineur (`minesweeper.svelte.ts`), `RewardsBlock` et la page
`teacher/gamification/rewards`. Les autres fenêtres de l'app
(dont `InfoPanel`) utilisent le `Dialog` de bits-ui, pas cette pile. Test :
`src/lib/stores/__tests__/modalStack.test.ts`,
`src/lib/components/modals/__tests__/ModalStackRenderer.svelte.test.ts` (navigateur).

_Vérifié le 2026-12-08._

### Écran et périphériques d'entrée

- `mobileStore` (`mobile.svelte.ts`) : largeur de fenêtre suivie par un écouteur `resize`,
  `isMobile` (< 768), `isTablet`, `isDesktop` (≥ 1024). Côté serveur, largeur supposée 1024. Utilisateurs :
  `MinesweeperBoard` et `AppToaster` (un toast au téléphone, cinq ailleurs).

La navigation elle-même choisit entre barre et tiroir par CSS (`md:hidden`, `hidden md:block`), pas
par ces stores.

_Vérifié le 2026-12-08._

### Compteurs de non-lus

`activityStore` de `activity.svelte.ts` lit `/api/notifications/unread-count` et
`/api/messages/unread-count` en parallèle et écrit dans `notificationStore` et `privateMessages`.
Les deux API ne nomment pas leur nombre pareil (`{ count }`, `{ unreadCount }`, lus par un schéma
Zod) ; une réponse en erreur ou illisible laisse le compteur à sa valeur.
Un seul appel : au premier montage du layout du tableau de bord. Pas de minuterie ; pour les
notifications, le temps réel relance ensuite la lecture ([realtime.md](realtime.md)).

_Vérifié le 2026-12-08._

### Pages prof de la zone

- **`/dashboard/teacher/recherche`** : recherche globale. Requête dans l'URL (`?q=`, `?kinds=`,
  `?tags=`), formulaire `GET`, aucune lecture côté client. Moins de 2 caractères et aucun tag :
  pas de recherche. 50 résultats au plus, 10 tags au plus, 100 caractères au plus. Les liens
  viennent du registre `#lib/resources/index.ts`. Moteur : `searchResources` ([serveur.md](serveur.md)).
  Les filtres (types, tags) suivent l'adresse à chaque navigation, retour arrière compris (L41) ;
  sans résultat, le message cite le texte et les tags cherchés (« Aucun résultat pour le tag
  #fractions. », V74). Tests : `src/lib/components/__tests__/recherche-prof.svelte.test.ts`.
- **`/dashboard/teacher/documents`** : documents du tuteur IA (`DocumentManager`, RAG).

`Wheel.svelte` sert à l'accueil prof (`TeacherDashboard`), à `VipCardUseDialog` et à `/dev/roue` (Automaths a `BranchWheel` ; l'accueil public et la visite du royaume, `AudienceWheel`). Aucune page ne passe `addJokerIfOdd`. Les
prénoms en double sont départagés par le plus court préfixe du nom (« Léa M. », « Léa P. »). Avec
`addJokerIfOdd`, une case « Joker » complète un nombre impair : si elle sort, aucun gagnant n'est
annoncé. Le gagnant se calcule à la fin de la transition CSS (`transitionend`). L'angle d'arrêt
vient de `wheel-landing.ts` : il tombe à au moins 2° d'une frontière de case (le quart d'une case au-delà de 45 cases), calculé sur l'angle
final (départ + tirage) et pas sur le seul tirage, pour que la case affichée soit bien celle
annoncée.

_Vérifié le 2026-12-08._

### Petits composants

- `FlipCard` : carte à deux faces de même hauteur (grille CSS), face cachée `inert`. Utilisée par
  `FlashCard`, `CustomFlashCard`, `CorrectionCard` et `/dev/bancs-essai`.
- `skeleton/` : `SkeletonPage`, `SkeletonDashboard`, `SkeletonList`, `SkeletonForm` (layouts,
  marché).

_Vérifié le 2026-12-08._

### Onglet resté ouvert pendant un déploiement

Après un `deploy:prod`, un onglet ouvert garde l'ancien code. Ses fichiers JS chargés à la
demande n'existent plus, et les données du nouveau serveur peuvent avoir changé de forme (cas réel
du 2026-11-11 : `reading 'id'` sur `/dev/modeles`, onglet d'avant 0.81.0).

- `version.pollInterval` (options de `sveltekit()`, `vite.config.ts`) : toutes les 5 min, l'onglet lit
  `/_app/version.json` ; `updated.current` (`$app/state`) passe à vrai s'il a changé.
- `beforeNavigate` du `+layout.svelte` racine : nouvelle version + lien ou Précédent / Suivant →
  la page suivante se charge en entier. Lien : `cancel()` puis `location.href` (sans `cancel()`,
  Kit charge la page en parallèle avec l'ancien code). Précédent / Suivant : `location.reload()`,
  **sans** `cancel()` (Kit annulerait le déplacement dans l'historique). **Jamais sur un `goto` ni
  un formulaire** : ce sont des navigations du code, souvent en pleine activité.
- Rafraîchissement horaire du jeton (`+layout.ts`, `TOKEN_REFRESHED`) : `checkAppVersion` lit
  `version.json` sans cache ; nouvelle version → on ne recharge pas les données, la page
  suivante le fera. Fichier illisible (hors ligne, dev où il n'existe pas) → comme avant.
- Règles dans `src/lib/utils/app-version.ts` (sans dépendance, import statique sans risque TDZ),
  testées par `src/lib/utils/__tests__/app-version.test.ts`.
- Kit seul ne vérifie la version qu'après un échec de chargement de page (il recharge alors de
  lui-même) ; il ne voit pas l'échec d'un `await import()` de notre code.

_Vérifié le 2026-12-08._

## Pièges

- **Les classes du cache prof viennent de l'hydratation** : aucune lecture d'API ne remplit une
  classe seule (`getAllClassesSync` lit ce que les pages ont versé) ; la relecture à l'échéance
  relit seulement la liste déjà versée.
- **Le layout prof refuse l'admin.** Une garde `teacher || admin` dans une page sous
  `/dashboard/teacher` ne rendrait pas la page accessible à l'admin : le 403 du layout passe
  avant. Mais le load d'une page tourne **en parallèle** de celui du layout : il ne lit rien de
  sensible sans `await parent()` ou sa propre garde de rôle (`documents/+page.server.ts` ne rend
  rien et ne relit plus le rôle, M32).

_Vérifié le 2026-12-08._

## Écarts connus

Les écarts de cette zone sont au [registre des écarts](../ecarts/registre.md) : `pnpm ecarts`. Un écart s'écrit là-bas, jamais ici.

_Vérifié le 2026-12-08._
