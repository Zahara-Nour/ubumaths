On écrit ~X~ comme une somme de variables très simples, une par lettre : l'espérance d'une somme se calcule toujours terme à terme.

1.
   a. Chaque ligne du tableau donne le numéro de la lettre glissée dans chaque enveloppe :

      | enveloppe 1 | enveloppe 2 | enveloppe 3 | $X$ |
      | --- | --- | --- | --- |
      | $1$ | $2$ | $3$ | $3$ |
      | $1$ | $3$ | $2$ | $1$ |
      | $3$ | $2$ | $1$ | $1$ |
      | $2$ | $1$ | $3$ | $1$ |
      | $2$ | $3$ | $1$ | $0$ |
      | $3$ | $1$ | $2$ | $0$ |

   b. Les six rangements sont équiprobables, donc :

      | $k$ | $0$ | $1$ | $3$ |
      | --- | --- | --- | --- |
      | $P(X=k)$ | $\dfrac{1}{3}$ | $\dfrac{1}{2}$ | $\dfrac{1}{6}$ |

      Si deux lettres sur trois sont bien placées, il ne reste que la bonne enveloppe pour la troisième : elle est bien placée aussi. **~X~ ne vaut donc jamais ~2~.** De même, avec ~n~ lettres, si ~n-1~ lettres sont bien placées, la dernière l'est aussi : **~X~ ne vaut jamais ~n-1~.**
   c. On multiplie chaque valeur, puis chaque carré, par sa probabilité :

      $$\begin{align*} E(X) &= 0\times\dfrac{1}{3}+1\times\dfrac{1}{2}+3\times\dfrac{1}{6}=1 \\ E(X^2) &= 0\times\dfrac{1}{3}+1\times\dfrac{1}{2}+9\times\dfrac{1}{6}=2 \end{align*}$$

      D'après la formule de König-Huygens, $V(X)=E(X^2)-E(X)^2=2-1^2=1$. **Donc $E(X)=1$ et $V(X)=1$.**

2.
   a. La lettre numéro ~i~ est dans son enveloppe. Il reste à ranger les ~n-1~ autres lettres dans les ~n-1~ autres enveloppes : **il y a $(n-1)!$ rangements**. Les $n!$ rangements sont équiprobables, donc :

      $$P(X_i=1)=\dfrac{(n-1)!}{n!}=\dfrac{1}{n}$$

   b. Chaque lettre bien placée compte pour ~1~, chaque lettre mal placée pour ~0~, donc $X=X_1+X_2+\ldots+X_n$. De plus :

      $$E(X_i)=1\times\dfrac{1}{n}+0\times\left(1-\dfrac{1}{n}\right)=\dfrac{1}{n}$$

      Par linéarité de l'espérance :

      $$\begin{align*} E(X) &= E(X_1)+E(X_2)+\ldots+E(X_n) \\ &= n\times\dfrac{1}{n} \\ &= 1 \end{align*}$$

      **En moyenne, une seule lettre est bien placée, qu'il y en ait ~3~ ou $1\,000$.** Avec plus de lettres, chacune a moins de chances d'être bien placée, et les deux effets se compensent exactement.

3.
   a. $X_i$ ne vaut que ~0~ ou ~1~, donc $X_i^2=X_i$ et $E(X_i^2)=\dfrac{1}{n}$. Ainsi :

      $$V(X_i)=\dfrac{1}{n}-\dfrac{1}{n^2}=\dfrac{1}{n}\left(1-\dfrac{1}{n}\right)$$

      **La somme de ces ~n~ variances égales vaut $1-\dfrac{1}{n}$.**
   b. Pour ~n=3~, la somme des variances vaut $\dfrac{2}{3}$, alors que $V(X)=1$. Si les variables étaient indépendantes, ces deux nombres seraient égaux. **Donc $X_1$, $X_2$ et $X_3$ ne sont pas indépendantes**, et on n'a pas le droit d'additionner leurs variances.

      Le calcul de $E(X)$ reste juste : **la linéarité de l'espérance n'a pas besoin de l'indépendance.**

