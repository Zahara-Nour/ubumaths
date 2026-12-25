Les points fixes indiquent la bonne suite auxiliaire : avec deux points fixes, on obtient une suite géométrique ; avec un seul, une suite arithmétique.

1.
   a. $u_1=\dfrac{4\times3-2}{3+1}=\dfrac{10}{4}=\dfrac{5}{2}$.

      Pour ~u_2~, le numérateur vaut $4\times\dfrac{5}{2}-2=8$ et le dénominateur $\dfrac{5}{2}+1=\dfrac{7}{2}$. Donc :

      $$u_2=8\times\dfrac{2}{7}=\dfrac{16}{7}$$

   b. $$\begin{align*} u_{n+1}-1 &= \dfrac{4u_n-2-(u_n+1)}{u_n+1} \\ &= \dfrac{3u_n-3}{u_n+1} \\ &= \dfrac{3(u_n-1)}{u_n+1} \end{align*}$$

      Au premier rang, ~u_0=3>1~. Si ~u_n>1~ à un certain rang, alors ~u_n-1>0~ et ~u_n+1>0~, donc ~u_{n+1}-1>0~, c'est-à-dire ~u_{n+1}>1~. De proche en proche (c'est un raisonnement par récurrence), **~u_n>1~ pour tout entier naturel ~n~**.

      Le dénominateur ~u_n+1~ est donc toujours supérieur à ~2~ : il ne s'annule jamais, et chaque terme permet de calculer le suivant. La suite est bien définie.

2.
   a. Pour ~x!=-1~, on multiplie les deux membres par ~x+1~ :

      $$\begin{align*} 4x-2 &= x(x+1) \\ x^2-3x+2 &= 0 \end{align*}$$

      Le discriminant vaut $\Delta=9-8=1$. Les solutions sont $\dfrac{3-1}{2}=1$ et $\dfrac{3+1}{2}=2$, toutes deux différentes de ~-1~ : les points fixes sont **~1~ et ~2~**.

   b. Comme ~u_n>1~, le dénominateur ~u_n-1~ n'est pas nul : ~v_n~ existe. On calcule d'abord :

      $$\begin{align*} u_{n+1}-2 &= \dfrac{4u_n-2-2(u_n+1)}{u_n+1} \\ &= \dfrac{2(u_n-2)}{u_n+1} \end{align*}$$

      On divise par ~u_{n+1}-1~, obtenu à la question 1) b) ; les dénominateurs ~u_n+1~ se simplifient :

      $$v_{n+1}=\dfrac{2(u_n-2)}{3(u_n-1)}=\dfrac{2}{3}v_n$$

      La suite ~(v_n)~ est géométrique de raison $\dfrac{2}{3}$ et de premier terme $v_0=\dfrac{3-2}{3-1}=\dfrac{1}{2}$. Donc :

      $$v_n=\dfrac{1}{2}\times\left(\dfrac{2}{3}\right)^n$$

   c. On part de la définition de ~v_n~ et on isole ~u_n~ :

      $$\begin{align*} v_n(u_n-1) &= u_n-2 \\ v_n\times u_n-v_n &= u_n-2 \\ 2-v_n &= u_n(1-v_n) \end{align*}$$

      Or $0<v_n\leqslant\dfrac{1}{2}$, donc ~1-v_n~ n'est pas nul et $u_n=\dfrac{2-v_n}{1-v_n}$.

      Comme $0<\dfrac{2}{3}<1$, ~v_n~ se rapproche de ~0~ quand ~n~ devient grand. Le numérateur se rapproche de ~2~ et le dénominateur de ~1~ : **~u_n~ se rapproche de ~2~**, l'un des deux points fixes. On le voit sur le graphique : l'escalier construit entre la courbe de $f(x)=\dfrac{4x-2}{x+1}$ et la droite d'équation ~y=x~ descend vers leur point d'intersection d'abscisse ~2~.

      ```courbe
      x: 1.5 ; 3.25
      y: 1.5 ; 3.25
      grille: 0.5 ; 0.5
      taille: grande
      u(0) = 3 ; u(n+1) = (4*u(n)-2)/(u(n)+1) pour n de 0 à 3   orange   escalier   termes
      description: Escalier de la suite : à partir de u0 = 3, les termes u1 = 2.5, u2 ≈ 2.29 et u3 ≈ 2.17 descendent vers 2, abscisse d'un point d'intersection de la courbe et de la droite y = x.
      ```

3.
   a. Pour ~x!=-1~, l'équation $\dfrac{x}{1+x}=x$ équivaut à ~x=x+x^2~, c'est-à-dire ~x^2=0~. Le seul point fixe est ~0~.

      Au premier rang, ~w_0=1>0~. Si ~w_n>0~ à un certain rang, alors ~1+w_n>0~ et ~w_{n+1}~ est le quotient de deux nombres strictement positifs, donc ~w_{n+1}>0~. De proche en proche, ~w_n>0~ pour tout entier naturel ~n~.

   b. Comme ~w_n~ n'est jamais nul, on peut calculer son inverse :

      $$\dfrac{1}{w_{n+1}}=\dfrac{1+w_n}{w_n}=\dfrac{1}{w_n}+1$$

      La suite de terme général $\dfrac{1}{w_n}$ est arithmétique de raison ~1~ et de premier terme $\dfrac{1}{w_0}=1$. Donc $\dfrac{1}{w_n}=n+1$ et, pour tout entier naturel ~n~ :

      $$w_n=\dfrac{1}{n+1}$$
