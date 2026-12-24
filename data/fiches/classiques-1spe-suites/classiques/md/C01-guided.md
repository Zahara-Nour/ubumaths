On part d'un triangle équilatéral de côté ~1~ : c'est l'étape ~0~. À chaque étape, on partage chaque côté en trois segments égaux, on construit vers l'extérieur un triangle équilatéral sur le segment du milieu, puis on efface ce segment. La figure obtenue s'appelle le **flocon de Koch**.

```figure
fenetre: -0.3 ; 10.9 ; -1.9 ; 2.8
taille: grande
description: Étapes 0, 1 et 2 du flocon de Koch : un triangle équilatéral, une étoile à six branches, puis la même étoile avec un petit triangle sur chaque côté.
---
P0 = point(0, 0, visible=faux)
P1 = point(3, 0, visible=faux)
P2 = point(1.5, 2.598, visible=faux)
polygone(P0, P1, P2, couleur="bleu", remplissage="bleu", opacite_fond=0.15)
texte(1.5, -1.4, "étape 0")
P3 = point(3.8, 0, visible=faux)
P4 = point(4.8, 0, visible=faux)
P5 = point(5.3, -0.866, visible=faux)
P6 = point(5.8, 0, visible=faux)
P7 = point(6.8, 0, visible=faux)
P8 = point(6.3, 0.866, visible=faux)
P9 = point(6.8, 1.732, visible=faux)
P10 = point(5.8, 1.732, visible=faux)
P11 = point(5.3, 2.598, visible=faux)
P12 = point(4.8, 1.732, visible=faux)
P13 = point(3.8, 1.732, visible=faux)
P14 = point(4.3, 0.866, visible=faux)
polygone(P3, P4, P5, P6, P7, P8, P9, P10, P11, P12, P13, P14, couleur="bleu", remplissage="bleu", opacite_fond=0.15)
texte(5.3, -1.4, "étape 1")
P15 = point(7.6, 0, visible=faux)
P16 = point(7.933, 0, visible=faux)
P17 = point(8.1, -0.289, visible=faux)
P18 = point(8.267, 0, visible=faux)
P19 = point(8.6, 0, visible=faux)
P20 = point(8.767, -0.289, visible=faux)
P21 = point(8.6, -0.577, visible=faux)
P22 = point(8.933, -0.577, visible=faux)
P23 = point(9.1, -0.866, visible=faux)
P24 = point(9.267, -0.577, visible=faux)
P25 = point(9.6, -0.577, visible=faux)
P26 = point(9.433, -0.289, visible=faux)
P27 = point(9.6, 0, visible=faux)
P28 = point(9.933, 0, visible=faux)
P29 = point(10.1, -0.289, visible=faux)
P30 = point(10.267, 0, visible=faux)
P31 = point(10.6, 0, visible=faux)
P32 = point(10.433, 0.289, visible=faux)
P33 = point(10.6, 0.577, visible=faux)
P34 = point(10.267, 0.577, visible=faux)
P35 = point(10.1, 0.866, visible=faux)
P36 = point(10.267, 1.155, visible=faux)
P37 = point(10.6, 1.155, visible=faux)
P38 = point(10.433, 1.443, visible=faux)
P39 = point(10.6, 1.732, visible=faux)
P40 = point(10.267, 1.732, visible=faux)
P41 = point(10.1, 2.021, visible=faux)
P42 = point(9.933, 1.732, visible=faux)
P43 = point(9.6, 1.732, visible=faux)
P44 = point(9.433, 2.021, visible=faux)
P45 = point(9.6, 2.309, visible=faux)
P46 = point(9.267, 2.309, visible=faux)
P47 = point(9.1, 2.598, visible=faux)
P48 = point(8.933, 2.309, visible=faux)
P49 = point(8.6, 2.309, visible=faux)
P50 = point(8.767, 2.021, visible=faux)
P51 = point(8.6, 1.732, visible=faux)
P52 = point(8.267, 1.732, visible=faux)
P53 = point(8.1, 2.021, visible=faux)
P54 = point(7.933, 1.732, visible=faux)
P55 = point(7.6, 1.732, visible=faux)
P56 = point(7.767, 1.443, visible=faux)
P57 = point(7.6, 1.155, visible=faux)
P58 = point(7.933, 1.155, visible=faux)
P59 = point(8.1, 0.866, visible=faux)
P60 = point(7.933, 0.577, visible=faux)
P61 = point(7.6, 0.577, visible=faux)
P62 = point(7.767, 0.289, visible=faux)
polygone(P15, P16, P17, P18, P19, P20, P21, P22, P23, P24, P25, P26, P27, P28, P29, P30, P31, P32, P33, P34, P35, P36, P37, P38, P39, P40, P41, P42, P43, P44, P45, P46, P47, P48, P49, P50, P51, P52, P53, P54, P55, P56, P57, P58, P59, P60, P61, P62, couleur="bleu", remplissage="bleu", opacite_fond=0.15)
texte(9.1, -1.4, "étape 2")
```

Pour tout entier naturel ~n~, on note ~c_n~ le nombre de côtés à l'étape ~n~, ~l_n~ la longueur d'un côté et ~p_n~ le périmètre.

1. Les premières étapes.
   a. Donner ~c_0~, ~l_0~ et ~p_0~.
   b. Par combien de segments chaque côté est-il remplacé à l'étape suivante ? En déduire ~c_1~, ~l_1~ et ~p_1~.
2. Le périmètre.
   a. Exprimer ~c_{n+1}~ en fonction de ~c_n~, puis ~l_{n+1}~ en fonction de ~l_n~. Quelle est la nature de chacune de ces suites ?
   b. Exprimer ~c_n~ et ~l_n~ en fonction de ~n~, puis montrer que $p_n=3\times\left(\dfrac{4}{3}\right)^n$.
   c. Déterminer le sens de variation de la suite ~(p_n)~.
3. La fonction `seuil(S)` doit renvoyer le plus petit entier ~n~ tel que ~p_n~ dépasse strictement `S`.

   ```python
   def seuil(S):
       n = 0
       p = 3
       while ......... :
           n = n + 1
           p = .........
       return n
   ```

   a. Compléter les pointillés.
   b. Que renvoient `seuil(100)` et `seuil(1000)` ? Que peut-on conjecturer sur le périmètre lorsque ~n~ devient grand ?
4. L'aire. On note ~A~ l'aire du triangle de départ et ~a_n~ l'aire de la figure à l'étape ~n~.
   a. Justifier que chaque triangle ajouté à l'étape ~n+1~ a pour aire $\dfrac{A}{9^{n+1}}$.
   b. Combien de triangles ajoute-t-on à l'étape ~n+1~ ? En déduire que $a_{n+1}-a_n=\dfrac{A}{3}\times\left(\dfrac{4}{9}\right)^n$.
   c. En additionnant les aires ajoutées, montrer que :

      $$a_n=A\left(\dfrac{8}{5}-\dfrac{3}{5}\times\left(\dfrac{4}{9}\right)^n\right)$$

   d. En déduire que, pour tout entier naturel ~n~, $a_n<\dfrac{8}{5}A$.
5. Qu'y a-t-il d'étonnant quand on compare les résultats des questions 3) et 4) ?
