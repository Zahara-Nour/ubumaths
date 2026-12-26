On découpe l'eau en couches de plus en plus minces : on obtient une équation différentielle de la forme $y'=ay$. Ses solutions sont des exponentielles, et le logarithme donne les profondeurs cherchées.

1.
   a. Ici, ~k h=0.1*1=0.1~ : **chaque couche absorbe ~10~ % de la lumière qu'elle reçoit**. Elle en laisse passer ~90~ %. Les valeurs successives forment une suite géométrique de premier terme ~100~ et de raison ~0.9~. **Après ~n~ couches, il reste ~100*0.9^n~.**

      La profondeur ~10~ m correspond à ~10~ couches : $100\times0.9^{10}\approx34.87$. **Il reste environ ~34.87~ % de la lumière.**

   b. On multiplie à chaque couche par ~1-0.1h~ :

      | Épaisseur | Absorbé | Couches | Reste à $10$ m |
      | --- | --- | --- | --- |
      | $0.5$ m | $5$ % | $20$ | $100\times0.95^{20}\approx35.85$ |
      | $0.1$ m | $1$ % | $100$ | $100\times0.99^{100}\approx36.60$ |

      **Il reste environ ~35.85~ % avec des couches de ~0.5~ m, et ~36.60~ % avec des couches de ~0.1~ m.** Le résultat change de moins en moins.

   c. La couche reçoit ~L(x)~ et absorbe environ $0.1\,h\,L(x)$. La lumière diminue de cette quantité, donc :

      $$L(x+h)-L(x)\approx-0.1\,h\,L(x)$$

      On divise par ~h~, qui est strictement positif :

      $$\dfrac{L(x+h)-L(x)}{h}\approx-0.1\,L(x)$$

      Plus la couche est mince, meilleure est l'approximation. Quand ~h~ tend vers ~0~, le quotient tend vers $L'(x)$. **La fonction ~L~ vérifie donc l'équation différentielle $L'(x)=-0.1\,L(x)$.**

      Le calcul par couches est la **méthode d'Euler** : on remplace la courbe par de petits segments, en avançant chaque fois de ~h~.

2.
   a. L'équation est de la forme $y'=ay$, avec ~a=-0.1~. Ses solutions sont les fonctions $x\mapsto C e^{-0.1x}$, où ~C~ est un réel. Or ~L(0)=100~, donc $C e^0=100$ et ~C=100~. **Pour tout ~x>=0~, $L(x)=100\,e^{-0.1x}$.**
   b. On a $L(10)=100\,e^{-1}$, soit **$L(10)\approx36.79$**. Les trois résultats de la question 1), ~34.87~, ~35.85~ et ~36.60~, s'en approchent quand les couches s'amincissent. Ils sont un peu trop petits : le calcul par couches fait comme si toute la couche recevait autant de lumière que le haut, donc il absorbe trop.
   c. On a $L'(x)=-0.1\,L(x)=-10\,e^{-0.1x}$, qui est strictement négatif : **~L~ est strictement décroissante**. Quand ~x~ tend vers $+\infty$, $-0.1x$ tend vers $-\infty$, donc $e^{-0.1x}$ tend vers ~0~. **La limite de ~L~ en $+\infty$ est ~0~.**

      Une exponentielle est toujours strictement positive. **Dans ce modèle, la lumière diminue sans jamais s'annuler.**

   d. On résout ~L(x)=50~ :

      $$\begin{align*} 100\,e^{-0.1x} &= 50 \\ e^{-0.1x} &= \dfrac{1}{2} \\ -0.1x &= -\ln(2) \\ x &= 10\ln(2) \end{align*}$$

      Donc **$a=10\ln(2)\approx6.93$ m**. Pour tout ~x>=0~ :

      $$\begin{align*} L(x+a) &= 100\,e^{-0.1x-0.1a} \\ &= 100\,e^{-0.1x}\times e^{-\ln(2)} \\ &= \dfrac{L(x)}{2} \end{align*}$$

      **Tous les ~6.93~ m, la lumière est divisée par ~2~.** À la profondeur ~2a~, soit environ ~13.86~ m, il reste la moitié de la moitié : **~25~ %, et non ~0~**.

3.
   a. On cherche les ~x~ tels que ~L(x)>=1~. La fonction logarithme népérien est strictement croissante, donc :

      $$\begin{align*} 100\,e^{-0.1x} &\geqslant 1 \\ e^{-0.1x} &\geqslant \dfrac{1}{100} \\ -0.1x &\geqslant -\ln(100) \\ x &\leqslant 10\ln(100) \end{align*}$$

      **Dans le lac clair, les algues peuvent vivre jusqu'à $10\ln(100)\approx46.05$ m de profondeur.**

   b. On remplace ~0.1~ par ~k~ dans le raisonnement des questions 1) et 2) : à la profondeur ~x~, il reste $100\,e^{-kx}$. La condition $100\,e^{-kx}\geqslant1$ équivaut à $-kx\geqslant-\ln(100)$. Comme ~k>0~, cela donne $x\leqslant\dfrac{\ln(100)}{k}$. **La profondeur limite est $\dfrac{\ln(100)}{k}$ mètres.** Plus l'eau absorbe, plus elle est petite.
   c. On remplace ~k~ par $\dfrac{1.7}{s}$. La profondeur limite est :

      $$\dfrac{\ln(100)}{k}=\dfrac{\ln(100)}{1.7}\times s\approx2.7\,s$$

      **Les algues peuvent vivre jusqu'à environ ~2.7~ fois la profondeur où le disque disparaît.**

      À la profondeur ~s~, on a ~k s=1.7~. Il reste donc $100\,e^{-1.7}\approx18.3$. **Quelle que soit l'eau, il reste environ ~18.3~ % de la lumière là où le disque disparaît.**

   d. On a $k=\dfrac{1.7}{2}$, soit **~k=0.85~**. La profondeur limite est $\dfrac{\ln(100)}{0.85}\approx5.42$. **Dans cet étang, les algues peuvent vivre jusqu'à environ ~5.42~ m**, contre ~46~ m dans le lac clair.

