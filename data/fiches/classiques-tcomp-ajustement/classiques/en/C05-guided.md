In 2000, the statistician Robert Matthews publishes an article with a mocking title: "Storks Deliver Babies" (in the journal Teaching Statistics). Here are his data for ~17~ European countries: the area ~s~ in thousands of km², the number ~x~ of pairs of storks and the number ~y~ of births per year, in thousands. The calculator gives the least squares lines and the correlation coefficients ~r~.

| Country | Area $s$ | Pairs $x$ | Births $y$ |
| --- | --- | --- | --- |
| Albania | $29$ | $100$ | $83$ |
| Austria | $84$ | $300$ | $87$ |
| Belgium | $31$ | $1$ | $118$ |
| Bulgaria | $111$ | $5\,000$ | $117$ |
| Denmark | $43$ | $9$ | $59$ |
| France | $544$ | $140$ | $774$ |
| Germany | $357$ | $3\,300$ | $901$ |
| Greece | $132$ | $2\,500$ | $106$ |
| Netherlands | $42$ | $4$ | $188$ |
| Hungary | $93$ | $5\,000$ | $124$ |
| Italy | $301$ | $5$ | $551$ |
| Poland | $313$ | $30\,000$ | $610$ |
| Portugal | $92$ | $1\,500$ | $120$ |
| Romania | $238$ | $5\,000$ | $367$ |
| Spain | $505$ | $8\,000$ | $439$ |
| Switzerland | $41$ | $150$ | $82$ |
| Turkey | $779$ | $25\,000$ | $1\,576$ |

```nuage
titre: Storks and births in 17 countries
nom x: pairs of storks
nom y: births (thousands)
x: 100 ; 300 ; 1 ; 5000 ; 9 ; 140 ; 3300 ; 2500 ; 4 ; 5000 ; 5 ; 30000 ; 1500 ; 5000 ; 8000 ; 150 ; 25000
y: 83 ; 87 ; 118 ; 117 ; 59 ; 774 ; 901 ; 106 ; 188 ; 124 ; 551 ; 610 ; 120 ; 367 ; 439 ; 82 ; 1576
description: 17 points. Fifteen are on the left, two are far to the right.
```

1. A correlation.
   a. With a calculator, find the least squares line of ~y~ on ~x~ (gradient to four decimal places, intercept to one decimal place), then ~r~ to two decimal places.
   b. Matthews calculates that, without any link between ~x~ and ~y~, chance would give such a strong correlation less than once in a hundred times. Has it been proved that storks deliver babies?
2. Taking the line at its word. We use $y=0.0288x+225$.
   a. According to this line, how many more births correspond to $1\,000$ more pairs of storks? How many births would a country without storks have?
   b. Calculate the predicted births for the Netherlands and for Italy. Compare with the table. What do you think of this model?
3. Two points carry a lot of weight.
   a. We remove Poland and Turkey. Find the new gradient (to four decimal places) and the new ~r~ (to two decimal places). Comment.
   b. Are we allowed to remove points because they are inconvenient?
4. The hidden factor. We go back to the ~17~ countries.
   a. Find, to two decimal places, the correlation coefficient between ~s~ and ~y~, then between ~s~ and ~x~.
   b. Explain how the area can create a link between storks and births.
5. Correcting the effect of the area. We give everything per $1\,000$ km².
   a. Copy and complete this table, which gives the numbers per $1\,000$ km² (pairs to one decimal place, births to two decimal places).

      | Country | Pairs | Births (thousands) |
      | --- | --- | --- |
      | Netherlands | … | … |
      | Hungary | … | … |
      | Poland | … | … |
      | Turkey | … | … |

   b. A spreadsheet calculates these two quotients for the ~17~ countries and finds $r\approx-0.25$ between them. Can we conclude that storks prevent births?
6. Your turn to investigate.
   a. For each correlation, suggest an explanation that is not a cause-and-effect link between the two quantities: ice cream sales and drownings; shoe size and reading speed in primary school; the number of firefighters sent and the damage caused by the fire.
   b. What would be needed to establish a cause-and-effect link?
