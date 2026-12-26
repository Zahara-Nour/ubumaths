Une fonction convexe a sa courbe au-dessus de chacune de ses tangentes. Une seule tangente, celle au point d'abscisse ~m~, suffit pour comparer l'image de la moyenne et la moyenne des images.

1. **Le nombre ~m~ appartient à ~I~.** On note ~c~ le plus petit des nombres ~x_i~ et ~d~ le plus grand. Pour chaque ~i~, on a $c\leqslant x_i\leqslant d$ et $p_i\geqslant0$, donc :

   $$p_ic\leqslant p_ix_i\leqslant p_id$$

   On additionne ces ~n~ encadrements. Comme la somme des poids est ~1~, on obtient $c\leqslant m\leqslant d$. Les nombres ~c~ et ~d~ sont dans l'intervalle ~I~, donc ~m~ aussi.

   **Une tangente.** La fonction ~f~ est deux fois dérivable et $f''(x)\geqslant0$ sur ~I~, donc ~f~ est convexe et sa courbe est au-dessus de toutes ses tangentes. La tangente au point d'abscisse ~m~ a pour équation ~y=f(m)+f'(m)(x-m)~. À l'abscisse ~x_i~, on a donc :

   $$f(x_i)\geqslant f(m)+f'(m)(x_i-m)$$

   **La somme.** On multiplie par $p_i\geqslant0$, ce qui conserve le sens de l'inégalité :

   $$p_if(x_i)\geqslant p_if(m)+f'(m)(p_ix_i-p_im)$$

   On additionne les ~n~ inégalités. À droite :

   - la somme des $p_if(m)$ vaut ~f(m)~, car la somme des poids est ~1~ ;
   - la somme des $p_ix_i$ vaut ~m~, et celle des $p_im$ vaut aussi ~m~. La partie qui contient ~f'(m)~ vaut donc $f'(m)\times(m-m)=0$.

   Il reste l'**inégalité de Jensen** :

   $$f(m)\leqslant p_1f(x_1)+\ldots+p_nf(x_n)$$

2. **L'exemple.** Les trois étapes durent ~1~ h, $\dfrac{60}{90}=\dfrac{2}{3}$ h et $\dfrac{60}{180}=\dfrac{1}{3}$ h, soit ~2~ h en tout pour ~180~ km. **La vitesse moyenne est de ~90~ km/h.** La moyenne des trois vitesses est $\dfrac{60+90+180}{3}=110$ km/h : **la vitesse moyenne est plus petite**.

   **Le cas général.** On note ~D~ la longueur d'une étape et ~w~ la vitesse moyenne. L'étape numéro ~i~ dure $\dfrac{D}{v_i}$. La durée totale est la somme des durées des étapes. C'est aussi la distance totale ~nD~ divisée par ~w~ :

   $$\dfrac{nD}{w}=\dfrac{D}{v_1}+\ldots+\dfrac{D}{v_n}$$

   On divise les deux membres par ~nD~, qui n'est pas nul :

   $$\dfrac{1}{w}=\dfrac{1}{n}\left(\dfrac{1}{v_1}+\ldots+\dfrac{1}{v_n}\right)$$

   Sur $]0\,;+\infty[$, la fonction inverse a pour dérivée $-\dfrac{1}{x^2}$ et pour dérivée seconde $\dfrac{2}{x^3}$, qui est positive : elle est convexe. On note ~m~ la moyenne des vitesses. L'inégalité de Jensen, avec des poids tous égaux à $\dfrac{1}{n}$, donne :

   $$\begin{align*} \dfrac{1}{m} &\leqslant \dfrac{1}{n}\left(\dfrac{1}{v_1}+\ldots+\dfrac{1}{v_n}\right) \\ \dfrac{1}{m} &\leqslant \dfrac{1}{w} \end{align*}$$

   Les nombres ~m~ et ~w~ sont strictement positifs et la fonction inverse est strictement décroissante sur $]0\,;+\infty[$, donc **$w\leqslant m$** : la vitesse moyenne est toujours inférieure ou égale à la moyenne des vitesses.

3. On note $\ell_1, \ell_2, \ldots, \ell_n$ les longueurs des morceaux et ~S~ la somme des aires.

   **Un minorant de ~S~.** Un morceau de longueur $\ell_i$ forme un carré de côté $\dfrac{\ell_i}{4}$, d'aire $\dfrac{\ell_i^2}{16}$. Donc :

   $$S=\dfrac{\ell_1^2+\ell_2^2+\ldots+\ell_n^2}{16}$$

   La longueur moyenne d'un morceau est $q=\dfrac{L}{n}$. La fonction carré a pour dérivée seconde ~2~, positive : elle est convexe sur $\mathbb{R}$. L'inégalité de Jensen, avec des poids tous égaux à $\dfrac{1}{n}$, donne :

   $$\left(\dfrac{L}{n}\right)^2\leqslant\dfrac{\ell_1^2+\ldots+\ell_n^2}{n}$$

   On multiplie par ~n~, puis on divise par ~16~ : $S\geqslant\dfrac{L^2}{16n}$.

   **Cette valeur est atteinte.** Si tous les morceaux ont la même longueur ~q~, alors :

   $$S=n\times\dfrac{q^2}{16}=\dfrac{L^2}{16n}$$

   **La plus petite aire totale possible est donc $\dfrac{L^2}{16n}$.**

   **Elle n'est atteinte que dans ce cas.** Pour tout réel ~x~, ~x^2-(2qx-q^2)=(x-q)^2~. On écrit cette égalité pour chaque longueur $\ell_i$ et on additionne. La somme des $\ell_i^2$ est ~16S~ et celle des $\ell_i$ est ~L=nq~, donc :

   $$\begin{align*} & (\ell_1-q)^2+\ldots+(\ell_n-q)^2 \\ &= 16S-(2q\times nq-nq^2) \\ &= 16S-nq^2 \\ &= 16S-\dfrac{L^2}{n} \end{align*}$$

   Si $S=\dfrac{L^2}{16n}$, cette somme de carrés est nulle, donc chaque carré est nul : tous les $\ell_i$ sont égaux à ~q~. **Le minimum est atteint quand tous les morceaux ont la même longueur, et seulement dans ce cas.**
