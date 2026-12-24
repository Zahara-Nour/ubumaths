*Cet exercice est un questionnaire à choix multiple. Pour chaque question, une seule des quatre réponses proposées est exacte. Le candidat indiquera sur sa copie le numéro de la question et la réponse choisie. Aucune justification n'est demandée. Une réponse fausse, une réponse multiple ou l'absence de réponse à une question ne rapporte ni n'enlève de point. Les cinq questions sont indépendantes.*


Une chaîne de fabrication produit des pièces mécaniques. On estime que $4\,\%$ des pièces produites par cette chaîne sont défectueuses.

On choisit au hasard $n$ pièces produites par la chaîne de fabrication.

Le nombre de pièces produites est suffisamment grand pour que ce choix puisse être assimilé à un tirage avec remise.

On note $X$ la variable aléatoire égale au nombre de pièces défectueuses tirées.

Dans les trois questions suivantes, on prend $n=50$.

1. Quelle est la probabilité, arrondie au millième, de tirer au moins une pièce défectueuse ?
   1. $1$
   2. $0{,}870$
   3. $0{,}600$
   4. $0{,}599$
2. La probabilité $p(3<X\leqslant7)$ est égale à :
   1. $p(X\leqslant7)-p(X>3)$
   2. $p(X\leqslant7)-p(X\leqslant3)$
   3. $p(X<7)-p(X>3)$
   4. $p(X<7)-p(X\geqslant3)$
3. Quel est le plus petit entier naturel $k$ tel que la probabilité de tirer au plus $k$ pièces défectueuses soit supérieure ou égale à $95\,\%$ ?
   1. $2$
   2. $3$
   3. $4$
   4. $5$

Dans les questions suivantes, $n$ ne vaut plus nécessairement $50$.

4. Quelle est la probabilité de ne tirer que des pièces défectueuses ?
   1. $0{,}04^n$
   2. $0{,}96^n$
   3. $1-0{,}04^n$
   4. $1-0{,}96^n$
5. On considère la fonction Python ci-dessous. Que renvoie-t-elle ?

   ```python
   def seuil(x):
       n = 1
       while 1 - 0.96**n < x:
           n = n + 1
       return n
   ```

   1. Le plus petit nombre $n$ tel que la probabilité de tirer au moins une pièce défectueuse soit supérieure ou égale à `x`.
   2. Le plus petit nombre $n$ tel que la probabilité de ne tirer aucune pièce défectueuse soit supérieure ou égale à `x`.
   3. Le plus grand nombre $n$ tel que la probabilité de ne tirer que des pièces défectueuses soit supérieure ou égale à `x`.
   4. Le plus grand nombre $n$ tel que la probabilité de ne tirer aucune pièce défectueuse soit supérieure ou égale à `x`.
