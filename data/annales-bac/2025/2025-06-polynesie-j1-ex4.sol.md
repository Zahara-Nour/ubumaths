1. **Affirmation 1 : vraie.**

   L'équation $(E)$ est de la forme $y'=ay+b$ avec $a=\dfrac{1}{2}$ et $b=4$.

   On cherche une solution constante $c$ : $0=\dfrac{1}{2}c+4$ donne $c=-8$.

   Les solutions de l'équation $y'=\dfrac{1}{2}y$ sont les fonctions $x\mapsto k\,\mathrm{e}^{\frac{1}{2}x}$, où $k$ est un réel. On obtient les solutions de $(E)$ en leur ajoutant la solution constante :

   $$f(x)=k\,\mathrm{e}^{\frac{1}{2}x}-8,\quad\text{avec }k\in\mathbb{R}.$$
2. **Affirmation 2 : vraie.**

   L'ordre des joueurs ne compte pas : on dénombre des combinaisons.
   - On choisit 3 filles parmi 18 : $\dbinom{18}{3}=816$ possibilités.
   - On choisit 3 garçons parmi 14 : $\dbinom{14}{3}=364$ possibilités.

   À chaque choix des filles, on peut associer chaque choix des garçons. D'après le principe multiplicatif, il y a $816\times364=297\,024$ équipes possibles.
3. **Affirmation 3 : vraie.**

   Pour tout entier naturel $n$, $-1\leqslant\cos(n)\leqslant1$, donc :

   $$1\leqslant2+\cos(n)\leqslant3$$

   La fonction inverse est décroissante sur $]0\,;\,+\infty[$, donc $\dfrac{1}{2+\cos(n)}\geqslant\dfrac{1}{3}$. En multipliant par $n$, qui est positif ou nul :

   $$v_n\geqslant\dfrac{n}{3}$$

   Or $\lim\limits_{n\to+\infty}\dfrac{n}{3}=+\infty$. Par comparaison, $\lim\limits_{n\to+\infty}v_n=+\infty$.
4. **Affirmation 4 : fausse.**

   On calcule les coordonnées des vecteurs : $\overrightarrow{AB}\,(4\,;\,-2\,;\,6)$ et $\overrightarrow{AC}\,(1\,;\,0\,;\,1)$. Le repère est orthonormé, donc :

   $$\overrightarrow{AB}\,\cdot\,\overrightarrow{AC}\,=4\times1-2\times0+6\times1=10$$

   La première partie de l'affirmation est vraie. On calcule maintenant l'angle, avec :
   - $AB=\sqrt{4^2+(-2)^2+6^2}=\sqrt{56}$ ;
   - $AC=\sqrt{1^2+0^2+1^2}=\sqrt{2}$.

   Comme $\overrightarrow{AB}\,\cdot\,\overrightarrow{AC}\,=AB\times AC\times\cos\widehat{BAC}$ :

   $$\cos\widehat{BAC}=\dfrac{10}{\sqrt{56}\times\sqrt{2}}=\dfrac{10}{\sqrt{112}}$$

   Donc $\cos\widehat{BAC}\approx0{,}945$, alors que $\cos30^\circ=\dfrac{\sqrt{3}}{2}\approx0{,}866$. L'angle $\widehat{BAC}$ ne mesure pas $30^\circ$. À la calculatrice, il mesure environ $19^\circ$.
5. **Affirmation 5 : vraie.**

   On factorise : pour tout $x>0$, $h''(x)=x(\ln x-3)$.

   Si $x\geqslant\mathrm{e}^3$, alors $\ln x\geqslant3$, car la fonction $\ln$ est croissante. Donc $\ln x-3\geqslant0$ et, comme $x>0$, $h''(x)\geqslant0$.

   La dérivée seconde est positive sur $\left[\mathrm{e}^3\,;\,+\infty\right[$, donc $h$ est convexe sur cet intervalle.
