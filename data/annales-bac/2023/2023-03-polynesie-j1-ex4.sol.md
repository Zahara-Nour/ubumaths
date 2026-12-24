1.
   1. On note $\mathcal{P}(n)$ la propriété : $u_n=2\times0{,}9^n-3$.
      - **Initialisation.** $2\times0{,}9^0-3=2-3=-1$ et $u_0=-1$. Donc $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $u_n=2\times0{,}9^n-3$. Alors :

        $$\begin{array}{rcl}u_{n+1}&=&0{,}9u_n-0{,}3\\
        &=&0{,}9\left(2\times0{,}9^n-3\right)-0{,}3\\
        &=&2\times0{,}9^{n+1}-2{,}7-0{,}3\\
        &=&2\times0{,}9^{n+1}-3\end{array}$$

        Donc $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout $n\in\mathbb{N}$, $u_n=2\times0{,}9^n-3$.
   2. Soit $n\in\mathbb{N}$. Comme $0<0{,}9\leqslant1$, on a $0<0{,}9^n\leqslant1$. On multiplie par $2$, puis on soustrait $3$ :

      $$-3<2\times0{,}9^n-3\leqslant-1$$

      c'est-à-dire $-3<u_n\leqslant-1$.
   3. Soit $n\in\mathbb{N}$. On étudie le signe de $u_{n+1}-u_n$ :

      $$\begin{array}{rcl}u_{n+1}-u_n&=&2\times0{,}9^{n+1}-2\times0{,}9^n\\
      &=&2\times0{,}9^n\times(0{,}9-1)\\
      &=&-0{,}2\times0{,}9^n\end{array}$$

      Comme $0{,}9^n>0$, on a $u_{n+1}-u_n<0$. La suite $(u_n)$ est strictement décroissante.
   4. Comme $-1<0{,}9<1$, $\lim\limits_{n\to+\infty}0{,}9^n=0$. Par produit et somme, la suite $(u_n)$ converge et :

      $$\lim\limits_{n\to+\infty}u_n=-3.$$
2.
   1. **Limite en $-3$.** Quand $x$ tend vers $-3$ par valeurs supérieures, $0{,}5x+1{,}5$ tend vers $0$ par valeurs positives. Or $\lim\limits_{X\to0}\ln(X)=-\infty$, donc $\ln(0{,}5x+1{,}5)$ tend vers $-\infty$. De plus, $-x$ tend vers $3$. Par somme, $g(x)$ tend vers $-\infty$.

      **Variations.** La fonction $g$ est dérivable sur $]{-}3\,;\,-1]$. La dérivée de $\ln(u)$ est $\dfrac{u'}{u}$, donc pour tout $x$ de cet intervalle :

      $$g'(x)=\dfrac{0{,}5}{0{,}5x+1{,}5}-1$$

      En multipliant par $2$ le numérateur et le dénominateur de la fraction, on obtient :

      $$g'(x)=\dfrac{1}{x+3}-1=\dfrac{-x-2}{x+3}$$

      Sur $]{-}3\,;\,-1]$, $x+3>0$, donc $g'(x)$ a le signe de $-x-2$ : positif si $x<-2$, nul si $x=-2$, négatif si $x>-2$.

      La fonction $g$ est donc strictement croissante sur $]{-}3\,;\,-2]$ et strictement décroissante sur $[{-}2\,;\,-1]$.

      **Image de $-1$.** On calcule $g(-1)=\ln(-0{,}5+1{,}5)+1=\ln(1)+1=1$.

      Toutes les informations du tableau sont justifiées.
   2. **Sur $[{-}2\,;\,-1]$.** La fonction $g$ est décroissante et $g(-1)=1$, donc $g(x)\geqslant1$. L'équation $g(x)=0$ n'a pas de solution dans cet intervalle.

      **Sur $]{-}3\,;\,-2]$.** La fonction $g$ est continue, car dérivable, et strictement croissante. Sa limite en $-3$ est $-\infty$ et $g(-2)=\ln(0{,}5)+2\approx1{,}31$. Le nombre $0$ est compris entre les deux. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $g(x)=0$ a une unique solution dans cet intervalle.

      L'équation $g(x)=0$ a donc exactement une solution $\alpha$ dans $]{-}3\,;\,-1]$.

      À la calculatrice, $g(-2{,}889)\approx-0{,}002$ et $g(-2{,}888)\approx0{,}006$. Ces deux nombres sont de signes contraires, donc :

      $$-2{,}889<\alpha<-2{,}888.$$
3.
   1. Soit $n\in\mathbb{N}$. D'après la question **1.a)** :

      $$\begin{array}{rcl}0{,}5u_n+1{,}5&=&0{,}5\left(2\times0{,}9^n-3\right)+1{,}5\\
      &=&0{,}9^n-1{,}5+1{,}5\\
      &=&0{,}9^n\end{array}$$

      Donc $v_n=\ln\left(0{,}9^n\right)=n\ln(0{,}9)$.

      On en déduit :

      $$v_{n+1}=(n+1)\ln(0{,}9)=v_n+\ln(0{,}9)$$

      On passe d'un terme au suivant en ajoutant toujours $\ln(0{,}9)$ : la suite $(v_n)$ est arithmétique de raison $\ln(0{,}9)$.
   2. D'après la question **1.b)**, $u_n$ appartient à $]{-}3\,;\,-1]$, donc $g(u_n)$ existe et :

      $$g(u_n)=\ln(0{,}5u_n+1{,}5)-u_n=v_n-u_n$$

      Ainsi, $g(u_n)=0$ équivaut à $v_n-u_n=0$, c'est-à-dire à $u_n=v_n$.
   3. On compare $\alpha$ aux termes de la suite. À la calculatrice, avec $u_n=2\times0{,}9^n-3$ :

      $$u_{27}\approx-2{,}884\quad\text{et}\quad u_{28}\approx-2{,}895$$

      Comme $-2{,}889<\alpha<-2{,}888$, on a $u_{28}<\alpha<u_{27}$.

      Or la suite $(u_n)$ est strictement décroissante :

      – si $k\leqslant27$, alors $u_k\geqslant u_{27}>\alpha$ ;

      – si $k\geqslant28$, alors $u_k\leqslant u_{28}<\alpha$.

      Dans les deux cas, $u_k\ne\alpha$ : il n'existe aucun rang $k$ pour lequel $u_k=\alpha$.
   4. On raisonne par l'absurde. Supposons qu'il existe un rang $k$ tel que $v_k=u_k$. D'après la question **3.b)**, on aurait $g(u_k)=0$. Or $\alpha$ est la seule solution de l'équation $g(x)=0$, donc on aurait $u_k=\alpha$. C'est impossible d'après la question **3.c)**.

      Il n'existe donc aucun rang $k$ pour lequel $v_k=u_k$.
