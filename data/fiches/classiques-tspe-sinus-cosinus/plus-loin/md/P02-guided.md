Pourquoi l'arc-en-ciel apparaît-il toujours sous le même angle ? En 1637, Descartes répond en calculant à la main le trajet de nombreux rayons lumineux dans une goutte d'eau. Une dérivée suffit pour retrouver son résultat.

**Le trajet.** La goutte est une sphère ; on la dessine en coupe, sous la forme d'un cercle de centre $O$. Un rayon de soleil entre en $A$, se réfléchit en $B$ et ressort en $C$.

```figure
fenetre: -2.05 ; 1.45 ; -1.65 ; 1.4
taille: grande
description: Un cercle de centre O. Un rayon horizontal vient de la gauche et entre en A. Il traverse le cercle jusqu'en B, se réfléchit vers C, puis sort du cercle vers le bas à gauche. En A, l'angle i est entre le rayon qui arrive et la droite (OA) prolongée vers l'extérieur ; l'angle r est entre [AO] et [AB].
---
O = point(0, 0, etiquette="bas-droite")
A = point(-0.7071, 0.7071, etiquette="haut")
B = point(0.9452, 0.3265, etiquette="droite")
C = point(-0.1199, -0.9928, etiquette="bas-droite")
P = point(-1.95, 0.7071, visible=faux)
Q = point(-1.35, 0.7071, visible=faux)
N = point(-1.0960, 1.0960, visible=faux)
W = point(-0.8674, -1.5791, visible=faux)
V = point(-0.5134, -1.3014, visible=faux)
cercle(O, 1, couleur="bleu", remplissage="bleu", opacite_fond=0.1)
segment(O, N, couleur="noir", trait="tirets")
segment(O, B, couleur="noir", trait="tirets")
segment(O, C, couleur="noir", trait="tirets")
vecteur(P, Q, couleur="orange", epaisseur=2)
segment(Q, A, couleur="orange", epaisseur=2)
segment(A, B, couleur="orange", epaisseur=2)
segment(B, C, couleur="orange", epaisseur=2)
segment(C, V, couleur="orange", epaisseur=2)
vecteur(V, W, couleur="orange", epaisseur=2)
angle(P, A, N, couleur="noir")
angle(O, A, B, couleur="noir")
texte(-1.0951, 0.8678, "i", couleur="noir")
texte(-0.2960, 0.4793, "r", couleur="noir")
```

**Les règles de l'optique**, admises.

- En $A$, la lumière change de direction : c'est la **réfraction**. L'angle d'incidence $i$ et l'angle de réfraction $r$ se mesurent par rapport à la droite $(OA)$, comme sur la figure. Ils vérifient $\sin(i)=n\sin(r)$, où $n$ est l'indice de l'eau, un nombre sans unité. On prend $n=\dfrac{4}{3}$, sauf à la question 5).
- En $B$, la lumière se réfléchit : $[BA]$ et $[BC]$ font le même angle avec $[BO]$.
- En $C$, la règle est la même qu'en $A$, avec l'angle $r$ dans l'eau et l'angle $i$ dans l'air.

**Les unités.** L'angle plat mesure $\pi$ radians, c'est-à-dire $180^\circ$. Les tableaux et les résultats sont en degrés. Les dérivées se calculent **en radians** : la dérivée du sinus n'est le cosinus que dans cette unité.

1. **La déviation.** Sur la figure, le rayon tourne trois fois, toujours dans le même sens : ses déviations s'ajoutent.
   a. Pourquoi les triangles $OAB$ et $OBC$ sont-ils isocèles ? En déduire que $[AB]$ et $[BC]$ font l'angle $r$ avec $[OB]$, puis que l'angle entre $[CB]$ et $[CO]$ est encore $r$.
   b. La déviation est l'angle entre l'ancienne direction, prolongée, et la nouvelle. Justifier qu'elle vaut $i-r$ en $A$, $\pi-2r$ en $B$ et $i-r$ en $C$.
   c. En déduire la déviation totale $D=\pi+2i-4r$.

   L'observateur, en $E$, tourne le dos au Soleil. Les rayons du Soleil sont parallèles. Un rayon qui n'aurait pas été dévié s'éloignerait dans la direction opposée au Soleil, en tirets. L'observateur voit la goutte $G$ à l'écart de cette direction, sous l'angle $\phi=\pi-D$. L'angle $s$ est la hauteur du Soleil au-dessus de l'horizon : il servira à la question 6).

   ```figure
   fenetre: -2.6 ; 6.2 ; -1.9 ; 4
   taille: grande
   description: L'observateur E est sur une droite horizontale, l'horizon. Deux rayons de soleil parallèles descendent de la gauche. L'un arrive en E et se prolonge, en tirets, sous l'horizon. L'autre arrive à la goutte G, en haut à droite, qui le renvoie vers E. L'angle s est entre l'horizon et les tirets ; l'angle φ est entre les tirets et [EG).
   ---
   E = point(0, 0, etiquette="haut")
   G = point(4.4147, 2.3474, etiquette="droite")
   H1 = point(-2.5, 0, visible=faux)
   H2 = point(6, 0, visible=faux)
   X = point(5.0455, -1.2580, visible=faux)
   P1 = point(-0.0486, 3.4602, visible=faux)
   Q1 = point(2.1831, 2.9038, visible=faux)
   P2 = point(-2.1347, 0.5322, visible=faux)
   Q2 = point(-1.0673, 0.2661, visible=faux)
   K = point(2.2074, 1.1737, visible=faux)
   segment(H1, H2, couleur="noir")
   vecteur(P1, Q1, couleur="orange", epaisseur=2)
   segment(Q1, G, couleur="orange", epaisseur=2)
   vecteur(P2, Q2, couleur="orange", epaisseur=2)
   segment(Q2, E, couleur="orange", epaisseur=2)
   segment(E, X, couleur="noir", trait="tirets")
   vecteur(G, K, couleur="orange", epaisseur=2)
   segment(K, E, couleur="orange", epaisseur=2)
   arc(E, rayon=1.1, debut=-14, fin=28, couleur="bleu", epaisseur=2)
   arc(E, rayon=2.6, debut=-14, fin=0, couleur="vert", epaisseur=2)
   texte(1.4616, 0.3374, "φ", couleur="bleu")
   texte(2.9280, -0.3595, "s", couleur="vert")
   texte(-0.05, 3.76, "Soleil", couleur="noir")
   texte(5.6, 0.25, "horizon", couleur="noir")
   texte(3.95, -1.56, "direction opposée au Soleil", couleur="noir")
   ```

