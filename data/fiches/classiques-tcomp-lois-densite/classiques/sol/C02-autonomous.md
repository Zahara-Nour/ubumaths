La fonction de répartition transforme une durée en un nombre entre ~0~ et ~1~. On la parcourt à l'envers : on part d'un nombre au hasard entre ~0~ et ~1~, et on remonte à la durée.

1. Pour la loi exponentielle de paramètre ~0.2~, $F(t)=1-\mathrm{e}^{-0.2t}$ pour tout $t\geqslant 0$. On résout $F(t)=u$ ; comme ~u<1~, le nombre ~1-u~ a un logarithme :

   $$\begin{align*} 1-\mathrm{e}^{-0.2t} &= u \\ \mathrm{e}^{-0.2t} &= 1-u \\ -0.2t &= \ln(1-u) \\ t &= -5\ln(1-u) \end{align*}$$

   **Donc $t=-5\ln(1-u)$.** Pour ~u=0.5~ et pour ~u=0.9~ :

   $$\begin{align*} -5\ln(0.5) &= 5\ln(2)\approx 3.47 \\ -5\ln(0.1) &= 5\ln(10)\approx 11.51 \end{align*}$$

   Sur la courbe, les points d'ordonnées ~0.5~ et ~0.9~ ont bien pour abscisses environ ~3.5~ et ~11.5~.

2. Soit $t\geqslant 0$. On isole ~U~ dans l'inégalité $Y\leqslant t$ :

   $$\begin{align*} -5\ln(1-U) &\leqslant t \\ \ln(1-U) &\geqslant -0.2t \\ 1-U &\geqslant \mathrm{e}^{-0.2t} \\ U &\leqslant 1-\mathrm{e}^{-0.2t} \end{align*}$$

   On a divisé par ~-5~, ce qui change le sens, puis utilisé l'exponentielle, qui est strictement croissante. Chaque étape est une équivalence. Le nombre $1-\mathrm{e}^{-0.2t}$ est dans $[0\,;1[$ et ~U~ est uniforme, donc :

   $$P(Y\leqslant t)=1-\mathrm{e}^{-0.2t}=F(t)$$

   De plus, ~Y~ est toujours positive. **~Y~ a la même fonction de répartition que ~X~ : elle suit la loi exponentielle de paramètre ~0.2~.**

   Pour tout ~x~ de $[0\,;1]$, $1-U\leqslant x$ équivaut à $U\geqslant 1-x$, de probabilité ~x~. Donc ~1-U~ est uniforme comme ~U~, et $-5\ln(U)$ suit aussi la loi voulue. **Mais `random()` peut renvoyer ~0~, et $\ln(0)$ n'existe pas : le programme s'arrêterait sur une erreur.** Il vaut mieux garder `log(1 - random())`, car `random()` ne renvoie jamais ~1~.

3. On écrit une fonction qui simule une durée, puis une fonction qui compte les appels d'une heure : on additionne des durées tant que leur somme ne dépasse pas ~60~ minutes.

   ```python
   from math import log
   from random import random

   def duree():
       return -5 * log(1 - random())

   def appels():
       nombre = 0
       temps = duree()
       while temps <= 60:
           nombre = nombre + 1
           temps = temps + duree()
       return nombre

   total = 0
   longues = 0
   for k in range(10000):
       d = duree()
       total = total + d
       if d > 5:
           longues = longues + 1
   print(total / 10000)
   print(longues / 10000)

   total = 0
   for k in range(10000):
       total = total + appels()
   print(total / 10000)
   ```

   Les résultats changent à chaque exécution. On les compare aux valeurs attendues :

   $$\begin{align*} E(X) &= \dfrac{1}{0.2}=5 \\ P(X>5) &= \mathrm{e}^{-1}\approx 0.3679 \end{align*}$$

   La moyenne est presque toujours comprise entre ~4.8~ et ~5.2~, et la fréquence entre ~0.35~ et ~0.39~. Avec ~5~ minutes en moyenne entre deux appels, on s'attend à environ $\dfrac{60}{5}=12$ appels par heure : la dernière moyenne est presque toujours comprise entre ~11.8~ et ~12.2~. **Les trois simulations sont en accord avec les valeurs attendues.**

4. La fonction ~g~ est continue et positive sur $[0\,;1]$, et :

   $$\displaystyle\int_0^1 2t\,\mathrm{d}t=\left[t^2\right]_0^1=1$$

   **~g~ est donc une densité.** Sa fonction de répartition est, pour tout ~t~ de $[0\,;1]$ :

   $$G(t)=\displaystyle\int_0^t 2x\,\mathrm{d}x=\left[x^2\right]_0^t=t^2$$

   Première recette : $\sqrt{U}\leqslant t$ équivaut à $U\leqslant t^2$, car les deux nombres sont positifs. Donc :

   $$P\left(\sqrt{U}\leqslant t\right)=P(U\leqslant t^2)=t^2$$

   Seconde recette : on note ~M~ le plus grand des deux nombres. Il est inférieur ou égal à ~t~ quand les deux nombres le sont, chacun avec la probabilité ~t~. Les tirages sont indépendants, donc :

   $$P(M\leqslant t)=t\times t=t^2$$

   **Les deux recettes ont pour fonction de répartition ~G~ : elles conviennent toutes les deux.** L'espérance est :

   $$\displaystyle\int_0^1 t\times 2t\,\mathrm{d}t=\left[\dfrac{2t^3}{3}\right]_0^1=\dfrac{2}{3}$$

   **Le plus grand de deux nombres pris au hasard entre ~0~ et ~1~ vaut donc $\dfrac{2}{3}$ en moyenne.**
