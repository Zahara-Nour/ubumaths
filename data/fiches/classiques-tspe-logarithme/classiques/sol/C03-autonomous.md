Sur ces règles, les distances sont des logarithmes. Mettre deux distances bout à bout, c'est ajouter des logarithmes, donc multiplier les nombres.

1. On utilise $\ln(ab)=\ln(a)+\ln(b)$ :

   $$\log(ab)=\dfrac{\ln(a)+\ln(b)}{\ln(10)}=\log(a)+\log(b)$$

   On multiplie par ~25~ : ~p(ab)=p(a)+p(b)~.

   **La méthode.** On place le ~1~ de la règle mobile en face du ~a~ de la règle fixe, à la distance ~p(a)~ du ~1~ fixe. Le ~b~ mobile est à la distance ~p(b)~ du ~1~ mobile, donc à la distance ~p(a)+p(b)=p(ab)~ du ~1~ fixe. Si $ab\leqslant10$, c'est la place du nombre ~ab~. **On lit le produit ~ab~ sur la règle fixe, en face du ~b~ de la règle mobile.** Sur la figure, ~a=2~ : la règle est prête à multiplier par ~2~.

2. Si le ~1~ mobile était en face du ~4~, le ~5~ mobile serait en face de ~20~, **au-delà du bout de la règle fixe**.

   Quand le ~10~ mobile est en face du ~4~ fixe, le ~1~ mobile est à la distance ~p(4)-25~ du ~1~ fixe (distance négative : il dépasse à gauche). Le ~5~ mobile est donc à la distance :

   $$\begin{align*} p(4)-25+p(5) &= 25\left(\log(4\times5)-\log(10)\right) \\ &= 25\log\left(\dfrac{4\times5}{10}\right)=p(2) \end{align*}$$

   **On lit ~2~, qui est le produit divisé par ~10~.** On multiplie par ~10~ : $4\times5=20$. C'est à l'utilisateur de placer la virgule.

   ```figure
   fenetre: -4.68 ; 10.7 ; -1.9 ; 2.1
   taille: grande
   description: Le 10 de la règle mobile est en face du 4 de la règle fixe. Le 5 de la règle mobile est en face du 2 de la règle fixe.
   ---
   segment(point(-0.55, 0, visible=faux), point(10.55, 0, visible=faux), couleur="bleu")
   segment(point(-0.55, -1.1, visible=faux), point(10.55, -1.1, visible=faux), couleur="bleu")
   segment(point(-0.55, 0, visible=faux), point(-0.55, -1.1, visible=faux), couleur="bleu")
   segment(point(10.55, 0, visible=faux), point(10.55, -1.1, visible=faux), couleur="bleu")
   segment(point(0, 0, visible=faux), point(0, -0.45, visible=faux), couleur="bleu")
   texte(0, -0.75, "1", couleur="bleu")
   segment(point(3.01, 0, visible=faux), point(3.01, -0.45, visible=faux), couleur="bleu")
   texte(3.01, -0.75, "2", couleur="bleu")
   segment(point(4.771, 0, visible=faux), point(4.771, -0.45, visible=faux), couleur="bleu")
   texte(4.771, -0.75, "3", couleur="bleu")
   segment(point(6.021, 0, visible=faux), point(6.021, -0.45, visible=faux), couleur="bleu")
   texte(6.021, -0.75, "4", couleur="bleu")
   segment(point(6.99, 0, visible=faux), point(6.99, -0.45, visible=faux), couleur="bleu")
   texte(6.99, -0.75, "5", couleur="bleu")
   segment(point(7.782, 0, visible=faux), point(7.782, -0.45, visible=faux), couleur="bleu")
   texte(7.782, -0.75, "6", couleur="bleu")
   segment(point(8.451, 0, visible=faux), point(8.451, -0.45, visible=faux), couleur="bleu")
   texte(8.451, -0.75, "7", couleur="bleu")
   segment(point(9.031, 0, visible=faux), point(9.031, -0.45, visible=faux), couleur="bleu")
   texte(9.031, -0.75, "8", couleur="bleu")
   segment(point(9.542, 0, visible=faux), point(9.542, -0.45, visible=faux), couleur="bleu")
   texte(9.542, -0.75, "9", couleur="bleu")
   segment(point(10, 0, visible=faux), point(10, -0.45, visible=faux), couleur="bleu")
   texte(10.18, -0.75, "10", couleur="bleu")
   segment(point(-4.529, 0.08, visible=faux), point(6.571, 0.08, visible=faux), couleur="rouge")
   segment(point(-4.529, 1.18, visible=faux), point(6.571, 1.18, visible=faux), couleur="rouge")
   segment(point(-4.529, 0.08, visible=faux), point(-4.529, 1.18, visible=faux), couleur="rouge")
   segment(point(6.571, 0.08, visible=faux), point(6.571, 1.18, visible=faux), couleur="rouge")
   segment(point(-3.979, 0.08, visible=faux), point(-3.979, 0.53, visible=faux), couleur="rouge")
   texte(-3.979, 0.83, "1", couleur="rouge")
   segment(point(-0.969, 0.08, visible=faux), point(-0.969, 0.53, visible=faux), couleur="rouge")
   texte(-0.969, 0.83, "2", couleur="rouge")
   segment(point(0.792, 0.08, visible=faux), point(0.792, 0.53, visible=faux), couleur="rouge")
   texte(0.792, 0.83, "3", couleur="rouge")
   segment(point(2.041, 0.08, visible=faux), point(2.041, 0.53, visible=faux), couleur="rouge")
   texte(2.041, 0.83, "4", couleur="rouge")
   segment(point(3.01, 0.08, visible=faux), point(3.01, 0.53, visible=faux), couleur="rouge")
   texte(3.01, 0.83, "5", couleur="rouge")
   segment(point(3.802, 0.08, visible=faux), point(3.802, 0.53, visible=faux), couleur="rouge")
   texte(3.802, 0.83, "6", couleur="rouge")
   segment(point(4.472, 0.08, visible=faux), point(4.472, 0.53, visible=faux), couleur="rouge")
   texte(4.472, 0.83, "7", couleur="rouge")
   segment(point(5.051, 0.08, visible=faux), point(5.051, 0.53, visible=faux), couleur="rouge")
   texte(5.051, 0.83, "8", couleur="rouge")
   segment(point(5.563, 0.08, visible=faux), point(5.563, 0.53, visible=faux), couleur="rouge")
   texte(5.563, 0.83, "9", couleur="rouge")
   segment(point(6.021, 0.08, visible=faux), point(6.021, 0.53, visible=faux), couleur="rouge")
   texte(6.201, 0.83, "10", couleur="rouge")
   segment(point(3.01, -0.45, visible=faux), point(3.01, 0.53, visible=faux), couleur="orange", epaisseur=4)
   segment(point(6.021, -0.45, visible=faux), point(6.021, 0.53, visible=faux), couleur="orange", epaisseur=4)
   texte(5, -1.6, "règle fixe", couleur="bleu")
   texte(1.021, 1.7, "règle mobile", couleur="rouge")
   ```

