Le surplus d'un client est une différence entre deux prix. Quand il y a beaucoup d'acheteurs, additionner toutes ces différences revient à calculer une aire entre deux courbes.

1. On résout $d(q)=o(q)$, avec $q\geqslant0$ :

   $$\begin{align*} \dfrac{12}{q+1}=q &\iff q(q+1)=12 \\ &\iff q^2+q-12=0 \end{align*}$$

   Le discriminant est ~49~ et les solutions sont ~-4~ et ~3~. Une quantité est positive, donc $q=3$, et le prix est $o(3)=3$. **À l'équilibre, on vend ~3~ tonnes à ~3~ €/kg.**

   Une primitive de $x\mapsto\dfrac{12}{x+1}$ est $x\mapsto12\ln(x+1)$. Sur $[0\,;3]$, la courbe de $d$ est au-dessus de la droite de hauteur ~3~. Le surplus des consommateurs est :

   $$\begin{align*} \displaystyle\int_0^3 d(x)\,\mathrm{d}x-3\times3 &= \left[12\ln(x+1)\right]_0^3-9 \\ &= 12\ln(4)-9\approx7.6355 \end{align*}$$

   Celui des producteurs est :

   $$3\times3-\displaystyle\int_0^3 x\,\mathrm{d}x=9-\left[\dfrac{x^2}{2}\right]_0^3=4.5$$

   **Les consommateurs ont un surplus d'environ $7\,636$ € et les producteurs, de $4\,500$ €. Le total est environ $12\,136$ €** : c'est l'aire comprise entre les deux courbes, de ~0~ à ~3~ tonnes.

   ```courbe
   x: 0 ; 6
   y: 0 ; 12
   grille: 1 ; 1
   axes: x = Quantité (tonnes) ; y = Prix (€/kg)
   d(x) = 12/(x+1)   bleu   nom=d
   o(x) = x   orange   nom=o
   p(x) = 3 sur [0 ; 3]   gris
   aire: d ; p ; 0 ; 3
   aire: o ; p ; 0 ; 3
   taille: grande
   description: Les courbes de d et de o se coupent au point de coordonnées 3 et 3. En bleu, la surface entre la courbe de d et la droite de hauteur 3 : le surplus des consommateurs. En orange, la surface entre cette droite et la courbe de o : le surplus des producteurs.
   ```

2. La fonction $x\mapsto d(x)-x$ est continue sur $[0\,;11]$. D'après le théorème du cours, $W$ est dérivable et :

   $$\begin{align*} W'(q) &= \dfrac{12}{q+1}-q=\dfrac{12-q-q^2}{q+1} \\ &= \dfrac{(3-q)(q+4)}{q+1} \end{align*}$$

   Sur $[0\,;11]$, $q+4$ et $q+1$ sont strictement positifs : $W'(q)$ a le signe de $3-q$. La fonction $W$ est croissante sur $[0\,;3]$, puis décroissante sur $[3\,;11]$. **Le surplus total est donc maximal pour $q=3$, à l'équilibre.** Au-delà, l'acheteur suivant paierait moins que ce que demande le producteur.

3. À ~2~ €/kg, les producteurs vendent tant que $o(q)\leqslant2$. **On vend donc ~2~ tonnes.** Le surplus des consommateurs est :

   $$\displaystyle\int_0^2 d(x)\,\mathrm{d}x-2\times2=12\ln(3)-4\approx9.183$$

   Celui des producteurs est $4-\displaystyle\int_0^2 x\,\mathrm{d}x=4-2=2$.

   | Surplus | Équilibre | Plafond |
   | --- | --- | --- |
   | Consommateurs | $7\,636$ € | $9\,183$ € |
   | Producteurs | $4\,500$ € | $2\,000$ € |

   **Les consommateurs, pris ensemble, gagnent environ $1\,548$ €, et les producteurs perdent $2\,500$ €.** Mais les consommateurs qui ne trouvent plus de fraises y perdent.

   Le nouveau total est $12\ln(3)-2$. La perte est :

   $$\begin{align*} 12\ln(4)-4.5-(12\ln(3)-2) &= 12\ln\left(\dfrac{4}{3}\right)-2.5 \\ &\approx 0.952 \end{align*}$$

   **On perd en tout environ ~952~ €.** C'est l'aire comprise entre les deux courbes, de ~2~ à ~3~ tonnes : elle correspond aux échanges qui n'ont plus lieu.

   ```courbe
   x: 0 ; 6
   y: 0 ; 12
   grille: 1 ; 1
   axes: x = Quantité (tonnes) ; y = Prix (€/kg)
   d(x) = 12/(x+1)   bleu   nom=d
   o(x) = x   orange   nom=o
   p(x) = 2 sur [0 ; 2]   gris
   r(x) = 12/(x+1) sur [2 ; 3]   rouge
   aire: d ; p ; 0 ; 2
   aire: o ; p ; 0 ; 2
   aire: r ; o ; 2 ; 3 hachures
   taille: grande
   description: Entre 0 et 2 tonnes, en bleu, la surface entre la courbe de d et la droite de hauteur 2, et en orange, la surface entre cette droite et la courbe de o. Entre 2 et 3 tonnes, hachurée en rouge, la petite surface entre les deux courbes : la perte.
   ```

4. L'acheteur paie $d(q)$ et le producteur reçoit $o(q)=q$. La différence est la taxe : $d(q)-q=2$. On résout :

   $$\begin{align*} \dfrac{12}{q+1}=q+2 &\iff 12=(q+1)(q+2) \\ &\iff q^2+3q-10=0 \end{align*}$$

   Le discriminant est ~49~ et les solutions sont ~-5~ et ~2~. Une quantité est positive, donc $q=2$. On a $d(2)=4$. **On vend ~2~ tonnes : l'acheteur paie ~4~ €/kg et le producteur reçoit ~2~ €/kg.**

   Le surplus des consommateurs est $12\ln(3)-2\times4\approx5.183$, **environ $5\,183$ €**. Les producteurs reçoivent le même prix qu'avec le plafond, pour la même quantité : **leur surplus est $2\,000$ €**. L'État reçoit ~2~ €/kg sur ~2~ tonnes : **sa recette est $4\,000$ €**.

   Le total est $12\ln(3)-8+2+4=12\ln(3)-2$, comme avec le plafond. **La perte totale est la même, environ ~952~ €, mais le partage est différent** : avec la taxe, $4\,000$ € vont à l'État au lieu des consommateurs.

   Le modèle additionne des euros sans regarder à qui ils vont, ni à quoi sert la taxe. **Il ne suffit donc pas pour dire quelle mesure est la meilleure.**
