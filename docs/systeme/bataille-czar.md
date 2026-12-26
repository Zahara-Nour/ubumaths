---
rubrique: jeux
couvre:
  - supabase/migrations/20261213113628_czar_base.sql
  - tests/integration/czar-base.test.ts
  - tests/integration/czar-serveur.test.ts
  - tests/integration/czar-parcours.test.ts
  - supabase/migrations/20261213172204_czar_effacement_nocturne.sql
  - tests/integration/czar-effacement.test.ts
  - e2e/verifs/czar.spec.ts
  - e2e/verifs/czar-demo.spec.ts
  - e2e/verifs/helpers/sons-czar.ts
  - 'src/routes/(protected)/dev/czar-demo/**'
  - 'src/lib/czar/**'
  - 'src/lib/server/czar/**'
  - src/lib/server/validation/czar.ts
  - 'src/routes/api/czar/**'
  - 'src/lib/components/czar/**'
  - 'src/routes/(protected)/czar/**'
  - 'src/routes/(protected)/dashboard/teacher/czar/**'
  - 'static/sounds/czar/**'
verifie: 2026-12-19
---

# La Bataille contre le Czar

> Décision : [ADR 0056](../adr/0056-bataille-contre-le-czar-septieme-forme-de-serie.md) (septième
> forme de série). Chantier `boss`, clos le 2026-12-13 (journal :
> [boss-progress.md](../archive/boss-progress.md)). Jeu voisin : [grand-prix.md](grand-prix.md).

Le prof lance la bataille en classe, depuis une série ; ses élèves la rejoignent par un code et
répondent sur leur appareil ; le Czar Alexis est projeté au tableau. Chaque bonne réponse lui retire
un point de vie. La bataille est effacée la nuit qui suit ; les traces des réponses restent.

## En clair

### Ce que ça fait

La Bataille contre le Czar est un **jeu où toute la classe gagne ou perd ensemble**, tiré d'une
série. Le prof la projette au tableau : le **Czar Alexis**, sablier à la main, dans une plaine
enneigée, avec sa **barre de vie**. Chaque élève répond sur son appareil (téléphone, tablette ou
ordinateur). **Chaque bonne réponse retire un point de vie (PV) au Czar.** La classe gagne s'il
tombe à zéro **avant la fin du sablier**. C'est l'inverse du Grand Prix : personne ne court contre
personne.

Les **points de vie** du Czar sont fixés au départ : **élèves présents × longueur**. La longueur
vaut 3 (courte), 5 (normale) ou 8 (longue) bonnes réponses par élève en moyenne. Exemple : 26
élèves, longueur normale, 130 PV. Le **sablier** dure 5, 8 ou 12 minutes.