4.
   a. Sur $[0\,;3]$, ~k=0.5~ et ~T(0)=100~, donc **$T(x)=100\,e^{-0.5x}$**. Au bas de la couche trouble, $T(3)=100\,e^{-1.5}$, soit **$T(3)\approx22.3$**. En ~3~ m, l'eau trouble a absorbé plus des trois quarts de la lumière.
   b. Pour ~x>=3~, l'eau est claire : **$T'(x)=-0.1\,T(x)$**. Donc $T(x)=C e^{-0.1x}$, où ~C~ est un réel. La condition initiale est donnée en ~3~ :

      $$\begin{align*} C e^{-0.3} &= 100\,e^{-1.5} \\ C &= 100\,e^{-1.5}\times e^{0.3} \\ C &= 100\,e^{-1.2} \end{align*}$$

      **Pour tout ~x>=3~, $T(x)=100\,e^{-1.2-0.1x}$.**

   c. Pour ~x>=3~, on résout ~T(x)>=1~ :

      $$\begin{align*} e^{-1.2-0.1x} &\geqslant \dfrac{1}{100} \\ -1.2-0.1x &\geqslant -\ln(100) \\ 0.1x &\leqslant \ln(100)-1.2 \\ x &\leqslant 10\ln(100)-12 \end{align*}$$

      **Après l'orage, les algues peuvent vivre jusqu'à $10\ln(100)-12\approx34.05$ m. Elles ont perdu ~12~ m.**

      Dans l'eau claire, il reste $100\,e^{-1.5}$ quand ~0.1x=1.5~, c'est-à-dire ~x=15~. **Les ~3~ m d'eau trouble absorbent autant que ~15~ m d'eau claire.** C'est comme si l'on avait ajouté ~15-3=12~ m d'eau claire au-dessus des algues.

      ```courbe
      x: 0 ; 50
      y: 0 ; 100
      grille: 5 ; 10
      axes: x = Profondeur (m) ; y = Lumière (%)
      f(x) = 100*e^(-0.1*x) sur [0 ; 50]   bleu nom=L
      g(x) = 100*e^(-0.5*x) sur [0 ; 3]   orange
      h(x) = 100*e^(-1.2-0.1*x) sur [3 ; 50]   orange nom=T
      taille: grande
      description: Deux courbes partent du point (0 ; 100) et descendent vers l'axe des abscisses. En bleu, la lumière L dans le lac clair. En orange, la lumière T après l'orage : elle chute très vite jusqu'à la profondeur 3, où elle vaut environ 22.3, puis descend plus doucement, toujours sous la courbe bleue.
      ```

      La courbe de ~T~ est formée de deux morceaux, qui se rejoignent à la profondeur ~3~. Le second est celui de ~L~, décalé de ~12~ m vers la gauche.

5.
   a. On applique la loi avec chaque coefficient : **$R(x)=100\,e^{-0.35x}$ et $B(x)=100\,e^{-0.02x}$**.

      | Profondeur | Rouge | Bleu |
      | --- | --- | --- |
      | $5$ m | $R(5)\approx17.4$ | $B(5)\approx90.5$ |
      | $20$ m | $R(20)\approx0.09$ | $B(20)\approx67.0$ |

      **À ~20~ m, il reste environ les deux tiers du bleu, et presque plus de rouge.**

      ```courbe
      x: 0 ; 25
      y: 0 ; 100
      grille: 5 ; 10
      axes: x = Profondeur (m) ; y = Lumière (%)
      f(x) = 100*e^(-0.35*x) sur [0 ; 25]   rouge pointillé nom=R
      g(x) = 100*e^(-0.02*x) sur [0 ; 25]   bleu nom=B
      taille: grande
      description: Deux courbes partent du point (0 ; 100). Celle du rouge, R, en pointillé, chute très vite et touche presque l'axe des abscisses à partir de la profondeur 15. Celle du bleu, B, en trait plein, descend lentement et vaut encore environ 61 à la profondeur 25.
      ```

   b. On utilise les propriétés de l'exponentielle :

      $$\dfrac{B(x)}{R(x)}=e^{-0.02x+0.35x}=e^{0.33x}$$

      Ce quotient est supérieur ou égal à ~100~ quand $0.33x\geqslant\ln(100)$, donc quand $x\geqslant\dfrac{\ln(100)}{0.33}$. **À partir d'environ ~13.96~ m, la part de bleu qui reste est au moins ~100~ fois la part de rouge.** Voilà pourquoi tout paraît bleu en profondeur.

   c. À ~20~ m, il reste moins de ~0.1~ % du rouge de la surface. **Le poisson ne renvoie que le rouge, et il n'en reçoit presque plus : il ne renvoie presque aucune lumière et paraît presque noir.**
   d. La lumière de la lampe fait ~1~ m à l'aller et ~1~ m au retour, donc ~2~ m dans l'eau. La fraction de rouge qui reste est $e^{-0.35\times2}=e^{-0.7}\approx0.497$. **Il reste environ ~49.7~ % du rouge de la lampe après ce trajet.** Cette lumière-là n'a pas traversé ~20~ m d'eau : **le plongeur voit réapparaître la couleur rouge du poisson**.
