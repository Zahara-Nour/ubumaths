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


1. During a short length of time, the volume of water lost by the tank is equal to the volume that leaves through the hole. Deduce that $h'(t)=-\dfrac{1}{2500}\sqrt{19.6h(t)}$.
2. Determine the time ~T~ when the tank is empty, and ~h(t)~ for every ~t~ in $[0\,;T]$. You may study the function $\sqrt{h}$ as long as ~h(t)>0~.
3. At what time has half of the height of water been lost? If the water always left at its starting velocity, at what time would the tank be empty? Comment.
4. The water clock, or clepsydra. We look for the shape of a tank whose level goes down at a constant rate. At height ~h~, its cross-section is a disc of radius ~r~; the water leaves through a hole in the base. Lengths are in metres. Prove that ~h~ is proportional to ~r^4~. The clock has a radius of ~0.2~ metres at a height of ~0.4~ metres, and its level goes down by ~10~ centimetres per hour. Determine its radius halfway up and the area of the hole, in mm².
