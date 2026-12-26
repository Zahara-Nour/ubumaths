On compte les enfants jusqu'à la première fille : c'est l'attente d'un premier succès.

1.
   a. Chaque naissance est une épreuve à deux issues : une fille (succès, de probabilité $\dfrac{1}{2}$) ou un garçon. Elle est répétée de façon identique et indépendante, et ~X~ est le rang de la première fille. **~X~ suit donc la loi géométrique de paramètre $\dfrac{1}{2}$**, notée $\mathcal{G}\left(\dfrac{1}{2}\right)$.
   b. L'évènement $\{X=k\}$ signifie : ~k-1~ garçons, puis une fille.

      $$\begin{align*} P(X=1) &= \dfrac{1}{2} \\ P(X=2) &= \dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{4} \\ P(X=3) &= \left(\dfrac{1}{2}\right)^2\times\dfrac{1}{2}=\dfrac{1}{8} \end{align*}$$

      L'évènement $\{X>4\}$ signifie que les ~4~ premiers enfants sont des garçons :

      $$P(X>4)=\left(\dfrac{1}{2}\right)^4=\dfrac{1}{16}$$

      Sur le diagramme, chaque barre est deux fois plus petite que la précédente. On s'arrête à ~6~ enfants, mais la suite des barres continue. Les pourcentages sont arrondis au dixième.

      ```barres
      titre: Loi de X
      axes: nombre d'enfants ; probabilité (en %)
      1 = 50 %
      2 = 25 %
      3 = 12.5 %
      4 = 6.3 %
      5 = 3.1 %
      6 = 1.6 %
      valeurs: oui
      ```

2.
   a. L'espérance est l'inverse du paramètre, donc $E(X)=2$. **Une famille a en moyenne ~2~ enfants.**
   b. Chaque famille a exactement une fille, la dernière née. Les autres enfants sont des garçons, donc **~G=X-1~**. Ainsi $E(G)=E(X)-1=1$ : **une famille a en moyenne ~1~ garçon.**
   c. **Non : il y a en moyenne autant de garçons que de filles, une fille et un garçon par famille.** On pouvait le prévoir sans calcul : à chaque naissance du pays, il y a une chance sur deux que ce soit une fille, quelle que soit la règle. La règle décide du moment où une famille s'arrête, pas du résultat des naissances.

3.
   a. Pour ~1~, ~2~ ou ~3~ enfants, rien ne change par rapport à la question 1) b). La famille a ~4~ enfants quand les trois premiers sont des garçons, avec la probabilité $\left(\dfrac{1}{2}\right)^3=\dfrac{1}{8}$.

      | $k$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- |
      | $P(Y=k)$ | $\dfrac{1}{2}$ | $\dfrac{1}{4}$ | $\dfrac{1}{8}$ | $\dfrac{1}{8}$ |

      $$\begin{align*} E(Y) &= 1\times\dfrac{1}{2}+2\times\dfrac{1}{4}+3\times\dfrac{1}{8}+4\times\dfrac{1}{8} \\ &= \dfrac{4+4+3+4}{8} \\ &= \dfrac{15}{8} \end{align*}$$

      **Une famille a en moyenne $\dfrac{15}{8}=1.875$ enfant.**

   b. Une famille n'a aucune fille si ses quatre enfants sont des garçons, avec la probabilité $\dfrac{1}{16}$. Sinon, elle en a une. Donc $P(F=0)=\dfrac{1}{16}$, $P(F=1)=\dfrac{15}{16}$ et **$E(F)=\dfrac{15}{16}$**.

      Pour les garçons : si ~k~ vaut ~0~, ~1~, ~2~ ou ~3~, l'évènement $\{H=k\}$ signifie ~k~ garçons, puis une fille. L'évènement $\{H=4\}$ signifie quatre garçons.

      | $k$ | $0$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $P(H=k)$ | $\dfrac{1}{2}$ | $\dfrac{1}{4}$ | $\dfrac{1}{8}$ | $\dfrac{1}{16}$ | $\dfrac{1}{16}$ |

      $$\begin{align*} E(H) &= 1\times\dfrac{1}{4}+2\times\dfrac{1}{8}+3\times\dfrac{1}{16}+4\times\dfrac{1}{16} \\ &= \dfrac{4+4+3+4}{16} \\ &= \dfrac{15}{16} \end{align*}$$

      **Avec cette règle aussi, il y a en moyenne autant de garçons que de filles.** La somme des deux moyennes redonne bien $E(Y)=\dfrac{15}{8}$.

