Dans les années 1930 et 1940, le linguiste américain George Zipf classe les mots d'un texte, du plus fréquent au moins fréquent. Le nombre d'apparitions d'un mot semble à peu près inversement proportionnel à son rang. Mettons cette idée à l'épreuve sur « Vingt mille lieues sous les mers », de Jules Verne (projet Gutenberg, n° 5097).

Un programme a compté $148\,917$ mots, dont $14\,639$ différents. Il coupe aux apostrophes et aux traits d'union : « l'eau » compte pour « l » et « eau ». Voici huit de ces mots. La calculatrice donne les droites des moindres carrés et les coefficients de corrélation ~r~.

| Rang $x$ | Mot | Apparitions $y$ |
| --- | --- | --- |
| $10$ | un | $1\,822$ |
| $20$ | nous | $1\,104$ |
| $50$ | sa | $445$ |
| $100$ | très | $178$ |
| $200$ | déjà | $78$ |
| $500$ | mots | $29$ |
| $1\,000$ | compagnie | $14$ |
| $2\,000$ | existent | $7$ |

1. On suppose que $y=\dfrac{C}{x^s}$, où ~C~ et ~s~ sont deux nombres strictement positifs et où $x^s$ désigne $e^{s\ln(x)}$. Montrer que les points $(\ln(x)\,;\ln(y))$ sont alors alignés. Quelle pente correspond à l'idée de Zipf ?
2. On pose $t=\ln(x)$ et $z=\ln(y)$. Calculer ces valeurs au centième. Déterminer la droite des moindres carrés de ~z~ en ~t~ (pente au millième, ordonnée à l'origine au centième) et ~r~ (au millième). Les données sont-elles compatibles avec l'idée de Zipf ?
3. Dans la suite, on utilise le modèle $z=-1.086t+10.17$. Montrer que $y\approx\dfrac{26\,100}{x^{1.086}}$. Que devient le nombre d'apparitions quand le rang est multiplié par ~2~ ?
4. Calculer les prévisions de cette formule aux rangs ~1~, ~300~ et $5\,000$. Les nombres réels sont $6\,316$ (« de »), ~49~ (« appareil ») et ~3~. Où le modèle est-il bon ? Où est-il mauvais ?
5. À partir de $z=-1.086t+10.17$, déterminer le rang où le modèle prévoit une seule apparition. Le comparer avec le nombre de mots différents du roman, sachant que $7\,212$ mots n'y apparaissent qu'une fois.
