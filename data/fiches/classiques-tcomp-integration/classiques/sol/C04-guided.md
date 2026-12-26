Le surplus d'un client est une différence entre deux prix. Quand il y a beaucoup d'acheteurs, additionner toutes ces différences revient à calculer une aire entre deux courbes.

1.
   a. Les clients prêts à payer ~10~, ~8~, ~6~ et ~4~ € achètent ; le quatrième paie exactement son maximum. **Il y a ~4~ acheteurs.** Leurs surplus sont ~6~, ~4~, ~2~ et ~0~ €. **La somme des surplus est ~12~ €.**

   b. **Il y a ~3~ acheteurs**, avec des surplus de ~4~, ~2~ et ~0~ €. **La somme est ~6~ €.** Quand le prix monte, il y a moins d'acheteurs, et chacun économise moins.

2.
   a. On résout $d(q)=o(q)$, avec $q\geqslant0$ :

      $$\begin{align*} \dfrac{12}{q+1}=q &\iff q(q+1)=12 \\ &\iff q^2+q-12=0 \end{align*}$$

      Le discriminant est $1+48=49$. Les solutions sont $\dfrac{-1-7}{2}=-4$ et $\dfrac{-1+7}{2}=3$. Une quantité est positive, donc $q=3$. Le prix est $o(3)=3$. **On vend ~3~ tonnes, au prix de ~3~ €/kg.**

   b. Une tonne est égale à $1\,000$ kg. À ~1~ €/kg, cela fait $1\,000$ €. **Une unité d'aire représente $1\,000$ €.**

3.
   a. Le prix est ~3~ et la quantité ~3~. Sous la droite, il y a un carré d'aire $3\times3=9$. Sur $[0\,;3]$, la fonction $d$ est continue et sa courbe est au-dessus de cette droite. Une primitive de $x\mapsto\dfrac{12}{x+1}$ est $x\mapsto12\ln(x+1)$. Le surplus des consommateurs est :

      $$\begin{align*} \displaystyle\int_0^3 d(x)\,\mathrm{d}x-9 &= \left[12\ln(x+1)\right]_0^3-9 \\ &= 12\ln(4)-9 \end{align*}$$

      On a $12\ln(4)-9\approx7.6355$. **Les consommateurs économisent environ $7\,636$ € en tout.**

   b. On retire au carré l'aire sous la courbe de $o$ :

      $$9-\displaystyle\int_0^3 x\,\mathrm{d}x=9-\left[\dfrac{x^2}{2}\right]_0^3=9-4.5=4.5$$

      **Le surplus des producteurs est $4\,500$ €** : c'est ce qu'ils gagnent en plus de leurs prix minimaux.

   c. Le total est $12\ln(4)-9+4.5=12\ln(4)-4.5\approx12.1355$. **Le surplus total est environ $12\,136$ €.** C'est l'aire comprise entre les deux courbes, de ~0~ à ~3~ tonnes. Sur la figure, le surplus des consommateurs est en bleu et celui des producteurs en orange.

      ```courbe
      x: 0 ; 6
      y: 0 ; 12
      grille: 1 ; 1
      axes: x = Quantité (tonnes) ; y = Prix (€/kg)
      d(x) = 12/(x+1)   bleu   nom=d
      o(x) = x   orange   nom=o
      p(x) = 3 sur [0 ; 3]   gris
      aire: d ; p ; 0 ; 3
      aire: o ; p ; 0 ; 3
      taille: grande
      description: Les courbes de d et de o se coupent au point de coordonnées 3 et 3. En bleu, la surface entre la courbe de d et la droite de hauteur 3 : le surplus des consommateurs. En orange, la surface entre cette droite et la courbe de o : le surplus des producteurs.
      ```

4.
   a. La fonction $x\mapsto d(x)-x$ est continue sur $[0\,;11]$. D'après le théorème du cours, $W$ est dérivable et sa dérivée est cette fonction :

      $$\begin{align*} W'(q) &= \dfrac{12}{q+1}-q=\dfrac{12-q-q^2}{q+1} \\ &= \dfrac{(3-q)(q+4)}{q+1} \end{align*}$$

      Sur $[0\,;11]$, $q+4$ et $q+1$ sont strictement positifs. $W'(q)$ a donc le signe de $3-q$. **La fonction $W$ est croissante sur $[0\,;3]$ et décroissante sur $[3\,;11]$. Le surplus total est maximal pour $q=3$ : c'est la quantité d'équilibre.**

      Avant ~3~ tonnes, un acheteur est encore prêt à payer plus que ce que demande le producteur : l'échange profite aux deux. Après ~3~ tonnes, ce n'est plus vrai.

   b. Une primitive de $x\mapsto\dfrac{12}{x+1}-x$ est $x\mapsto12\ln(x+1)-\dfrac{x^2}{2}$, qui s'annule en $0$. **Donc $W(q)=12\ln(q+1)-\dfrac{q^2}{2}$.** On retrouve $W(3)=12\ln(4)-4.5$.

