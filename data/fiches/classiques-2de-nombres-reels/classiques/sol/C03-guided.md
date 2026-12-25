Garder la même forme en coupant la feuille en deux impose un seul quotient possible, $\sqrt{2}$ ; l'aire de la feuille A0 donne ensuite toutes les dimensions.

1.
   a. La moitié de la feuille a pour côtés $\ell$ et $\dfrac{L}{2}$. Comme $\dfrac{L}{2}<\ell$, sa longueur est $\ell$ et sa largeur est $\dfrac{L}{2}$. Les deux feuilles ont la même forme, donc :

      $$\begin{align*} \dfrac{L}{\ell} &= \ell\div\dfrac{L}{2} \\ &= \ell\times\dfrac{2}{L}=\dfrac{2\ell}{L} \end{align*}$$

      On multiplie les deux membres par $\dfrac{L}{\ell}$ :

      $$\left(\dfrac{L}{\ell}\right)^2=\dfrac{2\ell}{L}\times\dfrac{L}{\ell}=2$$

      Le nombre $\dfrac{L}{\ell}$ est positif, donc **$\dfrac{L}{\ell}=\sqrt{2}$**.

   b. Si ~L~ et $\ell$ étaient des nombres entiers de millimètres, alors $\sqrt{2}=\dfrac{L}{\ell}$ serait le quotient de deux entiers : c'est impossible. **Aucune feuille aux dimensions entières n'a exactement cette forme.**

2.
   a. Pour passer de A0 à A4, on coupe quatre fois en deux. L'aire est divisée par $2^4=16$. Or ~1~ m² est égal à ~10000~ cm², et $\dfrac{10000}{16}=625$. **L'aire d'une feuille A4 est ~625~ cm².**
   b. L'aire est $L\times\ell$ et $L=\ell\sqrt{2}$, donc :

      $$\begin{align*} \ell\sqrt{2}\times\ell &= 625 \\ \ell^2 &= \dfrac{625}{\sqrt{2}} \end{align*}$$

      Comme $\ell$ est positif :

      $$\begin{align*} \ell &= \sqrt{\dfrac{625}{\sqrt{2}}}\approx21.02 \\ L &= \ell\sqrt{2}\approx29.73 \end{align*}$$

      Une feuille A4 mesure environ **~21.0~ cm sur ~29.7~ cm**.

3. On divise par ~3~ : $\dfrac{297}{210}=\dfrac{99}{70}$. Comme $99=3^2\times11$ et $70=2\times5\times7$, **la fraction $\dfrac{99}{70}$ est irréductible**.

   À la calculatrice, $\dfrac{99}{70}\approx1.414286$ et $\sqrt{2}\approx1.414214$. L'écart est environ ~0.000072~ : **il est bien inférieur à ~10^{-4}~**. La norme donne donc la bonne forme, à très peu près.

4. L'aire d'une feuille A4 est $\dfrac{1}{16}$ m², et $\dfrac{80}{16}=5$. **Une feuille A4 pèse ~5~ g.**

   Il reste ~20-5=15~ g pour les feuilles, et $15=3\times5$ : on peut mettre **~3~ feuilles au maximum**.

5.
   a. La feuille A4 est la moitié de la feuille A3. La longueur de A4 est donc la largeur de A3. Pour passer de A4 à A3, la largeur $\ell$ devient $L=\ell\sqrt{2}$ : les longueurs sont multipliées par $\sqrt{2}\approx1.414$. **On choisit ~141~ %.** L'aire est multipliée par $(\sqrt{2})^2$, c'est-à-dire par **~2~**.
   b. On fait l'opération inverse : les longueurs sont multipliées par $\dfrac{1}{\sqrt{2}}=\dfrac{\sqrt{2}}{2}\approx0.707$. **On choisit ~71~ %.** L'aire est multipliée par $\left(\dfrac{1}{\sqrt{2}}\right)^2$, c'est-à-dire par **$\dfrac{1}{2}$**.

6.
   a. Le pli est la diagonale d'un carré de côté $\ell$. D'après le théorème de Pythagore, le carré de sa longueur est $\ell^2+\ell^2=2\ell^2$. Le pli mesure donc **$\ell\sqrt{2}$, c'est-à-dire ~L~** : il a la même longueur que le grand bord de la feuille. En reportant le pli sur ce bord, on peut contrôler une feuille sans règle graduée.

      ```figure
      fenetre: -0.8 ; 4.8 ; -0.8 ; 3.4
      taille: moyenne
      description: La feuille de longueur L et de largeur ℓ, le carré de côté ℓ et sa diagonale. Un arc de cercle reporte la diagonale sur la longueur de la feuille.
      ---
      P = point(0, 0, visible=faux)
      Q = point(4.243, 0, visible=faux)
      R = point(4.243, 3, visible=faux)
      S = point(0, 3, visible=faux)
      polygone(P, Q, R, S, couleur="bleu", epaisseur=2)
      T = point(3, 0, visible=faux)
      U = point(3, 3, visible=faux)
      segment(T, U, couleur="bleu", trait="tirets")
      segment(P, U, couleur="orange", epaisseur=2)
      arc(P, rayon=4.243, debut=0, fin=45, couleur="gris", trait="tirets")
      texte(2.121, -0.4, "L")
      texte(-0.4, 1.5, "ℓ")
      texte(1.5, 2.65, "ℓ")
      ```

   b. Pour la feuille entière, le quotient est $\dfrac{11}{8.5}\approx1.29$. La moitié a pour côtés ~8.5~ et ~5.5~ pouces, et son quotient est $\dfrac{8.5}{5.5}\approx1.55$. Les deux quotients sont différents : **la forme change quand on coupe la feuille en deux**.
