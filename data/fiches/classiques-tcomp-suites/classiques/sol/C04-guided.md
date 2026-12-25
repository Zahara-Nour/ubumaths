Le signe de la différence de deux termes consécutifs dit quand chaque population augmente ; le programme montre ensuite ce que devient le cycle.

1.
   a. Sans lynx, $u_{n+1}=u_n+0.05u_n=1.05u_n$. **La suite ~(u_n)~ est géométrique de raison ~1.05~**, donc $u_n=40\times1.05^n$. Le nombre de lièvres a doublé quand $1.05^n\geqslant2$. Or $1.05^{14}\approx1.98$ et $1.05^{15}\approx2.08$. **Il a doublé après ~15~ mois.**
   b. Sans lièvres, $v_{n+1}=v_n-0.05v_n=0.95v_n$. **La suite ~(v_n)~ est géométrique de raison ~0.95~**, donc $v_n=10\times0.95^n$. Comme $0<0.95<1$, **$\lim\limits_{n \to +\infty} v_n=0$** : les lynx disparaissent. La moitié a disparu quand $0.95^n\leqslant0.5$. Or $0.95^{13}\approx0.513$ et $0.95^{14}\approx0.488$. **C'est le cas après ~14~ mois.**
   c. Un lynx mange un lièvre quand il le rencontre. Plus il y a de lièvres et plus il y a de lynx, plus il y a de rencontres : si l'une des deux populations double, le nombre de rencontres double aussi. **Le produit $u_n\times v_n$ mesure ces rencontres.** Elles font baisser le nombre de lièvres (signe $-$) et nourrissent les lynx, qui ont plus de petits (signe $+$).

2.
   a. On utilise les deux relations, d'abord avec ~u_0=40~ et ~v_0=10~ :

      $$\begin{align*} u_1 &= 40+2-2=40 \\ v_1 &= 10-0.5+0.4=9.9 \end{align*}$$

      Puis avec ~u_1=40~ et ~v_1=9.9~ :

      $$\begin{align*} u_2 &= 40+2-1.98=40.02 \\ v_2 &= 9.9-0.495+0.396=9.801 \end{align*}$$

   b. On factorise chaque différence :

      $$\begin{align*} u_{n+1}-u_n &= 0.05u_n-0.005u_n\times v_n \\ &= 0.005u_n(10-v_n) \end{align*}$$

      $$\begin{align*} v_{n+1}-v_n &= -0.05v_n+0.001u_n\times v_n \\ &= 0.001v_n(u_n-50) \end{align*}$$

   c. Comme ~u_n>0~, la première différence a le signe de ~10-v_n~. **Les lièvres augmentent quand $v_n<10$**, c'est-à-dire quand il y a moins de ~1000~ lynx. Comme ~v_n>0~, la seconde différence a le signe de ~u_n-50~. **Les lynx augmentent quand $u_n>50$**, c'est-à-dire quand il y a plus de ~50000~ lièvres.
   d. Les deux suites sont constantes si toutes les différences sont nulles. Les populations n'étant pas nulles, il faut ~10-v_n=0~ et ~u_n-50=0~. **L'équilibre est ~u_0=50~ et ~v_0=10~** : ~50000~ lièvres et ~1000~ lynx. Réciproquement, avec ces valeurs, les deux différences sont nulles à chaque étape.

3. On suit les signes de la question 2) c).

   - Il y a peu de lynx et beaucoup de lièvres : les deux populations augmentent.
   - Les lynx dépassent ~10~ : les lièvres diminuent. Tant qu'il reste plus de ~50~ milliers de lièvres, les lynx augmentent encore.
   - Les lièvres passent sous ~50~ : les lynx manquent de nourriture et diminuent aussi.
   - Les lynx passent sous ~10~ : les lièvres augmentent de nouveau. Quand ils dépassent ~50~, le cycle recommence.

   **Le retard.** Les lièvres sont à leur maximum quand les lynx atteignent ~10~. À ce moment, il y a encore plus de ~50~ milliers de lièvres : les lynx sont bien nourris et continuent d'augmenter. **Les lynx n'atteignent leur maximum que plus tard, quand les lièvres sont redescendus à ~50~.**