4.
   a. On développe :

      $$\begin{align*} &(X_1+X_2+X_3)^2 \\ &= X_1^2+X_2^2+X_3^2 \\ &+2X_1\times X_2+2X_1\times X_3+2X_2\times X_3 \end{align*}$$

      On trouve les ~3~ carrés et ~6~ produits de deux variables différentes, car $X_1\times X_2$ et $X_2\times X_1$ comptent tous les deux. Avec ~n~ lettres, il y a ~n~ choix pour ~i~, puis ~n-1~ choix pour ~j~ : **il y a ~n(n-1)~ produits $X_i\times X_j$ où $i\neq j$**, en plus des ~n~ carrés.
   b. **Le produit vaut ~1~ quand les lettres ~i~ et ~j~ sont toutes les deux bien placées**, et ~0~ sinon. Il reste alors ~n-2~ lettres à ranger, ce qui donne $(n-2)!$ rangements :

      $$E(X_i\times X_j)=\dfrac{(n-2)!}{n!}=\dfrac{1}{n(n-1)}$$

   c. $X_i$ vaut ~0~ ou ~1~. Or $0^2=0$ et $1^2=1$, donc $X_i^2=X_i$. L'espérance de $X^2$ est la somme des espérances des ~n~ carrés et des ~n(n-1)~ produits, par linéarité :

      $$\begin{align*} E(X^2) &= n\times\dfrac{1}{n}+n(n-1)\times\dfrac{1}{n(n-1)} \\ &= 1+1 \\ &= 2 \end{align*}$$

      Alors $V(X)=E(X^2)-E(X)^2=2-1=1$. **La variance vaut ~1~, elle aussi, quel que soit le nombre de lettres.**

5.
   a. Dire que $|X-1|\geqslant 4$, c'est dire que $X-1\geqslant 4$ ou que $X-1\leqslant -4$. Le second cas est impossible : ~X~ est positive ou nulle, donc $X-1\geqslant -1$. Il reste $X-1\geqslant 4$, c'est-à-dire $X\geqslant 5$. **Les deux évènements sont donc les mêmes.**
   b. On applique l'inégalité de Bienaymé-Tchebychev à ~X~, d'espérance ~1~ et de variance ~1~, avec $\delta=4$ :

      $$P(X\geqslant 5)=P(|X-1|\geqslant 4)\leqslant\dfrac{V(X)}{4^2}=\dfrac{1}{16}$$

      **$P(X\geqslant 5)\leqslant\dfrac{1}{16}=0.0625$, quel que soit ~n~.** Même avec $1\,000$ lettres, il est rare d'en placer correctement au moins cinq.
   c. ~0.0037~ est bien inférieur à ~0.0625~, et même environ ~17~ fois plus petit. **L'inégalité est juste, mais loin d'être précise** : elle n'utilise que l'espérance et la variance, pas la loi de ~X~.

6. La lettre `lettres[i]` se trouve dans l'enveloppe `i` : elle est bien placée si les deux numéros sont égaux. On additionne les valeurs de ~X~, puis on divise par le nombre de rangements :

   ```python
   from random import shuffle

   def bien_placees(n):
       lettres = list(range(n))
       shuffle(lettres)
       x = 0
       for i in range(n):
           if lettres[i] == i:
               x = x + 1
       return x

   def moyenne(n, essais):
       s = 0
       for j in range(essais):
           s = s + bien_placees(n)
       return s / essais
   ```

   On appelle la fonction pour les deux valeurs de ~n~ :

   ```python
   print(moyenne(10, 10000))
   print(moyenne(100, 10000))
   ```

   Une exécution a affiché `0.994`, puis `1.0037` ; les valeurs changent à chaque fois. **Les deux moyennes sont proches de ~1~, l'espérance de ~X~** : c'est ce que prévoit la loi des grands nombres, avec ~10~ lettres comme avec ~100~.
