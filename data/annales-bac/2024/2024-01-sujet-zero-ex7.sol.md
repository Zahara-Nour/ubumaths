1.
   1. La fonction $f_{0{,}5}$ est dérivable sur $\mathbb{R}$ comme somme de fonctions dérivables. La dérivée de $x\mapsto\mathrm{e}^{-x}$ est $x\mapsto-\mathrm{e}^{-x}$. Donc, pour tout réel $x$ :

      $$f'_{0{,}5}(x)=1-0{,}5\,\mathrm{e}^{-x}.$$
   2. On étudie le signe de la dérivée, en utilisant la stricte croissance de la fonction $\ln$ :

      $$\begin{array}{rcl}f'_{0{,}5}(x)>0&\iff&0{,}5\,\mathrm{e}^{-x}<1\\
      &\iff&\mathrm{e}^{-x}<2\\
      &\iff&-x<\ln(2)\\
      &\iff&x>-\ln(2)\end{array}$$

      Or $-\ln(2)=\ln\left(\dfrac{1}{2}\right)=\ln(0{,}5)$. La dérivée est donc strictement positive pour $x>\ln(0{,}5)$. De même, elle est nulle en $\ln(0{,}5)$ et strictement négative pour $x<\ln(0{,}5)$.

      La fonction $f_{0{,}5}$ est décroissante sur $]-\infty\,;\,\ln(0{,}5)]$, puis croissante sur $[\ln(0{,}5)\,;\,+\infty[$. Elle admet donc un minimum en $\ln(0{,}5)$.
2. Soit $k$ un réel strictement positif. On remplace $x$ par $\ln k$ :

   $$f_k(\ln k)=\ln k+k\,\mathrm{e}^{-\ln k}$$

   Or $\mathrm{e}^{-\ln k}=\dfrac{1}{\mathrm{e}^{\ln k}}=\dfrac{1}{k}$, donc $k\,\mathrm{e}^{-\ln k}=1$ et :

   $$f_k(\ln k)=\ln k+1.$$

   *Remarque :* l'énoncé dit « réel positif », mais $\ln k$ n'existe que si $k$ est strictement positif.
3. **L'affirmation est vraie.**

   Soit $k$ un réel strictement positif. Le point $A_k$ est le point de $\mathcal{C}_k$ d'abscisse $\ln k$. D'après la question 2, son ordonnée est $\ln k+1$ :

   $$A_k(\ln k\,;\,\ln k+1)$$

   L'ordonnée de $A_k$ est égale à son abscisse augmentée de $1$. Le point $A_k$ appartient donc à la droite d'équation $y=x+1$, et cela pour tout réel $k$ strictement positif.

   En particulier, pour $k=0{,}5$ et pour $k=1$, les points $A_{0{,}5}$ et $A_1$ sont sur cette droite. Les points $A_{0{,}5}$, $A_1$ et $A_k$ sont tous les trois sur la droite d'équation $y=x+1$ : ils sont alignés.
