Un maître marche tout droit. Son chien l'aperçoit et court vers lui, en se dirigeant à chaque instant vers l'endroit où il se trouve. Quelle route suit le chien ? Pierre Bouguer a étudié en 1732 un problème du même genre : la route d'un navire qui en poursuit un autre.

**Le repère.** L'unité est de ~100~ m. À l'instant ~0~, le maître est en $O(0\,;0)$ et le chien en $A(1\,;0)$. Le maître avance sur l'axe des ordonnées, vers le haut, à la vitesse constante ~v~. Le chien court à la vitesse constante ~w~. À l'instant ~t~, le maître est donc en $M(0\,;vt)$ ; on note $D\left(x(t)\,;y(t)\right)$ la position du chien. Les fonctions ~x~ et ~y~ sont dérivables. On étudie la poursuite tant que $0<x(t)\leqslant1$.

```figure
fenetre: -0.3 ; 1.3 ; -0.2 ; 1.15
taille: moyenne
description: Le maître M est sur l'axe des ordonnées, au-dessus de O. Le chien D est plus à droite et plus bas que M. Une flèche part de D vers M : c'est la direction dans laquelle court le chien. Une flèche part de M vers le haut. Le point de départ A du chien est sur l'axe des abscisses.
---
segment(point(-0.1000, 0.0000, visible=faux), point(1.2000, 0.0000, visible=faux), couleur="gris")
segment(point(1.1640, -0.0174, visible=faux), point(1.2000, 0.0000, visible=faux), couleur="gris")
segment(point(1.1640, 0.0174, visible=faux), point(1.2000, 0.0000, visible=faux), couleur="gris")
segment(point(0.0000, -0.1000, visible=faux), point(0.0000, 1.1000, visible=faux), couleur="gris")
segment(point(0.0174, 1.0640, visible=faux), point(0.0000, 1.1000, visible=faux), couleur="gris")
segment(point(-0.0174, 1.0640, visible=faux), point(0.0000, 1.1000, visible=faux), couleur="gris")
O = point(0, 0, couleur="noir", etiquette="bas-gauche")
A = point(1, 0, couleur="noir", etiquette="bas")
M = point(0, 0.7443, couleur="orange", etiquette="gauche")
D = point(0.35, 0.3055, couleur="bleu", etiquette="droite")
segment(D, M, couleur="noir", trait="tirets")
segment(point(0.3500, 0.3055, visible=faux), point(0.1750, 0.5249, visible=faux), couleur="bleu", epaisseur=2)
segment(point(0.2201, 0.5033, visible=faux), point(0.1750, 0.5249, visible=faux), couleur="bleu", epaisseur=2)
segment(point(0.1861, 0.4762, visible=faux), point(0.1750, 0.5249, visible=faux), couleur="bleu", epaisseur=2)
segment(point(0.0000, 0.7443, visible=faux), point(0.0000, 0.9443, visible=faux), couleur="orange", epaisseur=2)
segment(point(0.0217, 0.8993, visible=faux), point(0.0000, 0.9443, visible=faux), couleur="orange", epaisseur=2)
segment(point(-0.0217, 0.8993, visible=faux), point(0.0000, 0.9443, visible=faux), couleur="orange", epaisseur=2)
```

**La vitesse d'un point du plan.** Entre les instants ~t~ et ~t+h~, le point ~D~ se déplace d'un vecteur de coordonnées $x(t+h)-x(t)$ et $y(t+h)-y(t)$. On divise par la durée ~h~, puis on fait tendre ~h~ vers ~0~ : on obtient le **vecteur vitesse**, de coordonnées $x'(t)$ et $y'(t)$. Il indique la direction dans laquelle le point avance, et sa norme $\sqrt{\left(x'(t)\right)^2+\left(y'(t)\right)^2}$ est la vitesse que donnerait un compteur.

**Les règles de la poursuite.** On note $p(t)$ le coefficient directeur de la droite ~(DM)~.

