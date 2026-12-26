La fonction auxiliaire ~q~ transforme les règles de la poursuite en une égalité entre deux dérivées de logarithmes. On en tire ~q~, puis la pente ~p~, puis la route.

1.
   a. Les points $D\left(x(t)\,;y(t)\right)$ et $M(0\,;vt)$ ont des abscisses différentes, car $x(t)>0$. Le coefficient directeur de ~(DM)~ est :

      $$p(t)=\dfrac{y(t)-vt}{x(t)-0}=\dfrac{y(t)-vt}{x(t)}$$

      À l'instant ~0~, le chien est en $A(1\,;0)$ : **$p(0)=\dfrac{0-0}{1}=0$**.

   b. On remplace $y'(t)$ par $p(t)\,x'(t)$ dans la seconde règle :

      $$\left(x'(t)\right)^2\left(1+\left(p(t)\right)^2\right)=w^2$$

      Comme $x'(t)<0$ et ~w>0~, on prend la racine carrée négative :

      $$\mathbf{x'(t)=-\dfrac{w}{\sqrt{1+\left(p(t)\right)^2}}}$$

   c. Comme quotient de fonctions dérivables, ~p~ est dérivable. On dérive les deux membres de l'égalité, le premier comme un produit :

      $$p'(t)\,x(t)+p(t)\,x'(t)=y'(t)-v$$

      Or $y'(t)=p(t)\,x'(t)$ : ce terme se simplifie des deux côtés. Il reste **$p'(t)\,x(t)=-v$**.

2.
   a. On a $1+\left(p(t)\right)^2>\left(p(t)\right)^2$. La fonction racine carrée est strictement croissante, donc :

      $$\sqrt{1+\left(p(t)\right)^2}>|p(t)|\geqslant-p(t)$$

      Donc **$q(t)>0$**. De plus, $p(0)=0$, donc **$q(0)=0+\sqrt{1}=1$**.

   b. La dérivée de $\sqrt{u}$ est $\dfrac{u'}{2\sqrt{u}}$. Avec $u=1+p^2$, on a $u'=2pp'$, donc :

      $$\begin{align*} q' &= p'+\dfrac{2pp'}{2\sqrt{1+p^2}} \\ &= p'\times\dfrac{\sqrt{1+p^2}+p}{\sqrt{1+p^2}} \\ &= \dfrac{p'\,q}{\sqrt{1+p^2}} \end{align*}$$

      On divise par ~q~, qui n'est pas nul : **$\dfrac{q'}{q}=\dfrac{p'}{\sqrt{1+p^2}}$**.

   c. D'après la question 1) c), $p'=-\dfrac{v}{x}$. D'après la question 1) b), $\dfrac{1}{\sqrt{1+p^2}}=-\dfrac{x'}{w}$. Donc :

      $$\begin{align*} \dfrac{q'}{q} &= \left(-\dfrac{v}{x}\right)\times\left(-\dfrac{x'}{w}\right) \\ &= \dfrac{v}{w}\times\dfrac{x'}{x} \\ &= k\,\dfrac{x'}{x} \end{align*}$$

   d. Les fonctions ~q~ et ~x~ sont strictement positives. La fonction $t\mapsto\ln(q(t))-k\ln(x(t))$ est donc dérivable, et sa dérivée est $\dfrac{q'}{q}-k\,\dfrac{x'}{x}=0$. Elle est constante sur l'intervalle de temps de la poursuite. À l'instant ~0~, elle vaut $\ln(1)-k\ln(1)=0$. Donc **$\ln(q(t))=k\ln(x(t))$**.

3.
   a. On multiplie ~q~ par $\sqrt{1+p^2}-p$ et on reconnaît une différence de deux carrés :

      $$\begin{align*} &\left(\sqrt{1+p^2}+p\right)\left(\sqrt{1+p^2}-p\right) \\ &= (1+p^2)-p^2 \\ &= 1 \end{align*}$$

      Donc **$\dfrac{1}{q}=\sqrt{1+p^2}-p$**. Comme $q=\sqrt{1+p^2}+p$, on obtient par différence et par somme :

      $$q-\dfrac{1}{q}=2p$$

      $$q+\dfrac{1}{q}=2\sqrt{1+p^2}$$

      Il reste à diviser par ~2~ pour obtenir les **deux égalités demandées**.

   b. On a $y-vt=px$. La distance entre $D(x\,;y)$ et $M(0\,;vt)$ est :

      $$\begin{align*} DM &= \sqrt{x^2+(y-vt)^2} \\ &= \sqrt{x^2+p^2x^2} \\ &= \sqrt{x^2}\times\sqrt{1+p^2} \end{align*}$$

      Comme ~x>0~, $\sqrt{x^2}=x$ et **$DM=x\sqrt{1+p^2}$**.

   c. À l'instant ~0~, le chien est en $A(1\,;0)$, donc **~f(1)=0~**. On dérive $y(t)=f(x(t))$, où le second membre est une fonction composée :

      $$y'(t)=f'(x(t))\times x'(t)$$

      Or $y'(t)=p(t)\,x'(t)$ et $x'(t)\neq0$. On divise par $x'(t)$ : **$f'(x(t))=p(t)$**.

4.
   a. D'après la question 2) d), $\ln(q)=\dfrac{1}{2}\ln(x)=\ln(\sqrt{x})$, donc **$q=\sqrt{x}$**. D'après la question 3) a), $p=\dfrac{1}{2}\left(\sqrt{x}-\dfrac{1}{\sqrt{x}}\right)$ et, d'après la question 3) c), $f'(x)=p$. Comme l'abscisse du chien prend toutes les valeurs de $]0\,;1]$, l'égalité est vraie pour tout ~x~ de cet intervalle :

      $$\mathbf{f'(x)=\dfrac{1}{2}\left(\sqrt{x}-\dfrac{1}{\sqrt{x}}\right)}$$

   b. Soit $g(x)=\dfrac{x\sqrt{x}}{3}-\sqrt{x}+\dfrac{2}{3}$. La dérivée de $x\sqrt{x}$ est :

      $$1\times\sqrt{x}+x\times\dfrac{1}{2\sqrt{x}}=\sqrt{x}+\dfrac{\sqrt{x}}{2}=\dfrac{3}{2}\sqrt{x}$$

      Donc :

      $$g'(x)=\dfrac{1}{2}\sqrt{x}-\dfrac{1}{2\sqrt{x}}=f'(x)$$

      Les fonctions ~f~ et ~g~ sont deux primitives de la même fonction sur l'intervalle $]0\,;1]$ : elles diffèrent d'une constante. Or $g(1)=\dfrac{1}{3}-1+\dfrac{2}{3}=0=f(1)$ : cette constante est nulle, et **$f(x)=\dfrac{x\sqrt{x}}{3}-\sqrt{x}+\dfrac{2}{3}$**.

   c. D'après les questions 3) a) et 3) b), avec $q=\sqrt{x}$ :

      $$\begin{align*} DM &= \dfrac{x}{2}\left(\sqrt{x}+\dfrac{1}{\sqrt{x}}\right) \\ &= \dfrac{x\sqrt{x}+\sqrt{x}}{2} \end{align*}$$

      Quand ~x~ tend vers ~0~, $\sqrt{x}$ et $x\sqrt{x}$ tendent vers ~0~. Donc **~DM~ tend vers ~0~** et **~f(x)~ tend vers $\dfrac{2}{3}$**. Le chien rejoint son maître au point **$\left(0\,;\dfrac{2}{3}\right)$**.

      Le maître a parcouru $\dfrac{2}{3}$ d'unité, soit **environ ~67~ m**. Le chien court deux fois plus vite pendant la même durée : il a parcouru $\dfrac{4}{3}$ d'unité, soit **environ ~133~ m**.

   d. Le chien malin parcourt en ligne droite la distance de $A(1\,;0)$ à $(0\,;d)$, c'est-à-dire $\sqrt{1+d^2}$. Pendant ce temps, le maître parcourt ~d~. Le chien va deux fois plus vite, donc :

      $$\sqrt{1+d^2}=2d$$

      Les deux membres sont positifs : l'égalité équivaut à $1+d^2=4d^2$, soit $d^2=\dfrac{1}{3}$. Donc **$d=\dfrac{1}{\sqrt{3}}\approx0.577$**.

      Le maître n'a parcouru qu'environ ~58~ m, au lieu de ~67~ m : **courir vers l'endroit où le maître sera est plus rapide que courir vers l'endroit où il est**.

5.
   a. D'après la question 2) d), $\ln(q)=\ln(x)$, donc ~q=x~. Alors $f'(x)=p$ s'écrit :

      $$\mathbf{f'(x)=\dfrac{1}{2}\left(x-\dfrac{1}{x}\right)}$$

      Une primitive de ~x~ est $\dfrac{x^2}{2}$ et une primitive de $\dfrac{1}{x}$ sur $]0\,;1]$ est $\ln(x)$. Il existe donc un réel ~c~ tel que $f(x)=\dfrac{x^2}{4}-\dfrac{\ln(x)}{2}+c$. La condition ~f(1)=0~ donne $\dfrac{1}{4}+c=0$, donc $c=-\dfrac{1}{4}$ :

      $$\mathbf{f(x)=\dfrac{x^2}{4}-\dfrac{\ln(x)}{2}-\dfrac{1}{4}}$$

   b. Quand ~x~ tend vers ~0~, $\ln(x)$ tend vers $-\infty$, donc $-\dfrac{\ln(x)}{2}$ tend vers $+\infty$, et $\dfrac{x^2}{4}$ tend vers ~0~. Donc **~f(x)~ tend vers $+\infty$** : l'axe des ordonnées est **asymptote verticale** à la route du chien.

   c. Avec ~q=x~, les questions 3) a) et 3) b) donnent :

      $$DM=\dfrac{x}{2}\left(x+\dfrac{1}{x}\right)=\dfrac{x^2+1}{2}$$

      Comme ~x>0~, on a toujours $DM>\dfrac{1}{2}$ : **le chien ne rejoint jamais son maître**. Quand ~x~ tend vers ~0~, ~DM~ tend vers $\dfrac{1}{2}$. Le chien finit donc par courir **presque ~50~ m derrière son maître**.

      ```courbe
      x: -0.2 ; 1.2
      y: -0.2 ; 2
      grille: 0.2 ; 0.2
      f(x) = x*sqrt(x)/3-sqrt(x)+2/3 sur [0 ; 1]   bleu
      g(x) = x^2/4-ln(x)/2-1/4 sur ]0 ; 1]   orange
      h(x) = (1-x)/sqrt(3) sur [0 ; 1]   vert pointillé
      taille: grande
      description: Trois routes partent du point (1 ; 0). La courbe bleue, celle du chien deux fois plus rapide, atteint l'axe des ordonnées à la hauteur 0.67 environ. Le segment vert, en pointillé, celui du chien malin, l'atteint un peu plus bas, à 0.58 environ. La courbe orange, celle du chien aussi rapide que son maître, monte le long de l'axe des ordonnées sans jamais l'atteindre.
      ```

      En bleu, la route du chien deux fois plus rapide ; en vert pointillé, celle du chien malin ; en orange, celle du chien aussi rapide que son maître.