4.
   a. On calcule les deux nouveaux termes avant de remplacer les anciens. Si on écrivait d'abord `u = ...`, puis `v = ...`, le calcul de `v` utiliserait le nouveau `u`.

      ```python
      u = 40
      v = 10
      U = [u]
      V = [v]
      for n in range(360):
          a = u + 0.05*u - 0.005*u*v
          b = v - 0.05*v + 0.001*u*v
          u, v = a, b
          U.append(u)
          V.append(v)
      for n in range(1, 360):
          if U[n] > U[n-1] and U[n] > U[n+1]:
              print(n, round(U[n], 1))
      ```

      Le programme affiche les rangs `67`, `193` et `320`, avec les valeurs `62.5`, `64.9` et `67.7`. En remplaçant `U` par `V` dans les trois dernières lignes, on obtient les sommets des lynx.

   b. Entre deux sommets des lièvres, il s'écoule ~193-67=126~ mois, puis ~320-193=127~ mois. Pour les lynx, on trouve aussi ~126~ et ~127~ mois. **Un cycle dure environ ~126~ mois, soit dix ans et demi**, ce qui est proche du cycle d'environ dix ans des registres.

      Pour le retard, ~95-67=28~, ~221-193=28~ et ~348-320=28~. **Les lynx atteignent leur sommet ~28~ mois après les lièvres.**

   c. Les sommets montent de cycle en cycle : ~62.5~, ~64.9~, puis ~67.7~ pour les lièvres, alors que l'équilibre est ~50~. De même, ceux des lynx s'éloignent de ~10~. **Sur ces ~360~ mois, les populations ne s'approchent pas de l'équilibre : les oscillations grandissent.** On le voit sur le graphique, où l'on a placé un point tous les ~15~ mois.

      ```courbe
      x: 0 ; 360
      y: 0 ; 80
      droite: 0 ; 16
      grille: 60 ; 10
      axes: x = Mois ; y = Lièvres (milliers) ; droite = Lynx (centaines)
      taille: moyenne
      données: (0 ; 40) ; (15 ; 42.0) ; (30 ; 47.7) ; (45 ; 55.5) ; (60 ; 61.7) ; (75 ; 61.2) ; (90 ; 53.1) ; (105 ; 43.9) ; (120 ; 38.9) ; (135 ; 39.2) ; (150 ; 44.1) ; (165 ; 52.3) ; (180 ; 61.2) ; (195 ; 64.8) ; (210 ; 58.5) ; (225 ; 46.9) ; (240 ; 38.8) ; (255 ; 36.7) ; (270 ; 40.1) ; (285 ; 47.9) ; (300 ; 58.5) ; (315 ; 66.8) ; (330 ; 64.9) ; (345 ; 52.3) ; (360 ; 40.1)   bleu
      données droite: (0 ; 10) ; (15 ; 8.7) ; (30 ; 8.0) ; (45 ; 8.1) ; (60 ; 9.3) ; (75 ; 11.1) ; (90 ; 12.5) ; (105 ; 12.2) ; (120 ; 10.7) ; (135 ; 9.0) ; (150 ; 7.9) ; (165 ; 7.6) ; (180 ; 8.4) ; (195 ; 10.3) ; (210 ; 12.5) ; (225 ; 13.0) ; (240 ; 11.7) ; (255 ; 9.6) ; (270 ; 8.0) ; (285 ; 7.3) ; (300 ; 7.6) ; (315 ; 9.2) ; (330 ; 11.8) ; (345 ; 13.6) ; (360 ; 12.9)   orange
      description: Lièvres et lynx pendant 360 mois, premier modèle. Les deux courbes oscillent ; chaque sommet des lynx suit un sommet des lièvres, et les oscillations grandissent de cycle en cycle.
      ```

