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

1. The 1965 prediction. Moore predicts $65\,000$ components in 1975. Find this order of magnitude again: start from ~64~ components in 1965 and double this number every year.
2. A straight line?
   a. With a calculator, find the equation of the least squares line of ~y~ on ~x~ (coefficients to one decimal place), then ~r~ to three decimal places.
   b. How many transistors does this line give for 1971? Is this model suitable? Use the shape of the scatter plot as well.
3. A change of variable. Let $z=\ln(y)$.
   a. Calculate the nine values of ~z~, rounded to two decimal places.
   b. With these values, calculate the coordinates of the mean point of the scatter plot of $(x\,;z)$, to two decimal places.
   c. Find the equation of the least squares line of ~z~ on ~x~, then ~r~ (values to three decimal places). Draw the scatter plot of $(x\,;z)$ and this line. Comment.
4. Back to the transistors. From now on, we use the model $z=0.325x+0.664$.
   a. Show that $y\approx1.94\,e^{0.325x}$.
   b. By what number does this model multiply the number of transistors every year? Express this as a percentage.
   c. After how many years does the number of transistors double? Compare with Moore's two statements.
5. Going further in time. For each year, first calculate ~z~, without rounding it.
   a. How many transistors does the model predict in 2010? An Intel processor from 2010 has ~1.17~ billion. Compare.
   b. How many does it predict in 2024? Apple's M4 chip (2024) has ~28~ billion. In which year did the model reach this number? Conclude with caution.
6. How far? A chip of ~1~ cm² has an area of $10^{14}$ nm². A transistor smaller than ~1~ nm² would be only a few atoms wide: we accept that this is impossible.
   a. What is the greatest number of transistors that can be placed on this chip? Write this number in thousands.
   b. Around which year does the model reach this limit? Is Moore's "law" a law of nature?
