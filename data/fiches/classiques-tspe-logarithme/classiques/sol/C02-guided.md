Monter d'un intervalle, c'est multiplier la fréquence. Le logarithme change ces multiplications en additions : il permet de compter les demi-tons.

1.
   a. Douze demi-tons font une octave : multiplier ~12~ fois de suite par ~q~ revient à multiplier par ~2~. Donc **$q^{12}=2$**. Comme ~q>0~, on prend le logarithme : $12\ln(q)=\ln(2)$, donc $\ln(q)=\dfrac{\ln(2)}{12}$. Ainsi **$q=\mathrm{e}^{\frac{\ln(2)}{12}}$**, et c'est $2^{\frac{1}{12}}$ par définition. La calculatrice donne **$q\approx1.0595$**.
   b. Monter d'un demi-ton multiplie la fréquence par ~q~ : la suite ~(f_n)~ est géométrique de raison ~q~ et de premier terme $f_0=440$. Descendre d'un demi-ton divise par ~q~ : la même formule vaut pour ~n<0~. **Pour tout entier ~n~, $f_n=440\times q^n$.**
   c. $f_3=440\times2^{\frac{3}{12}}\approx523.25$ et $f_7=440\times2^{\frac{7}{12}}\approx659.26$. Enfin, $f_{-12}=\dfrac{440}{q^{12}}=\dfrac{440}{2}=220$. **Le do est à environ ~523.25~ Hz, le mi à environ ~659.26~ Hz et le la grave à ~220~ Hz.**

2.
   a. On a $q^n=\mathrm{e}^{n\ln(q)}$, donc $\ln(q^n)=\dfrac{n\ln(2)}{12}$. Deux réels strictement positifs sont égaux si et seulement si leurs logarithmes sont égaux :

      $$\begin{align*} q^n=r &\iff \dfrac{n\ln(2)}{12}=\ln(r) \\ &\iff n=\dfrac{12\ln(r)}{\ln(2)} \end{align*}$$

   b. Pour la quinte, $\dfrac{12\ln(3/2)}{\ln(2)}\approx7.020$. Pour la tierce, $\dfrac{12\ln(5/4)}{\ln(2)}\approx3.863$. **La quinte juste vaut environ ~7.020~ demi-tons et la tierce majeure environ ~3.863~ demi-tons.**
   c. $q^7\approx1.4983$, au lieu de ~1.5~ : **la quinte du piano est presque juste**, à peine trop basse. $q^4\approx1.2599$, au lieu de ~1.25~ : **la tierce du piano est nettement trop haute**, de presque ~0.14~ demi-ton.

3.
   a. On calcule :

      $$\dfrac{(3/2)^{12}}{2^7}=\dfrac{3^{12}}{2^{19}}=\dfrac{531\,441}{524\,288}\approx1.0136$$

      L'écart, en demi-tons, est :

      $$\dfrac{12}{\ln(2)}\ln\left(\dfrac{531\,441}{524\,288}\right)\approx0.235$$

      **Après douze quintes justes, on arrive presque un quart de demi-ton trop haut.**
   b. On multiplie les deux membres par ~2^a~ : $3^a=2^b\times2^a=2^{a+b}$. Or ~3^a~ est un produit de nombres impairs, donc il est impair. Comme $a+b\geqslant1$, $2^{a+b}$ est pair. Un nombre ne peut pas être à la fois pair et impair : **c'est impossible**.

      Monter de ~a~ quintes justes ne donne donc jamais un nombre entier ~b~ d'octaves. **Le cycle des quintes justes ne se referme jamais.**
   c. Un degré multiplie la fréquence par $2^{\frac{1}{N}}$. Si ~k~ degrés donnaient une quinte exacte, on aurait $2^{\frac{k}{N}}=\dfrac{3}{2}$, avec ~k>0~ puisque $\dfrac{3}{2}>1$. On élève à la puissance ~N~ : $2^k=\left(\dfrac{3}{2}\right)^N$. D'après la question précédente, avec ~a=N~ et ~b=k~, c'est impossible. **Aucune gamme à degrés égaux ne contient de quinte exacte.**

4.
   a. Soit ~x~ le nombre de degrés. On cherche ~x~ tel que $2^{\frac{x}{N}}=\dfrac{3}{2}$, c'est-à-dire $\dfrac{x}{N}\ln(2)=\ln\left(\dfrac{3}{2}\right)$. Donc **$x=N\times\dfrac{\ln(3/2)}{\ln(2)}$**.
   b. L'écart est $|k-x|$ degrés. L'octave contient ~N~ degrés et ~12~ demi-tons : un degré vaut $\dfrac{12}{N}$ demi-tons. Donc :

      $$\delta_N=\dfrac{12}{N}|k-x|=12\left|\dfrac{k}{N}-\dfrac{x}{N}\right|$$

      Comme $\dfrac{x}{N}=\dfrac{\ln(3/2)}{\ln(2)}$, **c'est la formule annoncée**. Ce nombre vaut environ ~0.58496~.

      | $N$ | $5$ | $7$ | $12$ | $19$ |
      | --- | --- | --- | --- | --- |
      | $k$ | $3$ | $4$ | $7$ | $11$ |
      | $\delta_N$ | $0.180$ | $0.162$ | $0.020$ | $0.072$ |

   c. On écrit l'écart de la question précédente, puis on le compare au meilleur écart déjà trouvé :

      ```python
      from math import log

      quinte = log(3 / 2) / log(2)
      record = 12
      for N in range(1, 61):
          k = round(N * quinte)
          ecart = 12 * abs(k / N - quinte)
          if ecart < record:
              record = ecart
              print(N, k, round(ecart, 4))
      ```

      Le programme affiche :

      | $N$ | $k$ | écart |
      | --- | --- | --- |
      | $1$ | $1$ | $4.9804$ |
      | $2$ | $1$ | $1.0196$ |
      | $3$ | $2$ | $0.9804$ |
      | $5$ | $3$ | $0.1804$ |
      | $7$ | $4$ | $0.1624$ |
      | $12$ | $7$ | $0.0196$ |
      | $29$ | $17$ | $0.0149$ |
      | $41$ | $24$ | $0.0048$ |
      | $53$ | $31$ | $0.0007$ |

      Avec ~12~ degrés, l'écart est huit fois plus petit qu'avec ~7~. Pour faire mieux, il faut au moins ~29~ degrés, et le gain est faible. **Le nombre ~12~ est un excellent compromis** : une quinte presque juste, avec peu de touches.

