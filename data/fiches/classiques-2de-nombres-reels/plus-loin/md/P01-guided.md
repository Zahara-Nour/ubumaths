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

1. S'entraîner, puis comprendre.
   a. Appliquer le procédé à $\dfrac{43}{19}$ et donner sa fraction continue.
   b. Quel nombre a pour fraction continue $(1\,;2\,;2)$ ?
   c. Soit $\dfrac{a}{b}$ une fraction, où ~a~ et ~b~ sont des entiers strictement positifs. On écrit la division euclidienne de ~a~ par ~b~ : ~a=bn+r~, avec ~0<=r<b~. Exprimer le reste du procédé en fonction de ~r~ et ~b~. Si ce reste n'est pas nul, quel est le dénominateur de la fraction suivante ? Le comparer à ~b~.
   d. En déduire que le procédé s'arrête pour toute fraction d'entiers strictement positifs.
2. Le procédé appliqué à $\sqrt{2}$.
   a. Justifier que $1<\sqrt{2}<2$. Quels sont la partie entière et le reste de $\sqrt{2}$ ?
   b. Calculer $(\sqrt{2}-1)(\sqrt{2}+1)$. En déduire l'inverse de $\sqrt{2}-1$.
   c. Quels sont la partie entière et le reste de $1+\sqrt{2}$ ? Que se passe-t-il ensuite ? Écrire le début de la fraction continue de $\sqrt{2}$.
   d. On suppose que $\sqrt{2}$ est un nombre rationnel. Trouver une contradiction et conclure.
3. Couper la fraction. On garde seulement le premier entier de la fraction continue de $\sqrt{2}$, puis les deux premiers, puis les trois premiers, et ainsi de suite. On obtient une liste de fractions, qui commence par $\dfrac{1}{1}$.
   a. Calculer la deuxième et la troisième fraction de la liste.
   b. Soit $\dfrac{p}{q}$ une fraction de la liste. Expliquer pourquoi la suivante est égale à ~1~ plus l'inverse de $1+\dfrac{p}{q}$.
   c. Montrer que la suivante est $\dfrac{p+2q}{p+q}$. Calculer les fractions de la liste jusqu'à la sixième.
4. Trop petite ou trop grande ?
   a. Calculer ~p^2-2q^2~ pour les quatre premières fractions $\dfrac{p}{q}$ de la liste. Que remarque-t-on ?
   b. Développer et réduire ~(p+2q)^2-2(p+q)^2~, puis comparer le résultat à ~p^2-2q^2~.
   c. En déduire les valeurs que prend ~p^2-2q^2~ dans toute la liste. Expliquer pourquoi les fractions sont tour à tour plus petites et plus grandes que $\sqrt{2}$.
5. La précision. Soit $\dfrac{p}{q}$ une fraction de la liste. L'**erreur** est la distance entre $\dfrac{p}{q}$ et $\sqrt{2}$.
   a. Montrer que $\left(\dfrac{p}{q}-\sqrt{2}\right)\left(\dfrac{p}{q}+\sqrt{2}\right)=\dfrac{p^2-2q^2}{q^2}$.
   b. Justifier que $\dfrac{p}{q}+\sqrt{2}>2$. En déduire que l'erreur est strictement inférieure à $\dfrac{1}{2q^2}$.
   c. Que garantit ce résultat pour la sixième fraction ? Avec la calculatrice, comparer son erreur à celle de $\dfrac{141}{100}$.
   d. Une feuille A4 mesure ~210~ mm sur ~297~ mm. Calculer le quotient de sa longueur par sa largeur, sous la forme d'une fraction irréductible. Que remarque-t-on ?
6. Avec Python. On cherche la première fraction de la liste pour laquelle $\dfrac{1}{2q^2}$ est strictement inférieur à un nombre donné, appelé `seuil`.
   a. Compléter la fonction.

      ```python
      def approche(seuil):
          p = 1
          q = 1
          while .........:
              nouveau_p = .........
              nouveau_q = .........
              p = nouveau_p
              q = nouveau_q
          return p, q
      ```

   b. Quelle fraction obtient-on avec `approche(10**(-6))` ?
   c. L'erreur de la fraction précédente est-elle inférieure à $10^{-6}$ ?
