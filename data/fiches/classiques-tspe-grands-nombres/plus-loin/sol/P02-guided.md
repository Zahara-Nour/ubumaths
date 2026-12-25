On traduit « l'aiguille touche une rainure » par une inégalité entre ~x~ et $\theta$ ; la probabilité cherchée devient un quotient de deux aires.

1.
   a. Le milieu de l'aiguille est entre deux rainures voisines, distantes de ~d~. La somme de ses distances à ces deux rainures est ~d~ : la plus petite est donc au plus $\dfrac{d}{2}$. Une distance est positive, donc **$0\leqslant x\leqslant\dfrac{d}{2}$**.

   b. La demi-aiguille, de longueur $\dfrac{a}{2}$, est l'hypoténuse d'un triangle rectangle dont un côté est parallèle aux rainures et l'autre leur est perpendiculaire. Ce dernier est opposé à l'angle $\theta$, ou à l'angle $\pi-\theta$ si $\theta$ est obtus. Or $\sin(\pi-\theta)=\sin(\theta)$. **Sa longueur est donc $\dfrac{a}{2}\sin(\theta)$ dans tous les cas.** Pour $\theta=0$ ou $\theta=\pi$, l'aiguille est parallèle aux rainures et la formule donne bien ~0~.

   c. L'une des deux moitiés de l'aiguille va vers la rainure la plus proche, à la distance ~x~ du milieu. Elle l'atteint si, et seulement si, elle avance d'au moins ~x~ dans cette direction, c'est-à-dire $\dfrac{a}{2}\sin(\theta)\geqslant x$. L'autre rainure est à la distance ~d-x~, qui est supérieure ou égale à ~x~ : si l'aiguille la touche, elle touche aussi la plus proche. **L'aiguille touche donc une rainure si, et seulement si, $x\leqslant\dfrac{a}{2}\sin(\theta)$.**

2.
   a. Le carré a pour aire ~1~, donc chaque probabilité est l'aire d'une partie. Les points tels que $w\leqslant u$ forment la moitié du carré, sous une diagonale : **la probabilité est $\dfrac{1}{2}$**. Les points tels que $w\leqslant u^2$ sont sous une parabole :

      $$\int_0^1u^2\,du=\left[\dfrac{u^3}{3}\right]_0^1=\dfrac{1}{3}$$

      **La probabilité est $\dfrac{1}{3}$.**

   b. **L'aire du rectangle est $\pi\times\dfrac{d}{2}=\dfrac{\pi d}{2}$.** Sur $[0\,;\pi]$, le sinus est positif. Une primitive de $\sin$ est $-\cos$, donc l'aire sous la courbe est :

      $$\begin{align*} \int_0^{\pi}\dfrac{a}{2}\sin(\theta)\,d\theta &= \left[-\dfrac{a}{2}\cos(\theta)\right]_0^{\pi} \\ &= \dfrac{a}{2}+\dfrac{a}{2}=a \end{align*}$$

      **L'aire sous la courbe est ~a~.**

   c. Pour que la partie sous la courbe soit tout entière dans le rectangle, il faut que $\dfrac{a}{2}\sin(\theta)\leqslant\dfrac{d}{2}$ pour tout $\theta$. Le maximum de $\dfrac{a}{2}\sin(\theta)$ est $\dfrac{a}{2}$, atteint en $\dfrac{\pi}{2}$. **La condition $a\leqslant d$ assure que la courbe ne dépasse pas le haut du rectangle.** Voici le cas ~a=d=1~ :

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

   d. On divise les deux aires :

      $$p=\dfrac{a}{\dfrac{\pi d}{2}}=\dfrac{2a}{\pi d}$$

      Quand ~a=d~, **$p=\dfrac{2}{\pi}\approx0.6366$**.

3.
   a. On numérote les petits fils de ~1~ à ~k~, et on note $C_i$ le nombre de contacts du fil numéro ~i~. Sauf dans un cas de probabilité ~0~, le nombre de contacts du fil entier est $C_1+C_2+\ldots+C_k$. Par linéarité de l'espérance :

      $$E(C_1+\ldots+C_k)=E(C_1)+\ldots+E(C_k)=km$$

      **Le nombre moyen de contacts est ~km~.** Les petits fils sont attachés, donc ils ne se comportent pas de façon indépendante, mais **la linéarité de l'espérance n'a pas besoin de l'indépendance**.

   b. Le centre du cercle est entre deux rainures voisines, et le rayon est $\dfrac{d}{2}$. Si le centre est plus proche d'une rainure, il en est à une distance strictement inférieure à $\dfrac{d}{2}$ : le cercle la coupe en deux points. L'autre rainure est à une distance strictement supérieure à $\dfrac{d}{2}$ : il ne la touche pas. Si le centre est au milieu, les deux rainures sont tangentes au cercle : cela fait encore deux points. **Le cercle a toujours exactement deux contacts.**

      Son nombre moyen de contacts est donc ~2~. Sa longueur est $\pi d$, donc $N(\pi d)=c\pi d=2$, et **$c=\dfrac{2}{\pi d}$**.

   c. Sauf dans un cas de probabilité ~0~, l'aiguille a ~1~ contact, avec la probabilité ~p~, ou aucun, avec la probabilité ~1-p~. Son nombre moyen de contacts est donc $1\times p+0\times(1-p)=p$. Comme sa longueur est ~a~ :

      $$p=N(a)=\dfrac{2}{\pi d}\times a=\dfrac{2a}{\pi d}$$

      **On retrouve le résultat de la question 2) d), sans aucune intégrale.**

