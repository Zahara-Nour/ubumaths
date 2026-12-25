L'idée est d'éliminer une inconnue, puis de se servir des multiples : parmi une infinité de solutions réelles, **très peu sont entières**.

1. Les nombres ~x~, ~y~ et ~z~ sont des entiers naturels, et ~z~ est un multiple de ~3~, car les poussins se vendent par trois. Il y a ~100~ volailles, donc ~x+y+z=100~. Trois poussins valent ~1~ pièce, donc ~z~ poussins valent $\dfrac{z}{3}$ pièces. Le prix total donne :

   $$5x+3y+\dfrac{z}{3}=100$$

   On multiplie cette équation par ~3~, puis on remplace ~z~ par ~100-x-y~ :

   $$\begin{align*} 15x+9y+z &= 300 \\ 15x+9y+(100-x-y) &= 300 \\ 14x+8y &= 200 \\ 7x+4y &= 100 \end{align*}$$

2. **Le nombre ~x~ est un multiple de ~4~.** On a ~7x=100-4y=4(25-y)~, et ~25-y~ est un entier : ~7x~ est un multiple de ~4~. Le nombre $8x=4\times2x$ aussi. Or ~x=8x-7x~ : c'est la différence de deux multiples de ~4~, donc un multiple de ~4~.

   **Les valeurs possibles.** On écrit ~x=4k~, où ~k~ est un entier naturel. Alors :

   $$\begin{align*} 28k+4y &= 100 \\ y &= 25-7k \end{align*}$$

   On calcule ensuite ~z~ :

   $$\begin{align*} z &= 100-4k-(25-7k) \\ &= 75+3k \end{align*}$$

   Comme $y\geqslant0$, on a $7k\leqslant25$, donc $k\leqslant\dfrac{25}{7}$. Or $\dfrac{25}{7}\approx3.57$ : ~k~ vaut ~0~, ~1~, ~2~ ou ~3~. Il n'y a pas d'autre possibilité.

   | $k$ | coqs $x$ | poules $y$ | poussins $z$ |
   | --- | --- | --- | --- |
   | $0$ | $0$ | $25$ | $75$ |
   | $1$ | $4$ | $18$ | $78$ |
   | $2$ | $8$ | $11$ | $81$ |
   | $3$ | $12$ | $4$ | $84$ |

   **Vérification.** Sur chaque ligne, le total est ~100~ et ~z~ est un multiple de ~3~. Les prix conviennent aussi :

   $$\begin{align*} 0+75+25 &= 100 \\ 20+54+26 &= 100 \\ 40+33+27 &= 100 \\ 60+12+28 &= 100 \end{align*}$$

   Il y a donc exactement **quatre solutions**, dont **trois avec au moins un coq**.

3. **Mise en équation.** Les nombres ~u~, ~v~ et ~w~ sont des entiers naturels, et ~w~ est pair. On a ~u+v+w=100~ et :

   $$10u+3v+\dfrac{w}{2}=100$$

   On multiplie la seconde équation par ~2~, puis on remplace ~w~ par ~100-u-v~ :

   $$\begin{align*} 20u+6v+w &= 200 \\ 20u+6v+(100-u-v) &= 200 \\ 19u+5v &= 100 \end{align*}$$

   **Le nombre ~u~ est un multiple de ~5~.** On a ~19u=100-5v=5(20-v)~, donc ~19u~ est un multiple de ~5~. Le nombre $20u=5\times4u$ aussi. Or ~u=20u-19u~ : c'est la différence de deux multiples de ~5~, donc un multiple de ~5~.

   **Les solutions.** Comme $v\geqslant0$, on a $19u\leqslant100$, donc $u\leqslant\dfrac{100}{19}$. Or $\dfrac{100}{19}\approx5.26$ : le seul choix est ~u=0~ ou ~u=5~.

   Si ~u=0~, alors ~5v=100~, donc ~v=20~ et ~w=100-0-20=80~. Si ~u=5~, alors ~5v=100-95=5~, donc ~v=1~ et ~w=100-5-1=94~.

   Dans les deux cas, ~w~ est pair. On vérifie les prix : ~0+60+40=100~ et ~50+3+47=100~.

   Il y a **deux solutions** : ~20~ cochons et ~80~ moutons, ou bien ~5~ bœufs, ~1~ cochon et ~94~ moutons. **Une seule** a au moins un animal de chaque sorte : la seconde.

4.
   a. Avec ~m~ timbres à ~6~ centimes et ~p~ timbres à ~9~ centimes, le montant est :

      $$6m+9p=3(2m+3p)$$

      C'est toujours un multiple de ~3~. Mais $100=3\times33+1$ n'est pas un multiple de ~3~ : **c'est impossible**.

   b. **Les montants impossibles.** Pour ~1~, ~2~ et ~4~, un timbre à ~5~ centimes est déjà trop grand. Il faudrait donc seulement des timbres à ~3~ centimes, mais ~1~, ~2~ et ~4~ ne sont pas des multiples de ~3~.

      Pour ~7~, on utilise au plus un timbre à ~5~ centimes. Avec un tel timbre, il reste ~2~ centimes, ce qui est impossible. Sans ce timbre, il faudrait que ~7~ soit un multiple de ~3~, ce qui est faux.

      **Les petits montants possibles.** Ce sont tous les autres, jusqu'à ~10~ :

      $$\begin{align*} 3 &= 1\times3 \\ 5 &= 1\times5 \\ 6 &= 2\times3 \\ 8 &= 3+5 \\ 9 &= 3\times3 \\ 10 &= 2\times5 \end{align*}$$

      **Tous les montants à partir de ~8~ sont possibles.** Soit ~n~ un entier, avec $n\geqslant8$. On note ~t~ le quotient de la division euclidienne de ~n-8~ par ~3~. Le reste est ~0~, ~1~ ou ~2~. On distingue trois cas. Si le reste est ~0~, alors ~n=8+3t~. Si le reste est ~1~, alors ~n=9+3t~. Si le reste est ~2~, alors ~n=10+3t~.

      Dans chaque cas, on part de ~8~, ~9~ ou ~10~ centimes, et on ajoute ~t~ timbres à ~3~ centimes.

      Les seuls montants impossibles sont donc **~1~, ~2~, ~4~ et ~7~**.
