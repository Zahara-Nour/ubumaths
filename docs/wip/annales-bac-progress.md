# Chantier annales-bac — importer les annales du bac et revoir le classement des exercices

## Reprendre ici

- **État** : phase 0, rien n'est codé. B, D, E, F tranchés ; tour 1 de A/C répondu (catégories Technique · Application · Synthèse · Recherche, pas de difficulté, tags hors chantier).
- **Prochaine action** : consigner la réponse à Q7, puis poser Q8 seule, puis Q9 seule (une par une, tenants et aboutissants).
- **En attente de David** : sa réponse à Q7 (filtres de recherche).
- **Pièges** : `extern/` est ignoré par git, donc depuis ce worktree il faut le chemin absolu `/Users/david/Coding/js/ubumaths/extern/banque-bac/`. Ne jamais nommer la plateforme d'origine (hook `nom-interdit`). Les corrigés ont été retirés exprès : ne pas les re-télécharger.
- **Worktree** : `/Users/david/Coding/js/ubumaths-wt-annales-bac`, branche `feat/annales-bac`.

## But

1. Importer dans Chiphre les exercices des annales du bac (spécialité Terminale, 2021–2026, 445 exercices découpés).
2. En profiter pour revoir le classement des exercices, que David trouve bancal.

## Matière première

- Énoncés : `extern/banque-bac/<année>/tex/` (LaTeX) et `typ/` (Typst), sujets entiers dans `archives/`.
  Transcription d'origine : APMEP. Corrigés retirés (décision E).
- Index et tags par thème : `extern/banque-exercices/src/json/dictionnaireBAC.ts`.

## Décisions (David, 2026-12-20)

| Sujet                  | Décision                                                                                                                                                                                          |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| B. Source d'une annale | Une fiche **sujet d'examen** structurée (examen, année, mois, centre, jour) qui regroupe ses exercices numérotés ; le texte de source s'en déduit. Texte libre gardé pour les sources sans sujet. |
| D. Volume              | **2025 d'abord** (76 exercices) pour roder, puis le reste par gros lots.                                                                                                                          |
| E. Correction          | Import **sans correction**, en brouillon visible du prof seulement ; corrections rédigées par nous au fil de l'eau, avec une liste « annales sans correction ».                                   |
| F. Texte               | Mots et formules repris (texte officiel du sujet), vérifiés contre le PDF officiel ; mise en forme recréée dans notre format ; **figures refaites** avec nos outils.                              |
| A. Classement          | **À étudier ensemble en détail** (pas de reclassement décidé).                                                                                                                                    |
| C. Catégorie           | **À réfléchir en profondeur** pour qu'elle soit cohérente et vraiment utile.                                                                                                                      |

## Mesures (prod, lecture seule, 2026-12-20)

- 487 exercices. Catégories : automatisme 304, application 168, synthèse 10, recherche 5. Le code en
  propose 9 (`EXERCISE_CATEGORIES`, `src/lib/exercises/types.ts`) ; 5 ne servent jamais (adaptation,
  tâche complexe, situation-problème, challenge, mission).
- Rien ne dépend de la catégorie, sauf l'affichage (page élève, PDF, bibliothèque) et un filtre.
- Catégorie d'exercice et catégorie de la fiche qui l'utilise : « Entraînement technique » ← automatisme
  240, application 28, recherche 4 ; « Applications » ← application 125 ; « Automatismes » ←
  automatisme 71 ; « Révisions » ← application 24, automatisme 16. **« Automatisme » a donc deux sens**
  pour un exercice : exercice technique d'entraînement, ou automatisme au sens des fiches d'automatismes.
- `topic` (texte libre) encore rempli sur les 487 exercices ; 124 exercices sans notion de l'arbre
  (88 automatismes, 36 applications) ; « BAC » et « Concours général » employés comme `topic`.
- Tags d'exercices surtout de contenu (« polynômes du second degré » 34, « dérivée » 21, « intégration »
  13), contre l'ADR 0019 (tag = mot transversal).
- Source : 11 exercices sur 487 ; types de source : Bac, Concours, Épreuve anticipée.
- **Ni la bibliothèque** (`/dashboard/teacher/contenu/exercices`) **ni le sélecteur d'exercices d'une
  fiche** (`ExerciseSelector.svelte`) ne filtrent par notion ni par source : l'arbre est saisi mais ne
  sert pas à retrouver un exercice.

## Phase 0 — tour 1 (réponses de David, 2026-12-20)

| Question                      | Réponse                                                                                                                                                                                                                      |
| ----------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Q1. À quoi sert le classement | **Retrouver vite un exercice en composant une fiche** d'abord ; bilans en bonus ; presque rien pour l'élève.                                                                                                                 |
| Q2. La catégorie répond à     | **Le genre de tâche** (pas le moment dans le chapitre, pas de suppression).                                                                                                                                                  |
| Q3. Liste des catégories      | **Technique** (l'actuel « automatisme », renommé) · **Application** · **Synthèse** · **Recherche** ; les 5 valeurs jamais employées disparaissent. David veut aussi **pouvoir filtrer les QCM** : comment le noter → tour 2. |
| Q4. Tags                      | **Hors de ce chantier** : rouvrir un chantier dédié aux tags, à revoir complètement (doublons avec le classement). Inscrit dans `futurs-chantiers.md`.                                                                       |
| Q5. Difficulté d'un exercice  | **Non** : la difficulté est subjective.                                                                                                                                                                                      |

## Phase 0 — tour 2

Posé le 2026-12-20 : marquer un QCM, filtres de recherche, niveau d'un exercice, rangement d'une annale dans l'arbre.

- **Q6 (David, 2026-12-20)** : le besoin est de repérer les exercices officiels du bac **en forme de QCM**
  (transversaux, entraînement particulier), pas « contient un bloc `choix` ». Décision : un champ
  **format** posé exprès — **Classique** (défaut) · **QCM** · **Vrai ou faux** ; filtre « Format ».
  À l'import : QCM si tag `QCM` de l'index (42 annales) ou énoncé « questionnaire à choix multiples » ;
  Vrai ou faux si « indiquer si elle est vraie ou fausse » (~46 énoncés) ; David vérifie à la relecture.
  Terme ajouté à `CONTEXT.md`.
- **Méthode (David)** : les questions suivantes **une par une**, en expliquant les tenants et aboutissants.
- Q7 (filtres) posée seule ; Q8 (niveau) et Q9 (rangement d'une annale) suivront.
