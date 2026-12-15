La fonction ~f~ est croissante et envoie $[0\,;2]$ dans lui-même : une récurrence montre que la suite est croissante et majorée par ~2~, donc qu'elle converge. Comme ~f~ est continue, sa limite $\ell$ vérifie $\ell=f(\ell)$.

1.
   a. $f=\sqrt{v}$ avec $v(x)=2+x$, qui est strictement positive sur $[0\,;2]$. Donc ~f~ est dérivable sur $[0\,;2]$ et :

      ~~f'(x)=1/(2sqrt(2+x))~~

      ~f'(x)>0~ sur $[0\,;2]$ : ~f~ est croissante sur $[0\,;2]$.

   b. ~f(0)=sqrt(2)~ et ~f(2)=sqrt(4)=2~. Si ~0<=x<=2~, comme ~f~ est croissante sur $[0\,;2]$ :

      ~~f(0)<=f(x)<=f(2)~~

      donc ~sqrt(2)<=f(x)<=2~, et a fortiori ~0<=f(x)<=2~ : ~f(x)~ appartient à $[0\,;2]$.

2. On part de ~u_0=0~ sur l'axe des abscisses. On monte verticalement jusqu'à ~C_f~ : l'ordonnée du point atteint est ~f(u_0)=u_1~. On se déplace horizontalement jusqu'à la droite ~d~ : le point atteint a pour abscisse ~u_1~, qu'on reporte sur l'axe des abscisses. On recommence à partir de ~u_1~, puis de ~u_2~.

   ```courbe
   x: -0.25 ; 2.5
   y: -0.25 ; 2.5
   grille: 0.5 ; 0.5
   taille: grande
   u(0) = 0 ; u(n+1) = sqrt(2+u(n)) pour n de 0 à 3   rouge   escalier   termes   nom=C_f
   description: Escalier de la suite : de u0 = 0, on monte à la courbe, on rejoint la droite y = x, et ainsi de suite ; les termes u1 ≈ 1.41, u2 ≈ 1.85 et u3 ≈ 1.96 se rapprochent de 2.
   ```

   On obtient $u_1\approx1.41$, $u_2\approx1.85$ et $u_3\approx1.96$. Conjecture : la suite ~(u_n)~ est croissante et converge vers ~2~, abscisse du point d'intersection de ~C_f~ et de ~d~.

3. Pour tout entier naturel ~n~, on note ~P(n)~ la propriété « ~0<=u_n<=u_{n+1}<=2~ ».

   **Initialisation** : ~u_0=0~ et ~u_1=sqrt(2)~, avec $\sqrt{2}\approx1.41$. On a bien ~0<=0<=sqrt(2)<=2~ : ~P(0)~ est vraie.

   **Hérédité** : soit ~n~ un entier naturel tel que ~P(n)~ est vraie, c'est-à-dire ~0<=u_n<=u_{n+1}<=2~. Les nombres ~0~, ~u_n~, ~u_{n+1}~ et ~2~ sont dans $[0\,;2]$, où ~f~ est croissante, donc :

   ~~f(0)<=f(u_n)<=f(u_{n+1})<=f(2)~~

   c'est-à-dire ~sqrt(2)<=u_{n+1}<=u_{n+2}<=2~. Comme ~0<=sqrt(2)~, on obtient ~0<=u_{n+1}<=u_{n+2}<=2~ : ~P(n+1)~ est vraie.

   **Conclusion** : ~P(0)~ est vraie et la propriété est héréditaire ; donc, pour tout entier naturel ~n~, ~0<=u_n<=u_{n+1}<=2~.

4.
   a. D'après la question 3), la suite ~(u_n)~ est croissante (~u_n<=u_{n+1}~) et majorée par ~2~. Une suite croissante et majorée converge : ~(u_n)~ converge vers une limite $\ell$. Comme ~0<=u_n<=2~ pour tout ~n~, par passage à la limite dans les inégalités, $0\leqslant\ell\leqslant2$.

   b. ~u_n~ tend vers $\ell$ et ~f~ est continue en $\ell$, donc ~f(u_n)~ tend vers $f(\ell)$. Or ~f(u_n)=u_{n+1}~ tend aussi vers $\ell$. Par unicité de la limite, $\ell=f(\ell)$.

   c. $\ell=\sqrt{2+\ell}$ avec $\ell\geqslant0$. En élevant au carré (les deux membres sont positifs) :

      $$\begin{align*} \ell^2 &= 2+\ell \\ \ell^2-\ell-2 &= 0 \\ (\ell-2)(\ell+1) &= 0 \end{align*}$$

      Donc $\ell=2$ ou $\ell=-1$. Comme $\ell\geqslant0$, on rejette $-1$ : **la suite ~(u_n)~ converge vers ~2~**, ce qui confirme la conjecture.
