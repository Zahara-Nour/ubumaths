L'exercice est constitué de deux parties indépendantes.

**Partie 1**

Pour tout entier $n$ supérieur ou égal à 1, on désigne par $f_n$ la fonction définie sur $[0\,;\,1]$ par :

$$f_n(x)=x^n\,\mathrm{e}^{x}$$

On note $C_n$ la courbe représentative de la fonction $f_n$ dans un repère $(O\,;\vec{i},\vec{j})$ du plan.

On désigne par $(I_n)$ la suite définie pour tout entier $n$ supérieur ou égal à 1 par :

$$I_n=\int_0^1x^n\,\mathrm{e}^{x}\,\mathrm{d}x.$$

1.
   1. On désigne par $F_1$ la fonction définie sur $[0\,;\,1]$ par :

      $$F_1(x)=(x-1)\,\mathrm{e}^{x}.$$

      Vérifier que $F_1$ est une primitive de la fonction $f_1$.
   2. Calculer $I_1$.
2. À l'aide d'une intégration par parties, établir la relation, pour tout $n$ supérieur ou égal à 1 :

   $$I_{n+1}=\mathrm{e}-(n+1)\,I_n.$$
3. Calculer $I_2$.
4. On considère la fonction `mystere` écrite dans le langage Python :

   ```python
   from math import e
   # la constante d'Euler e

   def mystere(n):
       a = 1
       L = [a]
       for i in range(1,n):
           a = e - (i + 1)*a
           L.append(a)
       return L
   ```

   À l'aide des questions précédentes, expliquer ce que renvoie l'appel `mystere(5)`.

**Partie 2**

