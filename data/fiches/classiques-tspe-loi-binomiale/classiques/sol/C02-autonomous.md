Quand on imagine que tous les sets sont joués, le nombre de sets gagnés par A suit une loi binomiale ; il reste à étudier un polynôme.

1. Sur ~3~ sets, une seule joueuse peut en gagner au moins ~2~ ; sur ~5~ sets, une seule peut en gagner au moins ~3~. Dès que la gagnante a ses sets, ceux que l'on ajoute ne permettent pas à l'autre d'en avoir autant. **La gagnante ne change donc pas.**

   On répète ~3~ fois (ou ~5~ fois) la même épreuve, « jouer un set », de façon indépendante. Elle a deux issues : A gagne le set (succès, de probabilité ~p~) ou non. Le nombre ~X~ de sets gagnés par A parmi ~3~ suit donc la loi $\mathcal{B}(3\,;p)$, et le nombre ~Y~ de sets gagnés par A parmi ~5~ suit la loi $\mathcal{B}(5\,;p)$.

   $$\begin{align*} f(p) &= P(X\geqslant 2) \\ &= 3p^2(1-p)+p^3 \\ &= 3p^2-2p^3 \end{align*}$$

   $$\begin{align*} g(p) &= P(Y\geqslant 3) \\ &= 10p^3(1-p)^2+5p^4(1-p)+p^5 \\ &= 10p^3-15p^4+6p^5 \end{align*}$$

2. On met d'abord ~3p^2~ en facteur :

   $$\begin{align*} g(p)-f(p) &= 6p^5-15p^4+12p^3-3p^2 \\ &= 3p^2(2p^3-5p^2+4p-1) \end{align*}$$

   Le nombre ~1~ est racine de ~2p^3-5p^2+4p-1~, car ~2-5+4-1=0~. On factorise par ~p-1~, puis on factorise le trinôme obtenu, dont ~1~ est encore racine :

   $$\begin{align*} 2p^3-5p^2+4p-1 &= (p-1)(2p^2-3p+1) \\ &= (p-1)(p-1)(2p-1) \end{align*}$$

   **Donc $g(p)-f(p)=3p^2(1-p)^2(2p-1)$.** Comme ~0<p<1~, cette différence a le signe de ~2p-1~. Si $p>\dfrac{1}{2}$, le format long avantage A ; si $p<\dfrac{1}{2}$, il avantage B ; si $p=\dfrac{1}{2}$, les deux formats se valent.

   **Le format long avantage toujours la meilleure joueuse.** Sur le graphique, ~p~ est en abscisse.

   ```courbe
   x: 0 ; 1
   y: 0 ; 1
   grille: 0.1 ; 0.1
   axes: x = p ; y = probabilité
   f(x) = 3*x^2-2*x^3   bleu   nom=f
   g(x) = 10*x^3-15*x^4+6*x^5   rouge   nom=g
   taille: grande
   description: Les courbes de f, en bleu, et de g, en rouge, montent de 0 à 1 et se coupent au point de coordonnées 0.5 et 0.5. Avant ce point, la courbe rouge est sous la courbe bleue ; après, elle est au-dessus.
   ```

3. On étudie la fonction ~h~ définie par ~h(p)=g(p)-f(p)~ sur $\left[\dfrac{1}{2}\,;1\right]$. On dérive sa forme développée :

   $$\begin{align*} h'(p) &= 30p^4-60p^3+36p^2-6p \\ &= 6p(5p^3-10p^2+6p-1) \end{align*}$$

   Le nombre ~1~ est racine de ~5p^3-10p^2+6p-1~, car ~5-10+6-1=0~. On factorise :

   $$\begin{align*} h'(p) &= 6p(p-1)(5p^2-5p+1) \\ &= 6p(1-p)(-5p^2+5p-1) \end{align*}$$

   Sur $\left[\dfrac{1}{2}\,;1\right[$, $6p(1-p)$ est strictement positif : ~h'(p)~ a le signe de ~-5p^2+5p-1~. Ce trinôme a pour discriminant ~5~ et pour racines $\dfrac{5-\sqrt{5}}{10}\approx 0.276$ et $\dfrac{5+\sqrt{5}}{10}\approx 0.724$. Il est strictement positif entre ses racines, strictement négatif à l'extérieur. On pose $p_0=\dfrac{5+\sqrt{5}}{10}$. La fonction ~h~ est strictement croissante sur $\left[\dfrac{1}{2}\,;p_0\right]$, puis strictement décroissante sur $[p_0\,;1]$.

   **L'avantage est le plus grand pour $p_0=\dfrac{5+\sqrt{5}}{10}\approx 0.724$.**

   Comme $p_0$ est racine du trinôme, $5p_0(1-p_0)=1$, donc $p_0(1-p_0)=\dfrac{1}{5}$. De plus, $2p_0-1=\dfrac{\sqrt{5}}{5}$. On en déduit :

   $$\begin{align*} h(p_0) &= 3\times\left(\dfrac{1}{5}\right)^2\times\dfrac{\sqrt{5}}{5} \\ &= \dfrac{3\sqrt{5}}{125} \\ &\approx 0.0537 \end{align*}$$

   **La probabilité que A gagne augmente alors d'environ ~0.0537~** : au mieux, le format long ajoute moins de ~5.4~ points de pourcentage aux chances de la meilleure joueuse.
