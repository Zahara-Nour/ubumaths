L'idée : si le prix est trop bas, chaque bonbonne rapporte peu. S'il est trop haut, on en vend peu. Le meilleur prix est entre les deux, au sommet d'une parabole.

1. La recette est le prix multiplié par la quantité :

   $$\begin{align*} R(x) &= x(1\,200-100x) \\ &= x\times(-100)(x-12) \\ &= -100x(x-12) \end{align*}$$

   Les racines sont ~0~ et ~12~. Le coefficient de ~x^2~ est ~-100~, négatif : la parabole est tournée vers le bas. Son sommet est le point le plus haut. Son axe passe au milieu des racines : c'est la droite d'équation ~x=6~.

   À ce prix, le propriétaire vend $1\,200-100\times6=600$ bonbonnes et sa recette est $R(6)=6\times600=3\,600$.

   ```variation
   variable: x
   domain: 0, 6, 12

   variation: R(x)
     0: 0, bottom
     6: 3600, top
     12: 0, bottom
   ```

   **Le prix de ~6~ € donne la plus grande recette : $3\,600$ € par jour, pour ~600~ bonbonnes vendues.**

2. On développe chaque membre :

   $$\begin{align*} R(x)-3\,200 &= -100x(x-12)-3\,200 \\ &= -100x^2+1\,200x-3\,200 \end{align*}$$

   $$\begin{align*} &-100(x-4)(x-8) \\ &= -100(x^2-12x+32) \\ &= -100x^2+1\,200x-3\,200 \end{align*}$$

   Les deux résultats sont les mêmes : l'égalité est vraie. Le facteur ~-100~ est toujours négatif. Les facteurs ~x-4~ et ~x-8~ sont nuls pour ~x=4~ et pour ~x=8~. Chacun est négatif avant cette valeur et positif après.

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

   La recette est d'au moins $3\,200$ € quand $R(x)-3\,200$ est positif ou nul. **Tous les prix de ~4~ € à ~8~ € conviennent.**

3.
   a. Sur chaque bonbonne vendue ~x~ euros, le propriétaire garde ~x-2~ euros. Il vend $1\,200-100x$ bonbonnes :

      $$\begin{align*} B(x) &= (x-2)(1\,200-100x) \\ &= -100(x-2)(x-12) \end{align*}$$

   b. Les racines sont ~2~ et ~12~. La parabole est encore tournée vers le bas. Son axe passe au milieu des racines :

      $$\dfrac{2+12}{2}=7$$

      À ~7~ €, il vend $1\,200-100\times7=500$ bonbonnes, et $B(7)=5\times500=2\,500$. **Le prix de ~7~ € donne le plus grand bénéfice : $2\,500$ € par jour.**

      **Ce n'est pas le même prix qu'à la question 1).** À ~6~ €, la recette est la plus grande, mais le bénéfice est seulement $B(6)=4\times600=2\,400$ euros. Le graphique montre la recette ~R~ et le bénéfice ~B~, avec leurs sommets.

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

4.
   a. Le propriétaire garde ~x-c~ euros par bonbonne. Son bénéfice est donc :

      $$(x-c)(1\,200-100x)=-100(x-c)(x-12)$$

      Les racines sont ~c~ et ~12~. La parabole est tournée vers le bas : le prix idéal est au milieu des racines.

      $$\dfrac{c+12}{2}=6+\dfrac{c}{2}$$

      **Le prix idéal est $6+\dfrac{c}{2}$ euros.** On retrouve ~6~ € pour ~c=0~ et ~7~ € pour ~c=2~.

   b. Si ~c~ augmente de ~2~, alors $\dfrac{c}{2}$ augmente de ~1~. **Le prix idéal augmente seulement de ~1~ €, la moitié de la hausse du coût.** Le propriétaire a intérêt à prendre l'autre moitié sur ce qu'il gagne par bonbonne : s'il augmentait trop son prix, il perdrait trop de clients.
