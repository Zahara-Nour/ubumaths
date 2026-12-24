**Partie A**

1. Pour chaque cachet, il y a deux issues : il est non conforme, avec la probabilité $0{,}02$, ou il est conforme. Les 100 cachets d'une boîte sont choisis au hasard et leurs conformités sont indépendantes : c'est un schéma de Bernoulli. La variable aléatoire $N$ compte les cachets non conformes, donc $N$ suit la loi binomiale de paramètres $n=100$ et $p=0{,}02$.
2. $E(N)=np=100\times0{,}02=2$.

   **Interprétation :** en moyenne, sur un grand nombre de boîtes, une boîte contient 2 cachets non conformes.
3.
   1. On cherche $P(N=3)$. À la calculatrice :

      $$\begin{array}{rcl}P(N=3)&=&\dbinom{100}{3}\times0{,}02^3\times0{,}98^{97}\\
      &\approx&0{,}182.\end{array}$$
   2. Une boîte contient au moins 95 cachets conformes lorsqu'elle contient au plus 5 cachets non conformes. À la calculatrice :

      $$P(N\leqslant5)\approx0{,}985.$$
4. Soit $n$ le nombre de cachets dans une boîte. Chaque cachet est conforme avec la probabilité $0{,}98$, et les conformités sont indépendantes. La probabilité que tous les cachets soient conformes est donc $0{,}98^n$.

   On résout l'inéquation, en utilisant la stricte croissance de la fonction $\ln$ :

   $$\begin{array}{rcl}0{,}98^n>0{,}5&\iff&n\ln(0{,}98)>\ln(0{,}5)\\
   &\iff&n<\dfrac{\ln(0{,}5)}{\ln(0{,}98)}\end{array}$$

   Le sens change à la dernière ligne, car on divise par $\ln(0{,}98)$, qui est négatif.

   Or $\dfrac{\ln(0{,}5)}{\ln(0{,}98)}\approx34{,}3$. Une boîte doit donc contenir **au maximum 34 cachets**.

**Partie B**

1. Par linéarité de l'espérance :

   $$\begin{array}{rcl}E(S)&=&E(M_1)+E(M_2)+\cdots+E(M_{100})\\
   &=&100\times2=200.\end{array}$$

   **Interprétation :** en moyenne, la masse totale de 100 cachets est de 200 grammes.
2. Les variables aléatoires $M_1$, $M_2$, …, $M_{100}$ sont indépendantes, donc la variance de leur somme est la somme de leurs variances :

   $$\begin{array}{rcl}V(S)&=&V(M_1)+V(M_2)+\cdots+V(M_{100})\\
   &=&100\,\sigma^2.\end{array}$$

   L'écart type est la racine carrée de la variance, et $\sigma\geqslant0$. Donc $s=\sqrt{100\,\sigma^2}=10\sigma$.
3.
   1. La masse totale est strictement comprise entre 199 et 201 lorsque $S-200$ est strictement compris entre $-1$ et $1$, c'est-à-dire lorsque $|S-200|<1$. La condition souhaitée est donc :

      $$P\left(|S-200|<1\right)\geqslant0{,}9$$

      L'évènement contraire de $|S-200|<1$ est $|S-200|\geqslant1$. La condition s'écrit donc :

      $$1-P\left(|S-200|\geqslant1\right)\geqslant0{,}9$$

      ce qui équivaut à $P\left(|S-200|\geqslant1\right)\leqslant0{,}1$.
   2. On applique l'inégalité de Bienaymé-Tchebychev à $S$, avec $E(S)=200$, $V(S)=100\,\sigma^2$ et $\delta=1$ :

      $$P\left(|S-200|\geqslant1\right)\leqslant\dfrac{V(S)}{1^2}=100\,\sigma^2$$

      Cette inégalité assure la condition dès que $100\,\sigma^2\leqslant0{,}1$. Comme $\sigma\geqslant0$ :

      $$\begin{array}{rcl}100\,\sigma^2\leqslant0{,}1&\iff&\sigma^2\leqslant0{,}001\\
      &\iff&\sigma\leqslant\sqrt{0{,}001}\end{array}$$

      La valeur maximale de $\sigma$ est donc $\sqrt{0{,}001}\approx0{,}032$ gramme.
