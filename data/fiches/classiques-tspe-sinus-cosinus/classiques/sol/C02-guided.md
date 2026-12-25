On cherche la plus petite place disponible pendant le tournant : c'est elle qui limite l'échelle.

1.
   a. La distance du point ~C~ au mur extérieur sur lequel s'appuie ~A~ est ~2.56~ m. Dans le triangle rectangle d'hypoténuse $[AC]$, cette distance est le côté opposé à ~\theta~ : $\sin\theta=\dfrac{2.56}{AC}$, donc $AC=\dfrac{2.56}{\sin\theta}$.

      La distance du point ~C~ à l'autre mur extérieur est ~1.08~ m. Le segment qui la mesure est parallèle au premier mur : il fait aussi l'angle ~\theta~ avec $[CB]$. Il est le côté adjacent à ~\theta~ dans le triangle rectangle d'hypoténuse $[CB]$ : $\cos\theta=\dfrac{1.08}{CB}$, donc $CB=\dfrac{1.08}{\cos\theta}$.

      Le point ~C~ est sur $[AB]$, donc **$L(\theta)=AC+CB=\dfrac{2.56}{\sin\theta}+\dfrac{1.08}{\cos\theta}$**.
   b. Quand ~\theta~ tend vers ~0~, $\sin\theta$ tend vers ~0~ en restant strictement positif, donc $\dfrac{2.56}{\sin\theta}$ tend vers $+\infty$. De plus, $\dfrac{1.08}{\cos\theta}$ tend vers ~1.08~. Par somme, **$L(\theta)$ tend vers $+\infty$**.

      Quand ~\theta~ tend vers $\dfrac{\pi}{2}$, $\cos\theta$ tend vers ~0~ en restant strictement positif, donc $\dfrac{1.08}{\cos\theta}$ tend vers $+\infty$. De plus, $\dfrac{2.56}{\sin\theta}$ tend vers ~2.56~. Par somme, **$L(\theta)$ tend aussi vers $+\infty$**.

