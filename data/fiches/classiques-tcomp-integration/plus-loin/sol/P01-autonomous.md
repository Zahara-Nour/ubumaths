L'idée : un volume est l'aire sous la courbe des sections. Trois sections bien choisies donnent alors presque tout, et parfois exactement tout.

1. Plaçons-nous dans une coupe du cône qui contient l'axe. Le rayon de la section à l'abscisse ~x~ est parallèle au rayon de la base. D'après le théorème de Thalès, avec ~x~ dans $]0\,;H]$ :

   $$\dfrac{\text{rayon de la section}}{R}=\dfrac{x}{H}$$

   **Le rayon de la section est donc $\dfrac{Rx}{H}$.** C'est vrai aussi au sommet, où il vaut ~0~. L'aire du disque est $S(x)=\pi\left(\dfrac{Rx}{H}\right)^2$, c'est-à-dire **$S(x)=\dfrac{\pi R^2}{H^2}\,x^2$**.

   La fonction ~S~ est continue sur $[0\,;H]$. Une primitive de ~S~ est $x\mapsto\dfrac{\pi R^2}{H^2}\times\dfrac{x^3}{3}$. Donc :

   $$\begin{align*} V &= \left[\dfrac{\pi R^2}{H^2}\times\dfrac{x^3}{3}\right]_0^H \\ &= \dfrac{\pi R^2}{H^2}\times\dfrac{H^3}{3} \\ &= \dfrac{\pi R^2H}{3} \end{align*}$$

   **On retrouve la formule du cours : le tiers du produit de l'aire de la base par la hauteur.** Le premier outil donne le bon résultat.

2.
   a. On calcule d'abord l'intégrale. Une primitive de ~S~ est la fonction ~F~ définie par $F(x)=\dfrac{kx^4}{4}+\dfrac{px^3}{3}+\dfrac{qx^2}{2}+ux$. Dans ~F(c)-F(-c)~, les termes en ~x^4~ et en ~x^2~ disparaissent, car ils prennent la même valeur en ~-c~ et en ~c~. Il reste :

      $$V=\dfrac{2pc^3}{3}+2uc$$

      On applique ensuite la règle. La longueur est ~2c~ et le milieu est ~0~. On a :

      $$\begin{align*} S(-c) &= -kc^3+pc^2-qc+u \\ S(0) &= u \\ S(c) &= kc^3+pc^2+qc+u \end{align*}$$

      Dans la somme, les termes en ~k~ et en ~q~ s'annulent :

      $$\begin{align*} K &= \dfrac{2c}{6}\left(S(-c)+4S(0)+S(c)\right) \\ &= \dfrac{c}{3}\left(2pc^2+6u\right) \\ &= \dfrac{2pc^3}{3}+2uc \end{align*}$$

      **On a bien ~K=V~.**

   b. Soit $m=\dfrac{a+b}{2}$ le milieu de l'intervalle. On translate la figure pour amener ~m~ en ~0~ : la fonction devient $x\mapsto S(x+m)$. On pose $c=\dfrac{b-a}{2}$. Après la translation, l'intervalle $[a\,;b]$ devient $[-c\,;c]$.

      - La courbe est seulement décalée : les aires, donc l'intégrale, ne changent pas.
      - La longueur et les valeurs aux deux bouts et au milieu sont les mêmes : ~K~ ne change pas.
      - Si ~S~ est un polynôme de degré inférieur ou égal à ~3~, on développe ~S(x+m)~ : c'est encore un polynôme de degré inférieur ou égal à ~3~.

      La question 2) a) s'applique à cette nouvelle fonction. **Donc ~K=V~ sur tout intervalle $[a\,;b]$.**

      Au degré ~4~, on étudie $x\mapsto x^4$ sur $[-1\,;1]$. D'un côté :

      $$\begin{align*} \displaystyle\int_{-1}^{1}x^4\,\mathrm{d}x &= \left[\dfrac{x^5}{5}\right]_{-1}^{1} \\ &= \dfrac{1}{5}+\dfrac{1}{5}=\dfrac{2}{5} \end{align*}$$

      De l'autre, la longueur est ~2~ et les trois valeurs sont ~1~, ~0~ et ~1~ :

      $$K=\dfrac{2}{6}\times(1+4\times0+1)=\dfrac{2}{3}$$

      Ces deux nombres sont différents. **La règle est exacte jusqu'au degré ~3~, mais elle ne l'est plus toujours au degré ~4~.**

