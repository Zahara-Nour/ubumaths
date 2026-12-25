L'idée du raccourci : pour connaitre la distance parcourue par la mouche, il suffit de savoir **combien de temps** elle vole. Ses demi-tours ne comptent pas.

1.
   a. En ~t~ heures, avec ~t>0~, chaque train parcourt ~50t~ km. À la rencontre, les deux trains ont parcouru ensemble les ~100~ km :

      $$\begin{align*} 50t+50t &= 100 \\ 100t &= 100 \\ t &= 1 \end{align*}$$

      **Les trains se rencontrent au bout d'une heure.**

   b. La mouche vole pendant ~1~ h à ~75~ km/h. **Elle parcourt ~75~ km.**

2.
   a. On note ~t~ la durée du premier vol, en heures. La mouche parcourt ~75t~ km et le second train ~50t~ km. À eux deux, ils parcourent ~100~ km :

      $$\begin{align*} 75t+50t &= 100 \\ 125t &= 100 \\ t &= 0.8 \end{align*}$$

      Ils se rencontrent au bout de **~0.8~ h**, soit ~48~ min, car ~0.8*60=48~. La mouche a parcouru ~75*0.8=60~ : **le premier vol mesure ~60~ km**.

   b. En ~0.8~ h, chaque train a parcouru ~50*0.8=40~ km. Il reste ~100-40-40=20~ : **les trains sont à ~20~ km l'un de l'autre**. Comme ~100/20=5~, **la distance a été divisée par ~5~**.
   c. Les vitesses n'ont pas changé, et la distance de départ est ~5~ fois plus petite. Le vol suivant est donc ~5~ fois plus court. Le deuxième vol mesure ~60/5=12~ : **~12~ km**. Le troisième mesure ~12/5=2.4~ : **~2.4~ km**.

3.
   a. Le reste du trajet commence avec des trains à ~20~ km au lieu de ~100~ km. C'est le même problème, avec toutes les distances divisées par ~5~. Sa longueur est donc $\dfrac{L}{5}$.
   b. La longueur totale est celle du premier vol, plus celle du reste :

      $$\begin{align*} L &= 60+\dfrac{L}{5} \\ \dfrac{4}{5}L &= 60 \\ L &= 60\times\dfrac{5}{4} \\ L &= 75 \end{align*}$$

      **On retrouve ~75~ km**, comme avec le raccourci.

4.
   a. On note ~t~ la durée avant la rencontre, en heures :

      $$\begin{align*} 60t+40t &= 150 \\ 100t &= 150 \\ t &= 1.5 \end{align*}$$

      La mouche vole pendant ~1.5~ h à ~90~ km/h, et ~90*1.5=135~. **Elle parcourt ~135~ km.**

   b. On note ~t~ la durée avant la rencontre, en heures. Comme ~a+b>0~, on peut diviser par ~a+b~ :

      $$\begin{align*} at+bt &= D \\ (a+b)t &= D \\ t &= \dfrac{D}{a+b} \end{align*}$$

      **La durée est $\dfrac{D}{a+b}$ heures.** La mouche vole pendant cette durée à ~v~ km/h : **elle parcourt $\dfrac{vD}{a+b}$ km**.

   c. La durée est toujours ~1.5~ h. On cherche la vitesse ~v~ de la mouche, avec ~v>0~ :

      $$\begin{align*} 1.5v &= 180 \\ v &= 120 \end{align*}$$

      **La mouche doit voler à ~120~ km/h.**

5.
   a. À la rencontre, le premier train a roulé pendant ~t~ heures. Le second est parti une demi-heure plus tard : il a roulé pendant ~t-0.5~ heures, avec ~t>=0.5~. Ensemble, ils ont parcouru ~150~ km :

      $$\begin{align*} 60t+40(t-0.5) &= 150 \\ 100t-20 &= 150 \\ 100t &= 170 \\ t &= 1.7 \end{align*}$$

      Ce nombre est bien supérieur à ~0.5~. Comme ~0.7*60=42~, la durée ~1.7~ h est égale à ~1~ h ~42~ min. **Les trains se rencontrent à 9 h 42.**

      Le premier train a parcouru ~60*1.7=102~ : **la rencontre a lieu à ~102~ km de son point de départ**. Vérification : le second train a parcouru ~40*1.2=48~ km, et ~102+48=150~.

   b. Les trains se rencontrent au bout de ~1.5~ h, d'après la question 4) a). Avant la rencontre, on a donc ~0<=t<=1.5~, et la distance entre les trains est ~150-100t~. On veut qu'elle soit inférieure ou égale à ~30~ :

      $$\begin{align*} 150-100t &\leqslant 30 \\ 120 &\leqslant 100t \\ t &\geqslant 1.2 \end{align*}$$

      Donc ~t~ est dans l'intervalle $[1.2\,;1.5]$. Or ~1.2~ h est égal à ~1~ h ~12~ min, et ~1.5~ h à ~1~ h ~30~ min. **Les trains sont à ~30~ km ou moins l'un de l'autre de 9 h 12 à 9 h 30.**

6.
   a. La mouche et le train vers lequel elle vole se rapprochent de ~75+50=125~ km par heure : la durée d'un vol est `ecart / 125`. Pendant ce vol, la mouche parcourt `75 * t` km. Les deux trains se rapprochent de `100 * t` km.

      ```python
      ecart = 100
      vols = 0
      total = 0
      while ecart > 0.001:
          t = ecart / 125
          total = total + 75 * t
          ecart = ecart - 100 * t
          vols = vols + 1
      print(vols, total)
      ```

   b. Le programme compte **~8~ vols**. La variable `total` vaut environ ~74.9998~ : **elle est très proche de ~75~**, la distance trouvée aux questions 1) et 3).
   c. À chaque vol, la distance entre les trains est divisée par ~5~. Quand on divise par ~5~ un nombre qui n'est pas nul, on obtient un nombre qui n'est pas nul. **La distance n'est donc jamais nulle à la fin d'un vol** : il y a toujours un vol suivant.

      Dans ce modèle, **la mouche fait une infinité de demi-tours**. Pourtant, elle parcourt une distance finie, ~75~ km, en une heure.