3. Le nombre $y=x^2$ doit être en face de ~x~, donc à la distance $25\log(x)$. Or $\log(y)=\log(x\times x)=2\log(x)$, donc $25\log(x)=12.5\log(y)$. **Le nombre ~y~ est gravé à la distance $12.5\log(y)$ du trait ~1~.** Quand ~x~ va de ~1~ à ~10~, ~y~ va de ~1~ à ~100~ : la seconde échelle porte les nombres de ~1~ à ~100~ sur ~25~ cm.

   **Pour lire $\sqrt{50}$**, on repère ~50~ sur la seconde échelle et on lit, en face, le nombre de la première : environ ~7.07~.

4. $0.1$ mm est égal à ~0.01~ cm. On lit le nombre ~y~ gravé à la distance ~p(x)+0.01~ :

   $$\begin{align*} 25\log(y) &= 25\log(x)+0.01 \\ \log(y)-\log(x) &= 0.0004 \\ \ln\left(\dfrac{y}{x}\right) &= 0.0004\ln(10) \end{align*}$$

   On prend l'exponentielle : $\dfrac{y}{x}=\mathrm{e}^{0.0004\ln(10)}=10^{0.0004}$. L'erreur relative est donc :

   $$\dfrac{y-x}{x}=10^{0.0004}-1\approx0.00092$$

   **Elle ne dépend pas de ~x~ : elle est d'environ ~0.09~ % partout sur la règle.**

   Près de ~2~, l'erreur est $2\times0.00092\approx0.0018$. Près de ~9~, elle est $9\times0.00092\approx0.0083$ : elle grandit dans la même proportion que le nombre lu.
