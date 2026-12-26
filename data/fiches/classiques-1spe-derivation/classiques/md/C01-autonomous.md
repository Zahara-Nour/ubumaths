Selon une légende grecque, un oracle demanda de doubler le volume d'un autel cubique. Si l'arête de l'autel mesure ~1~, celle du nouvel autel est le nombre positif $\alpha$ tel que $\alpha^3=2$ : on le note $\sqrt[3]{2}$. Pour le calculer, on utilise la fonction ~f~ définie sur $]0\,;+\infty[$ par ~f(x)=x^3-2~.

Source : Théon de Smyrne, Exposition des connaissances mathématiques utiles pour la lecture de Platon, qui cite Ératosthène.

L'idée de Newton est de remplacer la courbe par une tangente. On part de ~x_0=2~. La tangente à la courbe de ~f~ au point d'abscisse ~x_0~ coupe l'axe des abscisses au point d'abscisse ~x_1~ ; la tangente au point d'abscisse ~x_1~ le coupe au point d'abscisse ~x_2~, et ainsi de suite. La première tangente est tracée en pointillés.

```courbe
x: 0 ; 2.5
y: -4 ; 8
grille: 1 ; 2
f(x) = x^3 - 2 sur ]0 ; 2.5]   bleu   nom=C_f
tangente: f ; 2
taille: moyenne
description: Courbe de la fonction f et sa tangente au point d'abscisse 2 ; la tangente coupe l'axe des abscisses un peu à droite de la courbe.
```

1. Étudier le sens de variation de ~f~ et montrer que $1<\alpha<2$. Démontrer que la tangente au point d'abscisse ~a>0~ coupe l'axe des abscisses au point d'abscisse $\dfrac{2a^3+2}{3a^2}$.
2. Écrire une fonction Python `newton(n)` qui renvoie ~x_n~. Donner des valeurs approchées de ~x_1~ à ~x_5~. Que peut-on conjecturer ?
3. Développer ~(x-a)^2 (x+2a)~. En déduire la position de la courbe de ~f~ par rapport à ses tangentes, puis démontrer que $x_n\geqslant\alpha$ pour tout entier naturel ~n~ et que la suite ~(x_n)~ est décroissante. On admet que tous les nombres ~x_n~ sont strictement positifs.
4. À l'aide de ~x_4~ et du cube de deux nombres décimaux bien choisis, donner un encadrement de $\alpha$ d'amplitude ~0.00001~.