2. **Le calcul de Descartes.** On a donc $\phi=4r-2i$.
   a. Avec la calculatrice **en degrés**, calculer $r$ puis $\phi$ pour $i=30^\circ$ et pour $i=60^\circ$. On obtient $r$ avec la touche $\sin^{-1}$, puisque $\sin(r)=\dfrac{3}{4}\sin(i)$. Compléter le tableau.

      | $i$ | $r$ | $\phi$ | $i$ | $r$ | $\phi$ |
      | --- | --- | --- | --- | --- | --- |
      | $0$ | $0$ | $0$ | $50$ | $35.1$ | $40.3$ |
      | $10$ | $7.5$ | $9.9$ | $60$ | … | … |
      | $20$ | $14.9$ | $19.5$ | $70$ | $44.8$ | $39.2$ |
      | $30$ | … | … | $80$ | $47.6$ | $30.5$ |
      | $40$ | $28.8$ | $35.3$ | $90$ | $48.6$ | $14.4$ |

   b. Que peut-on conjecturer sur la plus grande valeur de $\phi$ ?
3. **Dériver un angle.** Les angles sont maintenant en radians. À chaque $i$ de $\left[0\,;\dfrac{\pi}{2}\right[$ correspond un unique angle $r(i)$ de $\left[0\,;\dfrac{\pi}{2}\right[$ tel que :

   $$\sin(r(i))=\dfrac{3}{4}\sin(i)$$

   On admet que la fonction $r$ est dérivable. On pose $\phi(i)=4r(i)-2i$.
   a. En dérivant les deux membres de l'égalité (à gauche, c'est une fonction composée), démontrer que :

      $$r'(i)=\dfrac{3\cos(i)}{4\cos(r(i))}$$

   b. Calculer $\phi'(i)$. Démontrer que $\phi'(i)\geqslant0$ équivaut à $3\cos(i)\geqslant2\cos(r(i))$.
   c. Exprimer $\cos^2(r(i))$ en fonction de $\sin^2(i)$, puis de $\cos^2(i)$. En élevant au carré, démontrer que $\phi'(i)\geqslant0$ équivaut à $\cos^2(i)\geqslant\dfrac{7}{27}$.
4. **L'angle de l'arc.**
   a. En déduire que $\phi$ admet un maximum, atteint en un unique angle $i_0$. Calculer, en degrés, $i_0$, puis $r(i_0)$ et $\phi(i_0)$, au dixième.
   b. Calculer $\phi$ pour $i=55^\circ$ et $i=65^\circ$. De combien varie $\phi$ quand $i$ va de $55^\circ$ à $65^\circ$ ? Comparer avec sa variation quand $i$ va de $10^\circ$ à $20^\circ$. Expliquer pourquoi la goutte paraît très brillante sous l'angle $\phi(i_0)$.
5. **Les couleurs.** L'indice $n$ dépend un peu de la couleur. On admet que, pour $1<n<2$, le maximum de $\phi$ est encore atteint à l'angle $i_0$ où $\phi'(i_0)=0$.
   a. En partant de $\sin(r(i))=\dfrac{1}{n}\sin(i)$, démontrer que $2\cos(i_0)=n\cos(r(i_0))$. En élevant au carré, en déduire que :

      $$\cos^2(i_0)=\dfrac{n^2-1}{3}$$

   b. Calculer le plus grand angle $\phi$, au dixième de degré, pour le rouge ($n=1.331$) et pour le violet ($n=1.343$). Quelle couleur est à l'extérieur de l'arc ? Quelle est la largeur de l'arc ?
6. **Dans le ciel.** On reprend $n=\dfrac{4}{3}$ et on revient aux degrés.
   a. Les gouttes brillantes sont toutes vues à $42^\circ$ environ de la direction opposée au Soleil. Quelle forme dessinent-elles ? (Penser à un cône dont le sommet est l'œil.) D'après la seconde figure, à quelle hauteur au-dessus de l'horizon est le sommet de l'arc ? À quelle condition sur $s$ voit-on un arc depuis le sol ?
   b. **Le second arc.** Certains rayons se réfléchissent deux fois dans la goutte avant de sortir. Justifier que la déviation totale est alors $2\pi+2i-6r$. On admet qu'on voit ces rayons sous l'angle $\psi(i)=\pi+2i-6r(i)$, mesuré comme $\phi$. En reprenant la méthode de la question 3), démontrer que $\psi$ est minimal quand $\cos^2(i)=\dfrac{7}{72}$. Calculer ce minimum en degrés, au dixième.
   c. Entre les deux arcs, le ciel est nettement plus sombre. Expliquer pourquoi.
