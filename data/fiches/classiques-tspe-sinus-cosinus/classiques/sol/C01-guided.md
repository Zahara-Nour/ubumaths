On écrit l'aire en fonction de l'angle, puis on étudie le signe de sa dérivée.

1.
   a. Chaque côté est l'hypoténuse, de longueur ~10~, d'un triangle rectangle dont un angle est ~\theta~. La hauteur est donc **$10\sin\theta$**. Chaque triangle ajoute $10\cos\theta$ à la largeur du fond : la largeur de l'ouverture est **$10+20\cos\theta$**.
   b. La section est formée d'un rectangle, de côtés ~10~ et $10\sin\theta$, et de deux triangles rectangles, de côtés de l'angle droit $10\cos\theta$ et $10\sin\theta$. Donc :

      $$\begin{align*} A(\theta) &= 10\times10\sin\theta+2\times\dfrac{10\cos\theta\times10\sin\theta}{2} \\ &= 100\sin\theta+100\sin\theta\cos\theta \\ &= 100\sin\theta\,(1+\cos\theta) \end{align*}$$

   c. On a $A(0)=0$ : la tôle est à plat. Ensuite :

      $$\begin{align*} A\left(\dfrac{\pi}{4}\right) &= 100\times\dfrac{\sqrt{2}}{2}\left(1+\dfrac{\sqrt{2}}{2}\right) \\ &= 50\sqrt{2}+50\approx120.7 \end{align*}$$

      Enfin $A\left(\dfrac{\pi}{2}\right)=100\times1\times(1+0)=100$. **Non** : avec un angle de $\dfrac{\pi}{4}$, la section est plus grande qu'avec des côtés verticaux.

2.
   a. On dérive le produit de $u(\theta)=\sin\theta$ par $v(\theta)=1+\cos\theta$, avec $u'(\theta)=\cos\theta$ et $v'(\theta)=-\sin\theta$ :

      $$\begin{align*} A'(\theta) &= 100(\cos\theta\,(1+\cos\theta)-\sin^2\theta) \\ &= 100(\cos\theta+\cos^2\theta-(1-\cos^2\theta)) \\ &= 100(2\cos^2\theta+\cos\theta-1) \end{align*}$$

   b. On développe $(2\cos\theta-1)(\cos\theta+1)$ : on obtient $2\cos^2\theta+2\cos\theta-\cos\theta-1$, c'est-à-dire $2\cos^2\theta+\cos\theta-1$.

      On retrouve bien l'expression de la question 2) a).
   c. Sur $\left[0\,;\dfrac{\pi}{2}\right]$, $\cos\theta\geqslant0$, donc $\cos\theta+1>0$. Ainsi $A'(\theta)$ est du signe de $2\cos\theta-1$. Or $\cos\dfrac{\pi}{3}=\dfrac{1}{2}$ et la fonction cosinus est strictement décroissante sur $\left[0\,;\dfrac{\pi}{2}\right]$. Donc $2\cos\theta-1$ est positif avant $\dfrac{\pi}{3}$, nul en $\dfrac{\pi}{3}$ et négatif après.

      ```variation
      variable: \theta
      domain: 0, \pi/3, \pi/2

      sign: A'(\theta)
        0,\pi/3: +
        \pi/3: z
        \pi/3,\pi/2: -

      variation: A(\theta)
        0: 0, bottom
        \pi/3: 75\sqrt{3}, top
        \pi/2: 100, bottom
      ```

      L'aire est maximale pour **$\theta=\dfrac{\pi}{3}$**, et elle vaut :

      $$A\left(\dfrac{\pi}{3}\right)=100\times\dfrac{\sqrt{3}}{2}\times\dfrac{3}{2}=75\sqrt{3}\approx129.9$$

      **L'aire maximale est $75\sqrt{3}$ cm², soit environ ~129.9~ cm².**
   d. L'ouverture mesure $10+20\times\dfrac{1}{2}=20$ cm, deux fois le fond. Le milieu de l'ouverture est alors à ~10~ cm des quatre sommets de la section : il la partage en trois triangles équilatéraux de côté ~10~ cm. **La section est la moitié d'un hexagone régulier** de côté ~10~ cm.

      ```figure
      fenetre: -2.6 ; 2.6 ; -0.6 ; 3.8
      taille: moyenne
      description: La section pour le meilleur angle, partagée en trois triangles équilatéraux de côté 10 cm. L'autre moitié de l'hexagone régulier est en pointillés.
      ---
      S0 = point(-2, 1.732, visible=faux)
      S1 = point(-1, 0, visible=faux)
      S2 = point(1, 0, visible=faux)
      S3 = point(2, 1.732, visible=faux)
      S4 = point(1, 3.464, visible=faux)
      S5 = point(-1, 3.464, visible=faux)
      M = point(0, 1.732, visible=faux)
      polygone(S0, S1, S2, S3, couleur="bleu", epaisseur=0, remplissage="bleu", opacite_fond=0.15)
      segment(S0, S3, couleur="bleu", trait="tirets", epaisseur=2)
      segment(S0, S1, couleur="noir", epaisseur=3)
      segment(S1, S2, couleur="noir", epaisseur=3)
      segment(S2, S3, couleur="noir", epaisseur=3)
      segment(M, S1, couleur="bleu", trait="tirets")
      segment(M, S2, couleur="bleu", trait="tirets")
      segment(S3, S4, couleur="gris", trait="pointilles", epaisseur=2)
      segment(S4, S5, couleur="gris", trait="pointilles", epaisseur=2)
      segment(S5, S0, couleur="gris", trait="pointilles", epaisseur=2)
      texte(0, -0.25, "10 cm")
      texte(-1, 1.952, "10 cm")
      texte(1, 1.952, "10 cm")
      ```

      En pointillés, l'autre moitié de l'hexagone.

