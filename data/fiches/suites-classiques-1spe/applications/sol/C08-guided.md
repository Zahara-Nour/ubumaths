On suit séparément le nombre de triangles colorés et leur côté : ce sont deux suites géométriques, dont on déduit l'aire et le périmètre.

1. ~t_0=1~, ~t_1=3~ et ~t_2=9~ ; ~c_0=1~, ~c_1=1/2~ et ~c_2=1/4~.

2. À chaque étape, chaque triangle coloré est partagé en quatre et on en garde trois : ~t_{n+1}=3t_n~. On joint les milieux des côtés, donc les nouveaux côtés sont deux fois plus courts : ~c_{n+1}=1/2 c_n~. La suite ~(t_n)~ est géométrique de raison ~3~ avec ~t_0=1~, et la suite ~(c_n)~ est géométrique de raison ~1/2~ avec ~c_0=1~. Donc **~t_n=3^n~** et $c_n=\left(\dfrac{1}{2}\right)^n$.

3.
   a. Chaque triangle coloré est partagé en quatre triangles de même aire et on en garde trois : il reste les $\dfrac{3}{4}$ de l'aire colorée. Donc $a_{n+1}=\dfrac{3}{4}a_n$ : la suite ~(a_n)~ est géométrique de raison ~3/4~ et de premier terme ~a_0=A~. Ainsi $a_n=A\times\left(\dfrac{3}{4}\right)^n$.
   b. ~A>0~ et ~0<3/4<1~ : la suite ~(a_n)~ est **strictement décroissante**.
   c. On cherche le premier entier ~n~ tel que $\left(\dfrac{3}{4}\right)^n<0.01$. À la calculatrice, $\left(\dfrac{3}{4}\right)^{16}\approx0.01002$ et $\left(\dfrac{3}{4}\right)^{17}\approx0.0075$. Comme la suite est décroissante, l'aire colorée est inférieure à ~1~ % de ~A~ pour la première fois à **l'étape ~17~**.

4.
   a. Chaque triangle coloré est équilatéral : son périmètre est ~3c_n~. Il y en a ~t_n~, donc :

      $$\begin{align*} p_n &= t_n\times3c_n \\ &= 3^n\times3\times\left(\dfrac{1}{2}\right)^n \\ &= 3\times\left(\dfrac{3}{2}\right)^n \end{align*}$$

   b. La suite ~(p_n)~ est géométrique, de premier terme ~3>0~ et de raison ~3/2>1~ : elle est **strictement croissante**. On obtient $p_{10}\approx173$ et $p_{20}\approx9976$.

5.
   a. On retire un triangle par triangle coloré de l'étape précédente : ~1~ à l'étape ~1~, ~3~ à l'étape ~2~ et ~t_{n-1}=3^{n-1}~ à l'étape ~n~.
   b. On additionne ; c'est la somme des ~n~ premiers termes d'une suite géométrique de raison ~3~ :

      $$\begin{align*} r_n &= 1+3+\ldots+3^{n-1} \\ &= \dfrac{1-3^n}{1-3} \\ &= \dfrac{3^n-1}{2} \end{align*}$$

6. L'aire colorée est multipliée par ~3/4~ à chaque étape : elle **semble se rapprocher de ~0~**. Le périmètre total est multiplié par ~3/2~ : il **semble devenir aussi grand qu'on veut**. À force de retirer des triangles, il ne reste presque plus de surface, mais de plus en plus de contours.
