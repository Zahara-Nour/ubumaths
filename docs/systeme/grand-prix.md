---
couvre:
  - 'src/lib/grand-prix/**'
  - 'src/lib/server/grand-prix/**'
  - src/lib/server/validation/grand-prix.ts
  - 'src/routes/api/grand-prix/**'
verifie: 2026-12-10
---

# Le Grand Prix de Phynances — course de chevaux en classe

> Décisions : [ADR 0051](../adr/0051-grand-prix-sixieme-forme-de-serie.md) (sixième forme de série,
> course individuelle en complément), [ADR 0052](../adr/0052-grand-prix-correction-serveur-course-ephemere.md)
> (correction par le serveur, course effacée après coup). Chantier et phase 0 :
> [course-chevaux-progress.md](../wip/course-chevaux-progress.md). Base et droits :
> [base-de-donnees.md](base-de-donnees.md) § Grand Prix ; canal : [realtime.md](realtime.md).

Le prof lance une course tirée d'une série pour une de ses classes ; les élèves rejoignent par un
code et répondent sur leur appareil ; la piste est projetée au tableau. **Aucun écran n'y mène
encore** (PR 3) : seul le serveur existe.

## Deux formes

- **Écuries** (`teams`, 2 à 6) : élèves répartis dans l'écurie la moins remplie ; la ligne d'une
  écurie vaut la longueur × ses cavaliers (3, 5 ou 8 bonnes réponses par cavalier en moyenne).
- **Individuelle** (`solo`, 8 cavaliers au plus) : un couloir par cavalier (une « écurie » d'un
  seul) ; ligne de 5, 10 ou 15 bonnes réponses.

Règles partagées par le serveur et les écrans : `src/lib/grand-prix/rules.ts` (longueurs, noms
des écuries, noms de course, classement par part de piste parcourue).

## Le serveur

`src/lib/server/grand-prix/race.ts`, appelé par les routes `/api/grand-prix/**` (`http.ts` : acteurs
de la session, erreurs) :

| Route                              | Qui               | Ce qu'elle fait                                                                                         |
| ---------------------------------- | ----------------- | ------------------------------------------------------------------------------------------------------- |
| `POST /api/grand-prix`             | prof              | Lance : questions tirées par tours (120 au moins), écuries, code ; classe déjà en course → cette course |
| `POST /api/grand-prix/join`        | élève             | Rejoint par le code (membre actif de la classe, au lobby) ; déjà inscrit → sa place                     |
| `GET /api/grand-prix/[id]/me`      | cavalier          | Son état : écurie, nom de course, question en cours, trébuchement, bilan de fin                         |
| `POST /api/grand-prix/[id]/start`  | prof de la course | Départ : écuries vides retirées, lignes figées                                                          |
| `POST /api/grand-prix/[id]/answer` | cavalier          | Réponse corrigée par le serveur : foulée, ou trébuchement et correction montrée                         |
| `POST /api/grand-prix/[id]/stop`   | prof de la course | Arrête : gagne la plus grande part de piste parcourue                                                   |
| `DELETE /api/grand-prix/[id]`      | prof de la course | Abandonne : course effacée, puis annoncée ; les traces restent                                          |

Écritures en service_role par les fonctions `grand_prix_*` (verrou de la course). Chaque réponse
laisse une trace `skill_attempts` au lieu `grand_prix` et une révision (FSRS), comme les autres
formes de série ; aucune séance `test_sessions` (réservées aux évaluations). Ni gidouille ni XP.

## Annonces

`announce.ts` diffuse sur le canal privé `grand-prix:<id>` (REST Realtime, `private: true`) :
`rider_joined`, `started`, `strides`, `finished`, `abandoned` — jamais un identifiant d'élève ni une
réponse. Non bloquantes ; elles peuvent arriver dans le désordre : un écran garde le **maximum** des
foulées reçues.

## Tests

`tests/integration/grand-prix-base.test.ts` (droits, canal), `grand-prix-serveur.test.ts`
(fonctions), `grand-prix-parcours.test.ts` (parcours complet) ; unitaires sous
`src/lib/grand-prix/__tests__/` et `src/lib/server/grand-prix/__tests__/`.
