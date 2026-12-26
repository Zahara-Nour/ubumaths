L'idée : pour une fraction, les dénominateurs diminuent, donc le procédé s'arrête. Pour $\sqrt{2}$, le même nombre revient sans cesse : le procédé ne s'arrête jamais.

1.
   a. On applique le procédé :

      $$\begin{align*} \dfrac{43}{19} &= 2+\dfrac{5}{19} \\ \dfrac{19}{5} &= 3+\dfrac{4}{5} \\ \dfrac{5}{4} &= 1+\dfrac{1}{4} \\ 4 &= 4+0 \end{align*}$$

      La fraction continue de $\dfrac{43}{19}$ est **$(2\,;3\,;1\,;4)$**. Écrite étage par étage :

      $$\begin{align*} \dfrac{43}{19} &= 2+\dfrac{1}{u} \\ u &= 3+\dfrac{1}{v} \\ v &= 1+\dfrac{1}{4} \end{align*}$$

   b. On commence par la fin : $2+\dfrac{1}{2}=\dfrac{5}{2}$, et enfin $1+\dfrac{2}{5}=\dfrac{7}{5}$. Le nombre cherché est **$\dfrac{7}{5}$**.

   c. On divise ~a=bn+r~ par ~b~ :

      $$\dfrac{a}{b}=n+\dfrac{r}{b}$$

      Comme ~0<=r<b~, on a $0\leqslant\dfrac{r}{b}<1$. Donc ~n~ est la partie entière de $\dfrac{a}{b}$, et le reste du procédé est **$\dfrac{r}{b}$**.

      Si ce reste n'est pas nul, on recommence avec son inverse $\dfrac{b}{r}$. Le nouveau dénominateur est ~r~, et **~r<b~** : il est strictement plus petit que le précédent.

   d. Tant que le procédé continue, on obtient une nouvelle fraction d'entiers strictement positifs. D'après la question c), son dénominateur est strictement plus petit que le précédent.

      Or, en partant de ~b~, on ne peut pas trouver plus de ~b~ entiers strictement positifs de plus en plus petits : au pire, ce sont ~b~, ~b-1~, et ainsi de suite jusqu'à ~1~. **Le procédé s'arrête donc toujours**, après ~b~ étapes au plus.

2.
   a. On a ~1<2<4~, donc $\sqrt{1}<\sqrt{2}<\sqrt{4}$, c'est-à-dire $1<\sqrt{2}<2$. La partie entière de $\sqrt{2}$ est **~1~** et son reste est **$\sqrt{2}-1$**. Ce reste n'est pas nul, car $\sqrt{2}>1$.

   b. Avec l'identité ~(x-y)(x+y)=x^2-y^2~ :

      $$(\sqrt{2}-1)(\sqrt{2}+1)=2-1=1$$

      L'inverse de $\sqrt{2}-1$ est donc **$1+\sqrt{2}$**.

   c. Comme $1<\sqrt{2}<2$, on a $2<1+\sqrt{2}<3$. La partie entière de $1+\sqrt{2}$ est **~2~**, et son reste est $1+\sqrt{2}-2$, soit **$\sqrt{2}-1$**.

      C'est le même reste qu'à la question a). Son inverse est encore $1+\sqrt{2}$, qui redonne la partie entière ~2~ et le reste $\sqrt{2}-1$, et ainsi de suite. Le nombre $1+\sqrt{2}$ revient sans cesse et le reste n'est jamais nul : **le procédé ne s'arrête jamais**.

      La fraction continue de $\sqrt{2}$ est **$(1\,;2\,;2\,;2\,;\ldots)$**, avec des ~2~ sans fin.

   d. On raisonne par l'absurde. Si $\sqrt{2}$ était rationnel, comme il est strictement positif, on pourrait l'écrire $\dfrac{a}{b}$, avec ~a~ et ~b~ entiers strictement positifs. D'après la question 1) d), le procédé appliqué à ce nombre s'arrêterait.

      Or, d'après la question c), le procédé appliqué à $\sqrt{2}$ ne s'arrête jamais. C'est une contradiction, car les parties entières et les restes dépendent seulement du nombre, pas de la façon de l'écrire. Donc **$\sqrt{2}$ est irrationnel**.

3.
   a. On garde $(1\,;2)$, puis $(1\,;2\,;2)$. La deuxième fraction est $1+\dfrac{1}{2}=$ **$\dfrac{3}{2}$**. La troisième a été calculée à la question 1) b) : c'est **$\dfrac{7}{5}$**.

   b. Pour $\dfrac{1}{1}$, la suivante est $1+\dfrac{1}{2}$, et ~2=1+1~ : c'est vrai. Les autres fractions $\dfrac{p}{q}$ de la liste sont de la forme $(1\,;2\,;2\,;\ldots\,;2)$. Si on ajoute ~1~ à une telle fraction, seul le premier entier change : on obtient $(2\,;2\,;2\,;\ldots\,;2)$.

      Prendre l'inverse de ce nombre, puis ajouter ~1~, c'est placer un ~1~ devant : on obtient $(1\,;2\,;2\,;2\,;\ldots\,;2)$. Il y a un ~2~ de plus que dans la fraction de départ : c'est bien la suivante.

   c. On a $1+\dfrac{p}{q}=\dfrac{p+q}{q}$, dont l'inverse est $\dfrac{q}{p+q}$. La fraction suivante est donc :

      $$1+\dfrac{q}{p+q}=\dfrac{p+q+q}{p+q}=\dfrac{p+2q}{p+q}$$

      En partant de $\dfrac{1}{1}$, on obtient :

      $$\dfrac{1}{1}\,;\ \dfrac{3}{2}\,;\ \dfrac{7}{5}\,;\ \dfrac{17}{12}\,;\ \dfrac{41}{29}\,;\ \dfrac{99}{70}$$

      Par exemple, après $\dfrac{41}{29}$ : ~41+2*29=99~ et ~41+29=70~.

