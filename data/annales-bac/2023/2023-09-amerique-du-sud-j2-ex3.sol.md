1. On applique la relation de récurrence avec $n=0$, puis avec $n=1$ :

   $$u_1=5u_0-8\times0+6=6$$

   puis

   $$u_2=5u_1-8\times1+6=30-8+6=28.$$
2. Au départ, `u` contient $u_0=0$. Au passage numéro `i` dans la boucle, on calcule $u_i$ à partir de $u_{i-1}$. On remplace donc $n$ par $i-1$ dans la relation de récurrence :

   $$u_i=5u_{i-1}-8(i-1)+6$$

   La fonction complétée est :

   ```python
   def suite_u(n):
       u = 0
       for i in range(1, n+1):
           u = 5*u - 8*(i-1) + 6
       return u
   ```
3.
   1. On note $\mathcal{P}(n)$ la propriété : $u_n\geqslant2n.$
      - **Initialisation.** $u_0=0$ et $2\times0=0$, donc $u_0\geqslant2\times0$ : $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $u_n\geqslant2n$. Alors :

        $$\begin{array}{rcl}u_{n+1}&=&5u_n-8n+6\\
        &\geqslant&5\times2n-8n+6\\
        &=&2n+6\end{array}$$

        De plus, $2n+6\geqslant2n+2$, et $2n+2$ est égal à $2(n+1)$. Donc $u_{n+1}\geqslant2(n+1)$ : $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout $n\in\mathbb{N}$, $u_n\geqslant2n.$
   2. $\lim\limits_{n\to+\infty}2n=+\infty$ et $u_n\geqslant2n$ pour tout $n\in\mathbb{N}$. Par comparaison :

      $$\lim\limits_{n\to+\infty}u_n=+\infty.$$
   3. La suite $(u_n)$ tend vers $+\infty$. Par définition, tout intervalle de la forme $[A\,;\,+\infty[$ contient tous les termes de la suite à partir d'un certain rang.

      On choisit $A=10^p$ dans cette définition : il existe un entier $n_0$ tel que, pour tout $n\geqslant n_0$, $u_n\geqslant10^p.$
4. Soit $n$ un entier naturel. On étudie le signe de la différence :

   $$u_{n+1}-u_n=4u_n-8n+6$$

   D'après la question 3.a), $u_n\geqslant2n$, donc $4u_n\geqslant8n$. Par conséquent :

   $$u_{n+1}-u_n\geqslant8n-8n+6=6$$

   Cette différence est positive pour tout $n$ : la suite $(u_n)$ est croissante.
5.
   1. Dans la liste affichée, chaque terme est égal à $5$ fois le précédent. On conjecture que, pour tout entier naturel $n$, $v_{n+1}=5v_n.$

      **Démonstration.** Soit $n$ un entier naturel. Par définition de $v_{n+1}$ :

      $$\begin{array}{rcl}v_{n+1}&=&u_{n+1}-2(n+1)+1\\
      &=&5u_n-8n+6-2n-1\\
      &=&5u_n-10n+5\\
      &=&5(u_n-2n+1)\\
      &=&5v_n\end{array}$$

      La conjecture est démontrée.
   2. D'après la question précédente, la suite $(v_n)$ est géométrique de raison $5$. Son premier terme est $v_0=u_0-2\times0+1=1$. Donc, pour tout entier naturel $n$, $v_n=5^n.$

      Or $v_n=u_n-2n+1$, donc $u_n=v_n+2n-1$, et :

      $$u_n=5^n+2n-1.$$

      *Vérification :* $5^2+2\times2-1=28$, qui est bien la valeur de $u_2.$
