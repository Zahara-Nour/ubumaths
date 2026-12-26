# Chantier `donner-serie`

## Reprendre ici

_Mis à jour le 2026-12-26, code en ligne._

- **État** : PR 4593 mergée, migration `20261225104653` jouée en prod ; en ligne (la prod est en 0.180.0)
- **Prochaine action** : vérifier en prod que « Donner » s'affiche dans « Mes séries », puis clore le chantier (doc système déjà à jour, archiver ce journal)
- **En attente de David** : regarder « Mes séries » avec son compte prof (la session n'est pas connectée en prod)
- **Pièges** : une notification = un seul élève (sa ligne lui est lisible en entier) ; même défaut pour les contrôles, L265 au registre
- **Worktree / branche** : retirés au merge

## Demande et phase 0 (validées par David le 2026-12-25)

Donner une série à des élèves choisis (cours particuliers d'abord : chacun a sa classe d'un seul élève).

**Prof**

- Bouton « Donner » sur la carte de chaque série (« Mes séries »).
- Fenêtre : cocher un ou plusieurs élèves, rangés par classe ; échéance et consigne facultatives ; une
  notification par élève.
- La même fenêtre liste qui a déjà la série, avec son résultat, et « Retirer » (les réponses restent).
- Toute une classe : cahier de texte (ADR 0053) ; la fenêtre y renvoie.

**Élève**

- La série arrive dans « Mon travail » (échéance, consigne) ; s'ouvre en Saisie, nombres neufs à chaque fois.
- Non faite : « en retard » 30 jours. Sans échéance : reste jusqu'à ce qu'elle soit faite.

**« Fait » (choix B de David)** : toutes les questions répondues **dans le même passage**, même avec des
erreurs. Arrêt en route : reste à faire, on recommence du début.

- Le prof voit « fait mardi, 6 justes sur 10 », les modèles ratés, le premier résultat et le meilleur.
- L'élève voit « Fait, 6 sur 10 » et « Refaire ».
- Ce n'est pas une note : le navigateur corrige.

**Limites et erreurs**

- Déjà donnée : « L'a déjà ». Redonner = retirer d'abord ; l'avancement repart de zéro.
- Série modifiée : l'élève a la nouvelle version. Série donnée : suppression refusée.
- Aucun élève coché, échéance passée : refusé avec un message.

**Question d'accès** : l'élève lit ce qui lui est donné et ses passages, jamais ceux d'un autre ni qui d'autre
a la série ; le prof lit tout ; l'admin, un autre élève, un visiteur : rien.

## Choix techniques

- `series_assignments` (élève seulement, jamais une classe) et `series_assignment_runs` (un passage terminé),
  écrits par le serveur seul pour les passages, effacés avec l'affectation.
