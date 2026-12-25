Dans les années 1920, le mathématicien Vito Volterra étudie les poissons de l'Adriatique. Pendant la Première Guerre mondiale, on a moins pêché ; or la part des prédateurs (requins, raies) dans les prises a augmenté. Pourquoi ? Pour répondre, il écrit des équations qu'Alfred Lotka avait trouvées de son côté.

**Le modèle.** À l'instant ~t~, en années, $x(t)$ est la masse totale des proies et $y(t)$ celle des prédateurs, en milliers de tonnes. Les fonctions ~x~ et ~y~ sont dérivables sur $[0\,;+\infty[$, à valeurs strictement positives, et pour tout $t\geqslant0$ :

$$x'(t)=x(t)\left(2-y(t)\right)$$

$$y'(t)=y(t)\left(x(t)-3\right)$$

**Un système.** Il y a deux fonctions inconnues, ~x~ et ~y~. Chacune apparaît dans les deux équations : on ne peut pas chercher l'une sans l'autre. On parle d'un **système** d'équations différentielles ; une solution est un couple de fonctions. Ici, aucune formule simple ne donne $x(t)$ et $y(t)$. On va pourtant obtenir des résultats précis, sans résoudre.

Pour suivre les deux populations à la fois, on place dans un repère le point de coordonnées $\left(x(t)\,;y(t)\right)$. Quand le temps passe, ce point se déplace.

1. **Une espèce seule.**
   a. Sans prédateurs, la première équation devient $x'=2x$. Donner toutes ses solutions. Que deviennent les proies si $x(0)>0$ ?
   b. Sans proies, que devient la seconde équation ? Donner toutes ses solutions. Que deviennent les prédateurs ?
2. **L'équilibre et les quatre zones.**
   a. Trouver le seul couple de fonctions **constantes**, strictement positives, solution du système. On l'appelle l'équilibre.
   b. Les droites d'équations ~x=3~ et ~y=2~ découpent le repère en quatre zones. Dans chaque zone, dire si les proies augmentent ou diminuent, et de même pour les prédateurs.
   c. Le point part de la zone où ~x>3~ et ~y<2~. Dans quel ordre peut-il traverser les zones ? Raconter ce qui arrive aux deux espèces.
3. **Une quantité qui ne change pas.** Pour tout $t\geqslant0$, on pose :

   $$H(t)=x(t)-3\ln(x(t))+y(t)-2\ln(y(t))$$

   Démontrer que la fonction ~H~ est constante.
4. **Aucune espèce ne disparaît.** On suppose que $x(0)=3$ et $y(0)=1$. Sur $]0\,;+\infty[$, on pose $g(u)=u-3\ln(u)$ et $h(u)=u-2\ln(u)$, de sorte que $H(t)=g(x(t))+h(y(t))$.
   a. Calculer la valeur exacte de $H(t)$.
   b. Démontrer que ~g~ admet un minimum, et le calculer. En déduire que $h(y(t))\leqslant1$ pour tout $t\geqslant0$.
   c. Étudier les variations de ~h~. Démontrer que l'équation ~h(u)=1~ a exactement deux solutions, ~1~ et un réel $\beta$ (lettre grecque « bêta ») supérieur à ~2~. Donner un encadrement de $\beta$ d'amplitude ~0.01~, puis un encadrement de $y(t)$.
   d. Démontrer de même que $g(x(t))\leqslant2+2\ln(2)-3\ln(3)$. La calculatrice indique que l'équation $g(u)=2+2\ln(2)-3\ln(3)$ a deux solutions, environ ~1.723~ et ~4.790~. En déduire un encadrement de $x(t)$, puis conclure.
5. **Les moyennes.** Si une voiture a parcouru $D(t)$ kilomètres au bout de ~t~ heures, sa vitesse est $D'(t)$. Sa vitesse moyenne entre ~0~ et ~T~ est la distance divisée par la durée : $\dfrac{D(T)-D(0)}{T}$. De la même façon, on appelle **moyenne** d'une fonction ~f~ entre ~0~ et ~T~ le nombre $\dfrac{F(T)-F(0)}{T}$, où ~F~ est une primitive de ~f~. Il ne dépend pas de la primitive choisie, car deux primitives diffèrent d'une constante.

   On admet que les populations reviennent à leur valeur de départ au bout d'une durée ~T>0~ : $x(T)=x(0)$ et $y(T)=y(0)$. On note ~X~ une primitive de ~x~ et ~Y~ une primitive de ~y~.
   a. Calculer la dérivée de $t\mapsto\ln(x(t))$. En déduire que la fonction $t\mapsto\ln(x(t))-2t+Y(t)$ est constante.
   b. En comparant les valeurs de cette fonction en ~0~ et en ~T~, calculer la moyenne de ~y~ entre ~0~ et ~T~.
   c. Calculer de même la moyenne de ~x~. Que remarque-t-on ?
6. **L'effet de la pêche.** On pêche les deux espèces de la même façon : les prises sont proportionnelles à chaque population, avec le même coefficient ~p~. À l'instant ~t~, elles valent $p\,x(t)$ pour les proies et $p\,y(t)$ pour les prédateurs, en milliers de tonnes par an. On suppose que ~0<p<2~. Le système devient :

   $$x'=x(2-y)-px$$

   $$y'=y(x-3)-py$$

   a. Écrire ce système sous la forme $x'=x(\ldots-y)$ et $y'=y(x-\ldots)$. On admet que, là aussi, les populations reviennent à leur valeur de départ. En reprenant la question 5, donner les deux moyennes en fonction de ~p~.
   b. Comparer les moyennes pour ~p=1~ et sans pêche. Expliquer alors ce qu'on a observé dans l'Adriatique.
   c. Dans un verger, des coccinelles mangent des pucerons. On répand un insecticide qui tue les deux espèces dans la même proportion. Que prévoit le modèle ?
