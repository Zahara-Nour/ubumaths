**Partie A : étude d'un modèle discret**

1. L'année 2026 correspond à $n=1$ :

   $$u_1=4-\dfrac{4}{u_0}=4-\dfrac{4}{4}=3$$

   Le modèle donne $3\,000$ perches-soleil au 1er janvier 2026.
2.
   1. La fonction $h$ est dérivable sur $]0\,;\,+\infty[$ et, pour tout $x>0$ :

      $$h'(x)=\dfrac{4}{x^2}$$

      Comme $h'(x)>0$, la fonction $h$ est strictement croissante sur $]0\,;\,+\infty[$.
   2. On note $\mathcal{P}(n)$ la propriété : $2\leqslant u_{n+1}\leqslant u_n\leqslant4$. On remarque que, pour tout entier naturel $n$, $u_{n+1}=h(u_n)$.
      - **Initialisation.** $u_0=4$ et $u_1=3$. Comme $2\leqslant3\leqslant4\leqslant4$, $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $2\leqslant u_{n+1}\leqslant u_n\leqslant4$. La fonction $h$ est croissante sur $]0\,;\,+\infty[$, donc :

        $$h(2)\leqslant h(u_{n+1})\leqslant h(u_n)\leqslant h(4)$$

        Or $h(2)=2$ et $h(4)=3$. On obtient $2\leqslant u_{n+2}\leqslant u_{n+1}\leqslant3\leqslant4$ : $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout entier naturel $n,$ $2\leqslant u_{n+1}\leqslant u_n\leqslant4$.
   3. D'après la question précédente, pour tout entier naturel $n$, $u_{n+1}\leqslant u_n$ et $u_n\geqslant2.$ La suite $(u_n)$ est décroissante et minorée par $2$, donc elle converge.
   4. Pour tout entier naturel $n$, $2\leqslant u_n\leqslant4$, donc $2\leqslant\ell\leqslant4$. La fonction $h$ est continue sur $]0\,;\,+\infty[$, donc en $\ell$. Comme $u_{n+1}=h(u_n)$, la limite vérifie $h(\ell)=\ell$. On résout cette équation, avec $\ell>0$ :

      $$\begin{array}{rcl}4-\dfrac{4}{\ell}=\ell&\iff&4\ell-4=\ell^2\\
      &\iff&\ell^2-4\ell+4=0\\
      &\iff&(\ell-2)^2=0\\
      &\iff&\ell=2\end{array}$$

      Donc $\ell=2$.
   5. Non. À long terme, le nombre de perches-soleil se rapproche de $2\,000$, et il ne descend jamais en dessous, car $u_n\geqslant2$ pour tout $n$. **L'espèce n'est pas éliminée** selon ce modèle.
3.
   1. La boucle doit continuer tant que $u_n$ n'est pas strictement inférieur à $s$, c'est-à-dire tant que $u_n\geqslant s$. À chaque tour, on calcule le terme suivant et on augmente le rang de 1.

      ```python
      def population(s):
          u = 4
          n = 0
          while u >= s:
              u = 4 - 4/u
              n = n + 1
          return n
      ```
   2. On calcule les termes successifs à la calculatrice : $u_9=2{,}2$ et $u_{10}\approx2{,}18$. La suite est décroissante, donc $u_{10}$ est le premier terme strictement inférieur à $2{,}2$. La commande `population(2.2)` renvoie $10$.

      **Interprétation :** selon ce modèle, c'est au 1er janvier 2035 que le nombre de perches-soleil est pour la première fois inférieur à $2\,200$.

**Partie B : étude d'un modèle continu**

1. L'équation $(E)$ s'écrit $y'=-y+2$. Elle est de la forme $y'=ay+b$, avec $a=-1$ et $b=2$.

   La fonction constante égale à $2$ est une solution, car $0+2=2$. Les solutions de $y'=-y$ sont les fonctions $t\mapsto C\,\mathrm{e}^{-t}$, où $C$ est un réel. Les solutions de $(E)$ sont donc les fonctions :

   $$t\mapsto C\,\mathrm{e}^{-t}+2,\quad\text{où }C\in\mathbb{R}.$$
2. La fonction $p$ est une solution de $(E)$, donc $p(t)=C\,\mathrm{e}^{-t}+2$ avec $C$ réel. Or $p(0)=C\,\mathrm{e}^{0}+2=C+2$ et $p(0)=4$, donc $C=2$. Pour tout $t\geqslant0$ :

   $$p(t)=2\,\mathrm{e}^{-t}+2.$$
3. On a $\lim\limits_{t\to+\infty}\mathrm{e}^{-t}=0$, donc par produit et somme :

   $$\lim\limits_{t\to+\infty}p(t)=2.$$

   À long terme, le nombre de perches-soleil se rapproche de $2\,000$. De plus, $\mathrm{e}^{-t}>0$, donc $p(t)>2$ pour tout $t\geqslant0$ : il en reste toujours plus de $2\,000$. **Ce modèle ne prévoit pas non plus l'élimination de l'espèce.**
