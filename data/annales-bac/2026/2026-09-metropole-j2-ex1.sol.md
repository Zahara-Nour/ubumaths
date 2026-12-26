**Partie A**

1.
   1. On répète $5$ fois, de façon indépendante, la même épreuve à deux issues : le lancer est réussi, avec la probabilité $0{,}6$, ou il est raté. La variable $X$ compte les lancers réussis.

      Donc $X$ suit la loi binomiale de paramètres $n=5$ et $p=0{,}6$.
   2. À la calculatrice :

      $$P(X\geqslant4)=1-P(X\leqslant3)\approx0{,}34.$$

      **Interprétation :** la probabilité que la joueuse réussisse au moins quatre de ses cinq lancers est d'environ $34\,\%$.
2.
   1. L'évènement contraire de « au moins un lancer est réussi » est « tous les lancers sont ratés », c'est-à-dire $Y=0$.

      Un lancer est raté avec la probabilité $1-0{,}6=0{,}4$. Les $n$ lancers sont indépendants, donc $P(Y=0)=0{,}4^n$. On obtient :

      $$P(Y\geqslant1)=1-P(Y=0)=1-0{,}4^n.$$
   2. On résout l'inéquation, en utilisant la stricte croissance de la fonction $\ln$ :

      $$1-0{,}4^n>0{,}999\,9\iff0{,}4^n<0{,}000\,1$$

      ce qui équivaut à :

      $$n\ln(0{,}4)<\ln(0{,}000\,1)$$

      On divise par $\ln(0{,}4)$, qui est négatif : le sens de l'inégalité change.

      $$n>\dfrac{\ln(0{,}000\,1)}{\ln(0{,}4)}$$

      Or $\dfrac{\ln(0{,}000\,1)}{\ln(0{,}4)}\approx10{,}05$. La probabilité de réussir au moins un lancer dépasse donc $0{,}999\,9$ à partir de $n=11$ lancers.
   3. La variable `p` contient la probabilité de réussir au moins un lancer sur `n`. On ajoute un lancer tant que cette probabilité ne dépasse pas $0{,}999\,9$, puis on renvoie le nombre de lancers.

      ```python
      def basket():
          p = 0.6
          n = 1
          while p <= 0.9999:
              n = n + 1
              p = 1 - 0.4**n
          return n
      ```

      L'appel `basket()` renvoie bien $11$.

**Partie B**

1. On représente les deux premiers lancers par un arbre pondéré.

   ```probtree
   G_1:0.5
     G_2:0.7
     \overline{G_2}:0.3
   \overline{G_1}:0.5
     G_2:0.4
     \overline{G_2}:0.6
   ```

   Les évènements $G_1$ et $\overline{G_1}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(G_2)&=&P(G_1\cap G_2)+P\left(\overline{G_1}\,\cap\,G_2\right)\\
   &=&0{,}5\times0{,}7+0{,}5\times0{,}4\\
   &=&0{,}55.\end{array}$$
2.
   1. On note $\mathcal{P}(n)$ la propriété : $p_n\leqslant p_{n+1}$.
      - **Initialisation.** $p_1=0{,}5$ et $p_2=0{,}55$, donc $p_1\leqslant p_2$ : $\mathcal{P}(1)$ est vraie.
      - **Hérédité.** Soit $n\geqslant1$ un entier tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $p_n\leqslant p_{n+1}$. On multiplie par $0{,}3$, qui est positif, puis on ajoute $0{,}4$ :

        $$0{,}3\,p_n+0{,}4\leqslant0{,}3\,p_{n+1}+0{,}4$$

        c'est-à-dire $p_{n+1}\leqslant p_{n+2}$. Donc $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout entier $n\geqslant1$, $p_n\leqslant p_{n+1}$.
   2. Pour tout $n\geqslant1$, $p_n$ est la probabilité d'un évènement, donc $p_n\leqslant1$. La suite $(p_n)$ est majorée par $1$.
   3. D'après la question a), la suite $(p_n)$ est croissante. D'après la question b), elle est majorée. Or toute suite croissante et majorée converge : la suite $(p_n)$ est convergente.
3. On a $\dfrac{4}{7}\approx0{,}57$. Après un grand nombre de lancers francs, la probabilité que le joueur réussisse son lancer est donc proche de $\dfrac{4}{7}$, soit environ $57\,\%$.
