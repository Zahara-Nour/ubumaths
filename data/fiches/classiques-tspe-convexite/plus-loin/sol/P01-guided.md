Une fonction convexe a sa courbe au-dessus de chacune de ses tangentes. Une seule tangente, bien choisie, suffit pour comparer l'image d'une moyenne et la moyenne des images.

1.
   a. Les poids ~1-t~ et ~t~ sont positifs ou nuls, car $0\leqslant t\leqslant1$, et leur somme est ~1~ : ~m~ est bien une moyenne pondérée de ~a~ et ~b~. De plus :

      $$\begin{align*} m-a &= t(b-a) \\ b-m &= (1-t)(b-a) \end{align*}$$

      Comme ~b-a>0~, ces deux nombres sont positifs ou nuls, donc **$a\leqslant m\leqslant b$**.

   b. La droite ~(AB)~ passe par $A(a\,;f(a))$ et a pour coefficient directeur $\dfrac{f(b)-f(a)}{b-a}$. Son point d'abscisse ~m~ a donc pour ordonnée :

      $$\begin{align*} & f(a)+\dfrac{f(b)-f(a)}{b-a}\times(m-a) \\ &= f(a)+\dfrac{f(b)-f(a)}{b-a}\times t(b-a) \\ &= f(a)+t(f(b)-f(a)) \\ &= (1-t)f(a)+tf(b) \end{align*}$$

      Comme $a\leqslant m\leqslant b$, ce point est sur la corde $[AB]$.

   c. La fonction ~f~ est convexe sur ~I~ : entre ~A~ et ~B~, sa courbe est sous la corde $[AB]$. À l'abscisse ~m~, l'ordonnée ~f(m)~ du point de la courbe est donc inférieure ou égale à celle du point de la corde :

      $$f\left((1-t)a+tb\right)\leqslant(1-t)f(a)+tf(b)$$

2.
   a. Moyenne pondérée des abscisses :

      $$\dfrac{1}{4}\times(-1)+\dfrac{1}{4}\times1+\dfrac{1}{2}\times2=1$$

      Moyenne pondérée des ordonnées :

      $$\dfrac{1}{4}\times1+\dfrac{1}{4}\times1+\dfrac{1}{2}\times4=\dfrac{5}{2}$$

   b. Le point ~G~ a pour coordonnées $\left(1\,;\dfrac{5}{2}\right)$. Le point de la parabole d'abscisse ~1~ a pour ordonnée ~1~ : c'est le point ~B~. Comme $\dfrac{5}{2}>1$, **le point ~G~ est au-dessus de la parabole**. Sur la figure, il est à l'intérieur du triangle ~ABC~.

      ```figure
      fenetre: -2.6 ; 3 ; -0.7 ; 5.2
      axes: oui
      taille: moyenne
      description: Parabole d'équation y = x², triangle ABC dont les sommets sont sur la parabole, et point G(1 ; 2.5) à l'intérieur du triangle, au-dessus du point B.
      ---
      pour i de 0 a 44:
          P[i] = point(-2.2 + i/10, (-2.2 + i/10)^2, visible=faux)
      pour i de 0 a 43:
          segment(P[i], P[i+1], couleur="bleu", epaisseur=2)
      A = point(-1, 1, etiquette="gauche")
      B = point(1, 1, etiquette="bas-droite")
      C = point(2, 4, etiquette="droite")
      polygone(A, B, C, couleur="orange", remplissage="orange", opacite_fond=0.25)
      G = point(1, 2.5, etiquette="bas", couleur="rouge")
      ```