4.
   a. Les lancers sont indépendants et de même loi, et chacun donne un contact avec la probabilité $p=\dfrac{2}{\pi}$. D'après la loi des grands nombres, la probabilité que $F_n$ s'écarte de ~p~ de plus d'un écart fixé tend vers ~0~. Or $\pi=\dfrac{2}{p}$. **Quand ~n~ est grand, $F_n$ est sans doute proche de ~p~, donc $\dfrac{2}{F_n}$ est sans doute proche de $\pi$.**

   b. On a $\dfrac{1}{4}-p(1-p)=\left(p-\dfrac{1}{2}\right)^2\geqslant0$, donc $p(1-p)\leqslant\dfrac{1}{4}$.

      $F_n$ est la moyenne d'un échantillon de variables d'espérance ~p~ et de variance ~p(1-p)~. L'inégalité de concentration, avec $\delta=0.01$, donne :

      $$\begin{align*} P(|F_n-p|\geqslant0.01) &\leqslant \dfrac{p(1-p)}{n\times0.01^2} \\ &\leqslant \dfrac{1}{4n\times0.0001}=\dfrac{2500}{n} \end{align*}$$

      Il suffit que $\dfrac{2500}{n}\leqslant0.05$, c'est-à-dire $n\geqslant\dfrac{2500}{0.05}=50000$. **~50000~ lancers suffisent.**

   c. On a $\dfrac{2}{\pi}-0.01<F_n<\dfrac{2}{\pi}+0.01$, et ces nombres sont strictement positifs. La fonction inverse est décroissante sur $]0\,;+\infty[$, donc :

      $$\dfrac{2}{\dfrac{2}{\pi}+0.01}<\dfrac{2}{F_n}<\dfrac{2}{\dfrac{2}{\pi}-0.01}$$

      **Donc $\dfrac{2}{F_n}$ est entre ~3.093~ et ~3.192~, environ.** Même avec ~50000~ lancers, on ne garantit pas la première décimale de $\pi$ : cette méthode est très lente.

5.
   a. L'aiguille touche une rainure quand $x\leqslant\dfrac{1}{2}\sin(\theta)$ :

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

   b. Les résultats changent à chaque exécution. Par exemple, si l'on écrit d'abord `from random import seed`, puis `seed(5)`, les deux appels renvoient ~0.6376~ et ~0.63422~. **On obtient $\dfrac{2}{0.6376}\approx3.137$ et $\dfrac{2}{0.63422}\approx3.153$.**

   c. Non : pour tirer l'angle $\theta$ au hasard entre ~0~ et $\pi$, **le programme utilise déjà la valeur de $\pi$**. Il vérifie la formule de la question 2) d), mais il ne découvre pas $\pi$. Avec de vraies aiguilles, en revanche, on n'a pas besoin de connaître $\pi$ pour les lancer.

6.
   a. Ici $p=\dfrac{2}{\pi}\times\dfrac{5}{6}=\dfrac{5}{3\pi}$, donc $\pi=\dfrac{5}{3p}$. On remplace ~p~ par la fréquence $\dfrac{S}{n}$ : **on estime $\pi$ par $\dfrac{5}{3}\times\dfrac{n}{S}$**. Avec les nombres de Lazzarini :

      $$\begin{align*} \dfrac{5}{3}\times\dfrac{3408}{1808} &= \dfrac{5}{3}\times\dfrac{16\times213}{16\times113} \\ &= \dfrac{5\times71}{113} \\ &= \dfrac{355}{113}\approx3.1415929 \end{align*}$$

      Or $\pi\approx3.1415927$ : **les six premières décimales sont justes.**

   b. $\dfrac{5}{3}\times\dfrac{3408}{1807}\approx3.1433$ et $\dfrac{5}{3}\times\dfrac{3408}{1809}\approx3.1399$. Ces deux estimations sont à plus de ~0.001~ de $\pi$.

      L'estimation diminue quand ~S~ augmente. Avec moins de ~1807~ contacts, elle est donc encore plus grande que ~3.1433~ ; avec plus de ~1809~ contacts, elle est encore plus petite que ~3.1399~. **Une seule valeur de ~S~ donne $\pi$ à ~0.001~ près : ~1808~.**

   c. Les ~3408~ lancers sont identiques et indépendants, et ~S~ compte les contacts, donc **~S~ suit la loi $\mathcal{B}\left(3408\,;\dfrac{5}{3\pi}\right)$**.

      Il n'y avait qu'environ ~1.4~ % de chances d'obtenir exactement ~1808~ contacts, et un seul contact de plus ou de moins aurait tout gâché. De plus, la fraction $\dfrac{355}{113}$ était connue depuis longtemps comme une excellente valeur approchée de $\pi$, et l'estimation ne peut lui être égale que si $S=\dfrac{113}{213}n$. Or $3408=16\times213$ : ce nombre de lancers, étrange à première vue, est justement un multiple de ~213~.

      **L'annonce est très suspecte** : le nombre de lancers a sans doute été choisi pour tomber sur $\dfrac{355}{113}$, ou bien l'expérience a été arrêtée au bon moment. Le calcul ne le prouve pas, mais un résultat aussi précis avec si peu de lancers n'est pas crédible.
