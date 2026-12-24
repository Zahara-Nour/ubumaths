On considère la fonction $f$ définie sur l'intervalle $]0\,;\,+\infty[$ par

$$f(x)=x\left(2-\ln(x)\right).$$

On admet que cette fonction est dérivable sur l'intervalle $]0\,;\,+\infty[$ et on note $f'$ sa fonction dérivée.

On note $\mathcal{C}_f$ la courbe représentative de la fonction $f$ sur l'intervalle $]0\,;\,+\infty[$.

**Partie A : étude de fonction**

1.
   1. Déterminer les limites de la fonction $f$ en $0$ et en $+\infty$.
   2. Montrer que, pour tout $x$ appartenant à l'intervalle $]0\,;\,+\infty[$, on a : $f'(x)=1-\ln(x)$.
   3. Étudier le sens de variation de la fonction $f$ sur l'intervalle $]0\,;\,+\infty[$.
2. Justifier que $f(x)\leqslant0$ pour $x\in\left[\mathrm{e}^2\,;\,+\infty\right[$.
3.
   1. Justifier que l'équation $f(x)=-1$ admet une unique solution $\alpha$ sur l'intervalle $\left[\mathrm{e}^2\,;\,\mathrm{e}^3\right]$.
   2. Donner, à l'aide de la calculatrice, un encadrement de $\alpha$ au dixième.
   3. Montrer que : $\ln(\alpha)=2+\dfrac{1}{\alpha}$.

**Partie B : étude d'une suite**

Le but de cette partie est d'étudier la convergence de la suite $(u_n)$ définie par : $u_0=0{,}1$ et pour tout entier naturel $n$, $u_{n+1}=f(u_n)$.

On admet que la fonction $f$ est strictement croissante sur l'intervalle $]0\,;\,\mathrm{e}]$.

1. Démontrer par récurrence que pour tout entier naturel $n$ :

   $$0{,}1\leqslant u_n\leqslant\mathrm{e}$$
2. On admet que la suite $(u_n)$ est croissante. En déduire qu'elle converge.
3. On admet que la limite $L$ de cette suite vérifie l'équation $f(x)=x$.

   Déterminer la valeur $L$.

**Partie C : calcul d'aire**

On admet que la fonction $f$ est négative ou nulle sur l'intervalle $\left[\mathrm{e}^2\,;\,\alpha\right]$ où $\alpha$ est la valeur définie en **Partie A. 3.**

On note $\mathcal{A}$ l'aire délimitée par la courbe $\mathcal{C}_f$, l'axe des abscisses et les droites d'équation $x=\mathrm{e}^2$ et $x=\alpha$.

1. À l'aide d'une intégration par parties, montrer que

   $$\displaystyle\int_{\mathrm{e}^2}^{\alpha}x\ln(x)\,\mathrm{d}x=\dfrac{\alpha^2\left(2\ln\alpha-1\right)-3\mathrm{e}^4}{4}$$
2.
   1. Justifier que :

      $$\mathcal{A}=\displaystyle\int_{\mathrm{e}^2}^{\alpha}x\ln(x)\,\mathrm{d}x\;-\;\displaystyle\int_{\mathrm{e}^2}^{\alpha}2x\,\mathrm{d}x.$$
   2. En utilisant le résultat de la question **3. c.** dans la partie **A**, montrer que

      $$\mathcal{A}=\dfrac{\alpha\left(2-\alpha\right)+\mathrm{e}^4}{4}$$
