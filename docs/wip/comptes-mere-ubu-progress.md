# Chantier `comptes-mere-ubu` (suite) : l'essai de toute la chaîne

Première partie (bloc ` ```rayer `, 6 modèles publiés : #4304, #4309, #4319) :
[journal archivé](../archive/wip/comptes-mere-ubu-progress.md). Clos trop tôt le 2026-12-19 :
David rappelle que ce défi est **le premier essai de toute la chaîne** (un défi = un bloc de
question, [jeux-mathematiques-idees.md](jeux-mathematiques-idees.md)) **et la référence** des
suivants (Épures d'Achras, Péages). Rouvert le 2026-12-19.

## Reprendre ici

_Mis à jour le 2026-12-19 : étape 3 mergée (#4338), migration à pousser en prod par David._

- **État** : étapes 1 (#4333), 2 et 3 (#4338, récréation `/games/comptes`) faites. Migration
  `20261219210445` mergée, **pas encore en prod** : `db:migrate` refusé à la session (écriture
  en prod = David). Seule migration en attente au 2026-12-19.
- **Prochaine action** : étape 4, la page de référence `docs/pratiques/` tirée de l'essai
  (un défi = un bloc, puis séries, puis récréation) ; elle sert ensuite aux Épures d'Achras et
  aux Péages.
- **En attente de David** : `! pnpm db:migrate` depuis le dépôt principal (additive, 4
  conditions tenues) ; puis `pnpm deploy:prod` (livre #4333 et #4338) quand il le veut.
- **Pièges** : un défi = une **case** du bloc (`CHALLENGE_KINDS`) ; course de
  `credit_daily_game_reward` prouvable seulement par connexions Postgres simultanées ; garde
  SECURITY DEFINER : toute fonction neuve appelable par un élève va dans
  `tests/integration/fixtures/fonctions-definer-verifiees.ts`.
- **Worktree / branche** : aucun (retirés au merge).

## Les étapes (David, 2026-12-19 : « oui »)

1. **Jeux de classe** (Bataille contre le Czar, Grand Prix) : le défi y passe-t-il, et à quel
   rythme ? Remarque de David : leurs séries sont faites de questions pas trop longues à réussir,
   un défi risque de l'être. À relever avant toute proposition.
2. **Descente** (pas encore ouverte) : vérifier que le bloc y passerait.
3. **Récréation** : le jeu « Les Comptes de Mère Ubu » dans « Jeux » (campagne, « Compte du
   jour », gidouille du jour, classement), avec sa phase 0 ; base touchée → question d'accès,
   `security-auditor`.
4. **Référence** : une page `docs/pratiques/` tirée de l'essai (faire passer un défi par toute la
   chaîne, pièges compris), que suivront les Épures et les Péages.

## Étape 1 : jeux de classe

**Relevé (2026-12-19).** Czar et Grand Prix tirent par `drawGameQuestions`
(`src/lib/server/class-game/questions.ts:162`) : n'écarte que cartes de cours, cases Python et
gestes dont l'énoncé livre la réponse (`gestureAnswerLeaks`). **Ni durée ni type de bloc** : le
`delay` de la série n'y est pas lu ; pas de minuteur par question (sablier global du Czar 5/8/12
min ; pause 3 s). `rayer` et `labyrinthe` y passent donc.

**Choix proposés à David** : 1 écarter les défis d'après le bloc (reco) ; 2 d'après la durée du
modèle ; 3 garder les défis courts ; 4 rien (au prof). **David : « je suis tes recos » → 1.**

**Phase 0 (validée par David le 2026-12-19, « oui », blocs de défi = `rayer`, `labyrinthe`,
`tortue`, `motif`, `robot` d'après les durées des modèles publiés : 1 à 5 min).** Le tirage commun écarte toute question qui contient un
bloc de défi (liste unique, à compléter par chaque nouveau défi). Nominal : série mixte → jeu
lancé, défis jamais tirés. Limite : série de défis seuls → refus « Cette série n'a que des défis
(grille à rayer…), trop longs pour un jeu de classe : choisis une autre série » (au lieu de « pas
de question à corriger »). Inchangé : séries ordinaires, évaluations, révisions, Mathoux. Question :
blocs de défi = `rayer`, `labyrinthe` (reco) ; `yohaku`, `robot`, `echiquier`, `motif`, `tortue`
restent (peuvent être courts).

**Écriture.** `CHALLENGE_KINDS` (`src/lib/class-game/rules.ts`) ; `drawGameQuestions` rend
`{ questions, skippedChallenges }` ; `noQuestionMessage` (refus nommé) pour le Czar et le Grand
Prix ; docs `bataille-czar.md`, `grand-prix.md`. Sonde sur les 4 575 modèles publiés : tous les
modèles à geste de défi détectés (rayer 6/6, tortue 11/11, motif 3/3, labyrinthe 3/4, robot 5/7) ;
les 3 non détectés montrent le bloc sans geste (30 à 60 s) et restent, comme voulu.
`code-reviewer` : un finding retenu (défi + carte de cours → le message disait « que des
défis ») : corrigé (`skippedOthers`, test). Suite possible (non faite) : griser la carte du jeu côté prof pour un panier de défis seuls
(`classGameDisabledReason`), comme pour les cartes de cours.

## Étape 2 : Descente

**Relevé (2026-12-19).** Le défi **n'y passe pas**, et rien n'est à coder pour l'en écarter. Le
combat ne prend que des questions courtes (règle de David du 2026-11-18 : une case ou un QCM, pas
de chrono, rythme du combat), par **liste blanche** de blocs (`ALLOWED_FENCES` de
`src/lib/descente/combat-templates.ts` : `choix`, `courbe`, `figure`, `python`, `solide`) : tout
autre bloc, connu ou futur, écarte le modèle, deux fois (`isCombatTemplate` à l'apparition des
Bêtes, `isCombatInstance` au tirage, qui refuse aussi `blank.construire`). `rayer`, et demain les
Épures et les Péages, en sont donc exclus d'office, même les 3 modèles qui montrent la grille
sans geste. `CHALLENGE_KINDS` n'y sert pas. La Descente n'est pas ouverte (étape 4 à faire).

**Écart avec la décision du 2026-12-19** ([jeux-mathematiques-idees.md](jeux-mathematiques-idees.md) :
« un coup possible dans la Descente ») → question posée à David : 1 laisser les défis hors du
combat et corriger la phrase (reco) ; 2 un coup à part « défi », qui fait beaucoup de dégâts,
après l'ouverture de la Descente (futur chantier) ; 3 défi réservé à la grosse Bête. **David :
« oui » à la reco → 1.** Faits : phrases corrigées dans `jeux-mathematiques-idees.md`, ligne dans
`docs/systeme/descente.md` (décisions), coup défi noté dans `futurs-chantiers.md`.

## Étape 3 : récréation

**Relevé (2026-12-19).** Catalogue : `src/routes/(public)/games/+page.svelte` (liste en dur ; Trio,
2048, Mathémo, Démineur, Polonais masqué, jouables sans compte). Gidouilles : `record_game_reward`
→ `credit_daily_game_reward` (liste blanche de types : `minesweeper`, `riddle`, `2048`, `mathemo`),
1 à la première victoire du jour **par jeu**, plus la meilleure partie de la semaine (≤ 8, valeur
calculée par le serveur) ; « Comment étendre » de `jeux-et-economie.md` donne le chemin (migration,
client service). Classements : `game_leaderboard` (classe / niveau / école, `my_school()`) ;
énigmes : `riddle_school_leaderboard` (prénom seul). **Aucun jeu « du jour »** hors de l'énigme
du jour (cron). Réponses de récréation : ne comptent pas comme travail. Moteur `rayer` : TS pur,
tiré d'une **graine** (`tirerGrille`), une seule solution garantie, juge sur les totaux
(`rayerAnswerVerdict`) → une grille se rejoue à l'identique côté serveur : la victoire est
**vérifiable** (graine + cases rayées), mieux que 2048 ou Mathémo (score déclaré).

**Questions posées à David** : Q1 compte comme travail ? (reco non) · Q2 sans compte ? (reco oui,
gains et classement connecté) · Q3 campagne : suite de grilles de plus en plus dures, avancement
dans le navigateur (reco) ou en base · Q4 Compte du jour : la même grille pour tous, classement de
l'école au nombre de Comptes du jour réussis dans le mois, sans temps (reco) · Q5 gidouilles :
type `comptes` dans la liste blanche, victoire revérifiée par le serveur (reco). **David : « je te
suis » → les cinq recos.**

**Phase 0 (écrite le 2026-12-19, à valider).**

_Où._ Carte « Les Comptes de Mère Ubu » au catalogue « Jeux », page `/games/comptes` (publique).
Deux entrées : « Campagne » et « Compte du jour ». Décor : Mère Ubu a trouvé des écritures
falsifiées dans les registres d'Empoche-les-Bains ; règle et grille jamais déguisées (« Raye les
nombres en trop : chaque ligne et chaque colonne doit donner son total »). Grille = le bloc `rayer`
existant (`RayerGrille`, juge `rayerAnswerVerdict`), rien de neuf à dessiner.

_Campagne._ 15 registres à graine fixe (les mêmes pour tous), du plus simple au plus dur : 1–3 :
3 × 3 entiers de 1 à 9 ; 4–6 : 4 × 4 entiers de 1 à 9 ; 7–9 : 5 × 5 entiers de 1 à 20 ; 10–12 : 4 × 4
décimaux ; 13–15 : 5 × 5 relatifs de −9 à 9 ; ensuite « Registre libre » : une grille neuve à
chaque partie (5 × 5 relatifs). Le registre suivant s'ouvre quand le précédent est réussi ; tout
registre réussi se rejoue. Avancement **dans le navigateur** (Q3) : sur un autre appareil, on repart
du registre 1.

_Compte du jour._ Élève connecté seulement. Une grille 5 × 5 d'entiers de 1 à 9, la même pour tous,
tirée de la date (Paris). Réussi : « Compte du jour réussi », puis rejouable sans gain de plus.
Classement de l'école : élèves de **son école**, prénom seul, nombre de Comptes du jour réussis
**dans le mois** ; jamais de temps ni de série de jours.

_Gains (Q5)._ Grille réussie par un élève connecté : le navigateur envoie la grille (registre n°,
graine du registre libre, ou date) et les cases rayées ; le serveur **retire la grille de la graine et
la rejuge**. Juste : `record_game_reward` type `comptes` (1 gidouille à la première réussite du jour,
campagne ou Compte du jour confondus), valeur pour le bonus de la semaine : 1 / 2 / 4 / 5 / 6 par
palier de registres, 6 pour le registre libre, 4 pour le Compte du jour.

_Limites._ Sans compte : campagne jouable, « Connecte-toi pour gagner des gidouilles et jouer le
Compte du jour ». Sans consentement parental : campagne jouable, ni gain ni Compte du jour
(« Consentement parental requis pour cette action »). Un prof ou un parent connecté : joue, ne
gagne rien. Grille réussie deux fois le même jour : la 2e ne rapporte rien. Compte du jour commencé
la veille et validé après minuit : « Ce Compte était celui d'hier : voici celui du jour », rien
d'enregistré. Solutions des registres fixes copiables entre élèves : gain plafonné à 1 par jour,
accepté.

_Erreurs._ Grille fausse : le message du juge (« La 1re ligne et la 2e colonne ne donnent pas leur
total. »), rien de perdu, on continue. Envoi forgé (cases qui ne résolvent pas, registre inconnu,
graine hors bornes) : 400, rien versé. Serveur en panne : la réussite reste affichée,
« Gidouille non enregistrée, réessaie plus tard ».

_Base (question d'accès)._ Nouveau : le type `comptes` dans la liste blanche ; une table des Comptes
du jour réussis (élève, date), écrite par le serveur seul ; le classement par une fonction bornée à
l'école. **Qui pourra lire quoi, qu'il ne pouvait pas lire avant ?** Un élève : le prénom et le
nombre de Comptes du jour réussis ce mois des élèves de son école (comme pour les énigmes) ; ses
propres lignes. Personne d'une autre école ; ni prof ni admin de plus que ce qu'ils voient des
énigmes. Export RGPD : la table ajoutée à `GET /api/account/export`.

_Compendium._ Ligne 🟡 à la fiche de Mère Ubu, « Quand elle intervient » : « Les Comptes de Mère Ubu
(Arène des Polonais) ».

_Hors périmètre._ Ni travail compté (Q1), ni chrono, ni duel, ni aide payante.

**David : « oui » (phase 0 et question d'accès, 2026-12-19).** Choix de Claude à l'écriture : le classement ne rend ni `student_id` ni
autre colonne que rang, prénom, nombre, `is_me` (plus strict que celui des énigmes).

**Écriture (2026-12-19).** Module partagé `src/lib/games/comptes/comptes.ts` (registres à
graine fixe 7301 à 7315, libre, jour = date de Paris ; `jugerComptes` = juge du bloc), avancement
`progression.ts` (localStorage), `ComptesPartie.svelte`, page `/games/comptes` (+ catalogue,
sitemap), route `POST /api/games/comptes` → `src/lib/server/games/comptes.ts` (grille retirée et
rejugée ; 409 `compte_perime` ; `recompense` versee / deja_gagnee / sans_ecole / echec ; 20 par
minute), migration `20261219210445`, export RGPD `gaming.comptes_du_jour`, Compendium (fiche de
Mère Ubu). Vu à l'écran (iPhone, élève local) : registre 1 faux puis juste, +1 gidouille, Compte
du jour gardé, classement.
`code-reviewer` : messages de la page faux ou muets (échec de la récompense, Compte d'hier,
« réussi » affiché avant le serveur) → corrigés, test de composant. `security-auditor` : accès
conforme à la question d'accès ; **course mesurée** sur la gidouille du jour (12 appels
simultanés, 12 gidouilles, défaut ancien qui touchait aussi 2048, Mathémo, démineur, énigmes) →
verrou consultatif dans `credit_daily_game_reward`, test rouge puis vert ; route sans limite de
débit → 20 par minute. **Limite à trancher par David** : le serveur ne sait pas quels registres
l'élève a ouverts (avancement dans le navigateur, phase 0 Q3) ; la solution d'un registre se
calcule depuis le code de la page : un élève averti peut viser le registre 15 (bonus de semaine 6)
sans jouer la campagne. Gain borné (1 par jour, 6 par semaine) ; documenté dans
`jeux-et-economie.md`.
**Tranché par David le 2026-12-19** : limite gardée telle quelle, rien à changer (gain
borné, moins large que la confiance faite à 2048 et Mathémo, chaque bonus visible au journal
des gidouilles).

## Historique

- 2026-12-19 : étape 2 tranchée, défis hors de la Descente (doc seule).
- 2026-12-19 : étape 1 mergée (#4333).
- 2026-12-19 : rouvert après la clôture (#4324).
