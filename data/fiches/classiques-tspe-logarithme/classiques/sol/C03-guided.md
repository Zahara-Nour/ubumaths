Sur ces règles, les distances sont des logarithmes. Mettre deux distances bout à bout, c'est ajouter des logarithmes, donc multiplier les nombres.

1.
   a. On utilise $\ln(ab)=\ln(a)+\ln(b)$ :

      $$\log(ab)=\dfrac{\ln(a)+\ln(b)}{\ln(10)}=\log(a)+\log(b)$$

      On multiplie par ~25~ : **~p(ab)=p(a)+p(b)~**.
   b. Comme $\log(1)=0$ et $\log(10)=1$, **~p(1)=0~ et ~p(10)=25~**. Ensuite, on décompose chaque nombre en produit :

      $$\begin{align*} p(4) &= 2p(2)\approx15.05 \\ p(5) &= p(10)-p(2)\approx17.47 \\ p(6) &= p(2)+p(3)\approx19.45 \\ p(8) &= 3p(2)\approx22.58 \\ p(9) &= 2p(3)\approx23.86 \end{align*}$$

      La deuxième ligne vient de ~10=2*5~, donc ~p(10)=p(2)+p(5)~. **Il ne manque que ~p(7)~**, à calculer à part : $p(7)=25\log(7)\approx21.13$.
   c. On a $p(x)=\dfrac{25}{\ln(10)}\ln(x)$, donc **$p'(x)=\dfrac{25}{x\ln(10)}$**. Cette dérivée est strictement positive et strictement décroissante sur $[1\,;10]$ : la fonction ~p~ croît, mais de moins en moins vite.

      On le voit aussi sur l'écart entre deux entiers voisins :

      $$p(n+1)-p(n)=25\log\left(1+\dfrac{1}{n}\right)$$

      Quand ~n~ augmente, $1+\dfrac{1}{n}$ diminue, donc son logarithme aussi. **Les traits sont de plus en plus serrés.**

2.
   a. Le ~1~ de la règle mobile est à la distance ~p(a)~ du ~1~ de la règle fixe. Le ~b~ de la règle mobile est à la distance ~p(b)~ de son ~1~. Il est donc à la distance ~p(a)+p(b)=p(ab)~ du ~1~ de la règle fixe. Si $ab\leqslant10$, c'est la place du nombre ~ab~ : **on lit ~ab~ en face de ~b~**.

      **Pour $3\times2$**, on place le ~1~ mobile en face du ~3~ fixe ; en face du ~2~ mobile, on lit ~6~.
   b. $4\times5=20$ dépasse ~10~ : le ~5~ de la règle mobile est **au-delà du bout de la règle fixe**, on ne lit rien.

      Quand le ~10~ mobile est en face du ~4~ fixe, le ~1~ mobile est à la distance ~p(4)-25~ du ~1~ fixe (distance négative : il dépasse à gauche). Le ~5~ mobile est donc à la distance :

      $$\begin{align*} p(4)-25+p(5) &= 25\left(\log(4\times5)-\log(10)\right) \\ &= 25\log\left(\dfrac{4\times5}{10}\right)=p(2) \end{align*}$$

      **On lit ~2~.** C'est le produit divisé par ~10~ : on multiplie par ~10~ et on trouve $4\times5=20$. C'est à l'utilisateur de placer la virgule.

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

3.
   a. Soit ~x~ le nombre cherché. D'après la question 2) a), le ~5~ mobile est en face de ~5x~, donc ~5x=8~. **On lit ~1.6~, qui est le quotient $\dfrac{8}{5}$.** Pour diviser, on soustrait des distances.
   b. Soit ~x~ dans $[1\,;10]$. Alors ~x^2~ est dans $[1\,;100]$. Sur la seconde échelle, il est à la distance $12.5\log(x^2)=12.5\times2\log(x)=25\log(x)$. C'est ~p(x)~ : **~x^2~ est bien en face de ~x~**.
   c. On cherche le nombre ~x~ dont le carré est ~50~. **On repère ~50~ sur la seconde échelle et on lit, en face, le nombre de la première** : environ ~7.07~.

4.
   a. $0.1$ mm est égal à ~0.01~ cm. On lit donc le nombre ~y~ gravé à la distance ~p(x)+0.01~ :

      $$\begin{align*} 25\log(y) &= 25\log(x)+0.01 \\ \log(y)-\log(x) &= 0.0004 \\ \ln\left(\dfrac{y}{x}\right) &= 0.0004\ln(10) \end{align*}$$

      On prend l'exponentielle : $\dfrac{y}{x}=\mathrm{e}^{0.0004\ln(10)}=10^{0.0004}$. **On lit $y=x\times10^{0.0004}$.**
   b. L'erreur relative est :

      $$\dfrac{y-x}{x}=10^{0.0004}-1\approx0.00092$$

      **Elle est d'environ ~0.09~ %, et elle est la même partout sur la règle**, puisqu'elle ne dépend pas de ~x~.
   c. Près de ~2~, l'erreur est $2\times0.00092\approx0.0018$. Près de ~9~, elle est $9\times0.00092\approx0.0083$. **L'erreur est plus grande près de ~9~, mais dans la même proportion que le nombre lu.**
