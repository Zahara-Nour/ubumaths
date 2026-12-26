Le nombre de transistors est multiplié, et non augmenté, d'année en année. Le logarithme transforme ces multiplications en additions : il redresse le nuage.

1. De 1965 à 1975, il y a ~10~ doublements :

   $$64\times2^{10}=64\times1\,024=65\,536$$

   **On retrouve les $65\,000$ composants environ annoncés par Moore.**

2.
   a. La calculatrice donne **$y=881.4x-7\,587.8$** et **$r\approx0.652$**.
   b. En 1971, ~x=1~ :

      $$881.4\times1-7\,587.8=-6\,706.4$$

      La droite donne environ $-6\,706$ milliers de transistors : un nombre négatif, c'est absurde. De plus, le nuage n'a pas la forme d'une droite : il reste presque plat, puis monte brusquement. **Ce modèle ne convient pas.**

3.
   a. On obtient :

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

   b. La somme des ~x~ est ~139~ et celle des ~z~ est ~51.17~ :

      $$\dfrac{139}{9}\approx15.44$$

      $$\dfrac{51.17}{9}\approx5.69$$

      **Le point moyen a pour coordonnées $(15.44\,;5.69)$ environ.**
   c. La calculatrice donne **$z=0.325x+0.664$** et **$r\approx0.997$**.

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

      **Les points sont presque alignés : une droite résume bien le nuage $(x\,;z)$.** La valeur de ~r~, proche de ~1~, va dans le même sens. Elle ne prouve pas que le modèle restera valable plus tard.

4.
   a. On a $\ln(y)=0.325x+0.664$, donc :

      $$\begin{align*} y &= e^{0.325x+0.664} \\ &= e^{0.664}\times e^{0.325x} \end{align*}$$

      Or $e^{0.664}\approx1.94$, donc **$y\approx1.94\,e^{0.325x}$**.
   b. Quand ~x~ augmente de ~1~, ~y~ est multiplié par $e^{0.325}\approx1.384$. **Le nombre de transistors augmente d'environ ~38~ % par an.**
   c. On cherche la durée ~T~ telle que $e^{0.325T}=2$ :

      $$T=\dfrac{\ln(2)}{0.325}\approx2.13$$

      **Le nombre de transistors double tous les ~2.13~ ans environ.** C'est proche des deux ans annoncés en 1975, et loin du doublement annuel de 1965.

5.
   a. En 2010, ~x=40~ :

      $$z=0.325\times40+0.664=13.664$$

      $$y=e^{13.664}\approx859\,000$$

      **Le modèle prévoit environ $859\,000$ milliers, soit ~0.86~ milliard de transistors.** Le processeur réel en a ~1.17~ milliard. L'ordre de grandeur est bon. C'est pourtant une extrapolation : les données s'arrêtent en 2000.
   b. En 2024, ~x=54~ :

      $$z=0.325\times54+0.664=18.214$$

      $$y=e^{18.214}\approx81\,300\,000$$

      **Le modèle prévoit environ ~81~ milliards de transistors**, presque trois fois plus que la puce M4. Pour ~28~ milliards, soit $28\,000\,000$ milliers :

      $$x=\dfrac{\ln(28\,000\,000)-0.664}{0.325}\approx50.7$$

      Le modèle atteignait ce nombre vers la fin de 2020. **La puce de 2024 a donc environ ~3.3~ ans de retard sur le modèle**, car $54-50.7=3.3$. Il faut rester prudent : on compare des puces de tailles et d'usages différents.

6.
   a. Chaque transistor occupe au moins ~1~ nm². **La puce en porte au plus $10^{14}$, soit $10^{11}$ milliers.**
   b. On résout $0.325x+0.664=\ln(10^{11})$ :

      $$x=\dfrac{\ln(10^{11})-0.664}{0.325}\approx75.9$$

      **Le modèle atteint la limite vers 2046**, car $1970+75.9\approx2046$. Le doublement ne peut donc pas durer toujours. **La « loi » de Moore est une régularité observée, pas une loi de la nature.**
