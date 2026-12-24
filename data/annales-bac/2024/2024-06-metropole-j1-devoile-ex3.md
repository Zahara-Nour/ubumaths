**Partie A : étude d'une fonction**

On considère la fonction $f$ définie sur $\mathbb{R}$ par

$$f(x)=x-\ln\left(x^2+1\right),$$

où $\ln$ désigne la fonction logarithme népérien.

1. On admet que $f$ est dérivable sur $\mathbb{R}$ et on note $f'$ sa fonction dérivée.
   1. Montrer que pour tout nombre réel $x$, on a :

      $$f'(x)=\dfrac{(x-1)^2}{x^2+1}.$$
   2. En déduire le sens de variation de la fonction $f$ sur $\mathbb{R}$.
2. Montrer que pour tout nombre réel $x>0$, on a :

   $$f(x)=x-2\ln(x)-\ln\left(1+\dfrac{1}{x^2}\right).$$
3. Calculer la limite de la fonction $f$ en $+\infty$.

**Partie B : étude d'une suite**

On considère la suite $(u_n)$ définie par $u_0=7$ et, pour tout $n\in\mathbb{N}$ :

$$u_{n+1}=f(u_n)=u_n-\ln\left(u_n^2+1\right)$$

1. Montrer, en utilisant un raisonnement par récurrence, que pour tout entier naturel $n$ : $u_n\geqslant0$.
2. Montrer que la suite $(u_n)$ est décroissante.
3. En déduire la convergence de la suite $(u_n)$.
4. On note $\ell$ la limite de la suite $(u_n)$. Déterminer la valeur de $\ell$.
5.
   1. Recopier et compléter le script ci-dessous écrit en langage Python afin qu'il renvoie la plus petite valeur de l'entier $n$ à partir de laquelle $u_n\leqslant h$, où $h$ est un nombre réel strictement positif.

      ```python
      from math import log as ln
      # permet d'utiliser la fonction ln
      # Le logarithme népérien

      def seuil(h):
          n = 0
          u = 7
          while ... :
              n = n + 1
              u = ...
          return n
      ```
   2. Déterminer la valeur renvoyée lorsqu'on saisit `seuil(0.01)` dans la console Python. Justifier la réponse.

**Partie C : calcul intégral**

1. Étudier le signe de la fonction $f$ sur $[0\,;\,+\infty[$.
2. Interpréter graphiquement l'intégrale :

   $$I=\displaystyle\int_2^4f(x)\,\mathrm{d}x.$$
3. On admet dans cette question que, pour tout nombre réel $x\in[2\,;\,4]$, on a l'encadrement :

   $$0{,}5x-1\leqslant f(x)\leqslant0{,}25x+0{,}25.$$

   En déduire l'encadrement :

   $$1\leqslant I\leqslant2.$$
