*Aucune justification n'était demandée. Voici comment trouver chaque réponse.*

1. **Réponse a) : $y=7(x-1)$.**

   La fonction $g$ est dérivable sur $]0\,;\,+\infty[$ comme somme de fonctions dérivables. Pour tout réel $x>0$ :

   $$g'(x)=2x+2+\dfrac{3}{x^2}$$

   On calcule $g(1)=1+2-3=0$ et $g'(1)=2+2+3=7$. La tangente au point d'abscisse $1$ a pour équation $y=g'(1)(x-1)+g(1)$, c'est-à-dire $y=7(x-1)$.
2. **Réponse b) : la limite est $3$.**

   Le numérateur et le dénominateur tendent vers $+\infty$ : c'est une forme indéterminée. Pour $n\geqslant1$, on met $n$ en facteur au dénominateur :

   $$v_n=\dfrac{3n}{n\left(1+\tfrac{2}{n}\right)}=\dfrac{3}{1+\tfrac{2}{n}}$$

   Comme $\lim\limits_{n\to+\infty}\dfrac{2}{n}=0$, on obtient $\lim\limits_{n\to+\infty}v_n=3$.
3. **Réponse c) : $0{,}1115$.**

   À chaque tirage, la probabilité d'obtenir une boule noire est $\dfrac{6}{10}=0{,}6$. Les tirages se font avec remise, donc ils sont identiques et indépendants. Le nombre $X$ de boules noires obtenues en 10 tirages suit la loi binomiale de paramètres $n=10$ et $p=0{,}6$.

   Avoir 4 boules noires et 6 boules rouges, c'est réaliser l'évènement $X=4$ :

   $$P(X=4)=\binom{10}{4}\times0{,}6^4\times0{,}4^6$$

   À la calculatrice, $P(X=4)\approx0{,}1115$.
4. **Réponse b) : la limite est $+\infty$.**

   $\lim\limits_{x\to+\infty}3\,\mathrm{e}^x=+\infty$ et $\lim\limits_{x\to+\infty}(-x)=-\infty$ : c'est une forme indéterminée. Pour $x>0$, on met $x$ en facteur :

   $$f(x)=x\left(3\times\dfrac{\mathrm{e}^x}{x}-1\right)$$

   Par croissances comparées, $\lim\limits_{x\to+\infty}\dfrac{\mathrm{e}^x}{x}=+\infty$. La parenthèse tend donc vers $+\infty$ et, par produit, $\lim\limits_{x\to+\infty}f(x)=+\infty$.
5. **Réponse b) : environ 8 heures.**

   Un code est une liste de 8 signes, chacun choisi parmi 36, avec répétitions possibles. Il y a donc $36^8$ codes, soit $2\,821\,109\,907\,456$.

   Dans le pire des cas, le logiciel les teste tous, à raison de $10^8$ codes par seconde :

   $$\dfrac{36^8}{10^8}\approx28\,211$$

   Il faut donc au maximum environ $28\,211$ secondes. Comme une heure compte $3\,600$ secondes, on divise :

   $$\dfrac{28\,211}{3\,600}\approx7{,}8$$

   Le logiciel découvre le code en 8 heures environ au maximum.