4.
   a. On calcule :

      $$\begin{align*} 1^2-2\times1^2 &= -1 \\ 3^2-2\times2^2 &= 9-8=1 \\ 7^2-2\times5^2 &= 49-50=-1 \\ 17^2-2\times12^2 &= 289-288=1 \end{align*}$$

      On trouve tour à tour **~-1~ et ~1~**.

   b. On développe ~(p+2q)^2~ et ~2(p+q)^2~ :

      $$\begin{align*} (p+2q)^2 &= p^2+4pq+4q^2 \\ 2(p+q)^2 &= 2p^2+4pq+2q^2 \end{align*}$$

      En soustrayant, on obtient ~-p^2+2q^2~, c'est-à-dire **~-(p^2-2q^2)~** : c'est l'opposé de ~p^2-2q^2~.

   c. Quand on passe d'une fraction à la suivante, le nombre ~p^2-2q^2~ est remplacé par son opposé. Il vaut ~-1~ pour la première fraction, donc ~1~ pour la deuxième, ~-1~ pour la troisième, et ainsi de suite : dans toute la liste, il vaut **tour à tour ~-1~ et ~1~**.

      S'il vaut ~-1~, alors ~p^2<2q^2~, donc $\left(\dfrac{p}{q}\right)^2<2$. Comme $\dfrac{p}{q}$ est positif, $\dfrac{p}{q}<\sqrt{2}$. S'il vaut ~1~, on obtient de même $\dfrac{p}{q}>\sqrt{2}$.

      **La première fraction est trop petite, la deuxième trop grande, la troisième trop petite, et ainsi de suite.**

5.
   a. Avec l'identité ~(x-y)(x+y)=x^2-y^2~ :

      $$\begin{align*} \left(\dfrac{p}{q}-\sqrt{2}\right)\left(\dfrac{p}{q}+\sqrt{2}\right) &= \dfrac{p^2}{q^2}-2 \\ &= \dfrac{p^2-2q^2}{q^2} \end{align*}$$

   b. La première fraction vaut ~1~. Toutes les autres sont de la forme $1+\dfrac{q}{p+q}$, donc plus grandes que ~1~. Ainsi $\dfrac{p}{q}\geqslant1$. Comme $\sqrt{2}>1$, on a bien $\dfrac{p}{q}+\sqrt{2}>2$.

      D'après la question 4) c), ~p^2-2q^2~ vaut ~1~ ou ~-1~. On note ~s~ la somme $\dfrac{p}{q}+\sqrt{2}$ et on divise l'égalité de la question a) par ~s~. La distance entre $\dfrac{p}{q}$ et $\sqrt{2}$ est donc :

      $$\left|\dfrac{p}{q}-\sqrt{2}\right|=\dfrac{1}{q^2 s}$$

      Comme ~s>2~, le dénominateur est strictement plus grand que ~2q^2~. Donc **l'erreur est strictement inférieure à $\dfrac{1}{2q^2}$**.

   c. Pour $\dfrac{99}{70}$, on a ~2*70^2=9800~ : l'erreur est **inférieure à $\dfrac{1}{9800}$**, soit environ ~0.0001~. Avec la calculatrice :

      $$\dfrac{99}{70}-\sqrt{2}\approx0.00007$$

      $$\sqrt{2}-\dfrac{141}{100}\approx0.0042$$

      L'erreur de $\dfrac{99}{70}$ est **environ ~58~ fois plus petite**, et pourtant son dénominateur est plus petit.

   d. On simplifie par ~3~ :

      $$\dfrac{297}{210}=\dfrac{3\times99}{3\times70}=\dfrac{99}{70}$$

      Cette fraction est irréductible, car ~70=2*5*7~ et ~99~ n'est divisible ni par ~2~, ni par ~5~, ni par ~7~. **C'est la sixième fraction de la liste** : le quotient des dimensions d'une feuille A4 est très proche de $\sqrt{2}$.

6.
   a. On continue tant que $\dfrac{1}{2q^2}$ est supérieur ou égal au seuil, et on utilise la règle de la question 3) c).

      ```python
      def approche(seuil):
          p = 1
          q = 1
          while 1/(2*q**2) >= seuil:
              nouveau_p = p + 2*q
              nouveau_q = p + q
              p = nouveau_p
              q = nouveau_q
          return p, q
      ```

      Les deux nouvelles valeurs sont calculées avant de modifier `p` et `q` : sinon, `q` serait calculé avec la nouvelle valeur de `p`.

   b. Le programme renvoie `(1393, 985)`. La fraction cherchée est **$\dfrac{1393}{985}$**, et son erreur est inférieure à $10^{-6}$.

   c. La fraction précédente est $\dfrac{577}{408}$ : en effet ~577+2*408=1393~ et ~577+408=985~. Avec la calculatrice :

      $$\dfrac{577}{408}-\sqrt{2}\approx2.1\times10^{-6}$$

      **Non**, son erreur est supérieure à $10^{-6}$ : cette fraction ne suffit pas.
