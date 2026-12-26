On compte les enfants jusqu'à la première fille : c'est l'attente d'un premier succès.

1. Chaque naissance est une épreuve à deux issues : une fille (succès, de probabilité $\dfrac{1}{2}$) ou un garçon. Elle est répétée de façon identique et indépendante, et ~X~ est le rang de la première fille. **~X~ suit donc la loi géométrique de paramètre $\dfrac{1}{2}$** : pour tout entier $k\geqslant 1$, $P(X=k)=\left(\dfrac{1}{2}\right)^{k-1}\times\dfrac{1}{2}=\left(\dfrac{1}{2}\right)^k$. Sur le diagramme, les pourcentages sont arrondis au dixième.

   ```barres
   titre: Loi de X (six premières valeurs)
   axes: nombre d'enfants ; probabilité (en %)
   1 = 50 %
   2 = 25 %
   3 = 12.5 %
   4 = 6.3 %
   5 = 3.1 %
   6 = 1.6 %
   valeurs: oui
   ```

   L'espérance est l'inverse du paramètre : $E(X)=2$. Chaque famille a exactement une fille, la dernière née, et ~X-1~ garçons, soit $2-1=1$ garçon en moyenne. **Le pays n'aura pas plus de filles que de garçons : il y en a autant en moyenne.**

   Sans calcul : à chaque naissance du pays, il y a une chance sur deux que ce soit une fille, quelle que soit la règle. La règle décide du moment où une famille s'arrête, pas du résultat des naissances.

2.
   a. Une famille n'a aucune fille si ses quatre enfants sont des garçons, avec la probabilité $\left(\dfrac{1}{2}\right)^4=\dfrac{1}{16}$. Sinon, elle en a une. **Le nombre moyen de filles est donc $\dfrac{15}{16}$.**

      On note ~H~ le nombre de garçons. Si ~k~ vaut ~0~, ~1~, ~2~ ou ~3~, l'évènement $\{H=k\}$ signifie ~k~ garçons, puis une fille. L'évènement $\{H=4\}$ signifie quatre garçons.

      | $k$ | $0$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $P(H=k)$ | $\dfrac{1}{2}$ | $\dfrac{1}{4}$ | $\dfrac{1}{8}$ | $\dfrac{1}{16}$ | $\dfrac{1}{16}$ |

      $$\begin{align*} E(H) &= 1\times\dfrac{1}{4}+2\times\dfrac{1}{8}+3\times\dfrac{1}{16}+4\times\dfrac{1}{16} \\ &= \dfrac{4+4+3+4}{16} \\ &= \dfrac{15}{16} \end{align*}$$

      **Le nombre moyen de garçons est aussi $\dfrac{15}{16}$** : l'égalité demeure.

   b. La part des filles vaut $1$, $\dfrac{1}{2}$, $\dfrac{1}{3}$ ou $\dfrac{1}{4}$ quand la fille arrive après ~0~, ~1~, ~2~ ou ~3~ garçons, et ~0~ pour quatre garçons. Les probabilités sont celles du tableau :

      $$\begin{align*} E(R) &= \dfrac{1}{2}+\dfrac{1}{2}\times\dfrac{1}{4}+\dfrac{1}{3}\times\dfrac{1}{8}+\dfrac{1}{4}\times\dfrac{1}{16} \\ &= \dfrac{1}{2}+\dfrac{1}{8}+\dfrac{1}{24}+\dfrac{1}{64} \\ &= \dfrac{131}{192} \end{align*}$$

      **La moyenne des parts vaut environ ~0.68~, alors que les filles forment la moitié des enfants du pays**, d'après la question 2) a).

      Dans la moyenne des parts, chaque famille compte autant, qu'elle ait un enfant ou quatre. Or les familles qui ont beaucoup de garçons sont peu nombreuses, mais elles comptent beaucoup d'enfants. **La moyenne des parts n'est pas la part dans l'ensemble.**

3. Sur ~205~ naissances, il y a environ ~100~ filles : la probabilité d'une fille est $\dfrac{100}{205}=\dfrac{20}{41}$. Le nombre d'enfants suit la loi géométrique de ce paramètre, d'espérance $\dfrac{41}{20}=2.05$. Chaque famille a exactement une fille, donc $2.05-1=1.05$ garçon en moyenne.

   **Une famille a en moyenne ~2.05~ enfants, dont ~1.05~ garçon.** Cela fait ~105~ garçons pour ~100~ filles : la règle ne change pas le rapport observé aux naissances.

4. On note ~W~ le nombre d'enfants nés après le premier. Chacune de ces naissances est une épreuve à deux issues : un enfant de l'autre sexe que le premier (succès, de probabilité $\dfrac{1}{2}$ dans les deux cas) ou du même sexe. Les naissances sont indépendantes et la famille s'arrête au premier succès : ~W~ suit la loi géométrique de paramètre $\dfrac{1}{2}$.

   La famille a ~1+W~ enfants, soit en moyenne $1+2=3$ enfants. Elle en a plus de ~4~ quand ~W>3~ :

   $$P(W>3)=\left(\dfrac{1}{2}\right)^3=\dfrac{1}{8}$$

   **Avec cette règle, une famille a en moyenne ~3~ enfants, et une famille sur huit en a plus de ~4~.**
