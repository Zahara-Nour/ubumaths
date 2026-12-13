---
couvre:
  - supabase/migrations/20261213113628_czar_base.sql
  - tests/integration/czar-base.test.ts
  - tests/integration/czar-serveur.test.ts
  - tests/integration/czar-parcours.test.ts
  - 'src/lib/czar/**'
  - 'src/lib/server/czar/**'
  - src/lib/server/validation/czar.ts
  - 'src/routes/api/czar/**'
verifie: 2026-12-13
---

# La Bataille contre le Czar — toute la classe contre un monstre

Septième forme de série ([ADR 0056](../adr/0056-bataille-contre-le-czar-septieme-forme-de-serie.md)),
chantier `boss` (journal : `docs/wip/boss-progress.md`). Le prof lance la bataille en classe ;
ses élèves la rejoignent par un code ; le Czar Alexis, projeté au tableau, a des points de vie (PV)
= élèves inscrits au départ × longueur (courte 3, normale 5, longue 8). Chaque bonne réponse lui
retire 1 PV, une erreur ne lui en rend aucun (l'élève voit la correction et attend 3 s). La classe
gagne si le Czar tombe à 0 avant la fin du sablier (5, 8 ou 12 min) ; sinon, défaite, et le
tableau montre ce qui manquait. Chacun va à son rythme : mêmes questions, même ordre.

**État** : base (PR 2) et serveur (PR 3) livrés ; écrans (PR 4) et effacement nocturne (PR 5) à
venir. Sans écran, personne ne lance encore de bataille.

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

## Annonces

`src/lib/server/czar/announce.ts` (annonceur commun `src/lib/server/class-game/announce.ts`,
`private: true`) : `fighter_joined` (nombre d'inscrits), `started` (PV, fin du sablier), `hit`
(PV restants, coups justes seulement), `finished` (issue, PV, arrêt ou non), `abandoned`,
`flagged` (nombre de signalements). Jamais un nom ni un identifiant d'élève ; **une erreur n'est
jamais annoncée** (décision de David du 2026-12-13). La fin au sablier vide est annoncée par la
relecture ou la réponse qui la constate ; un écran compte aussi le temps et relit à `endsAt` + 2 s.

## Tests

`tests/integration/czar-base.test.ts` (droits, canal), `czar-serveur.test.ts` (fonctions SQL),
`czar-parcours.test.ts` (module serveur de bout en bout, une seule partie par classe dans les deux
sens, double envoi simultané, sablier vide) ; unitaires `src/lib/server/czar/__tests__/`.