3.
   a. Pour chaque ~i~, on a $c\leqslant x_i\leqslant d$. On multiplie par le poids $p_i\geqslant0$ :

      $$p_ic\leqslant p_ix_i\leqslant p_id$$

      On additionne ces ~n~ encadrements. La somme des poids est ~1~, donc la somme des $p_ic$ vaut ~c~ et celle des $p_id$ vaut ~d~. On obtient **$c\leqslant m\leqslant d$**.

      Les nombres ~c~ et ~d~ sont dans l'intervalle ~I~, qui contient tous les nombres compris entre deux de ses éléments : **~m~ appartient à ~I~**.

   b. La tangente au point d'abscisse ~m~ a pour équation :

      $$y=f(m)+f'(m)(x-m)$$

      La fonction ~f~ est deux fois dérivable et $f''(x)\geqslant0$ sur ~I~, donc ~f~ est convexe et sa courbe est au-dessus de toutes ses tangentes. À l'abscisse ~x_i~, cela donne :

      $$f(x_i)\geqslant f(m)+f'(m)(x_i-m)$$

   c. Comme $p_i\geqslant0$, multiplier par ~p_i~ conserve le sens de l'inégalité :

      $$p_if(x_i)\geqslant p_if(m)+f'(m)(p_ix_i-p_im)$$

      On additionne les ~n~ inégalités. À droite :

      - la somme des $p_if(m)$ vaut ~f(m)~, car la somme des poids est ~1~ ;
      - la somme des $p_ix_i$ vaut ~m~, et celle des $p_im$ vaut aussi ~m~. La partie qui contient ~f'(m)~ vaut donc $f'(m)\times(m-m)=0$ : **elle disparaît**.

      Il reste :

      $$f(m)\leqslant p_1f(x_1)+\ldots+p_nf(x_n)$$

   d. La fonction ~-f~ a pour dérivée seconde ~-f''~, qui est positive. On lui applique la question 3) c) :

      $$-f(m)\leqslant-p_1f(x_1)-\ldots-p_nf(x_n)$$

      En multipliant par ~-1~, **l'inégalité change de sens** : pour une fonction concave,

      $$f(m)\geqslant p_1f(x_1)+\ldots+p_nf(x_n)$$

4.
   a. La moyenne pondérée ~m~ est ~E(X)~ et la moyenne pondérée des images est ~E(f(X))~. Pour une fonction ~f~ convexe :

      $$f(E(X))\leqslant E(f(X))$$

   b. La fonction carré est deux fois dérivable sur $\mathbb{R}$, de dérivée seconde ~2~, positive. Elle est convexe, donc :

      $$(E(X))^2\leqslant E(X^2)$$

   c. Pour chaque ~i~ :

      $$p_i(x_i-m)^2=p_ix_i^2-2m\times p_ix_i+m^2\times p_i$$

      On additionne ces ~n~ égalités. La somme des $p_ix_i^2$ est ~E(X^2)~, celle des $p_ix_i$ est ~m~, celle des ~p_i~ est ~1~. Donc :

      $$\begin{align*} V(X) &= E(X^2)-2m\times m+m^2 \\ &= E(X^2)-m^2 \\ &= E(X^2)-(E(X))^2 \end{align*}$$

      **L'écart entre les deux membres de l'inégalité de la question 4) b) est la variance.** On retrouve qu'elle est positive ou nulle.

