Le nombre de transistors est multiplié, et non augmenté, d'année en année. Le logarithme transforme ces multiplications en additions : il redresse le nuage.

1. La calculatrice donne **$y=881.4x-7\,587.8$** et **$r\approx0.652$**. Deux raisons de rejeter ce modèle :
   - pour 1971 (~x=1~), il donne $881.4-7\,587.8=-6\,706.4$, un nombre négatif de transistors ;
   - le nuage n'a pas la forme d'une droite : il reste presque plat, puis monte brusquement.

2. On obtient :

   | $x$ | $y$ | $z$ |
   | --- | --- | --- |
   | $1$ | $2.25$ | $0.81$ |
   | $4$ | $6$ | $1.79$ |
   | $8$ | $29$ | $3.37$ |
   | $12$ | $134$ | $4.90$ |
   | $15$ | $275$ | $5.62$ |
   | $19$ | $1\,180$ | $7.07$ |
   | $23$ | $3\,100$ | $8.04$ |
   | $27$ | $7\,500$ | $8.92$ |
   | $30$ | $42\,000$ | $10.65$ |

   La calculatrice donne **$z=0.325x+0.664$** et **$r\approx0.997$**.

   ```nuage
   titre: Nuage (x ; z) et sa droite
   nom x: x
   nom y: z
   x: 1 ; 4 ; 8 ; 12 ; 15 ; 19 ; 23 ; 27 ; 30
   y: 2.25 ; 6 ; 29 ; 134 ; 275 ; 1180 ; 3100 ; 7500 ; 42000
   ajustement: z = ln(y)
   nuage: z
   indicateurs: r
   description: Les neuf points sont presque alignés le long de la droite croissante.
   ```

   **Les points $(x\,;z)$ sont presque alignés : ce modèle est préférable.** De plus, $y=e^z$ est toujours positif. La valeur de ~r~, proche de ~1~, ne prouve pas que le modèle restera valable plus tard.

3. On a $\ln(y)=0.325x+0.664$, donc :

   $$\begin{align*} y &= e^{0.664}\times e^{0.325x} \\ &\approx 1.94\,e^{0.325x} \end{align*}$$

   Chaque année, ~y~ est multiplié par $e^{0.325}\approx1.384$ : **une hausse d'environ ~38~ % par an**. La durée ~T~ de doublement vérifie $e^{0.325T}=2$ :

   $$T=\dfrac{\ln(2)}{0.325}\approx2.13$$

   **Le nombre de transistors double tous les ~2.13~ ans environ.** C'est proche des deux ans annoncés en 1975, et loin du doublement annuel de 1965.

4. En 2010, ~x=40~ et $z=13.664$ :

   $$y=e^{13.664}\approx859\,000$$

   **Le modèle prévoit environ ~0.86~ milliard de transistors.** Le processeur réel en a ~1.17~ milliard : l'ordre de grandeur est bon.

   En 2024, ~x=54~ et $z=18.214$ :

   $$y=e^{18.214}\approx81\,300\,000$$

   **Le modèle prévoit environ ~81~ milliards de transistors**, presque trois fois plus que la puce M4. Il atteignait ~28~ milliards, soit $28\,000\,000$ milliers, pour :

   $$x=\dfrac{\ln(28\,000\,000)-0.664}{0.325}\approx50.7$$

   Or $54-50.7=3.3$. **La puce de 2024 a environ ~3.3~ ans de retard sur le modèle.** Ces deux prévisions sont des extrapolations, et l'on compare des puces de tailles et d'usages différents : il faut rester prudent.

5. La puce porte au plus $10^{14}$ transistors, soit $10^{11}$ milliers. On résout $0.325x+0.664=\ln(10^{11})$ :

   $$x=\dfrac{\ln(10^{11})-0.664}{0.325}\approx75.9$$

   **Le modèle atteint la limite vers 2046.** Le doublement ne peut donc pas durer toujours. **La « loi » de Moore est une régularité observée, pas une loi de la nature.**
