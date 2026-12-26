L'idée est d'éliminer une inconnue, puis de se servir des multiples : parmi une infinité de solutions réelles, **très peu sont entières**.

1.
   a. On compte des animaux : ~x~, ~y~ et ~z~ sont des **entiers naturels**. De plus, ~z~ est un multiple de ~3~, car les poussins se vendent par trois.

      Il y a ~100~ volailles : **~x+y+z=100~**.

      Trois poussins valent ~1~ pièce, donc ~z~ poussins valent $\dfrac{z}{3}$ pièces. Le prix total est de ~100~ pièces :

      $$5x+3y+\dfrac{z}{3}=100$$

   b. On a ~4+18+78=100~ volailles. Le nombre ~78~ est un multiple de ~3~, et le prix est :

      $$\begin{align*} 5\times4+3\times18+\dfrac{78}{3} &= 20+54+26 \\ &= 100 \end{align*}$$

      **Cet achat convient.**

2.
   a. La première équation donne **~z=100-x-y~**.

   b. On multiplie d'abord l'équation du prix par ~3~, pour ne plus avoir de fraction. On remplace ensuite ~z~ :

      $$\begin{align*} 15x+9y+z &= 300 \\ 15x+9y+(100-x-y) &= 300 \\ 14x+8y+100 &= 300 \\ 14x+8y &= 200 \end{align*}$$

      On divise les deux membres par ~2~ : **~7x+4y=100~**.

   c. On isole ~y~ :

      $$\begin{align*} 4y &= 100-7x \\ y &= 25-\dfrac{7x}{4} \end{align*}$$

      Pour ~x=1~, on trouve ~y=25-1.75=23.25~. Pour ~x=2~, on trouve ~y=25-3.5=21.5~.

      À chaque nombre réel ~x~ correspond une valeur de ~y~ : l'équation a **une infinité de solutions réelles**. Mais ces deux-là ne conviennent pas pour des volailles, car ~23.25~ et ~21.5~ ne sont pas des entiers.

3.
   a. On a :

      $$7x=100-4y=4(25-y)$$

      Comme ~25-y~ est un entier, **~7x~ est un multiple de ~4~**.

   b. On a ~8x-7x=x~. Le nombre $8x=4\times2x$ est un multiple de ~4~, et ~7x~ aussi. La différence de deux multiples de ~4~ est un multiple de ~4~, donc **~x~ est un multiple de ~4~**.

   c. On remplace ~x~ par ~4k~ dans l'équation ~7x+4y=100~ :

      $$\begin{align*} 28k+4y &= 100 \\ 4y &= 100-28k \\ y &= 25-7k \end{align*}$$

      On calcule ensuite ~z~ :

      $$\begin{align*} z &= 100-x-y \\ &= 100-4k-(25-7k) \\ &= 75+3k \end{align*}$$

      Donc **~y=25-7k~ et ~z=75+3k~**.

4.
   a. On résout l'inéquation :

      $$\begin{align*} 25-7k &\geqslant 0 \\ 25 &\geqslant 7k \\ k &\leqslant \dfrac{25}{7} \end{align*}$$

      Or $\dfrac{25}{7}\approx3.57$, et ~k~ est un entier naturel. Les valeurs possibles sont **~0~, ~1~, ~2~ et ~3~**.

   b. On calcule ~x=4k~, ~y=25-7k~ et ~z=75+3k~ :

      | $k$ | coqs $x$ | poules $y$ | poussins $z$ |
      | --- | --- | --- | --- |
      | $0$ | $0$ | $25$ | $75$ |
      | $1$ | $4$ | $18$ | $78$ |
      | $2$ | $8$ | $11$ | $81$ |
      | $3$ | $12$ | $4$ | $84$ |

      Sur chaque ligne, le total est ~100~ et ~z~ est un multiple de ~3~. On vérifie les prix :

      $$\begin{align*} 0+75+25 &= 100 \\ 20+54+26 &= 100 \\ 40+33+27 &= 100 \\ 60+12+28 &= 100 \end{align*}$$

      Il y a donc **quatre solutions**, dont **trois avec au moins un coq**.

   c. Les coqs coûtent au plus ~100~ pièces : $5x\leqslant100$, donc $x\leqslant20$. Les valeurs de ~0~ à ~20~ sont données par `range(21)`.

      De même, $3y\leqslant100$, donc $y\leqslant\dfrac{100}{3}$. Comme $\dfrac{100}{3}\approx33.3$, l'entier ~y~ va de ~0~ à ~33~ : c'est `range(34)`.

      Le programme affiche `0 25 75`, `4 18 78`, `8 11 81` puis `12 4 84`.

      **Ce sont bien les quatre solutions trouvées par le calcul.**

