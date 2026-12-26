Une voiture parcourt ~75~ km en ~30~ minutes. A-t-elle forcément roulé, à un instant au moins, à la vitesse exacte de ~150~ km/h ? Deux théorèmes, étudiés après le lycée, permettent de répondre.

**Ce que l'on admet.** Soit ~a~ et ~b~ deux nombres tels que ~a<b~, et ~f~ une fonction dérivable sur $[a\,;b]$. Sa courbe se trace sans lever le crayon, et elle a un point le plus haut et un point le plus bas : la fonction ~f~ admet un maximum et un minimum sur $[a\,;b]$.

**Rappel.** Si une fonction dérivable admet un maximum ou un minimum en un nombre ~c~ situé **strictement entre** ~a~ et ~b~, alors ~f'(c)=0~.

**Théorème de Rolle.** Si ~f~ est dérivable sur $[a\,;b]$ et si ~f(a)=f(b)~, alors il existe au moins un nombre ~c~ strictement compris entre ~a~ et ~b~ tel que ~f'(c)=0~.

1. Démonstration du théorème de Rolle. Soit ~f~ une fonction dérivable sur $[a\,;b]$ telle que ~f(a)=f(b)~.
   a. On suppose que le maximum ou le minimum de ~f~ est atteint en un nombre ~c~ strictement compris entre ~a~ et ~b~. Que vaut ~f'(c)~ ?
   b. On suppose au contraire que le maximum et le minimum de ~f~ ne sont atteints qu'en ~a~ ou en ~b~. Démontrer qu'ils sont égaux. Que peut-on dire de la fonction ~f~ ? Conclure.
2. Un exemple et un piège.
   a. Soit ~f(x)=x(x-4)^2~ sur $[0\,;4]$. Vérifier que ~f(0)=f(4)~. Développer ~f(x)~, calculer ~f'(x)~, puis déterminer le nombre ~c~ du théorème de Rolle.
   b. Soit $g(x)=|x|$ sur $[-1\,;1]$. Vérifier que ~g(-1)=g(1)~. Calculer ~g'(x)~ pour ~x<0~, puis pour ~x>0~. Existe-t-il un nombre ~c~ tel que ~g'(c)=0~ ? Pourquoi cela ne contredit-il pas le théorème de Rolle ?
3. Le **théorème des accroissements finis**. On ne suppose plus que ~f(a)=f(b)~. Soit ~f~ une fonction dérivable sur $[a\,;b]$, $A$ et $B$ les points de sa courbe d'abscisses ~a~ et ~b~, et ~p~ la pente de la sécante $(AB)$ :

   $$p=\dfrac{f(b)-f(a)}{b-a}$$

   ```courbe
   x: 0 ; 6
   y: 0 ; 5
   grille: 1 ; 1
   f(x) = 4-(x-1)/2-0.08*(x-1)*(5-x)*(7-x) sur [1 ; 5]   bleu
   s(x) = 4-(x-1)/2   orange
   t(x) = 1.863-(x-2.5695)/2   vert pointillé
   points: A(1 ; 4), B(5 ; 2), C(2.5695 ; 1.863)
   taille: moyenne
   description: La courbe d'une fonction entre les points A et B, la sécante (AB) et, en pointillés, la tangente à la courbe en un point C situé entre A et B.
   ```

   Pour tout ~x~ de $[a\,;b]$, on pose ~g(x)=f(x)-f(a)-p(x-a)~ : c'est l'écart entre la courbe et la sécante.
   a. Calculer ~g(a)~ et ~g(b)~.
   b. Exprimer ~g'(x)~ en fonction de ~f'(x)~ et de ~p~. En appliquant le théorème de Rolle à ~g~, démontrer qu'il existe au moins un nombre ~c~ strictement compris entre ~a~ et ~b~ tel que ~f'(c)=p~.
   c. Que peut-on dire de la tangente à la courbe au point d'abscisse ~c~ et de la sécante $(AB)$ ?
4. Deux exemples. Déterminer le nombre ~c~ du théorème des accroissements finis :
   a. pour la fonction ~f(x)=x^2~ sur un intervalle $[a\,;b]$ quelconque ;
   b. pour la fonction $f(x)=\dfrac{1}{x}$ sur $[1\,;4]$.
5. Trois applications.
   a. En 1re, on admet que si ~f'(x)>0~ pour tout ~x~ d'un intervalle $I$, alors ~f~ est strictement croissante sur $I$. Le démontrer : prendre deux nombres ~a<b~ de $I$ et étudier le signe de ~f(b)-f(a)~.
   b. Un **radar-tronçon** mesure la durée mise par une voiture pour aller d'un point à un autre de l'autoroute, où la vitesse est limitée à ~130~ km/h. Une voiture parcourt ~75~ km en ~30~ minutes. On note $d(t)$ la distance parcourue, en km, au bout de ~t~ heures, et on suppose que la fonction ~d~ est dérivable. Que représente $d'(t)$ ? Démontrer que la voiture a roulé à ~150~ km/h à un instant au moins.
   c. Soit ~x~ un nombre strictement positif. En appliquant le théorème des accroissements finis à la fonction racine carrée sur $[x\,;x+1]$, démontrer que :

      $$\dfrac{1}{2\sqrt{x+1}}<\sqrt{x+1}-\sqrt{x}<\dfrac{1}{2\sqrt{x}}$$

   d. En prenant ~x=10000~, démontrer que $0.00499<\sqrt{10001}-100<0.005$. On pourra vérifier que $\sqrt{10001}<100.2$.
