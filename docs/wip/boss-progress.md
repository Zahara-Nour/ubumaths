# Chantier `boss` — toute la classe contre un monstre

## Reprendre ici

_Mis à jour le 2026-12-13, PR 5 ouverte (avant merge)._

- **État** : PR 1 à 4 mergées (#3982, #3989, #4002, #4012). PR 5 (effacement nocturne + spec de nuit `e2e/verifs/czar.spec.ts`) ouverte sur `feat/boss-nuit`, revues faites (aucun bloquant), migration `20261213172204` jouée en base LOCALE seulement.
- **Prochaine action** : CI verte → **attendre le go de David pour merger** (migration qui efface chaque nuit : le `db push` de n'importe quelle session la jouerait), puis `db:migrate` (`migration list --linked` d'abord : `20261213113628_czar_base` doit déjà être en prod), puis versement de fin de chantier (journal → archive, `bataille-czar.md` fait foi).
- **En attente de David** : go pour merger la PR 5 et jouer la migration en prod.
- **Pièges** : les composants ne lisent jamais `var(--cz-*)` (garde `block-css-vars`) ; ne jamais montrer les traces `czar` comme un bilan de bataille par élève ; spec de nuit = classe « Czar verifs », eleve26/27, verrou `eleves-26-27`.
- **Worktree / branche** : `../ubumaths-wt-boss-nuit`, `feat/boss-nuit`.

## L'idée (proposée à David le 2026-12-10, retenue le 2026-12-13)

Une grosse créature du Royaume est projetée au tableau avec sa barre de vie. Toute la classe répond sur ses appareils : chaque bonne réponse lui retire des points de vie, chaque erreur lui en rend un peu, et un sablier tourne. Exemple : « Le Grand Palotin a 120 PV, il reste 4 minutes. » La classe gagne ou perd **ensemble**.

Pourquoi : c'est l'inverse émotionnel du Grand Prix. Le jeu est coopératif, personne ne perd seul, et les élèves faibles contribuent sans être exposés. Il pourrait préparer les combats prévus pour les Mathoux.

## À reprendre du Grand Prix (à vérifier dans le code, pas à croire)

- Lancement par le prof en classe, piste projetée, élèves qui rejoignent par code ou QR (ADR 0051).
- Correction côté serveur et course éphémère (ADR 0052) : `src/lib/server/grand-prix/`, `src/lib/grand-prix/`, `src/routes/(protected)/grand-prix/`, migrations `*_grand_prix_*`.
- Jamais un prénom au tableau, aucune gidouille, bilan personnel seulement sur l'appareil de l'élève (ADR 0051, points 6 et 7).
- Retour sur les questions les moins réussies à la fin (idée de David pour le Grand Prix).

## Phase 0 — tranchée par David le 2026-12-13

Questions posées avec un exemple et une recommandation ; David : « je valide tes recos ».

1. **Forme** : 7ᵉ forme de série, « Le Boss », carte dans « Lancer » à côté du Grand Prix. Tout le lancement du Grand Prix est repris (code, QR, une seule partie ouverte par classe, lancement aussi depuis le panier) ; seuls le tableau et les règles changent.
2. **Le monstre** : le **Czar Alexis** seul pour commencer (Compendium : « Boss des défis majeurs », un grand sablier à la main, « sévère et juste, jamais monstrueux » ; juron « Par Saint Georges ! », appelle les Galopins « Galopinski »). Pas un Palotin : dans le Compendium ce sont les amis du Galopin (l'exemple « Grand Palotin » de l'idée est écarté).
3. **Points de vie** : nombre d'élèves présents au départ × longueur choisie par le prof (courte 3, normale 5, longue 8 bonnes réponses par élève en moyenne), figés au départ. Ex. : 26 élèves, normale → 130 PV.
4. **Une erreur** : ne rend **aucun PV** au Czar (sinon l'élève faible « fait perdre » la classe) ; l'élève attend 3 s avec la correction, comme le cavalier qui trébuche.
5. **Fin** : sablier seul, réglé par le prof (5, 8 ou 12 min). Victoire si 0 PV avant la fin. Défaite : le tableau montre ce qui manquait (« Il ne restait que 14 PV ! »), jamais un écran d'échec. Ensuite, retour sur les questions les moins réussies, comme au Grand Prix.
6. **Rythme** : chacun à son rythme (mêmes questions, même ordre, comme au Grand Prix).
7. **Tableau** : coups visibles (sans nom), barre de vie, phase « furieux » sous 25 % de PV (couleur, phrase) ; **aucune attaque du Czar contre les élèves** ; jamais un prénom ni un classement.
8. **Téléphone de l'élève** : comme au Grand Prix : question, « juste, −1 PV au Czar ! », pas de barre de vie ; bilan personnel visible de lui seul (« Tu as porté 7 coups ») ; **aucun classement des coups portés**, même en privé.

## Maquette (publiée le 2026-12-13, à valider)

https://claude.ai/artifact/QGryksAira2eyRSpf5nABS : lancement, attente, bataille (furieux sous 25 %), victoire, défaite, questions difficiles, téléphone de l'élève. Vérifiée à l'écran dans Chrome (partie simulée jusqu'au bout, aucune erreur de console).

Choix de la maquette à faire valider :

- **Attente sans noms de course** : au tableau, un bouclier par élève qui rejoint et un compteur, sans nom tiré au hasard (pas d'écuries, donc rien à nommer ; moins de données).
- **Ouvert 1, nom du jeu** : « Bataille contre le Czar » (provisoire), au lieu de « Le Boss ».
- **Ouvert 2, adresse** : `chiph.re/czar` (provisoire), comme `chiph.re/grand-prix`.
- **Ouvert 3, fin forcée** : la maquette n'a qu'« Abandonner » (partie effacée). Faut-il un « Arrêter la bataille » (comme au Grand Prix), et alors, est-ce une défaite ?

**Validé par David le 2026-12-13** (« je suis tes recos ») : maquette, attente sans noms de course (un bouclier par élève), nom provisoire « Bataille contre le Czar », adresse `chiph.re/czar`. Le point 3 (fin forcée) n'avait pas de recommandation : reposé avec les questions d'architecture.

## Architecture et accès — tranchés par David le 2026-12-13

Recommandations suivies (« Je suis tes recos »), consignées dans l'[ADR 0056](../adr/0056-bataille-contre-le-czar-septieme-forme-de-serie.md) (commit direct sur `main`) :

1. **« Arrêter la bataille »** : comme un sablier vide (défaite si PV > 0), questions difficiles et bilans ; « Abandonner » efface sans bilan.
2. **Tables à part** (option A) ; le code commun (tirage, correction) est extrait du Grand Prix, qui ne change pas.
3. **Question d'accès** : élève = sa bataille (PV, temps) + son bilan, jamais les autres ; prof = qui a rejoint + réussite par question sans nom, pas les coups par élève ; personne d'autre. Effacement nocturne.
4. **« Signaler cette question »** comme au Grand Prix : question sautée, ni coup ni erreur.

## Découpage (validé par David le 2026-12-13)

1. **Extraction** : tirage et correction des questions sortis de `src/lib/server/grand-prix/` vers un module commun ; Grand Prix inchangé, ses tests (unitaires + intégration) verts sans retouche.
2. **Base** : tables de la bataille, droits (question d'accès ci-dessus), canal privé, fonctions serveur sous verrou (rejoindre, départ, répondre, arrêter, signaler).
3. **Serveur** : routes lancer, rejoindre, répondre, arrêter, abandonner, signaler ; annonces sur le canal.
4. **Écrans** : carte dans « Lancer » (série et panier), tableau projeté, page `/czar` de l'élève.
5. **Effacement nocturne, doc système, vérifications à l'écran.**

## PR 1 — extraction du code commun

- `src/lib/class-game/rules.ts` : code d'accès (alphabet, longueur, motif), réexporté par `#lib/grand-prix/rules.ts`.
- `src/lib/server/class-game/questions.ts` : `cryptoRandomInt`, `joinCode`, `readComposition` (série ou panier), `loadPublishedTemplates`, `drawGameQuestions` (bornes `min`/`max` par jeu), `storedInstanceWithoutSeed`, `gradeGameAnswer`, `recordGameAnswer` (lieu de trace par jeu), `missedGameQuestion`. Erreurs par `GameErrors` : chaque jeu lève sa classe (`GrandPrixError`).
- `race.ts` garde ses noms exportés (`drawRaceQuestions`, `CART_RACE_TITLE`, `MissedQuestion`) : routes et tests inchangés.
- Preuves : 64 tests d'intégration `grand-prix-*` verts sans retouche, 36 unitaires grand-prix, 7 unitaires neufs (`class-game`). Doc : `docs/systeme/grand-prix.md` § Le serveur.
- Non fait : `evaluation-attempts.ts` garde sa propre copie de `cryptoRandomInt` (hors périmètre).

## Phase 0 de la PR 2 (base) — validée par David le 2026-12-13

**Tranché par David le 2026-12-13** (« je suis tes recos ») : Q1 rejoindre en cours permis, PV inchangés ; Q2 un élève suffit pour le départ ; Q3 2 s de tolérance après le sablier ; Q4 une seule partie ouverte par classe, tous jeux confondus.

Calquée sur le Grand Prix (`grand_prix_join`, `_start`, `_answer`, `_stop`, `_flag`) : une fonction réservée au serveur par geste, chacune verrouille la ligne de la bataille. Les noms (`czar_battles`…) seront fixés au code.

**Lancer** (le prof, d'une série ou du panier ; la ligne est écrite par le serveur)

- Nominal : classe 5e B, longueur normale, sablier 8 min → bataille « en attente », code `K7PX`, questions tirées.
- Limite : la classe a déjà une bataille non finie → on y est ramené (comme le Grand Prix).
- Erreur : classe d'un autre prof → refusé.

**Rejoindre** (l'élève, par le code)

- Nominal : un élève de la 5e B tape `K7PX` → il est inscrit, un bouclier de plus au tableau.
- Limite : il rejoint deux fois (onglet rouvert) → même place, rien de neuf.
- Erreur : élève d'une autre classe, code inconnu, prof → refusé. **Bataille déjà commencée → Q1.**

**Départ** (le prof)

- Nominal : 26 élèves inscrits, normale → le Czar a 26 × 5 = 130 PV, figés ; le sablier part (fin = départ + 8 min, écrite en base).
- Limite : **nombre minimal d'élèves → Q2.**
- Erreur : départ donné deux fois → la 2ᵉ fois refusée, rien ne change.

**Répondre** (l'élève ; le serveur corrige)

- Nominal juste : −1 PV (130 → 129), « 1 coup » de plus dans son bilan, question suivante.
- Nominal faux : aucun PV rendu, l'élève attend 3 s avec la correction.
- Victoire : le coup qui fait tomber le Czar à 0 finit la bataille (victoire) ; une réponse qui arrive après → « bataille finie », rien n'est compté.
- Limite : double envoi de la même réponse → comptée une seule fois. Réponse pendant les 3 s d'attente → refusée.
- Erreur : la bataille n'est pas commencée, ou l'élève n'y est pas inscrit → refusé.
- **Sablier vide** : le serveur sait l'heure de fin. Toute demande après cette heure (réponse, tableau du prof, écran de l'élève) termine la bataille en défaite si le Czar a encore des PV. **Réponse envoyée à 7 min 59 s qui arrive à 8 min 01 s → Q3.**
- Chaque réponse laisse une trace dans le suivi de l'élève (nouveau lieu, à côté de `grand_prix`) et compte dans la réussite de sa question (justes / fausses, sans nom).

**Arrêter** (le prof) : comme un sablier vide. Ex. : il reste 14 PV → défaite « Il ne restait que 14 PV ! » ; à 0 PV, c'est déjà une victoire. Bataille déjà finie → rien ne change.

**Abandonner** (le prof) : la bataille est effacée tout de suite, sans bilan ; les traces des réponses restent (comme le Grand Prix).

**Signaler** (l'élève) : mêmes règles que le Grand Prix (question en cours sautée, ni coup ni erreur, un rapport par question au nom du prof, jamais un nom d'élève).

**Qui lit quoi** (question d'accès de l'ADR 0056, traduite en droits)

- L'élève lit sa bataille (PV, heure de fin) et SA ligne (ses coups, ses réponses). Jamais celle d'un autre.
- Le prof lit sa bataille (PV, état) mais **pas** la table des élèves inscrits : elle porte les coups de chacun. La liste « qui a rejoint » lui vient du serveur, noms seuls. La réussite par question, sans nom, lui vient aussi du serveur, à la fin.
- Questions tirées : serveur seul. Personne d'autre (autre prof, admin, anon) : rien. Aucune écriture par un client.
- Canal privé `czar:<id>` : reçu par le prof et les élèves inscrits, diffusé par le serveur seul. Annonces : élève rejoint (un nombre), départ, coup (PV restants), fin, signalement — jamais un identifiant d'élève.

**Questions à David**

- **Q1 — rejoindre en cours** : Léa arrive en retard, la bataille a commencé depuis 2 min. Reco : **elle peut rejoindre**, les PV du Czar ne bougent pas (elle aide la classe, personne n'est laissé de côté). Au Grand Prix c'est refusé, car les lignes d'arrivée sont figées.
- **Q2 — combien d'élèves pour le départ** : le Grand Prix en exige 2 (une course seul n'a pas de sens). Reco : **1 suffit** (une classe de soutien à 3 élèves, dont 2 absents, peut jouer ; le Czar a alors 5 PV).
- **Q3 — réponse juste après la fin du sablier** : Tom valide à 7 min 59 s, la réponse arrive à 8 min 01 s. Reco : **2 s de tolérance**, le coup compte (sinon un élève voit « juste » et le coup est perdu sans raison visible).
- **Q4 — Grand Prix et bataille en même temps dans une classe** : Reco : **une seule partie ouverte par classe, tous jeux confondus** (sinon un élève a deux codes et deux jeux ouverts) ; lancer une bataille quand un Grand Prix n'est pas fini renvoie vers ce Grand Prix.

## PR 2 — base (2026-12-13)

- Migration `supabase/migrations/20261213113628_czar_base.sql` : `czar_battles`, `czar_fighters`, `czar_questions`, `czar_flags` ; RLS (prof : sa bataille, aucune ligne d'inscrit ; élève : sa bataille et sa ligne) ; canal `czar:<id>` ; fonctions service_role `czar_join`, `czar_start`, `czar_answer`, `czar_stop`, `czar_flag`, `czar_settle` (+ interne `czar_lock_settled`, sablier + 2 s) ; trigger `class_game_one_open_per_class` (Q4, sur les deux jeux) ; lieu de trace `czar`.
- Tests : `tests/integration/czar-base.test.ts` (14), `czar-serveur.test.ts` (26) ; rouges sans la migration (20 échecs + 14 sautés), verts avec ; 64 tests Grand Prix toujours verts.
- Revue de code (Opus) : I1 corrigé (une bataille au sablier vide non relue bloquait la classe → le trigger la termine d'abord), heures lues après le verrou, fin datée du sablier pendant la tolérance (arrêt, victoire), tests durcis (coups simultanés, marge Q3). Non retenu : M4 (question signalée qui revient au tour suivant ne se saute plus) = règle du Grand Prix du 2026-12-12, gardée.
- Audit sécurité : aucun bloquant. Corrigé : arguments NULL (`invalid`), `czar_lock_settled` dans le test 42501, lanceur = rôle prof (`classes` n'a pas de `teacher_id`, mono-professeur). Accepté comme au Grand Prix : un élève archivé en cours de bataille continue de jouer jusqu'à la fin.

## Phase 0 de la PR 3 (serveur) — proposée le 2026-12-13

Calquée sur les routes du Grand Prix (`src/routes/api/grand-prix/`), sous `src/routes/api/czar/` ; module `src/lib/server/czar/` (lancer, rejoindre, répondre, relire, arrêter, abandonner, signaler, annonces). Aucun écran (PR 4).

- **Lancer** (prof ; série ou panier, classe, longueur courte/normale/longue, sablier 5/8/12 min). Nominal : 5e B, normale, 8 min → bataille « en attente », code `K7PX`, 120 questions tirées (comme le Grand Prix, les tours reprennent la série). Limite : la 5e B a déjà une bataille non finie → on y est ramené ; elle a un Grand Prix non fini → réponse « Grand Prix ouvert » avec son adresse (Q4 de la PR 2), et le Grand Prix fait de même dans l'autre sens (aujourd'hui : erreur 500). Erreur : classe inconnue, série sans question corrigeable, élève → refusé.
- **Rejoindre** (élève, par le code, sur `/czar`). Nominal : un bouclier de plus au tableau (annonce : nombre d'inscrits). Limite : déjà inscrit → même place ; bataille commencée → il entre quand même. Erreur : autre classe, prof, code inconnu, bataille finie → refusé avec une phrase.
- **Départ** (prof). Nominal : 26 inscrits, normale → 130 PV, sablier parti (annonce : PV, heure de fin). Erreur : aucun inscrit, départ déjà donné → refusé.
- **Répondre** (élève ; le serveur corrige). Juste → « −1 PV au Czar ! », question suivante (annonce au tableau : PV restants). Faux → la correction, 3 s d'attente, rien d'annoncé. Coup qui met le Czar à 0 → victoire (annonce de fin). Double envoi → compté une fois. Après la fin → « la bataille est finie », rien compté. Chaque réponse va dans le suivi (lieu `czar`).
- **Relire** : tableau du prof (état, PV, heure de fin, nombre d'inscrits, signalements ; jamais un nom) et état de l'élève (question en cours, attente, bilan à la fin : coups portés, erreurs, questions manquées). Les deux terminent la bataille au sablier vide (`czar_settle`) et l'annoncent.
- **Arrêter** (prof) : défaite s'il reste des PV (« Il ne restait que 14 PV ! »), annoncée. **Abandonner** : effacée, annonce « abandonnée », traces gardées. **Questions difficiles** (prof, bataille finie) : réussite par question sans nom, comme au Grand Prix.
- **Signaler** (élève) : comme au Grand Prix (question sautée, rapport au nom du prof, annonce : nombre de signalements).

**Questions à David (PR 3)**

- **Q1 — « qui a rejoint »** : l'ADR permet au prof de voir les noms, mais le tableau est projeté. Reco : **pas de noms dans la PR 3**, le tableau compte les boucliers (comme le Grand Prix, où le prof ne voit que des noms de course).
- **Q2 — erreurs au tableau** : Reco : **seuls les coups justes sont annoncés** ; une erreur n'apparaît nulle part au tableau, même sans nom.

**Validé par David le 2026-12-13** (« je valide ») : comportements ci-dessus, Q1 aucun nom (compteur de boucliers), Q2 seuls les coups justes annoncés.

## PR 3 — serveur (2026-12-13)

- `src/lib/czar/rules.ts` (longueurs, sabliers, annonces `CzarEvents`, canal `czar:<id>`) ; `src/lib/server/czar/battle.ts` (lancer, rejoindre, état de l'élève, départ, arrêt, abandon, tableau, questions difficiles, répondre, signaler), `announce.ts`, `http.ts` ; `src/lib/server/validation/czar.ts` ; routes `src/routes/api/czar/**` (calquées sur le Grand Prix).
- Annonceur commun extrait : `src/lib/server/class-game/announce.ts` (le Grand Prix l'utilise, ses tests inchangés). Rapport de signalement : option `game: 'czar'` dans `flag-report.ts`.
- Grand Prix : lancement refusé (409, `openGame: { kind: 'czar', id }`) quand une bataille est ouverte dans la classe, au lieu de la 500 du trigger (23P01) ; une bataille au sablier vide ne bloque pas.
- **Écart avec la phase 0** : j'avais écrit « bilan : coups, erreurs, questions manquées ». Les questions manquées d'un élève ne sont gardées nulle part (le Grand Prix non plus) : le bilan = coups + erreurs ; la correction se voit pendant les 3 s d'attente. À signaler à David.
- Preuves : `czar-parcours.test.ts` 14 verts ; avec `czar-base`, `czar-serveur` et les 4 fichiers Grand Prix : 100 verts. Unitaires : 47 verts (dont 4 neufs). `types:cliquet` tenu, `check:incremental` 0 erreur.
- **Revues** : code (Opus) — corrigés : fin au sablier vide annoncée (comme la phase 0 le disait), aussi quand c'est une réponse qui la constate ; double envoi SIMULTANÉ testé ; échec d'effacement et titre illisible journalisés ; test d'abandon qui prouve vraiment les traces gardées. Sécurité (Opus) — aucun bloquant ; ajoutés : refus testés pour un élève de la classe non inscrit et un élève hors classe (répondre, signaler, état) ; `/me` vérifie l'inscription AVANT de terminer la bataille. Accepté comme en PR 2 : un élève retiré de la classe en cours de bataille joue jusqu'à la fin ; questions qui reviennent avec la même graine au-delà de 120 (tour suivant).

## Phase 0 de la PR 4 (écrans) — proposée le 2026-12-13

Worktree `../ubumaths-wt-boss-ecrans`, branche `feat/boss-ecrans`. Écrans calqués sur ceux du Grand Prix, dessins et couleurs de la maquette validée (plaine enneigée, Czar en SVG, bleu glace + vermillon). Aucune route serveur neuve.

- **Lancer (prof)** : dans « Mes séries » et dans le panier, une carte « Bataille contre le Czar » à côté de celle du Grand Prix. Elle ouvre une fenêtre : classe, longueur (courte/normale/longue), sablier (5/8/12 min), et le calcul « 26 élèves × 5 = 130 PV si tous rejoignent ». Nominal : « Ouvrir la bataille » → tableau projeté. Limite : la classe a déjà une bataille non finie → on y est ramené (« Cette classe a déjà une bataille en cours : la voici. ») ; elle a un Grand Prix ouvert → message avec un lien « Aller au Grand Prix ». Le Grand Prix fait de même dans l'autre sens (lien « Aller à la bataille »). Panier fait que de cartes de cours → carte indisponible, avec la raison (comme le Grand Prix).
- **Tableau projeté (prof)**, `/dashboard/teacher/czar/[id]` :
  - _attente_ : `chiph.re/czar`, code, QR, un bouclier par élève qui rejoint, « 12 Galopins prêts · le Czar aura 60 PV ». Boutons « Lancer la bataille » (un inscrit suffit, comme le serveur) et « Abandonner ».
  - _bataille_ : sablier qui se vide et minutes restantes, barre de vie « 87 / 130 PV », le Czar qui tremble et une étoile « −1 » à chaque coup, une phrase du Czar en bas (« Par Saint Georges ! En garde, Galopinski ! »). Sous 25 % : furieux (ciel d'orage, barre rayée, « Le Czar est furieux ! Tenez bon, il faiblit. »). « 3, 2, 1, En garde ! » par-dessus au départ, pour le décor seulement (le sablier tourne déjà, comme au Grand Prix). Boutons « Arrêter la bataille » et « Abandonner ». Nombre de signalements visible, comme au Grand Prix.
  - _fin_ : victoire (« Vaincu en 6:42 · 130 coups portés par 26 Galopins ») ou défaite (« Il ne restait que 14 PV sur 130 ! », jamais « perdu »). Puis « Revenir sur les questions difficiles » (réussite par question, sans nom, correction au toucher) et « Nouvelle bataille ».
- **Élève**, `/czar` (code, ou QR qui le remplit) puis `/czar/[id]` : attente « Tu es dans la bataille ! », question et clavier comme au Grand Prix, « Juste, −1 PV au Czar ! » ; faux → correction et 3 s d'attente, « Le Czar n'a rien regagné. » ; bouton « Signaler cette question ». Fin : « Victoire de la classe ! » ou « Le Czar a tenu bon », puis son bilan à lui seul (« 7 coups portés · 3 erreurs ») ; aucune barre de vie, aucun rang. Erreurs (code inconnu, autre classe, bataille finie) : une phrase, comme au Grand Prix.
- **Temps réel** : canal privé `czar:<id>` (comme `race-channel.ts`) ; chaque écran relit aussi à `endsAt` + 2 s.
- **Vérification à l'écran** (par moi) : une bataille jouée en local de bout en bout, prof + 2 élèves, dans Chrome et par `pnpm voir` (tableau, téléphone, furieux, victoire, défaite, questions difficiles).

**Questions à David (PR 4)**

- **Q1 — où l'élève trouve la bataille** : le Grand Prix a une carte sur le tableau de bord de l'élève et sur la page « Jeux ». Reco : **une carte « Bataille contre le Czar » au tableau de bord de l'élève, à côté du Grand Prix ; rien sur la page « Jeux »** (le jeu ne se joue qu'avec le prof, en classe).
- **Q2 — une ou deux PR** : Reco : **une seule PR** (lancement + tableau + page élève) : on ne peut vérifier le tableau qu'avec des élèves qui jouent.
- **Q3 (écart de la PR 3 à valider)** : le bilan de l'élève = coups + erreurs ; la liste de SES questions manquées n'est gardée nulle part (le Grand Prix non plus) ; il voit chaque correction pendant les 3 s. Reco : **en rester là**.

**Validé par David le 2026-12-13** (« oui ») : comportements ci-dessus ; Q1 carte au tableau de bord de l'élève seulement ; Q2 une seule PR ; Q3 bilan = coups + erreurs.

## PR 4 — écrans (2026-12-13)

- `src/lib/czar/display.ts` (sablier, furieux < 25 %, phrases du Czar, lien vers l'autre jeu ouvert, `Boom`) + 7 tests ; `src/lib/czar/czar-channel.ts` (canal, payloads Zod).
- Composants `src/lib/components/czar/` : `CzarFigure` (4 humeurs), `Hourglass`, `CzarShield`, `CzarLobby`, `CzarBattlefield`, `CzarEnd`, `CzarLaunchDialog`, `czar.css` (couleurs en `:root`, pour le téléphone hors scène sombre).
- Pages : `/dashboard/teacher/czar/[id]` (tableau), `/czar` (rejoindre), `/czar/[id]` (élève). Carte « Bataille contre le Czar » dans `TestModeDialog` (`onCzar` ; `grandPrixDisabledReason` renommé `classGameDisabledReason`, message « Trop de questions pour un jeu en classe »), branchée dans « Mes séries » et le panier ; tuile au tableau de bord élève.
- Grand Prix : la fenêtre de lancement montre le 409 `openGame` avec un lien « Aller à la bataille » ; `RaceQuestionsReview` prend la route, le nom du jeu et le bouton de retour en props (partagé).
- Vérifié à l'écran : bataille jouée en local de bout en bout par un script Playwright (prof + eleve04/eleve09, classe « 2DE 3 ») : fenêtre, attente (2 boucliers), 3-2-1, bataille, réponse fausse (correction), furieux, arrêt → défaite, questions difficiles, victoire, bilans élève, Grand Prix refusé avec lien ; seule erreur de console : le 409 attendu. Tuile élève vue par `pnpm voir` (sous-titre raccourci à « Rejoindre » : il passait sur deux lignes).
- Pour la PR 5 : spec `e2e/verifs/czar.spec.ts` pour la tâche de nuit (comme `grand-prix.spec.ts`), effacement nocturne.
- Revues : sécurité (Opus) — aucun bloquant ; durci : `openGameOf` exige un vrai UUID. Code (Opus) — corrigés : durée de victoire relue sur l'heure du serveur (horloge du PC projeté), « déjà signalée » sous la correction cache le bouton, double envoi qui reprend l'attente, confirmation d'arrêt effacée à la fin, annonces du lecteur d'écran toujours relues ; défaite dite « Le Czar a tenu bon » (un arrêt par le prof n'est pas un sablier vide).

## Phase 0 de la PR 5 — effacement nocturne, spec de nuit (validée le 2026-12-13)

Validée par David le 2026-12-13 (« tes recos ? » puis « oui »).

- **5e étape de `run_cleanup_all()`** (pg_cron `cleanup-all`, 2 h UTC), pas de nouveau cron : `purge_czar_battles()`, SECURITY DEFINER, serveur seul.
- **Effacée** : bataille FINIE depuis plus de 2 h (victoire, sablier, arrêt) ; bataille JAMAIS finie créée depuis plus de 4 h (attente oubliée, sablier vide jamais constaté). Combattants, questions, signalements partent par cascade. **Gardée** : le reste. **Traces** (`skill_attempts` au lieu `czar`) toujours gardées.
- **Échec** de l'effacement → run « failed » avec son message, les autres étapes tournent (comme le Grand Prix).
- **Question d'accès en miroir** : à partir de la nuit qui suit, le prof ne lit plus son tableau ni les questions difficiles, l'élève plus son bilan ; personne ne gagne d'accès (ADR 0056 point 11).
- **Livraison** : migration traitée comme destructive → arrêt avant `db:migrate`, go de David.
- **Spec de nuit** `e2e/verifs/czar.spec.ts` (modèle `grand-prix.spec.ts`) : bataille entière (Mes séries, 2 élèves au téléphone, départ, erreur, signalement, victoire, questions difficiles, bilan), arrêt → « Le Czar a tenu bon », lancement depuis le panier. Décor : classe « Czar verifs », eleve26/eleve27, verrou `eleves-26-27`.
- **Doc** : `docs/systeme/bataille-czar.md`, tâches de nuit (`base-de-donnees.md`, `rgpd.md`).
- **Revue** : `code-reviewer` + `security-auditor` (Opus).

## PR 5 — effacement nocturne, spec de nuit (2026-12-13)

- Migration `20261213172204_czar_effacement_nocturne.sql` : `purge_czar_battles()` (service_role seul) ; étape 5 de `run_cleanup_all()` ; run « failed » si elle échoue (messages Grand Prix et Czar joints par « ; »). Rollback en commentaire.
- `tests/integration/czar-effacement.test.ts` : rouge avant la migration (fonction absente), vert après ; refus élève, prof, anon ; seuils 2 h / 4 h ; cascade (combattants, questions, signalements) ; traces gardées ; échec visible. `grand-prix-effacement` et `rpc-lot2-maintenance-prof` toujours verts.
- `e2e/verifs/czar.spec.ts` : victoire de bout en bout, arrêt par le prof, panier + abandon ; vert sur ordi-chrome, ordi-firefox, android. Captures vues (victoire au tableau, bilan élève).
- `lib/server/czar/` ajouté à `ALLOWED_SERVICE_ROLE_PATHS` (avertissement de dev à chaque appel depuis la PR 3).
- Doc : `bataille-czar.md` § Effacement nocturne, `base-de-donnees.md`, `grand-prix.md`, `serveur.md`, `auth.md`. `rgpd.md` ne cite pas le Grand Prix non plus : inchangé.
- Revues (Opus) : sécurité — aucun bloquant (ajouté : refus anon testé) ; code — aucun bloquant (corrigé : contextes du navigateur fermés en fin de test).