2.
   a. On utilise la dérivée de $\dfrac{1}{u}$, qui est $-\dfrac{u'}{u^2}$ :

      $$\begin{align*} L'(\theta) &= -\dfrac{2.56\cos\theta}{\sin^2\theta}+\dfrac{1.08\sin\theta}{\cos^2\theta} \\ &= \dfrac{-2.56\cos^3\theta+1.08\sin^3\theta}{\sin^2\theta\cos^2\theta} \\ &= \dfrac{N(\theta)}{\sin^2\theta\cos^2\theta} \end{align*}$$

   b. Sur $\left]0\,;\dfrac{\pi}{2}\right[$, la fonction sinus est strictement croissante et positive. La fonction cube est strictement croissante, donc $1.08\sin^3\theta$ est strictement croissante. La fonction cosinus est strictement décroissante et positive, donc $\cos^3\theta$ est strictement décroissante et $-2.56\cos^3\theta$ est strictement croissante. **La fonction ~N~ est une somme de deux fonctions strictement croissantes : elle est strictement croissante.**
   c. On calcule $\left(\dfrac{3}{5}\right)^2+\left(\dfrac{4}{5}\right)^2=\dfrac{9+16}{25}=1$ : le point est à la distance ~1~ de l'origine, donc **il est sur le cercle trigonométrique**. Ses deux coordonnées sont strictement positives : il est le point image d'un angle $\theta_0$ de $\left]0\,;\dfrac{\pi}{2}\right[$, avec $\cos\theta_0=0.6$ et $\sin\theta_0=0.8$. Donc :

      $$\begin{align*} N(\theta_0) &= 1.08\times0.8^3-2.56\times0.6^3 \\ &= 0.55296-0.55296 \\ &= 0 \end{align*}$$

   d. Le dénominateur $\sin^2\theta\cos^2\theta$ est strictement positif, donc $L'(\theta)$ est du signe de $N(\theta)$. Comme ~N~ est strictement croissante et $N(\theta_0)=0$, $N(\theta)$ est négatif avant $\theta_0$ et positif après.

      ```variation
      variable: \theta
      domain: 0, \theta_0, \pi/2

      sign: L'(\theta)
        0: ||
        0,\theta_0: -
        \theta_0: z
        \theta_0,\pi/2: +
        \pi/2: ||

      variation: L(\theta)
        0: ||, right, +inf, top
        \theta_0: 5, bottom
        \pi/2: ||, left, +inf, top
      ```

      Le minimum est :

      $$L(\theta_0)=\dfrac{2.56}{0.8}+\dfrac{1.08}{0.6}=3.2+1.8=5$$

      **Le minimum de ~L~ est exactement ~5~ mètres.** La touche $\cos^{-1}$ de la calculatrice donne **$\theta_0\approx0.927$ radian, soit environ $53.1^\circ$**.

3.
   a. Pour un angle ~\theta~ donné, la place disponible entre les deux murs extérieurs est $L(\theta)$. Dans cette position, l'échelle tient si sa longueur est au plus $L(\theta)$. **Elle doit tenir pour tous les angles**, et pas seulement pour un seul. Une grande valeur de $L(\theta)$ près de ~0~ ne sert donc à rien si la place manque un peu plus loin : c'est le minimum de ~L~ qui décide, pas son maximum.
   b. L'échelle passe si et seulement si $\ell\leqslant L(\theta)$ pour tout ~\theta~ de $\left]0\,;\dfrac{\pi}{2}\right[$, où $\ell$ est sa longueur. C'est le cas si et seulement si $\ell$ est inférieure ou égale au minimum de ~L~. **La plus longue échelle qui passe à plat mesure ~5~ mètres.**

4.
   a. L'échelle est l'hypoténuse d'un triangle rectangle. Un côté est vertical et mesure ~2.40~ m ; l'autre est la longueur vue de dessus. D'après le théorème de Pythagore, **cette longueur est $\sqrt{\ell^2-2.4^2}$**.
   b. Vue de dessus, l'échelle inclinée tourne comme une échelle à plat de longueur $\sqrt{\ell^2-2.4^2}$. Elle passe si et seulement si cette longueur est au plus ~5~ m.

      Pour $\ell=5.50$ : $\sqrt{30.25-5.76}=\sqrt{24.49}\approx4.95$. **L'échelle de ~5.50~ m passe**, alors qu'à plat elle resterait bloquée.

      Dans le cas général, tous les nombres étant positifs :

      $$\begin{align*} \sqrt{\ell^2-5.76} &\leqslant 5 \\ \ell^2 &\leqslant 30.76 \\ \ell &\leqslant \sqrt{30.76} \end{align*}$$

      Or $\sqrt{30.76}\approx5.546$. On arrondit par défaut, sinon l'échelle serait trop longue : **la longueur maximale est ~5.54~ m, au centimètre près**.

5.
   a. On a $\left(\dfrac{q}{r}\right)^2+\left(\dfrac{p}{r}\right)^2=\dfrac{q^2+p^2}{r^2}=1$ : **le point est sur le cercle trigonométrique**. Ses coordonnées sont strictement positives, donc il est le point image d'un angle $\theta_1$ de $\left]0\,;\dfrac{\pi}{2}\right[$, avec $\cos\theta_1=\dfrac{q}{r}$ et $\sin\theta_1=\dfrac{p}{r}$.

      Le calcul de la question 2) a) donne une dérivée du signe de $q^3\sin^3\theta-p^3\cos^3\theta$. Pour $\theta=\theta_1$ :

      $$q^3\times\dfrac{p^3}{r^3}-p^3\times\dfrac{q^3}{r^3}=0$$

      **L'angle $\theta_1$ annule bien la dérivée de ~L~.**
   b. Comme à la question 2), la dérivée est négative avant $\theta_1$ et positive après : ~L~ a son minimum en $\theta_1$. Ce minimum est :

      $$\begin{align*} L(\theta_1) &= p^3\times\dfrac{r}{p}+q^3\times\dfrac{r}{q} \\ &= (p^2+q^2)r \\ &= r^2\times r=r^3 \end{align*}$$

      D'après la question 3), **la plus longue échelle qui passe à plat mesure ~r^3~ mètres**.

      Si ~p=q~, alors $r=p\sqrt{2}$ et $r^3=2\sqrt{2}\,p^3$. De plus, $\cos\theta_1=\sin\theta_1=\dfrac{1}{\sqrt{2}}$, donc $\theta_1=\dfrac{\pi}{4}$. **Dans deux couloirs de même largeur, la plus longue échelle mesure $2\sqrt{2}$ fois cette largeur**, soit environ ~2.83~ fois.
