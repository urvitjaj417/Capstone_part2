# Manual Review Cases — Ambiguous Retention Decisions

**Analyst:** Capstone Submission  
**Date:** 2025-09-30  
**Criteria for inclusion:** Customers where RFM segment and additional signals give conflicting retention signals.

---

## Case 1 — CUST00004 (Dormant, but high single-order value)
**Data:** Recency=131d, Frequency=1 (180d), Monetary=₹1,604, Sessions=1, Tickets=0, Churn=1, Priority=high  
**Conflict:** Assigned "Dormant" due to low frequency and high recency, but ₹1,604 gross spend from a single order is high — this could be a gift-purchase customer who buys once a year for specific occasions.  
**Decision:** Send a targeted re-engagement email referencing their category (Fragrance). Do not discount immediately — test with a "new arrivals" message first. If no response in 21 days, escalate to 10% off.

---

## Case 2 — CUST00025 (Dormant but web-active)
**Data:** Recency=165d, Frequency=1, Monetary=₹518, Sessions=11, Tickets=0, Churn=1, Priority=high  
**Conflict:** Long recency puts this in Dormant, but 11 sessions in the last 30 days shows ongoing product interest. This customer is browsing but not buying — classic cart abandonment profile.  
**Decision:** NOT a standard dormant customer. Send an abandoned-cart recovery email ("Items you viewed are running low") with a 10% offer. High probability of conversion given active web engagement.

---

## Case 3 — CUST00026 (High-Value Unhappy but NOT churning)
**Data:** Recency=72d, Frequency=3, Monetary=₹3,561, Return Rate=33%, Tickets=1, Sessions=14, Churn=0, Priority=medium  
**Conflict:** High return rate and a support ticket should signal risk, but this customer is NOT churning and has 14 sessions. They are still actively engaged despite friction.  
**Decision:** Do not send a retention discount — they are already retained. Instead, address the return reason (likely product-fit issue). Assign to customer success for a proactive "how was your last order?" check-in. The goal is to prevent the return rate from rising further, not to retain them with a discount.

---

## Case 4 — CUST00027 (High-Value Unhappy, 100% return rate)
**Data:** Recency=70d, Frequency=1, Monetary=₹2,128, Return Rate=100%, Tickets=1, Sessions=11, Churn=0, Priority=medium  
**Conflict:** This customer returned their only order in the window but is NOT churning and has 11 sessions. They clearly want to buy but something went wrong with the order.  
**Decision:** Escalate to manual support review — understand why the item was returned (wrong size, damaged, product reaction). Offer a replacement or ₹200 goodwill credit. Do NOT send a discount — they need the underlying issue fixed, not a price reduction. High recovery potential given web activity.

---

## Case 5 — CUST00038 (High-Value Unhappy but stable)
**Data:** Recency=51d, Frequency=3, Monetary=₹1,956, Return Rate=0%, Tickets=1, Sessions=5, Churn=0, Priority=medium  
**Conflict:** Flagged as High-Value Unhappy due to a ticket, but return rate is zero and churn is 0. The ticket may have been resolved satisfactorily.  
**Decision:** Check ticket sentiment score — if it was positive at close, no action needed beyond a standard loyalty nudge. If sentiment was negative, send a personal "how are we doing?" email from the support team.

---

## Case 6 — CUST00041 (Discount-Sensitive but churning)
**Data:** Recency=54d, Frequency=1, Monetary=₹367, Discount=high, Sessions=5, Churn=1, Priority=medium  
**Conflict:** Discount-Sensitive segment usually buys when deals are available, but this customer is churning. Either the last discount wasn't compelling enough or they've found a cheaper alternative.  
**Decision:** Test with a one-time higher-value offer (20% off vs usual 10%) to determine price sensitivity threshold. If no conversion, move to suppression list — continuing to offer discounts to non-converters wastes margin.

---

## Case 7 — CUST00043 (Discount-Sensitive but NOT churning, low priority)
**Data:** Recency=24d, Frequency=1, Monetary=₹363, Discount=high, Sessions=3, Churn=0, Priority=low  
**Conflict:** Assigned Discount-Sensitive and "low" priority, but recency is very good (24 days). This customer just purchased — discount dependency may be because it's their first order and they used a welcome code.  
**Decision:** Do NOT send another discount — they are retained. Send a loyalty enrolment offer and wait for natural repurchase. Monitor the 45-day window; if no second purchase, then send a gentle nudge.

---

## Case 8 — CUST00016 (Dormant, zero monetary, but high priority)
**Data:** Recency=215d, Frequency=0 (180d), Monetary=₹0, Sessions=2, Priority=high  
**Conflict:** CRM team has flagged this as "high" priority despite zero spend in 180 days. This may mean they were valuable before the 180-day window (older history not captured in RFM) or they signed up but never purchased.  
**Decision:** Check full order history (not just 180d window). If they purchased before the window, treat as a long-dormant win-back case. If they have zero all-time orders, treat as a never-converted lead — use a first-purchase incentive rather than a retention offer.

---

## Case 9 — CUST00018 (Dormant but web-active)
**Data:** Recency=111d, Frequency=1, Monetary=₹329, Sessions=3, Churn=1, Priority=high  
**Conflict:** Dormant by recency rule but 3 sessions suggest marginal web interest. ₹329 spend is low.  
**Decision:** Low-budget email-only re-engagement ("New arrivals in [preferred_category]"). If no response in 14 days, suppress. The web activity is too low to justify a discount offer.

---

## Case 10 — CUST00035 (Dormant, moderate spend, web-active)
**Data:** Recency=127d, Frequency=1, Monetary=₹780, Sessions=6, Churn=1, Priority=high  
**Conflict:** Dormant by recency but 6 sessions in the last 30 days is above average for this segment. Moderate spend of ₹780.  
**Decision:** This is a borderline At-Risk / Dormant case. Treat as At-Risk for campaign purposes — send a personalised win-back offer (10% off). The web activity justifies the spend; conversion probability is higher than a true dormant customer.

---

## Summary Table

| Customer ID | Segment | Conflict | Decision |
|---|---|---|---|
| CUST00004 | Dormant | High single-order value | Category re-engagement email, no immediate discount |
| CUST00025 | Dormant | High web sessions | Abandoned-cart recovery email with 10% off |
| CUST00026 | High-Value Unhappy | Not churning despite friction | Service check-in, no discount |
| CUST00027 | High-Value Unhappy | 100% returns but still browsing | Manual support review, replacement/credit |
| CUST00038 | High-Value Unhappy | Zero returns, ticket present | Check ticket sentiment before acting |
| CUST00041 | Discount-Sensitive | Churning despite discounts | Test higher-value offer once, then suppress |
| CUST00043 | Discount-Sensitive | Good recency, "low" priority | No discount; loyalty enrolment |
| CUST00016 | Dormant | Zero spend, high priority | Check full history; first-purchase incentive if zero-order |
| CUST00018 | Dormant | Minimal web activity | Low-cost email only, 14-day window |
| CUST00035 | Dormant | 6 sessions, moderate spend | Treat as At-Risk; 10% win-back offer |
