Sous un code-barres, on lit ~13~ chiffres. Le dernier est la **clé de contrôle** : elle sert à repérer les erreurs de lecture.

Voici comment on calcule la clé. On multiplie les ~12~ premiers chiffres, de gauche à droite, par ~1~, ~3~, ~1~, ~3~, et ainsi de suite jusqu'au douzième. On note ~S~ la somme des résultats. La clé est le chiffre qu'il faut ajouter à ~S~ pour obtenir un multiple de ~10~.

Un code est **valable** quand le total « ~S~ + clé » est un multiple de ~10~.

1. Calculer et contrôler.
   a. Les ~12~ premiers chiffres d'un code sont 204713560928. Calculer ~S~, puis la clé.
   b. Un lecteur affiche le code 2047235609287. Ce code est-il valable ?
2. Un chiffre effacé. Sur un code valable, le quatrième chiffre est illisible. On note ~x~ ce chiffre et on écrit le code 210x463052182.
   a. Montrer que le total « ~S~ + clé » est égal à ~68+3x~.
   b. Calculer ~3x~ pour chaque chiffre ~x~ de ~0~ à ~9~, et noter le dernier chiffre du résultat.
   c. En déduire ~x~. Pourquoi est-on sûr de retrouver un chiffre effacé à cette place, quel que soit le code ?
3. Une seule erreur de lecture. Un lecteur se trompe sur un seul des ~13~ chiffres. On note ~t~ la différence « chiffre lu − vrai chiffre ». Par exemple, si ~7~ est lu ~2~, alors ~t=-5~.
   a. Expliquer pourquoi ~t~ est un entier non nul compris entre ~-9~ et ~9~.
   b. Expliquer pourquoi le total change de ~t~ ou de ~3t~, selon la place du chiffre.
   c. Montrer que ni ~t~ ni ~3t~ n'est un multiple de ~10~. En déduire que l'erreur est toujours repérée.
   d. On remplace le coefficient ~3~ par ~2~. Montrer qu'un chiffre ~1~ lu ~6~ peut passer inaperçu. Trouver une erreur qui peut passer inaperçue avec le coefficient ~5~.
4. Deux chiffres échangés. En tapant un code valable à la main, on échange deux chiffres voisins parmi les ~12~ premiers. On les note ~a~ et ~b~, dans l'ordre du vrai code, avec ~a~ différent de ~b~.
   a. Dans le code de la question 1) a), on échange le troisième et le quatrième chiffre. Calculer le nouveau total. L'erreur est-elle repérée ?
   b. Montrer que, dans tous les cas, le total change de ~2(a-b)~ ou de ~2(b-a)~.
   c. Montrer que l'échange passe inaperçu si et seulement si l'écart entre ~a~ et ~b~ est ~5~. Donner deux exemples.
5. En Python, `n // 10` donne le quotient de la division euclidienne de `n` par `10`, et `n % 10` donne son reste. La fonction `cle(n)` doit renvoyer la clé d'un nombre `n` de ~12~ chiffres. Elle lit les chiffres en partant de la droite.

   ```python
   def cle(n):
       S = 0
       coef = 3
       while n > 0:
           S = S + coef * (n % 10)
           n = ......
           coef = 4 - coef
       return (10 - S % 10) % 10
   ```

   a. Pourquoi le premier coefficient utilisé est-il `3` ? À quoi sert la ligne `coef = 4 - coef` ?
   b. Compléter les pointillés.
   c. On remplace la dernière ligne par `return 10 - S % 10`. Que renvoie alors la fonction quand `S` vaut `120` ? À quoi sert le dernier `% 10` ?
