On 28 January 1986, the space shuttle Challenger breaks apart ~73~ seconds after its launch. Its seven astronauts die. The cause: a rubber joint in a booster, hardened by the cold, no longer seals properly. The day before, a temperature of about ~-1~ °C was expected at the joints. Engineers had asked not to launch below ~12~ °C; their advice was not followed.

Source: report of the Presidential Commission on the Challenger accident (Rogers Commission), 1986.

What did the ~23~ previous flights say? For each flight, we write ~x~ for the temperature of the joints at launch, in °C, and ~y~ for the number of damaged joints, out of six. A joint is **damaged** if it is eroded or if hot gases have passed through it.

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
description: One point with three damaged joints at 12 °C, points with one or two damaged joints between 14 °C and 24 °C, and points on the zero line, from 19 °C to 27 °C. Several flights may be at the same point.
```

Several flights may give the same point.

Source: S. Dalal, E. Fowlkes and B. Hoadley, "Risk Analysis of the Space Shuttle", Journal of the American Statistical Association, 1989; temperatures converted to °C and rounded.

1. We keep only the seven flights with at least one damaged joint.
   a. With a calculator, find the equation ~y=ax+b~ of the line of best fit (least squares). Round ~a~ to two decimal places and ~b~ to one decimal place.
   b. We take ~y=-0.04x+2.1~. How many damaged joints does this line predict at ~-1~ °C? What does it seem to say about the cold?
2. We go back to all ~23~ flights. Calculate the percentage of flights with at least one damaged joint below ~18~ °C, then at ~19~ °C or above. Round to the nearest whole number. What mistake did we make in question 1)?
3. We draw **Mayer's line** for the ~23~ flights: we split the scatter plot into two groups according to the x-coordinates, and we draw the line through the two mean points. The cold group contains the flights below ~18~ °C, the mild group all the others.
   a. Find the equation ~y=ax+b~ of this line. Round ~a~ to two decimal places and ~b~ to one decimal place.
   b. We take ~y=-0.16x+3.8~. How many damaged joints does this line predict at ~-1~ °C? Compare with question 1) b).
4. The day before the launch, someone says: "The data do not prove that the cold is dangerous, so we can launch."
   a. Give two reasons to be wary of the prediction in question 3) b).
   b. Do these reasons mean that we can launch? Write a reasoned answer.
