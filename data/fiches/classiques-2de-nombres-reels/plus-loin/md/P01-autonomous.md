On peut approcher $\sqrt{2}$ par le nombre décimal ~1.41~, c'est-à-dire par la fraction $\dfrac{141}{100}$. Existe-t-il une fraction plus précise, avec un dénominateur plus petit ? Les **fractions continues** permettent d'en trouver. On obtient aussi une preuve que $\sqrt{2}$ est irrationnel.

**Une écriture nouvelle : la fraction continue**

La **partie entière** d'un nombre positif est le plus grand entier inférieur ou égal à ce nombre. Par exemple, la partie entière de ~2.31~ est ~2~. On part d'un nombre strictement positif et on applique le procédé suivant.

- On écrit le nombre comme la somme de sa partie entière et d'un **reste**. Ce reste est positif ou nul, et strictement inférieur à ~1~.
- Si le reste est nul, on s'arrête.
- Sinon, on calcule l'inverse du reste et on recommence avec ce nouveau nombre.

**Exemple.** On part de $\dfrac{30}{13}\approx2.31$.

$$\begin{align*} \dfrac{30}{13} &= 2+\dfrac{4}{13} \\ \dfrac{13}{4} &= 3+\dfrac{1}{4} \\ 4 &= 4+0 \end{align*}$$

Sur chaque ligne, on part de l'inverse du reste précédent. Le dernier reste est nul : le procédé s'arrête. Comme $\dfrac{4}{13}$ est l'inverse de $\dfrac{13}{4}$, on peut remplacer $\dfrac{4}{13}$ par ~1~ divisé par $3+\dfrac{1}{4}$ :

$$\dfrac{30}{13}=2+\dfrac{1}{3+\dfrac{1}{4}}$$

C'est la **fraction continue** de $\dfrac{30}{13}$. On la note $(2\,;3\,;4)$ : ce sont les parties entières successives.

**Dans l'autre sens.** Pour retrouver le nombre à partir de $(2\,;3\,;4)$, on commence par la fin. On calcule $3+\dfrac{1}{4}$, puis on ajoute ~2~ à l'inverse du résultat :

$$\begin{align*} 3+\dfrac{1}{4} &= \dfrac{13}{4} \\ 2+\dfrac{4}{13} &= \dfrac{30}{13} \end{align*}$$

1. Appliquer le procédé à $\sqrt{2}$. On pourra calculer le produit de $\sqrt{2}-1$ et de $\sqrt{2}+1$. Démontrer que le procédé s'arrête pour toute fraction $\dfrac{a}{b}$, où ~a~ et ~b~ sont des entiers strictement positifs. On pourra comparer les dénominateurs successifs. En déduire que $\sqrt{2}$ est irrationnel.
2. On garde seulement le premier entier de la fraction continue de $\sqrt{2}$, puis les deux premiers, puis les trois premiers, et ainsi de suite. On obtient une liste de fractions, qui commence par $\dfrac{1}{1}$.
   a. Démontrer que la fraction qui suit $\dfrac{p}{q}$ dans la liste est $\dfrac{p+2q}{p+q}$. Calculer les six premières fractions.
   b. Démontrer que, pour toute fraction $\dfrac{p}{q}$ de la liste, la distance entre $\dfrac{p}{q}$ et $\sqrt{2}$ est strictement inférieure à $\dfrac{1}{2q^2}$. On pourra étudier le nombre ~p^2-2q^2~. La sixième fraction est-elle plus précise que $\dfrac{141}{100}$ ?
3. Reprendre la même étude pour $\sqrt{5}$ : trouver sa fraction continue, puis la règle qui donne la fraction suivante à partir de $\dfrac{p}{q}$, et les quatre premières fractions. Calculer ~p^2-5q^2~ pour la quatrième. Est-elle plus petite ou plus grande que $\sqrt{5}$ ?
4. On donne $\pi\approx3.14159265$. Avec la calculatrice, trouver les quatre premiers entiers de la fraction continue de $\pi$, puis les quatre fractions obtenues en la coupant. Vérifier que la quatrième donne $\pi$ à moins de $10^{-6}$ près.
