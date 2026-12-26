Jouer des sets inutiles ne change pas la gagnante, et le nombre de sets gagnés par A suit alors une loi binomiale.

1.
   a. Sur ~3~ sets, une seule des deux joueuses peut en gagner au moins ~2~. Si le match est fini après ~2~ sets, la gagnante a déjà ses ~2~ sets : le troisième set, imaginé, ne peut pas en donner ~2~ à l'autre. **A gagne donc le match exactement quand elle gagne au moins ~2~ des ~3~ sets, c'est-à-dire quand $X\geqslant 2$.**
   b. On répète ~3~ fois la même épreuve, « jouer un set », de façon indépendante. Chaque épreuve a deux issues : A gagne le set (succès, de probabilité ~p~) ou non. ~X~ compte les succès, donc **~X~ suit la loi $\mathcal{B}(3\,;p)$**.
   c. On applique la formule de la loi binomiale :

      $$\begin{align*} f(p) &= P(X=2)+P(X=3) \\ &= 3p^2(1-p)+p^3 \\ &= 3p^2-2p^3 \end{align*}$$

2.
   a. Le raisonnement est le même. Sur ~5~ sets, une seule joueuse peut en gagner au moins ~3~ : A gagne le match exactement quand $Y\geqslant 3$. On répète ~5~ fois la même épreuve, de façon indépendante, donc ~Y~ suit la loi $\mathcal{B}(5\,;p)$. Les coefficients utiles sont $\binom{5}{3}=10$, $\binom{5}{4}=5$ et $\binom{5}{5}=1$ :

      $$\begin{align*} g(p) &= 10p^3(1-p)^2+5p^4(1-p)+p^5 \\ &= 10p^3-20p^4+10p^5 \\ &+5p^4-5p^5+p^5 \\ &= 10p^3-15p^4+6p^5 \end{align*}$$

   b. On remplace ~p~ par sa valeur :

      | $p$ | $f(p)$ | $g(p)$ |
      | --- | --- | --- |
      | $0.5$ | $0.5$ | $0.5$ |
      | $0.6$ | $0.648$ | $0.68256$ |

      **Entre deux joueuses de même force, le format ne change rien.** Si A gagne ~60~ % des sets, elle gagne plus de ~60~ % des matchs, et **le format long l'avantage encore un peu plus**.

3.
   a. On développe l'expression proposée. D'abord, $(1-p)^2(2p-1)=(1-2p+p^2)(2p-1)$, donc :

      $$(1-p)^2(2p-1)=2p^3-5p^2+4p-1$$

      On multiplie par ~3p^2~ :

      $$6p^5-15p^4+12p^3-3p^2$$

      D'autre part :

      $$\begin{align*} g(p)-f(p) &= 10p^3-15p^4+6p^5-3p^2+2p^3 \\ &= 6p^5-15p^4+12p^3-3p^2 \end{align*}$$

      **Les deux expressions sont égales**, donc $h(p)=3p^2(1-p)^2(2p-1)$.
   b. Comme ~0<p<1~, $3p^2(1-p)^2$ est strictement positif : ~h(p)~ a le signe de ~2p-1~.

      Si $p>\dfrac{1}{2}$, alors ~g(p)>f(p)~ : le format long avantage A. Si $p<\dfrac{1}{2}$, alors ~g(p)<f(p)~ : il avantage B. Si $p=\dfrac{1}{2}$, les deux formats se valent.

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

