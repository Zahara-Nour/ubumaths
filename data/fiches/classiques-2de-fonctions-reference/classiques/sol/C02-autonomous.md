L'idée est d'utiliser le théorème de Pythagore, puis de simplifier la formule : la distance à l'horizon dépend de la racine carrée de la hauteur.

1. Le triangle $OHM$ est rectangle en ~H~, avec $OH=6\,371$ et $OM=6\,371+h$. D'après le théorème de Pythagore :

   $$\begin{align*} MH^2 &= (6\,371+h)^2-6\,371^2 \\ &= 2\times6\,371\times h+h^2 \\ &= 12\,742h+h^2 \end{align*}$$

   **$MH^2=12\,742h+h^2$, avec ~h~ en kilomètres.**

   Pour un œil à ~2~ m, ~h=0.002~ et $MH^2=25.484+0.000004$. Donc $MH=\sqrt{25.484004}$. **L'horizon est à environ ~5.05~ km.** Le terme ~h^2~ est minuscule devant $12\,742h$ : **on peut négliger ~h^2~**.

   On garde $MH^2\approx12\,742h$. Avec ~x~ en mètres, $h=\dfrac{x}{1\,000}$, donc $MH^2\approx12.742x$. Comme $MH$ est positif :

   $$\begin{align*} MH &\approx \sqrt{12.742x} \\ &\approx \sqrt{12.742}\times\sqrt{x} \end{align*}$$

   Or $\sqrt{12.742}\approx3.57$. **La distance à l'horizon est proche de $D(x)=3.57\sqrt{x}$.**

2. On calcule quelques valeurs, puis on trace la courbe.

   | $x$ | $1$ | $4$ | $9$ | $25$ | $100$ |
   | --- | --- | --- | --- | --- | --- |
   | $D(x)$ | $3.57$ | $7.14$ | $10.71$ | $17.85$ | $35.7$ |

   ```courbe
   x: 0 ; 105
   y: 0 ; 40
   grille: 10 ; 5
   axes: x = x (m) ; y = D(x) (km)
   D(x) = 3.57*sqrt(x) sur [0 ; 100]   bleu
   taille: moyenne
   description: Courbe de la fonction D sur l'intervalle [0 ; 100]. Elle part de l'origine, monte vite au début, puis de plus en plus lentement.
   ```

   ~D(x)=50~ équivaut à $\sqrt{x}=\dfrac{50}{3.57}$, donc $x=\left(\dfrac{50}{3.57}\right)^2$, soit $x\approx196$. **Il faut monter à environ ~196~ m pour que l'horizon soit à ~50~ km.**

   ~D(x)>=20~ équivaut à $\sqrt{x}\geqslant\dfrac{20}{3.57}$. Les deux membres sont positifs et la fonction carré est croissante sur $[0\,;+\infty[$. L'inéquation équivaut donc à $x\geqslant\left(\dfrac{20}{3.57}\right)^2$, et $\left(\dfrac{20}{3.57}\right)^2\approx31.4$. **L'horizon est à au moins ~20~ km quand l'œil est à au moins ~31.4~ m environ.**

   Enfin, $\sqrt{4x}=2\sqrt{x}$, donc ~D(4x)=2D(x)~. **Pour voir deux fois plus loin, il faut monter quatre fois plus haut.**

3. On note ~L~ la lampe, ~M~ l'œil du marin et ~H~ le point où $[LM]$ touche la mer. Le schéma n'est pas à l'échelle.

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

   $D(68)=3.57\sqrt{68}$, soit $D(68)\approx29.4$. **La personne a tort** : $\sqrt{64}+\sqrt{4}=10$, alors que $\sqrt{64+4}\approx8.2$. En général, $\sqrt{a}+\sqrt{b}$ n'est pas égal à $\sqrt{a+b}$.

4. L'avion est à $10\,000$ m et la station à $400\,000$ m.

   - Avion, modèle : $3.57\sqrt{10\,000}=357$.
   - Avion, valeur exacte : $MH^2=127\,420+100$, donc $MH=\sqrt{127\,520}$ et $MH\approx357$.
   - Station, modèle : $3.57\sqrt{400\,000}\approx2\,258$.
   - Station, valeur exacte : $MH^2=5\,096\,800+160\,000$, donc $MH=\sqrt{5\,256\,800}$ et $MH\approx2\,293$.

   Pour l'avion, on trouve ~357~ km dans les deux cas. Pour la station, l'écart est de $2\,293-2\,258=35$ km. Comme $\dfrac{35}{2\,293}\approx0.015$, c'est environ ~1.5~ % de la valeur exacte. **Le modèle est bon tant que la hauteur est petite par rapport au rayon de la Terre.** Même pour la station, l'erreur reste faible.
