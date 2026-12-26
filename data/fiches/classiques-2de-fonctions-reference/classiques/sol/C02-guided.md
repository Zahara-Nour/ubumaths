L'idée est d'utiliser le théorème de Pythagore, puis de simplifier la formule : la distance à l'horizon dépend de la racine carrée de la hauteur.

1.
   a. Le point ~M~ est à la hauteur ~h~ au-dessus du cercle, donc $OM=R+h=6\,371+h$. Le triangle $OHM$ est rectangle en ~H~. D'après le théorème de Pythagore, $OM^2=OH^2+MH^2$, donc :

      $$\begin{align*} MH^2 &= (6\,371+h)^2-6\,371^2 \\ &= 2\times6\,371\times h+h^2 \\ &= 12\,742h+h^2 \end{align*}$$

      **On a bien $MH^2=12\,742h+h^2$.**

   b. ~2~ m, c'est $\dfrac{2}{1\,000}=0.002$ km. Donc :

      $$\begin{align*} MH^2 &= 12\,742\times0.002+0.002^2 \\ &= 25.484+0.000004 \\ &= 25.484004 \end{align*}$$

      Comme $MH>0$, $MH=\sqrt{25.484004}$. **L'horizon est à environ ~5.05~ km.**

   c. $12\,742h$ vaut ~25.484~ et ~h^2~ vaut ~0.000004~ : c'est plus de six millions de fois moins. **On peut négliger ~h^2~.**

2.
   a. Il y a $1\,000$ m dans un kilomètre, donc $h=\dfrac{x}{1\,000}$. Alors :

      $$MH^2\approx12\,742\times\dfrac{x}{1\,000}$$

      Donc $MH^2\approx12.742x$. Comme $MH$ est positif, $MH\approx\sqrt{12.742x}$. La racine d'un produit est le produit des racines : **$MH\approx\sqrt{12.742}\times\sqrt{x}$**.

   b. **~3.57~ est l'arrondi au centième de $\sqrt{12.742}$.** On obtient :

      | $x$ | $1$ | $4$ | $9$ | $25$ | $100$ |
      | --- | --- | --- | --- | --- | --- |
      | $D(x)$ | $3.57$ | $7.14$ | $10.71$ | $17.85$ | $35.7$ |

   c. La courbe monte de moins en moins vite.

      ```courbe
      x: 0 ; 105
      y: 0 ; 40
      grille: 10 ; 5
      axes: x = x (m) ; y = D(x) (km)
      D(x) = 3.57*sqrt(x) sur [0 ; 100]   bleu
      taille: moyenne
      description: Courbe de la fonction D sur l'intervalle [0 ; 100]. Elle part de l'origine, monte vite au début, puis de plus en plus lentement.
      ```

   d. Pour ~x>=0~ :

      $$\begin{align*} D(4x) &= 3.57\sqrt{4x} \\ &= 3.57\times2\sqrt{x} \\ &= 2D(x) \end{align*}$$

      **~D(4x)=2D(x)~ : pour voir deux fois plus loin, il faut monter quatre fois plus haut.** Par exemple, ~D(4)=7.14~ est le double de ~D(1)=3.57~.

3.
   a. On résout ~D(x)=50~, c'est-à-dire $\sqrt{x}=\dfrac{50}{3.57}$. Donc $x=\left(\dfrac{50}{3.57}\right)^2$, soit $x\approx196$. **Il faut monter à environ ~196~ m.**
   b. ~D(x)>=20~ équivaut à $\sqrt{x}\geqslant\dfrac{20}{3.57}$. Les deux membres sont positifs et la fonction carré est croissante sur $[0\,;+\infty[$ : on peut les élever au carré. L'inéquation équivaut à $x\geqslant\left(\dfrac{20}{3.57}\right)^2$.

      Or $\left(\dfrac{20}{3.57}\right)^2\approx31.4$. **L'horizon est à au moins ~20~ km quand l'œil est à au moins ~31.4~ m environ.**

4.
   a. On note ~L~ la lampe, ~M~ l'œil du marin et ~H~ le point où $[LM]$ touche la mer. Le schéma n'est pas à l'échelle.

      ```figure
      fenetre: -5.2 ; 3.6 ; 3.2 ; 5.8
      taille: moyenne
      description: Un arc de cercle représente la mer. La lampe L est au-dessus de la mer à gauche, l'œil M est au-dessus de la mer à droite. Le segment [LM] touche l'arc en un seul point, H, situé entre L et M.
      ---
      O = point(0, 0, visible=faux)
      arc(O, rayon=5, debut=55, fin=138, couleur="bleu", epaisseur=2)
      L = point(-4, 5, etiquette="haut")
      M = point(2, 5, etiquette="haut")
      H = point(0, 5, etiquette="haut")
      segment(L, M, couleur="orange", epaisseur=2)
      segment(L, point(-3.123, 3.904, visible=faux), couleur="gris", epaisseur=3)
      segment(M, point(1.857, 4.642, visible=faux), couleur="gris", epaisseur=3)
      texte(-4.3, 4.1, "64 m")
      texte(2.75, 4.95, "4 m")
      ```

      Vu de la lampe, le point ~H~ est à l'horizon. Vu du marin aussi. Donc :

      $$\begin{align*} LM &= LH+HM \\ &= D(64)+D(4) \\ &= 3.57\times8+3.57\times2 \\ &= 35.7 \end{align*}$$

      **La lampe est visible jusqu'à ~35.7~ km environ.**

   b. $D(68)=3.57\sqrt{68}$, soit $D(68)\approx29.4$. **Le résultat est différent.** Cette personne a remplacé $\sqrt{64}+\sqrt{4}$ par $\sqrt{64+4}$. Or le premier nombre vaut ~8+2=10~ et le second environ ~8.2~. **En général, $\sqrt{a}+\sqrt{b}$ n'est pas égal à $\sqrt{a+b}$.**

5.
   a. L'avion est à $10\,000$ m et la station à $400\,000$ m.

      - Avion, modèle : $3.57\sqrt{10\,000}=357$.
      - Avion, formule exacte : $MH^2=127\,420+100$, donc $MH=\sqrt{127\,520}$ et $MH\approx357$.
      - Station, modèle : $3.57\sqrt{400\,000}\approx2\,258$.
      - Station, formule exacte : $MH^2=5\,096\,800+160\,000$, donc $MH=\sqrt{5\,256\,800}$ et $MH\approx2\,293$.

      **Pour l'avion, les deux calculs donnent ~357~ km. Pour la station, le modèle donne $2\,258$ km au lieu de $2\,293$ km.**

   b. L'écart est de $2\,293-2\,258=35$ km, et $\dfrac{35}{2\,293}\approx0.015$. **L'écart représente environ ~1.5~ % de la valeur exacte.**
   c. On a négligé ~h^2~ devant $12\,742h$. **Le modèle est bon tant que la hauteur est petite par rapport au rayon de la Terre.** Même pour la station, l'erreur reste faible.
