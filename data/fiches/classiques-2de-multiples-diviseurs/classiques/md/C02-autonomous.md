Sous un code-barres, on lit ~13~ chiffres. Le dernier est la **clé de contrôle** : elle sert à repérer les erreurs de lecture.

Voici comment on calcule la clé. On multiplie les ~12~ premiers chiffres, de gauche à droite, par ~1~, ~3~, ~1~, ~3~, et ainsi de suite jusqu'au douzième. On note ~S~ la somme des résultats. La clé est le chiffre qu'il faut ajouter à ~S~ pour obtenir un multiple de ~10~.

Un code est **valable** quand le total « ~S~ + clé » est un multiple de ~10~.

1. Les ~12~ premiers chiffres d'un code sont 204713560928. Calculer sa clé.
2. Sur un code valable, le quatrième chiffre est illisible. On note ~x~ ce chiffre et on écrit le code 210x463052182. Retrouver ~x~. Expliquer pourquoi on peut toujours retrouver un chiffre effacé à cette place, quel que soit le code.
3. Un lecteur se trompe sur un seul des ~13~ chiffres d'un code valable.
   a. Démontrer que l'erreur est toujours repérée. On pourra noter ~t~ la différence « chiffre lu − vrai chiffre ».
   b. Est-ce encore vrai si on remplace le coefficient ~3~ par ~2~ ?
4. En tapant un code valable à la main, on échange deux chiffres voisins différents parmi les ~12~ premiers. On les note ~a~ et ~b~, dans l'ordre du vrai code. De combien le total change-t-il ? Quels sont les échanges qui passent inaperçus ?
