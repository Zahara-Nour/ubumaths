Un randonneur suit un sentier de ~15~ km qui monte du bas d'une vallée jusqu'à un refuge. Samedi, il part du bas à 8 h et arrive au refuge à 18 h. Dimanche, il part du refuge à 8 h, redescend par le même sentier, arrive en bas à 14 h et y reste. Chaque jour, il marche à son rythme et fait des pauses quand il veut. Existe-t-il un lieu du sentier où il passe exactement à la même heure les deux jours ?

On note ~t~ le temps écoulé depuis 8 h, en heures, avec $t\in[0\,;10]$. On note ~m(t)~ sa distance au bas du sentier samedi et ~d(t)~ sa distance au bas du sentier dimanche. Ces distances sont en kilomètres et se mesurent le long du sentier.

1. Traduire l'énoncé.
   a. Donner les valeurs de ~m(0)~, ~m(10)~, ~d(0)~ et ~d(10)~.
   b. Expliquer pourquoi il est raisonnable de supposer que les fonctions ~m~ et ~d~ sont continues sur $[0\,;10]$. On le suppose dans tout l'exercice.
2. La même heure, le même lieu. Pour tout ~t~ de $[0\,;10]$, on pose ~h(t)=m(t)-d(t)~.
   a. Que signifie l'égalité ~h(t)=0~ pour le randonneur ? Calculer ~h(0)~ et ~h(10)~.
   b. Démontrer qu'il existe un lieu du sentier où le randonneur passe à la même heure les deux jours.
   c. Retrouver ce résultat sans calcul, en imaginant deux randonneurs qui marchent le même jour.
   d. Le randonneur peut faire des pauses et revenir sur ses pas. Décrire deux journées pour lesquelles plusieurs instants conviennent, puis deux journées pour lesquelles plusieurs lieux conviennent.
3. Un modèle. On suppose dans cette question que ~m(t)=0.45t^2-0.03t^3~ sur $[0\,;10]$, que ~d(t)=15-2.5t~ sur $[0\,;6]$ et que ~d(t)=0~ sur $[6\,;10]$.
   a. Vérifier que ce modèle respecte les horaires de l'énoncé. Montrer que ~m~ est strictement croissante sur $[0\,;10]$.
   b. Démontrer que l'équation ~h(t)=0~ a une unique solution $\alpha$ dans $[0\,;10]$. On étudiera séparément les intervalles $[0\,;6]$ et $]6\,;10]$.
   c. À la calculatrice, encadrer $\alpha$ par deux décimaux d'écart ~0.01~. À quelle heure et à quelle distance du bas se trouve le lieu cherché ?
4. Le rôle des horaires. On revient au cas général : ~m~ et ~d~ sont continues, et le trajet du samedi ne change pas.
   a. Dimanche, le randonneur ne part du refuge qu'à 19 h. Le raisonnement de la question 2) s'applique-t-il encore ?
   b. Dimanche, il part du refuge à 10 h, arrive en bas à 16 h et y reste. On suppose que, samedi, il n'atteint pas le refuge avant 18 h et qu'il ne repasse pas par le bas après son départ. Démontrer que le résultat de la question 2) b) est encore vrai.
5. Cinq heures de marche. On sait seulement que ~m~ est continue sur $[0\,;10]$, que ~m(0)=0~ et que ~m(10)=15~. Existe-t-il forcément une période de ~5~ heures consécutives, samedi, pendant laquelle la distance au bas augmente d'exactement ~7.5~ km ? Pour tout ~t~ de $[0\,;5]$, on pose ~k(t)=m(t+5)-m(t)~.
   a. Que mesure ~k(t)~ ? Justifier que ~k~ est continue sur $[0\,;5]$.
   b. Calculer ~k(0)+k(5)~. En déduire que ~7.5~ est compris entre ~k(0)~ et ~k(5)~.
   c. Conclure.
