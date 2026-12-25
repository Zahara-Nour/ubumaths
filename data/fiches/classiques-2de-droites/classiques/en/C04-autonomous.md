In the 19th century, Étienne-Jules Marey made popular a way of drawing train timetables: time on the horizontal axis, position along the railway on the vertical axis, and one line per train.

Here is an imaginary railway, ~240~ km long, with five stations.

| Station | A | B | C | D | E |
| --- | --- | --- | --- | --- | --- |
| Position (km) | $0$ | $60$ | $120$ | $180$ | $240$ |

Let ~t~ be the time since 8 am, in hours, and ~y~ the position of the train, in km. Assume that each train travels at constant speed between two stops. Ignore its length, and the time needed to speed up and slow down.

1. Here is the journey of a stopping train. It runs on a different day from the trains in the next questions.

   ```courbe
   x: 0 ; 3.2
   y: 0 ; 260
   grille: 0.5 ; 60
   axes: x = t (hours after 8 am) ; y = y (km)
   données: (0 ; 0) ; (1 ; 60) ; (1.5 ; 60) ; (3 ; 240)
   taille: grande
   description: Graph of the stopping train: a broken line joining the points (0 ; 0), (1 ; 60), (1.5 ; 60) and (3 ; 240).
   ```

   Describe this journey: stations, times, speeds. Work out the average speed from A to E, stop included.
2. Train 1 leaves A at 8 am and travels towards E at ~80~ km/h, without stopping. Train 2 leaves E at 8.30 am and travels towards A at ~120~ km/h, without stopping. Find the equations of their lines and draw these lines. At what time and at what place do the two trains pass each other?
3. A single track. The railway has only one track, except in the stations, which have two. So two trains can be at the same place only in a station. Train 3, an express, travels from A to E at ~180~ km/h, without stopping. Show that it cannot leave at 9 am.
4. Train 3 must leave A after train 1. To keep things simple, no overtaking is allowed, even in a station. But trains 1 and 3 may arrive at E at the same time. Find the earliest possible departure time of train 3, then check that the timetable of the three trains works.
