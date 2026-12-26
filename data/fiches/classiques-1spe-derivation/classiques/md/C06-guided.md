Comment calculer $\sqrt{1.02}$ de tête, et avec quelle précision ? Près d'un point, une courbe est très proche de sa tangente : pour ~h~ proche de ~0~, on remplace donc ~f(a+h)~ par ~f(a)+f'(a)h~.

1. Une formule pour les racines carrées. On pose $f(x)=\sqrt{x}$ pour ~x>0~.
   a. Calculer ~f(1)~ et ~f'(1)~.
   b. En déduire que, pour ~h~ proche de ~0~, $\sqrt{1+h}\approx1+\dfrac{h}{2}$.
   c. Sans calculatrice, donner une valeur approchée de $\sqrt{1.02}$ et de $\sqrt{0.98}$.
2. L'erreur commise. Soit ~h>=0~. On pose $d=1+\dfrac{h}{2}-\sqrt{1+h}$ : c'est l'erreur commise en utilisant la formule.
   a. Développer $\left(1+\dfrac{h}{2}\right)^2$. En déduire que $1+\dfrac{h}{2}\geqslant\sqrt{1+h}$.
   b. En multipliant et en divisant ~d~ par $1+\dfrac{h}{2}+\sqrt{1+h}$, montrer que :

      $$d=\dfrac{h^2}{4\left(1+\frac{h}{2}+\sqrt{1+h}\right)}$$

   c. Justifier que $1+\dfrac{h}{2}+\sqrt{1+h}\geqslant2$. En déduire que $0\leqslant d\leqslant\dfrac{h^2}{8}$.
   d. Majorer l'erreur commise à la question 1) c) sur $\sqrt{1.02}$.
3. Loin de ~1~.
   a. Montrer que $\sqrt{50}=7\sqrt{1+\dfrac{1}{49}}$. En déduire une valeur approchée de $\sqrt{50}$ et majorer l'erreur commise.
   b. En remarquant que ~26=25*1.04~, donner de même une valeur approchée de $\sqrt{26}$ et majorer l'erreur commise.
   c. Que donne la formule de la question 1) b) pour ~h=3~ ? Comparer à la valeur exacte et expliquer.
4. Deux autres formules.
   a. En utilisant la fonction ~g~ définie par ~g(x)=x^3~, montrer que, pour ~h~ proche de ~0~, $(1+h)^3\approx1+3h$.
   b. De la même façon, trouver une formule approchée pour $\dfrac{1}{1+h}$. En déduire une valeur approchée de $\dfrac{1}{1.02}$.
   c. Calculer les écarts $(1+h)^3-(1+3h)$ et $\dfrac{1}{1+h}-(1-h)$. Pourquoi sont-ils très petits quand ~h~ est proche de ~0~ ?
5. Des pourcentages.
   a. Un prix augmente trois fois de suite de ~1~ %. Donner de tête une valeur approchée de la hausse totale, puis sa valeur exacte.
   b. Un loyer augmente deux années de suite du même taux ~t~, et la hausse totale est de ~4~ %. Donner de tête une valeur approchée de ~t~, puis sa valeur exacte et son arrondi à ~0.01~ % près.
