L'idée : avec des intérêts simples, on ajoute chaque année la même somme. Avec des intérêts composés, on multiplie chaque année par le même nombre. Sur quatre siècles, la différence est gigantesque.

1.
   a. De 1626 à 2026, il y a ~400~ ans. Chaque année, on ajoute $0.06\times24=1.44$ dollar :

      $$24+400\times1.44=600$$

      **Avec des intérêts simples, le capital est de ~600~ dollars en 2026.**

   b. Une hausse de ~6~ % multiplie le capital par ~1.06~. Le coefficient multiplicateur est le même chaque année : l'évolution est exponentielle. Donc $f(x)=24\times1.06^x$, et :

      $$f(400)=24\times1.06^{400}\approx3.18\times10^{11}$$

      Un milliard est $10^9$. **Avec des intérêts composés, le capital est d'environ ~318~ milliards de dollars en 2026.**

2. $1.06^{12}\approx2.01$ : **en ~12~ ans, le capital double à peu près.**

   ```courbe
   x: 0 ; 65
   y: 0 ; 850
   grille: 12 ; 100
   axes: x = durée (années) ; y = capital (dollars)
   f(x) = 24*1.06^x sur [0 ; 60]   bleu
   points: A(12 ; f(12)), B(24 ; f(24)), C(36 ; f(36)), D(48 ; f(48))
   taille: moyenne
   description: La courbe de f sur 60 ans, qui monte de plus en plus vite. Les points A, B, C et D, d'abscisses 12, 24, 36 et 48, ont pour hauteurs environ 48, 97, 196 et 393. Chaque hauteur est à peu près le double de la précédente.
   ```

   Comme $400\div12\approx33.3$, le capital double environ ~33~ fois en ~400~ ans. On décompose :

   $$\begin{align*} 2^{33} &= 2^{30}\times2^3 \\ &= \left(2^{10}\right)^3\times8 \end{align*}$$

   Or $2^{10}\approx1\,000$ et $1\,000^3=10^9$. Donc $2^{33}$ vaut environ $8\times10^9$, soit ~8~ milliards. On part de ~24~ dollars, et ~24*8=192~. **On trouve environ ~200~ milliards de dollars.** Comme ~318~ milliards, c'est un nombre qui se compte en centaines de milliards : l'ordre de grandeur est le bon.

3. On change seulement le coefficient multiplicateur :

   $$\begin{align*} 24\times1.05^{400} &\approx 7.18\times10^9 \\ 24\times1.07^{400} &\approx 1.36\times10^{13} \end{align*}$$

   **À ~5~ %, le capital est d'environ ~7~ milliards de dollars. À ~7~ %, il est d'environ $13\,600$ milliards.** On divise les coefficients multiplicateurs :

   $$\dfrac{1.07^{400}}{1.05^{400}}\approx1\,896$$

   **Le capital est multiplié par $1\,900$ environ.** Une petite différence de taux devient énorme sur une très longue durée.

4.
   a. On note ~a~ le coefficient multiplicateur annuel cherché, avec ~a>0~. On sait que $1\,700$ milliards est $1.7\times10^{12}$ :

      $$\begin{align*} 24\times a^{400} &= 1.7\times10^{12} \\ a^{400} &= \dfrac{1.7\times10^{12}}{24} \\ a &= \left(\dfrac{1.7\times10^{12}}{24}\right)^{1/400} \end{align*}$$

      La calculatrice donne $a\approx1.06445$. **Le taux est d'environ ~6.4~ % par an.**

   b. **Si le placement rapporte plus de ~6.4~ % par an environ, il vaut plus que le terrain en 2026.** C'est le cas à ~7~ %. **S'il rapporte moins, c'est le terrain qui vaut le plus.** C'est le cas à ~5~ % et à ~6~ %.

      Voici des limites possibles (deux suffisent) :

      - aucun placement n'a rapporté un taux fixe pendant ~400~ ans : il y a eu des guerres, des faillites et des crises ;
      - les prix ont beaucoup augmenté, et il aurait fallu payer des impôts ;
      - le terrain a aussi rapporté des loyers, que le calcul oublie.
