**Partie A**

1. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   D_1:1/3
     D_2:3/4
     \overline{D_2}:1/4
   \overline{D_1}:2/3
     D_2:1/2
     \overline{D_2}:1/2
   ```
2. On cherche la probabilité de $D_1\cap D_2$ :

   $$P(D_1\cap D_2)=\dfrac{1}{3}\times\dfrac{3}{4}=\dfrac{1}{4}.$$
3. Les évènements $D_1$ et $\overline{D_1}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$p_2=P(D_1\cap D_2)+P\left(\overline{D_1}\,\cap\,D_2\right)$$

   Or $P\left(\overline{D_1}\,\cap\,D_2\right)=\dfrac{2}{3}\times\dfrac{1}{2}=\dfrac{1}{3}$. Donc :

   $$p_2=\dfrac{1}{4}+\dfrac{1}{3}=\dfrac{7}{12}.$$
4. On cherche la probabilité que $D_1$ soit réalisé sachant que $\overline{D_2}$ est réalisé. D'une part :

   $$P\left(D_1\,\cap\;\overline{D_2}\right)=\dfrac{1}{3}\times\dfrac{1}{4}=\dfrac{1}{12}$$

   D'autre part, $P\left(\overline{D_2}\right)=1-p_2=\dfrac{5}{12}$. Donc :

   $$P_{\overline{D_2}}(D_1)=\dfrac{P\left(D_1\,\cap\;\overline{D_2}\right)}{P\left(\overline{D_2}\right)}=\dfrac{1}{12}\times\dfrac{12}{5}=\dfrac{1}{5}.$$

**Partie B**

1. Soit $n\geqslant1$ un entier. D'après l'énoncé, $P_{D_n}(D_{n+1})=\dfrac{3}{4}$.

   De plus, $P_{\overline{D_n}}\left(\overline{D_{n+1}}\right)=\dfrac{1}{2}$. Donc :

   $$P_{\overline{D_n}}(D_{n+1})=1-\dfrac{1}{2}=\dfrac{1}{2}$$

   Les évènements $D_n$ et $\overline{D_n}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}p_{n+1}&=&P(D_n)\times P_{D_n}(D_{n+1})\\
   &&+\,P\left(\overline{D_n}\right)\times P_{\overline{D_n}}(D_{n+1})\end{array}$$

   Or $P(D_n)=p_n$ et $P\left(\overline{D_n}\right)=1-p_n$. Donc :

   $$p_{n+1}=\dfrac{3}{4}p_n+\dfrac{1}{2}(1-p_n)=\dfrac{1}{4}p_n+\dfrac{1}{2}.$$
2.
   1. On note $\mathcal{P}(n)$ la propriété : $p_n\leqslant p_{n+1}<\dfrac{2}{3}$.
      - **Initialisation.** On compare les trois nombres, écrits avec le même dénominateur :

        $$p_1=\dfrac{4}{12},\ p_2=\dfrac{7}{12}\ \text{et}\ \dfrac{2}{3}=\dfrac{8}{12}$$

        Donc $p_1\leqslant p_2<\dfrac{2}{3}$ : $\mathcal{P}(1)$ est vraie.
      - **Hérédité.** Soit $n\geqslant1$ un entier tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $p_n\leqslant p_{n+1}<\dfrac{2}{3}$. On multiplie par $\dfrac{1}{4}$, qui est positif, puis on ajoute $\dfrac{1}{2}$ :

        $$\dfrac{1}{4}p_n+\dfrac{1}{2}\leqslant\dfrac{1}{4}p_{n+1}+\dfrac{1}{2}<\dfrac{1}{6}+\dfrac{1}{2}$$

        Or $\dfrac{1}{6}+\dfrac{1}{2}=\dfrac{2}{3}$. D'après la question **1**, on obtient $p_{n+1}\leqslant p_{n+2}<\dfrac{2}{3}$ : $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout entier $n\geqslant1$, $p_n\leqslant p_{n+1}<\dfrac{2}{3}$.
   2. D'après la question précédente, la suite $(p_n)$ est croissante et majorée par $\dfrac{2}{3}$. Or toute suite croissante et majorée converge : la suite $(p_n)$ est convergente.
3.
   1. Pour tout entier $n\geqslant1$ :

      $$u_{n+1}=p_{n+1}-\dfrac{2}{3}=\dfrac{1}{4}p_n+\dfrac{1}{2}-\dfrac{2}{3}$$

      Comme $\dfrac{1}{2}-\dfrac{2}{3}=-\dfrac{1}{6}$, on met $\dfrac{1}{4}$ en facteur :

      $$u_{n+1}=\dfrac{1}{4}p_n-\dfrac{1}{6}=\dfrac{1}{4}\left(p_n-\dfrac{2}{3}\right)=\dfrac{1}{4}u_n$$

      La suite $(u_n)$ est donc géométrique, de raison $\dfrac{1}{4}$ et de premier terme $u_1=\dfrac{1}{3}-\dfrac{2}{3}=-\dfrac{1}{3}$.
   2. Pour tout entier $n\geqslant1$ :

      $$p_n=u_n+\dfrac{2}{3}=-\dfrac{1}{3}\times\left(\dfrac{1}{4}\right)^{n-1}+\dfrac{2}{3}$$

      Comme $-1<\dfrac{1}{4}<1$, on a $\lim\limits_{n\to+\infty}\left(\dfrac{1}{4}\right)^{n-1}=0$. Donc :

      $$\lim\limits_{n\to+\infty}p_n=\dfrac{2}{3}.$$

      **Interprétation :** au bout d'un grand nombre de déplacements, la probabilité que le robot se déplace à droite est proche de $\dfrac{2}{3}$.

**Partie C**

On note $X$ le nombre de déplacements vers la droite parmi les dix. Les déplacements sont indépendants et chacun se fait vers la droite avec la probabilité $\dfrac{3}{4}$ : $X$ suit la loi binomiale de paramètres $n=10$ et $p=\dfrac{3}{4}$.

Le robot revient à son point de départ s'il a fait autant de déplacements vers la droite que vers la gauche, c'est-à-dire si $X=5$. À la calculatrice :

$$P(X=5)=\dbinom{10}{5}\left(\dfrac{3}{4}\right)^5\left(\dfrac{1}{4}\right)^5\approx0{,}058.$$

La probabilité qu'il revienne à son point de départ est d'environ $0{,}058$.
