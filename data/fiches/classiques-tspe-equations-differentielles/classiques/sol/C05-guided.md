L'idée : l'équation contient une racine carrée, mais la fonction $\sqrt{h}$ a une dérivée constante.

1.
   a. Au départ, ~h(0)=2.5~ et $\sqrt{19.6\times2.5}=\sqrt{49}=7$ : **l'eau sort à ~7~ m/s**.

      Le diamètre du réservoir est de ~100~ centimètres, celui du trou de ~2~ centimètres : le premier est ~50~ fois plus grand. Le rapport des aires est le carré du rapport des longueurs, donc **l'aire de la section est $50^2=2500$ fois celle du trou**.
   b. Soit ~s~ l'aire du trou et $\delta$ une petite durée. Le niveau baisse d'environ $-h'(t)\times\delta$, donc le réservoir perd un volume d'environ $2500s\times(-h'(t))\times\delta$. Pendant ce temps, il sort par le trou un volume d'environ $s\times\sqrt{19.6h(t)}\times\delta$. Ces deux volumes sont égaux. On divise par $s\times\delta$, qui n'est pas nul :

      $$-2500h'(t)=\sqrt{19.6h(t)}$$

      Donc **$h'(t)=-\dfrac{1}{2500}\sqrt{19.6h(t)}$**.

2.
   a. Tant que ~h(t)>0~, la fonction $z=\sqrt{h}$ est dérivable, comme composée d'une fonction dérivable et strictement positive avec la fonction racine carrée :

      $$\begin{align*} z'(t) &= \dfrac{h'(t)}{2\sqrt{h(t)}} \\ &= -\dfrac{\sqrt{19.6}\times\sqrt{h(t)}}{2500\times2\sqrt{h(t)}} \\ &= -\dfrac{\sqrt{19.6}}{5000} \end{align*}$$

   b. La fonction ~z~ a une dérivée constante, et $z(0)=\sqrt{2.5}$. Tant que ~h(t)>0~ :

      $$z(t)=\sqrt{2.5}-\dfrac{\sqrt{19.6}}{5000}t$$

      Ce nombre atteint ~0~ quand $t=5000\dfrac{\sqrt{2.5}}{\sqrt{19.6}}$. À cet instant, la hauteur d'eau est nulle. Donc :

      $$\begin{align*} T &= 5000\sqrt{\dfrac{2.5}{19.6}} \\ &= 5000\sqrt{\dfrac{25}{196}} \\ &= 5000\times\dfrac{5}{14} \\ &= \dfrac{12\,500}{7} \end{align*}$$

      **$T=\dfrac{12\,500}{7}\approx1786$ secondes, soit environ ~29~ minutes et ~46~ secondes.**
   c. Comme $T=5000\dfrac{\sqrt{2.5}}{\sqrt{19.6}}$, on a $\dfrac{\sqrt{19.6}}{5000}=\dfrac{\sqrt{2.5}}{T}$. Pour $0\leqslant t<T$ :

      $$z(t)=\sqrt{2.5}\left(1-\dfrac{t}{T}\right)$$

      Or $h(t)=z(t)^2$, donc **$h(t)=2.5\left(1-\dfrac{t}{T}\right)^2$**. L'égalité reste vraie pour ~t=T~, car les deux membres sont nuls.

      Vérification : cette fonction vaut ~2.5~ à l'instant ~0~. De plus, $\dfrac{5}{T}=\dfrac{7}{2500}$ et $1-\dfrac{t}{T}\geqslant0$ sur $[0\,;T]$, donc :

      $$\begin{align*} h'(t) &= -\dfrac{5}{T}\left(1-\dfrac{t}{T}\right) \\ &= -\dfrac{7}{2500}\left(1-\dfrac{t}{T}\right) \\ \sqrt{19.6h(t)} &= \sqrt{49}\left(1-\dfrac{t}{T}\right) \\ &= 7\left(1-\dfrac{t}{T}\right) \end{align*}$$

      On a bien $h'(t)=-\dfrac{1}{2500}\sqrt{19.6h(t)}$.

3.
   a. On cherche ~t~ dans $[0\,;T]$ tel que $h(t)=1.25$. Comme $1-\dfrac{t}{T}\geqslant0$ :

      $$\begin{align*} 2.5\left(1-\dfrac{t}{T}\right)^2 &= 1.25 \\ \left(1-\dfrac{t}{T}\right)^2 &= \dfrac{1}{2} \\ 1-\dfrac{t}{T} &= \dfrac{1}{\sqrt{2}} \\ t &= T\left(1-\dfrac{1}{\sqrt{2}}\right) \end{align*}$$

      **C'est à l'instant $T\left(1-\dfrac{1}{\sqrt{2}}\right)\approx523$ secondes**, soit moins du tiers de ~T~.

      À l'instant $\dfrac{T}{2}$, $h\left(\dfrac{T}{2}\right)=2.5\times\left(\dfrac{1}{2}\right)^2=0.625$. **Il reste ~0.625~ mètre d'eau**, le quart de la hauteur de départ.
   b. Si l'eau sortait toujours à ~7~ m/s, le niveau baisserait toujours à la vitesse $\dfrac{7}{2500}$ m/s. Le réservoir serait vide à l'instant :

      $$2.5\times\dfrac{2500}{7}=\dfrac{6250}{7}\approx893$$

      C'est exactement $\dfrac{T}{2}$. **Le réservoir se viderait deux fois plus vite.** En réalité, plus la hauteur d'eau diminue, plus l'eau sort lentement.

      ```courbe
      x: 0 ; 1800
      y: 0 ; 2.75
      grille: 300 ; 0.5
      f(x) = 2.5*(1-7*x/12500)^2   bleu
      g(x) = 2.5-7*x/2500   orange pointillé
      points: A(523 ; 1.25)
      axes: x = t (s) ; y = hauteur (m)
      taille: moyenne
      description: La hauteur d'eau, en bleu, part de 2.5 et baisse de moins en moins vite jusqu'à 0, atteint vers 1786 secondes. Le point A marque la moitié de la hauteur, vers 523 secondes. La droite, en orange pointillé, a la même pente au départ et atteint 0 vers 893 secondes.
      ```

      En bleu, la hauteur d'eau ; en orange pointillé, ce qu'elle serait si l'eau sortait toujours à la vitesse du départ. Le point ~A~ marque la moitié de la hauteur.

