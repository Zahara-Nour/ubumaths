Le signe de la différence de deux termes consécutifs dit quand chaque population augmente ; le programme montre ensuite ce que devient le cycle.

1. **Le rôle des termes.** Chaque mois, les lièvres augmentent de ~5~ % grâce aux naissances (terme $0.05u_n$), et les lynx diminuent de ~5~ % quand ils n'ont rien à manger (terme $-0.05v_n$). Le produit $u_n\times v_n$ mesure les rencontres : plus il y a de lièvres et de lynx, plus elles sont nombreuses. Elles font baisser le nombre de lièvres (terme $-0.005u_n\times v_n$) et nourrissent les lynx, qui ont plus de petits (terme $+0.001u_n\times v_n$).

   **Sans lynx**, $u_{n+1}=1.05u_n$ : la suite est géométrique et $u_n=40\times1.05^n$. Comme $1.05>1$, les lièvres seraient de plus en plus nombreux, sans limite. Or $1.05^{14}\approx1.98$ et $1.05^{15}\approx2.08$. **Ils auraient doublé après ~15~ mois.**

   **Sans lièvres**, $v_{n+1}=0.95v_n$ : la suite est géométrique et $v_n=10\times0.95^n$. Comme $0<0.95<1$, elle tend vers ~0~ : les lynx disparaîtraient. Or $0.95^{13}\approx0.513$ et $0.95^{14}\approx0.488$. **La moitié aurait disparu après ~14~ mois.**

2. On factorise les deux différences :

   $$\begin{align*} u_{n+1}-u_n &= 0.05u_n-0.005u_n\times v_n \\ &= 0.005u_n(10-v_n) \end{align*}$$

   $$\begin{align*} v_{n+1}-v_n &= -0.05v_n+0.001u_n\times v_n \\ &= 0.001v_n(u_n-50) \end{align*}$$

   Comme ~u_n~ et ~v_n~ sont strictement positifs, **les lièvres augmentent quand $v_n<10$, et les lynx augmentent quand $u_n>50$**. Les populations restent constantes si les deux différences sont nulles : **l'équilibre est ~u_0=50~ et ~v_0=10~**, soit ~50000~ lièvres et ~1000~ lynx.

   **Le cycle.** Partons d'un moment où il y a peu de lynx et beaucoup de lièvres.

   - Les deux populations augmentent, jusqu'à ce que les lynx dépassent ~10~.
   - Les lièvres diminuent alors. Tant qu'ils sont plus de ~50~, les lynx augmentent encore.
   - Les lièvres passent sous ~50~ : les lynx diminuent aussi.
   - Les lynx passent sous ~10~ : les lièvres augmentent de nouveau, et le cycle recommence.

   **Le retard.** Les lièvres sont à leur maximum quand les lynx atteignent ~10~. Il reste alors plus de ~50~ milliers de lièvres : les lynx, bien nourris, continuent d'augmenter. **Leur maximum vient plus tard, quand les lièvres sont redescendus à ~50~.**

3. On calcule les deux nouveaux termes avant de remplacer les anciens : $v_{n+1}$ dépend de ~u_n~, et non de $u_{n+1}$.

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

   Entre deux sommets des lièvres, il s'écoule ~193-67=126~ mois, puis ~320-193=127~ mois ; on trouve les mêmes durées pour les lynx. **Un cycle dure environ ~126~ mois, soit dix ans et demi**, ce qui est proche du cycle d'environ dix ans des registres.

   On a ~95-67=28~, ~221-193=28~ et ~348-320=28~ : **les lynx ont ~28~ mois de retard sur les lièvres**.

   Les sommets montent de cycle en cycle et s'éloignent de l'équilibre (~50~ pour les lièvres, ~10~ pour les lynx). **Sur ces ~360~ mois, les populations ne s'approchent pas de l'équilibre : les oscillations grandissent.** Le graphique le montre, avec un point tous les ~15~ mois.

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

4. On factorise la nouvelle différence :

   $$\begin{align*} u_{n+1}-u_n &= 0.05u_n\left(1-\dfrac{u_n}{100}\right)-0.005u_n\times v_n \\ &= 0.005u_n(10-0.1u_n-v_n) \end{align*}$$

   La relation sur les lynx n'a pas changé : à l'équilibre, ~u_n=50~. La première différence est nulle si ~v_n=10-0.1*50=5~. **Le nouvel équilibre est de ~50~ milliers de lièvres et ~5~ centaines de lynx.**

   Les sommets des lièvres, ~57.7~, ~50.8~ et ~50.1~, se rapprochent de ~50~. **On conjecture que les oscillations s'amortissent et que les populations se rapprochent de l'équilibre.** Le programme suivant retrouve les sommets du tableau.

   ```python
   u = 40
   v = 10
   U = [u]
   V = [v]
   for n in range(600):
       a = u + 0.05*u*(1 - u/100)
       a = a - 0.005*u*v
       b = v - 0.05*v + 0.001*u*v
       u, v = a, b
       U.append(u)
       V.append(v)
   for n in range(1, 600):
       if U[n] > U[n-1] and U[n] > U[n+1]:
           print(n, round(U[n], 1))
   ```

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

   **Nourriture doublée.** Avec ~200~, la différence devient $0.005u_n(10-0.05u_n-v_n)$. À l'équilibre, on a encore ~u_n=50~, donc ~v_n=10-0.05*50=7.5~. Il y a toujours ~50000~ lièvres, mais ~750~ lynx au lieu de ~500~. **Ce sont les lynx qui profitent de la nourriture donnée aux lièvres**, pas les lièvres.
