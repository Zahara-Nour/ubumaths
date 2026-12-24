*Aucune justification n'était demandée. Voici comment trouver chaque réponse.*

1. **Réponse c) : $f'(x)=(1-x)\,\mathrm{e}^{-x}$.**

   On écrit $f(x)=x\,\mathrm{e}^{-x}$ et on dérive un produit. La dérivée de $x\mapsto\mathrm{e}^{-x}$ est $x\mapsto-\mathrm{e}^{-x}$, donc :

   $$\begin{array}{rcl}f'(x)&=&1\times\mathrm{e}^{-x}+x\times\left(-\mathrm{e}^{-x}\right)\\
   &=&(1-x)\,\mathrm{e}^{-x}.\end{array}$$
2. **Réponse d) : $f'$ admet un maximum en $x=-1$.**

   La fonction $f''$ est la dérivée de $f'$. On lit son signe sur le graphique : $f''$ est positive sur $[-3\,;\,-1]$, nulle en $-1$, puis négative sur $[-1\,;\,1].$

   Donc $f'$ est croissante sur $[-3\,;\,-1]$, puis décroissante sur $[-1\,;\,1]$ : elle admet un maximum en $-1.$

   Les autres réponses sont fausses. Sur $[-1\,;\,1]$, $f''$ est négative, donc $f$ est concave. Sur $[-2\,;\,-1]$, $f''$ est positive, donc $f$ est convexe et $f'$ est croissante.
3. **Réponse c) : $F(x)=-\dfrac{1}{2}\left(x^2+1\right)\mathrm{e}^{-x^2}$.**

   On dérive la fonction proposée. La dérivée de $x\mapsto\mathrm{e}^{-x^2}$ est $x\mapsto-2x\,\mathrm{e}^{-x^2}$, donc :

   $$\begin{array}{rcl}F'(x)&=&-x\,\mathrm{e}^{-x^2}+x\left(x^2+1\right)\mathrm{e}^{-x^2}\\
   &=&\left(-x+x^3+x\right)\mathrm{e}^{-x^2}\\
   &=&x^3\,\mathrm{e}^{-x^2}\end{array}$$

   On retrouve bien $f(x).$
4. **Réponse b) : $1$.**

   Le numérateur et le dénominateur tendent vers $+\infty$ : c'est une forme indéterminée. Pour $x>0$, on divise les deux par $\mathrm{e}^x$ :

   $$\dfrac{\mathrm{e}^x+1}{\mathrm{e}^x-1}=\dfrac{1+\mathrm{e}^{-x}}{1-\mathrm{e}^{-x}}$$

   Or $\lim\limits_{x\to+\infty}\mathrm{e}^{-x}=0$. Le nouveau numérateur et le nouveau dénominateur tendent donc tous les deux vers $1$, et le quotient aussi.
5. **Réponse c) : $x\mapsto\dfrac{1}{2}\,\mathrm{e}^{2x+1}-\dfrac{1}{2}\,\mathrm{e}+1$.**

   La dérivée de $x\mapsto\mathrm{e}^{2x+1}$ est $x\mapsto2\,\mathrm{e}^{2x+1}$. Les primitives de $f$ sont donc de la forme :

   $$F(x)=\dfrac{1}{2}\,\mathrm{e}^{2x+1}+C,\ \text{où }C\in\mathbb{R}$$

   La condition $F(0)=1$ s'écrit $\tfrac{1}{2}\,\mathrm{e}+C=1$, donc $C=1-\tfrac{1}{2}\,\mathrm{e}.$
6. **Réponse a).**

   Sur le graphique, la courbe de $f$ est au-dessous de ses tangentes jusqu'à l'abscisse $1$ environ, puis au-dessus. La fonction $f$ est donc concave, puis convexe : $f''$ est négative avant $1$, puis positive après $1.$

   Seule la courbe a) correspond. La droite b) donne les signes contraires. La parabole c) est au-dessus de l'axe des abscisses avant $0$, et la parabole d) n'est jamais au-dessous.

   *Remarque :* la parabole c) a les signes de $f'$. En effet, elle s'annule en $0$ et en $2$, là où $f$ change de sens de variation.
