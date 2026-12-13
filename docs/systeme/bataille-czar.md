---
couvre:
  - supabase/migrations/20261213113628_czar_base.sql
  - tests/integration/czar-base.test.ts
  - tests/integration/czar-serveur.test.ts
  - tests/integration/czar-parcours.test.ts
  - supabase/migrations/20261213172204_czar_effacement_nocturne.sql
  - tests/integration/czar-effacement.test.ts
  - e2e/verifs/czar.spec.ts
  - 'src/lib/czar/**'
  - 'src/lib/server/czar/**'
  - src/lib/server/validation/czar.ts
  - 'src/routes/api/czar/**'
  - 'src/lib/components/czar/**'
  - 'src/routes/(protected)/czar/**'
  - 'src/routes/(protected)/dashboard/teacher/czar/**'
verifie: 2026-12-13
---

# La Bataille contre le Czar — toute la classe contre un monstre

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
(bataille entière jusqu'à la victoire, arrêt par le prof, lancement depuis le panier puis abandon ;
classe « Czar verifs », eleve26 et eleve27, verrou `eleves-26-27`).
