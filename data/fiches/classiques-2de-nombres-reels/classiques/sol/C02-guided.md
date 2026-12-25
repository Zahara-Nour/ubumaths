La distance entre $0.999\ldots$ et ~1~ est plus petite que toutes les puissances ~0.1~, ~0.01~, ~0.001~, etc. : elle ne peut être que nulle.

1.
   a. En ~1~, il y a ~0~ fois ~3~, il reste ~1~. On abaisse un zéro : en ~10~, il y a ~3~ fois ~3~, il reste ~1~. On retrouve le même reste, donc on recommence le même calcul : **le reste est toujours ~1~ et le chiffre suivant est toujours ~3~**.
   b. On a $3\times\dfrac{1}{3}=1$ et $3\times0.333\ldots=0.999\ldots$ On conjecture que **$0.999\ldots=1$**.

2.
   a. On obtient :

      $$\begin{align*} 1-0.9 &= 0.1=10^{-1} \\ 1-0.99 &= 0.01=10^{-2} \\ 1-0.999 &= 0.001=10^{-3} \end{align*}$$

      Avec ~n~ chiffres ~9~, il manque ~1~ au dernier chiffre écrit, qui est au rang ~n~ après la virgule. **La distance est ~10^{-n}~.**

   b. Comme $0.999\ldots\leqslant1$, on a $d\geqslant0$. Comme $0.999\ldots\geqslant0.99\ldots9$, on a $d\leqslant1-0.99\ldots9$, c'est-à-dire $d\leqslant10^{-n}$ d'après la question 2) a). Donc **$0\leqslant d\leqslant10^{-n}$** pour tout entier $n\geqslant1$.
   c. On suppose que ~d>0~. L'écriture décimale de ~d~ a alors au moins un chiffre différent de ~0~. On note ~k~ le rang du premier de ces chiffres après la virgule : on a $d\geqslant10^{-k}$. Or, d'après la question 2) b) avec ~n=k+1~, on a $d\leqslant10^{-(k+1)}$, et ce nombre est strictement plus petit que ~10^{-k}~. C'est une contradiction.

      Donc ~d=0~, c'est-à-dire **$0.999\ldots=1$**. Ce sont deux écritures du même nombre.

3.
   a. Multiplier par ~100~ décale la virgule de deux rangs : $100x=27.27\;27\;27\ldots$, donc **~100x=27+x~**. On en déduit :

      $$\begin{align*} 99x &= 27 \\ x &= \dfrac{27}{99}=\dfrac{3}{11} \end{align*}$$

      La fraction **$\dfrac{3}{11}$** est irréductible, car ~3~ et ~11~ sont deux nombres premiers différents.

   b. On pose $u=0.777\ldots$ Alors ~10u=7+u~, donc ~9u=7~ et **$u=\dfrac{7}{9}$**. Cette fraction est irréductible, car ~7~ est premier et ~9~ n'est pas un multiple de ~7~.

      On pose $v=0.123\,123\,123\ldots$ Le groupe qui se répète a trois chiffres, donc on multiplie par ~1000~ : ~1000v=123+v~. On en déduit :

      $$\begin{align*} 999v &= 123 \\ v &= \dfrac{123}{999}=\dfrac{41}{333} \end{align*}$$

      La fraction **$\dfrac{41}{333}$** est irréductible, car ~41~ est premier et ~333~ n'est pas un multiple de ~41~ ($333=8\times41+5$).

   c. On pose $w=0.999\ldots$ Alors ~10w=9+w~, donc ~9w=9~ et **~w=1~**.

4. On a :

   $$\begin{align*} 1000y &= 1234.34\;34\;34\ldots \\ 10y &= 12.34\;34\;34\ldots \end{align*}$$

   Les chiffres après la virgule sont les mêmes, donc ils disparaissent dans la soustraction :

   $$\begin{align*} 1000y-10y &= 1234-12 \\ 990y &= 1222 \\ y &= \dfrac{1222}{990}=\dfrac{611}{495} \end{align*}$$

   Les décompositions en facteurs premiers sont $611=13\times47$ et $495=3^2\times5\times11$. Elles n'ont aucun facteur commun, donc la fraction est irréductible : **$y=\dfrac{611}{495}$**.

5.
   a. Au départ, le reste est ~3~. À chaque étape, on multiplie le reste par ~10~, puis on divise par ~7~ :

      | étape | chiffre | reste |
      | :---: | :---: | :---: |
      | $30=4\times7+2$ | $4$ | $2$ |
      | $20=2\times7+6$ | $2$ | $6$ |
      | $60=8\times7+4$ | $8$ | $4$ |
      | $40=5\times7+5$ | $5$ | $5$ |
      | $50=7\times7+1$ | $7$ | $1$ |
      | $10=1\times7+3$ | $1$ | $3$ |

      On retrouve le reste ~3~ : les mêmes calculs recommencent. Le groupe ~428571~ se répète sans fin : **$\dfrac{3}{7}=0.428571\,428571\ldots$**

   b. Un reste est un entier plus petit que ~7~ : **les restes possibles sont ~0~, ~1~, ~2~, ~3~, ~4~, ~5~ et ~6~**.

      Si l'on obtient le reste ~0~, la division s'arrête. Sinon, on note les restes obtenus une fois la virgule placée. Il n'y a que six restes possibles, de ~1~ à ~6~ : au bout de sept restes au plus, l'un d'eux apparaît pour la deuxième fois. Comme on abaisse toujours des zéros, on refait alors exactement les mêmes calculs et **les chiffres se répètent**.

6. On raisonne par l'absurde : on suppose que ce nombre est rationnel. À partir d'un certain rang, un même groupe de ~L~ chiffres se répète alors sans fin.

   Les suites de zéros sont de plus en plus longues. Il y en a donc une, située après ce rang, qui contient au moins ~2L~ zéros. Parmi ces ~2L~ chiffres qui se suivent, on trouve un groupe entier de ~L~ chiffres : ce groupe est formé seulement de zéros.

   Comme ce groupe se répète sans fin, il n'y a plus que des zéros ensuite. Or on écrit toujours de nouveaux chiffres ~1~ : c'est une contradiction. **Le nombre $0.1\;01\;001\;0001\ldots$ est irrationnel.**
