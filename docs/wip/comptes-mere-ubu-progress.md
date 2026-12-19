# Chantier `comptes-mere-ubu` (suite) : l'essai de toute la chaîne

Première partie (bloc ` ```rayer `, 6 modèles publiés : #4304, #4309, #4319) :
[journal archivé](../archive/wip/comptes-mere-ubu-progress.md). Clos trop tôt le 2026-12-19 :
David rappelle que ce défi est **le premier essai de toute la chaîne** (un défi = un bloc de
question, [jeux-mathematiques-idees.md](jeux-mathematiques-idees.md)) **et la référence** des
suivants (Épures d'Achras, Péages). Rouvert le 2026-12-19.

## Reprendre ici

_Mis à jour le 2026-12-19 : étape 3, relevé fait, questions de phase 0 posées à David._

- **État** : étapes 1 (défis écartés du Czar et du Grand Prix, #4333 sur `main`, pas encore en
  prod) et 2 (défis hors de la Descente, rien à coder) faites · **Prochaine action** : étape 3,
  écrire la phase 0 d'après les réponses (§ Étape 3) · **En attente de David** : Q1 à Q5 de l'étape 3 ; le `deploy:prod` qui livre #4333 (pas urgent) · **Pièges** :
  un défi = une **case** du bloc (`blank.construire`, `CHALLENGE_KINDS` de
  `src/lib/class-game/rules.ts`) ; un bloc montré sans geste reste dans les jeux · **Worktree /
  branche** : aucun.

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
type `comptes` dans la liste blanche, victoire revérifiée par le serveur (reco).

## Historique

- 2026-12-19 : étape 2 tranchée, défis hors de la Descente (doc seule).
- 2026-12-19 : étape 1 mergée (#4333).
- 2026-12-19 : rouvert après la clôture (#4324).
