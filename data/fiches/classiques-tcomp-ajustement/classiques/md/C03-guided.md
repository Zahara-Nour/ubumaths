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

```nuage
titre: Apparitions selon le rang
nom x: rang x
nom y: apparitions y
x: 10 ; 20 ; 50 ; 100 ; 200 ; 500 ; 1000 ; 2000
y: 1822 ; 1104 ; 445 ; 178 ; 78 ; 29 ; 14 ; 7
description: Huit points. Ils sont serrés contre l'axe vertical, puis contre l'axe horizontal.
```

1. Premier regard.
   a. Calculer les huit produits $x\times y$. Ce résultat va-t-il dans le sens de Zipf ?
   b. Pourquoi le nuage $(x\,;y)$ est-il difficile à lire ?
2. Ce que prévoit la théorie. Ici, ~C~ et ~s~ sont deux nombres strictement positifs.
   a. On suppose que $y=\dfrac{C}{x}$. Exprimer $\ln(y)$ en fonction de $\ln(x)$. Que dire alors des points $(\ln(x)\,;\ln(y))$ ?
   b. Plus généralement, on suppose que $y=\dfrac{C}{x^s}$, où $x^s$ désigne $e^{s\ln(x)}$. Même question.
3. L'épreuve des données. On pose $t=\ln(x)$ et $z=\ln(y)$.
   a. Calculer les huit valeurs de ~t~ et de ~z~, arrondies au centième.
   b. Avec ces valeurs, déterminer la droite des moindres carrés de ~z~ en ~t~ (pente au millième, ordonnée à l'origine au centième), puis ~r~ au millième. Représenter le nuage $(t\,;z)$ et cette droite.
   c. Les données sont-elles compatibles avec l'idée de Zipf ?
4. Une formule. Dans la suite, on utilise le modèle $z=-1.086t+10.17$.
   a. Montrer que $y\approx\dfrac{26\,100}{x^{1.086}}$.
   b. Un mot a un rang deux fois plus grand qu'un autre. Par combien le modèle multiplie-t-il le nombre d'apparitions ?
5. Vérifier. On utilise la formule de la question 4) a).
   a. Calculer le nombre d'apparitions prévu au rang ~300~, puis au rang $5\,000$. Les nombres réels sont ~49~ (le mot « appareil ») et ~3~. Commenter.
   b. Même question au rang ~1~ et au rang ~5~. Les nombres réels sont $6\,316$ (« de ») et $2\,940$ (« à »).
   c. À partir de $z=-1.086t+10.17$, déterminer le rang où le modèle prévoit une seule apparition. Le comparer avec le nombre de mots différents du roman, sachant que $7\,212$ mots n'y apparaissent qu'une fois.
6. À quoi cela sert-il ? Dans ce roman, les ~10~ mots les plus fréquents couvrent ~21~ % du texte, et les ~100~ premiers ~53~ %. Quel conseil donner à une personne qui apprend une langue ? Quelle est la limite de ce conseil ? Pour « Le Tour du monde en quatre-vingts jours », on trouve une pente de ~-1.10~ : que peut-on en penser ?
