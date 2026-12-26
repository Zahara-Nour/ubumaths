# 0055 — Un modèle de chapitre est balisé par ses points du programme

- **Statut** : acceptée — chantier `points-modele-chapitre` (journal
  [`docs/archive/wip/points-modele-chapitre-progress.md`](../archive/wip/points-modele-chapitre-progress.md), phase 0)
- **Date** : 2026-12-12 · **Décidée par** : David (option (a) du chantier `terminale-spe`, réponses aux
  questions Q1 à Q6)
- **Complète l'[ADR 0029](0029-le-modele-possede-son-contenu-le-chapitre-le-relie.md)** : le modèle
  possède son contenu ; il possède aussi la liste des points du programme qu'il traite.

## Contexte

Pour composer les séries d'un chapitre (skill `series-chapitre`), il faut savoir quels points du
programme il traite. La répartition des 326 points de Terminale spécialité entre les 14 modèles de
chapitre a été validée le 2026-12-12, mais elle ne vivait que dans un journal de chantier : rien dans
l'appli ne disait « ce modèle traite ces points ».

## Décision

Un **lien modèle de chapitre ↔ point du programme** (`chapter_template_points`), plusieurs à plusieurs,
de la même forme que les liens existants (modèle de questions, exercice, cahier de texte ↔ point).

| Sujet                           | Décision                                                                                                         |
| ------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| Qui lit, qui écrit              | Comme le modèle : **son auteur et l'admin**. Aucun élève, aucun autre prof, aucun lien de consultation           |
| Un point dans plusieurs modèles | **Permis** ; à l'ajout, la page dit dans quels autres modèles du prof il est déjà                                |
| Point archivé                   | Reste relié, affiché « archivé » ; on ne l'ajoute plus, on peut le retirer                                       |
| Ordre                           | Celui du programme, jamais choisi à la main                                                                      |
| Chapitre de classe lié          | **N'affiche pas** les points (rouvrir si besoin)                                                                 |
| Suivi du programme              | **Aucun effet** : « ce chapitre traite ce point » ≠ « la classe l'a fait » ; le cahier de texte nourrit le suivi |
| Supprimer un modèle             | Emporte ses liens                                                                                                |
| Supprimer un point relié        | Compté par la garde de suppression (on l'archive plutôt)                                                         |

Personne ne gagne d'accès : un lien se lit exactement comme le modèle qui le porte.

## Écarté

- **La répartition dans un journal de chantier seulement** (option (b)) : rien ne la relie à
  l'appli, et elle se perd à l'archivage du journal.
- **Déduire les points des séries du modèle** (par les modèles de questions) : un chapitre traite
  aussi des points sans question (démonstrations, algorithmes), et la série vient après le balisage.
- **Compter le balisage comme couverture du programme** : le suivi dirait « fait » avant le cours.

## Conséquences

- Le skill `series-chapitre` lit les points d'un chapitre dans l'appli.
- Les 14 modèles de Terminale spécialité sont remplis par une migration de données, d'après la
  répartition validée (la rubrique du BO donne le chapitre, cinq exceptions).
