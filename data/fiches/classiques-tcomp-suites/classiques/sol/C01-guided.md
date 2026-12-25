On étudie l'écart entre le prix et le prix d'équilibre : c'est une suite géométrique, dont la raison dit si le prix se stabilise.

1.
   a. L'année ~n+1~, la quantité demandée est $120-5p_{n+1}$. La quantité offerte dépend du prix de l'année précédente, l'année ~n~ : elle vaut $4p_n+12$. Le prix s'ajuste pour que ces deux quantités soient égales, donc $120-5p_{n+1}=4p_n+12$. On isole $p_{n+1}$ :

      $$\begin{align*} 5p_{n+1} &= 120-12-4p_n \\ p_{n+1} &= \dfrac{108-4p_n}{5} \\ p_{n+1} &= -0.8p_n+21.6 \end{align*}$$

   b. On applique la relation quatre fois :

      $$\begin{align*} p_1 &= -0.8\times2+21.6=20 \\ p_2 &= -0.8\times20+21.6=5.6 \\ p_3 &= -0.8\times5.6+21.6=17.12 \\ p_4 &= -0.8\times17.12+21.6=7.904 \end{align*}$$

      On a $p_1>p_0$, donc la suite n'est pas décroissante. On a $p_2<p_1$, donc elle n'est pas croissante. **La suite ~(p_n)~ n'est ni croissante ni décroissante** : une année chère suit une année bon marché, et inversement.

2.
   a. L'équation équivaut à $1.8c=21.6$, donc $c=\dfrac{21.6}{1.8}=12$. **Le nombre cherché est ~c=12~.**
   b. Si le prix reste égal à ~12~ €, la quantité demandée est $120-5\times12=60$ et la quantité offerte est $4\times12+12=60$. **L'offre et la demande valent toutes les deux ~60~ milliers de caisses.** Rien ne pousse alors le prix à changer : si le prix vaut ~12~ € une année, il vaut encore ~12~ € l'année suivante. C'est pourquoi on parle de prix d'équilibre.

3.
   a. On part de ~p_0=2~ sur l'axe des abscisses. On monte jusqu'à la droite d'équation $y=-0.8x+21.6$ : l'ordonnée du point atteint est ~p_1~. On rejoint la droite d'équation $y=x$ horizontalement pour reporter ~p_1~ en abscisse, puis on recommence. La figure montre quelques étapes de plus.

      ```courbe
      x: 0 ; 25
      y: 0 ; 25
      grille: 5 ; 5
      repere: orthonormé
      taille: grande
      p(0) = 2 ; p(n+1) = -0.8*p(n)+21.6 pour n de 0 à 8   orange   escalier   termes
      description: Construction des termes de la suite entre les droites d'équations y = -0.8x + 21.6 et y = x. À partir de p0 = 2, le tracé tourne autour du point de coordonnées (12 ; 12) et s'en rapproche, comme une toile d'araignée.
      ```

   b. Le tracé s'enroule autour du point d'intersection des deux droites, de coordonnées $(12\,;12)$. **On conjecture que le prix se rapproche du prix d'équilibre, ~12~ €**, en passant tantôt au-dessus, tantôt au-dessous.

4.
   a. Pour tout entier naturel ~n~, on remplace $p_{n+1}$ par son expression :

      $$\begin{align*} v_{n+1} &= p_{n+1}-12 \\ &= -0.8p_n+21.6-12 \\ &= -0.8p_n+9.6 \\ &= -0.8(p_n-12) \\ &= -0.8v_n \end{align*}$$

      **La suite ~(v_n)~ est géométrique de raison ~-0.8~ et de premier terme** $v_0=2-12=-10$.

   b. On en déduit $v_n=-10\times(-0.8)^n$. Comme $p_n=v_n+12$, **pour tout entier naturel ~n~, $p_n=12-10\times(-0.8)^n$**.
   c. Si ~n~ est pair, $(-0.8)^n=0.8^n$, donc $v_n=-10\times0.8^n$. Si ~n~ est impair, $(-0.8)^n=-0.8^n$, donc $v_n=10\times0.8^n$. Comme $10\times0.8^n$ est positif, les deux valeurs vérifient l'encadrement. Pour tout entier naturel ~n~ :

      $$-10\times0.8^n\leqslant v_n\leqslant10\times0.8^n$$

   d. Comme $0<0.8<1$, $\lim\limits_{n \to +\infty} 0.8^n=0$. Les suites de termes généraux $-10\times0.8^n$ et $10\times0.8^n$ tendent donc toutes les deux vers ~0~. D'après le théorème des gendarmes, $\lim\limits_{n \to +\infty} v_n=0$.

      Comme $p_n=v_n+12$, on obtient **$\lim\limits_{n \to +\infty} p_n=12$** : le prix se stabilise autour du prix d'équilibre. La conjecture est démontrée.

5. On calcule les prix tant que l'écart avec ~12~ dépasse ~0.1~.

   ```python
   n = 0
   p = 2
   while abs(p - 12) > 0.1:
       p = -0.8 * p + 21.6
       n = n + 1
   print(n)
   ```

   Le programme affiche `21`. D'après la question 4) c), l'écart entre ~p_n~ et ~12~ vaut exactement $10\times0.8^n$ : environ ~0.115~ € pour ~n=20~ et ~0.092~ € pour ~n=21~. Comme $0<0.8<1$, cet écart diminue chaque année. **À partir de l'année ~21~, il reste donc toujours inférieur à ~0.10~ €.**

6.
   a. Avec ~c=12~, on a $p_n=12-(-1.2)^n$. On calcule :

      $$\begin{align*} p_1 &= 12+1.2=13.2 \\ p_2 &= 12-1.44=10.56 \\ p_3 &= 12+1.728=13.728 \\ p_{14} &= 12-1.2^{14}\approx-0.84 \end{align*}$$

      L'écart avec le prix d'équilibre vaut $1.2^n$. Comme $1.2>1$, $\lim\limits_{n \to +\infty} 1.2^n=+\infty$ : **l'écart devient aussi grand qu'on veut**, alors que le premier prix était tout près de l'équilibre. L'année ~14~, le modèle donne un prix négatif, ce qui est absurde. **Le modèle ne décrit donc plus la réalité sur une durée aussi longue.**

   b. L'égalité entre la demande et l'offre s'écrit $120-5p_{n+1}=5p_n$. Donc $5p_{n+1}=120-5p_n$, et **$p_{n+1}=24-p_n$**. À partir de ~p_0=2~, on obtient $p_1=22$, puis $p_2=2$, et ainsi de suite. **Le prix alterne sans fin entre ~2~ € et ~22~ €** : il ne se stabilise pas.
   c. On rassemble les trois cas.

      | Coefficient de l'offre | Comparaison | Prix |
      | --- | --- | --- |
      | $4$ | $4<5$ | se stabilise |
      | $5$ | $5=5$ | alterne sans fin |
      | $6$ | $6>5$ | s'écarte de plus en plus |

      Ces coefficients mesurent la réaction à une variation de prix d'un euro. **Dans ces trois cas, le prix se stabilise seulement quand l'offre réagit moins que la demande.**
