# 0052 — Grand Prix : réponses corrigées par le serveur, course effacée après coup

- **Statut** : acceptée — élargit l'[ADR 0015](0015-evaluation-notee-correction-serveur.md) au Grand
  Prix ([ADR 0051](0051-grand-prix-sixieme-forme-de-serie.md)) ; chantier `course-chevaux`
- **Date** : 2026-12-10 · **Décidée par** : David

## Contexte

L'ADR 0015 réserve la correction par le serveur aux évaluations ; partout ailleurs, Course aux nombres
comprise, la réponse est corrigée sur l'appareil de l'élève (ADR 0001). Le Grand Prix se joue devant
toute la classe, sans rien à gagner. Il réunit des élèves mineurs en temps réel.

## Décision

1. **Les réponses d'un Grand Prix sont corrigées par le serveur** ; c'est ce verdict qui fait
   avancer l'écurie ou trébucher le cavalier.
2. **Les réponses comptent dans le suivi de l'élève**, comme dans les autres formes de série
   (traces, révisions).
3. **Seuls les élèves connectés de la classe choisie** par le prof au lancement rejoignent la course ;
   le code n'ouvre que la bonne page.
4. **La course est effacée quelques heures après la fin** (écuries, noms de course, positions) ;
   seules restent les traces des réponses.
5. **Question d'accès** : pendant la course, un élève voit les noms de course et l'avancée des
   écuries, jamais un prénom ni la réponse d'un autre élève ; le prof voit qui est qui.

## Écarté

- **Correction sur l'appareil** (ADR 0001) : un tricheur gâcherait la course de toute la classe.
- **Course sans trace** (« ce n'est qu'un jeu ») : les réponses sont du vrai travail sur la série.
- **Rejoindre avec le seul code**, sans compte ni classe.
- **Historique des courses pour le prof** (écuries, foulées par élève) : moins de données gardées sur
  des mineurs.

## Conséquences

- L'ADR 0015 ne vaut plus pour les seules évaluations : le Grand Prix s'y ajoute. Les autres formes
  de série restent corrigées sur l'appareil.
- Les questions doivent pouvoir être tirées et corrigées côté serveur avec la graine de la course
  (mêmes questions pour tous).
- Une tâche d'effacement des courses finies est à prévoir.
