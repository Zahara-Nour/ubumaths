**Partie A**

1. La fonction $p$ est un polynôme, donc elle est dérivable sur $[-3\,;\,4]$. Pour tout réel $x$ de cet intervalle :

   $$p'(x)=3x^2-6x+5$$

   Le discriminant de ce trinôme est $\Delta=(-6)^2-4\times3\times5=-24$. Il est strictement négatif : le trinôme a toujours le signe de son coefficient dominant $3$, donc $p'(x)>0$.

   La fonction $p$ est donc strictement croissante sur $[-3\,;\,4]$.
2. La fonction $p$ est continue et strictement croissante sur $[-3\,;\,4]$. De plus :

   $$p(-3)=-27-27-15+1=-68$$

   et

   $$p(4)=64-48+20+1=37$$

   Le nombre $0$ est compris entre $p(-3)$ et $p(4)$. D'après le théorème des valeurs intermédiaires, dans le cas d'une fonction strictement monotone, l'équation $p(x)=0$ admet une unique solution $\alpha$ sur $[-3\,;\,4]$.
3. À la calculatrice, $p(-0{,}2)\approx-0{,}13$ et $p(-0{,}15)\approx0{,}18$. Comme $p$ est strictement croissante :

   $$-0{,}2<\alpha<-0{,}15$$

   La valeur approchée de $\alpha$ au dixième près est donc $-0{,}2$.
4. La fonction $p$ est strictement croissante sur $[-3\,;\,4]$ et s'annule en $\alpha$. Elle est donc négative avant $\alpha$ et positive après.

   ```variation
   variable: x
   domain: -3, \alpha, 4

   sign: p(x)
     -3,\alpha: -
     \alpha: z
     \alpha,4: +
   ```

**Partie B**

1.
   1. La fonction $f$ est le quotient de deux fonctions dérivables, et son dénominateur $1+x^2$ ne s'annule pas. Elle est donc dérivable sur $[-3\,;\,4]$. Pour tout réel $x$ de cet intervalle :

      $$\begin{array}{rcl}f'(x)&=&\dfrac{\mathrm{e}^{x}\left(1+x^2\right)-\mathrm{e}^{x}\times2x}{\left(1+x^2\right)^2}\\
      \;\\
      &=&\dfrac{\left(x^2-2x+1\right)\mathrm{e}^{x}}{\left(1+x^2\right)^2}\\
      \;\\
      &=&\dfrac{(x-1)^2\,\mathrm{e}^{x}}{\left(1+x^2\right)^2}.\end{array}$$
   2. On remplace $x$ par $1$ : le facteur $(x-1)^2$ s'annule, donc $f'(1)=0$. Le coefficient directeur de la tangente à $\mathcal{C}_f$ au point d'abscisse $1$ est nul : cette tangente est horizontale.
2.
   1. En un point d'inflexion, la courbe traverse sa tangente : elle passe de convexe à concave, ou de concave à convexe.

      Sur le graphique, la courbe $\mathcal{C}_f$ semble d'abord convexe, puis concave à partir d'une abscisse proche de $0$, puis à nouveau convexe à partir d'une abscisse proche de $1$. Elle semble donc avoir deux points d'inflexion : **le toboggan semble assurer de bonnes sensations.**
   2. Pour tout réel $x$ de $[-3\,;\,4]$, $\mathrm{e}^{x}>0$ et $\left(1+x^2\right)^3>0$. Donc $f''(x)$ a le signe du produit $p(x)\,(x-1)$.

      Le signe de $p(x)$ a été obtenu dans la partie A, et $x-1$ est négatif avant $1$, positif après. Comme $\alpha<1$ :

      | $x$ | $x<\alpha$ | $\alpha<x<1$ | $x>1$ |
      | :---: | :---: | :---: | :---: |
      | $p(x)$ | $-$ | $+$ | $+$ |
      | $x-1$ | $-$ | $-$ | $+$ |
      | $f''(x)$ | $+$ | $-$ | $+$ |

      La dérivée seconde $f''$ s'annule en changeant de signe en $\alpha$ et en $1$, et seulement en ces deux valeurs. La courbe $\mathcal{C}_f$ admet donc exactement deux points d'inflexion, d'abscisses $\alpha$ et $1$.

      Le profil possède au moins deux points d'inflexion : **le toboggan assure de bonnes sensations.**
