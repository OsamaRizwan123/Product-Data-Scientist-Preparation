# Session 1 — Variables, constants and parameters

Status: introduced; exercise pending.

A variable represents a quantity that can change. A parameter describes a relationship or model setting; it may be estimated from data. A constant is held fixed within the chosen model. The same quantity may play different roles depending on the problem.

## Worked example: delivery costs
Let d be distance in km, a be a fixed charge in AED and b be the cost per km in AED/km. Then C(d) = a + bd. Both terms have units of AED. At zero distance the cost is a. This assumes constant marginal cost; congestion or distance tiers could invalidate it.

## Independent exercise: food delivery profitability
A platform earns percentage commission on completed orders and charges a delivery fee. It pays riders, funds customer discounts, incurs fixed monthly expenses and receives some orders that are cancelled.

Construct a monthly profit formula without numerical inputs. Define your variables, units, assumptions and relationships. Distinguish total requests from completed orders. Consider whether cancelled orders incur costs and whether discounts are platform-funded.

Hint: separate revenue and costs; distinguish per-order amounts from monthly totals.

The full solution is intentionally withheld until the learner attempts the exercise.

## Interview preparation
- Easy: What distinguishes a variable from a parameter? Answer: their role in the model; variables vary over modeled cases or decisions, while parameters characterize relationships or settings.
- Intermediate: Why check units? Answer: additive terms must represent compatible quantities; multiplying a per-order cost by order count yields total cost.
- Advanced: How would you validate a profit model? Answer: reconcile predictions with accounting data, test boundary cases, segment heterogeneous orders, and examine assumptions and sensitivity.

Next: linear and proportional relationships.