5.
   a. À ~2~ €/kg, les producteurs vendent tant que $o(q)\leqslant2$. **Ils offrent ~2~ tonnes.** Les acheteurs, eux, en voudraient davantage : il y a pénurie.

   b. Les acheteurs paient ~2~ €/kg pour ~2~ tonnes. Le surplus des consommateurs est :

      $$\displaystyle\int_0^2 d(x)\,\mathrm{d}x-2\times2=12\ln(3)-4\approx9.183$$

      Celui des producteurs est $4-\displaystyle\int_0^2 x\,\mathrm{d}x=4-2=2$.

      | Surplus | Équilibre | Plafond |
      | --- | --- | --- |
      | Consommateurs | $7\,636$ € | $9\,183$ € |
      | Producteurs | $4\,500$ € | $2\,000$ € |

      **Les consommateurs, pris ensemble, gagnent environ $1\,548$ €, et les producteurs perdent $2\,500$ €.** Mais tous les consommateurs ne gagnent pas : ceux qui ne trouvent plus de fraises y perdent.

   c. Le nouveau total est $12\ln(3)-2$. La perte est :

      $$\begin{align*} W(3)-W(2) &= 12\ln(4)-4.5-(12\ln(3)-2) \\ &= 12\ln\left(\dfrac{4}{3}\right)-2.5 \\ &\approx 0.952 \end{align*}$$

      **On perd environ ~952~ €.** C'est l'aire comprise entre les deux courbes, de ~2~ à ~3~ tonnes : elle correspond aux échanges qui n'ont plus lieu. Sur la figure, elle est hachurée.

      ```courbe
      x: 0 ; 6
      y: 0 ; 12
      grille: 1 ; 1
      axes: x = Quantité (tonnes) ; y = Prix (€/kg)
      d(x) = 12/(x+1)   bleu   nom=d
      o(x) = x   orange   nom=o
      p(x) = 2 sur [0 ; 2]   gris
      r(x) = 12/(x+1) sur [2 ; 3]   rouge
      aire: d ; p ; 0 ; 2
      aire: o ; p ; 0 ; 2
      aire: r ; o ; 2 ; 3 hachures
      taille: grande
      description: Entre 0 et 2 tonnes, en bleu, la surface entre la courbe de d et la droite de hauteur 2, et en orange, la surface entre cette droite et la courbe de o. Entre 2 et 3 tonnes, hachurée en rouge, la petite surface entre les deux courbes : la perte.
      ```

6.
   a. Si l'acheteur paie $d(q)$, le producteur reçoit $d(q)-2$. À l'équilibre, ce prix reçu est $o(q)=q$. Donc $d(q)-2=q$, c'est-à-dire **$d(q)-q=2$**. On résout :

      $$\begin{align*} \dfrac{12}{q+1}=q+2 &\iff 12=(q+1)(q+2) \\ &\iff q^2+3q-10=0 \end{align*}$$

      Le discriminant est $9+40=49$. Les solutions sont $\dfrac{-3-7}{2}=-5$ et $\dfrac{-3+7}{2}=2$. Une quantité est positive : **$q=2$ tonnes**. **L'acheteur paie $d(2)=4$ €/kg et le producteur reçoit ~2~ €/kg.** Le prix payé n'augmente que de ~1~ €/kg par rapport à l'équilibre : la taxe est supportée par les deux.

   b. Le surplus des consommateurs est :

      $$\displaystyle\int_0^2 d(x)\,\mathrm{d}x-2\times4=12\ln(3)-8\approx5.183$$

      **Il est environ de $5\,183$ €.** Le producteur reçoit ~2~ €/kg pour ~2~ tonnes, comme avec le plafond : **son surplus est $2\,000$ €**. L'État reçoit ~2~ €/kg sur ~2~ tonnes, soit $2\times2=4$ : **sa recette est $4\,000$ €**.

   c. Le total est $12\ln(3)-8+2+4=12\ln(3)-2$, comme avec le plafond. **La perte totale est la même, environ ~952~ €**, car la quantité vendue est la même : ~2~ tonnes. **Ce qui change, c'est le partage** : avec la taxe, $4\,000$ € vont à l'État au lieu des consommateurs.

      Le modèle additionne des euros sans regarder à qui ils vont, ni à quoi sert la taxe. **Il ne suffit donc pas pour dire quelle mesure est la meilleure.**
