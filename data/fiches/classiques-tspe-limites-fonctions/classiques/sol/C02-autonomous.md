On exprime la position de l'image en fonction de celle de l'objet, puis on regarde ce qui se passe quand l'objet part très loin et quand il s'approche du foyer.

1. Soit $x>f_0$. La relation donne :

   $$\begin{align*} \dfrac{1}{y} &= \dfrac{1}{f_0}-\dfrac{1}{x} \\ &= \dfrac{x-f_0}{f_0\,x} \end{align*}$$

   Ce nombre n'est pas nul. On passe à l'inverse :

   $$I(x)=\dfrac{f_0\,x}{x-f_0}$$

   **Quand ~x~ tend vers $f_0$.** Le numérateur tend vers $f_0^2$, qui est strictement positif. Le dénominateur $x-f_0$ tend vers ~0~ en restant strictement positif, car $x>f_0$. Par quotient, **~I(x)~ tend vers $+\infty$**. La droite d'équation $x=f_0$ est asymptote verticale à la courbe de ~I~. Quand l'objet s'approche du foyer, l'image part à l'infini : une ampoule placée au foyer donne un faisceau de rayons parallèles, comme dans un phare.

   **Quand ~x~ tend vers $+\infty$.** Le quotient est une forme indéterminée du type « $\dfrac{\infty}{\infty}$ ». On fait apparaître $x-f_0$ au numérateur :

   $$\begin{align*} I(x) &= \dfrac{f_0(x-f_0)+f_0^2}{x-f_0} \\ &= f_0+\dfrac{f_0^2}{x-f_0} \end{align*}$$

   Or $x-f_0$ tend vers $+\infty$, donc $\dfrac{f_0^2}{x-f_0}$ tend vers ~0~. Par somme, **~I(x)~ tend vers $f_0$**. La droite d'équation $y=f_0$ est asymptote horizontale à la courbe de ~I~ en $+\infty$. L'image d'un objet très lointain se forme presque à la distance focale, dans le plan qui passe par le foyer F'.

2. Pour $x>f_0$, on note ~D(x)=x+I(x)~ la distance entre l'objet et son image. On met au même dénominateur :

   $$\begin{align*} D(x) &= \dfrac{x(x-f_0)+f_0\,x}{x-f_0} \\ &= \dfrac{x^2}{x-f_0} \end{align*}$$

   Pour comparer ~D(x)~ et $4f_0$, on calcule leur différence :

   $$\begin{align*} D(x)-4f_0 &= \dfrac{x^2-4f_0(x-f_0)}{x-f_0} \\ &= \dfrac{x^2-4f_0\,x+4f_0^2}{x-f_0} \\ &= \dfrac{(x-2f_0)^2}{x-f_0} \end{align*}$$

   Le numérateur est positif ou nul et le dénominateur est strictement positif. Donc **$D(x)\geqslant4f_0$**, avec égalité seulement si **$x=2f_0$**. Dans ce cas, $I(2f_0)=2f_0$ : l'objet et l'image sont à la même distance de la lentille. Si l'écran est à moins de $4f_0$ de l'objet, on ne peut pas obtenir d'image nette.

3.
   a. Quand ~x~ tend vers ~0~, le numérateur $f_0\,x$ tend vers ~0~ et le dénominateur tend vers $f_0$, qui n'est pas nul. Par quotient, **~L(x)~ tend vers ~0~**.

      Quand ~x~ tend vers $f_0$ avec $x<f_0$, le numérateur tend vers $f_0^2$, qui est strictement positif. Le dénominateur $f_0-x$ tend vers ~0~ en restant strictement positif. Par quotient, **~L(x)~ tend vers $+\infty$**.
   b. Pour $0<x<f_0$, on simplifie par ~x~ : le grossissement est $\dfrac{L(x)}{x}=\dfrac{f_0}{f_0-x}$. On résout :

      $$\begin{align*} \dfrac{f_0}{f_0-x} &= 5 \\ f_0 &= 5f_0-5x \\ x &= \dfrac{4f_0}{5} \end{align*}$$

      **L'objet doit être aux quatre cinquièmes de la distance focale**, donc entre la lentille et le foyer. Par exemple, il faut le placer à ~40~ mm si $f_0=50$.

      Quand ~x~ tend vers $f_0$ avec $x<f_0$, le dénominateur $f_0-x$ tend vers ~0~ en restant strictement positif, donc le grossissement tend vers $+\infty$. **En théorie, on peut donc le rendre aussi grand que l'on veut**, en approchant l'objet du foyer.

      Voici, pour $f_0=50$, la courbe de $\dfrac{50x}{x-50}$ de part et d'autre de ~50~. À droite de l'asymptote verticale, c'est ~I(x)~. À gauche, c'est ~-L(x)~ : la formule donne un nombre négatif, car l'image est de l'autre côté de la lentille.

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
