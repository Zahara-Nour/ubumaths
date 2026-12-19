# Chantier `comptes-mere-ubu` (suite) : l'essai de toute la chaîne

Première partie (bloc ` ```rayer `, 6 modèles publiés : #4304, #4309, #4319) :
[journal archivé](../archive/wip/comptes-mere-ubu-progress.md). Clos trop tôt le 2026-12-19 :
David rappelle que ce défi est **le premier essai de toute la chaîne** (un défi = un bloc de
question, [jeux-mathematiques-idees.md](jeux-mathematiques-idees.md)) **et la référence** des
suivants (Épures d'Achras, Péages). Rouvert le 2026-12-19.

## Reprendre ici

_Mis à jour le 2026-12-19 : chantier rouvert._

- **État** : bloc et 6 modèles en prod ; étape 1 : relevé fait, option 1 retenue (David) ·
  **Prochaine action** : coder l'étape 1 après validation de sa phase 0 · **En attente de
  David** : validation de la phase 0 de l'étape 1 et liste des blocs de défi (reco : `rayer`,
  `labyrinthe`) · **Pièges** : les séries de Czar et de Grand Prix doivent contenir des
  questions courtes à réussir ; un défi risque d'être long (remarque de David, 2026-12-19) ·
  **Worktree / branche** : aucun.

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

**Phase 0 (en attente de validation).** Le tirage commun écarte toute question qui contient un
bloc de défi (liste unique, à compléter par chaque nouveau défi). Nominal : série mixte → jeu
lancé, défis jamais tirés. Limite : série de défis seuls → refus « Cette série n'a que des défis
(grille à rayer…), trop longs pour un jeu de classe : choisis une autre série » (au lieu de « pas
de question à corriger »). Inchangé : séries ordinaires, évaluations, révisions, Mathoux. Question :
blocs de défi = `rayer`, `labyrinthe` (reco) ; `yohaku`, `robot`, `echiquier`, `motif`, `tortue`
restent (peuvent être courts).

## Historique

- 2026-12-19 : rouvert après la clôture (#4324).
