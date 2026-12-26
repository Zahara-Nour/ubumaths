Si le nombre d'apparitions est inversement proportionnel au rang, les logarithmes doivent donner une droite de pente ~-1~. Il suffit alors de regarder si les points sont alignés.

1. On a $\ln(x^s)=\ln\left(e^{s\ln(x)}\right)=s\ln(x)$, donc :

   $$\ln(y)=\ln(C)-s\ln(x)$$

   **Les points $(\ln(x)\,;\ln(y))$ sont sur une droite de pente ~-s~.** Pour Zipf, ~y~ est inversement proportionnel à ~x~ : $y=\dfrac{C}{x}$, donc ~s=1~. **La pente attendue est ~-1~.**

2. On obtient :

   | $x$ | $y$ | $t=\ln(x)$ | $z=\ln(y)$ |
   | --- | --- | --- | --- |
   | $10$ | $1\,822$ | $2.30$ | $7.51$ |
   | $20$ | $1\,104$ | $3.00$ | $7.01$ |
   | $50$ | $445$ | $3.91$ | $6.10$ |
   | $100$ | $178$ | $4.61$ | $5.18$ |
   | $200$ | $78$ | $5.30$ | $4.36$ |
   | $500$ | $29$ | $6.21$ | $3.37$ |
   | $1\,000$ | $14$ | $6.91$ | $2.64$ |
   | $2\,000$ | $7$ | $7.60$ | $1.95$ |

   La calculatrice donne **$z=-1.086t+10.17$** et **$r\approx-0.999$**. Sur la figure, l'équation affichée est celle de cette droite, avec ~x~ et ~y~ à la place de ~t~ et ~z~.

   ```nuage
   titre: Nuage (t ; z) et sa droite
   nom x: t = ln(x)
   nom y: z = ln(y)
   x: 2.30 ; 3.00 ; 3.91 ; 4.61 ; 5.30 ; 6.21 ; 6.91 ; 7.60
   y: 7.51 ; 7.01 ; 6.10 ; 5.18 ; 4.36 ; 3.37 ; 2.64 ; 1.95
   ajustement: affine
   description: Les huit points sont presque alignés le long de la droite décroissante.
   ```

   Les points sont presque alignés, et la pente est proche de ~-1~. **Les données sont compatibles avec l'idée de Zipf, pour ces huit rangs.** Ce n'est pas une preuve : huit points bien alignés ne disent rien des autres rangs.

3. On a $\ln(y)=-1.086\ln(x)+10.17$, donc :

   $$\begin{align*} y &= e^{10.17}\times e^{-1.086\ln(x)} \\ &= \dfrac{e^{10.17}}{x^{1.086}} \end{align*}$$

   Or $e^{10.17}\approx26\,100$, donc **$y\approx\dfrac{26\,100}{x^{1.086}}$**. Remplacer ~x~ par ~2x~ multiplie ~y~ par :

   $$\dfrac{1}{2^{1.086}}\approx0.47$$

   **Quand le rang double, le nombre d'apparitions est multiplié par ~0.47~ environ**, un peu moins que la moitié.

4. Au rang ~1~, la formule donne $26\,100$. Aux deux autres rangs :

   $$\dfrac{26\,100}{300^{1.086}}\approx53$$

   $$\dfrac{26\,100}{5\,000^{1.086}}\approx2.5$$

   **Le modèle est bon au rang ~300~** (~53~ pour ~49~ apparitions réelles), une interpolation, **et au rang $5\,000$** (~2.5~ pour ~3~), une extrapolation. **Il est mauvais au rang ~1~ :** il prévoit environ quatre fois trop d'apparitions. La loi décrit mal les tout premiers rangs.

5. Une seule apparition signifie ~y=1~, donc ~z=0~. On résout $-1.086t+10.17=0$ :

   $$t=\dfrac{10.17}{1.086}$$

   $$x=e^t\approx11\,700$$

   **Le modèle prévoit une seule apparition vers le rang $11\,700$.** C'est le bon ordre de grandeur : le roman compte $14\,639$ mots différents. Les $7\,212$ mots qui n'apparaissent qu'une fois occupent les rangs $7\,428$ à $14\,639$, et $11\,700$ est parmi eux.