1. Sur le graphique ci-dessous, on a représenté les courbes $C_1$, $C_2$, $C_3$, $C_{10}$, $C_{20}$ et $C_{30}$.

   ```figure
   fenetre: -1 ; 11 ; -1.35 ; 6.7
   taille: grande
   grille: 1 ; 1.125
   description: Six courbes sur l'intervalle [0 ; 1], dans un repère gradué de 0,1 en 0,1 en abscisse et de 0,5 en 0,5 en ordonnée. Elles partent toutes de l'origine et montent jusqu'au même point, d'abscisse 1 et d'ordonnée proche de 2,7. Plus n est grand, plus la courbe est basse. C10, C20 et C30 restent presque confondues avec l'axe des abscisses, puis montent très vite à l'approche de 1.
   ---
   ax = vecteur(point(-1, 0, visible=faux), point(10.9, 0, visible=faux), couleur="noir", epaisseur=1.2)
   ay = vecteur(point(0, -1.3, visible=faux), point(0, 6.65, visible=faux), couleur="noir", epaisseur=1.2)
   a = polygone(point(0.0, 0.0, visible=faux), point(0.455, 0.107, visible=faux), point(0.909, 0.224, visible=faux), point(1.364, 0.352, visible=faux), point(1.818, 0.491, visible=faux), point(2.273, 0.642, visible=faux), point(2.727, 0.806, visible=faux), point(3.182, 0.984, visible=faux), point(3.636, 1.177, visible=faux), point(4.091, 1.386, visible=faux), point(4.545, 1.611, visible=faux), point(5.0, 1.855, visible=faux), point(5.455, 2.118, visible=faux), point(5.909, 2.401, visible=faux), point(6.364, 2.706, visible=faux), point(6.818, 3.034, visible=faux), point(7.273, 3.386, visible=faux), point(7.727, 3.765, visible=faux), point(8.182, 4.172, visible=faux), point(8.636, 4.609, visible=faux), point(9.091, 5.077, visible=faux), point(9.545, 5.579, visible=faux), point(10.0, 6.116, visible=faux), point(9.545, 5.579, visible=faux), point(9.091, 5.077, visible=faux), point(8.636, 4.609, visible=faux), point(8.182, 4.172, visible=faux), point(7.727, 3.765, visible=faux), point(7.273, 3.386, visible=faux), point(6.818, 3.034, visible=faux), point(6.364, 2.706, visible=faux), point(5.909, 2.401, visible=faux), point(5.455, 2.118, visible=faux), point(5.0, 1.855, visible=faux), point(4.545, 1.611, visible=faux), point(4.091, 1.386, visible=faux), point(3.636, 1.177, visible=faux), point(3.182, 0.984, visible=faux), point(2.727, 0.806, visible=faux), point(2.273, 0.642, visible=faux), point(1.818, 0.491, visible=faux), point(1.364, 0.352, visible=faux), point(0.909, 0.224, visible=faux), point(0.455, 0.107, visible=faux), couleur="rouge", epaisseur=1.5)
   b = polygone(point(0.0, 0.0, visible=faux), point(0.455, 0.005, visible=faux), point(0.909, 0.02, visible=faux), point(1.364, 0.048, visible=faux), point(1.818, 0.089, visible=faux), point(2.273, 0.146, visible=faux), point(2.727, 0.22, visible=faux), point(3.182, 0.313, visible=faux), point(3.636, 0.428, visible=faux), point(4.091, 0.567, visible=faux), point(4.545, 0.732, visible=faux), point(5.0, 0.927, visible=faux), point(5.455, 1.155, visible=faux), point(5.909, 1.419, visible=faux), point(6.364, 1.722, visible=faux), point(6.818, 2.068, visible=faux), point(7.273, 2.463, visible=faux), point(7.727, 2.91, visible=faux), point(8.182, 3.414, visible=faux), point(8.636, 3.98, visible=faux), point(9.091, 4.615, visible=faux), point(9.545, 5.325, visible=faux), point(10.0, 6.116, visible=faux), point(9.545, 5.325, visible=faux), point(9.091, 4.615, visible=faux), point(8.636, 3.98, visible=faux), point(8.182, 3.414, visible=faux), point(7.727, 2.91, visible=faux), point(7.273, 2.463, visible=faux), point(6.818, 2.068, visible=faux), point(6.364, 1.722, visible=faux), point(5.909, 1.419, visible=faux), point(5.455, 1.155, visible=faux), point(5.0, 0.927, visible=faux), point(4.545, 0.732, visible=faux), point(4.091, 0.567, visible=faux), point(3.636, 0.428, visible=faux), point(3.182, 0.313, visible=faux), point(2.727, 0.22, visible=faux), point(2.273, 0.146, visible=faux), point(1.818, 0.089, visible=faux), point(1.364, 0.048, visible=faux), point(0.909, 0.02, visible=faux), point(0.455, 0.005, visible=faux), couleur="rouge", epaisseur=1.5)
   c = polygone(point(0.0, 0.0, visible=faux), point(0.455, 0.0, visible=faux), point(0.909, 0.002, visible=faux), point(1.364, 0.007, visible=faux), point(1.818, 0.016, visible=faux), point(2.273, 0.033, visible=faux), point(2.727, 0.06, visible=faux), point(3.182, 0.1, visible=faux), point(3.636, 0.156, visible=faux), point(4.091, 0.232, visible=faux), point(4.545, 0.333, visible=faux), point(5.0, 0.464, visible=faux), point(5.455, 0.63, visible=faux), point(5.909, 0.838, visible=faux), point(6.364, 1.096, visible=faux), point(6.818, 1.41, visible=faux), point(7.273, 1.791, visible=faux), point(7.727, 2.248, visible=faux), point(8.182, 2.793, visible=faux), point(8.636, 3.438, visible=faux), point(9.091, 4.196, visible=faux), point(9.545, 5.083, visible=faux), point(10.0, 6.116, visible=faux), point(9.545, 5.083, visible=faux), point(9.091, 4.196, visible=faux), point(8.636, 3.438, visible=faux), point(8.182, 2.793, visible=faux), point(7.727, 2.248, visible=faux), point(7.273, 1.791, visible=faux), point(6.818, 1.41, visible=faux), point(6.364, 1.096, visible=faux), point(5.909, 0.838, visible=faux), point(5.455, 0.63, visible=faux), point(5.0, 0.464, visible=faux), point(4.545, 0.333, visible=faux), point(4.091, 0.232, visible=faux), point(3.636, 0.156, visible=faux), point(3.182, 0.1, visible=faux), point(2.727, 0.06, visible=faux), point(2.273, 0.033, visible=faux), point(1.818, 0.016, visible=faux), point(1.364, 0.007, visible=faux), point(0.909, 0.002, visible=faux), point(0.455, 0.0, visible=faux), couleur="rouge", epaisseur=1.5)
   d = polygone(point(0, 0.0, visible=faux), point(4.5, 0.001, visible=faux), point(4.964, 0.003, visible=faux), point(5.308, 0.007, visible=faux), point(5.617, 0.012, visible=faux), point(5.906, 0.021, visible=faux), point(6.181, 0.034, visible=faux), point(6.445, 0.053, visible=faux), point(6.7, 0.08, visible=faux), point(6.948, 0.118, visible=faux), point(7.19, 0.171, visible=faux), point(7.427, 0.241, visible=faux), point(7.659, 0.336, visible=faux), point(7.887, 0.461, visible=faux), point(8.111, 0.624, visible=faux), point(8.331, 0.834, visible=faux), point(8.549, 1.102, visible=faux), point(8.763, 1.443, visible=faux), point(8.975, 1.872, visible=faux), point(9.184, 2.407, visible=faux), point(9.391, 3.071, visible=faux), point(9.596, 3.89, visible=faux), point(9.799, 4.893, visible=faux), point(10.0, 6.116, visible=faux), point(9.799, 4.893, visible=faux), point(9.596, 3.89, visible=faux), point(9.391, 3.071, visible=faux), point(9.184, 2.407, visible=faux), point(8.975, 1.872, visible=faux), point(8.763, 1.443, visible=faux), point(8.549, 1.102, visible=faux), point(8.331, 0.834, visible=faux), point(8.111, 0.624, visible=faux), point(7.887, 0.461, visible=faux), point(7.659, 0.336, visible=faux), point(7.427, 0.241, visible=faux), point(7.19, 0.171, visible=faux), point(6.948, 0.118, visible=faux), point(6.7, 0.08, visible=faux), point(6.445, 0.053, visible=faux), point(6.181, 0.034, visible=faux), point(5.906, 0.021, visible=faux), point(5.617, 0.012, visible=faux), point(5.308, 0.007, visible=faux), point(4.964, 0.003, visible=faux), point(4.5, 0.001, visible=faux), couleur="rouge", epaisseur=1.5)
   g = polygone(point(0, 0.0, visible=faux), point(6.5, 0.001, visible=faux), point(6.795, 0.002, visible=faux), point(7.014, 0.004, visible=faux), point(7.211, 0.007, visible=faux), point(7.395, 0.011, visible=faux), point(7.57, 0.018, visible=faux), point(7.738, 0.029, visible=faux), point(7.9, 0.044, visible=faux), point(8.058, 0.067, visible=faux), point(8.212, 0.1, visible=faux), point(8.363, 0.145, visible=faux), point(8.51, 0.209, visible=faux), point(8.655, 0.298, visible=faux), point(8.798, 0.418, visible=faux), point(8.938, 0.582, visible=faux), point(9.076, 0.803, visible=faux), point(9.213, 1.097, visible=faux), point(9.348, 1.487, visible=faux), point(9.481, 2.0, visible=faux), point(9.613, 2.67, visible=faux), point(9.743, 3.542, visible=faux), point(9.872, 4.668, visible=faux), point(10.0, 6.116, visible=faux), point(9.872, 4.668, visible=faux), point(9.743, 3.542, visible=faux), point(9.613, 2.67, visible=faux), point(9.481, 2.0, visible=faux), point(9.348, 1.487, visible=faux), point(9.213, 1.097, visible=faux), point(9.076, 0.803, visible=faux), point(8.938, 0.582, visible=faux), point(8.798, 0.418, visible=faux), point(8.655, 0.298, visible=faux), point(8.51, 0.209, visible=faux), point(8.363, 0.145, visible=faux), point(8.212, 0.1, visible=faux), point(8.058, 0.067, visible=faux), point(7.9, 0.044, visible=faux), point(7.738, 0.029, visible=faux), point(7.57, 0.018, visible=faux), point(7.395, 0.011, visible=faux), point(7.211, 0.007, visible=faux), point(7.014, 0.004, visible=faux), point(6.795, 0.002, visible=faux), point(6.5, 0.001, visible=faux), couleur="rouge", epaisseur=1.5)
   h = polygone(point(0, 0.0, visible=faux), point(6.5, 0.0, visible=faux), point(6.795, 0.0, visible=faux), point(7.014, 0.0, visible=faux), point(7.211, 0.0, visible=faux), point(7.395, 0.001, visible=faux), point(7.57, 0.001, visible=faux), point(7.738, 0.002, visible=faux), point(7.9, 0.004, visible=faux), point(8.058, 0.008, visible=faux), point(8.212, 0.014, visible=faux), point(8.363, 0.024, visible=faux), point(8.51, 0.042, visible=faux), point(8.655, 0.07, visible=faux), point(8.798, 0.116, visible=faux), point(8.938, 0.189, visible=faux), point(9.076, 0.305, visible=faux), point(9.213, 0.483, visible=faux), point(9.348, 0.757, visible=faux), point(9.481, 1.173, visible=faux), point(9.613, 1.799, visible=faux), point(9.743, 2.73, visible=faux), point(9.872, 4.105, visible=faux), point(10.0, 6.116, visible=faux), point(9.872, 4.105, visible=faux), point(9.743, 2.73, visible=faux), point(9.613, 1.799, visible=faux), point(9.481, 1.173, visible=faux), point(9.348, 0.757, visible=faux), point(9.213, 0.483, visible=faux), point(9.076, 0.305, visible=faux), point(8.938, 0.189, visible=faux), point(8.798, 0.116, visible=faux), point(8.655, 0.07, visible=faux), point(8.51, 0.042, visible=faux), point(8.363, 0.024, visible=faux), point(8.212, 0.014, visible=faux), point(8.058, 0.008, visible=faux), point(7.9, 0.004, visible=faux), point(7.738, 0.002, visible=faux), point(7.57, 0.001, visible=faux), point(7.395, 0.001, visible=faux), point(7.211, 0.0, visible=faux), point(7.014, 0.0, visible=faux), point(6.795, 0.0, visible=faux), point(6.5, 0.0, visible=faux), couleur="rouge", epaisseur=1.5)
   texte(1, -0.3, "0,1")
   texte(2, -0.3, "0,2")
   texte(3, -0.3, "0,3")
   texte(4, -0.3, "0,4")
   texte(5, -0.3, "0,5")
   texte(6, -0.3, "0,6")
   texte(7, -0.3, "0,7")
   texte(8, -0.3, "0,8")
   texte(9, -0.3, "0,9")
   texte(10, -0.3, "1")
   texte(-0.5, -1.125, "−0,5")
   texte(-0.5, 1.125, "0,5")
   texte(-0.5, 2.25, "1")
   texte(-0.5, 3.375, "1,5")
   texte(-0.5, 4.5, "2")
   texte(-0.5, 5.625, "2,5")
   texte(-0.25, -0.3, "0")
   texte(4.2, 2.05, "C₁", couleur="rouge")
   texte(5.7, 1.75, "C₂", couleur="rouge")
   texte(6.3, 0.58, "C₃", couleur="rouge")
   texte(7.5, 0.95, "C₁₀", couleur="rouge")
   texte(8.42, 0.42, "C₂₀", couleur="rouge")
   texte(9.85, 0.95, "C₃₀", couleur="rouge")
   ```

   1. Donner une interprétation graphique de $I_n$.
   2. Quelle conjecture peut-on émettre sur la limite de la suite $(I_n)$ ?
2. Montrer que pour tout $n$ supérieur ou égal à 1,

   $$0\leqslant I_n\leqslant\mathrm{e}\int_0^1x^n\,\mathrm{d}x.$$
3. En déduire $\lim\limits_{n\to+\infty}I_n$.
