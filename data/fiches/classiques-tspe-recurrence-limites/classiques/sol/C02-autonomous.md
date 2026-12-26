On démontre une inégalité par récurrence, on en tire la limite de $(q^n)$ pour ~q>1~, puis on ramène tous les autres cas à celui-là.

1. On fixe un réel ~x> -1~. Pour tout entier naturel ~n~, on note $P(n)$ la propriété : « ~(1+x)^n>=1+n x~ ».

   **Initialisation.** ~(1+x)^0=1~ et ~1+0*x=1~, donc $P(0)$ est vraie.

   **Hérédité.** Soit ~n~ un entier naturel tel que $P(n)$ est vraie. **L'hypothèse ~x> -1~ donne ~1+x>0~** : on peut multiplier les deux membres de ~(1+x)^n>=1+n x~ par ~1+x~ sans changer le sens de l'inégalité.

   $$\begin{align*} (1+x)^{n+1} &\geqslant (1+nx)(1+x) \\ &= 1+(n+1)x+nx^2 \\ &\geqslant 1+(n+1)x \end{align*}$$

   La deuxième ligne est le développement du produit, et la dernière vient de ~n x^2>=0~. Donc $P(n+1)$ est vraie.

   **Conclusion.** Par récurrence, ~(1+x)^n>=1+n x~ pour tout réel ~x> -1~ et tout entier naturel ~n~.

2. **Cas ~q>1~.** On pose ~x=q-1~ : ~x>0~ et ~q=1+x~. L'inégalité de Bernoulli donne ~q^n>=1+n x~. Comme ~x>0~, $\lim\limits_{n \to +\infty} (1+nx)=+\infty$. D'après le théorème de comparaison, **$\lim\limits_{n \to +\infty} q^n=+\infty$**.

   **Cas ~0<q<1~.** Alors $\dfrac{1}{q}>1$, donc $\left(\dfrac{1}{q}\right)^n$ tend vers $+\infty$ d'après le cas précédent. Or $q^n$ est l'inverse de $\left(\dfrac{1}{q}\right)^n$, donc **$\lim\limits_{n \to +\infty} q^n=0$**.

   **Cas ~-1<q<0~.** On a $q^n=\left|q\right|^n$ si ~n~ est pair et $q^n=-\left|q\right|^n$ si ~n~ est impair, donc :

   $$-\left|q\right|^n\leqslant q^n\leqslant\left|q\right|^n$$

   Comme $0<\left|q\right|<1$, $\left|q\right|^n$ et $-\left|q\right|^n$ tendent vers ~0~ d'après le cas précédent. D'après le théorème des gendarmes, **$\lim\limits_{n \to +\infty} q^n=0$**.

   **Cas ~q=0~.** Tous les termes sont nuls à partir du rang ~1~ : la limite est encore ~0~.

3. Il reste ~q=1~ et ~q<=-1~.

   **Cas ~q=1~.** Tous les termes valent ~1~ : la suite tend vers ~1~.

   Pour les autres cas, on utilise une remarque. La définition d'une limite, finie ou infinie, porte sur tous les termes à partir d'un certain rang, donc en particulier sur ceux de rang pair et sur ceux de rang impair. Si $(q^n)$ avait une limite, ces deux suites auraient donc cette même limite.

   **Cas ~q=-1~.** Les termes de rang pair valent ~1~, ceux de rang impair valent ~-1~ : ces deux suites ont des limites différentes, donc $(q^n)$ n'a pas de limite.

   **Cas ~q< -1~.** Pour tout entier naturel ~p~, $q^{2p}=\left(q^2\right)^p$ et $q^{2p+1}=q\times\left(q^2\right)^p$. Comme ~q^2>1~, $\left(q^2\right)^p$ tend vers $+\infty$. Comme ~q<0~, on obtient :

   $$\lim\limits_{p \to +\infty} q^{2p}=+\infty$$

   $$\lim\limits_{p \to +\infty} q^{2p+1}=-\infty$$

   Ces limites sont différentes, donc $(q^n)$ n'a pas de limite.

   | Valeur de $q$ | Suite $(q^n)$ |
   | --- | --- |
   | $q\leqslant-1$ | pas de limite |
   | $-1<q<1$ | tend vers $0$ |
   | $q=1$ | tend vers $1$ |
   | $q>1$ | tend vers $+\infty$ |

4. Après ~n~ étapes, la quantité vaut $1.01^n$. L'inégalité de Bernoulli, avec ~x=0.01~, donne $1.01^n\geqslant1+0.01n$. Or ~1+0.01n>1000~ équivaut à ~n>99900~ : le dépassement est garanti **à partir du rang ~99901~**.

   ```python
   n = 0
   u = 1
   while u <= 1000:
       u = u * 1.01
       n = n + 1
   print(n)
   ```

   Le programme affiche `695` : $1.01^{694}\approx997.8$ et $1.01^{695}\approx1007.8$. Le premier rang est **~695~**, plus de ~100~ fois plus petit que le rang garanti. **L'inégalité de Bernoulli démontre que la quantité finit par dépasser n'importe quel nombre, mais elle ne dit pas à quelle vitesse.**
