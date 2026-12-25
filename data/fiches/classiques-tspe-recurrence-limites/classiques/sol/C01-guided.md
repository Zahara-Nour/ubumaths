On relit la « démonstration » pour de petites valeurs de ~n~ : l'argument de l'hérédité s'appuie sur des crayons communs aux deux groupes, et il faut vérifier que ces crayons existent.

1.
   a. **Oui.** Un groupe d'un seul crayon ne contient qu'une couleur : $P(1)$ est vraie.
   b. Un crayon rouge et un crayon bleu forment un groupe de ~2~ crayons qui ne sont pas de la même couleur. Ce contre-exemple montre que **$P(2)$ est fausse**.

2.
   a. Sans le dernier crayon, le groupe est formé de $c_1$, $c_2$ et $c_3$. Sans le premier, il est formé de $c_2$, $c_3$ et $c_4$. Les deux groupes ont en commun **les crayons $c_2$ et $c_3$**.
   b. Si $P(3)$ est vraie, alors $c_1$, $c_2$, $c_3$ sont d'une même couleur, et $c_2$, $c_3$, $c_4$ aussi. Le crayon $c_2$ appartient aux deux groupes : la couleur du premier groupe et celle du second sont toutes les deux la couleur de $c_2$. Les quatre crayons ont donc la couleur de $c_2$. Les crayons communs servent à relier les deux groupes.

      **L'implication est bien démontrée.** Cela ne dit pas que $P(3)$ est vraie : cela dit seulement que, si elle l'était, $P(4)$ le serait aussi.

3.
   a. Les crayons communs sont ceux qui ne sont ni le premier ni le dernier : $c_2$, $c_3$, …, $c_n$. Il y en a ~(n+1)-2~, c'est-à-dire **~n-1~**.
   b. Pour relier les deux groupes, il faut au moins un crayon commun : ~n-1>=1~, donc **~n>=2~**.

4. L'erreur est dans l'hérédité, **au passage de ~1~ à ~2~ crayons**, c'est-à-dire pour ~n=1~. Les deux groupes sont alors formés de $c_1$ seul et de $c_2$ seul. Chacun est bien d'une seule couleur, mais ils n'ont aucun crayon en commun : rien n'oblige $c_1$ et $c_2$ à être de la même couleur. Le « donc » de la phrase « donc les ~n+1~ crayons sont tous de la même couleur » est faux pour ~n=1~, et seulement pour ~n=1~.

   Une récurrence avance de rang en rang : $P(1)$ devait donner $P(2)$, qui devait donner $P(3)$, et ainsi de suite. Comme le premier passage manque, on n'atteint jamais $P(2)$, ni aucun des rangs suivants. **L'hérédité doit être démontrée pour tous les rangs à partir de l'initialisation, sans exception.**

5.
   a. On compare les deux nombres.

      | $n$ | $0$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $2^n$ | $1$ | $2$ | $4$ | $8$ | $16$ |
      | $n^2$ | $0$ | $1$ | $4$ | $9$ | $16$ |

      Donc **$Q(0)$, $Q(1)$, $Q(2)$ et $Q(4)$ sont vraies, et $Q(3)$ est fausse**, car ~8<9~.

   b. On développe les deux membres :

      $$\begin{align*} 2n^2-(n+1)^2 &= 2n^2-n^2-2n-1 \\ &= n^2-2n-1 \end{align*}$$

      $$\begin{align*} (n-1)^2-2 &= n^2-2n+1-2 \\ &= n^2-2n-1 \end{align*}$$

      Les deux résultats sont égaux, donc ~2n^2-(n+1)^2=(n-1)^2-2~.

      Si ~n>=3~, alors ~n-1>=2~, donc ~(n-1)^2>=4~ et ~(n-1)^2-2>=2~. La différence ~2n^2-(n+1)^2~ est donc positive : ~2n^2>=(n+1)^2~.

   c. On sait que ~2^n>=n^2~. On multiplie les deux membres par ~2~, qui est positif : ~2^{n+1}>=2n^2~. Comme ~n>=3~, la question 5) b) donne ~2n^2>=(n+1)^2~. Donc ~2^{n+1}>=(n+1)^2~ : **$Q(n+1)$ est vraie**.

   d. L'hérédité est démontrée à partir du rang ~3~, mais $Q(3)$ est fausse. On initialise donc **au rang ~4~**.

      **Initialisation.** ~2^4=16~ et ~4^2=16~, donc $Q(4)$ est vraie.

      **Hérédité.** Soit ~n>=4~ un entier tel que $Q(n)$ est vraie. Comme ~n>=3~, la question 5) c) montre que $Q(n+1)$ est vraie.

      **Conclusion.** Par récurrence, ~2^n>=n^2~ pour tout entier ~n>=4~.

      Avec les résultats de la question 5) a), l'inégalité ~2^n>=n^2~ est vraie **pour tous les entiers naturels sauf ~3~**. Le fait que $Q(0)$, $Q(1)$ et $Q(2)$ soient vraies ne suffisait pas pour conclure.