3.
   a. Le rayon du tonneau est toujours compris entre ~2.5~ dm et ~3~ dm. **Le tonneau contient donc le cylindre de rayon ~2.5~ dm, et il est contenu dans le cylindre de rayon ~3~ dm**, tous deux de longueur ~9~ dm. Leurs volumes sont :

      $$\pi\times2.5^2\times9=56.25\pi\approx176.7$$

      $$\pi\times3^2\times9=81\pi\approx254.5$$

      **Le volume du tonneau est compris entre ~176.7~ L et ~254.5~ L.** Cet encadrement est très large.

      On applique maintenant la règle. Les sections sont des disques. On a $S(-4.5)=S(4.5)=\pi\times2.5^2=6.25\pi$ et $S(0)=\pi\times3^2=9\pi$. Donc :

      $$\begin{align*} K &= \dfrac{9}{6}\left(6.25\pi+4\times9\pi+6.25\pi\right) \\ &= 1.5\times48.5\pi \\ &= 72.75\pi \end{align*}$$

      **La règle donne $72.75\pi$ dm³, soit environ ~228.6~ L.** C'est tout près des ~228~ litres que contient une « pièce », le tonneau de Bourgogne.

   b. Au milieu, ~x=0~ et le rayon vaut ~3~. Aux deux bouts, $x^2=4.5^2=20.25$ et le rayon vaut $3-\dfrac{40.5}{81}=3-0.5=2.5$. **Ce sont bien les rayons mesurés.** L'aire de la section est :

      $$\begin{align*} S(x) &= \pi\left(3-\dfrac{2x^2}{81}\right)^2 \\ &= \pi\left(9-\dfrac{4x^2}{27}+\dfrac{4x^4}{6\,561}\right) \end{align*}$$

      Une primitive de ~S~ est la fonction ~G~ définie par :

      $$G(x)=\pi\left(9x-\dfrac{4x^3}{81}+\dfrac{4x^5}{32\,805}\right)$$

      On calcule $G(4.5)=\pi(40.5-4.5+0.225)=36.225\pi$. De même, $G(-4.5)=-36.225\pi$. Donc :

      $$V=G(4.5)-G(-4.5)=72.45\pi$$

      **Le volume exact est $72.45\pi$ dm³, soit environ ~227.6~ L.** L'erreur relative de la règle est :

      $$\dfrac{72.75\pi-72.45\pi}{72.45\pi}=\dfrac{0.3}{72.45}\approx0.004$$

      **La règle se trompe d'environ ~0.4~ %, avec trois mesures seulement.** Elle n'est pas exacte, car ~S~ est de degré ~4~.

   c. On a $S(0)=9\pi$. Aux deux bouts, $\dfrac{11\times20.25}{81}=2.75$, donc $S(-4.5)=S(4.5)=\pi(9-2.75)=6.25\pi$. **Ce sont les trois sections mesurées.**

      Ici, ~S~ est un polynôme du second degré. D'après la question 2), la règle est exacte. **Le volume est donc exactement $72.75\pi$ dm³, soit environ ~228.6~ L**, sans calculer d'intégrale.

4.
   a. On commence par un seul intervalle $[a\,;b]$, de milieu ~m~. Le rectangle donne $M=(b-a)\times f(m)$ et le trapèze donne $T=(b-a)\times\dfrac{f(a)+f(b)}{2}$. On calcule :

      $$\begin{align*} \dfrac{2M+T}{3} &= \dfrac{b-a}{3}\left(2f(m)+\dfrac{f(a)+f(b)}{2}\right) \\ &= \dfrac{b-a}{3}\times\dfrac{4f(m)+f(a)+f(b)}{2} \\ &= \dfrac{b-a}{6}\left(f(a)+4f(m)+f(b)\right) \end{align*}$$

      C'est le nombre ~K~ de la règle des trois sections. Ce calcul est vrai sur n'importe quel intervalle, donc sur chacun des ~n~ petits intervalles. On additionne ces ~n~ égalités : **$K_n=\dfrac{2M_n+T_n}{3}$**.

   b. Sur $[1\,;2]$, une primitive de $x\mapsto\dfrac{1}{x}$ est $\ln$. Donc :

      $$\displaystyle\int_1^2\dfrac{1}{x}\,\mathrm{d}x=\ln(2)-\ln(1)=\ln(2)$$

      **La valeur exacte est $\ln(2)\approx0.693147$.** Dans le programme, `x` et `y` sont les bornes de chaque petit intervalle.

      ```python
      from math import exp

      def f(x):
          return 1 / x

      def approche(a, b, n):
          pas = (b - a) / n
          M = 0
          T = 0
          for i in range(n):
              x = a + i * pas
              y = x + pas
              M = M + pas * f((x + y) / 2)
              T = T + pas * (f(x) + f(y)) / 2
          K = (2 * M + T) / 3
          return T, M, K
      ```

      L'appel `approche(1, 2, n)` donne, en arrondissant à $10^{-6}$ :

      | $n$ | $T_n$ | $M_n$ | $K_n$ |
      | --- | --- | --- | --- |
      | $2$ | $0.708333$ | $0.685714$ | $0.693254$ |
      | $10$ | $0.693771$ | $0.692835$ | $0.693147$ |

      On calcule la distance entre chaque résultat et $\ln(2)$ :

      | $n$ | Écart pour $T_n$ | Écart pour $K_n$ |
      | --- | --- | --- |
      | $5$ | $2.5\times10^{-3}$ | $3.1\times10^{-6}$ |
      | $10$ | $6.2\times10^{-4}$ | $1.9\times10^{-7}$ |

      **Quand ~n~ double, l'écart est divisé par ~4~ environ pour les trapèzes, et par ~16~ environ pour la règle des trois sections.** La règle devient donc très vite précise.

   c. Dans le programme, on remplace `1 / x` par `exp(-x ** 2)`, puis on appelle `approche(0, 1, 10)`. On lit $K_{10}\approx0.746824$. Avec ~n=20~, les six premières décimales sont les mêmes.

      **On obtient $\displaystyle\int_0^1\mathrm{e}^{-x^2}\,\mathrm{d}x\approx0.746824$**, sans connaître de primitive.

