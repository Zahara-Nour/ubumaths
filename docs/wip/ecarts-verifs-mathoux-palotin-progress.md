---
title: Écarts, lot verifs-mathoux-palotin (E114, E115) — journal
date: 2026-12-20
status: en cours
---

## Reprendre ici

_Mis à jour le 2026-12-20, les 14 lignes regardées._

- **État** : E114 et E115 regardés en entier (constats ci-dessous) ; défauts inscrits : V346, V347, V348, V349 (à ranger par la prochaine session) ; spec `e2e/verifs/mathoux-palotin-ecran.spec.ts` (14 tests verts) + 2 tests #2595 dans `palotin-paquet7.spec.ts` · **Prochaine action** : PR des tests, merge, puis barrer E114 E115 au registre et clore le lot · **En attente de David** : rien · **Pièges** : la spec et `gamification.spec.ts` partagent eleve10 à eleve15 (verrou `eleves-10-15`) ; le décor FSRS endort tous les Mathoux d'eleve14 (`withNothingDue` repousse ses révisions) · **Worktree / branche** : `../ubumaths-wt-ecarts-verifs-mathoux-palotin`, `fix/ecarts-verifs-mathoux-palotin`, serveur port 5189

---

## Les lignes à regarder

Détail : `git show ed589a513e:docs/wip/verifications-manuelles.md`.

### E114 · Mathoux

1. #1747 : réveil d'un Mathou décoré, lunettes et chapeau qui reviennent en fondu ; transformation animée d'un matou qui grandit avec un chapeau.
2. #1681 : race Matouriciel, motif gardé, panse vide.
3. #1582 : croissance (bond, confettis) et étoile (bond) sur la carte de fin de séance.
4. #1493, #1494 : Chatterie en clair et sombre (couronne, fraise, bâton, bonnet) ; point acquis puis raté deux fois (garde son stade, s'endort) ; notion acquise (★ et nom de la classe).
5. #1498 : Mathou endormi sans carte due, seul « Réveiller » (ouvre l'Entraînement).
6. #1685, #1689 : « +2 gidouilles pour ta révision du jour » en fin de paquet de révision.

### E115 · Palotin

1. #2595 : 5 réponses de Contrôle blanc le même jour, pas de fête.
2. #2544 : écusson de la pièce Cotice ; bulles de la maison (accueil, Chatterie) ; annonce de la sieste avec de vrais Mathoux endormis.
3. #1580 : bond sur une bonne réponse ; « déterminé » après une Constance perdue ; quiz de choix.
4. #1575 : annonce de fin de séance d'un lycéen ; bulle du Palotin après une évaluation.
5. #1471 : Pansées de la révision espacée (+20 une fois par jour) ; widget à jour sans recharger.
6. #1484 : tableau du prof, Constance à 0 (semaine passée non tenue).

## Constats

Spec du lot : `e2e/verifs/mathoux-palotin-ecran.spec.ts` (eleve10 à eleve15, verrou `eleves-10-15`,
état remis après) ; #2595 ajouté à `e2e/verifs/palotin-paquet7.spec.ts`. Serveur du worktree :
port 5189 (`VERIFS_PORT=5189 pnpm test:verifs mathoux-palotin-ecran --project=ordi-chrome`).

### E115

- **#1484 ✓** : eleve12, 3 semaines tenues mais dernière semaine enregistrée il y a deux semaines →
  « 0 sem. » ; eleve11, 2 semaines en cours → « 2 sem. » ; moyennes de classe cohérentes (0 et 0,5).
- **#2595 ✓, ligne corrigée** : la ligne restante disait « 5 réponses de Contrôle blanc… sans
  fête ». Faux : la décision N3 de `regularite` compte le Contrôle blanc comme travail autonome
  (la ligne d'origine du 2026-11-12 disait « hors contrôle »). Vérifié : 5 réponses de Contrôle
  blanc → « La semaine démarre, et elle démarre fort ! » à l'accueil ; 5 traces de contrôle (lieu
  `evaluation`) → rien, ni à l'accueil ni sur une page de passage. Deux tests ajoutés à
  `palotin-paquet7.spec.ts`.
