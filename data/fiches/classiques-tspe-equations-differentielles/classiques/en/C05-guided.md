A cylindrical tank has a diameter of ~1~ metre. There is a hole in its base with a diameter of ~2~ centimetres. At time ~0~, the water reaches a height of ~2.5~ metres and the hole is opened. Let ~h(t)~ be the height of the water, in metres, at time ~t~, in seconds.

```figure
fenetre: -1.6 ; 3.6 ; -1.4 ; 4.5
taille: petite
description: A cylindrical tank seen from the front, open at the top. The water reaches the height h(t). A small hole in the middle of the base lets out a jet of water downwards.
---
E1 = point(0.06, 0.06, visible=faux)
E2 = point(2.94, 0.06, visible=faux)
E3 = point(2.94, 3.2, visible=faux)
E4 = point(0.06, 3.2, visible=faux)
polygone(E1, E2, E3, E4, couleur="bleu", remplissage="bleu", opacite_fond=0.2)
polygone(point(1.42, 0, visible=faux), point(1.58, 0, visible=faux), point(1.58, -1.2, visible=faux), point(1.42, -1.2, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.4)
segment(point(0, 4.2, visible=faux), point(0, 0, visible=faux), couleur="noir", epaisseur=3)
segment(point(3, 4.2, visible=faux), point(3, 0, visible=faux), couleur="noir", epaisseur=3)
segment(point(0, 0, visible=faux), point(1.4, 0, visible=faux), couleur="noir", epaisseur=3)
segment(point(1.6, 0, visible=faux), point(3, 0, visible=faux), couleur="noir", epaisseur=3)
segment(point(-0.7, 3.2, visible=faux), point(0, 3.2, visible=faux), couleur="gris", trait="pointilles")
segment(point(-0.7, 0, visible=faux), point(0, 0, visible=faux), couleur="gris", trait="pointilles")
vecteur(point(-0.5, 1.6, visible=faux), point(-0.5, 3.2, visible=faux), couleur="noir")
vecteur(point(-0.5, 1.6, visible=faux), point(-0.5, 0, visible=faux), couleur="noir")
texte(-1.1, 1.6, "h(t)", couleur="noir")
texte(1.5, 1.6, "water", couleur="bleu")
texte(2.3, -0.5, "hole", couleur="noir")
```

By a law due to Torricelli, in the 17th century, the water leaves through the hole at the velocity $\sqrt{2gh(t)}$, in m/s, with ~g=9.8~. So $\sqrt{2gh(t)}=\sqrt{19.6h(t)}$.


1. Setting up the equation.
   a. At what velocity does the water leave at the start? Show that the area of the cross-section of the tank is ~2500~ times that of the hole.
   b. The level goes down at the rate $-h'(t)$. During a short length of time, the volume of water lost by the tank is equal to the volume that leaves through the hole. Deduce that $h'(t)=-\dfrac{1}{2500}\sqrt{19.6h(t)}$.
2. The emptying time. As long as ~h(t)>0~, let $z(t)=\sqrt{h(t)}$.
   a. Show that $z'(t)=-\dfrac{\sqrt{19.6}}{5000}$.
   b. Deduce ~z(t)~, then the time ~T~ when the tank is empty. Give the exact value of ~T~, then its value in minutes and seconds.
   c. Show that, for every ~t~ in $[0\,;T]$, $h(t)=2.5\left(1-\dfrac{t}{T}\right)^2$.
3. A slower and slower flow.
   a. At what time has half of the height of water been lost? What height is left at time $\dfrac{T}{2}$?
   b. If the water always left at its starting velocity, at what time would the tank be empty? Compare with ~T~.
4. An empty tank does not say when it became empty. Let $T_0>0$. Consider the function ~f~ defined on $[0\,;+\infty[$ by $f(t)=2.5\left(\dfrac{T_0-t}{T}\right)^2$ if $t<T_0$, and ~f(t)=0~ if $t\geqslant T_0$.
   a. Prove that ~f~ is differentiable at $T_0$, by calculating the limit of the average rate of change on each side.
   b. Show that $f'(t)=-\dfrac{1}{2500}\sqrt{19.6f(t)}$ for every $t\geqslant0$. We find the tank empty: does the equation tell us how long it has been empty?
5. The water clock, or clepsydra. We look for the shape of a tank whose level goes down at a constant rate ~w~. At height ~h~, its cross-section is a disc of radius ~r~. The hole, in the base, has area ~s~. Lengths are in metres.
   a. Justify that $\pi r^2 w=s\sqrt{19.6h}$. Deduce that there is a constant ~K~ such that ~h=Kr^4~.
   b. At a height of ~0.4~ metres, the radius is ~0.2~ metres. Determine ~K~, then the radius halfway up.
   c. The level must go down by ~10~ centimetres per hour. Calculate the area of the hole, in mm². How long can this clock measure?
