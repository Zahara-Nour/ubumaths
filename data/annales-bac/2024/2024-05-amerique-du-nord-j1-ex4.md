Pour tout entier naturel $n$, on considère les intégrales suivantes :

$$I_n=\displaystyle\int_0^{\pi}\mathrm{e}^{-nx}\sin(x)\,\mathrm{d}x$$

et

$$J_n=\displaystyle\int_0^{\pi}\mathrm{e}^{-nx}\cos(x)\,\mathrm{d}x$$

1. Calculer $I_0$.
2.
   1. Justifier que, pour tout entier naturel $n$, on a $I_n\geqslant0$.
   2. Montrer que, pour tout entier naturel $n$, on a $I_{n+1}-I_n\leqslant0$.
   3. Déduire des deux questions précédentes que la suite $(I_n)$ converge.
3.
   1. Montrer que, pour tout entier naturel $n$, on a :

      $$I_n\leqslant\displaystyle\int_0^{\pi}\mathrm{e}^{-nx}\,\mathrm{d}x.$$
   2. Montrer que, pour tout entier naturel $n\geqslant1$, on a :

      $$\displaystyle\int_0^{\pi}\mathrm{e}^{-nx}\,\mathrm{d}x=\dfrac{1-\mathrm{e}^{-n\pi}}{n}.$$
   3. Déduire des deux questions précédentes la limite de la suite $(I_n)$.
4.
   1. En intégrant par parties l'intégrale $I_n$ de deux façons différentes, établir les deux relations suivantes, pour tout entier naturel $n\geqslant1$ :

      $$I_n=1+\mathrm{e}^{-n\pi}-n\,J_n$$

      et

      $$I_n=\dfrac{1}{n}\,J_n$$
   2. En déduire que, pour tout entier naturel $n\geqslant1$, on a

      $$I_n=\dfrac{1+\mathrm{e}^{-n\pi}}{n^2+1}.$$
5. On souhaite obtenir le rang $n$ à partir duquel la suite $(I_n)$ devient inférieure à $0{,}1$. Recopier et compléter la cinquième ligne du script Python ci-dessous avec la commande appropriée.

   ```python
   from math import *
   def seuil():
       n=0
       I=2
       ...
           n=n+1
           I=(1+exp(-n*pi))/(n*n+1)
       return n
   ```