5.
   a. Deux moutons valent ~1~ pièce, donc ~w~ moutons valent $\dfrac{w}{2}$ pièces. Les deux équations sont ~u+v+w=100~ et :

      $$10u+3v+\dfrac{w}{2}=100$$

      On multiplie la seconde par ~2~, puis on remplace ~w~ par ~100-u-v~ :

      $$\begin{align*} 20u+6v+w &= 200 \\ 20u+6v+(100-u-v) &= 200 \\ 19u+5v+100 &= 200 \\ 19u+5v &= 100 \end{align*}$$

   b. On a ~19u=100-5v=5(20-v)~, et ~20-v~ est un entier : ~19u~ est un multiple de ~5~. Le nombre $20u=5\times4u$ aussi.

      Or ~20u-19u=u~ : c'est la différence de deux multiples de ~5~. Donc **~u~ est un multiple de ~5~**.

   c. Comme $v\geqslant0$, on a $19u\leqslant100$, donc $u\leqslant\dfrac{100}{19}$. Or $\dfrac{100}{19}\approx5.26$ : le seul choix est ~u=0~ ou ~u=5~.

      Si ~u=0~, alors ~5v=100~, donc ~v=20~ et ~w=100-0-20=80~.

      Si ~u=5~, alors ~5v=100-95=5~, donc ~v=1~ et ~w=100-5-1=94~.

      Dans les deux cas, ~w~ est pair. On vérifie les prix : ~0+60+40=100~ et ~50+3+47=100~.

      Il y a **deux solutions** : ~20~ cochons et ~80~ moutons, ou bien ~5~ bœufs, ~1~ cochon et ~94~ moutons. **Une seule** a au moins un animal de chaque sorte : la seconde.

   d. On a $10u\leqslant100$, donc $u\leqslant10$ : on écrit `range(11)`. On a $3v\leqslant100$, comme pour les poules : on garde `range(34)`.

      ```python
      for u in range(11):
          for v in range(34):
              w = 100 - u - v
              if 19 * u + 5 * v == 100:
                  print(u, v, w)
      ```

      Le programme affiche `0 20 80` puis `5 1 94`.

      **On retrouve les deux solutions.**

6.
   a. On cherche deux entiers naturels ~m~ et ~p~ tels que ~6m+9p=100~. Or :

      $$6m+9p=3(2m+3p)$$

      Le montant obtenu est donc toujours un multiple de ~3~. Mais $100=3\times33+1$ n'est pas un multiple de ~3~ : **c'est impossible**.

   b. Avec un seul timbre à ~5~ centimes, on dépasse déjà ~4~ centimes. Pour ~1~, ~2~ et ~4~, il faudrait donc seulement des timbres à ~3~ centimes. Or ~1~, ~2~ et ~4~ ne sont pas des multiples de ~3~ : ces montants sont impossibles.

      Pour ~7~, on utilise au plus un timbre à ~5~ centimes. Avec un tel timbre, il reste ~2~ centimes, ce qui est impossible. Sans ce timbre, il faudrait que ~7~ soit un multiple de ~3~, ce qui est faux.

      Les autres montants sont possibles :

      $$\begin{align*} 3 &= 1\times3 \\ 5 &= 1\times5 \\ 6 &= 2\times3 \\ 8 &= 3+5 \\ 9 &= 3\times3 \\ 10 &= 2\times5 \end{align*}$$

      Les montants impossibles sont **~1~, ~2~, ~4~ et ~7~**.

   c. Les montants ~8~, ~9~ et ~10~ sont possibles et se suivent. Soit ~n~ un entier supérieur à ~10~. On note ~t~ le quotient de la division euclidienne de ~n-8~ par ~3~. Le reste est ~0~, ~1~ ou ~2~. On distingue trois cas. Si le reste est ~0~, alors ~n=8+3t~. Si le reste est ~1~, alors ~n=9+3t~. Si le reste est ~2~, alors ~n=10+3t~.

      Dans chaque cas, on part de ~8~, ~9~ ou ~10~ centimes, et on ajoute ~t~ timbres à ~3~ centimes. Par exemple, $100=10+3\times30$ : deux timbres à ~5~ centimes et ~30~ timbres à ~3~ centimes.

      **Tous les montants entiers supérieurs à ~10~ centimes sont possibles.**
