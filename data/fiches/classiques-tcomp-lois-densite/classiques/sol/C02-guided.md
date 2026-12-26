La fonction de répartition transforme une durée en un nombre entre ~0~ et ~1~. On la parcourt à l'envers : on part d'un nombre au hasard entre ~0~ et ~1~, et on remonte à la durée.

1.
   a. ~U~ suit la loi uniforme sur $[0\,;1[$, donc **$P(U\leqslant 0.3)=0.3$**. On appelle succès l'évènement « `random() < 0.3` » : il se produit avec la probabilité ~0.3~. (Pour une loi à densité, prendre $<$ ou $\leqslant$ ne change rien.)
   b. Le nombre ~6U~ est compris entre ~0~ et ~6~, ~6~ exclu. Sa partie entière vaut ~0~, ~1~, ~2~, ~3~, ~4~ ou ~5~, et on ajoute ~1~ : on obtient un entier de ~1~ à ~6~. Pour chaque face ~k~, le programme renvoie ~k~ quand $k-1\leqslant 6U<k$, c'est-à-dire :

      $$\dfrac{k-1}{6}\leqslant U<\dfrac{k}{6}$$

      Cet intervalle a pour longueur $\dfrac{1}{6}$. **Chaque face sort donc avec la probabilité $\dfrac{1}{6}$ : c'est bien un dé équilibré.**

2.
   a. L'espérance est l'inverse du paramètre : $E(X)=\dfrac{1}{0.2}=5$. **Il y a en moyenne ~5~ minutes entre deux appels.** Pour tout $t\geqslant 0$, **$F(t)=1-\mathrm{e}^{-0.2t}$**.
   b. Comme ~u<1~, le nombre ~1-u~ est strictement positif et a un logarithme :

      $$\begin{align*} 1-\mathrm{e}^{-0.2t} &= u \\ \mathrm{e}^{-0.2t} &= 1-u \\ -0.2t &= \ln(1-u) \\ t &= -5\ln(1-u) \end{align*}$$

      **La solution est $t=-5\ln(1-u)$.** Elle est positive, car $0<1-u\leqslant 1$.

   c. Pour ~u=0.5~ et pour ~u=0.9~, on obtient :

      $$\begin{align*} -5\ln(0.5) &= 5\ln(2)\approx 3.47 \\ -5\ln(0.1) &= 5\ln(10)\approx 11.51 \end{align*}$$

      Sur la courbe, les points d'ordonnées ~0.5~ et ~0.9~ ont bien pour abscisses environ ~3.5~ et ~11.5~. **Une durée sur deux est inférieure à ~3.47~ minutes environ, et neuf sur dix sont inférieures à ~11.51~ minutes environ.**

3.
   a. On isole ~U~, en faisant attention au sens des inégalités :

      $$\begin{align*} -5\ln(1-U) &\leqslant t \\ \ln(1-U) &\geqslant -0.2t \\ 1-U &\geqslant \mathrm{e}^{-0.2t} \\ U &\leqslant 1-\mathrm{e}^{-0.2t} \end{align*}$$

      À la première étape, on divise par ~-5~ : l'inégalité change de sens. À la deuxième, on utilise l'exponentielle, qui est strictement croissante. Chaque étape est une équivalence. **Donc $Y\leqslant t$ équivaut à $U\leqslant 1-\mathrm{e}^{-0.2t}$.**

   b. Pour $t\geqslant 0$, le nombre $1-\mathrm{e}^{-0.2t}$ est dans $[0\,;1[$. Comme ~U~ est uniforme, la probabilité que ~U~ soit au plus égal à ce nombre est ce nombre lui-même :

      $$P(Y\leqslant t)=1-\mathrm{e}^{-0.2t}$$

      De plus, ~Y~ est toujours positive. Elle a la même fonction de répartition que ~X~. **~Y~ suit donc la loi exponentielle de paramètre ~0.2~.**

   c. Pour tout ~x~ de $[0\,;1]$, $1-U\leqslant x$ équivaut à $U\geqslant 1-x$. L'intervalle de ~1-x~ à ~1~ a pour longueur ~x~, donc :

      $$P(1-U\leqslant x)=x$$

      **~1-U~ suit donc aussi une loi uniforme entre ~0~ et ~1~**, et $-5\ln(U)$ a la même loi que ~Y~. Mais `random()` peut renvoyer ~0~, et $\ln(0)$ n'existe pas : **le programme s'arrêterait alors sur une erreur**. C'est très rare, mais possible. Avec `log(1 - random())`, il n'y a aucun risque, car `random()` ne renvoie jamais ~1~.

4.
   a. On traduit la formule de la question 2) b).

      ```python
      from math import log
      from random import random

      def duree():
          return -5 * log(1 - random())

      total = 0
      for k in range(10000):
          total = total + duree()
      print(total / 10000)
      ```

      Le résultat change à chaque exécution, mais il est presque toujours compris entre ~4.8~ et ~5.2~. **Il est proche de l'espérance $E(X)=5$.**

   b. On compte les durées de plus de ~5~ minutes.

      ```python
      longues = 0
      for k in range(10000):
          if duree() > 5:
              longues = longues + 1
      print(longues / 10000)
      ```

      La fréquence est presque toujours comprise entre ~0.35~ et ~0.39~. La probabilité est :

      $$P(X>5)=\mathrm{e}^{-0.2\times 5}=\mathrm{e}^{-1}\approx 0.3679$$

      **La simulation est en accord avec le calcul.**

   c. On compte un appel de plus tant que la somme des durées ne dépasse pas ~60~ minutes.

      ```python
      def appels():
          nombre = 0
          temps = duree()
          while temps <= 60:
              nombre = nombre + 1
              temps = temps + duree()
          return nombre

      total = 0
      for k in range(10000):
          total = total + appels()
      print(total / 10000)
      ```

      La moyenne obtenue est presque toujours comprise entre ~11.8~ et ~12.2~. **C'était prévisible : avec ~5~ minutes en moyenne entre deux appels, on s'attend à environ $\dfrac{60}{5}=12$ appels par heure.**

5.
   a. La fonction ~g~ est continue et positive sur $[0\,;1]$. Une primitive de $t\mapsto 2t$ est $t\mapsto t^2$ :

      $$\displaystyle\int_0^1 2t\,\mathrm{d}t=\left[t^2\right]_0^1=1$$

      **~g~ est donc une densité de probabilité.** Pour tout ~t~ de $[0\,;1]$ :

      $$G(t)=\displaystyle\int_0^t 2x\,\mathrm{d}x=\left[x^2\right]_0^t=t^2$$

      **La fonction de répartition est $G(t)=t^2$ sur $[0\,;1]$.**

   b. Soit ~t~ dans $[0\,;1]$. Les nombres $\sqrt{U}$ et ~t~ sont positifs, et la fonction carré est strictement croissante sur les nombres positifs. Donc $\sqrt{U}\leqslant t$ équivaut à $U\leqslant t^2$. Comme $t^2$ est dans $[0\,;1]$ :

      $$P(Z\leqslant t)=P(U\leqslant t^2)=t^2$$

      **~Z~ a pour fonction de répartition ~G~ : elle suit la loi de densité ~g~.** C'est la même méthode : $\sqrt{u}$ est la solution de $G(t)=u$ dans $[0\,;1]$.

   c. On intègre $t\times g(t)$ :

      $$\begin{align*} E(Z) &= \displaystyle\int_0^1 t\times 2t\,\mathrm{d}t \\ &= \left[\dfrac{2t^3}{3}\right]_0^1 \\ &= \dfrac{2}{3} \end{align*}$$

   d. Le plus grand des deux nombres est inférieur ou égal à ~t~ quand les deux nombres le sont. Chacun l'est avec la probabilité ~t~, et les deux tirages sont indépendants. Pour tout ~t~ de $[0\,;1]$ :

      $$P(M\leqslant t)=t\times t=t^2$$

      **~M~ et ~Z~ ont la même fonction de répartition, donc la même loi.** Prendre la racine carrée d'un nombre au hasard ou le plus grand de deux nombres au hasard, c'est fabriquer le même hasard. En particulier, le plus grand des deux vaut en moyenne $\dfrac{2}{3}$.
