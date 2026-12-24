1. **Affirmation 1 : fausse.**

   On choisit 2 filles parmi 14, puis 2 garçons parmi 10. L'ordre ne compte pas : ce sont des combinaisons.

   - Pour les filles : $\dbinom{14}{2}=\dfrac{14\times13}{2}=91$ choix.
   - Pour les garçons : $\dbinom{10}{2}=\dfrac{10\times9}{2}=45$ choix.

   D'après le principe multiplicatif, le nombre de groupes est :

   $$91\times45=4\,095$$

   Ce n'est pas 272.
2. **Affirmation 2 : juste.**

   La fonction $f$ est dérivable sur $\mathbb{R}$. En dérivant une fonction composée, on obtient, pour tout réel $x$ :

   $$f'(x)=3\times2\cos(2x+\pi)=6\cos(2x+\pi)$$

   Pour $x=\dfrac{\pi}{2}$, on a $2x+\pi=2\pi$. Donc :

   - $f\left(\dfrac{\pi}{2}\right)=3\sin(2\pi)=0$ ;
   - $f'\left(\dfrac{\pi}{2}\right)=6\cos(2\pi)=6$.

   La tangente à $C$ au point d'abscisse $\dfrac{\pi}{2}$ a pour équation :

   $$\begin{array}{rcl}y&=&f'\left(\dfrac{\pi}{2}\right)\left(x-\dfrac{\pi}{2}\right)+f\left(\dfrac{\pi}{2}\right)\\[2mm]
   &=&6\left(x-\dfrac{\pi}{2}\right)+0\\[2mm]
   &=&6x-3\pi.\end{array}$$
3. **Affirmation 3 : fausse.**

   La fonction $F$ est dérivable sur $]0\,;\,+\infty[$ comme produit de fonctions dérivables. Pour tout $x>0$ :

   $$\begin{array}{rcl}F'(x)&=&2\ln(x)+(2x+1)\times\dfrac{1}{x}\\[2mm]
   &=&2\ln(x)+2+\dfrac{1}{x}\end{array}$$

   En particulier, $F'(1)=2\ln(1)+2+1=3$, alors que $f(1)=2$.

   Les fonctions $F'$ et $f$ ne sont pas égales : $F$ n'est pas une primitive de $f$.
4. **Affirmation 4 : fausse.**

   On vérifie si $g$ est solution de $(E_1)$. Pour tout réel $t$, $g'(t)=45\times0{,}06\,\mathrm{e}^{0{,}06t}=2{,}7\,\mathrm{e}^{0{,}06t}$. Donc :

   $$\begin{array}{rcl}g'(t)+0{,}06\,g(t)&=&2{,}7\,\mathrm{e}^{0{,}06t}+2{,}7\,\mathrm{e}^{0{,}06t}+1{,}2\\
   &=&5{,}4\,\mathrm{e}^{0{,}06t}+1{,}2\end{array}$$

   Pour $t=0$, ce nombre vaut $6{,}6$, et non $1{,}2$. La fonction $g$ vérifie bien $g(0)=45+20=65$, mais elle n'est pas solution de $(E_1)$.
5. **Affirmation 5 : juste.**

   Soit $y$ une solution de $(E_2)$. Alors, pour tout réel $x$ :

   $$y'(x)=y(x)+3\,\mathrm{e}^{0{,}4x}$$

   La fonction $y'$ est donc une somme de fonctions dérivables : elle est dérivable, et $y$ est deux fois dérivable. En dérivant cette égalité :

   $$y''(x)=y'(x)+1{,}2\,\mathrm{e}^{0{,}4x}$$

   On remplace $y'(x)$ par son expression :

   $$\begin{array}{rcl}y''(x)&=&y(x)+3\,\mathrm{e}^{0{,}4x}+1{,}2\,\mathrm{e}^{0{,}4x}\\
   &=&y(x)+4{,}2\,\mathrm{e}^{0{,}4x}\end{array}$$

   D'après l'énoncé, la fonction $y$ est positive. De plus, $4{,}2\,\mathrm{e}^{0{,}4x}>0$. Donc $y''(x)>0$ pour tout réel $x$ : la fonction $y$ est convexe sur $\mathbb{R}$.

   *Remarque :* l'énoncé suppose que $y$ est positive sur $\mathbb{R}$, et la preuve utilise cette hypothèse. En réalité, les solutions de $(E_2)$ sont les fonctions $x\mapsto K\,\mathrm{e}^{x}-5\,\mathrm{e}^{0{,}4x}$, avec $K$ réel. Quand $x$ tend vers $-\infty$, elles finissent toutes par être négatives : aucune n'est positive sur $\mathbb{R}$ tout entier. Le jour de l'examen, on s'appuie sur l'hypothèse donnée.
