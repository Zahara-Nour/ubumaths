L'idée : pour une fraction, les dénominateurs diminuent, donc le procédé s'arrête. Pour $\sqrt{2}$, le même nombre revient sans cesse : le procédé ne s'arrête jamais.

1. **Le procédé appliqué à $\sqrt{2}$.** On a ~1<2<4~, donc $1<\sqrt{2}<2$. La partie entière de $\sqrt{2}$ est ~1~ et son reste est $\sqrt{2}-1$, qui n'est pas nul. Or :

   $$(\sqrt{2}-1)(\sqrt{2}+1)=2-1=1$$

   L'inverse du reste est donc $1+\sqrt{2}$. Comme $2<1+\sqrt{2}<3$, la partie entière de ce nombre est ~2~, et son reste est $1+\sqrt{2}-2$, soit $\sqrt{2}-1$ : c'est le même reste qu'avant. Son inverse est encore $1+\sqrt{2}$, et ainsi de suite. Le nombre $1+\sqrt{2}$ revient sans cesse et le reste n'est jamais nul.

   **Le procédé ne s'arrête jamais, et la fraction continue de $\sqrt{2}$ est $(1\,;2\,;2\,;2\,;\ldots)$**, avec des ~2~ sans fin.

   **Le procédé appliqué à une fraction.** Soit ~a~ et ~b~ deux entiers strictement positifs. La division euclidienne de ~a~ par ~b~ s'écrit ~a=bn+r~, avec ~0<=r<b~. On divise par ~b~ :

   $$\dfrac{a}{b}=n+\dfrac{r}{b}$$

   Comme $0\leqslant\dfrac{r}{b}<1$, la partie entière est ~n~ et le reste du procédé est $\dfrac{r}{b}$. Si ~r=0~, on s'arrête. Sinon, on recommence avec $\dfrac{b}{r}$ : c'est encore une fraction d'entiers strictement positifs, et son dénominateur ~r~ est strictement plus petit que ~b~.

   À chaque étape, le dénominateur est donc un entier strictement positif, strictement plus petit que le précédent. En partant de ~b~, il y a au plus ~b~ dénominateurs possibles : ~b~, ~b-1~, et ainsi de suite jusqu'à ~1~. **Le procédé s'arrête donc pour toute fraction.**

   **Conclusion.** On raisonne par l'absurde. Si $\sqrt{2}$ était rationnel, comme il est strictement positif, on pourrait l'écrire $\dfrac{a}{b}$, avec ~a~ et ~b~ entiers strictement positifs, et le procédé s'arrêterait. Or il ne s'arrête jamais. C'est une contradiction, car les parties entières et les restes dépendent seulement du nombre, pas de la façon de l'écrire. Donc **$\sqrt{2}$ est irrationnel**.

2.
   a. Pour $\dfrac{1}{1}$, la fraction suivante est $1+\dfrac{1}{2}$, c'est-à-dire ~1~ plus l'inverse de ~1+1~. Les autres fractions $\dfrac{p}{q}$ sont de la forme $(1\,;2\,;\ldots\,;2)$. Si on ajoute ~1~ à une telle fraction, seul le premier entier change : on obtient $(2\,;2\,;\ldots\,;2)$. Prendre l'inverse, puis ajouter ~1~, c'est placer un ~1~ devant : on obtient $(1\,;2\,;2\,;\ldots\,;2)$, avec un ~2~ de plus. Dans tous les cas, la fraction suivante est donc égale à ~1~ plus l'inverse de $1+\dfrac{p}{q}$.

      On a $1+\dfrac{p}{q}=\dfrac{p+q}{q}$, dont l'inverse est $\dfrac{q}{p+q}$. La fraction suivante est donc :

      $$1+\dfrac{q}{p+q}=\dfrac{p+q+q}{p+q}=\dfrac{p+2q}{p+q}$$

      Les six premières fractions sont :

      $$\dfrac{1}{1}\,;\ \dfrac{3}{2}\,;\ \dfrac{7}{5}\,;\ \dfrac{17}{12}\,;\ \dfrac{41}{29}\,;\ \dfrac{99}{70}$$

   b. **Le nombre ~p^2-2q^2~.** Pour la fraction suivante, il faut calculer ~(p+2q)^2-2(p+q)^2~. On développe :

      $$\begin{align*} (p+2q)^2 &= p^2+4pq+4q^2 \\ 2(p+q)^2 &= 2p^2+4pq+2q^2 \end{align*}$$

      La différence est ~-p^2+2q^2~, c'est-à-dire ~-(p^2-2q^2)~. À chaque étape, le nombre ~p^2-2q^2~ est donc remplacé par son opposé. Il vaut ~-1~ pour $\dfrac{1}{1}$ : dans toute la liste, il vaut tour à tour ~-1~ et ~1~.

      **La distance.** On utilise l'identité ~(x-y)(x+y)=x^2-y^2~ :

      $$\begin{align*} \left(\dfrac{p}{q}-\sqrt{2}\right)\left(\dfrac{p}{q}+\sqrt{2}\right) &= \dfrac{p^2}{q^2}-2 \\ &= \dfrac{p^2-2q^2}{q^2} \end{align*}$$

      Le numérateur vaut ~1~ ou ~-1~. On note ~s~ la somme $\dfrac{p}{q}+\sqrt{2}$ et on divise par ~s~. La distance entre $\dfrac{p}{q}$ et $\sqrt{2}$ est donc :

      $$\left|\dfrac{p}{q}-\sqrt{2}\right|=\dfrac{1}{q^2 s}$$

      La première fraction vaut ~1~, et les autres, de la forme $1+\dfrac{q}{p+q}$, sont plus grandes que ~1~. Comme $\sqrt{2}>1$, on a ~s>2~. Le dénominateur est donc strictement plus grand que ~2q^2~, et **la distance est strictement inférieure à $\dfrac{1}{2q^2}$**.

      **Comparaison.** Pour $\dfrac{99}{70}$, la distance est inférieure à $\dfrac{1}{9800}$, soit environ ~0.0001~. Pour $\dfrac{141}{100}$, elle vaut environ ~0.0042~. **Oui, $\dfrac{99}{70}$ est plus précise**, avec un dénominateur plus petit.

