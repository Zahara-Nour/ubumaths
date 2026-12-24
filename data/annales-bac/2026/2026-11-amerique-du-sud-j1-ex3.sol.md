*Aucune justification n'était demandée. Voici comment trouver chaque réponse.*

1. **Réponse c) : $f$ est concave sur $[-2\,;\,0]$.**

   Une fonction dérivable est convexe sur un intervalle lorsque sa dérivée y est croissante, et concave lorsque sa dérivée y est décroissante. On lit donc les variations de $f'$ sur le graphique : $f'$ est croissante sur $[-3\,;\,-2]$, décroissante sur $[-2\,;\,0]$, croissante sur $[0\,;\,3]$, puis décroissante sur $[3\,;\,4]$.

   Ainsi, $f$ est concave sur $[-2\,;\,0]$.

   *Les autres réponses sont fausses.* Sur $[-2\,;\,-1]$, $f'$ est décroissante, donc $f$ n'y est pas convexe. Sur $[-1\,;\,2]$, $f'$ décroît puis croît, donc $f$ n'y est pas concave. Enfin, les variations de $f'$ changent de sens en $-2$, en $0$ et en $3$ : la courbe de $f$ a trois points d'inflexion, et non deux.
2. **Réponse a) : $\dbinom{20}{10}$.**

   Former une équipe, c'est choisir 10 joueurs parmi 20, sans tenir compte de l'ordre. Une équipe est donc une combinaison de 10 éléments d'un ensemble à 20 éléments. Le nombre d'équipes est le coefficient binomial « 10 parmi 20 ».

   *Le produit* $20\times19\times\cdots\times11$ compte les listes ordonnées de 10 joueurs différents : chaque équipe y serait comptée plusieurs fois.
3. **Réponse c)**, c'est-à-dire `u < 100`.

   La fonction doit s'arrêter dès que $u_n\geqslant100$. La boucle `while` continue donc tant que la condition contraire est vraie, c'est-à-dire tant que $u_n<100$.

   *Avec la réponse a)*, la boucle ferait un tour de trop si un terme était égal à $100$. Ici, aucun terme ne vaut $100$ ($u_6\approx73{,}7$ et $u_7\approx113{,}6$) : elle renverrait aussi $7$, mais sa condition n'est pas le contraire de $u_n\geqslant100$. *Avec la réponse b)*, elle ne démarrerait pas, car $u_0=1$. *Avec la réponse d)*, elle s'arrêterait seulement à $n=101$.
4. **Réponse d) : $f(x)=-\dfrac{3}{2}\,\mathrm{e}^{3(1-x)}+\dfrac{3}{2}$.**

   L'équation s'écrit $y'=-3y+\dfrac{9}{2}$. Ses solutions sont les fonctions définies sur $\mathbb{R}$ par :

   $$f(x)=C\,\mathrm{e}^{-3x}+\dfrac{3}{2},\quad\text{où }C\in\mathbb{R}$$

   En effet, la fonction constante égale à $\tfrac{3}{2}$ est une solution particulière : $3\times\tfrac{3}{2}=\tfrac{9}{2}$.

   La condition $f(1)=0$ donne $C\,\mathrm{e}^{-3}+\dfrac{3}{2}=0$, donc $C=-\dfrac{3}{2}\,\mathrm{e}^{3}$. Alors :

   $$f(x)=-\dfrac{3}{2}\,\mathrm{e}^{3}\,\mathrm{e}^{-3x}+\dfrac{3}{2}=-\dfrac{3}{2}\,\mathrm{e}^{3(1-x)}+\dfrac{3}{2}.$$
