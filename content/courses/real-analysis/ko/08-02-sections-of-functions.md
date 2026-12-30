:::def 8.4
\(X\times Y\) 위의 function \(f\)와 \(x\in X\)에 대해 \(f_x\)는 \(f_x(y)=f(x,y)\)로 주어지는 \(Y\) 위의 function이다. \(y\in Y\)에 대해 \(f^y\)는 \(f^y(x)=f(x,y)\)로 주어지는 \(X\) 위의 function이다.
:::

\(f\)가 \(X\times Y\)에서 measurable이면 \(f_x\)와 \(f^y\)도 measurable인가? 그렇다.

:::thm 8.5
\(f\)를 \(X\times Y\) 위의 \((\mathscr S\times\mathscr T)\)-measurable function이라 하자. 그러면

1. (a) 각 \(x\in X\)에 대해 \(f_x\)는 \(\mathscr T\)-measurable이다.
2. (b) 각 \(y\in Y\)에 대해 \(f^y\)는 \(\mathscr S\)-measurable이다.
:::

:::proof
range space의 open set \(V\)에 대해

$$
Q=\{(x,y):f(x,y)\in V\}=f^{-1}(V).
$$

\(Q\in\mathscr S\times\mathscr T\)이고 \(Q_x=\{y:f_x(y)\in V\}\)이다. Theorem 8.2에 의해 \(Q_x\in\mathscr T\)이므로 \(f_x\)는 \(\mathscr T\)-measurable이다. 같은 방법으로 \(Q^y\in\mathscr S\)이므로 \(f^y\)는 \(\mathscr S\)-measurable이다. ∎
:::