3. **La fraction continue.** On a ~4<5<9~, donc $2<\sqrt{5}<3$. La partie entière de $\sqrt{5}$ est ~2~ et son reste est $\sqrt{5}-2$, qui n'est pas nul. Or :

   $$(\sqrt{5}-2)(\sqrt{5}+2)=5-4=1$$

   L'inverse du reste est donc $2+\sqrt{5}$. Comme $4<2+\sqrt{5}<5$, sa partie entière est ~4~, et son reste est $2+\sqrt{5}-4$, soit encore $\sqrt{5}-2$. Le nombre $2+\sqrt{5}$ revient sans cesse : **la fraction continue de $\sqrt{5}$ est $(2\,;4\,;4\,;4\,;\ldots)$**, avec des ~4~ sans fin. Elle ne s'arrête pas, donc $\sqrt{5}$ est lui aussi irrationnel.

   **La règle.** Pour $\dfrac{2}{1}$, la suivante est $2+\dfrac{1}{4}$, c'est-à-dire ~2~ plus l'inverse de ~2+2~. Les autres fractions $\dfrac{p}{q}$ sont de la forme $(2\,;4\,;\ldots\,;4)$. On ajoute ~2~ : on obtient $(4\,;4\,;\ldots\,;4)$. On prend l'inverse, puis on ajoute ~2~ : on obtient $(2\,;4\,;4\,;\ldots\,;4)$, avec un ~4~ de plus. La fraction suivante est donc égale à ~2~ plus l'inverse de $2+\dfrac{p}{q}$. Or $2+\dfrac{p}{q}=\dfrac{p+2q}{q}$. On obtient :

   $$2+\dfrac{q}{p+2q}=\dfrac{2p+4q+q}{p+2q}=\dfrac{2p+5q}{p+2q}$$

   En partant de $\dfrac{2}{1}$, les quatre premières fractions sont :

   $$\dfrac{2}{1}\,;\ \dfrac{9}{4}\,;\ \dfrac{38}{17}\,;\ \dfrac{161}{72}$$

   **La quatrième.** On calcule :

   $$161^2-5\times72^2=25921-25920=1$$

   Le carré de $\dfrac{161}{72}$ est donc strictement plus grand que ~5~. Comme $\dfrac{161}{72}$ est positif, **$\dfrac{161}{72}$ est plus grande que $\sqrt{5}$**.

4. On applique le procédé avec la calculatrice, sans arrondir les résultats intermédiaires :

   $$\pi\approx3+0.14159265$$

   $$\dfrac{1}{0.14159265}\approx7+0.0625$$

   $$\dfrac{1}{0.0625\ldots}\approx15+0.997$$

   $$\dfrac{1}{0.997\ldots}\approx1+0.003$$

   Les quatre premiers entiers sont **~3~, ~7~, ~15~ et ~1~**. On calcule chaque fraction en commençant par la fin.

   - Pour $(3)$, on obtient $\dfrac{3}{1}$.
   - Pour $(3\,;7)$, on obtient $3+\dfrac{1}{7}=\dfrac{22}{7}$.
   - Pour $(3\,;7\,;15)$, on calcule $7+\dfrac{1}{15}=\dfrac{106}{15}$, puis $3+\dfrac{15}{106}=\dfrac{333}{106}$.
   - Pour $(3\,;7\,;15\,;1)$, on calcule ~15+1=16~, puis $7+\dfrac{1}{16}=\dfrac{113}{16}$, puis $3+\dfrac{16}{113}=\dfrac{355}{113}$.

   Les quatre fractions sont donc **~3~, $\dfrac{22}{7}$, $\dfrac{333}{106}$ et $\dfrac{355}{113}$**. Pour la quatrième :

   $$\dfrac{355}{113}\approx3.14159292$$

   $$\dfrac{355}{113}-\pi\approx0.00000027$$

   L'erreur est d'environ $2.7\times10^{-7}$ : **$\dfrac{355}{113}$ donne bien $\pi$ à moins de $10^{-6}$ près**.