5.
   a. On regarde le tonneau en coupe. La règle est l'hypoténuse d'un triangle rectangle. Ses côtés de l'angle droit sont la moitié de la longueur, $\dfrac{h}{2}$, et le diamètre, ~2r~. Le théorème de Pythagore donne **$w^2=\left(\dfrac{h}{2}\right)^2+(2r)^2$**.

      Donc $4r^2=w^2-\dfrac{h^2}{4}$, puis $r^2=\dfrac{1}{4}\left(w^2-\dfrac{h^2}{4}\right)$. Le volume du cylindre est :

      $$\begin{align*} V(h) &= \pi r^2h \\ &= \dfrac{\pi}{4}\left(w^2-\dfrac{h^2}{4}\right)h \\ &= \dfrac{\pi}{4}\left(w^2h-\dfrac{h^3}{4}\right) \end{align*}$$

      Une longueur est strictement positive, et $\dfrac{h}{2}$ est plus petit que l'hypoténuse ~w~. **Donc ~0<h<2w~.**

      La fonction ~V~ est dérivable et :

      $$V'(h)=\dfrac{\pi}{4}\left(w^2-\dfrac{3h^2}{4}\right)$$

      Comme ~h>0~ et ~w>0~ :

      $$\begin{align*} V'(h)>0 &\iff h^2<\dfrac{4w^2}{3} \\ &\iff h<\dfrac{2w}{\sqrt{3}} \end{align*}$$

      Ce nombre est bien dans $]0\,;2w[$. La fonction ~V~ est strictement croissante sur $\left]0\,;\dfrac{2w}{\sqrt{3}}\right]$, puis strictement décroissante sur $\left[\dfrac{2w}{\sqrt{3}}\,;2w\right[$. **Le volume est maximal pour $h=\dfrac{2w}{\sqrt{3}}$.**

      Pour cette longueur, $h^2=\dfrac{4w^2}{3}$. Donc :

      $$(2r)^2=w^2-\dfrac{h^2}{4}=w^2-\dfrac{w^2}{3}=\dfrac{2w^2}{3}$$

      Ainsi $h^2=2\times(2r)^2$. Les longueurs sont positives : **$h=\sqrt{2}\times2r$**. **Le tonneau idéal a une longueur égale à $\sqrt{2}$ fois son diamètre, soit environ ~1.4~ fois.**

   b. On écrit $h=t\times\dfrac{2w}{\sqrt{3}}$ : le nombre ~t~ est le rapport entre la longueur du tonneau et la longueur idéale. On remplace ~h~ par $\dfrac{2wt}{\sqrt{3}}$. On a $h^3=\dfrac{8w^3t^3}{3\sqrt{3}}$, donc :

      $$\begin{align*} V(h) &= \dfrac{\pi}{4}\left(\dfrac{2w^3t}{\sqrt{3}}-\dfrac{2w^3t^3}{3\sqrt{3}}\right) \\ &= \dfrac{\pi w^3}{6\sqrt{3}}\left(3t-t^3\right) \end{align*}$$

      Le volume maximal s'obtient pour ~t=1~ : il vaut $\dfrac{\pi w^3}{6\sqrt{3}}\times2$. **Le quotient des deux volumes est donc $\dfrac{3t-t^3}{2}$.**

      Un écart de ~10~ % correspond à ~t=0.9~ ou à ~t=1.1~ :

      - Pour ~t=0.9~ : $\dfrac{2.7-0.729}{2}=0.9855$.
      - Pour ~t=1.1~ : $\dfrac{3.3-1.331}{2}=0.9845$.

      **On perd environ ~1.5~ % du volume maximal dans les deux cas.** C'est très peu.

      Au maximum, la dérivée est nulle. Près du maximum, la dérivée est proche de ~0~ : la courbe de ~V~ est presque horizontale, et le volume varie très peu.

      **Si les tonneaux ont à peu près la forme idéale, la longueur ~w~ suffit donc pour bien estimer leur volume : le marchand avait raison.** Pour un tonneau d'une forme très différente, une seule mesure ne suffirait plus.
