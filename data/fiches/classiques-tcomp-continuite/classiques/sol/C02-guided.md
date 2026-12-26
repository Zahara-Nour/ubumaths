On écrit que la dette est nulle après la dernière mensualité. On ne sait pas résoudre cette équation par une formule : on prouve qu'elle a une seule solution, puis on en calcule une valeur approchée par dichotomie.

1.
   a. Juste après la ~n~-ième mensualité, la dette est $D_n$. Pendant le mois suivant, elle augmente de $tD_n$ : elle devient $D_n+tD_n=(1+t)D_n=qD_n$. On verse alors ~110~ €. **Donc $D_{n+1}=qD_n-110$.**
   b. On applique cette relation trois fois, à partir de $D_0=1200$ :

      $$\begin{align*} D_1 &= 1200q-110 \\ D_2 &= q(1200q-110)-110 \\ &= 1200q^2-110q-110 \\ D_3 &= q(1200q^2-110q-110)-110 \\ &= 1200q^3-110q^2-110q-110 \end{align*}$$

   c. L'égalité $D_{12}=0$ s'écrit :

      $$1200q^{12}=110(q^{11}+q^{10}+\ldots+q+1)$$

      Comme $q\neq0$, on obtient une égalité équivalente en divisant par $q^{12}$. Or $\dfrac{q^{11}}{q^{12}}=\dfrac{1}{q}=v$, $\dfrac{q^{10}}{q^{12}}=v^2$, et ainsi de suite jusqu'à $\dfrac{1}{q^{12}}=v^{12}$. Donc :

      $$1200=110(v+v^2+\ldots+v^{12})$$

      On divise par ~110~ : **$D_{12}=0$ équivaut à $S(v)=\dfrac{1200}{110}=\dfrac{120}{11}$**.

   d. Chaque mois, la somme est multipliée par ~q~. Au bout de ~n~ mois, elle vaut $v^nq^n=\left(\dfrac{1}{q}\right)^nq^n=1$ : **elle vaut ~1~ €**.

      Recevoir ~1~ € dans ~n~ mois équivaut donc à recevoir $v^n$ euros aujourd'hui. L'égalité $1200=110(v+v^2+\ldots+v^{12})$ dit que les douze mensualités, ramenées à leur valeur d'aujourd'hui, valent exactement les ~1200~ € prêtés.

2.
   a. La fonction ~S~ est un polynôme, donc elle est dérivable sur $[0\,;1]$, et :

      $$S'(v)=1+2v+3v^2+\ldots+12v^{11}$$

      Pour tout ~v~ de $[0\,;1]$, tous les termes sont positifs et le premier vaut ~1~, donc $S'(v)>0$. **La fonction ~S~ est strictement croissante sur $[0\,;1]$.**

   b. La fonction ~S~ est dérivable, donc continue sur $[0\,;1]$. Elle est strictement croissante sur cet intervalle. De plus, ~S(0)=0~ et ~S(1)=12~, et $\dfrac{120}{11}\approx10.91$ est compris entre ~0~ et ~12~. D'après le théorème des valeurs intermédiaires, dans le cas strictement monotone, l'équation a une unique solution $\alpha$ dans $[0\,;1]$. Comme ~S(0)~ et ~S(1)~ sont différents de $\dfrac{120}{11}$, **cette solution est dans $]0\,;1[$**.
   c. On a $q=\dfrac{1}{v}$ et ~t=q-1~, donc **$t=\dfrac{1}{v}-1$**. Quand ~v~ diminue dans $]0\,;1]$, son inverse augmente : **le taux ~t~ augmente**.

      À la solution $\alpha$ correspond donc un seul taux mensuel. Il est strictement positif, car $\alpha<1$.

3.
   a. La calculatrice donne $S(0.9)\approx6.458$. Donc $S(0.9)<S(\alpha)<S(1)$. Comme ~S~ est strictement croissante, **$0.9<\alpha<1$**.
   b. La variable `c` est le milieu de l'intervalle. Si $S(c)<\dfrac{120}{11}$, alors $c<\alpha$ : la solution est dans la moitié de droite, et `c` remplace `a`. Sinon, elle est dans la moitié de gauche, et `c` remplace `b`.

      ```python
      def S(v):
          somme = 0
          for k in range(1, 13):
              somme = somme + v**k
          return somme

      a = 0.9
      b = 1
      i = 0
      while b - a > 10**(-6):
          c = (a + b) / 2
          if S(c) < 120/11:
              a = c
          else:
              b = c
          i = i + 1
      print(i, a, b)
      ```

   c. La variable `i` compte les étapes. L'amplitude de départ est ~0.1~, et elle est divisée par ~2~ à chaque étape. La boucle s'arrête dès que l'amplitude est inférieure ou égale à $10^{-6}$. Or :

      $$\begin{align*} \dfrac{0.1}{2^{16}} &\approx 1.5\times10^{-6} \\ \dfrac{0.1}{2^{17}} &\approx 7.6\times10^{-7} \end{align*}$$

      Après ~16~ étapes, l'amplitude est encore trop grande ; après ~17~ étapes, elle convient. **Le programme affiche `i` égal à ~17~.**

   d. Le programme donne $a\approx0.98524399$ et $b\approx0.98524475$. Donc $0.98524<\alpha<0.98525$. Or $t=\dfrac{1}{\alpha}-1$, et ~t~ augmente quand ~v~ diminue :

      $$\dfrac{1}{0.98525}-1<t<\dfrac{1}{0.98524}-1$$

      Donc ~0.01497<t<0.01499~. **Le taux mensuel est d'environ ~1.50~ %.**