4.
   a. On dérive la forme développée $h(p)=6p^5-15p^4+12p^3-3p^2$ :

      $$\begin{align*} h'(p) &= 30p^4-60p^3+36p^2-6p \\ &= 6p(5p^3-10p^2+6p-1) \end{align*}$$

      On développe aussi :

      $$\begin{align*} &(1-p)(-5p^2+5p-1) \\ &= -5p^2+5p-1+5p^3-5p^2+p \\ &= 5p^3-10p^2+6p-1 \end{align*}$$

      **Donc $h'(p)=6p(1-p)(-5p^2+5p-1)$.**
   b. Sur $\left[\dfrac{1}{2}\,;1\right[$, $6p(1-p)$ est strictement positif : ~h'(p)~ a le signe de ~-5p^2+5p-1~. Le discriminant de ce trinôme est $5^2-4\times(-5)\times(-1)=5$. Ses racines sont :

      $$\dfrac{5-\sqrt{5}}{10}\approx 0.276 \text{ et } \dfrac{5+\sqrt{5}}{10}\approx 0.724$$

      Le trinôme est strictement positif entre ses racines, strictement négatif à l'extérieur. Seule la seconde racine est dans $\left[\dfrac{1}{2}\,;1\right]$. Donc ~h~ est strictement croissante sur $\left[\dfrac{1}{2}\,;p_0\right]$, puis strictement décroissante sur $[p_0\,;1]$.

      **Le maximum est atteint seulement en $p_0=\dfrac{5+\sqrt{5}}{10}\approx 0.724$.**
   c. Comme $p_0$ est une racine du trinôme, $-5p_0^2+5p_0-1=0$. Donc $5p_0(1-p_0)=1$, c'est-à-dire **$p_0(1-p_0)=\dfrac{1}{5}$**.

      De plus, $2p_0-1=\dfrac{5+\sqrt{5}}{5}-1=\dfrac{\sqrt{5}}{5}$. On en déduit :

      $$\begin{align*} h(p_0) &= 3\times\left(\dfrac{1}{5}\right)^2\times\dfrac{\sqrt{5}}{5} \\ &= \dfrac{3\sqrt{5}}{125} \\ &\approx 0.0537 \end{align*}$$

      **Au mieux, le format long ajoute moins de ~5.4~ points de pourcentage aux chances de la meilleure joueuse.** C'est le cas quand elle gagne environ ~72~ % des sets.

5.
   a. Le match dure ~2~ sets si la même joueuse gagne les deux premiers. Les sets sont indépendants :

      $$P(S=2)=p^2+q^2=0.36+0.16=0.52$$

      Sinon, il dure ~3~ sets : $P(S=3)=1-0.52=0.48$.

      $$E(S)=2\times0.52+3\times0.48=2.48$$

      **En format court, un match dure en moyenne ~2.48~ sets.**
   b. Le match dure ~3~ sets si la même joueuse gagne les trois premiers :

      $$P(T=3)=p^3+q^3=0.216+0.064=0.28$$

      Le match dure ~4~ sets si la gagnante gagne exactement deux des trois premiers sets, puis le quatrième. D'après la question 1) b), le nombre de sets gagnés par A parmi les trois premiers suit la loi $\mathcal{B}(3\,;p)$. A en gagne exactement deux avec la probabilité ~3p^2q~ ; de même, B en gagne exactement deux avec la probabilité ~3q^2p~. Le quatrième set est indépendant des trois premiers :

      $$\begin{align*} P(T=4) &= 3p^2q\times p+3q^2p\times q \\ &= 3pq(p^2+q^2) \\ &= 3\times0.24\times0.52 \\ &= 0.3744 \end{align*}$$

   c. Le match dure ~3~, ~4~ ou ~5~ sets, donc :

      $$P(T=5)=1-0.28-0.3744=0.3456$$

      $$\begin{align*} E(T) &= 3\times0.28+4\times0.3744 \\ &+5\times0.3456 \\ &= 4.0656 \end{align*}$$

      **En format long, un match dure en moyenne environ ~4.07~ sets**, soit environ ~1.59~ set de plus. Pour ce prix, les chances de A passent seulement de ~0.648~ à environ ~0.683~.

6. Le raisonnement est encore le même : on imagine que les ~2m-1~ sets sont tous joués. Le nombre de sets gagnés par A suit la loi $\mathcal{B}(2m-1\,;p)$, et A gagne le match exactement quand elle gagne au moins ~m~ sets. On essaie ~m=1~, ~m=2~, et ainsi de suite, jusqu'à atteindre ~0.95~.

   ```python
   from math import comb

   def gagne(m, p):
       n = 2 * m - 1
       q = 1 - p
       s = 0
       for k in range(m, n + 1):
           s = s + comb(n, k) * p**k * q**(n-k)
       return s

   def plus_petit(p):
       m = 1
       while gagne(m, p) < 0.95:
           m = m + 1
       return m

   print(plus_petit(0.6), plus_petit(0.55))
   ```

   Le programme affiche `34 135`.

   Pour ~p=0.6~, **il faut ~34~ sets gagnants**, donc jusqu'à ~67~ sets : A gagne alors avec une probabilité d'environ ~0.9515~, contre environ ~0.9490~ avec ~33~ sets gagnants. Pour ~p=0.55~, **il en faut ~135~**, donc jusqu'à ~269~ sets, pour une probabilité d'environ ~0.9501~. Aucun tournoi ne peut faire gagner presque à coup sûr une joueuse à peine meilleure !
