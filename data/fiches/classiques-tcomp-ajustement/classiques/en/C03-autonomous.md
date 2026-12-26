In the 1930s and 1940s, the American linguist George Zipf ranks the words of a text, from the most frequent to the least frequent. The number of times a word occurs seems to be roughly inversely proportional to its rank. Let us test this idea on the French text of "Twenty Thousand Leagues Under the Seas", by Jules Verne (Project Gutenberg, no. 5097).

A program counted $148\,917$ words, of which $14\,639$ are different. It splits words at apostrophes and hyphens: "l'eau" (the water) counts as "l" and "eau". Here are eight of these words. The calculator gives the least squares lines and the correlation coefficients ~r~.

| Rank $x$ | Word | Occurrences $y$ |
| --- | --- | --- |
| $10$ | un (a) | $1\,822$ |
| $20$ | nous (we) | $1\,104$ |
| $50$ | sa (his, her) | $445$ |
| $100$ | très (very) | $178$ |
| $200$ | déjà (already) | $78$ |
| $500$ | mots (words) | $29$ |
| $1\,000$ | compagnie (company) | $14$ |
| $2\,000$ | existent (exist) | $7$ |

1. We assume that $y=\dfrac{C}{x^s}$, where ~C~ and ~s~ are two strictly positive numbers and where $x^s$ means $e^{s\ln(x)}$. Show that the points $(\ln(x)\,;\ln(y))$ then lie on a line. Which gradient corresponds to Zipf's idea?
2. Let $t=\ln(x)$ and $z=\ln(y)$. Calculate these values to two decimal places. Find the least squares line of ~z~ on ~t~ (gradient to three decimal places, intercept to two decimal places) and ~r~ (to three decimal places). Are the data compatible with Zipf's idea?
3. From now on, we use the model $z=-1.086t+10.17$. Show that $y\approx\dfrac{26\,100}{x^{1.086}}$. What happens to the number of occurrences when the rank is multiplied by ~2~?
4. Calculate the predictions of this formula at ranks ~1~, ~300~ and $5\,000$. The real numbers are $6\,316$ ("de", of), ~49~ ("appareil", device) and ~3~. Where is the model good? Where is it poor?
5. Using $z=-1.086t+10.17$, find the rank at which the model predicts a single occurrence. Compare it with the number of different words in the novel, knowing that $7\,212$ words occur only once in it.
