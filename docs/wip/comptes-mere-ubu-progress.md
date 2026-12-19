# Chantier `comptes-mere-ubu` (suite) : l'essai de toute la chaîne

Première partie (bloc ` ```rayer `, 6 modèles publiés : #4304, #4309, #4319) :
[journal archivé](../archive/wip/comptes-mere-ubu-progress.md). Clos trop tôt le 2026-12-19 :
David rappelle que ce défi est **le premier essai de toute la chaîne** (un défi = un bloc de
question, [jeux-mathematiques-idees.md](jeux-mathematiques-idees.md)) **et la référence** des
suivants (Épures d'Achras, Péages). Rouvert le 2026-12-19.

## Reprendre ici

_Mis à jour le 2026-12-19 : étape 1 mergée (#4333)._

- **État** : étape 1 faite (défis écartés du Czar et du Grand Prix, #4333 sur `main`, pas encore
  en prod) · **Prochaine action** : étape 2, relevé de la Descente (pas encore ouverte : comment
  elle tirera ses questions, un défi y a-t-il sa place, l'élève y joue seul), puis question à
  David · **En attente de David** : le `deploy:prod` qui livre #4333 (pas urgent) · **Pièges** :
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

## Historique

- 2026-12-19 : étape 1 mergée (#4333).
- 2026-12-19 : rouvert après la clôture (#4324).
