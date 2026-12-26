For each statement, ask which levels it links: the sign of ~f'~ gives the variations of ~f~; the sign of ~f''~ gives the variations of ~f'~, and so the convexity of ~f~.

1. **False.** An extremum of ~f~ is read from a **change of sign** of ~f'~, not just from ~f'~ being zero. Counterexample: ~f(x)=(x-2)^3~. Then ~f'(x)=3(x-2)^2~, so ~f'(2)=0~; but ~f'(x)>0~ for ~x!=2~: ~f'~ does not change sign, ~f~ is increasing on $\mathbb{R}$ and has no extremum at ~2~ (the curve only has a horizontal tangent at ~2~).

2. **False.** "~f~ is decreasing" is read from the **sign** of ~f'~ (~f'<=0~), not from its variations. Counterexample: ~f(x)=e^(-x)~. Then ~f'(x)=-e^(-x)<0~, so ~f~ is decreasing on $\mathbb{R}$; but ~f''(x)=e^(-x)>0~, so ~f'~ is **increasing** on $\mathbb{R}$. Trap: mixing up the variations of ~f~ and those of ~f'~.

3. **False.** A point of inflection requires ~f''~ to be zero **and to change sign**. Counterexample: ~f(x)=(x-1)^4~. Then ~f'(x)=4(x-1)^3~ and ~f''(x)=12(x-1)^2~, so ~f''(1)=0~; but ~f''(x)>=0~ on $\mathbb{R}$: ~f~ is convex on $\mathbb{R}$, its curve stays above its tangent at ~1~ and does not cross it. No point of inflection.

4. **True.** This is the property from the course (admitted): for a differentiable function, ~f~ convex on $I$ is equivalent to ~f'~ increasing on $I$. Here, the convexity of ~f~ is read from the variations of ~f'~.

5. **False.** The sign of ~f'~ gives the **variations** of ~f~, not its convexity. Counterexample: ~f(x)=-e^(-x)~. Then ~f'(x)=e^(-x)>0~: ~f~ is increasing; but ~f''(x)=-e^(-x)<0~: ~f'~ is decreasing, so ~f~ is **concave** on $\mathbb{R}$. Trap: "positive" (sign of ~f'~) is not "increasing" (variations of ~f'~).

6. **True.** At the point of inflection with ~x~-coordinate ~a~, ~f''~ is zero and changes sign. So ~f'~ changes direction at ~a~: ~f'~ has a local extremum at ~a~.
