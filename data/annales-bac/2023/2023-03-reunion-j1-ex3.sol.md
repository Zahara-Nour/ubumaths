**Partie A**

*Aucune justification n'était demandée. Voici comment trouver chaque réponse.*

1. **Réponse a) : $\dfrac{11}{4}$.**

   Pour $n=0$ : $u_1=\dfrac{1}{2}\times3+\dfrac{1}{2}\times0+1=\dfrac{5}{2}$.

   Pour $n=1$ : $u_2=\dfrac{1}{2}\times\dfrac{5}{2}+\dfrac{1}{2}\times1+1=\dfrac{11}{4}$.
2. **Réponse b) : géométrique de raison $\dfrac{1}{2}$.**

   Pour tout entier naturel $n$ :

   $$\begin{array}{rcl}v_{n+1}&=&u_{n+1}-(n+1)\\
   &=&\tfrac{1}{2}u_n+\tfrac{1}{2}n+1-n-1\\
   &=&\tfrac{1}{2}u_n-\tfrac{1}{2}n\\
   &=&\tfrac{1}{2}(u_n-n)=\tfrac{1}{2}v_n\end{array}$$
3. **Réponse d) : `U=U/2+i/2+1`.**

   Au premier passage dans la boucle, `i` vaut 0 et `U` contient $u_0$ : on doit calculer $u_1=\dfrac{1}{2}u_0+\dfrac{1}{2}\times0+1$.

   De même, à chaque passage, `U` contient $u_i$ et on calcule $u_{i+1}=\dfrac{1}{2}u_i+\dfrac{1}{2}i+1$. Au dernier passage, `i` vaut $n-1$ : on obtient $u_n$.

**Partie B**

1. On note $\mathcal{P}(n)$ la propriété : $n\leqslant u_n\leqslant n+3$.
   - **Initialisation.** $u_0=3$, et $0\leqslant3\leqslant0+3$ : $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $n\leqslant u_n\leqslant n+3.$ On multiplie par $\dfrac{1}{2}$, qui est positif, puis on ajoute $\dfrac{1}{2}n+1$ à chaque membre. À gauche, on obtient :

     $$\dfrac{1}{2}n+\dfrac{1}{2}n+1=n+1$$

     et à droite :

     $$\dfrac{1}{2}(n+3)+\dfrac{1}{2}n+1=n+\dfrac{5}{2}$$

     Donc $n+1\leqslant u_{n+1}\leqslant n+\dfrac{5}{2}$. Or $n+\dfrac{5}{2}$ est inférieur à $n+4$, c'est-à-dire à $(n+1)+3.$ On a donc $n+1\leqslant u_{n+1}\leqslant(n+1)+3$ : $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $n\leqslant u_n\leqslant n+3$.
2. Pour tout entier naturel $n$, $u_n\geqslant n$. Or $\lim\limits_{n\to+\infty}n=+\infty$. Par comparaison :

   $$\lim\limits_{n\to+\infty}u_n=+\infty.$$
3. Soit $n\geqslant1$. On divise par $n$, qui est strictement positif, l'encadrement de la question 1 :

   $$1\leqslant\dfrac{u_n}{n}\leqslant1+\dfrac{3}{n}$$

   Or $\lim\limits_{n\to+\infty}\left(1+\dfrac{3}{n}\right)=1$. Les deux suites qui encadrent $\left(\dfrac{u_n}{n}\right)$ ont la même limite $1$. D'après le théorème des gendarmes :

   $$\lim\limits_{n\to+\infty}\dfrac{u_n}{n}=1.$$