- Le chien court vers son maître : son vecteur vitesse dirige la droite ~(DM)~, donc $y'(t)=p(t)\,x'(t)$. Il se rapproche de l'axe des ordonnées, donc $x'(t)<0$.
- Sa vitesse vaut ~w~, donc $\left(x'(t)\right)^2+\left(y'(t)\right)^2=w^2$.

1. **Mettre la poursuite en équations.**
   a. Justifier que $p(t)=\dfrac{y(t)-vt}{x(t)}$. Calculer $p(0)$.
   b. À l'aide des deux règles, démontrer que :

      $$x'(t)=-\dfrac{w}{\sqrt{1+\left(p(t)\right)^2}}$$

   c. En dérivant l'égalité $p(t)\,x(t)=y(t)-vt$, démontrer que $p'(t)\,x(t)=-v$.
2. **Une fonction auxiliaire.** On pose $q(t)=p(t)+\sqrt{1+\left(p(t)\right)^2}$.
   a. Démontrer que $q(t)>0$. Calculer $q(0)$.
   b. Démontrer que $\dfrac{q'(t)}{q(t)}=\dfrac{p'(t)}{\sqrt{1+\left(p(t)\right)^2}}$.
   c. On pose $k=\dfrac{v}{w}$. Déduire des questions précédentes que :

      $$\dfrac{q'(t)}{q(t)}=k\,\dfrac{x'(t)}{x(t)}$$

   d. En déduire que $\ln(q(t))=k\ln(x(t))$.
3. **Revenir à la route du chien.** Dans cette question, on écrit ~p~, ~q~, ~x~ pour $p(t)$, $q(t)$, $x(t)$.
   a. Démontrer que $\dfrac{1}{q}=\sqrt{1+p^2}-p$. En déduire que :

      $$p=\dfrac{1}{2}\left(q-\dfrac{1}{q}\right)$$

      $$\sqrt{1+p^2}=\dfrac{1}{2}\left(q+\dfrac{1}{q}\right)$$

   b. Démontrer que la distance entre le chien et son maître est $DM=x\sqrt{1+p^2}$.
   c. Comme ~x~ ne fait que diminuer, le chien ne passe qu'une fois à chaque abscisse. Sa route est donc la courbe d'une fonction ~f~, que l'on admet dérivable sur $]0\,;1]$ : pour tout ~t~, $y(t)=f(x(t))$. Que vaut ~f(1)~ ? En dérivant cette égalité, démontrer que $f'(x(t))=p(t)$.

   Dans la suite, on admet que l'abscisse du chien prend toutes les valeurs de $]0\,;1]$ : elle finit par être aussi proche de ~0~ que l'on veut.
4. **Un chien deux fois plus rapide.** On suppose que ~w=2v~, donc $k=\dfrac{1}{2}$.
   a. Démontrer que $q=\sqrt{x}$, puis que, pour tout ~x~ de $]0\,;1]$ :

      $$f'(x)=\dfrac{1}{2}\left(\sqrt{x}-\dfrac{1}{\sqrt{x}}\right)$$

   b. Vérifier que $f(x)=\dfrac{x\sqrt{x}}{3}-\sqrt{x}+\dfrac{2}{3}$ pour tout ~x~ de $]0\,;1]$.
   c. Exprimer la distance ~DM~ en fonction de ~x~. Déterminer les limites de ~DM~ et de ~f(x)~ quand ~x~ tend vers ~0~. En quel point le chien rejoint-il son maître ? Quelles distances le maître et le chien ont-ils parcourues, en mètres ?
   d. Un chien plus malin court en ligne droite vers le point $(0\,;d)$, où il arrive en même temps que son maître. Calculer ~d~ et comparer.
5. **Un chien aussi rapide que son maître.** On suppose que ~w=v~, donc ~k=1~.
   a. Démontrer que $f'(x)=\dfrac{1}{2}\left(x-\dfrac{1}{x}\right)$, puis déterminer ~f(x)~.
   b. Déterminer la limite de ~f~ en ~0~. Interpréter graphiquement.
   c. Exprimer la distance ~DM~ en fonction de ~x~. Le chien rejoint-il son maître ? À quelle distance de lui finit-il par courir ?
