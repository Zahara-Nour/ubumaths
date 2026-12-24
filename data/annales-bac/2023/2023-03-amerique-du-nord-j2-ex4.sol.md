*Aucune justification n'était demandée. Voici comment trouver chaque réponse.*

1. **Réponse b) : $0{,}05$.**

   Quand $x$ tend vers $+\infty$, le quotient $\dfrac{\ln x}{x-1}$ est une forme indéterminée. On factorise le dénominateur par $x$ :

   $$\dfrac{\ln x}{x-1}=\dfrac{\ln x}{x}\times\dfrac{1}{1-\frac{1}{x}}$$

   Par croissances comparées, $\lim\limits_{x\to+\infty}\dfrac{\ln x}{x}=0$. De plus, $\lim\limits_{x\to+\infty}\dfrac{1}{1-\frac{1}{x}}=1$. Le produit tend vers $0$, donc :

   $$\lim\limits_{x\to+\infty}f(x)=0{,}05-0=0{,}05.$$
2. **Réponse c).**

   La fonction $h$ est continue sur $[1\,;\,3]$, avec $h(1)=4$ et $h(3)=-1$. Le nombre $1$ est compris entre $-1$ et $4$. D'après le théorème des valeurs intermédiaires, il existe au moins un réel $a$ de $[1\,;\,3]$ tel que $h(a)=1$.

   *Pour les autres réponses :* on ne connaît que trois valeurs de $h$.

   – Réponses a) et b) : entre $-1$ et $1$, la fonction $h$ peut descendre au-dessous de $0$ avant de remonter jusqu'à $4$. Elle n'est alors ni croissante, ni positive.

   – Réponse d) : il y a au moins deux solutions, une entre $-1$ et $1$ et une entre $1$ et $3$. Mais il peut y en avoir d'autres, par exemple entre $3$ et $4$ si $h(4)=2$.
3. **Réponse b).**

   On écrit $\dfrac{v_n}{u_n}=v_n\times\dfrac{1}{u_n}$. Or $\lim\limits_{n\to+\infty}v_n=0$ et, comme $\lim\limits_{n\to+\infty}u_n=+\infty$, on a aussi $\lim\limits_{n\to+\infty}\dfrac{1}{u_n}=0$. Par produit, la suite $\left(\dfrac{v_n}{u_n}\right)$ converge vers $0$.

   *Pour les autres réponses :*

   – Réponse a) : la suite $(v_n)$ tend vers $0$ et ses termes sont strictement positifs, donc $\lim\limits_{n\to+\infty}\dfrac{1}{v_n}=+\infty$. Cette suite diverge.

   – Réponse c) : une suite peut tendre vers $+\infty$ sans être croissante. Par exemple, la suite définie par $u_n=n+3+2\times(-1)^n$ commence par $5$, $2$, $7$, $4$. Elle tend vers $+\infty$, car $u_n\geqslant n+1$.

   – Réponse d) : si $n$ est pair, $(-u_n)^n=(u_n)^n$, qui est positif. La limite ne peut pas être $-\infty.$
4. **Réponse d) : le joueur perd en moyenne 0,50 €.**

   On note $G$ le gain algébrique du joueur, en euros, une fois la participation de 4 € payée. Les six faces sont équiprobables :

   | Résultat du dé | $1$ | pair | $3$ ou $5$ |
   | :-- | :-: | :-: | :-: |
   | Valeur de $G$ | $8$ | $-1$ | $-4$ |
   | Probabilité | $\dfrac{1}{6}$ | $\dfrac{3}{6}$ | $\dfrac{2}{6}$ |

   L'espérance de $G$ est :

   $$\begin{array}{rcl}E(G)&=&\dfrac{8\times1+(-1)\times3+(-4)\times2}{6}\\
   \;\\
   &=&\dfrac{-3}{6}=-0{,}5\end{array}$$
5. **Réponse c) : $p=\dfrac{4}{5}$.**

   L'évènement $X=0$ correspond à trois échecs, donc $P(X=0)=(1-p)^3$. Or $\dfrac{1}{125}=\left(\dfrac{1}{5}\right)^3$. La fonction cube est strictement croissante sur $\mathbb{R}$, donc deux nombres de même cube sont égaux : $1-p=\dfrac{1}{5}$ et $p=\dfrac{4}{5}$.

   *Pour les réponses b) et d) :* on calcule $P(X=1)$ avec $p=\dfrac{4}{5}$.

   $$P(X=1)=3\times\dfrac{4}{5}\times\left(\dfrac{1}{5}\right)^2=\dfrac{12}{125}$$

   Ce n'est aucune des deux valeurs proposées.
