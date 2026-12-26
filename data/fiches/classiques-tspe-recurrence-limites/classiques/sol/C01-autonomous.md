On teste l'argument de l'hérédité pour de petites valeurs de ~n~ : il s'appuie sur des crayons communs aux deux groupes, et il faut vérifier que ces crayons existent.

1. L'initialisation est correcte. Dans l'hérédité, les deux groupes de ~n~ crayons sont :

   - sans le dernier : $c_1$, $c_2$, …, $c_n$ ;
   - sans le premier : $c_2$, $c_3$, …, $c_{n+1}$.

   Chaque groupe est d'une seule couleur si $P(n)$ est vraie. Pour en déduire que les deux couleurs sont les mêmes, il faut un crayon qui appartienne aux deux groupes. Les crayons communs sont $c_2$, …, $c_n$ : il y en a ~n-1~. L'argument exige donc ~n-1>=1~, c'est-à-dire ~n>=2~.

   Pour ~n=1~, les deux groupes sont formés de $c_1$ seul et de $c_2$ seul. Ils n'ont aucun crayon en commun, et $c_1$ peut être rouge et $c_2$ bleu. **La phrase « donc les ~n+1~ crayons sont tous de la même couleur » est fausse pour ~n=1~, et seulement pour ~n=1~.**

2. **Oui.** Pour ~n=3~, les groupes $c_1$, $c_2$, $c_3$ et $c_2$, $c_3$, $c_4$ ont deux crayons communs. Si $P(3)$ est vraie, chaque groupe est d'une seule couleur, qui est celle de $c_2$ : les quatre crayons ont donc la même couleur. L'implication « si $P(3)$ est vraie, alors $P(4)$ est vraie » est bien démontrée.

   Mais une récurrence avance de rang en rang. Le passage de $P(1)$ à $P(2)$ manque : on n'atteint jamais $P(2)$, ni $P(3)$, ni aucun des rangs suivants. **Une hérédité qui manque à un seul rang suffit à faire tomber toute la démonstration.**

3. Pour tout entier naturel ~n~, on note $Q(n)$ la propriété : « ~2^n>=n^2~ ». On teste les premiers rangs.

   | $n$ | $0$ | $1$ | $2$ | $3$ | $4$ |
   | --- | --- | --- | --- | --- | --- |
   | $2^n$ | $1$ | $2$ | $4$ | $8$ | $16$ |
   | $n^2$ | $0$ | $1$ | $4$ | $9$ | $16$ |

   $Q(0)$, $Q(1)$, $Q(2)$ sont vraies, $Q(3)$ est fausse et $Q(4)$ est vraie. On démontre par récurrence que $Q(n)$ est vraie pour tout entier ~n>=4~.

   **Initialisation.** ~2^4=16~ et ~4^2=16~, donc $Q(4)$ est vraie.

   **Hérédité.** Soit ~n>=4~ un entier tel que ~2^n>=n^2~. En multipliant par ~2~, on obtient ~2^{n+1}>=2n^2~. On compare ~2n^2~ et ~(n+1)^2~ :

   $$\begin{align*} 2n^2-(n+1)^2 &= n^2-2n-1 \\ &= (n-1)^2-2 \end{align*}$$

   Comme ~n>=4~, on a ~(n-1)^2>=9~, donc cette différence est positive et ~2n^2>=(n+1)^2~. Ainsi ~2^{n+1}>=(n+1)^2~ : $Q(n+1)$ est vraie.

   **Conclusion.** Par récurrence, ~2^n>=n^2~ pour tout entier ~n>=4~.

   L'inégalité est donc vraie **pour tous les entiers naturels sauf ~3~**. On ne pouvait pas initialiser à ~0~ : la propriété est vraie aux rangs ~0~, ~1~ et ~2~, mais le passage de ~2~ à ~3~ est impossible.
