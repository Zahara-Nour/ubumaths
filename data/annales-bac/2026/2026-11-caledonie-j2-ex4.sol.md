1.
   1. On a $\lim\limits_{x\to+\infty}\mathrm{e}^{x}=+\infty$, donc $\lim\limits_{x\to+\infty}\left(1+\mathrm{e}^{x}\right)=+\infty$. De plus, $\lim\limits_{X\to+\infty}\ln(X)=+\infty.$ Par composition :

      $$\lim\limits_{x\to+\infty}f(x)=+\infty.$$
   2. On a $\lim\limits_{x\to-\infty}\mathrm{e}^{x}=0$, donc $\lim\limits_{x\to-\infty}\left(1+\mathrm{e}^{x}\right)=1$. La fonction $\ln$ est continue en $1$ et $\ln(1)=0$. Par composition :

      $$\lim\limits_{x\to-\infty}f(x)=0.$$

      **Interprétation :** la courbe $\mathcal{C}$ admet l'axe des abscisses, d'équation $y=0$, comme asymptote horizontale en $-\infty$.
2.
   1. La fonction $f$ est de la forme $\ln(u)$, avec $u(x)=1+\mathrm{e}^{x}$, qui est strictement positif. Comme $u'(x)=\mathrm{e}^{x}$ et $f'=\dfrac{u'}{u}$, pour tout réel $x$ :

      $$f'(x)=\dfrac{\mathrm{e}^{x}}{\mathrm{e}^{x}+1}.$$
   2. Pour tout réel $x$, $\mathrm{e}^{x}>0$ et $\mathrm{e}^{x}+1>0$, donc $f'(x)>0$. La fonction $f$ est strictement croissante sur $\mathbb{R}$.
3. **Avec l'axe des ordonnées.** On calcule $f(0)=\ln\left(1+\mathrm{e}^0\right)=\ln(2)$. La courbe $\mathcal{C}$ coupe l'axe des ordonnées en un seul point, de coordonnées $(0\,;\,\ln(2))$.

   **Avec l'axe des abscisses.** Pour tout réel $x$, $\mathrm{e}^{x}>0$, donc $1+\mathrm{e}^{x}>1$. La fonction $\ln$ est strictement croissante, donc $f(x)>\ln(1)$, c'est-à-dire $f(x)>0$. L'équation $f(x)=0$ n'a pas de solution : la courbe $\mathcal{C}$ ne coupe pas l'axe des abscisses.
4. Pour tout réel $x$, $\mathrm{e}^{x}>0$ et $\left(\mathrm{e}^{x}+1\right)^2>0$, donc $f''(x)>0$. La fonction $f$ est convexe sur $\mathbb{R}$.
5. Deux tangentes à $\mathcal{C}$, aux points d'abscisses $a$ et $b$, sont parallèles si et seulement si elles ont le même coefficient directeur, c'est-à-dire $f'(a)=f'(b)$.

   D'après la question 4, $f''(x)>0$ pour tout réel $x$, donc la fonction $f'$ est strictement croissante sur $\mathbb{R}$. Si $a<b$, alors $f'(a)<f'(b).$ Les coefficients directeurs sont différents.

   **Il n'existe donc pas** deux points distincts de $\mathcal{C}$ ayant des tangentes parallèles.
6. Le programme part de $x=0$ et de $y=f(0)=\ln(2)$. Ensuite, il diminue $x$ de $0{,}1$ en $0{,}1$ et calcule $y=f(x)$, tant que $f(x)\geqslant0{,}01$. Il renvoie la première valeur de $x$ pour laquelle $f(x)<0{,}01$.

   À la calculatrice, $f(-4{,}6)\approx0{,}010\,002$, qui est encore supérieur à $0{,}01$, et $f(-4{,}7)\approx0{,}009\,05$, qui est inférieur à $0{,}01$. L'instruction `seuil()` renvoie donc $-4{,}7$.

   **Interprétation :** parmi les nombres $0$, $-0{,}1$, $-0{,}2$, etc., $-4{,}7$ est le premier dont l'image par $f$ est strictement inférieure à $0{,}01$.

   Comme $f$ est croissante et positive, on a $0<f(x)<0{,}01$ pour tout réel $x\leqslant-4{,}7$ : à partir de là, vers la gauche, la courbe $\mathcal{C}$ est à moins de $0{,}01$ de son asymptote.

   *Remarque :* un ordinateur affiche `-4.699999999999999`, car il calcule avec des valeurs approchées des nombres décimaux.