4.
   a. On a $f(T_0)=0$. Pour $0\leqslant t<T_0$, le taux de variation entre ~t~ et $T_0$ est :

      $$\dfrac{f(t)-f(T_0)}{t-T_0}=\dfrac{2.5(T_0-t)^2}{T^2(t-T_0)}=-\dfrac{2.5(T_0-t)}{T^2}$$

      Il tend vers ~0~ quand ~t~ tend vers $T_0$. Pour $t>T_0$, ~f(t)=0~, donc le taux de variation est nul. Les deux limites sont égales à ~0~ : **~f~ est dérivable en $T_0$ et $f'(T_0)=0$**.
   b. Pour $0\leqslant t<T_0$, comme $\dfrac{5}{T}=\dfrac{7}{2500}$ et $T_0-t>0$ :

      $$\begin{align*} f'(t) &= -\dfrac{5}{T}\times\dfrac{T_0-t}{T} \\ &= -\dfrac{7}{2500}\times\dfrac{T_0-t}{T} \\ \sqrt{19.6f(t)} &= 7\times\dfrac{T_0-t}{T} \end{align*}$$

      Donc $f'(t)=-\dfrac{1}{2500}\sqrt{19.6f(t)}$. Pour $t\geqslant T_0$, ~f(t)=0~ et $f'(t)=0$ : l'égalité est encore vraie. **Elle est vraie pour tout $t\geqslant0$.**

      Toutes ces fonctions, une pour chaque $T_0$, vérifient la même équation et finissent par valoir ~0~. **Non, l'équation ne permet pas de savoir depuis quand le réservoir est vide** : des passés différents mènent au même état.

5.
   a. Pendant une petite durée $\delta$, le niveau baisse de $w\times\delta$ : le réservoir perd un volume d'environ $\pi r^2\times w\times\delta$. Il sort par le trou un volume d'environ $s\times\sqrt{19.6h}\times\delta$. Ces volumes sont égaux, donc $\pi r^2 w=s\sqrt{19.6h}$. On isole $\sqrt{h}$, puis on élève au carré :

      $$\begin{align*} \sqrt{h} &= \dfrac{\pi w}{s\sqrt{19.6}}\times r^2 \\ h &= \dfrac{\pi^2 w^2}{19.6s^2}\times r^4 \end{align*}$$

      Les nombres ~w~ et ~s~ sont constants, donc **~h=Kr^4~, avec $K=\dfrac{\pi^2 w^2}{19.6s^2}$**.
   b. On remplace : $0.4=K\times0.2^4=0.0016K$, donc $K=\dfrac{0.4}{0.0016}=250$ et **~h=250r^4~**. À mi-hauteur, ~h=0.2~ et ~r>0~ :

      $$\begin{align*} 250r^4 &= 0.2 \\ r^4 &= 0.0008 \\ r^2 &= \sqrt{0.0008} \\ r &= \sqrt{\sqrt{0.0008}}\approx0.168 \end{align*}$$

      **À mi-hauteur, le rayon est d'environ ~0.168~ mètre**, soit ~16.8~ centimètres.

      ```courbe
      x: -0.25 ; 0.25
      y: 0 ; 0.5
      grille: 0.1 ; 0.1
      f(x) = 250*x^4   bleu
      points: A(0.2 ; 0.4), B(0.168 ; 0.2)
      axes: x = r (m) ; y = h (m)
      taille: moyenne
      description: Le profil de la clepsydre, vu de face : un bol au fond très aplati et aux bords très raides. Le point A est à 0.4 m de hauteur et 0.2 m de l'axe, le point B à 0.2 m de hauteur et environ 0.168 m de l'axe.
      ```

      Le profil de la clepsydre, vu de face, avec l'axe au milieu : ~A~ est au bord, ~B~ à mi-hauteur.

   c. Dix centimètres par heure, c'est ~0.1~ mètre en ~3600~ secondes, donc $w=\dfrac{1}{36\,000}$ m/s. On utilise ~r=0.2~ et ~h=0.4~, avec $\sqrt{19.6\times0.4}=\sqrt{7.84}=2.8$ :

      $$\begin{align*} s &= \dfrac{\pi r^2 w}{\sqrt{19.6h}} \\ &= \dfrac{\pi\times0.04}{36\,000\times2.8} \\ &\approx 1.25\times10^{-6} \end{align*}$$

      Comme ~1~ m² vaut $10^6$ mm², **l'aire du trou est d'environ ~1.25~ mm²**. Le niveau passe de ~40~ centimètres à ~0~ en baissant de ~10~ centimètres par heure : **l'horloge mesure ~4~ heures**, avec des graduations régulières.
