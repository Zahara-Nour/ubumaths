**Partie 1**

1. **Affirmation 1 : vraie.**

   On montre d'abord par récurrence que $u_n\geqslant3$ pour tout entier naturel $n.$
   - **Initialisation.** $u_0=10$ et $10\geqslant3$ : la propriété est vraie pour $n=0.$
   - **Hérédité.** Soit $n$ un entier naturel tel que $u_n\geqslant3.$ Alors $\dfrac{1}{3}u_n\geqslant1$, donc $\dfrac{1}{3}u_n+2\geqslant3$, c'est-à-dire $u_{n+1}\geqslant3$ : la propriété est vraie pour $n+1.$
   - **Conclusion.** Pour tout entier naturel $n$, $u_n\geqslant3.$

   La suite est donc minorée par $3$, et aussi par $0$, puisque $3\geqslant0.$

   On étudie ensuite le signe de $u_{n+1}-u_n$ :

   $$u_{n+1}-u_n=\dfrac{1}{3}u_n+2-u_n=2-\dfrac{2}{3}u_n$$

   Comme $u_n\geqslant3$, on a $\dfrac{2}{3}u_n\geqslant2$, donc $u_{n+1}-u_n\leqslant0.$ La suite $(u_n)$ est décroissante.
2. **Affirmation 2 : fausse.**

   Pour tout entier naturel $n$, $u_n\geqslant3.$ Si la suite $(u_n)$ converge, sa limite est donc supérieure ou égale à $3.$ Elle ne peut pas être égale à $0.$
3. **Affirmation 3 : vraie.**

   Pour tout entier naturel $n$ :

   $$\begin{array}{rcl}v_{n+1}&=&u_{n+1}-3\\
   &=&\frac{1}{3}u_n+2-3\\
   &=&\frac{1}{3}u_n-1\\
   &=&\frac{1}{3}(u_n-3)\\
   &=&\frac{1}{3}v_n\end{array}$$

   La suite $(v_n)$ est géométrique de raison $\dfrac{1}{3}$ et de premier terme $v_0=10-3=7.$

**Partie 2**

1. **Affirmation 4 : vraie.**

   Soit $c$ un réel. La fonction constante $x\mapsto c$ a pour dérivée la fonction nulle. Elle est solution de $(E)$ si et seulement si :

   $$0=\dfrac{3}{2}c+2$$

   c'est-à-dire $c=-\dfrac{4}{3}.$ La fonction constante $x\mapsto-\dfrac{4}{3}$ est donc une solution de $(E).$
2. **Affirmation 5 : vraie.**

   Les solutions de $y'=\dfrac{3}{2}y$ sont les fonctions $x\mapsto C\,\mathrm{e}^{\frac{3}{2}x}$, où $C$ est un réel. On ajoute la solution constante trouvée à la question précédente : les solutions de $(E)$ sont les fonctions

   $$x\mapsto C\,\mathrm{e}^{\frac{3}{2}x}-\dfrac{4}{3},\quad\text{où }C\in\mathbb{R}.$$

   La condition $f(0)=0$ donne $C-\dfrac{4}{3}=0$, donc $C=\dfrac{4}{3}.$ Pour tout réel $x$ :

   $$f(x)=\dfrac{4}{3}\,\mathrm{e}^{\frac{3}{2}x}-\dfrac{4}{3}$$

   On dérive :

   $$f'(x)=\dfrac{4}{3}\times\dfrac{3}{2}\,\mathrm{e}^{\frac{3}{2}x}=2\,\mathrm{e}^{\frac{3}{2}x}$$

   Le coefficient directeur de la tangente au point d'abscisse $1$ est $f'(1)=2\,\mathrm{e}^{\frac{3}{2}}.$
