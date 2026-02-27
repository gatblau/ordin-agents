# Cost and benefit of controls

## The comparison

A control is worth its cost when it removes more expected loss than it costs, over the same period. The figures:

- **Expected loss before:** the mean loss per period with the current ranges.
- **Expected loss after:** the mean loss per period with the ranges as they would be after the control.
- **Reduction:** `expected loss before − expected loss after`.
- **Control cost** per period: the cost to buy, build and run it, spread over its life as the input says.
- **Net benefit:** `reduction − control cost`.
- **Return on security investment (ROSI)** = net benefit ÷ control cost.

Example, for an invented payments service: a simulated mean loss of 120,000 a year before, 45,000 after (with the after ranges from the security lead's estimate), and a control costing 30,000 a year from the vendor's quote. Reduction 75,000; net benefit 45,000; ROSI 1.5.

## Where the after ranges come from

The ranges after a control need a source as much as the ranges before. A control usually changes one thing: how often events happen, or how much each costs. Ask the estimator which, and by how much, and record their name. When no one can say, the comparison is not made and the question goes to the control owner or the architect. A control's effect is never assumed from its name or its vendor's claims.

## Reading it

- Compare tails as well as means. A control that barely moves the mean may cut the P95 sharply, which matters when the appetite is about bad periods. Show both tables.
- Compare several controls on the same footing, and say when two controls overlap, so their reductions cannot simply be added.
- Say what the comparison leaves out: benefits with no figure, such as meeting an obligation, and costs with no figure, such as friction for users.

The comparison informs a decision; a person makes it. The architect designs the control, and the sponsor or the person the risk policy names decides whether to buy it.
