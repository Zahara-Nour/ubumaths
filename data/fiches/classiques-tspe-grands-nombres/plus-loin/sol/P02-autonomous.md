On traduit « l'aiguille touche une rainure » par une inégalité entre ~x~ et $\theta$ ; la probabilité cherchée devient un quotient de deux aires.

1. **La condition.** La demi-aiguille, de longueur $\dfrac{a}{2}$, est l'hypoténuse d'un triangle rectangle dont un côté est perpendiculaire aux rainures. Ce côté est opposé à l'angle $\theta$, ou à $\pi-\theta$ si $\theta$ est obtus, et $\sin(\pi-\theta)=\sin(\theta)$. Du milieu à une extrémité, on avance donc de $\dfrac{a}{2}\sin(\theta)$ perpendiculairement aux rainures.

   L'une des deux moitiés va vers la rainure la plus proche, à la distance ~x~ du milieu. Elle l'atteint si, et seulement si, $\dfrac{a}{2}\sin(\theta)\geqslant x$. L'autre rainure est à la distance ~d-x~, supérieure ou égale à ~x~ : si l'aiguille la touche, elle touche aussi la plus proche. **L'aiguille touche une rainure si, et seulement si, $x\leqslant\dfrac{a}{2}\sin(\theta)$.**

   **Les deux aires.** L'aire du rectangle est $\dfrac{\pi d}{2}$. Les points $(\theta\,;x)$ favorables sont ceux situés sous la courbe d'équation $x=\dfrac{a}{2}\sin(\theta)$. Le sinus est positif sur $[0\,;\pi]$, donc leur aire est :

   $$\begin{align*} \int_0^{\pi}\dfrac{a}{2}\sin(\theta)\,d\theta &= \left[-\dfrac{a}{2}\cos(\theta)\right]_0^{\pi} \\ &= \dfrac{a}{2}+\dfrac{a}{2}=a \end{align*}$$

   **L'hypothèse.** Le maximum de $\dfrac{a}{2}\sin(\theta)$ est $\dfrac{a}{2}$, et $\dfrac{a}{2}\leqslant\dfrac{d}{2}$ car $a\leqslant d$. **La courbe ne dépasse donc pas le haut du rectangle**, et toute la partie sous la courbe est dans le rectangle. Voici le cas ~a=d=1~ :

   ```courbe
   x: 0 ; 1.15*pi
   y: 0 ; 0.6
   grille: pi/4 ; 0.1
   f(x) = 0.5*sin(x) sur [0 ; pi]   bleu
   g(x) = 0.5 sur [0 ; pi]   orange pointillé
   aire: f ; 0 ; pi
   axes: x = θ ; y = x
   taille: moyenne
   description: Dans le cas où a = d = 1, la courbe de la moitié du sinus entre 0 et π, en bleu, part de 0, monte jusqu'à 0.5 en π/2, puis redescend à 0. L'aire sous la courbe est colorée. Le haut du rectangle, à la hauteur 0.5, est en orange pointillé : la courbe le touche sans le dépasser.
   ```

   **La probabilité.** On divise les deux aires :

   $$p=\dfrac{a}{\dfrac{\pi d}{2}}=\dfrac{2a}{\pi d}$$