5.
   a. Les trois étapes durent ~1~ h, $\dfrac{60}{90}=\dfrac{2}{3}$ h et $\dfrac{60}{180}=\dfrac{1}{3}$ h. **La durée totale est de ~2~ h.** Le train a parcouru ~180~ km, donc **sa vitesse moyenne est de ~90~ km/h**.

      La moyenne des trois vitesses est $\dfrac{60+90+180}{3}=110$ km/h. La vitesse moyenne est plus petite : le train passe plus de temps à rouler lentement.

   b. L'étape numéro ~i~ dure $\dfrac{D}{v_i}$. La durée totale est la somme des durées des étapes. C'est aussi la distance totale ~nD~ divisée par ~w~ :

      $$\dfrac{nD}{w}=\dfrac{D}{v_1}+\ldots+\dfrac{D}{v_n}$$

      On divise les deux membres par ~nD~, qui n'est pas nul :

      $$\dfrac{1}{w}=\dfrac{1}{n}\left(\dfrac{1}{v_1}+\ldots+\dfrac{1}{v_n}\right)$$

   c. Sur $]0\,;+\infty[$, la fonction inverse a pour dérivée $-\dfrac{1}{x^2}$ et pour dérivée seconde $\dfrac{2}{x^3}$, qui est positive : elle est convexe. On note ~m~ la moyenne des vitesses. L'inégalité de Jensen, avec des poids tous égaux à $\dfrac{1}{n}$, donne :

      $$\begin{align*} \dfrac{1}{m} &\leqslant \dfrac{1}{n}\left(\dfrac{1}{v_1}+\ldots+\dfrac{1}{v_n}\right) \\ \dfrac{1}{m} &\leqslant \dfrac{1}{w} \end{align*}$$

      Les nombres ~m~ et ~w~ sont strictement positifs et la fonction inverse est strictement décroissante sur $]0\,;+\infty[$, donc **$w\leqslant m$** : la vitesse moyenne est inférieure ou égale à la moyenne des vitesses.

6.
   a. Un morceau de longueur $\ell_i$ forme un carré de côté $\dfrac{\ell_i}{4}$, d'aire $\dfrac{\ell_i^2}{16}$. Donc :

      $$S=\dfrac{\ell_1^2+\ell_2^2+\ldots+\ell_n^2}{16}$$

      La somme des longueurs est ~L~, donc leur moyenne est $\dfrac{L}{n}$. L'inégalité de Jensen pour la fonction carré, avec des poids tous égaux à $\dfrac{1}{n}$, donne :

      $$\left(\dfrac{L}{n}\right)^2\leqslant\dfrac{\ell_1^2+\ldots+\ell_n^2}{n}$$

      On multiplie par ~n~, puis on divise par ~16~ :

      $$\dfrac{L^2}{16n}\leqslant S$$

   b. Pour chaque ~i~ :

      $$(\ell_i-q)^2=\ell_i^2-2q\ell_i+q^2$$

      On additionne ces ~n~ égalités. La somme des $\ell_i^2$ est ~16S~ et celle des $\ell_i$ est ~L=nq~. Donc :

      $$\begin{align*} & (\ell_1-q)^2+\ldots+(\ell_n-q)^2 \\ &= 16S-2q\times nq+nq^2 \\ &= 16S-nq^2 \\ &= 16S-\dfrac{L^2}{n} \end{align*}$$

      On ajoute $\dfrac{L^2}{n}$ et on divise par ~16~ :

      $$S=\dfrac{L^2}{16n}+\dfrac{(\ell_1-q)^2+\ldots+(\ell_n-q)^2}{16}$$

      Une somme de carrés est positive, et elle est nulle seulement si chaque carré est nul. **L'aire totale est donc la plus petite possible, égale à $\dfrac{L^2}{16n}$, quand tous les morceaux ont la même longueur ~q~, et seulement dans ce cas.**

7. Sur $]0\,;+\infty[$, la fonction racine carrée a pour dérivée $\dfrac{1}{2\sqrt{x}}$. C'est l'inverse de $2\sqrt{x}$, dont la dérivée est $\dfrac{1}{\sqrt{x}}$. La dérivée seconde de la racine carrée est donc :

   $$-\dfrac{1}{\sqrt{x}}\times\dfrac{1}{(2\sqrt{x})^2}=-\dfrac{1}{4x\sqrt{x}}$$

   Elle est négative : la fonction racine carrée est concave. On applique la question 3) d) avec des poids tous égaux à $\dfrac{1}{n}$ :

   $$\dfrac{\sqrt{x_1}+\ldots+\sqrt{x_n}}{n}\leqslant\sqrt{\dfrac{x_1+\ldots+x_n}{n}}$$

   **La moyenne des racines carrées est inférieure ou égale à la racine carrée de la moyenne.** Avec ~1~ et ~49~, la moyenne des racines carrées est $\dfrac{1+7}{2}=4$ et la racine carrée de la moyenne est $\sqrt{25}=5$. On a bien $4\leqslant5$.
