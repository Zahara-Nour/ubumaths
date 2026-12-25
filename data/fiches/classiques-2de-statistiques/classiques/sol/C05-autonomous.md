L'idée : une personne qui a beaucoup d'amis est citée par beaucoup de personnes. Dans la liste des amis d'amis, elle compte donc plusieurs fois.

1. On compte les segments qui partent de chaque point : A a ~4~ amis, B et C en ont ~2~, D et E en ont ~1~. La somme est ~4+2+2+1+1=10~, donc ~m=10/5=2~.

   Chaque personne est citée par chacun de ses amis : A est citée ~4~ fois avec le nombre ~4~, B et C sont citées ~2~ fois avec le nombre ~2~, D et E sont citées ~1~ fois avec le nombre ~1~. La liste contient ~10~ nombres, et leur somme est :

   $$4^2+2^2+2^2+1^2+1^2=26$$

   Donc ~M=26/10=2.6~. **On obtient ~m=2~ et ~M=2.6~.**

   Dans la moyenne ~m~, chaque personne compte une seule fois. **Dans la moyenne ~M~, une personne qui a beaucoup d'amis est citée beaucoup de fois : elle pèse plus lourd.**

2.
   a. Chaque personne a ~2~ amis, donc ~m=2~. La liste des amis d'amis contient ~10~ nombres, tous égaux à ~2~, donc ~M=2~. **Les deux moyennes sont égales.**
   b. **Non.** On choisit une personne qui a le plus grand nombre d'amis. Tous ses amis ont au plus autant d'amis qu'elle. La moyenne de leurs nombres d'amis ne dépasse donc pas son propre nombre. Cette personne n'a pas moins d'amis que ses amis en moyenne.

3.
   a. C'est une identité remarquable : ~(k-m)^2=k^2-2mk+m^2~. On prend la moyenne de chaque terme sur les ~N~ personnes, par linéarité de la moyenne. La moyenne des ~k^2~ est ~q~. La moyenne des ~2mk~ est $2m\times m$, car celle des ~k~ est ~m~. Le nombre ~m^2~ ne dépend pas de la personne.

      $$\begin{align*} s^2 &= q-2m\times m+m^2 \\ &= q-2m^2+m^2 \\ &= q-m^2 \end{align*}$$

      **On obtient bien ~s^2=q-m^2~.**

   b. Une personne qui a ~k~ amis est citée ~k~ fois, chaque fois avec le nombre ~k~. Elle ajoute donc ~k~ nombres à la liste, et ~k^2~ à sa somme. L'effectif de la liste est la somme des nombres d'amis, ~N*m~. La somme de la liste est la somme des carrés, ~N*q~. Le nombre ~m~ n'est pas nul, car chacun a au moins un ami. De plus, ~q=m^2+s^2~ d'après la question 3) a).

      $$\begin{align*} M &= \dfrac{Nq}{Nm} = \dfrac{q}{m} \\ &= \dfrac{m^2+s^2}{m} \\ &= m+\dfrac{s^2}{m} \end{align*}$$

      **C'est la formule demandée.** Dans le réseau de départ, ~q=26/5=5.2~, donc ~s^2=5.2-2^2=1.2~ et $2+\dfrac{1.2}{2}=2.6$ : on retrouve ~M~.

      Comme $s^2\geqslant0$ et ~m>0~, on a $\dfrac{s^2}{m}\geqslant0$. **On en déduit que $M\geqslant m$ dans tous les réseaux.** L'égalité a lieu si et seulement si ~s=0~, c'est-à-dire si toutes les personnes ont le même nombre d'amis, comme dans le cercle.

4.
   a. La vedette a ~100~ amis, et chacune des ~100~ autres personnes en a ~1~. La somme des nombres d'amis est ~100+100=200~, et la somme de leurs carrés est $100^2+100\times1^2=10\,100$.

      $$\dfrac{200}{101}\approx1.98$$

      $$\dfrac{10\,100}{200}=50.5$$

      **La moyenne ~m~ est environ ~1.98~, et ~M=50.5~.** Les ~100~ personnes ont toutes moins d'amis que leur seul ami, la vedette.

   b. La moyenne des deux effectifs est ~(10+30)/2=20~. Pour les réponses, ~10~ élèves répondent ~10~, et ~30~ élèves répondent ~30~ :

      $$\dfrac{10\times10+30\times30}{40}=\dfrac{1\,000}{40}=25$$

      **La moyenne des effectifs est ~20~, mais celle des réponses est ~25~.** Le grand groupe est cité par ~30~ élèves, le petit par ~10~ seulement. C'est la même idée que pour les amis d'amis : la grande valeur est la plus souvent citée.
