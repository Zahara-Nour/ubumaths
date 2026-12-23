**Partie A**

1. On convertit : $15~\text{g}=15\,000~\text{mg}$ et $50~\text{m}^3=50\,000~\text{L}$. Le chlore se mélange uniformément, donc le taux augmente de :

   $$\dfrac{15\,000}{50\,000}=0{,}3~\text{mg}{\cdot}\text{L}^{-1}.$$
2.
   1. On note $\mathcal{P}(n)$ la propriété : $v_n\leqslant v_{n+1}\leqslant4.$
      - **Initialisation.** $v_0=0{,}7$ et $v_1=0{,}92\times0{,}7+0{,}3=0{,}944$. On a bien $0{,}7\leqslant0{,}944\leqslant4$ : $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $v_n\leqslant v_{n+1}\leqslant4$. On multiplie par $0{,}92$, qui est positif, puis on ajoute $0{,}3$ :

        $$0{,}92v_n+0{,}3\leqslant0{,}92v_{n+1}+0{,}3\leqslant3{,}98$$

        c'est-à-dire $v_{n+1}\leqslant v_{n+2}\leqslant3{,}98$. Comme $3{,}98\leqslant4$, $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout entier naturel $n,$ $v_n\leqslant v_{n+1}\leqslant4$.
   2. D'après la question précédente, la suite $(v_n)$ est croissante et majorée par $4$. Elle converge donc vers un réel $\ell$.

      Quand $n$ tend vers $+\infty$, $v_{n+1}$ tend vers $\ell$ et $0{,}92v_n+0{,}3$ tend vers $0{,}92\ell+0{,}3$. Par unicité de la limite :

      $$\begin{array}{rcl}\ell=0{,}92\ell+0{,}3&\iff&0{,}08\ell=0{,}3\\
      &\iff&\ell=3{,}75\end{array}$$

      La suite $(v_n)$ converge vers $3{,}75$.
3. À long terme, le taux de chlore se rapproche de $3{,}75~\text{mg}{\cdot}\text{L}^{-1}$. Or les piscinistes préconisent un taux compris entre $1$ et $3~\text{mg}{\cdot}\text{L}^{-1}$, et $3{,}75>3$.

   Le taux de chlore ne sera donc pas conforme à la préconisation : il sera trop élevé.
4. La boucle doit continuer tant que $v_n>s$ n'est pas vérifié, c'est-à-dire tant que $v_n\leqslant s$. À chaque tour, on passe au jour suivant et on calcule le nouveau taux.

   ```python
   def alerte_chlore(s):
       n = 0
       v = 0.7
       while v <= s:
           n = n + 1
           v = 0.92*v + 0.3
       return n
   ```
5. À la calculatrice, $v_{16}\approx2{,}95$ et $v_{17}\approx3{,}01$. La suite $(v_n)$ est croissante, donc $17$ est le plus petit entier $n$ tel que $v_n>3$.

   L'instruction `alerte_chlore(3)` renvoie donc `17`.

   **Interprétation :** le taux de chlore dépasse pour la première fois $3~\text{mg}{\cdot}\text{L}^{-1}$, le maximum préconisé, 17 jours après le mercredi 19 juin, c'est-à-dire le samedi 6 juillet.

**Partie B**

1. L'équation $(E)$ est de la forme $y'=ay+b$, avec $a=-0{,}08$ et $b=\dfrac{q}{50}$.

   On cherche une solution particulière constante. Une fonction constante, égale à $k$, a une dérivée nulle. Elle est une solution lorsque :

   $$0=-0{,}08k+\dfrac{q}{50}$$

   c'est-à-dire $k=\dfrac{q}{50\times0{,}08}=\dfrac{q}{4}$.

   Les solutions de l'équation $y'=-0{,}08y$ sont les fonctions $x\mapsto C\,\mathrm{e}^{-0{,}08x}$, où $C$ est un réel. On obtient les solutions de $(E)$ en leur ajoutant la solution constante.

   La fonction $f$ est une solution de $(E)$, donc :

   $$f(x)=C\,\mathrm{e}^{-0{,}08x}+\dfrac{q}{4},\quad\text{où }C\in\mathbb{R}.$$
2.
   1. Comme $-0{,}08<0$, on a $\lim\limits_{x\to+\infty}-0{,}08x=-\infty$, donc $\lim\limits_{x\to+\infty}\mathrm{e}^{-0{,}08x}=0$. Donc :

      $$\lim\limits_{x\to+\infty}f(x)=\dfrac{q}{4}.$$
   2. **Valeur de $q$.** Le taux doit se stabiliser autour de $2$ : la limite de $f$ en $+\infty$ doit être égale à $2$. Donc $\dfrac{q}{4}=2$, d'où $q=8$.

      **Valeur de $C$.** Le mercredi 19 juin correspond à $x=0$, donc $f(0)=0{,}7$. Or :

      $$f(0)=C\,\mathrm{e}^0+\dfrac{8}{4}=C+2$$

      Donc $C+2=0{,}7$, d'où $C=-1{,}3$.

      Les deux conditions sont respectées pour $q=8$ et $C=-1{,}3$ : Alain doit ajouter $8~\text{g}$ de chlore par jour.
