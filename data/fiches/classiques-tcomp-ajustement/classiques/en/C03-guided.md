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

```nuage
titre: Occurrences by rank
nom x: rank x
nom y: occurrences y
x: 10 ; 20 ; 50 ; 100 ; 200 ; 500 ; 1000 ; 2000
y: 1822 ; 1104 ; 445 ; 178 ; 78 ; 29 ; 14 ; 7
description: Eight points. They are squeezed against the vertical axis, then against the horizontal axis.
```

1. A first look.
   a. Calculate the eight products $x\times y$. Does this result support Zipf's idea?
   b. Why is the scatter plot of $(x\,;y)$ difficult to read?
2. What the theory predicts. Here, ~C~ and ~s~ are two strictly positive numbers.
   a. We assume that $y=\dfrac{C}{x}$. Express $\ln(y)$ in terms of $\ln(x)$. What can we then say about the points $(\ln(x)\,;\ln(y))$?
   b. More generally, we assume that $y=\dfrac{C}{x^s}$, where $x^s$ means $e^{s\ln(x)}$. Same question.
3. Testing with the data. Let $t=\ln(x)$ and $z=\ln(y)$.
   a. Calculate the eight values of ~t~ and of ~z~, rounded to two decimal places.
   b. With these values, find the least squares line of ~z~ on ~t~ (gradient to three decimal places, intercept to two decimal places), then ~r~ to three decimal places. Draw the scatter plot of $(t\,;z)$ and this line.
   c. Are the data compatible with Zipf's idea?
4. A formula. From now on, we use the model $z=-1.086t+10.17$.
   a. Show that $y\approx\dfrac{26\,100}{x^{1.086}}$.
   b. The rank of one word is twice the rank of another. By what number does the model multiply the number of occurrences?
5. Checking. We use the formula of question 4) a).
   a. Calculate the number of occurrences predicted at rank ~300~, then at rank $5\,000$. The real numbers are ~49~ (the word "appareil", device) and ~3~. Comment.
   b. Same question at rank ~1~ and at rank ~5~. The real numbers are $6\,316$ ("de", of) and $2\,940$ ("à", to).
   c. Using $z=-1.086t+10.17$, find the rank at which the model predicts a single occurrence. Compare it with the number of different words in the novel, knowing that $7\,212$ words occur only once in it.
6. What is it useful for? In this novel, the ~10~ most frequent words cover ~21~% of the text; the first ~100~ cover ~53~%. What advice would you give to someone learning a language? What is the limit of this advice? For "Around the World in Eighty Days", also in French, the gradient is ~-1.10~: what can we think of this?