5.
   a. Quand on appuie sur la frette ~n~, la longueur qui vibre est $65-d_n$. La fréquence est inversement proportionnelle à cette longueur : multiplier la fréquence par ~q^n~ revient à diviser la longueur par ~q^n~. Donc :

      $$65-d_n=\dfrac{65}{q^n}=65\times2^{-\frac{n}{12}}$$

      Ainsi **$d_n=65\left(1-2^{-\frac{n}{12}}\right)$**.
   b. $d_1\approx3.65$, $d_5\approx16.31$, $d_7\approx21.62$ et $d_{12}=65\left(1-\dfrac{1}{2}\right)=32.5$, en centimètres. **La douzième frette est au milieu de la corde** : la moitié de la corde donne l'octave.

      ```figure
      fenetre: -0.8 ; 13.6 ; -1.2 ; 2.5
      taille: grande
      description: Une corde horizontale de 65 cm, du sillet à gauche au chevalet à droite. Les frettes 1 à 12 sont de plus en plus serrées ; la frette 12 est au milieu de la corde.
      ---
      segment(point(0, 0, visible=faux), point(0, 1.2, visible=faux), couleur="noir", epaisseur=4)
      segment(point(13, 0.2, visible=faux), point(13, 1, visible=faux), couleur="noir", epaisseur=4)
      segment(point(0, 0, visible=faux), point(6.5, 0, visible=faux), couleur="gris")
      segment(point(0, 1.2, visible=faux), point(6.5, 1.2, visible=faux), couleur="gris")
      segment(point(0, 0.6, visible=faux), point(13, 0.6, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0.73, 0, visible=faux), point(0.73, 1.2, visible=faux), couleur="orange")
      texte(0.73, -0.4, "1", couleur="orange")
      segment(point(1.418, 0, visible=faux), point(1.418, 1.2, visible=faux), couleur="orange")
      segment(point(2.068, 0, visible=faux), point(2.068, 1.2, visible=faux), couleur="orange")
      texte(2.068, -0.4, "3", couleur="orange")
      segment(point(2.682, 0, visible=faux), point(2.682, 1.2, visible=faux), couleur="orange")
      segment(point(3.261, 0, visible=faux), point(3.261, 1.2, visible=faux), couleur="orange")
      texte(3.261, -0.4, "5", couleur="orange")
      segment(point(3.808, 0, visible=faux), point(3.808, 1.2, visible=faux), couleur="orange")
      segment(point(4.324, 0, visible=faux), point(4.324, 1.2, visible=faux), couleur="orange")
      texte(4.324, -0.4, "7", couleur="orange")
      segment(point(4.811, 0, visible=faux), point(4.811, 1.2, visible=faux), couleur="orange")
      segment(point(5.27, 0, visible=faux), point(5.27, 1.2, visible=faux), couleur="orange")
      texte(5.27, -0.4, "9", couleur="orange")
      segment(point(5.704, 0, visible=faux), point(5.704, 1.2, visible=faux), couleur="orange")
      segment(point(6.113, 0, visible=faux), point(6.113, 1.2, visible=faux), couleur="orange")
      segment(point(6.5, 0, visible=faux), point(6.5, 1.2, visible=faux), couleur="orange", epaisseur=3)
      texte(6.5, -0.4, "12", couleur="orange")
      texte(0.1, 1.6, "sillet", couleur="noir")
      texte(12.5, 1.6, "chevalet", couleur="noir")
      ```

   c. On calcule :

      $$\begin{align*} d_{n+1}-d_n &= 65\left(2^{-\frac{n}{12}}-2^{-\frac{n+1}{12}}\right) \\ &= 65\left(1-2^{-\frac{1}{12}}\right)\times2^{-\frac{n}{12}} \end{align*}$$

      Or $2^{-\frac{n}{12}}=\left(2^{-\frac{1}{12}}\right)^n$. **Les écarts forment une suite géométrique de raison $2^{-\frac{1}{12}}\approx0.944$ et de premier terme $d_1\approx3.65$.** La raison est comprise entre ~0~ et ~1~ et le premier terme est positif : les frettes sont de plus en plus serrées.