4.
   a. La part des filles vaut $1$ pour une fille seule, puis $\dfrac{1}{2}$, $\dfrac{1}{3}$, $\dfrac{1}{4}$ quand la fille arrive après un, deux ou trois garçons. Elle vaut ~0~ pour quatre garçons.

      | part | $1$ | $\dfrac{1}{2}$ | $\dfrac{1}{3}$ | $\dfrac{1}{4}$ | $0$ |
      | --- | --- | --- | --- | --- | --- |
      | probabilité | $\dfrac{1}{2}$ | $\dfrac{1}{4}$ | $\dfrac{1}{8}$ | $\dfrac{1}{16}$ | $\dfrac{1}{16}$ |

      $$\begin{align*} E(R) &= \dfrac{1}{2}+\dfrac{1}{2}\times\dfrac{1}{4}+\dfrac{1}{3}\times\dfrac{1}{8}+\dfrac{1}{4}\times\dfrac{1}{16} \\ &= \dfrac{1}{2}+\dfrac{1}{8}+\dfrac{1}{24}+\dfrac{1}{64} \\ &= \dfrac{131}{192} \end{align*}$$

      **La moyenne des parts vaut environ ~0.68~.**

   b. D'après la question 3) b), les filles forment la moitié des enfants du pays. **La moyenne des parts, environ ~0.68~, est nettement plus grande que cette part de ~0.5~.**

      Imaginons ~16~ familles réparties exactement selon ces probabilités. Huit ont une fille seule. Deux seulement ont quatre enfants : ensemble, elles comptent ~7~ garçons et ~1~ fille. En tout, il y a ~30~ enfants : ~15~ filles et ~15~ garçons.

      Dans la moyenne des parts, chaque famille compte autant, qu'elle ait un enfant ou quatre. **Les familles qui ont beaucoup de garçons sont peu nombreuses, mais elles comptent beaucoup d'enfants.** La moyenne des parts n'est pas la part dans l'ensemble : c'est de là que peut venir l'impression qu'il y a plus de filles.

5.
   a. Sur ~205~ naissances, il y a environ ~100~ filles : la probabilité d'une fille est $\dfrac{100}{205}=\dfrac{20}{41}\approx 0.4878$. Le nombre d'enfants suit la loi géométrique de ce paramètre. Son espérance est $\dfrac{41}{20}=2.05$ : **une famille a en moyenne ~2.05~ enfants.**
   b. Chaque famille a toujours exactement une fille, donc en moyenne $2.05-1=1.05$ garçon. Cela fait ~105~ garçons pour ~100~ filles : **c'est le rapport observé aux naissances. La règle ne le change pas.**

6.
   a. Après le premier enfant, chaque naissance est une épreuve à deux issues : un enfant de l'autre sexe que le premier (succès, de probabilité $\dfrac{1}{2}$ dans les deux cas) ou du même sexe. Les naissances sont indépendantes et la famille s'arrête au premier succès. **~W~ suit donc la loi géométrique de paramètre $\dfrac{1}{2}$.**
   b. On a ~Z=1+W~, donc $E(Z)=1+E(W)=1+2=3$. De plus, ~Z>4~ équivaut à ~W>3~ :

      $$P(Z>4)=P(W>3)=\left(\dfrac{1}{2}\right)^3=\dfrac{1}{8}$$

      **Avec cette règle, une famille a en moyenne ~3~ enfants, et une famille sur huit en a plus de ~4~.**
