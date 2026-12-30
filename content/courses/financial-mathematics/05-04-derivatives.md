---
chapter: Chapter 5. Stochastic Differential Equations
title: 5.2 Financial Derivatives
---
:::def Financial derivatives
A **financial derivative** is a contract between two parties to exchange goods or assets at a future **exercise time**. Its value at exercise is determined by the price of the **underlying asset**; for this reason derivatives are also called **contingent claims**.
:::

The underlying can be anything: stocks, bonds, interest rates, exchange rates, commodities, weather. Typically it means a basic asset traded in a financial market, one that carries ownership of real wealth and is traded in an open market, such as stocks, currencies, commodities and bonds.

The value of the underlying at the future exercise time is random. So every derivative carries **risk** and **uncertainty**. We cannot know or exactly predict future prices, so the return on a financial asset is uncertain.

:::def No arbitrage
Theoretical pricing of derivatives rests on the principle that **there is no arbitrage**. Arbitrage is a trade that makes a profit from price differences between two or more markets without taking on additional risk. For example, if bank A lends at 5% and bank B pays 6% on savings, one can borrow from A, deposit in B, and earn a profit with no money of one's own.
:::

To apply no-arbitrage to pricing we need a **model** of the underlying. A model is a simple way to generate possible future behaviour of the market, and through it we can assess risk quantitatively.

:::def Positions and forward contracts
A derivative contract has a buyer, who holds the **long position**, and a seller, who holds the **short position**. A **forward contract** is an agreement to buy or sell the underlying at a given future time for a given price. It is traded over the counter, no cash changes hands when it is signed, and both parties are obliged to perform it.

The **payoff function** of a position is the money value of the exchange at maturity. With underlying price \(S(T)\) at maturity \(T\) and delivery price \(K\), the payoff of the long position is \(S(T)-K\): the buyer obtains something worth \(S(T)\) for \(K\).
:::

:::def Options
An **option** gives its holder the right, not the obligation, to exercise. The holder does not exercise if doing so would lose money. The time of exercise is the **expiration date** or **expiry**. A **European option** can be exercised only at expiry, an **American option** at any time. A **call option** gives the right to buy the underlying at a fixed **strike price** on the agreed date. With maturity \(T\) and underlying price \(S(T)\), the payoff of a European call is

$$
(S(T)-K)^+=\max\{0,\,S(T)-K\}.
$$
:::