3. En une seconde, l'eau avance de ~50~ cm. Le volume qui passe est celui d'un prisme de base $75\sqrt{3}$ cm² et de hauteur ~50~ cm :

   $$75\sqrt{3}\times50\approx6495$$

   Il passe environ $6495$ cm³ par seconde, soit **environ ~6.5~ L par seconde**.

4.
   a. Le fond a pour largeur ~30-2x~, en cm. La hauteur est $x\sin\theta$, et chaque triangle rectangle a une base de $x\cos\theta$. Donc :

      $$\begin{align*} B(x) &= (30-2x)x\sin\theta+x\cos\theta\times x\sin\theta \\ &= 30x\sin\theta-2x^2\sin\theta+x^2\sin\theta\cos\theta \\ &= 30x\sin\theta-x^2\sin\theta\,(2-\cos\theta) \end{align*}$$

   b. Pour ~\theta~ fixé, $B(x)$ est un polynôme du second degré ~ax^2+bx~, avec $a=-\sin\theta\,(2-\cos\theta)$ et $b=30\sin\theta$. Comme $\sin\theta>0$ et $2-\cos\theta>0$, on a ~a<0~ : il a un maximum, atteint en :

      $$-\dfrac{b}{2a}=\dfrac{30\sin\theta}{2\sin\theta\,(2-\cos\theta)}=\dfrac{15}{2-\cos\theta}$$

      Comme $0\leqslant\cos\theta<1$, on a $1<2-\cos\theta\leqslant2$. Cette valeur est donc au moins égale à ~7.5~ et strictement inférieure à ~15~ : elle convient. Le maximum d'un polynôme ~ax^2+bx~ est $-\dfrac{b^2}{4a}$ :

      $$\dfrac{900\sin^2\theta}{4\sin\theta\,(2-\cos\theta)}=\dfrac{225\sin\theta}{2-\cos\theta}=225\,g(\theta)$$

   c. On dérive le quotient :

      $$\begin{align*} g'(\theta) &= \dfrac{\cos\theta\,(2-\cos\theta)-\sin\theta\times\sin\theta}{(2-\cos\theta)^2} \\ &= \dfrac{2\cos\theta-(\cos^2\theta+\sin^2\theta)}{(2-\cos\theta)^2} \\ &= \dfrac{2\cos\theta-1}{(2-\cos\theta)^2} \end{align*}$$

      Le dénominateur est strictement positif, donc $g'(\theta)$ est du signe de $2\cos\theta-1$. D'après la question 2) c), ~g~ est croissante jusqu'à $\dfrac{\pi}{3}$, puis décroissante : **$g(\theta)$ est maximal pour $\theta=\dfrac{\pi}{3}$**.
   d. Quel que soit l'angle, l'aire ne dépasse pas $225\,g(\theta)$, qui ne dépasse pas $225\,g\left(\dfrac{\pi}{3}\right)$. On atteint cette valeur pour $\theta=\dfrac{\pi}{3}$ et :

      $$x=\dfrac{15}{2-\frac{1}{2}}=10$$

      Le fond mesure alors $30-2\times10=10$ cm. **Le meilleur pliage est bien celui des trois bandes égales, avec un angle de $\dfrac{\pi}{3}$.**

5. Le demi-cercle a pour longueur ~30~ cm. Si ~R~ est son rayon, $\pi R=30$, donc $R=\dfrac{30}{\pi}\approx9.5$ cm. L'aire de la section est :

   $$\dfrac{\pi R^2}{2}=\dfrac{\pi}{2}\times\dfrac{900}{\pi^2}=\dfrac{450}{\pi}\approx143.2$$

   Elle vaut **environ ~143.2~ cm²**. Or $\dfrac{143.2}{129.9}\approx1.10$ : **la gouttière arrondie est meilleure que tous ces pliages, avec environ $10\,\%$ d'aire en plus**.
