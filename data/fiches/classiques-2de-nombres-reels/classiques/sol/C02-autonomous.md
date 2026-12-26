Décaler la virgule puis soustraire fait disparaître les chiffres qui se répètent ; dans l'autre sens, ce sont les restes d'une division qui obligent les chiffres à se répéter.

1. **Première explication.** On pose $x=0.999\ldots$ Alors $10x=9.999\ldots=9+x$, donc ~9x=9~ et **~x=1~**.

   **Deuxième explication.** On note $d=1-0.999\ldots$ la distance entre $0.999\ldots$ et ~1~. Comme $0.999\ldots$ est compris entre ~0.9~ et ~1~, on a $0\leqslant d\leqslant0.1$. De même, avec ~0.99~, puis ~0.999~, on obtient $d\leqslant0.01$, puis $d\leqslant0.001$, et ainsi de suite.

   Si ~d~ était strictement positif, son écriture décimale aurait un premier chiffre différent de ~0~, à un certain rang ~k~ après la virgule. On aurait $d\geqslant10^{-k}$. Or $d\leqslant10^{-(k+1)}$, en prenant ~k+1~ chiffres ~9~ : c'est une contradiction. Donc ~d=0~, c'est-à-dire **$0.999\ldots=1$**.

   Une autre explication est possible : on multiplie par ~3~ l'égalité $\dfrac{1}{3}=0.333\ldots$

2. On a :

   $$\begin{align*} 1000z &= 2045.45\;45\;45\ldots \\ 10z &= 20.45\;45\;45\ldots \end{align*}$$

   On soustrait :

   $$\begin{align*} 990z &= 2045-20=2025 \\ z &= \dfrac{2025}{990}=\dfrac{45\times45}{45\times22}=\dfrac{45}{22} \end{align*}$$

   Comme $45=3^2\times5$ et $22=2\times11$, la fraction est irréductible : **$z=\dfrac{45}{22}$**.

   On a $1000t=249.999\ldots$ et $100t=24.999\ldots$ On soustrait :

   $$\begin{align*} 900t &= 249-24=225 \\ t &= \dfrac{225}{900}=\dfrac{1}{4} \end{align*}$$

   Donc **$t=\dfrac{1}{4}$**. On remarque que $\dfrac{1}{4}=0.25$ : **le même nombre a deux écritures décimales, ~0.25~ et $0.24\,999\ldots$**

3.
   a. Au départ, le reste est ~1~. À chaque étape, on multiplie le reste par ~10~, puis on divise par ~13~ :

      | étape | chiffre | reste |
      | :---: | :---: | :---: |
      | $10=0\times13+10$ | $0$ | $10$ |
      | $100=7\times13+9$ | $7$ | $9$ |
      | $90=6\times13+12$ | $6$ | $12$ |
      | $120=9\times13+3$ | $9$ | $3$ |
      | $30=2\times13+4$ | $2$ | $4$ |
      | $40=3\times13+1$ | $3$ | $1$ |

      On retrouve le reste ~1~ : les mêmes calculs recommencent. Donc **$\dfrac{1}{13}=0.076923\,076923\ldots$**, et la période, formée des chiffres ~0~, ~7~, ~6~, ~9~, ~2~ et ~3~, a **six chiffres**.

   b. Dans la division par ~q~, un reste est un entier compris entre ~0~ et ~q-1~. Le reste ~0~ n'apparaît jamais, car la division s'arrêterait. Il n'y a donc que ~q-1~ restes possibles, de ~1~ à ~q-1~.

      Une fois la virgule placée, on note les restes l'un après l'autre. Parmi ~q~ restes qui se suivent, deux au moins sont égaux. Entre ces deux restes égaux, on a écrit au plus ~q-1~ chiffres. Ensuite, on abaisse toujours des zéros : à partir du même reste, on refait les mêmes calculs. **Ce groupe d'au plus ~q-1~ chiffres se répète donc sans fin.**

4. On raisonne par l'absurde : on suppose que ce nombre est rationnel. Son écriture ne s'arrête pas, donc, d'après la question 3) b), elle finit par se répéter. On note ~L~ le nombre de chiffres de la période.

   Les suites de zéros sont de plus en plus longues. Il y en a donc une, située dans la partie qui se répète, qui contient au moins ~2L~ zéros. Parmi ces ~2L~ chiffres qui se suivent, on trouve une période entière : elle est formée seulement de zéros.

   Il n'y a donc plus que des zéros ensuite. Or on écrit toujours de nouveaux chiffres ~1~ : c'est une contradiction. **Ce nombre n'est pas rationnel : il est irrationnel.**
