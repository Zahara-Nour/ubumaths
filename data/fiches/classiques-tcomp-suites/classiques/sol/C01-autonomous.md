On étudie l'écart entre le prix et le prix d'équilibre : c'est une suite géométrique, dont la raison dit si le prix se stabilise.

1. L'année ~n+1~, la demande $120-5p_{n+1}$ est égale à l'offre $4p_n+12$, qui dépend du prix de l'année ~n~. Donc :

   $$\begin{align*} 5p_{n+1} &= 108-4p_n \\ p_{n+1} &= -0.8p_n+21.6 \end{align*}$$

   On part de ~p_0=2~ sur l'axe des abscisses. On rejoint verticalement la droite d'équation $y=-0.8x+21.6$, puis horizontalement la droite d'équation $y=x$, et on recommence.

   ```courbe
   x: 0 ; 25
   y: 0 ; 25
   grille: 5 ; 5
   repere: orthonormé
   taille: grande
   p(0) = 2 ; p(n+1) = -0.8*p(n)+21.6 pour n de 0 à 8   orange   escalier   termes
   description: Construction des termes de la suite entre les droites d'équations y = -0.8x + 21.6 et y = x. À partir de p0 = 2, le tracé tourne autour du point de coordonnées (12 ; 12) et s'en rapproche, comme une toile d'araignée.
   ```

   Le prix passe tantôt au-dessus, tantôt au-dessous de l'abscisse du point d'intersection, proche de ~12~. **On conjecture qu'il se rapproche de cette valeur.**

2. Le prix d'équilibre vérifie $c=-0.8c+21.6$, donc $1.8c=21.6$ et **~c=12~**. À ce prix, la demande et l'offre valent toutes les deux ~60~ milliers de caisses.

   Pour tout entier naturel ~n~ :

   $$\begin{align*} v_{n+1} &= -0.8p_n+21.6-12 \\ &= -0.8p_n+9.6 \\ &= -0.8(p_n-12) \\ &= -0.8v_n \end{align*}$$

   La suite ~(v_n)~ est géométrique de raison ~-0.8~ et de premier terme $v_0=2-12=-10$. Donc $v_n=-10\times(-0.8)^n$ et **$p_n=12-10\times(-0.8)^n$**.

   Si ~n~ est pair, $v_n=-10\times0.8^n$. Si ~n~ est impair, $v_n=10\times0.8^n$. Dans les deux cas :

   $$-10\times0.8^n\leqslant v_n\leqslant10\times0.8^n$$

   Comme $0<0.8<1$, $\lim\limits_{n \to +\infty} 0.8^n=0$, donc les deux bornes tendent vers ~0~. D'après le théorème des gendarmes, $\lim\limits_{n \to +\infty} v_n=0$. Ainsi **$\lim\limits_{n \to +\infty} p_n=12$** : le prix se stabilise autour du prix d'équilibre, ce qui démontre la conjecture.

3. L'écart entre ~p_n~ et ~12~ vaut $10\times0.8^n$. Il diminue chaque année, car $0<0.8<1$ : il suffit de trouver la première année où il est inférieur ou égal à ~0.1~.

   ```python
   n = 0
   p = 2
   while abs(p - 12) > 0.1:
       p = -0.8 * p + 21.6
       n = n + 1
   print(n)
   ```

   Le programme affiche `21` : l'écart vaut environ ~0.115~ € pour ~n=20~ et ~0.092~ € pour ~n=21~. **L'écart reste inférieur à ~0.10~ € à partir de l'année ~21~.**

4. **Offre $6p_{n-1}-12$.** L'égalité $120-5p_{n+1}=6p_n-12$ donne $p_{n+1}=-1.2p_n+26.4$. La suite constante égale à ~c~ convient si $2.2c=26.4$ : le prix d'équilibre est encore ~12~ €. On pose $w_n=p_n-12$ :

   $$\begin{align*} w_{n+1} &= -1.2p_n+26.4-12 \\ &= -1.2(p_n-12) \\ &= -1.2w_n \end{align*}$$

   La suite ~(w_n)~ est géométrique de raison ~-1.2~ et de premier terme $w_0=11-12=-1$. Donc $p_n=12-(-1.2)^n$. Les premiers prix sont $p_1=13.2$, $p_2=10.56$ et $p_3=13.728$.

   L'écart avec ~12~ vaut $1.2^n$. Comme $1.2>1$, $\lim\limits_{n \to +\infty} 1.2^n=+\infty$ : **le prix s'écarte de plus en plus du prix d'équilibre**, alors qu'il en était tout proche au départ. De plus, $p_{14}=12-1.2^{14}\approx-0.84$. Un prix négatif est absurde : **le modèle n'a plus de sens sur une durée aussi longue.**

   **Offre $5p_{n-1}$.** L'égalité $120-5p_{n+1}=5p_n$ donne $p_{n+1}=24-p_n$. À partir de ~p_0=2~, on obtient ~22~, puis ~2~, puis ~22~, etc. **Le prix alterne sans fin entre ~2~ € et ~22~ €.**

   **Conclusion.** Quand le prix varie d'un euro, la demande varie de ~5~ milliers de caisses et l'offre de l'année suivante de ~4~, ~5~ ou ~6~ milliers. **Dans ces trois cas, le prix se stabilise seulement quand l'offre réagit moins que la demande** ($4<5$).
