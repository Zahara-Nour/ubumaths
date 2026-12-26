On 28 January 1986, the space shuttle Challenger breaks apart ~73~ seconds after its launch. Its seven astronauts die. The cause: a rubber joint in a booster, hardened by the cold, no longer seals properly. The day before, a temperature of about ~-1~ °C was expected at the joints. Engineers had asked not to launch below ~12~ °C; their advice was not followed.

Source: report of the Presidential Commission on the Challenger accident (Rogers Commission), 1986.

What did the ~23~ previous flights say? For each flight, we write ~x~ for the temperature of the joints at launch, in °C, and ~y~ for the number of damaged joints, out of six. A joint is **damaged** if it is eroded or if hot gases have passed through it.

1. Part of the data. First, we look at the seven flights with at least one damaged joint.

   | $x$ (°C) | $y$ (damaged joints) |
   | --- | --- |
   | $12$ | $3$ |
   | $14$ | $1$ |
   | $14$ | $1$ |
   | $17$ | $1$ |
   | $21$ | $1$ |
   | $21$ | $1$ |
   | $24$ | $2$ |

   ```nuage
   titre: The seven flights with a damaged joint
   nom x: temperature (°C)
   nom y: damaged joints
   x: 12 ; 14 ; 14 ; 17 ; 21 ; 21 ; 24
   y: 3 ; 1 ; 1 ; 1 ; 1 ; 1 ; 2
   description: Five visible points for seven flights, because two points are double. The flight at 12 °C has three damaged joints, the flight at 24 °C has two, the others have one.
   ```

   Two flights with the same values give the same point.

   Source: S. Dalal, E. Fowlkes and B. Hoadley, "Risk Analysis of the Space Shuttle", Journal of the American Statistical Association, 1989; temperatures converted to °C and rounded.

   a. Calculate the coordinates of the mean point of the scatter plot. Round to one decimal place.
   b. With a calculator, find the equation ~y=ax+b~ of the line of best fit (least squares). Round ~a~ to two decimal places and ~b~ to one decimal place.
   c. We take ~y=-0.04x+2.1~. How many damaged joints does this line predict at ~-1~ °C? From this result, does the cold seem dangerous?
2. All the data. Here are now all ~23~ flights.

   | Temperature (°C) | Flights | Damaged joints per flight |
   | --- | --- | --- |
   | $12$ | $1$ | $3$ |
   | $14$ | $2$ | $1$ |
   | $17$ | $1$ | $1$ |
   | $19$ | $4$ | $0$ |
   | $20$ | $1$ | $0$ |
   | $21$ | $5$ | $1$ for two flights, $0$ for three |
   | $22$ | $1$ | $0$ |
   | $23$ | $1$ | $0$ |
   | $24$ | $4$ | $2$ for one flight, $0$ for three |
   | $26$ | $2$ | $0$ |
   | $27$ | $1$ | $0$ |

   ```nuage
   titre: The 23 flights
   nom x: temperature (°C)
   nom y: damaged joints
   x: 12 ; 14 ; 14 ; 17 ; 21 ; 21 ; 24 ; 19 ; 19 ; 19 ; 19 ; 20 ; 21 ; 21 ; 21 ; 22 ; 23 ; 24 ; 24 ; 24 ; 26 ; 26 ; 27
   y: 3 ; 1 ; 1 ; 1 ; 1 ; 1 ; 2 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0
   description: Besides the points of the seven flights with a damaged joint, there are points on the zero line, from 19 °C to 27 °C. Several flights may be at the same point.
   ```

   Same source as in question 1).

   a. Sixteen flights had no damaged joint. At what temperatures did they take place?
   b. Calculate the percentage of flights with at least one damaged joint: first below ~18~ °C, then at ~19~ °C or above. Round to the nearest whole number.
   c. Why is it misleading to forget the flights with no damaged joint?
3. A line with all the flights. We use **Mayer's line**: we split the scatter plot into two groups according to the x-coordinates, and we draw the line through the two mean points. Here, the cold group contains the ~4~ flights below ~18~ °C, and the mild group the ~19~ others.
   a. Calculate the exact coordinates of the mean point $G_1$ of the cold group. Then calculate those of the mean point $G_2$ of the mild group, rounded to one decimal place: the sum of its ~19~ temperatures is ~421~.
   b. Find the equation ~y=ax+b~ of the line $(G_1G_2)$. Round ~a~ to two decimal places and ~b~ to one decimal place.
   c. We take ~y=-0.16x+3.8~. How many damaged joints does this line predict at ~-1~ °C? Compare with question 1) c).
4. How far can we trust this line?
   a. What values does the line of question 3) c) give at ~12~ °C and at ~27~ °C? Compare with the table.
   b. Is the prediction at ~-1~ °C an interpolation or an extrapolation? Why should we be wary of it?
   c. The day before the launch, someone says: "The data do not prove that the cold is dangerous, so we can launch." How would you answer?