**Une erreur ne rend aucun point de vie au Czar** : un élève en difficulté ne fait jamais perdre
sa classe. Il voit la correction (« Pas tout à fait… », « Le Czar n'a rien regagné. ») et attend
3 secondes avant la question suivante. Tous ont les mêmes questions, dans le même ordre, mais
**chacun va à son rythme**. La bataille tire d'avance au moins 120 questions (la série répétée,
avec d'autres nombres et un ordre mélangé à chaque tour), qui reprennent au début si un élève les épuise.

**Au tableau, jamais un nom** : en attendant le départ, chaque élève qui rejoint apparaît comme un
**bouclier** (« 12 Galopins prêts · Le Czar aura 60 PV »). Pendant la bataille : le sablier qui se
vide, la barre de vie, un « −1 » ou une étoile à chaque coup juste, et les phrases du Czar en bas
(« Par Saint Georges ! En garde, Galopinski ! », « Le Czar vacille ! »). Sous un quart de ses
points de vie, **le Czar est furieux** : ciel d'orage, barre rayée, « Le Czar est furieux ! Tenez
bon, il faiblit. », et des éclairs passent dans le ciel. Sur les 15 dernières secondes, le
sablier pulse et le temps passe au rouge. Les erreurs n'apparaissent jamais au tableau.

**Le tableau fait du bruit** (les appareils des élèves restent muets) : un « tchink » quand un
bouclier arrive, trois coups de tambour au 3-2-1 et un cor de guerre sur « En garde ! », un fond de
vent et de tambours lents pendant la bataille, un coup sourd (ou un tintement pour une étoile) à
chaque coup juste. Quand le Czar devient furieux : un coup de tonnerre, il grogne, le vent forcit et
les tambours accélèrent. Un roulement de tambour pour sa dernière poignée de PV, un tic-tac sur les
15 dernières secondes. À la victoire, le Czar **bascule et tombe** dans un fracas, sous la clameur,
la fanfare et des **flocons dorés** ; si le sablier se vide, **le Czar ricane**.

**À la fin** :

- **Victoire** : « Le Czar est vaincu en 6:42 · 130 coups portés par 26 Galopins ».
- **Sablier vide** : jamais un écran d'échec, mais ce qui manquait : « Le Czar a tenu bon. Il ne
  restait que 14 PV sur 130 ! ».

Puis le prof revient avec la classe sur les questions les moins réussies.

**L'élève ne voit ni la barre de vie ni un classement** : il suit la bataille au tableau. À la fin,
son appareil lui montre son bilan, que lui seul voit : ses coups portés et ses erreurs.

**Chaque réponse compte comme du travail**, comme dans les autres formes de série : elle laisse une
trace dans le suivi de l'élève et fait avancer ses révisions espacées ; une question rattachée à un
point du programme entre aussi dans son paquet de révision du programme. Ni gidouille ni
récompense.

**La bataille est effacée** la nuit qui suit, vers 3 h ou 4 h du matin (une bataille finie moins de
2 h avant part la nuit d'après). Seules restent
les réponses de chaque élève, comptées dans son suivi. La revue des questions difficiles part avec
elle : elle se fait en classe, à la fin de la bataille.

### Comment s'en servir

**Le prof** :

1. Depuis « Mes séries » (bouton « Lancer ») ou le panier (« Commencer »), choisir la carte
   **« Bataille contre le Czar »**. Le panier part tel quel, sans être enregistré : la bataille
   s'appelle alors « Ma série ». Les cartes de cours sont retirées (elles ne se corrigent pas) ; un
   panier qui n'a que des cartes de cours, ou plus de 500 questions, ne peut pas lancer de bataille
   (la carte le dit) ; une série sans question à corriger est refusée au lancement. Les **défis**
   (blocs `rayer`, `traverser`, `labyrinthe`, `tortue`, `motif`, `robot` : `CHALLENGE_KINDS` de
   `src/lib/class-game/rules.ts` ; et les épures, figures à compléter à budget de gestes), trop longs pour le rythme d'une partie, ne sont jamais tirés ;
   une série de défis seuls est refusée au lancement, et le message nomme ses défis. Ou, depuis le
   **tableau de bord** : bouton **« Czar »** de la carte « Ma classe ». Il demande quelle série
   (les plus récentes en premier), puis ouvre la fenêtre de lancement, classe déjà choisie ; une
   bataille déjà ouverte dans la classe s'ouvre tout droit, un Grand Prix en cours est signalé avec
   un lien vers lui.
2. Dans la fenêtre « Bataille contre le Czar » : la **classe**, la **longueur** (« Courte »,
   « Normale », « Longue ») et le **sablier** (5, 8 ou 12 min). La fenêtre annonce les PV prévus si
   toute la classe rejoint. Puis **« Ouvrir la bataille »**. Si la classe a déjà une bataille non
   finie, on y est ramené ; si elle a un Grand Prix en cours, un message le dit, avec un bouton
   « Aller au Grand Prix ».
3. Le tableau s'ouvre : l'adresse `chiph.re/czar`, le **code** à 4 signes, un **QR code**, et un
   bouclier par élève qui arrive. « Plein écran » met le tableau seul à l'écran. **« Lancer la
   bataille »** dès qu'un élève a rejoint : les PV sont fixés et le sablier part (« 3, 2, 1, En
   garde ! » s'affiche par-dessus). Le bouton **« Son »** coupe ou rend l'ambiance sonore ; le
   choix est retenu sur cet ordinateur, **le même que pour le Grand Prix**. Le navigateur ne joue
   rien avant un premier clic sur la page : les « tchink » de l'attente ne s'entendent qu'après
   un clic (« Plein écran », par exemple).
4. Pendant la bataille : **« Arrêter la bataille »** fait comme si le sablier était vide (défaite
   s'il reste des PV au Czar, puis le retour sur les questions) ; **« Abandonner »** efface la
   bataille, sans bilan ni retour sur les questions (les réponses déjà données restent dans le suivi
   des élèves). Les deux se confirment.
5. À la fin : **« Revenir sur les questions difficiles »** (les moins réussies d'abord, « N justes
   sur M », sans nom ; une question qui a eu moins de 2 réponses n'est pas classée) ou **« Toutes
   les questions »** (celles auxquelles un élève a répondu, dans l'ordre de la bataille). On retourne une carte pour montrer sa correction à la classe. « Nouvelle bataille »
   ramène aux séries.

<!-- capture: /dashboard/teacher/czar/c2a20000-0000-4000-8000-000000000001 compte=prof zone="section[aria-label='Tableau de la bataille']" -->

![Le tableau à la fin d'une bataille perdue : le Czar fier, sablier vide, « Il ne restait que 3 PV sur 20 ! » et les boutons du retour sur les questions](images/czar-fin.webp)

Si des élèves ont signalé des questions, le nombre de signalements s'affiche sous le titre du
tableau ; le détail arrive dans la page des rapports de bug, au nom du prof.

**L'élève** :

1. Tuile « Bataille contre le Czar » de son tableau de bord, ou QR code du tableau. Il tape le
   **code donné par son prof**, puis **« Rejoindre »**. La bataille n'est pas sur la page des jeux :
   elle ne se joue qu'en classe, avec le prof.

<!-- capture: /czar compte=eleve -->

![La page « Rejoindre la bataille » sur téléphone : le code donné par le prof, puis « Rejoindre »](images/czar-rejoindre.webp)

2. « Tu es dans la bataille ! », puis « Attends le signal de ton prof… ».
3. Au départ, les questions arrivent une à une : « Juste, −1 PV au Czar ! » quand c'est juste ; la
   correction et 3 secondes d'attente quand c'est faux, puis « Reprendre ».
4. « Signaler cette question » sous une question qui semble fausse : elle est signalée et
   **sautée** (ni coup ni erreur), la première fois ; si elle revient au tour suivant, il y répond
   (« Tu as déjà signalé cette question : cette fois, réponds-y »). Sous une correction, elle est
   seulement signalée.
5. À la fin : « Victoire de la classe ! » ou « Le Czar a tenu bon », et son bilan. Si le prof
   abandonne : « Bataille annulée par ton prof ».

<!-- capture: /czar/c2a20000-0000-4000-8000-000000000001 compte=eleve -->

![Le bilan de l'élève sur téléphone, que lui seul voit : l'issue de la classe, ses coups portés et ses erreurs](images/czar-bilan-eleve.webp)

Un élève qui arrive en retard entre quand même dans une bataille commencée (les PV du Czar ne
changent pas). Un élève qui recharge sa page retrouve sa question ; pendant une attente, le
décompte reprend (« Reprends ton souffle… »), sans la correction. Une bataille
n'accepte que les élèves de la classe choisie, connectés à leur compte ; le prof ne combat pas
lui-même. Une classe n'a qu'**une partie ouverte à la fois**, Grand Prix compris.

**L'admin** : rien de particulier. L'effacement de la nuit apparaît dans l'historique des tâches
planifiées, en échec s'il a raté.

**Pour essayer sans élèves** (sons, effets, vrai projecteur) : la page « Démonstration du Czar »
des pages de dev (`/dev/czar-demo`, admin ou prof en mode administration). Des élèves imaginaires
rejoignent puis frappent le Czar ; on règle leur nombre, la longueur, le sablier (1, 2 ou 5 min) et
l'issue, on peut accélérer ×4, puis « Rejouer ». Rien n'est enregistré
([détail](#démonstration-sans-élèves)).

### Les décisions et pourquoi

Décidé par David le 2026-12-13 (ADR 0056 et phases 0 du chantier `boss`) :

- **Une forme de série de plus**, lancée comme le Grand Prix : par le prof, en classe, depuis une
  série ou le panier. Le nom « Bataille contre le Czar » et l'adresse `chiph.re/czar` sont
  provisoires.
- **Le Czar Alexis**, que le Compendium présente comme le « Boss des défis majeurs », sablier à la
  main. Pas un Palotin : dans le Compendium, ce sont les amis du Galopin.
- **Une erreur ne rend aucun point de vie** : sinon l'élève faible « ferait perdre » la classe. Il
  apporte sa part sans être exposé.
- **Les points de vie dépendent des élèves présents au départ** : une petite classe n'est pas
  désavantagée.
- **Chacun à son rythme**, plutôt qu'une même question pour tous en même temps.
- **Une défaite montre ce qui manquait**, jamais un écran d'échec.
- **« Arrêter la bataille » est une fin normale** (bilan et questions difficiles) ;
  « Abandonner » efface tout.
- **Aucun nom au tableau, ni nom de course** : sans écuries, il n'y a rien à nommer, et moins de
  données sur des mineurs. **Le prof non plus ne voit pas qui a rejoint**, seulement le nombre de
  boucliers : le tableau est projeté (2026-12-13).
- **Le prof ne voit pas les coups de chaque élève** : inutile pendant le jeu, et les réponses sont
  déjà dans le suivi.
- **Les erreurs ne s'affichent jamais au tableau**, même sans nom ; seuls les coups justes y
  apparaissent.
- **Ni barre de vie ni classement sur l'appareil de l'élève**, même en privé : son bilan dit ses
  coups et ses erreurs. La liste de ses questions manquées n'est gardée nulle part : il voit chaque
  correction pendant l'attente.
- **Le Czar n'attaque jamais les élèves.** Aucune gidouille.
- **Le serveur corrige les réponses**, pas l'appareil de l'élève, et **la bataille est effacée la
  nuit**, comme le Grand Prix.
- **La tuile est au tableau de bord de l'élève seulement**, pas sur la page des jeux : la bataille
  ne se joue qu'avec le prof.
- **Une seule partie ouverte par classe**, Grand Prix et Bataille confondus.
- **Le son** (2026-12-19, chantier `czar-son`) : au tableau seulement, comme au Grand Prix ;
  **un seul réglage « Son »** pour les deux jeux (le prof coupe le son pour sa salle, pas pour un
  jeu) ; tic-tac sur 15 s seulement, pour le suspense sans stresser ; **le Czar ricane quand le
  sablier se vide** : la règle « jamais un écran d'échec » porte sur ce qui est affiché, pas sur
  le son ; aucune voix qu'on comprend (des mineurs dans la salle).
- **Des tables à part du Grand Prix** : le Grand Prix est en prod, il ne doit pas changer pour un
  autre jeu. Le code qui tire et corrige les questions est partagé entre les deux.

### Ce qu'on pourrait améliorer

- **Un seul adversaire** : un adversaire par province de la série a été écarté « pour commencer ».
- **Le nom du jeu et son adresse** sont provisoires.
- **Une bataille oubliée en salle d'attente empêche de lancer un Grand Prix** dans sa classe
  jusqu'à l'effacement de la nuit. En relançant une bataille, le prof y est ramené et peut
  l'abandonner.
- **Un élève retiré de la classe pendant une bataille** la joue jusqu'à la fin (accepté à la revue
  de sécurité du 2026-12-13).

## En bref

Septième forme de série ([ADR 0056](../adr/0056-bataille-contre-le-czar-septieme-forme-de-serie.md)),
chantier `boss`, clos le 2026-12-13 (journal : [boss-progress.md](../archive/boss-progress.md)). Le prof lance la bataille en classe ;
ses élèves la rejoignent par un code ; le Czar Alexis, projeté au tableau, a des points de vie (PV)
= élèves inscrits au départ × longueur (courte 3, normale 5, longue 8). Chaque bonne réponse lui
retire 1 PV, une erreur ne lui en rend aucun (l'élève voit la correction et attend 3 s). La classe
gagne si le Czar tombe à 0 avant la fin du sablier (5, 8 ou 12 min) ; sinon, défaite, et le
tableau montre ce qui manquait. Chacun va à son rythme : mêmes questions, même ordre.

**État** : base (PR 2), serveur (PR 3), écrans (PR 4), effacement nocturne et vérifications à
l'écran de la tâche de nuit (PR 5) livrés.

## La base

Migration `20261213113628_czar_base.sql` : `czar_battles` (la bataille, ses PV, son sablier
`ends_at`), `czar_fighters` (inscrits et bilan de chacun), `czar_questions` (questions tirées,
réussite par question sans nom), `czar_flags` (signalements). Aucune écriture client : fonctions
`czar_join`, `czar_start`, `czar_answer`, `czar_stop`, `czar_flag`, `czar_settle`, réservées à
`service_role`, chacune sous le verrou de la bataille (`czar_lock_settled` termine d'abord une
bataille au sablier vide depuis plus de 2 s : défaite). Une réponse arrivée jusqu'à 2 s après la
fin compte. Lieu de trace `czar` dans `skill_attempts`.

**Qui lit quoi** : l'élève inscrit lit sa bataille et SA ligne ; le prof lit sa bataille mais
aucune ligne d'inscrit (elles portent les coups de chacun) ; questions et signalements :
`service_role` seul. Canal privé `czar:<id>` reçu par le prof et les inscrits, diffusé par le
serveur seul.

**Une seule partie ouverte par classe, Grand Prix compris** : trigger
`class_game_one_open_per_class` (`23P01`), voir [grand-prix.md](grand-prix.md).

## Le serveur

`src/lib/server/czar/battle.ts`, appelé par les routes `/api/czar/**` (`http.ts` : acteurs de la
session, erreurs `CzarError` → JSON). Le code commun aux jeux de classe (composition, tirage par
tours, correction par le serveur, trace et révision) vit dans `src/lib/server/class-game/`.
Règles partagées avec les écrans : `src/lib/czar/rules.ts`. Entrées : `src/lib/server/validation/czar.ts`.

| Route                          | Qui                 | Ce qu'elle fait                                                                                                                                              |
| ------------------------------ | ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `POST /api/czar`               | prof                | Lance (série ou panier, classe, longueur, sablier) ; bataille non finie de la classe → elle (`existing`) ; Grand Prix ouvert → 409 avec `openGame`           |
| `POST /api/czar/join`          | élève               | Rejoint par le code, au lobby comme en cours (PV inchangés) ; déjà inscrit → même place                                                                      |
| `GET /api/czar/[id]`           | prof de la bataille | Tableau : état, code, PV, sablier, **nombre** d'inscrits et de signalements — jamais un nom                                                                  |
| `DELETE /api/czar/[id]`        | prof de la bataille | Abandonne : bataille effacée, puis annoncée ; les traces restent                                                                                             |
| `POST /api/czar/[id]/start`    | prof de la bataille | Départ (un inscrit suffit) : PV fixés, sablier parti                                                                                                         |
| `POST /api/czar/[id]/stop`     | prof de la bataille | Arrête : comme un sablier vide (défaite s'il reste des PV)                                                                                                   |
| `POST /api/czar/[id]/answer`   | inscrit             | Répond ; corrigée par le serveur ; juste → −1 PV ; faux → correction et 3 s d'attente ; double envoi → `duplicate`. Pas de PV dans la réponse (aucune barre) |
| `GET /api/czar/[id]/me`        | inscrit             | Son état : question en cours, attente, bilan à la fin (coups, erreurs, issue)                                                                                |
| `GET /api/czar/[id]/questions` | prof de la bataille | Bataille finie : questions répondues, correction, réussite sans nom                                                                                          |
| `POST /api/czar/[id]/flag`     | inscrit             | Signale (règles du Grand Prix : question en cours sautée, ni coup ni erreur ; rapport au nom du prof, `game: 'czar'`)                                        |

Le tableau et l'état de l'élève appellent d'abord `czar_settle` (fin au sablier vide). Le bilan
de l'élève = ses coups et ses erreurs ; la liste des questions qu'il a manquées n'est gardée nulle
part (la correction se voit pendant l'attente), comme au Grand Prix.

## Les écrans

Calqués sur ceux du Grand Prix ([grand-prix.md](grand-prix.md)) ; dessins et couleurs de la
maquette validée (plaine enneigée, Czar Alexis, bleu glace et vermillon) :
`src/lib/components/czar/` (habillage `czar.css`, importé par les pages du jeu seulement).
Calculs sans DOM : `src/lib/czar/display.ts` (sablier, furieux sous 25 % de PV, phrases du Czar,
lien vers l'autre jeu ouvert) ; canal : `src/lib/czar/czar-channel.ts` (payloads validés par Zod).

- **Lancer** : « Mes séries » ou le panier → « Lancer » / « Commencer » → carte « Bataille contre
  le Czar » (prof seulement, `TestModeDialog` prop `onCzar` ; mêmes classes que le Grand Prix,
  `loadGrandPrixClasses`) → `CzarLaunchDialog` : classe, longueur, sablier, PV prévus (« 26 × 5 =
  130 PV si tous rejoignent »). Classe qui a déjà une bataille non finie : on y est ramené. Grand
  Prix ouvert dans la classe (409 `openGame`) : message et lien « Aller au Grand Prix » ; le Grand
  Prix fait de même (« Aller à la bataille »). Panier de cartes de cours seulement ou de plus de
  500 questions : les deux cartes des jeux de classe sont indisponibles (`classGameDisabledReason`).
- **Lancer du tableau de bord prof** : bouton « Czar » de la carte « Ma classe » →
  `ClassGameLauncher` → `CzarLaunchDialog` (`initialClassId`) ; même chemin que le Grand Prix,
  décrit dans [grand-prix.md](grand-prix.md) § Les écrans. Une bataille au sablier vide y mène
  encore (le bouton Czar ne l'ignore pas, seul le Grand Prix passe outre). _Vérifié le 2026-12-18._
- **Tableau projeté** `/dashboard/teacher/czar/[id]` (prof de la bataille) : attente (`CzarLobby` :
  `chiph.re/czar`, code, QR vers `/czar?code=…`, un bouclier par inscrit, PV prévus, « Lancer la
  bataille » dès un inscrit), bataille (`CzarBattlefield` : 3-2-1 « En garde ! » pour le décor —
  le sablier tourne déjà —, sablier, barre de vie, coups « −1 » ou étoile, phrase du Czar ; furieux
  sous 25 %), fin (`CzarEnd` : victoire, ou « Il ne restait que 14 PV sur 130 ! »), questions
  (`RaceQuestionsReview` du Grand Prix, route en prop). « Arrêter la bataille » et « Abandonner »
  se confirment. Les PV gardent le minimum reçu ; l'état est relu à la jonction du canal, au retour
  au premier plan, toutes les 12 s et à `endsAt` + 2 s.
- **Élève** : `/czar` (tuile « Bataille contre le Czar » du tableau de bord élève ; rien sur la page
  Jeux) → `/czar/[id]` : attente, question (`QuestionCard`), « Juste, −1 PV au Czar ! » ; faux →
  correction (`FlashCard`) et 3 s, « Le Czar n'a rien regagné » ; « Signaler cette question » ;
  fin : issue de la classe et son bilan (coups, erreurs), visible de lui seul. Ni barre de vie ni
  rang. Relecture à `endsAt` + 2 s : la fin au sablier vide n'est annoncée que si quelqu'un relit.
  « Un souci ? » joint le rang de la question (`reportSource`), jamais son modèle.

## Ambiance sonore et effets

Phase 0 validée par David le 2026-12-19 (chantier `czar-son`, sur le modèle de
[grand-prix.md § Ambiance sonore](grand-prix.md#ambiance-sonore)). Sur le **tableau projeté
seulement**. Ce qui sonne et quand : `src/lib/czar/czar-sounds.ts` (pur, testé) ; le lecteur Web
Audio : `czar-audio.ts`. Les deux sont réunis, avec le réglage « Son », dans
`czar-board-sound.ts` : le tableau ne dit que ce qui arrive (bouclier, départ, coup, seuil, seconde,
fin), et la [démonstration](#démonstration-sans-élèves) sonne pareil, sans copie.

| Moment                                  | Son                                                                                        |
| --------------------------------------- | ------------------------------------------------------------------------------------------ |
| Un bouclier arrive                      | « tchink », au plus un toutes les `CLINK_GAP_MS` (400 ms)                                  |
| Départ                                  | 3 coups de tambour au rythme du 3-2-1 (`COUNTDOWN_STEP_MS`), cor sur « En garde ! »        |
| Bataille (après le 3-2-1)               | fond en boucle : vent et tambours lents ; furieux : plus fort, tambours × 1,3              |
| Coup juste                              | coup sourd, ou tintement pour une étoile ; au plus un toutes les `HIT_GAP_MS` (300 ms)     |
| Passage sous 25 % (furieux)             | tonnerre et grognement, une fois (aussi par une relecture qui rattrape une annonce perdue) |
| Passage sous 8 % (dernière poignée)     | roulement de tambour, une fois (après le tonnerre si les deux tombent ensemble)            |
| 15 dernières secondes                   | tic-tac synthétisé, un par seconde (`TICK_FROM_SECONDS`)                                   |
| Victoire                                | fracas, clameur, fanfare (clameur et fanfare du Grand Prix)                                |
| Sablier vide, « Arrêter » avec des PV   | ricanement du Czar                                                                         |
| Abandon, questions difficiles à l'écran | silence                                                                                    |

- La fin ne sonne **qu'une fois**, qu'elle arrive par l'annonce `finished`, par « Arrêter », ou
  par la **relecture** qui constate le sablier vide (ce chemin-là n'a pas toujours d'annonce).
- **Fichiers** : `static/sounds/czar/*.m4a` (AAC mono 64 kbit/s, 500 Ko en tout), chargés à
  l'ouverture du tableau ; sources, auteurs et licence CC0 dans `CREDITS.txt` du même dossier.
- **Déblocage, onglet caché, son coupé, sans Web Audio** : comme au Grand Prix.
- **Réglage** : la clé `grand-prix-son` du Grand Prix (`readSoundEnabled`, `writeSoundEnabled` de
  `src/lib/grand-prix/race-sounds.ts`) : un seul réglage pour les deux jeux.
- **Effets à l'écran** (`CzarBattlefield`, `CzarEnd`) : éclairs (`.cz-lightning`, un flash à
  l'entrée en furie puis de temps en temps), sablier qui pulse et temps en rouge sur les 15
  dernières secondes (`.cz-urgent`), Czar qui bascule (`.cz-fall`) et 28 flocons dorés
  (`.cz-gold-flake`) à la victoire. Rien de tout ça si le système demande moins d'animations.
- **Cadre du Czar à la fin** (`CzarEnd`) : il porte les proportions du dessin (`aspect-[210/310]`).
  Sans elles, Safari lui donne une largeur nulle et le Czar déborde sur les boutons, qui ne
  répondent plus (écart E120).

## Démonstration sans élèves

Phase 0 validée par David le 2026-12-19 (chantier `czar-demo`). **`/dev/czar-demo`** (mise au
point : admin, ou prof en mode administration ; donc aussi en prod, pour essayer le vrai projecteur)
montre le vrai tableau, piloté par des **élèves imaginaires** : mêmes composants (`CzarLobby`,
`CzarBattlefield`, `CzarEnd`), mêmes sons (`czar-board-sound.ts`), même bouton « Son ». **Rien en
base**, aucun compte d'élève, aucune requête vers l'API de la bataille, aucune question.

- **Réglages** : élèves imaginaires (1 à 35, 25 par défaut), longueur (PV = élèves × 3, 5 ou 8),
  sablier (1, 2 ou 5 min, pas ceux de la vraie bataille : la démonstration doit être courte),
  issue « Victoire » ou « Sablier vide ». Changer un réglage vide la salle d'attente.
- **Déroulé** : « Faire entrer les élèves » (ils arrivent un par un en 6 s, boucliers et
  « tchink » ; le clic débloque aussi le son) → « Lancer la bataille » → chaque élève frappe à son
  rythme, avec des pauses → fin → « Rejouer ». Pendant la bataille : « Accélérer ×4 » (après le
  3-2-1 : le sablier aussi passe 4 fois plus vite) et « Arrêter la bataille » (sans confirmation,
  comme un sablier vide). La fin remplace les boutons des questions par « Rejouer » (`CzarEnd`,
  prop `actions`).
- **Code affiché** : `DEMO`, qui ne peut pas être celui d'une vraie bataille (le « O » n'est pas
  dans l'alphabet des codes) ; le QR mène à un code refusé.
- **Simulateur** : `src/lib/czar/demo.ts` (pur, testé). Victoire : autant de coups que de PV, le
  dernier entre 68 et 85 % du sablier. Sablier vide : il reste 4 à 15 % des PV (au moins 1), le
  dernier coup 1,5 s avant la fin. Chaque élève a sa vitesse et ses pauses ; l'ensemble est étiré
  du premier coup possible (après le 3-2-1 et la lecture de la question) au dernier coup voulu.

## Annonces

`src/lib/server/czar/announce.ts` (annonceur commun `src/lib/server/class-game/announce.ts`,
`private: true`) : `fighter_joined` (nombre d'inscrits), `started` (PV, fin du sablier), `hit`
(PV restants, coups justes seulement), `finished` (issue, PV, arrêt ou non), `abandoned`,
`flagged` (nombre de signalements). Jamais un nom ni un identifiant d'élève ; **une erreur n'est
jamais annoncée** (décision de David du 2026-12-13). La fin au sablier vide est annoncée par la
relecture ou la réponse qui la constate ; un écran compte aussi le temps et relit à `endsAt` + 2 s.

## Effacement nocturne

`purge_czar_battles()` (migration `20261213172204_czar_effacement_nocturne.sql`, phase 0 validée
par David le 2026-12-13) efface les batailles **finies depuis plus de 2 h** (victoire, sablier
vide, arrêt) et les batailles **jamais finies** (attente ou en cours) **créées depuis plus de
4 h** : mêmes délais que le Grand Prix. Combattants, questions (réussite par question comprise) et
signalements partent par cascade. Restent les traces (`skill_attempts` au lieu `czar`, sans lien
vers la bataille) et les rapports de bug des signalements. Réservée à `service_role`.

C'est l'étape 5 de `run_cleanup_all()` (pg_cron `cleanup-all`, 2 h UTC), après celle du Grand
Prix ([grand-prix.md § Effacement nocturne](grand-prix.md#effacement-nocturne) : délais réels,
règle des étapes). Si elle échoue, le run est noté **`failed`** (`error_message` « Czar cleanup
failed: … ») ; les autres étapes tournent quand même. Métadonnées : `czar_battles_deleted`,
`czar_success`. Dès la nuit qui suit, le prof ne lit plus le tableau ni les questions difficiles,
l'élève plus son bilan : écrans « introuvable », comme après « Abandonner ».

## Tests

`tests/integration/czar-base.test.ts` (droits, canal), `czar-serveur.test.ts` (fonctions SQL),
`czar-parcours.test.ts` (module serveur de bout en bout, une seule partie par classe dans les deux
sens, double envoi simultané, sablier vide), `czar-effacement.test.ts` (effacement nocturne) ;
unitaires `src/lib/server/czar/__tests__/`. À l'écran, chaque nuit : `e2e/verifs/czar.spec.ts`
(bataille entière jusqu'à la victoire, arrêt par le prof, sablier vide, lancement depuis le panier
puis abandon ; classe « Czar verifs », eleve26 et eleve27, verrou `eleves-26-27`). Un espion posé
sur Web Audio y relève les sons joués, reconnus à la durée de leur fichier (`SOUND_DURATIONS` : un
fichier son remplacé change cette table ; espion et table : `e2e/verifs/helpers/sons-czar.ts`) ;
unitaires des sons : `src/lib/czar/__tests__/czar-sounds.test.ts` et `czar-board-sound.test.ts`.
Démonstration : `e2e/verifs/czar-demo.spec.ts` (compte admin, victoire accélérée, sablier vide,
arrêt, aucune requête vers `/api/czar`) ; simulateur : `src/lib/czar/__tests__/demo.test.ts`.