5.
   a. On factorise la différence :

      $$\begin{align*} u_{n+1}-u_n &= 0.05u_n\left(1-\dfrac{u_n}{100}\right)-0.005u_n\times v_n \\ &= 0.005u_n\left(10-\dfrac{10u_n}{100}-v_n\right) \\ &= 0.005u_n(10-0.1u_n-v_n) \end{align*}$$

      La relation sur les lynx n'a pas changé : à l'équilibre, on a encore ~u_n=50~. La première différence est nulle si ~10-0.1*50-v_n=0~, donc ~v_n=5~. **Le nouvel équilibre est de ~50~ milliers de lièvres et ~5~ centaines de lynx.**

   b. Les sommets descendent : ~57.7~, ~50.8~, puis ~50.1~. Ils se rapprochent de ~50~. **On conjecture que les oscillations s'amortissent et que les populations se rapprochent de l'équilibre.**

      En poussant le calcul jusqu'au mois ~1200~, on constate qu'à partir du mois ~303~, le nombre de lièvres reste à moins de ~1~ de ~50~ et celui des lynx à moins de ~0.1~ de ~5~. **Ce n'est pas une démonstration** : on n'a calculé qu'un nombre fini de termes, et pour un seul départ.

      ```courbe
      x: 0 ; 600
      y: 0 ; 80
      droite: 0 ; 16
      grille: 100 ; 10
      axes: x = Mois ; y = Lièvres (milliers) ; droite = Lynx (centaines)
      taille: moyenne
      données: (0 ; 40) ; (25 ; 31.5) ; (50 ; 36.6) ; (75 ; 46.8) ; (100 ; 55.3) ; (125 ; 57.7) ; (150 ; 54.8) ; (175 ; 50.7) ; (200 ; 48.1) ; (225 ; 47.8) ; (250 ; 48.9) ; (275 ; 50.1) ; (300 ; 50.7) ; (325 ; 50.7) ; (350 ; 50.3) ; (375 ; 49.9) ; (400 ; 49.8) ; (425 ; 49.8) ; (450 ; 49.9) ; (475 ; 50.0) ; (500 ; 50.1) ; (525 ; 50.1) ; (550 ; 50.0) ; (575 ; 50.0) ; (600 ; 50.0)   bleu
      données droite: (0 ; 10) ; (25 ; 6.7) ; (50 ; 4.4) ; (75 ; 3.5) ; (100 ; 3.7) ; (125 ; 4.4) ; (150 ; 5.1) ; (175 ; 5.5) ; (200 ; 5.4) ; (225 ; 5.1) ; (250 ; 4.9) ; (275 ; 4.8) ; (300 ; 4.9) ; (325 ; 5.0) ; (350 ; 5.0) ; (375 ; 5.1) ; (400 ; 5.0) ; (425 ; 5.0) ; (450 ; 5.0) ; (475 ; 5.0) ; (500 ; 5.0) ; (525 ; 5.0) ; (550 ; 5.0) ; (575 ; 5.0) ; (600 ; 5.0)   orange
      description: Lièvres et lynx pendant 600 mois, second modèle. Les deux courbes oscillent de moins en moins ; à la fin, il y a environ 50 milliers de lièvres et 5 centaines de lynx.
      ```

   c. Avec ~200~, le même calcul donne :

      $$u_{n+1}-u_n=0.005u_n(10-0.05u_n-v_n)$$

      À l'équilibre, on a toujours ~u_n=50~, donc ~v_n=10-0.05*50=7.5~. **L'équilibre est de ~50~ milliers de lièvres et ~7.5~ centaines de lynx.** Il y a toujours ~50000~ lièvres, mais ~750~ lynx au lieu de ~500~. **Ce sont les lynx qui profitent de la nourriture donnée aux lièvres**, pas les lièvres.
