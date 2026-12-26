**Partie I**

1. L'introduction des truites a lieu à l'instant $t=0$ :

   $$f(0)=400\,\mathrm{e}^0+40=400+40=440.$$

   Il y avait $440$ crapauds dans le lac.
2. On dérive un produit, avec $u(t)=0{,}04t^2-8t+400$ et $v(t)=\mathrm{e}^{t/50}$. Le terme constant $40$ a une dérivée nulle. On a :

   $$u'(t)=0{,}08t-8$$

   et

   $$v'(t)=\dfrac{1}{50}\,\mathrm{e}^{t/50}=0{,}02\,\mathrm{e}^{t/50}$$

   Pour tout $t$ de $[0\,;\,120]$, $f'(t)=u'(t)\,v(t)+u(t)\,v'(t)$. On met $\mathrm{e}^{t/50}$ en facteur : $f'(t)=N(t)\,\mathrm{e}^{t/50}$, avec

   $$\begin{array}{rcl}N(t)&=&0{,}08t-8\\
   &&+\,0{,}02\left(0{,}04t^2-8t+400\right)\\
   &=&0{,}08t-8\\
   &&+\,0{,}0008t^2-0{,}16t+8\\
   &=&0{,}0008t^2-0{,}08t\\
   &=&0{,}0008\,t(t-100)\end{array}$$

   Comme $0{,}0008=8\times10^{-4}$, on obtient bien :

   $$f'(t)=t(t-100)\,\mathrm{e}^{t/50}\times8\times10^{-4}.$$
3. Les nombres $\mathrm{e}^{t/50}$ et $8\times10^{-4}$ sont strictement positifs, et $t\geqslant0$. Donc $f'(t)$ a le signe de $t-100$ pour $t>0$ : il est négatif avant $100$, nul en $100$, positif après $100$. De plus, $f'(0)=0$.

   On calcule les valeurs utiles, avec $f(0)=440$ :

   $$\begin{array}{rcl}f(100)&=&(400-800+400)\,\mathrm{e}^{2}+40\\
   &=&40\end{array}$$

   et

   $$\begin{array}{rcl}f(120)&=&(576-960+400)\,\mathrm{e}^{2{,}4}+40\\
   &=&16\,\mathrm{e}^{2{,}4}+40\\
   &\approx&216{,}37.\end{array}$$

   ```variation
   variable: t
   domain: 0, 100, 120

   sign: f'(t)
     0: z
     0,100: -
     100: z
     100,120: +

   variation: f(t)
     0: 440, top
     100: 40, bottom
     120: 216.37, top
   ```

   La fonction $f$ est strictement décroissante sur $[0\,;\,100]$ et strictement croissante sur $[100\,;\,120]$. Dans le tableau, $216{,}37$ est une valeur approchée de $f(120)$ ; les deux autres valeurs sont exactes.
4.
   1. D'après le tableau de variations, $f$ atteint son minimum en $t=100$, et ce minimum vaut $40$.

      Il faut donc $J=100$ jours pour que le nombre de crapauds atteigne son minimum, qui est de $40$ crapauds.
   2. Sur $[100\,;\,120]$, la fonction $f$ est continue, car dérivable, et strictement croissante. De plus, $f(100)=40$ et $f(120)\approx216{,}37$. Le nombre $140$ est compris entre ces deux valeurs.

      D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f(t)=140$ admet une unique solution $\alpha$ sur $[100\,;\,120]$. Comme $f$ est strictement croissante sur cet intervalle, $f(t)>140$ pour tout $t$ de $]\alpha\,;\,120]$ : le nombre de crapauds dépassera bien $140$ individus.
   3. À la calculatrice, $f(115)\approx129{,}77$ et $f(116)\approx144{,}20$, donc $115<\alpha<116$. Plus précisément, $\alpha\approx115{,}7$.

      Le nombre de crapauds dépassera $140$ individus au bout d'environ $115{,}7$ jours, c'est-à-dire au cours du $116^{\text{e}}$ jour.

**Partie II**

1. Les trois quarts des lacs ne sont pas infectés : $P\left(\overline{L}\right)=0{,}75$, donc $P(L)=0{,}25$. Dans un lac infecté, un têtard est contaminé avec la probabilité $P_L(T)=0{,}74$, donc $P_L\left(\overline{T}\right)=1-0{,}74=0{,}26$.

   ```probtree
   L:0.25
     T:0.74
     \overline{T}:0.26
   \overline{L}:0.75
     T:0
     \overline{T}:1
   ```
2. Les évènements $L$ et $\overline{L}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(T)&=&P(L\cap T)+P\left(\overline{L}\,\cap\,T\right)\\
   &=&0{,}25\times0{,}74+0{,}75\times0\\
   &=&0{,}185.\end{array}$$
3. On cherche la probabilité de $L$ sachant $\overline{T}$. On calcule d'abord :

   $$P\left(\overline{T}\right)=1-P(T)=1-0{,}185=0{,}815$$

   et

   $$P\left(L\,\cap\,\overline{T}\right)=0{,}25\times0{,}26=0{,}065$$

   Donc :

   $$P_{\overline{T}}(L)=\dfrac{P\left(L\,\cap\,\overline{T}\right)}{P\left(\overline{T}\right)}=\dfrac{0{,}065}{0{,}815}\approx0{,}080.$$

   Si le têtard n'est pas contaminé, la probabilité que le lac soit infecté est d'environ $0{,}080$.
