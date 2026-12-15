La fonction ~f~ est croissante et envoie $[0\,;2]$ dans lui-même : une récurrence montre que la suite est croissante et majorée par ~2~, donc qu'elle converge. Comme ~f~ est continue, sa limite $\ell$ vérifie $\ell=f(\ell)$.

1. On part de ~u_0=0~, on monte jusqu'à ~C_f~ (ordonnée ~u_1=f(u_0)~), on rejoint horizontalement la droite ~d~ et on redescend sur l'axe des abscisses pour lire ~u_1~ ; puis on recommence.

   ```courbe
   x: -0.25 ; 2.5
   y: -0.25 ; 2.5
   grille: 0.5 ; 0.5
   taille: grande
   u(0) = 0 ; u(n+1) = sqrt(2+u(n)) pour n de 0 à 3   rouge   escalier   termes   nom=C_f
   description: Escalier de la suite : de u0 = 0, on monte à la courbe, on rejoint la droite y = x, et ainsi de suite ; les termes u1 ≈ 1.41, u2 ≈ 1.85 et u3 ≈ 1.96 se rapprochent de 2.
   ```

   Conjecture : ~(u_n)~ est croissante et converge vers ~2~, abscisse du point d'intersection de ~C_f~ et de ~d~.

2. ~f~ est croissante sur $[0\,;2]$ : $f=\sqrt{v}$ avec $v(x)=2+x>0$, et ~f'(x)=1/(2sqrt(2+x))>0~.

   Par récurrence, on note ~P(n)~ : « ~0<=u_n<=u_{n+1}<=2~ ».

   **Initialisation** : ~u_0=0~ et ~u_1=sqrt(2)~, donc ~0<=0<=sqrt(2)<=2~ : ~P(0)~ est vraie.

   **Hérédité** : si ~0<=u_n<=u_{n+1}<=2~, comme ~f~ est croissante sur $[0\,;2]$, ~f(0)<=f(u_n)<=f(u_{n+1})<=f(2)~, soit ~sqrt(2)<=u_{n+1}<=u_{n+2}<=2~, donc ~0<=u_{n+1}<=u_{n+2}<=2~ : ~P(n+1)~ est vraie.

   **Conclusion** : pour tout entier naturel ~n~, ~0<=u_n<=u_{n+1}<=2~.

3. La suite ~(u_n)~ est croissante et majorée par ~2~ : elle converge vers une limite $\ell$, avec $0\leqslant\ell\leqslant2$ par passage à la limite.

   ~f~ est continue en $\ell$ : ~f(u_n)~ tend vers $f(\ell)$ ; or ~f(u_n)=u_{n+1}~ tend vers $\ell$. Donc $\ell=f(\ell)$, soit $\ell=\sqrt{2+\ell}$. Les deux membres étant positifs : $\ell^2=2+\ell$, soit $(\ell-2)(\ell+1)=0$. Comme $\ell\geqslant0$, **la suite ~(u_n)~ converge vers ~2~**.