2. **L'estimation.** Ici $p=\dfrac{2}{\pi}\approx0.6366$, donc $\pi=\dfrac{2}{p}$. Les lancers sont indépendants et de même loi. D'après la loi des grands nombres, $F_n$ est sans doute proche de ~p~ quand ~n~ est grand. **On estime donc $\pi$ par $\dfrac{2}{F_n}$.**

   **Le nombre de lancers.** On a $\dfrac{1}{4}-p(1-p)=\left(p-\dfrac{1}{2}\right)^2\geqslant0$, donc $p(1-p)\leqslant\dfrac{1}{4}$. $F_n$ est la moyenne d'un échantillon de variables d'espérance ~p~ et de variance ~p(1-p)~. L'inégalité de concentration, avec $\delta=0.01$, donne :

   $$\begin{align*} P(|F_n-p|\geqslant0.01) &\leqslant \dfrac{p(1-p)}{n\times0.01^2} \\ &\leqslant \dfrac{1}{4n\times0.0001}=\dfrac{2500}{n} \end{align*}$$

   Il suffit que $\dfrac{2500}{n}\leqslant0.05$, c'est-à-dire $n\geqslant50000$. **~50000~ lancers suffisent.**

   **La précision.** Quand $F_n$ est à moins de ~0.01~ de ~p~, on a $\dfrac{2}{\pi}-0.01<F_n<\dfrac{2}{\pi}+0.01$. Ces nombres sont strictement positifs, et la fonction inverse est décroissante sur $]0\,;+\infty[$ :

   $$\dfrac{2}{\dfrac{2}{\pi}+0.01}<\dfrac{2}{F_n}<\dfrac{2}{\dfrac{2}{\pi}-0.01}$$

   **L'estimation est entre ~3.093~ et ~3.192~, environ.** Même avec ~50000~ lancers, on ne garantit pas la première décimale de $\pi$.

   **La simulation.** On prend ~a=d=1~ :

   ```python
   from math import pi, sin
   from random import random
   
   def frequence(n):
       contacts = 0
       for i in range(n):
           x = random() / 2
           theta = pi * random()
           if x <= sin(theta) / 2:
               contacts = contacts + 1
       return contacts / n
   ```

   Les résultats changent à chaque exécution. Par exemple, si l'on écrit d'abord `from random import seed`, puis `seed(5)`, l'appel `frequence(50000)` renvoie ~0.6376~, et $\dfrac{2}{0.6376}\approx3.137$.

   Mais, pour tirer l'angle $\theta$ au hasard entre ~0~ et $\pi$, **le programme utilise déjà la valeur de $\pi$** : il vérifie la formule, il ne découvre pas $\pi$.

3. **La valeur trouvée.** Ici $p=\dfrac{2}{\pi}\times\dfrac{5}{6}=\dfrac{5}{3\pi}$, donc $\pi=\dfrac{5}{3p}$. On note ~S~ le nombre de contacts en ~n~ lancers et on remplace ~p~ par $\dfrac{S}{n}$ : on estime $\pi$ par $\dfrac{5}{3}\times\dfrac{n}{S}$. Lazzarini obtient :

   $$\begin{align*} \dfrac{5}{3}\times\dfrac{3408}{1808} &= \dfrac{5}{3}\times\dfrac{16\times213}{16\times113} \\ &= \dfrac{5\times71}{113} \\ &= \dfrac{355}{113}\approx3.1415929 \end{align*}$$

   Or $\pi\approx3.1415927$ : **les six premières décimales sont justes.**

   **Un contact de plus ou de moins.** $\dfrac{5}{3}\times\dfrac{3408}{1807}\approx3.1433$ et $\dfrac{5}{3}\times\dfrac{3408}{1809}\approx3.1399$. Ces deux estimations sont à plus de ~0.001~ de $\pi$. Comme l'estimation diminue quand ~S~ augmente, les autres valeurs de ~S~ font encore moins bien. **Une seule valeur de ~S~ donne $\pi$ à ~0.001~ près : ~1808~.**

   **Que penser de l'annonce ?** La variable ~S~ suit la loi $\mathcal{B}\left(3408\,;\dfrac{5}{3\pi}\right)$, et il n'y avait qu'environ ~1.4~ % de chances de tomber exactement sur ~1808~. De plus, la fraction $\dfrac{355}{113}$ était connue depuis longtemps comme une excellente valeur approchée de $\pi$, et l'estimation ne peut lui être égale que si $S=\dfrac{113}{213}n$. Or $3408=16\times213$ est justement un multiple de ~213~.

   **L'annonce est très suspecte** : le nombre de lancers a sans doute été choisi pour tomber sur $\dfrac{355}{113}$, ou bien l'expérience a été arrêtée au bon moment. Le calcul ne le prouve pas, mais un résultat aussi précis avec si peu de lancers n'est pas crédible.
