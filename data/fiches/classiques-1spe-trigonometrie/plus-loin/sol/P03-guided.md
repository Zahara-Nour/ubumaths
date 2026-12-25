Une seule idée, répétée : une fonction nulle en ~0~ dont la dérivée est positive reste positive. Chaque inégalité donne le signe de la dérivée suivante, et le sinus se retrouve coincé entre deux polynômes.

1.
   a. D'après les dérivées admises, $u'(x)=1-\cos x$ et $v'(x)=-\sin x+2x$.

   b. La dérivée de ~f~ est positive ou nulle sur $[0\,;+\infty[$, donc ~f~ est croissante sur cet intervalle. Pour tout ~x>=0~, on a donc ~f(x)>=f(0)~, c'est-à-dire **~f(x)>=0~**.

2. À chaque étape, on vérifie que ~f(0)=0~, puis on étudie le signe de ~f'(x)~.
   a. $f(0)=0-\sin0=0$ et $f'(x)=1-\cos x$. Un cosinus est au plus égal à ~1~, donc ~f'(x)>=0~. D'après le principe, $x-\sin x\geqslant0$, soit **$\sin x\leqslant x$**.

   b. $f(0)=\cos0-1+0=0$ et $f'(x)=-\sin x+x$, qui est positif ou nul d'après la question a). Donc $\cos x-1+\dfrac{x^2}{2}\geqslant0$, soit **$\cos x\geqslant1-\dfrac{x^2}{2}$**.

   c. On pose $f(x)=\sin x-x+\dfrac{x^3}{6}$. On a ~f(0)=0~ et :

      $$f'(x)=\cos x-1+\dfrac{x^2}{2}$$

      Cette dérivée est positive ou nulle d'après la question b). Donc ~f(x)>=0~, soit **$\sin x\geqslant x-\dfrac{x^3}{6}$**.

   d. On pose $g(x)=1-\dfrac{x^2}{2}+\dfrac{x^4}{24}-\cos x$. On a ~g(0)=1-1=0~ et :

      $$g'(x)=-x+\dfrac{x^3}{6}+\sin x$$

      Cette dérivée est positive ou nulle d'après la question c). Donc ~g(x)>=0~ : l'inégalité sur le cosinus est démontrée.

      On pose enfin $h(x)=x-\dfrac{x^3}{6}+\dfrac{x^5}{120}-\sin x$. On a ~h(0)=0~ et :

      $$h'(x)=1-\dfrac{x^2}{2}+\dfrac{x^4}{24}-\cos x$$

      C'est ~g(x)~, qui est positif ou nul. Donc ~h(x)>=0~, ce qui donne l'inégalité de droite. Celle de gauche est la question c).

3.
   a. Pour ~x=0.5~ :

      $$\begin{align*} x-\dfrac{x^3}{6} &= \dfrac{23}{48}\approx0.4791667 \\ x-\dfrac{x^3}{6}+\dfrac{x^5}{120} &= \dfrac{1841}{3840}\approx0.4794271 \end{align*}$$

      On arrondit le premier nombre par défaut et le second par excès : **$0.479166<\sin0.5<0.479428$**.

   b. $10^\circ$ correspond à $x=10\times\dfrac{\pi}{180}=\dfrac{\pi}{18}$ radians, et $x-\dfrac{x^3}{6}\approx$ **~0.173647~**.

      D'après l'encadrement de la question 2) d), $\sin x$ dépasse ce nombre d'au plus $\dfrac{x^5}{120}$. Or $\dfrac{x^5}{120}\approx1.35\times10^{-6}$ : l'erreur est **inférieure à $1.4\times10^{-6}$**.

4.
   a. On prend ~k=0~, ~k=1~, puis ~k=2~ :

      $$\begin{align*} t_1 &= -x\times\dfrac{x^2}{2\times3}=-\dfrac{x^3}{6} \\ t_2 &= \dfrac{x^3}{6}\times\dfrac{x^2}{4\times5}=\dfrac{x^5}{120} \\ t_3 &= -\dfrac{x^5}{120}\times\dfrac{x^2}{6\times7}=-\dfrac{x^7}{5040} \end{align*}$$

   b. On calcule le terme suivant avec la formule, puis on l'ajoute à la somme :

      ```python
      def sinus(x, n):
          t = x
          s = x
          for k in range(n - 1):
              t = -t * x**2 / ((2*k+2) * (2*k+3))
              s = s + t
          return s
      ```

      La boucle ajoute ~n-1~ termes au premier : cela fait bien ~n~ termes.

   c. Pour ~x=1~, $t_3=-\dfrac{1}{5040}$. Donc :

      $$\begin{align*} t_4 &= \dfrac{1}{5040\times8\times9}=\dfrac{1}{362880}\approx2.8\times10^{-6} \\ t_5 &= -\dfrac{1}{362880\times10\times11}\approx-2.5\times10^{-8} \end{align*}$$

      Avec quatre termes, le premier terme négligé est $t_4$ : il dépasse ~10^{-6}~, donc la précision n'est pas garantie. Avec **cinq termes**, l'erreur est au plus $2.5\times10^{-8}$. On calcule :

      $$1-\dfrac{1}{6}+\dfrac{1}{120}-\dfrac{1}{5040}+\dfrac{1}{362880}=\dfrac{305353}{362880}$$

      `sinus(1, 5)` donne ce nombre : **$\sin1\approx0.841471$**.

   d. Sur le cercle trigonométrique, les images de ~2~ et de $\pi-2$ sont symétriques par rapport à l'axe des ordonnées : elles ont la même ordonnée, donc $\sin2=\sin(\pi-2)$.

      Avec cinq termes, l'erreur est au plus la valeur absolue de $t_5$, c'est-à-dire $\dfrac{x^{11}}{39916800}$. Cela donne environ $5.1\times10^{-5}$ pour ~x=2~, mais environ $1.1\times10^{-7}$ pour $x=\pi-2\approx1.14$.

      Pour le même travail, le résultat est bien plus précis. **Plus ~x~ est petit, plus les termes diminuent vite.** Les symétries du cercle et les tours complets ramènent toujours le calcul d'un sinus à un nombre de $\left[0\,;\dfrac{\pi}{2}\right]$, au signe près.