- **#2544 ✓** : écusson Cotice (diagonale) lisible en clair et en sombre ; sieste réelle (eleve12,
  7 Mathoux endormis) : « 7 Mathoux font la sieste. » + « Aller à la Chatterie » sur Mes cours ;
  bulles de la maison : annonce de la sieste à l'accueil, salutation à la Chatterie.
  **Défaut** : le Palotin (et sa bulle sur les pages de passage) passe au-dessus du voile de la
  fenêtre « As-tu 15 ans ou plus ? » → **V348**.
- **#1580** : réaction en séance (5 réussites d'affilée, Contrôle blanc) : le Palotin entre
  (`happy`, bond), dit sa réplique, repart en ~3 s, la question suivante attend. **Défaut** : rien
  ne se voit, le calque `.series-fullscreen` (z 50, plein écran du 2026-12-09, `633f5f0fbc`)
  recouvre `PalotinPresence` (z 40) ; l'écusson de séance est caché aussi → **V346**.
  « Déterminé après une Constance perdue » : périmé (R1/R2 du 2026-11-12 : aucune réplique de
  semaine ratée, testé par `palotin-paquet7` #2589). Quiz de choix ✓ de bout en bout, mais
  **accents manquants** (« Reponds a », « te resiste », « jusqu'a ce que ca », « suggere »,
  « preferes » : `PalotinQuiz.svelte`, `PalotinResult.svelte`, `buddy-quiz.ts`) → **V347**.
- **#1575 ✓** : fin de Contrôle blanc d'un élève de 1re spé (eleve11) : « Un chaton est né à la
  Chatterie : Scalairon ! », le chaton apparaît animé ; nouveauté qu'aucun écran de fin n'a montrée
  (cas d'une évaluation) : le Palotin la dit à l'accueil, « Un chaton est né… +3 gidouilles… ».
- **#1471 ✓** : 10 cartes révisées (paquet de 10 modèles posé par la spec) → « Giron a gagné 20
  pansées » ; sans recharger, l'état du Palotin (écusson de la page) dit les pansées d'après
  (« Tour de panse 6, 81 / 100 »). « Voici votre résumé » au vouvoiement → **V349**.

### E114

- **#1493 #1494 ✓** : grand matou éveillé (eleve14, « Radical ») : couronne, fraise (collerette),
  bâton, rayons ; « ★ 3e » ; endormi : bonnet et « zz » ; clair et sombre lisibles. Point acquis
  perdu (régime diversité, plus acquis) → « Grand matou » gardé, « Fait la sieste ».
- **#1498 ✓** : ce même Mathou endormi, sans carte due : « Réveiller » seul (pas de « Faire
  grandir »), qui ouvre l'Entraînement (`/automaths/test`, « C'est parti ! »).
- **#1685 #1689 ✓** : « +2 gidouilles pour ta révision du jour » en fin de paquet (avec #1471).
- **#1681 ✓** : Matouriciel (branche Matrices, « Matricule ») : motif arlequin gardé, panse vide.
- **#1582 ✓** : croissance : bond, confettis, transformation matou → grand matou ; étoile : « Radical
  gagne l'étoile ★ 3e ! », un bond (planches d'images de la carte, ×4).
- **#1747 ✓** : réveil d'un grand matou à lunettes rondes et béret : bonnet présent, il s'envole, les
  yeux s'ouvrent, le béret revient en fondu ; un matou à béret qui grandit garde son béret.

## Revue (code-reviewer, Sonnet)

Corrigé : `srs_card_stats` des élèves photographiées et remises (les séances jouées écrivent les
stats des vrais modèles) ; remise par étapes isolées, échec à la fin ; décorations remises avant
les Mathoux (sinon chapeaux et lunettes remis à vide) ; #1582 et #1747 assertent la scène (texte,
`data-morph`, opacité finale du bonnet, du chapeau, des lunettes) ; #1484 sans moyennes de classe,
ligne de l'élève seule, Constance d'eleve11 et eleve12 remise à la fin du test ; #1471 n'efface
plus rien (il exige un jour sans révision ni gidouilles) ; ligne `rate_limits` retirée. Restes des
passages d'avant le correctif nettoyés à la main (6 stats créées) ; une stat d'eleve11 modifiée par
une vraie série reste (base locale fictive, `db:neuf` la remet).
