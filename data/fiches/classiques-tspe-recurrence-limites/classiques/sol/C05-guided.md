On cherche d'abord la seule limite possible, puis on démontre que l'écart entre ~q_n~ et ce nombre est majoré par une suite géométrique qui tend vers ~0~.

1.
   a. Les premiers termes de la suite de Fibonacci sont ~1~, ~1~, ~2~, ~3~, ~5~ et ~8~. Donc **~q_1=1~, ~q_2=2~, $q_3=\dfrac{3}{2}$, $q_4=\dfrac{5}{3}$ et $q_5=\dfrac{8}{5}$**.
   b. Pour tout entier ~n>=1~, on note $P(n)$ la propriété : « ~F_n>0~ et ~F_{n+1}>0~ ».

      **Initialisation.** ~F_1=1~ et ~F_2=1~ sont strictement positifs : $P(1)$ est vraie.

      **Hérédité.** Soit ~n>=1~ un entier tel que $P(n)$ est vraie. On sait déjà que ~F_{n+1}>0~. De plus, ~F_{n+2}=F_{n+1}+F_n~ est la somme de deux nombres strictement positifs, donc ~F_{n+2}>0~. Ainsi $P(n+1)$ est vraie.

      **Conclusion.** Par récurrence, pour tout entier ~n>=1~, ~F_n~ et ~F_{n+1}~ sont **strictement positifs**. En particulier ~F_n~ n'est pas nul, donc ~q_n~ existe.

   c. On a ~F_2-F_1=0~. Pour tout entier ~n>=1~, ~F_{n+2}-F_{n+1}=F_n>0~. Chaque terme est donc supérieur ou égal au précédent : **la suite ~(F_n)~ est croissante**.

      Pour tout entier ~n>=1~, $F_{n+1}\geqslant F_n$. On divise par ~F_n~, qui est strictement positif : **$q_n\geqslant1$**.

2.
   a. Pour tout entier ~n>=1~ :

      $$\begin{align*} q_{n+1} &= \dfrac{F_{n+2}}{F_{n+1}} \\ &= \dfrac{F_{n+1}+F_n}{F_{n+1}} \\ &= 1+\dfrac{F_n}{F_{n+1}} \end{align*}$$

      Or $\dfrac{F_n}{F_{n+1}}$ est l'inverse de ~q_n~. Donc $q_{n+1}=1+\dfrac{1}{q_n}$.

   b. Pour tout entier ~n>=1~, $q_n\geqslant1$. En passant à la limite dans cette inégalité large, on obtient $\ell\geqslant1$. En particulier, $\ell$ n'est pas nul.

      La suite de terme général ~q_{n+1}~ tend aussi vers $\ell$. D'après les opérations sur les limites, $1+\dfrac{1}{q_n}$ tend vers $1+\dfrac{1}{\ell}$. Une suite n'a qu'une limite, donc $\ell=1+\dfrac{1}{\ell}$. On multiplie par $\ell$ : **$\ell^2=\ell+1$**.

   c. Le nombre $\ell$ est solution de l'équation ~x^2-x-1=0~. Son discriminant est ~(-1)^2-4*1*(-1)=5~. Les solutions sont :

      $$\dfrac{1-\sqrt{5}}{2}\approx-0.618$$

      $$\dfrac{1+\sqrt{5}}{2}\approx1.618$$

      Comme $\ell\geqslant1$, la première ne convient pas. Donc **$\ell=\dfrac{1+\sqrt{5}}{2}=\Phi$**.

   d. **Non.** On a supposé que la suite converge. On sait seulement que, si elle converge, sa limite est $\Phi$. Il reste à démontrer qu'elle converge.

