On a écrit ~n~ lettres et les ~n~ enveloppes qui vont avec ($n\geqslant 2$). On glisse les lettres dans les enveloppes au hasard, une par enveloppe : les $n!$ rangements possibles sont équiprobables. On note ~X~ le nombre de lettres placées dans la bonne enveloppe.

Combien de lettres sont bien placées, en moyenne ? Avant tout calcul, deviner la réponse pour ~3~ lettres, puis pour $1\,000$ lettres.

1. Trois lettres. On prend ~n=3~.
   a. Écrire les six rangements possibles et, pour chacun, la valeur de ~X~.
   b. Donner la loi de ~X~. Pourquoi ~X~ ne prend-elle jamais la valeur ~2~ ? Avec ~n~ lettres, quelle valeur ~X~ ne prend-elle jamais, pour la même raison ?
   c. Calculer $E(X)$ et $V(X)$.
2. L'espérance pour ~n~ lettres. On numérote les lettres de ~1~ à ~n~. On note $X_i$ la variable aléatoire qui vaut ~1~ si la lettre numéro ~i~ est bien placée, et ~0~ sinon.
   a. Combien de rangements placent bien la lettre numéro ~i~ ? En déduire que $P(X_i=1)=\dfrac{1}{n}$.
   b. Exprimer ~X~ à l'aide des variables $X_i$. En déduire $E(X)$ et comparer avec la réponse devinée.
3. Un piège pour la variance.
   a. Calculer $V(X_i)$, puis la somme $V(X_1)+V(X_2)+\ldots+V(X_n)$.
   b. Comparer cette somme avec $V(X)$ pour ~n=3~. Que peut-on en déduire pour les variables $X_1$, $X_2$ et $X_3$ ? Cela remet-il en cause le calcul de $E(X)$ ?
4. La variance pour ~n~ lettres.
   a. Développer $(X_1+X_2+X_3)^2$. Avec ~n~ lettres, combien de produits $X_i\times X_j$, où $i\neq j$, le développement de $(X_1+X_2+\ldots+X_n)^2$ contient-il ?
   b. Pour $i\neq j$, dans quel cas le produit $X_i\times X_j$ vaut-il ~1~ ? Montrer que $E(X_i\times X_j)=\dfrac{1}{n(n-1)}$.
   c. Justifier que $X_i^2=X_i$. En déduire $E(X^2)$, puis $V(X)$.
5. Cinq lettres bien placées. On suppose $n\geqslant 5$.
   a. Justifier que l'évènement $\{X\geqslant 5\}$ est aussi l'évènement $\{|X-1|\geqslant 4\}$.
   b. À l'aide de l'inégalité de Bienaymé-Tchebychev, majorer $P(X\geqslant 5)$. Que dit ce résultat pour $1\,000$ lettres ?
   c. Pour ~n=30~, un programme donne $P(X\geqslant 5)\approx 0.0037$. Comparer avec la question précédente.
6. Simulation. L'instruction `shuffle(lettres)` mélange la liste `lettres` au hasard. Compléter le programme pour que `moyenne(n, essais)` renvoie la moyenne de ~X~ sur `essais` rangements. L'utiliser avec $10\,000$ rangements pour ~n=10~, puis ~n=100~. Commenter.

   ```python
   from random import shuffle

   def bien_placees(n):
       lettres = list(range(n))
       shuffle(lettres)
       x = 0
       for i in range(n):
           if .........:
               x = x + 1
       return x

   def moyenne(n, essais):
       s = 0
       for j in range(essais):
           s = s + .........
       return .........
   ```
