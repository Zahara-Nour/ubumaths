In 1965, Gordon Moore, who would later co-found Intel, notices that the number of components on a chip doubles roughly every year. In 1975, he corrects this: it doubles every two years. What do the data say?

The table gives the number ~y~ of transistors, in **thousands**, in nine Intel processors (source: Wikipedia, "Transistor count"). We write ~x~ for the number of years since 1970. The calculator gives the least squares lines and the correlation coefficients ~r~.

| Year | $x$ | $y$ (thousands) |
| --- | --- | --- |
| 1971 | $1$ | $2.25$ |
| 1974 | $4$ | $6$ |
| 1978 | $8$ | $29$ |
| 1982 | $12$ | $134$ |
| 1985 | $15$ | $275$ |
| 1989 | $19$ | $1\,180$ |
| 1993 | $23$ | $3\,100$ |
| 1997 | $27$ | $7\,500$ |
| 2000 | $30$ | $42\,000$ |

```nuage
titre: Transistors in Intel processors
nom x: years since 1970
nom y: thousands of transistors
x: 1 ; 4 ; 8 ; 12 ; 15 ; 19 ; 23 ; 27 ; 30
y: 2.25 ; 6 ; 29 ; 134 ; 275 ; 1180 ; 3100 ; 7500 ; 42000
description: Nine points. The first eight stay near the horizontal axis, the last one is very high.
```

1. Find the least squares line of ~y~ on ~x~ (coefficients to one decimal place) and ~r~ (to three decimal places). Is this model suitable? Give two reasons.
2. Let $z=\ln(y)$. Calculate the values of ~z~ to two decimal places. Find the least squares line of ~z~ on ~x~ and ~r~, to three decimal places. Why is this model better?
3. From now on, we use the model $z=0.325x+0.664$. Express ~y~ in terms of ~x~. By what percentage does the number of transistors increase every year? In how many years does it double? Compare with Moore's two statements.
4. Calculate the predictions of the model for 2010 and for 2024. Compare them with an Intel processor from 2010 (~1.17~ billion transistors) and with Apple's M4 chip from 2024 (~28~ billion). How many years behind the model is the 2024 chip?
5. A chip of ~1~ cm² has an area of $10^{14}$ nm². A transistor smaller than ~1~ nm² would be only a few atoms wide: we accept that this is impossible. Around which year does the model reach this limit? Conclude.
