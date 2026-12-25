Subtracting the equations of two spheres makes the squares disappear: the equation of a plane is left. In this way, a problem about spheres is replaced with a problem about planes and lines.

1. **The three spheres.** The signal travels $300\,000\times\dfrac{1}{15}=20\,000$ km in $\dfrac{1}{15}$ s and $300\,000\times\dfrac{1}{12}=25\,000$ km in $\dfrac{1}{12}$ s. In the chosen unit, the distances are $20$, $20$ and $25$:

   $$\begin{align*} (x-1)^2+(y-2)^2+(z-20)^2 &= 400 \\ (x-17)^2+(y-2)^2+(z-12)^2 &= 400 \\ (x-1)^2+(y-17)^2+(z-20)^2 &= 625 \end{align*}$$

   **The subtractions.** First equation minus second: the terms in $y$ cancel out, and

   $$\begin{align*} (x-1)^2-(x-17)^2 &= 32x-288 \\ (z-20)^2-(z-12)^2 &= -16z+256 \end{align*}$$

   So $32x-16z-32=0$, that is, $2x-z-2=0$.

   Third equation minus first: $(y-17)^2-(y-2)^2=625-400$, so $-30y+285=225$, and $y=2$.

   **The line.** The receiver is in the planes with equations $2x-z-2=0$ and $y=2$. Their normal vectors $\begin{pmatrix}2\\0\\-1\end{pmatrix}$ and $\begin{pmatrix}0\\1\\0\end{pmatrix}$ are not collinear: these planes intersect in a line. By letting $x=1+t$, we obtain $z=2x-2=2t$. **The receiver is on the line with parametric equations, where $t$ is a real number:**

   $$\begin{align*} x &= 1+t \\ y &= 2 \\ z &= 2t \end{align*}$$

   **The position.** We substitute into the equation of the first sphere:

   $$\begin{align*} t^2+0^2+(2t-20)^2 &= 400 \\ 5t^2-80t+400 &= 400 \\ 5t(t-16) &= 0 \end{align*}$$

   So $t=0$ or $t=16$, which gives the points $(1\,;2\,;0)$ and $(17\,;2\,;32)$. The second one is at an altitude of about $32\,000$ km, far above the ground. **The receiver is at $M(1\,;2\,;0)$.** We check: the squares of its distances from $S_1$, $S_2$ and $S_3$ are $400$, $256+144=400$ and $225+400=625$.

2. **The error.** In one millionth of a second, light travels $300\,000\times10^{-6}=0.3$ km. **The distance is wrong by $300$ m.**

   **The four equations.** The real distances are $23-b$, $23-b$, $28-b$ and $28-b$:

   $$\begin{align*} (x-1)^2+(y-2)^2+(z-20)^2 &= (23-b)^2 \\ (x-17)^2+(y-2)^2+(z-12)^2 &= (23-b)^2 \\ (x-1)^2+(y-17)^2+(z-20)^2 &= (28-b)^2 \\ (x+14)^2+(y-2)^2+(z-20)^2 &= (28-b)^2 \end{align*}$$

   **The subtractions.** The first two equations have the same right-hand side: as in question 1), we obtain $2x-z-2=0$. For the others, we calculate:

   $$\begin{align*} & (28-b)^2-(23-b)^2 \\ &= 784-56b-529+46b \\ &= 255-10b \end{align*}$$

   Third equation minus first: $-30y+285=255-10b$, so $30y=30+10b$.

   Fourth equation minus first: $(x+14)^2-(x-1)^2=30x+195$, so $30x+195=255-10b$ and $30x=60-10b$.

   Finally $z=2x-2$. **We obtain:**

   $$\begin{align*} x &= 2-\dfrac{b}{3} \\ y &= 1+\dfrac{b}{3} \\ z &= 2-\dfrac{2b}{3} \end{align*}$$

3. **The equation.** With $b=3s$, we have $x=2-s$, $y=1+s$ and $z=2-2s$. We substitute into the first equation. The left-hand side becomes:

   $$\begin{align*} & (1-s)^2+(s-1)^2+(-18-2s)^2 \\ &= 2(s-1)^2+4(s+9)^2 \\ &= 6s^2+68s+326 \end{align*}$$

   The right-hand side is $(23-3s)^2=9s^2-138s+529$. By subtracting the left-hand side from the right-hand side, we obtain $3s^2-206s+203=0$. The number $1$ is a solution, because $3-206+203=0$. The product of the two solutions is $\dfrac{203}{3}$: the other solution is $\dfrac{203}{3}$.

   **The choice.** For $s=\dfrac{203}{3}$, we would have $b=203$, and the real distance $23-b$ would be negative: this is impossible. So $s=1$ and $b=3$. **The receiver is at $M(1\,;2\,;0)$.** We check with the fourth satellite: $15^2+0^2+20^2=625=(28-3)^2$.

   **The clock error.** The number $b=3$ represents $3\,000$ km, which light travels in $\dfrac{3\,000}{300\,000}=0.01$ s. The displayed distances are too large, so the measured times are too: **the receiver's clock is $0.01$ s fast**.

   **The fourth satellite.** There are four unknowns: $x$, $y$, $z$ and $b$. With three satellites, we only have three equations. Without the equation for $S_4$, other solutions remain possible. For example, with $b=0$, the other three give $y=1$, $z=2x-2$ and $5x^2-90x-43=0$. The discriminant $8960$ is strictly positive: other points would work, and nothing would allow us to choose. With four satellites, the receiver knows its position and the exact time.
