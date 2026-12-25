On démontre une inégalité par récurrence, on en tire la limite de $(q^n)$ pour ~q>1~, puis on ramène tous les autres cas à celui-là.

1. On fixe un réel ~x> -1~. Pour tout entier naturel ~n~, on note $P(n)$ la propriété : « ~(1+x)^n>=1+n x~ ».
   a. **Initialisation.** ~(1+x)^0=1~ et ~1+0*x=1~. Comme ~1>=1~, $P(0)$ est vraie.
   b. **Hérédité.** Soit ~n~ un entier naturel tel que $P(n)$ est vraie : ~(1+x)^n>=1+n x~. Comme ~x> -1~, on a ~1+x>0~. **On peut donc multiplier les deux membres par ~1+x~ sans changer le sens de l'inégalité** :

      $$(1+x)^{n+1}\geqslant(1+nx)(1+x)$$

      Si ~1+x~ était négatif, il faudrait changer le sens de l'inégalité, et l'argument ne marcherait plus.

   c. On développe :

      $$\begin{align*} (1+nx)(1+x) &= 1+x+nx+nx^2 \\ &= 1+(n+1)x+nx^2 \end{align*}$$

      Or ~n x^2>=0~, donc ~(1+n x)(1+x)>=1+(n+1)x~. Avec la question 1) b), on obtient ~(1+x)^{n+1}>=1+(n+1)x~ : $P(n+1)$ est vraie.

      **Conclusion.** Par récurrence, pour tout réel ~x> -1~ et pour tout entier naturel ~n~, **~(1+x)^n>=1+n x~**.

2.
   a. Comme ~q>1~, le nombre ~x=q-1~ est strictement positif. Il vérifie donc ~x> -1~, et l'inégalité de Bernoulli s'applique. Comme ~1+x=q~, elle s'écrit ~q^n>=1+n x~.
   b. Comme ~x>0~, $\lim\limits_{n \to +\infty} (1+nx)=+\infty$. Or ~q^n>=1+n x~ pour tout entier naturel ~n~. D'après le théorème de comparaison, **$\lim\limits_{n \to +\infty} q^n=+\infty$**.

3.
   a. Comme ~0<q<1~, on a $\dfrac{1}{q}>1$. D'après la question 2), la suite de terme général $\left(\dfrac{1}{q}\right)^n$ tend vers $+\infty$. Or :

      $$q^n=\dfrac{1}{\left(\frac{1}{q}\right)^n}$$

      L'inverse d'une suite qui tend vers $+\infty$ tend vers ~0~. Donc **$\lim\limits_{n \to +\infty} q^n=0$**.

   b. Comme ~q<0~, on a $q=-\left|q\right|$. Donc $q^n=\left|q\right|^n$ si ~n~ est pair, et $q^n=-\left|q\right|^n$ si ~n~ est impair. Comme $\left|q\right|^n\geqslant0$, dans les deux cas :

      $$-\left|q\right|^n\leqslant q^n\leqslant\left|q\right|^n$$

      Comme ~-1<q<0~, on a $0<\left|q\right|<1$. D'après la question 3) a), $\left|q\right|^n$ tend vers ~0~, et $-\left|q\right|^n$ aussi. D'après le théorème des gendarmes, **$\lim\limits_{n \to +\infty} q^n=0$**.

   c. Si ~q=0~, tous les termes sont nuls à partir du rang ~1~ : la suite **tend vers ~0~**. Si ~q=1~, tous les termes valent ~1~ : la suite **tend vers ~1~**.

4. On utilise une remarque. La définition d'une limite, finie ou infinie, porte sur tous les termes à partir d'un certain rang. Elle s'applique donc en particulier aux termes de rang pair, et aux termes de rang impair. Ainsi, si $(q^n)$ avait une limite, ces deux suites auraient la même limite qu'elle.
   a. Les termes de rang pair valent ~1~ et les termes de rang impair valent ~-1~. Les premiers forment une suite de limite ~1~, les seconds une suite de limite ~-1~. Ces limites sont différentes, donc la suite $(q^n)$ **n'a pas de limite**.
   b. Comme ~q< -1~, on a ~q^2>1~. D'après la question 2), $\lim\limits_{p \to +\infty} \left(q^2\right)^p=+\infty$, donc :

      $$\lim\limits_{p \to +\infty} q^{2p}=+\infty$$

      Le nombre ~q~ est strictement négatif. En multipliant par ~q~ une suite qui tend vers $+\infty$, on obtient :

      $$\lim\limits_{p \to +\infty} q^{2p+1}=-\infty$$

      Les termes de rang pair et ceux de rang impair n'ont pas la même limite, donc la suite $(q^n)$ **n'a pas de limite**.

5. On rassemble les résultats.

   | Valeur de $q$ | Suite $(q^n)$ |
   | --- | --- |
   | $q\leqslant-1$ | pas de limite |
   | $-1<q<1$ | tend vers $0$ |
   | $q=1$ | tend vers $1$ |
   | $q>1$ | tend vers $+\infty$ |

6.
   a. On applique l'inégalité avec ~x=0.01~ : $1.01^n\geqslant1+0.01n$. On est certain que $1.01^n>1000$ dès que ~1+0.01n>1000~, c'est-à-dire ~n>99900~. L'inégalité de Bernoulli garantit donc le résultat **à partir du rang ~99901~**.
   b. On multiplie par ~1.01~ tant que la quantité ne dépasse pas ~1000~.

      ```python
      n = 0
      u = 1
      while u <= 1000:
          u = u * 1.01
          n = n + 1
      print(n)
      ```

      Le programme affiche `695` : $1.01^{694}\approx997.8$ et $1.01^{695}\approx1007.8$. Le premier rang est donc **~695~**.

   c. Le rang garanti, ~99901~, est plus de ~100~ fois plus grand que le premier rang réel, ~695~. **L'inégalité de Bernoulli démontre que la quantité finit par dépasser n'importe quel nombre, mais elle ne dit pas à quelle vitesse.** Elle compare $1.01^n$ à ~1+0.01n~, qui augmente de la même quantité à chaque étape, alors que $1.01^n$ augmente de plus en plus vite.
