# Chantier `horaires-cours-particuliers`

## Reprendre ici

_Mis à jour le 2026-12-27, phase 0 écrite._

- **État** : comportements écrits, rien de codé · **Prochaine action** : après validation, PR 1 (tests d'abord) · **En attente de David** : Q1 (vacances scolaires), puis validation de la phase 0 · **Pièges en cours** : la grille affichée au prof est celle de l'école de SON profil, pas de la classe ; `parcours-inscription` (PR 2) touche aussi Akadada et le carnet de liaison : relire son journal avant de coder · **Worktree / branche** : aucun

## Demande de David (2026-12-27)

En cours particulier (école Akadada), les cours durent une heure et commencent à n'importe quelle
heure. Certains élèves ont une heure fixe chaque semaine ; d'autres changent souvent, ou viennent
quelques fois sur une courte période. David tient son agenda personnel dans Calendrier (Apple) et
veut l'articuler avec les cours du site.

## Décisions de David

- **D1** : cours réguliers ET cours ponctuels, les deux sont nécessaires.
- **D2** : les prochains cours sont vus par le prof, l'élève et le parent (carnet de liaison).
- **D3** : en ajoutant un cours, David voit les heures déjà prises dans son agenda Apple, lu par le
  lien « Calendrier public » d'iCloud (répondu « ok » à cette proposition).

## Question ouverte

- **Q1** : un cours régulier a-t-il lieu pendant les vacances scolaires ?

## Phase 0 : comportements (à valider)

**S1. Ajouter un cours.** Classe d'Akadada : une liste « Prochains cours » remplace la grille.
« Ajouter un cours » : date (tous les jours, week-end compris), heure de début libre, durée (1 h par
défaut), « une seule fois » ou « chaque semaine » avec une date de fin facultative.

**S2. Modifier.** Un cours ponctuel se déplace ou s'annule. Pour un cours régulier : « ce cours
seulement » ou « celui-ci et les suivants ». Les cours passés ne changent jamais.

**S3. Qui voit.** L'élève voit les prochains cours de sa classe dans son espace, le parent dans le
carnet de liaison : date, heures, et « déplacé » ou « annulé ». Rien d'autre.

**S4. Cahier de texte.** Les jours de cours et les échéances de devoirs suivent les dates réelles :
cours ponctuels et déplacés compris, cours annulés exclus.

**S5. De Chiphre vers Apple.** Un lien d'abonnement privé, donné une fois au prof, à ajouter dans
Calendrier. Il contient les cours d'Akadada, sans nom d'élève (nom de la classe seulement). Un bouton
le remplace : l'ancien lien cesse alors de marcher.

**S6. D'Apple vers Chiphre.** Le prof colle un ou plusieurs liens « Calendrier public ». En ajoutant
un cours, il voit la journée : « occupé » de telle heure à telle heure, et ses autres cours. Les
titres ne sont ni affichés ni enregistrés.

**Limites**

- Heure déjà prise : avertissement, jamais un blocage.
- Rendez-vous d'une journée entière : signalé à part, sans marquer toute la journée occupée.
- Heures données à l'heure de Paris, changements d'heure compris.
- Les cours de Chiphre abonnés dans Apple ne doivent pas revenir en double comme « occupé ».
- Les classes du lycée gardent leur grille et leurs créneaux.

**Erreurs**

- Agenda Apple illisible : « Agenda indisponible », jamais une journée présentée comme libre ; le
  cours peut quand même être ajouté.
- Lien collé qui n'est pas un calendrier iCloud : refusé, avec l'explication.
- Lien d'abonnement remplacé ou faux : page introuvable, sans rien révéler.

**Question d'accès** : l'élève lit les prochains cours de sa classe active, le parent ceux de la
classe de son enfant par le lien du carnet (D2). Les liens iCloud et les « occupé » : le prof seul.
Quiconque a le lien d'abonnement lit les heures et les noms de classes.

## Découpage proposé

- **PR 1** : cours ponctuels et réguliers, page du prof, cahier de texte (S1, S2, S4).
- **PR 2** : vue de l'élève et du parent (S3).
- **PR 3** : abonnement dans Apple (S5).
- **PR 4** : heures prises dans l'agenda Apple (S6).

Chaque PR : tests d'intégration, `code-reviewer` et `security-auditor`.

## Constats (code et prod lus le 2026-12-27)

1. `dashboard/teacher/classes/+page.server.ts` charge l'école de `profile.school_id` et la page dessine
   ses heures sous toutes les classes. Les classes d'Akadada montrent donc la grille du lycée.
2. Akadada n'a aucune heure réglée et aucun créneau enregistré : rien à réparer ni à reprendre.
3. `class_schedules` ne connaît qu'un jour de semaine et deux heures, sans date. Lu aussi par
   `class-sessions.ts`, `journal.ts`, `student-today.ts`, les deux routes `api/whiteboard/classes-*`
   et des fonctions SQL (cahier, bilan quotidien) : à relire une par une en PR 1.
4. Aucun export ni lecture de calendrier n'existe dans le code.
5. S6 fait lire au serveur une adresse saisie : n'accepter que les hôtes iCloud, redirections
   comprises, avec une taille et une durée limitées. Le délai de mise à jour d'iCloud reste à mesurer.
6. Le lien iCloud est un secret : illisible par l'élève et le parent, absent des journaux.
