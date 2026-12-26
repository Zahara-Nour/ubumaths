In the 19th century, Étienne-Jules Marey made popular a way of drawing train timetables: time on the horizontal axis, position along the railway on the vertical axis, and one line per train.

Here is an imaginary railway, ~240~ km long, with five stations.

| Station | A | B | C | D | E |
| --- | --- | --- | --- | --- | --- |
| Position (km) | $0$ | $60$ | $120$ | $180$ | $240$ |

Let ~t~ be the time since 8 am, in hours, and ~y~ the position of the train, in km. Assume that each train travels at constant speed between two stops. Ignore its length, and the time needed to speed up and slow down.

1. Reading a graph. Here is the journey of a stopping train. It runs on a different day from the trains in the next questions.

   ```courbe
   x: 0 ; 3.2
   y: 0 ; 260
   grille: 0.5 ; 60
   axes: x = t (hours after 8 am) ; y = y (km)
   données: (0 ; 0) ; (1 ; 60) ; (1.5 ; 60) ; (3 ; 240)
   taille: grande
   description: Graph of the stopping train: a broken line joining the points (0 ; 0), (1 ; 60), (1.5 ; 60) and (3 ; 240).
   ```

   a. Describe its journey: stations, times, speed of each part. What does the horizontal segment represent?
   b. Work out its average speed from A to E, stop included.
   c. Why does such a graph never have a vertical segment? What does a negative gradient mean?
2. Two trains. Train 1 leaves A at 8 am and travels towards E at ~80~ km/h, without stopping. Train 2 leaves E at 8.30 am and travels towards A at ~120~ km/h, without stopping.
   a. Express ~y~ in terms of ~t~ for train 1. At what time does it arrive at E?
   b. What is the gradient of the line of train 2? Show that its equation is ~y=-120t+300~. At what time does it arrive at A?
   c. Draw the two lines on the same graph.
3. At what time and at what place do trains 1 and 2 pass each other?
4. A single track. The railway has only one track, except in the stations, which have two. So two trains can be at the same place only in a station. Train 3, an express, travels from A to E at ~180~ km/h, without stopping. We would like it to leave at 9 am.
   a. Show that the equation of its line is ~y=180t-180~.
   b. At what time and at what place would it meet train 2? Is this allowed?
   c. At what time and at what place would it catch up with train 1? Is this allowed?
5. Choosing the departure. Train 3 must leave A after train 1. To keep things simple, no overtaking is allowed, even in a station. But trains 1 and 3 may arrive at E at the same time.
   a. What is the earliest possible arrival time for train 3? Find the equation of its line in this case, then its departure time.
   b. With this departure, where and when does it pass train 2? Does the timetable of the three trains work?
6. Trains following each other. A train leaves A every ~15~ minutes. They all travel towards E at ~80~ km/h, without stopping.
   a. The first one leaves at 8 am, the second one at 8.15 am. Write the equations of their lines. What can you say about the two lines?
   b. What distance separates these two trains when both are travelling?