3.
   a. Le nombre $\Phi$ vérifie $\Phi^2=\Phi+1$. On divise par $\Phi$, qui n'est pas nul : $\Phi=1+\dfrac{1}{\Phi}$. Avec la question 2) a) :

      $$\begin{align*} q_{n+1}-\Phi &= 1+\dfrac{1}{q_n}-1-\dfrac{1}{\Phi} \\ &= \dfrac{1}{q_n}-\dfrac{1}{\Phi} \\ &= \dfrac{\Phi-q_n}{\Phi\times q_n} \end{align*}$$

   b. On prend les valeurs absolues. Comme $\Phi>0$ et ~q_n>0~ :

      $$\left|q_{n+1}-\Phi\right|=\dfrac{\left|q_n-\Phi\right|}{\Phi\times q_n}$$

      Or $q_n\geqslant1$, donc $\Phi\times q_n\geqslant\Phi>0$. Diviser un nombre positif par $\Phi\times q_n$ donne un résultat inférieur ou égal à celui qu'on obtient en le divisant par $\Phi$. Donc **$\left|q_{n+1}-\Phi\right|\leqslant\dfrac{1}{\Phi}\times\left|q_n-\Phi\right|$**.

   c. ~q_1=1~ et $\Phi>1$, donc $\left|q_1-\Phi\right|=\Phi-1$. D'après la question 3) a), $\Phi-1=\dfrac{1}{\Phi}$. Donc $\left|q_1-\Phi\right|=\dfrac{1}{\Phi}$.

      Pour tout entier ~n>=1~, on note $Q(n)$ la propriété : « $\left|q_n-\Phi\right|\leqslant\left(\dfrac{1}{\Phi}\right)^n$ ».

      **Initialisation.** $\left|q_1-\Phi\right|=\dfrac{1}{\Phi}=\left(\dfrac{1}{\Phi}\right)^1$, donc $Q(1)$ est vraie.

      **Hérédité.** Soit ~n>=1~ un entier tel que $Q(n)$ est vraie. D'après la question 3) b), puis d'après $Q(n)$ multipliée par $\dfrac{1}{\Phi}>0$ :

      $$\begin{align*} \left|q_{n+1}-\Phi\right| &\leqslant \dfrac{1}{\Phi}\times\left|q_n-\Phi\right| \\ &\leqslant \dfrac{1}{\Phi}\times\left(\dfrac{1}{\Phi}\right)^n \\ &\leqslant \left(\dfrac{1}{\Phi}\right)^{n+1} \end{align*}$$

      Donc $Q(n+1)$ est vraie.

      **Conclusion.** Par récurrence, pour tout entier ~n>=1~, $\left|q_n-\Phi\right|\leqslant\left(\dfrac{1}{\Phi}\right)^n$.

   d. Pour tout entier ~n>=1~ :

      $$0\leqslant\left|q_n-\Phi\right|\leqslant\left(\dfrac{1}{\Phi}\right)^n$$

      Comme $\Phi>1$, on a $0<\dfrac{1}{\Phi}<1$, donc $\left(\dfrac{1}{\Phi}\right)^n$ tend vers ~0~. D'après le théorème des gendarmes, $\left|q_n-\Phi\right|$ tend vers ~0~. Donc **la suite ~(q_n)~ converge vers le nombre d'or $\Phi$**.

4.
   a. D'après la question 3) a), $q_{n+1}-\Phi=\dfrac{\Phi-q_n}{\Phi\times q_n}$, avec $\Phi\times q_n>0$. Donc :

      - si $q_n<\Phi$, alors $q_{n+1}>\Phi$ ;
      - si $q_n>\Phi$, alors $q_{n+1}<\Phi$.

      Pour tout entier ~n>=1~, on note $R(n)$ la propriété : « $\Phi$ est strictement compris entre ~q_n~ et ~q_{n+1}~ ».

      **Initialisation.** ~q_1=1~, ~q_2=2~ et $1<\Phi<2$ : $R(1)$ est vraie.

      **Hérédité.** Soit ~n>=1~ un entier tel que $R(n)$ est vraie. Alors ~q_{n+1}~ est différent de $\Phi$. Si $q_{n+1}<\Phi$, alors $q_{n+2}>\Phi$ ; si $q_{n+1}>\Phi$, alors $q_{n+2}<\Phi$. Dans les deux cas, $\Phi$ est strictement compris entre ~q_{n+1}~ et ~q_{n+2}~ : $R(n+1)$ est vraie.

      **Conclusion.** Par récurrence, **$\Phi$ est strictement compris entre ~q_n~ et ~q_{n+1}~ pour tout entier ~n>=1~**.

   b. Les termes suivants de la suite de Fibonacci sont ~F_7=13~, ~F_8=21~, ~F_9=34~, ~F_{10}=55~ et ~F_{11}=89~. Donc $q_9=\dfrac{55}{34}\approx1.61765$ et $q_{10}=\dfrac{89}{55}\approx1.61818$. D'après la question 4) a) :

      $$\dfrac{55}{34}<\Phi<\dfrac{89}{55}$$

      L'amplitude de cet encadrement est :

      $$\begin{align*} \dfrac{89}{55}-\dfrac{55}{34} &= \dfrac{89\times34-55\times55}{55\times34} \\ &= \dfrac{3026-3025}{1870} \\ &= \dfrac{1}{1870} \end{align*}$$

5.
   a. D'après la question 3) c), il suffit que $\left(\dfrac{1}{\Phi}\right)^n\leqslant10^{-6}$. À la calculatrice :

      $$\begin{align*} \left(\dfrac{1}{\Phi}\right)^{28} &\approx 1.41\times10^{-6} \\ \left(\dfrac{1}{\Phi}\right)^{29} &\approx 8.70\times10^{-7} \end{align*}$$

      La suite de terme général $\left(\dfrac{1}{\Phi}\right)^n$ est décroissante, donc la précision est garantie **à partir du rang ~29~**.

   b. On calcule les termes de la suite de Fibonacci deux par deux, tant que l'écart est trop grand.

      ```python
      from math import sqrt

      phi = (1 + sqrt(5)) / 2
      n = 1
      a = 1
      b = 1
      while abs(b/a - phi) > 10**-6:
          a, b = b, a + b
          n = n + 1
      print(n)
      ```

      Dans ce programme, `a` contient ~F_n~ et `b` contient ~F_{n+1}~. Il affiche `16` : le premier rang est **~16~**.

      Le rang garanti, ~29~, est nettement plus grand. En effet, à la question 3) b), on a remplacé $\Phi\times q_n$ par $\Phi$. Or ~q_n~ est proche de $\Phi$ : à chaque étape, l'écart est en réalité divisé par un nombre proche de $\Phi^2\approx2.6$, et pas seulement par $\Phi\approx1.6$. La majoration suffit pour démontrer la convergence, mais elle sous-estime sa vitesse.
