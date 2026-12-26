L'idée : si le prix est trop bas, chaque bonbonne rapporte peu. S'il est trop haut, on en vend peu. Le meilleur prix est entre les deux, au sommet d'une parabole.

1.
   a. La recette est $R(x)=x(1\,200-100x)$. On calcule :

      $$\begin{align*} R(1) &= 1\times1\,100=1\,100 \\ R(4) &= 4\times800=3\,200 \\ R(8) &= 8\times400=3\,200 \\ R(10) &= 10\times200=2\,000 \end{align*}$$

   b. À ~1~ €, le propriétaire vend $1\,100$ bonbonnes, mais sa recette n'est que de $1\,100$ €. À ~4~ €, il vend seulement ~800~ bonbonnes, et sa recette est de $3\,200$ €. **Non : vendre le plus de bonbonnes possible ne suffit pas pour gagner le plus d'argent.**
   c. On met ~-100~ en facteur : $1\,200-100x=-100(x-12)$. Donc :

      $$R(x)=x\times(-100)(x-12)=-100x(x-12)$$

      **Les racines sont ~0~ et ~12~.** À ~0~ €, l'eau est gratuite : la recette est nulle. À ~12~ €, l'eau est trop chère : personne n'en achète, et la recette est nulle aussi.

2.
   a. Le coefficient de ~x^2~ est ~-100~, négatif : **la parabole est tournée vers le bas**. L'axe de symétrie passe au milieu des racines ~0~ et ~12~ : **c'est la droite d'équation ~x=6~**.
   b. L'ordonnée du sommet est $R(6)=6\times600=3\,600$.

      ```variation
      variable: x
      domain: 0, 6, 12

      variation: R(x)
        0: 0, bottom
        6: 3600, top
        12: 0, bottom
      ```

   c. La recette est la plus grande au sommet de la parabole. De plus, $1\,200-100\times6=600$. **Le prix idéal est ~6~ €. Le propriétaire vend ~600~ bonbonnes par jour et sa recette est de $3\,600$ €.**

3.
   a. On développe chaque membre :

      $$\begin{align*} R(x)-3\,200 &= -100x(x-12)-3\,200 \\ &= -100x^2+1\,200x-3\,200 \end{align*}$$

      $$\begin{align*} &-100(x-4)(x-8) \\ &= -100(x^2-12x+32) \\ &= -100x^2+1\,200x-3\,200 \end{align*}$$

      **Les deux résultats sont les mêmes : l'égalité est vraie.**

   b. Le facteur ~-100~ est toujours négatif. Le facteur ~x-4~ est nul pour ~x=4~, négatif avant et positif après. Le facteur ~x-8~ est nul pour ~x=8~, négatif avant et positif après.

      ```variation
      variable: x
      domain: 0, 4, 8, 12

      sign: -100
        0,4: -
        4,8: -
        8,12: -

      sign: x-4
        0,4: -
        4: z
        4,8: +
        8,12: +

      sign: x-8
        0,4: -
        4,8: -
        8: z
        8,12: +

      sign: R(x)-3200
        0,4: -
        4: z
        4,8: +
        8: z
        8,12: -
      ```

      La recette est d'au moins $3\,200$ € quand $R(x)-3\,200$ est positif ou nul. **Tous les prix de ~4~ € à ~8~ € conviennent.** On retrouve les deux prix de la question 1) a) qui donnent exactement $3\,200$ €.

4.
   a. Sur chaque bonbonne vendue ~x~ euros, le propriétaire garde ~x-2~ euros. Il vend $1\,200-100x$ bonbonnes. **Le bénéfice est donc $B(x)=(x-2)(1\,200-100x)$.** Or $1\,200-100x=-100(x-12)$, donc :

      $$B(x)=-100(x-2)(x-12)$$

   b. Les racines sont ~2~ et ~12~. La parabole est tournée vers le bas, car ~-100~ est négatif. Son axe passe au milieu des racines :

      $$\dfrac{2+12}{2}=7$$

      Le nombre de bonbonnes vendues est $1\,200-100\times7=500$, et $B(7)=5\times500=2\,500$. **Le prix idéal est maintenant ~7~ €. Le propriétaire vend ~500~ bonbonnes et son bénéfice est de $2\,500$ € par jour.**

   c. $B(6)=4\times600=2\,400$. C'est moins que $2\,500$ €. **Non : le prix de ~6~ € donne la plus grande recette, mais pas le plus grand bénéfice.** À ~7~ €, le propriétaire vend moins, mais il a aussi moins de bonbonnes à payer.

      Le graphique montre la recette ~R~ et le bénéfice ~B~, avec leurs sommets.

      ```courbe
      x: 0 ; 15
      y: 0 ; 4000
      grille: 1 ; 500
      axes: x = prix (€) ; y = euros par jour
      R(x) = -100*x*(x-12) sur [0 ; 12]   bleu   nom=R
      B(x) = -100*(x-2)*(x-12) sur [2 ; 12]   orange pointillé   nom=B
      points: S(6 ; 3600), T(7 ; 2500)
      taille: moyenne
      description: Deux paraboles tournées vers le bas. Celle de la recette R va de 0 à 12, avec son sommet en S(6 ; 3600). Celle du bénéfice B, en pointillé, va de 2 à 12, avec son sommet en T(7 ; 2500).
      ```

5.
   a. Le propriétaire garde ~x-4~ euros par bonbonne :

      $$\begin{align*} D(x) &= (x-4)(1\,200-100x) \\ &= -100(x-4)(x-12) \end{align*}$$

      Les racines sont ~4~ et ~12~. La parabole est tournée vers le bas et son axe passe par leur milieu, ~8~. De plus, $D(8)=4\times400=1\,600$. **Le nouveau prix idéal est ~8~ €, et le bénéfice est de $1\,600$ € par jour.**

   b. ~4-2=2~ et ~8-7=1~. **Le coût d'une bonbonne a augmenté de ~2~ €, mais le prix idéal de ~1~ € seulement.**
   c. Les racines sont ~c~ et ~12~. La parabole est tournée vers le bas : le prix idéal est au milieu des racines.

      $$\dfrac{c+12}{2}=6+\dfrac{c}{2}$$

      **Le prix idéal est $6+\dfrac{c}{2}$ euros.** On vérifie : pour ~c=2~, on trouve ~6+1=7~ ; pour ~c=4~, on trouve ~6+2=8~.

      **On retrouve dans le prix idéal seulement la moitié de la hausse du coût.** Le propriétaire a intérêt à prendre l'autre moitié sur ce qu'il gagne par bonbonne : s'il augmentait trop son prix, il perdrait trop de clients.
