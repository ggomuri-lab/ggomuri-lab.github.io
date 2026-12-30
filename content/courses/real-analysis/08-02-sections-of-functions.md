---
chapter: Chapter 8. Integration on Product Spaces
title: 8.1 Sections of Measurable Functions
---
:::def 8.4
For a function \(f\) on \(X\times Y\) and \(x\in X\), \(f_x\) is the function on \(Y\) given by \(f_x(y)=f(x,y)\). For \(y\in Y\), \(f^y\) is the function on \(X\) given by \(f^y(x)=f(x,y)\).
:::

If \(f\) is measurable on \(X\times Y\), are \(f_x\) and \(f^y\) measurable? Yes.

:::thm 8.5
Let \(f\) be an \((\mathscr S\times\mathscr T)\)-measurable function on \(X\times Y\). Then

1. (a) for each \(x\in X\), \(f_x\) is \(\mathscr T\)-measurable,
2. (b) for each \(y\in Y\), \(f^y\) is \(\mathscr S\)-measurable.
:::

:::proof
For an open set \(V\) in the range space put

$$
Q=\{(x,y):f(x,y)\in V\}=f^{-1}(V).
$$

\(Q\in\mathscr S\times\mathscr T\), and \(Q_x=\{y:f_x(y)\in V\}\). By Theorem 8.2, \(Q_x\in\mathscr T\), so \(f_x\) is \(\mathscr T\)-measurable. In the same way \(Q^y\in\mathscr S\), so \(f^y\) is \(\mathscr S\)-measurable. ∎
:::