4.
   a. Une dette sur laquelle on ne verse rien est multipliée par ~q~ chaque mois, donc par $q^{12}$ en ~12~ mois. Son taux d'augmentation est **$T=q^{12}-1$**.
   b. On garde la précision du programme. Comme $T=\dfrac{1}{v^{12}}-1$, les valeurs affichées pour `a` et `b` donnent toutes les deux $T\approx0.1953$. **Le taux annuel est d'environ ~19.5~ %** : c'est presque le double des ~10~ % annoncés.
   c. Au cours du mois qui suit la ~n~-ième mensualité, les intérêts sont $tD_n$. Le total des intérêts des ~12~ mois est :

      $$\begin{align*} &tD_0+tD_1+\ldots+tD_{11} \\ &=t(D_0+D_1+\ldots+D_{11}) \end{align*}$$

      Ce total vaut ~1320-1200=120~ €. On divise par ~t~ : **$D_0+D_1+\ldots+D_{11}=\dfrac{120}{t}$**.

   d. La dette moyenne au cours des ~12~ mois est :

      $$\dfrac{D_0+D_1+\ldots+D_{11}}{12}=\dfrac{120}{12t}=\dfrac{10}{t}$$

      Avec $t\approx0.014977$, **la dette moyenne est d'environ ~668~ €**.

      Le vendeur compare les ~120~ € d'intérêts à ~1200~ €, comme si l'on devait ~1200~ € pendant toute l'année. **Or on rembourse chaque mois : la dette diminue, et elle vaut en moyenne ~668~ € seulement.** Payer ~120~ € pour une dette moyenne de ~668~ €, c'est bien plus que ~10~ %.

5.
   a. L'achat coûte ~400~ € et on verse ~108~ € tout de suite : il reste ~400-108=292~ €. **La dette de départ est donc de ~292~ €.**

      On verse ensuite trois fois ~100~ €. Comme à la question 1), la dette après le dernier versement est nulle quand :

      $$292q^3-100(q^2+q+1)=0$$

      On divise par $q^3$, qui n'est pas nul : ~292=100(v+v^2+v^3)~. Donc **~v+v^2+v^3=2.92~**.

   b. Pour tout ~v~ de $[0\,;1]$, on pose ~f(v)=v+v^2+v^3~. La fonction ~f~ est un polynôme, donc elle est dérivable, et $f'(v)=1+2v+3v^2>0$ sur $[0\,;1]$. Elle est donc continue et strictement croissante sur $[0\,;1]$. De plus, ~f(0)=0~ et ~f(1)=3~, et ~2.92~ est strictement compris entre ~0~ et ~3~. D'après le théorème des valeurs intermédiaires, dans le cas strictement monotone, **l'équation ~f(v)=2.92~ a une unique solution dans $]0\,;1[$**.
   c. On avance par balayage, avec un pas de plus en plus petit :

      - $f(0.98)\approx2.8816$ et $f(0.99)\approx2.9404$ ;
      - $f(0.986)\approx2.9168$ et $f(0.987)\approx2.9227$ ;
      - $f(0.9865)\approx2.91973$ et $f(0.9866)\approx2.92032$.

      **La solution est comprise entre ~0.9865~ et ~0.9866~.**

   d. On a $t=\dfrac{1}{v}-1$, et ~t~ augmente quand ~v~ diminue. Donc :

      $$\dfrac{1}{0.9866}-1<t<\dfrac{1}{0.9865}-1$$

      On calcule $\dfrac{1}{0.9866}-1\approx0.01358$ et $\dfrac{1}{0.9865}-1\approx0.01368$. **Le taux mensuel est compris entre ~1.35~ % et ~1.37~ %.**

      De même, $T=q^{12}-1=\dfrac{1}{v^{12}}-1$. On calcule $\dfrac{1}{0.9866^{12}}-1\approx0.1757$ et $\dfrac{1}{0.9865^{12}}-1\approx0.1772$. **Le taux annuel est compris entre ~17.5~ % et ~17.8~ %.**

      Les frais sont bien de ~2~ % du prix, mais on les paie pour une dette de ~292~ €, remboursée en trois mois seulement. **L'argument est trompeur : ce crédit est presque aussi cher que celui de l'ordinateur.**
