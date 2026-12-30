---
chapter: Chapter 19. Girsanov's Theorem
title: 19.1 Equivalent Probability Measures
---
Let \(W_t\) be a \(\mathbb P\)-Brownian motion and \(\mathbb E=\mathbb E^{\mathbb P}\) the expectation with respect to \(\mathbb P\). Let \(X_t=W_t+\theta t\) with a constant \(\theta\). We look for a probability measure \(\mathbb Q\) under which \(X_t\) is a Brownian motion.

:::def Absolute continuity
Let \(\mu,\nu\) be measures on \((X,\mathcal M)\). \(\nu\) is **absolutely continuous** with respect to \(\mu\) \((\nu\ll\mu)\) if \(\mu(E)=0\) implies \(\nu(E)=0\). \(\mu\) and \(\nu\) are **equivalent** if \(\nu\ll\mu\) and \(\mu\ll\nu\).
:::

:::thm Lévy's characterization of Brownian motion
Let \(X(t)=(X_1(t),\dots,X_n(t))\), \(X(0)=0\), be a continuous process in \(\mathbb R^n\) on \((\Omega,\mathcal F,\mathbb P)\). The following are equivalent.

1. \(X\) is a Brownian motion under \(\mathbb P\): its law is that of an \(n\)-dimensional Brownian motion.
2. \(X\) is a martingale under \(\mathbb P\), and \(X_i(t)X_j(t)-\delta_{ij}t\) is a martingale under \(\mathbb P\) for all \(i,j\).
:::

:::fix 교정
노트의 정리에는 \(X(0)=0\)이 빠져 있다.
:::

:::note Method
Show that \(\mathbb Q\) is well defined with respect to the filtration \(\{\mathcal F_t\}\), and that \(X_t\) and \(X_t^2-t\) are \(\mathbb Q\)-martingales. Then by Lévy's theorem \(X_t\) is a Brownian motion under \(\mathbb Q\).
:::
