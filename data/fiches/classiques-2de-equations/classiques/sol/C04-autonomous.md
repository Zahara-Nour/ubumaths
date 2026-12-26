L'idée : une vitesse moyenne se calcule avec la distance totale et la durée totale, jamais directement avec les vitesses.

1.
   a. L'aller dure ~120/60=2~ h, et le retour ~120/40=3~ h. On parcourt ~240~ km en ~5~ h, et ~240/5=48~ : **la vitesse moyenne est ~48~ km/h**.
   b. L'aller mesure ~d~ km, avec ~d>0~. La durée totale, en heures, est :

      $$\begin{align*} \dfrac{d}{a}+\dfrac{d}{b} &= \dfrac{db}{ab}+\dfrac{da}{ab} \\ &= \dfrac{d(a+b)}{ab} \end{align*}$$

      On divise la distance totale ~2d~ par cette durée :

      $$\begin{align*} V &= 2d\times\dfrac{ab}{d(a+b)} \\ &= \dfrac{2ab}{a+b} \end{align*}$$

      Le nombre ~d~ a disparu : **la vitesse moyenne ne dépend pas de la longueur de l'aller**.

2. On note ~x~ la vitesse du retour, en km/h, avec ~x>0~. Avec ~a=60~ et ~b=x~, on a :

   $$V=\dfrac{120x}{60+x}$$

   **Pour ~V=50~.** Le dénominateur ~60+x~ n'est pas nul, on peut multiplier par ~60+x~ :

   $$\begin{align*} \dfrac{120x}{60+x} &= 50 \\ 120x &= 50(60+x) \\ 120x &= 3000+50x \\ 70x &= 3000 \\ x &= \dfrac{300}{7} \end{align*}$$

   Ce nombre est bien positif. **Il faut revenir à $\dfrac{300}{7}$ km/h**, soit environ ~42.9~ km/h.

   **Pour ~V>=72~.** Comme ~60+x>0~, on peut multiplier l'inéquation par ~60+x~ sans changer son sens :

   $$\begin{align*} \dfrac{120x}{60+x} &\geqslant 72 \\ 120x &\geqslant 72(60+x) \\ 120x &\geqslant 4320+72x \\ 48x &\geqslant 4320 \\ x &\geqslant 90 \end{align*}$$

   **Il faut revenir à ~90~ km/h ou plus.**

3. **Le cas ~V=80~.** On note ~x~ la vitesse du retour, en km/h, avec ~x>0~. Le dénominateur ~40+x~ n'est pas nul :

   $$\begin{align*} \dfrac{80x}{40+x} &= 80 \\ 80x &= 80(40+x) \\ 80x &= 3200+80x \\ 0 &= 3200 \end{align*}$$

   Cette dernière égalité est fausse. **L'équation n'a aucune solution : c'est impossible.** Pour un aller de ~120~ km, il faudrait faire les ~240~ km en ~240/80=3~ h. Or l'aller dure déjà ~120/40=3~ h.

   **Le cas général.** Comme ~a+b>0~, on peut multiplier par ~a+b~ sans changer le sens. Comme ~2a>0~, on peut ensuite diviser par ~2a~ sans changer le sens. Les inégalités suivantes sont donc équivalentes :

   $$\begin{align*} \dfrac{2ab}{a+b} &< 2a \\ 2ab &< 2a(a+b) \\ b &< a+b \\ 0 &< a \end{align*}$$

   La dernière est vraie, donc la première aussi : **on a toujours ~V<2a~**.

4. On calcule la différence, en mettant les deux nombres sur le dénominateur ~2(a+b)~ :

   $$\begin{align*} \dfrac{a+b}{2}-\dfrac{2ab}{a+b} &= \dfrac{(a+b)^2-4ab}{2(a+b)} \\ &= \dfrac{a^2+2ab+b^2-4ab}{2(a+b)} \\ &= \dfrac{a^2-2ab+b^2}{2(a+b)} \\ &= \dfrac{(a-b)^2}{2(a+b)} \end{align*}$$

   Un carré est positif ou nul, et ~2(a+b)>0~. La différence est donc positive ou nulle : **$V\leqslant\dfrac{a+b}{2}$**.

   Elle est nulle si et seulement si ~(a-b)^2=0~, c'est-à-dire ~a=b~. **Il y a égalité si et seulement si les deux vitesses sont égales.** Dans la question 1) a), on trouve bien ~48~, qui est inférieur à la moyenne ~50~ : on roule plus longtemps à la vitesse la plus lente.
