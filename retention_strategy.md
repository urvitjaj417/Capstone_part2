# Retention Strategy — RFM Segmentation

**Snapshot Date:** 2025-09-30  
**Segments:** 8  
**Total Customers:** 2,400  

---

## Segmentation Logic

RFM scores are calculated using quintile ranking on pre-snapshot orders (180-day window). Each customer receives R, F, M scores from 1–5. Two additional non-RFM signals are integrated:
- **Support signal:** `ticket_count_90d`, `negative_ticket_rate_90d` (from support_tickets.csv)
- **Web activity signal:** `sessions_30d`, `abandoned_carts_30d` (from web_events_snapshot.csv)
- **Discount signal:** `avg_discount_pct_180d`
- **Return signal:** `return_rate_180d`

---

## Segment Profiles & Retention Actions

### 1. Champions (n=401, churn=10.2%)
**Profile:** Recently active (avg 21 days ago), high frequency (3.1 orders/180d), high spend (₹2,426 avg), no returns, loyalty-enrolled.  
**Behaviour:** Best customers. Transact regularly with minimal support friction.  
**Action:** Do not discount — reward with early access to new launches, exclusive loyalty tier upgrades, or referral incentives. Focus on deepening relationship, not discounting.  
**Budget Priority:** Low spend per customer; ROI from referrals.

### 2. Loyal Customers (n=254, churn=26.0%)
**Profile:** Recent (47d avg), moderate frequency (1.9 orders), good spend (₹1,357), loyalty enrolled, low return rate.  
**Behaviour:** Consistent but not yet at Champion frequency. Loyalty membership keeps them anchored.  
**Action:** Loyalty tier upgrade nudge (Silver→Gold). Send category-matched new product recommendations. Personalised "you might also like" campaigns based on preferred_category.  
**Budget Priority:** Medium — retention spend justified by LTV.

### 3. At-Risk (n=285, churn=67.4%)
**Profile:** Long recency (121d avg), used to buy frequently (2.1 orders), high spend (₹1,651), but have gone quiet.  
**Behaviour:** Were once valuable; recency suggests disengagement. High stakes — if these customers leave, revenue impact is significant.  
**Action:** Win-back email with a personalised "We miss you" offer — 15% discount on their favourite category. If no response in 14 days, escalate to free shipping + bundle offer. Flag for manual review if ticket history shows complaints.  
**Budget Priority:** HIGH — these are your highest-value recoverable customers.

### 4. Discount-Sensitive (n=177, churn=50.8%)
**Profile:** Medium recency (57d), low frequency (1.2 orders), low spend (₹639), but consistently buy when discounts are ≥40%.  
**Behaviour:** Price-driven. They will buy when there's a deal but don't form habitual purchasing behaviour.  
**Action:** Do NOT give flat discounts — this reinforces price-only purchasing and kills margins. Instead, offer bundle deals that increase basket size, or a time-limited "free gift with purchase" to build product habit. Test removing discounts for 60 days and measuring drop-off.  
**Budget Priority:** Low — margin risk if discounted; explore bundle approach first.

### 5. Dormant (n=357, churn=89.9%)
**Profile:** Very long recency (232d avg), near-zero frequency (0.2 orders), near-zero spend (₹119). Almost all are churned.  
**Behaviour:** Largely disengaged. Minimal web activity (3 sessions/month).  
**Action:** Low-cost win-back campaign (email only, no discount budget): "Here's what's new" with product category refresh. If no engagement in 30 days, move to suppression list. Do NOT send repeated discounts — cost exceeds expected recovery.  
**Budget Priority:** Very low. Allocate minimal budget; focus on identifying the ~10% who might still respond.

### 6. New Customers (n=120, churn=19.2%)
**Profile:** Signed up in last 60 days, very recent (19d avg), 1 order so far, ₹798 spend.  
**Behaviour:** Just onboarded. Low churn rate because they haven't had time to disengage. Critical to establish a second-purchase habit.  
**Action:** Second-purchase incentive within 21 days (e.g., "10% off your next order" triggered 10 days after first delivery). Onboarding email sequence introducing loyalty programme and skin-type personalisation.  
**Budget Priority:** Medium — small group but high lifetime value potential if retained.

### 7. High-Value Unhappy (n=76, churn=28.9%)
**Profile:** Recent (58d avg), medium frequency (2.0 orders), very high spend (₹2,008), but have raised tickets or returned items.  
**Behaviour:** Valuable customers experiencing friction. Despite issues, their churn rate is relatively low — suggesting they still want to buy but have unresolved problems.  
**Action:** Personal outreach from customer success team (not automated). Proactive resolution of most recent support ticket. Offer a service recovery credit (₹200–500 store credit, not a discount) as goodwill. Do NOT send standard promotional emails while their issue is open.  
**Budget Priority:** HIGH — high LTV, recoverable with service intervention.

### 8. Potential Loyalists (n=730, churn=51.0%)
**Profile:** Moderate recency (76d), low frequency (1.3 orders), medium spend (₹876). Neither clearly retained nor clearly at risk.  
**Behaviour:** The largest segment. Mixed signals — some will convert to Loyal Customers, others will drift to Dormant.  
**Action:** Loyalty enrolment push ("Join Silver tier for free") combined with a second-purchase nudge. Segment further by acquisition channel — Referral/Organic customers in this group are more likely to respond to loyalty nudges.  
**Budget Priority:** Medium — large group, moderate conversion rate expected.

---

## Campaign Budget Prioritisation

**Assumption:** Limited budget of ₹500,000 INR for the retention campaign cycle.

| Priority | Segment | Recommended Action | Est. Cost/Customer | Budget |
|---|---|---|---|---|
| 1 | At-Risk (n=285) | Win-back email + 15% off | ₹350 | ₹99,750 |
| 2 | High-Value Unhappy (n=76) | Personal outreach + ₹300 store credit | ₹500 | ₹38,000 |
| 3 | Potential Loyalists — Organic/Referral only (~240) | Loyalty enrolment offer | ₹150 | ₹36,000 |
| 4 | New Customers (n=120) | Second-purchase email sequence | ₹100 | ₹12,000 |
| 5 | Loyal Customers (n=254) | Tier upgrade nudge | ₹80 | ₹20,320 |
| — | Champions | No spend (reward only) | ₹0 | ₹0 |
| — | Dormant | Low-cost email only | ₹20 | ₹7,140 |
| — | Discount-Sensitive | Bundle offer test (50 customers) | ₹200 | ₹10,000 |
| **Total** | | | | **₹223,210** |

Remaining ₹276,790 should be held for A/B testing and second-wave campaigns based on response data from the first wave.

**Do not deploy full budget in one wave.** Run At-Risk and High-Value Unhappy first (highest ROI), measure 14-day purchase response, then release the next wave.
