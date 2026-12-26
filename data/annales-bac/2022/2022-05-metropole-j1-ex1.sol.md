**Partie A**

1.
   1. On dérive un produit. La dérivée de $t\mapsto\mathrm{e}^{-0{,}5t+1}$ est $t\mapsto-0{,}5\,\mathrm{e}^{-0{,}5t+1}$. Pour tout $t$ de $[0\,;\,10]$ :

      $$\begin{array}{rcl}f'(t)&=&3\,\mathrm{e}^{-0{,}5t+1}\\
      &&+\;3t\times(-0{,}5)\,\mathrm{e}^{-0{,}5t+1}\\
      &=&3(1-0{,}5t)\,\mathrm{e}^{-0{,}5t+1}\end{array}$$

      On a bien $f'(t)=3(-0{,}5t+1)\,\mathrm{e}^{-0{,}5t+1}$.
   2. Comme $3\,\mathrm{e}^{-0{,}5t+1}>0$, $f'(t)$ a le signe de $-0{,}5t+1$. Or $-0{,}5t+1>0$ équivaut à $t<2$.

      ```variation
      variable: t
      domain: 0, 2, 10

      sign: f'(t)
        0,2: +
        2: z
        2,10: -

      variation: f(t)
        0: 0, bottom
        2: 6, top
        10: f(10), bottom
      ```

      On a calculé $f(0)=0$, $f(2)=6\,\mathrm{e}^0=6$ et $f(10)=30\,\mathrm{e}^{-4}\approx0{,}55$.
   3. D'après le tableau de variations, $f$ atteint son maximum en $t=2$. La quantité de médicament est maximale au bout de $2$ heures. Elle est alors de $6~\text{mg}$.
2.
   1. Sur l'intervalle $[0\,;\,2]$, la fonction $f$ est continue, car dérivable, et strictement croissante. De plus $f(0)=0$ et $f(2)=6$, et $5$ est compris entre $0$ et $6$.

      D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f(t)=5$ admet une unique solution $\alpha$ sur $[0\,;\,2]$.

      À la calculatrice, $f(1{,}02)\approx4{,}995$ et $f(1{,}03)\approx5{,}019$, donc $1{,}02<\alpha<1{,}03$. Une valeur approchée de $\alpha$ à $10^{-2}$ près est $1{,}02$.
   2. La fonction $f$ est croissante sur $[0\,;\,2]$, puis décroissante sur $[2\,;\,10]$. On a donc $f(t)\geqslant5$ exactement lorsque $\alpha\leqslant t\leqslant\beta$.

      La durée d'efficacité, en heures, est $\beta-\alpha$, avec :

      $$\beta-\alpha\approx3{,}46-1{,}02=2{,}44$$

      Or $0{,}44\times60=26{,}4$. La durée d'efficacité du médicament est d'environ **2 heures et 26 minutes**.

**Partie B**

1. En une heure, la quantité de médicament diminue de $30\,\%$ : elle est multipliée par $0{,}7$. On injecte ensuite $1{,}8~\text{mg}$. Donc :

   $$u_1=0{,}7\times2+1{,}8=3{,}2.$$

   Après l'injection de la première heure, il y a $3{,}2~\text{mg}$ de médicament dans le sang.
2. Juste après l'injection de la $n\text{-ième}$ heure, la quantité est $u_n$. Une heure plus tard, elle a diminué de $30\,\%$ : il reste $0{,}7u_n$. On injecte alors $1{,}8~\text{mg}$, donc $u_{n+1}=0{,}7u_n+1{,}8$.
3.
   1. On note $\mathcal{P}(n)$ la propriété $u_n\leqslant u_{n+1}<6.$
      - **Initialisation.** $u_0=2$ et $u_1=3{,}2$. On a $2\leqslant3{,}2<6$, donc $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $u_n\leqslant u_{n+1}<6$. On multiplie par $0{,}7$, qui est positif :

        $$0{,}7u_n\leqslant0{,}7u_{n+1}<4{,}2$$

        On ajoute $1{,}8$ :

        $$0{,}7u_n+1{,}8\leqslant0{,}7u_{n+1}+1{,}8<6$$

        C'est-à-dire $u_{n+1}\leqslant u_{n+2}<6$ : $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout entier naturel $n,$ $u_n\leqslant u_{n+1}<6.$
   2. D'après la question précédente, la suite $(u_n)$ est croissante et majorée par $6$. D'après le théorème de convergence monotone, elle est convergente.
   3. On sait que $u_{n+1}=0{,}7u_n+1{,}8$ pour tout entier naturel $n$. Les suites $(u_n)$ et $(u_{n+1})$ ont la même limite $\ell$. En passant à la limite dans l'égalité :

      $$\begin{array}{rcl}\ell=0{,}7\ell+1{,}8&\iff&0{,}3\ell=1{,}8\\
      &\iff&\ell=6\end{array}$$

      **Interprétation :** si on poursuit les injections pendant longtemps, la quantité de médicament présente dans le sang juste après une injection se rapproche de $6~\text{mg}$, sans jamais atteindre cette valeur.
4.
   1. Pour tout entier naturel $n$ :

      $$\begin{array}{rcl}v_{n+1}&=&6-u_{n+1}\\
      &=&6-(0{,}7u_n+1{,}8)\\
      &=&4{,}2-0{,}7u_n\\
      &=&0{,}7(6-u_n)\\
      &=&0{,}7v_n\end{array}$$

      La suite $(v_n)$ est donc géométrique de raison $0{,}7$. Son premier terme est $v_0=6-u_0=4$.
   2. Pour tout entier naturel $n$, $v_n=v_0\times0{,}7^n=4\times0{,}7^n$. Comme $u_n=6-v_n$ :

      $$u_n=6-4\times0{,}7^n.$$
   3. On cherche le plus petit entier $n$ tel que $u_n\geqslant5{,}5$ :

      $$\begin{array}{rcl}u_n\geqslant5{,}5&\iff&4\times0{,}7^n\leqslant0{,}5\\
      &\iff&0{,}7^n\leqslant0{,}125\end{array}$$

      La fonction $\ln$ est strictement croissante sur $]0\,;\,+\infty[$, donc :

      $$\begin{array}{rcl}0{,}7^n\leqslant0{,}125&\iff&n\ln(0{,}7)\leqslant\ln(0{,}125)\\
      &\iff&n\geqslant\dfrac{\ln(0{,}125)}{\ln(0{,}7)}\end{array}$$

      Le sens change à la dernière ligne, car on divise par $\ln(0{,}7)$, qui est négatif.

      Or $\dfrac{\ln(0{,}125)}{\ln(0{,}7)}\approx5{,}8$. Le plus petit entier qui convient est donc $n=6$ : on s'arrête après l'injection de la sixième heure.

      Il faut aussi compter l'injection initiale, qui correspond à $n=0$. On réalise donc **7 injections** au total.
