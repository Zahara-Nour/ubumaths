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

1. Find the least squares line of ~y~ on ~x~ (gradient to four decimal places, intercept to one decimal place) and ~r~ (to two decimal places). Matthews calculates that, without any link between ~x~ and ~y~, chance would give such a strong correlation less than once in a hundred times. Has it been proved that storks deliver babies?
2. Test this model in two ways: compare the predicted and real births for the Netherlands and for Italy; then recalculate ~r~ (to two decimal places) without Poland and Turkey. Is it honest to remove these two points?
3. What part does the area play? Support the answer with two correlation coefficients, calculated to two decimal places for the ~17~ countries.
4. To correct the effect of the area, we give everything per $1\,000$ km². Calculate the number of pairs (to one decimal place) and the births, in thousands (to two decimal places), per $1\,000$ km² in the Netherlands and in Poland. A spreadsheet calculates these two quotients for the ~17~ countries and finds $r\approx-0.25$ between them. Can we conclude that storks prevent births?
5. For each correlation, suggest an explanation that is not a cause-and-effect link between the two quantities: ice cream sales and drownings; shoe size and reading speed in primary school; the number of firefighters sent and the damage caused by the fire. What would be needed to establish a cause-and-effect link?
