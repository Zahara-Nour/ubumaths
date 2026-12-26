On exprime la position de l'image en fonction de celle de l'objet, puis on regarde ce qui se passe quand l'objet part très loin et quand il s'approche du foyer.

1.
   a. Soit ~x>50~. La relation donne :

      $$\begin{align*} \dfrac{1}{y} &= \dfrac{1}{50}-\dfrac{1}{x} \\ &= \dfrac{x-50}{50x} \end{align*}$$

      Comme ~x>50~, ce nombre n'est pas nul. On passe à l'inverse : $I(x)=\dfrac{50x}{x-50}$. Ensuite :

      $$\begin{align*} 50+\dfrac{2500}{x-50} &= \dfrac{50(x-50)+2500}{x-50} \\ &= \dfrac{50x}{x-50} \end{align*}$$

      Donc **$I(x)=50+\dfrac{2500}{x-50}$**.
   b. Soit ~a~ et ~b~ deux réels tels que ~50<a<b~. Alors ~0<a-50<b-50~. La fonction inverse est strictement décroissante sur $]0\,;+\infty[$, donc $\dfrac{1}{a-50}>\dfrac{1}{b-50}$. On multiplie par ~2500~, qui est positif, puis on ajoute ~50~ : ~I(a)>I(b)~. **La fonction ~I~ est strictement décroissante sur $]50\,;+\infty[$** : quand l'objet s'éloigne, l'image se rapproche de la lentille.

2.
   a. Quand ~x~ tend vers $+\infty$, ~x-50~ tend vers $+\infty$, donc $\dfrac{2500}{x-50}$ tend vers ~0~. Par somme :

      $$\lim\limits_{x \to +\infty} I(x)=50$$

      **La droite d'équation ~y=50~ est asymptote horizontale à la courbe de ~I~ en $+\infty$.** L'image d'un objet très lointain se forme presque à la distance focale, dans le plan qui passe par le foyer F'.
   b. Quand ~x~ tend vers ~50~ avec ~x>50~, le dénominateur ~x-50~ tend vers ~0~ en restant strictement positif, et le numérateur ~2500~ est positif. Le quotient tend vers $+\infty$, donc par somme :

      $$\lim\limits_{x \to 50,\ x>50} I(x)=+\infty$$

      **La droite d'équation ~x=50~ est asymptote verticale à la courbe de ~I~.** Quand l'objet s'approche du foyer, l'image part à l'infini. Une ampoule placée au foyer donne ainsi un faisceau de rayons parallèles : c'est le principe du phare.

3.
   a. $I(450)=50+\dfrac{2500}{400}=56.25$. Quand ~x~ augmente à partir de ~450~, ~I(x)~ décroît et tend vers ~50~, en restant supérieur à ~50~. Le capteur passe donc de ~56.25~ mm à une position aussi proche que l'on veut de ~50~ mm : **il se déplace de moins de ~6.25~ mm**. Quelques millimètres suffisent pour photographier un objet proche ou un paysage.
   b. Pour ~x>50~, le nombre ~x-50~ est strictement positif, donc :

      $$\begin{align*} \dfrac{2500}{x-50} &\leqslant 0.1 \\ 2500 &\leqslant 0.1(x-50) \\ 25\,000 &\leqslant x-50 \\ x &\geqslant 25\,050 \end{align*}$$

      Ces inéquations sont équivalentes. **À partir de $25\,050$ mm, soit environ ~25~ m**, l'image se forme à un dixième de millimètre au plus du plan focal. Pour cet objectif, « l'infini » commence vers ~25~ m.

4.
   a. Quand ~x~ tend vers ~50~ avec ~x>50~, ~x~ tend vers ~50~ et ~I(x)~ tend vers $+\infty$. Par somme, **~D(x)~ tend vers $+\infty$**.

      Quand ~x~ tend vers $+\infty$, ~I(x)~ tend vers ~50~. Par somme, **~D(x)~ tend vers $+\infty$**.
   b. On met au même dénominateur :

      $$\begin{align*} D(x) &= x+\dfrac{50x}{x-50} \\ &= \dfrac{x(x-50)+50x}{x-50} \\ &= \dfrac{x^2}{x-50} \end{align*}$$

      On soustrait ~200~ :

      $$\begin{align*} D(x)-200 &= \dfrac{x^2-200(x-50)}{x-50} \\ &= \dfrac{x^2-200x+10\,000}{x-50} \\ &= \dfrac{(x-100)^2}{x-50} \end{align*}$$

      Pour ~x>50~, le numérateur est positif ou nul et le dénominateur est strictement positif. Donc $D(x)\geqslant200$, avec égalité seulement si ~x=100~. **Le minimum de ~D~ est ~200~ mm, atteint pour ~x=100~.** C'est quatre fois la distance focale.
   c. Pour ~x=100~, $I(100)=\dfrac{5000}{50}=100$, donc $\dfrac{I(100)}{100}=1$. **L'image a la même taille que l'objet.**
   d. **Non** : pour que l'image soit nette sur l'écran, il faut que la distance ~D(x)~ soit égale à ~180~. Or $D(x)\geqslant200$ pour tout ~x>50~.

5.
   a. Quand ~x~ tend vers ~0~, le numérateur ~50x~ tend vers ~0~ et le dénominateur ~50-x~ tend vers ~50~. Par quotient, **~L(x)~ tend vers ~0~**.

      Quand ~x~ tend vers ~50~ avec ~x<50~, le numérateur tend vers ~2500~ et le dénominateur ~50-x~ tend vers ~0~ en restant strictement positif. Par quotient, **~L(x)~ tend vers $+\infty$**. La droite d'équation ~x=50~ est aussi asymptote verticale à la courbe de ~L~.
   b. Pour ~0<x<50~, on simplifie par ~x~ : $\dfrac{L(x)}{x}=\dfrac{50}{50-x}$. Donc le grossissement vaut $\dfrac{50}{25}=2$ pour ~x=25~ et $\dfrac{50}{10}=5$ pour ~x=40~.

      Quand ~x~ tend vers ~50~ avec ~x<50~, le dénominateur ~50-x~ tend vers ~0~ en restant strictement positif. Donc **le grossissement tend vers $+\infty$** : on grossit d'autant plus que l'objet est proche du foyer.

      La formule $\dfrac{50x}{x-50}$ a aussi un sens pour ~0<x<50~ : elle donne alors ~-L(x)~, un nombre négatif, car l'image est de l'autre côté de la lentille. Voici la courbe complète, avec ses deux asymptotes.

      ```courbe
      x: 0 ; 200
      y: -200 ; 300
      grille: 50 ; 50
      f(x) = 50*x/(x-50) sur [-10 ; 50[   rouge
      g(x) = 50*x/(x-50) sur ]50 ; 300]   bleu
      asymptotes: x=50 ; y=50
      description: À gauche de l'asymptote verticale x = 50, la courbe rouge part de l'origine et descend vers moins l'infini. À droite, la courbe bleue descend de plus l'infini et s'approche de l'asymptote horizontale y = 50.
      ```

      En rouge, la loupe (~0<x<50~) ; en bleu, l'image nette sur un écran (~x>50~).
