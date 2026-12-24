# Quick-Commerce Profitability Analysis

**Why are some quick-commerce orders losing money, even when customers are placing orders?**

I analysed 947,752 order records to understand how basket value, delivery distance and discounts relate to order-level profitability. I used Python and SQL for the analysis and Power BI to present the findings.

The goal was to identify where losses are concentrated and explore whether changes to minimum basket values or delivery fees could improve contribution.

---

## Project at a glance

| Metric | Result |
|---|---:|
| Orders analysed | 947,752 |
| Orders flagged as loss-making | 92,592 |
| Loss-making order rate | 9.77% |
| Total negative contribution | ₹42.23 crore |
| Baseline total contribution | ₹45.21 crore |
| Median break-even order value | ₹93.80 |

The ₹42.23 lakh in negative contribution is approximately **0.93% of the ₹45.21 crore baseline contribution**. So the issue is not that the entire business is unprofitable. The concern is that nearly one in ten orders is loss-making, which creates an opportunity to improve order-level economics.

*Note: Contribution here is a simplified measure calculated from the available fields. It is not company net profit.*

## 1. Business problem

Quick-commerce businesses need to balance order value, delivery distance and discounts.

A small basket may not generate enough value to cover delivery and discount costs. Longer delivery distances can increase delivery costs, while discounts reduce the amount retained from an order.

The business questions I explored were:

- How many orders have negative contribution?
- How does the loss rate vary across basket values and delivery distances?
- Do loss rates differ across cities and platforms?
- What happens to simulated contribution under alternative fee policies?

## 2. Dataset and calculation

The analysis uses 947,752 order records with 20 columns, including order value, distance, delivery cost, discount amount, company, city and the supplied loss indicators.

The dataset already contains `In_Loss` and `Loss_Driver`. I used these as existing fields for segmentation and validation rather than presenting them as variables independently discovered by the analysis.

### Contribution calculation

For this project, I used:

`Profit = Order_Value - Delivery_Cost - Discount_Amt`

The break-even calculation is:

`Break-Even Order Value = Delivery_Cost + Discount_Amt`

This assumes `Order_Value` is the amount before subtracting `Discount_Amt`. The calculation should be interpreted as a simplified contribution proxy because the dataset does not provide product cost, commissions, packaging or overhead expenses.

## 3. Key findings

### A. Low basket values are a major area to investigate

Orders below ₹150 account for 135,571 records.

- 92,591 of these orders are flagged as loss-making.
- That is approximately **68.3% of orders below ₹150**.
- One additional loss-flagged order is at ₹150 or above.

This is more useful than saying that almost all losses occur below ₹150. It tells us that a substantial share of low-value orders is flagged as loss-making, while also showing that a low basket value alone does not explain every order.

There are nine records where the `In_Loss` flag does not match whether calculated `Profit` is negative. These records need validation before treating the flag as a final financial measure.

### B. Delivery distance is associated with higher delivery cost

| Distance | Orders | Loss rate | Median delivery cost |
|---|---:|---:|---:|
| 0–2 km | 101,649 | 0.00% | ₹39.40 |
| 2–5 km | 196,098 | 7.67% | ₹57.80 |
| 5–8 km | 196,175 | 10.50% | ₹81.80 |
| 8+ km | 453,830 | 12.55% | ₹121.00 |

The loss rate increases across the distance bands in this dataset. The 8+ km group also has the highest median delivery cost.

One data-quality point matters here: the Spearman correlation between distance and delivery cost is 1.00. This perfect relationship suggests delivery cost may be generated from a fixed distance-based formula in the dataset. I would treat this as a property of the dataset, not evidence that real-world delivery costs always behave this way.

### C. Differences across cities

| City | Loss rate |
|---|---:|
| Haridwar | 18.07% |
| Jaipur | 16.54% |
| Amritsar | 9.73% |
| Pune | 9.73% |
| Kolkata | 9.71% |
| Hyderabad | 9.65% |
| Chennai | 9.56% |
| Bengaluru* | 8.68% |
| Mumbai | 8.19% |
| Delhi | 7.69% |
| Noida | 4.93% |
| Gurgaon | 4.76% |

Haridwar and Jaipur have noticeably higher loss rates than the other cities. This makes them useful starting points for a deeper investigation.

However, city-level differences alone do not tell us why the losses occur. Basket value, distance mix and other operating factors would need to be compared before recommending a city-specific policy.

*The source data spells Bengaluru as “Bengluru”; the name is normalised here for readability.*

### D. Differences across platforms

| Platform | Loss rate |
|---|---:|
| Jio Mart | 10.81% |
| Dunzo | 9.93% |
| Flipkart Minutes | 9.91% |
| Amazon Now | 9.74% |
| Big Basket | 9.61% |
| Zepto | 9.57% |
| Blinkit | 9.39% |
| Swiggy Instamart | 9.21% |

Jio Mart has the highest loss rate at 10.81%, while Swiggy Instamart has the lowest at 9.21%.

The gap is relatively small. I would not treat it as proof that one platform operates better than another. Differences in order mix, city coverage and distance could contribute to the result.

## 4. Break-even analysis and pricing scenarios

I calculated the break-even order value using delivery cost and discount amount. The median break-even value across all orders is ₹93.80.

I then compared three simulated pricing scenarios.

| Scenario | Simulated contribution | Improvement over baseline |
|---|---:|---:|
| Current policy | ₹45.21 crore | — |
| Low Value Fee | ₹45.71 crore | ₹49.21 lakh (+1.09%) |
| Distance Based Fee | ₹46.19 crore | ₹98.02 lakh (+2.17%) |

The distance-based scenario produces the largest simulated uplift. But this result needs to be interpreted carefully.

The simulated gains are larger than the ₹42.23 lakh of negative contribution in the baseline. That means the uplift cannot be described simply as losses avoided. Additional fee revenue is likely a major part of the result.

The scenario comparison also needs documented fee levels and rules before it can support a real pricing recommendation.

### What the simulation does not include

The current comparison does not establish how customers would respond to the fees. It does not account for customers reducing order frequency, abandoning orders or changing basket sizes.

For that reason, the results are **zero-elasticity scenario estimates**, not a forecast of actual business performance.

A proper sensitivity analysis needs the exact fee rules and a defined order-drop assumption. I have not treated an unsupported order-drop threshold as a measured result.

## 5. Business recommendations

Based on the analysis, I would investigate three areas:

1. **Test a minimum basket or small-order fee.** Orders below ₹150 represent 14.3% of the dataset, and 68.3% of those orders are flagged as loss-making. A controlled test could measure whether a minimum basket or fee improves contribution without causing too many customers to leave.

2. **Review long-distance orders.** The 8+ km segment has a 12.55% loss rate and a median delivery cost of ₹121. A distance-based fee is worth testing, but the fee should be evaluated against customer response and order retention.

3. **Investigate city-level differences.** Haridwar and Jaipur have higher loss rates than the other cities. I would compare their basket values, delivery distances and discount patterns before proposing local pricing changes.

These are testable recommendations, not claims that a particular policy has already been proven to work.

## 6. Tools and approach

| Area | Tools / methods |
|---|---|
| Data analysis | Python, Pandas, NumPy |
| Querying | SQL, PostgreSQL |
| Visualisation | Power BI |
| Data preparation | Cleaning, validation, feature calculations |
| Analysis | Grouped comparisons, break-even analysis, descriptive statistics |
| Business evaluation | Pricing scenario comparison |

### Analysis workflow

1. Loaded and inspected the order-level dataset.
2. Checked missing values, duplicate order IDs and column consistency.
3. Reviewed the supplied loss indicators against the calculated contribution.
4. Analysed order value, delivery distance, delivery cost and discount patterns.
5. Compared loss rates across cities and platforms.
6. Calculated break-even order values.
7. Compared the supplied pricing scenarios.
8. Built Power BI views to communicate the results.

## 7. Statistical and machine learning considerations

I considered statistical testing as part of the analysis, but a large sample size alone does not make a result useful.

For example, comparing order value between loss-making and profitable groups is not an independent explanation of profitability because order value is already part of the loss calculation. I therefore would not use that comparison as evidence of a separate business driver.

The dataset also contains a pre-existing loss label. A classification model using variables that directly determine that label risks learning the calculation rather than predicting future losses.

For that reason, I have kept the Logistic Regression work out of the main business conclusions. A stronger future model would predict an outcome that is not directly calculated from the same input fields, using information genuinely available before the outcome occurs.

## 8. Data limitations

- The dataset does not contain a date field, so this project does not analyse trends over time.
- Customer sessions, carts and abandoned orders are not available.
- Customer response to fees and changes in order volume are not measured.
- Product cost, commission and overhead data are not available.
- The perfect distance-to-delivery-cost relationship suggests the cost data may be formula-driven or modelled.
- Nine records have a mismatch between the supplied loss flag and calculated negative contribution.
- The exact source URL and whether the dataset is synthetic or real-world should be verified and documented alongside the dataset.

These limitations matter because the findings describe the supplied data. They should not automatically be generalised to every quick-commerce business.

## 9. Dashboard

The Power BI dashboard is designed to help a reviewer move from the overall profitability picture to the segments that need attention.

**Dashboard screenshots**
<img width="1327" height="742" alt="Screenshot 2026-12-24 134944" src="https://github.com/user-attachments/assets/6b7f22e8-8665-4ad9-b63a-933767463332" />

| Finding                                                               | Business implication                                                                       |
| --------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| Orders below ₹150 generate approximately ₹20 average loss per order.  | Evaluate minimum basket-value thresholds to improve profitability.                         |
| Deliveries above 8 km incur approximately ₹121 average delivery cost. | Introduce distance-based delivery fees to control delivery costs.                          |
| Profit contribution varies across platforms.                          | Compare platform-wise loss rates and average profit to identify underperforming platforms. |


**"Why are all loss-making orders classified as Low Value Order, while Long Distance and Discounted show zero?"**
"During my loss-driver analysis, I found that all recorded loss-making orders were assigned to the Low Value Order category. Rather than assuming that distance and discounts had no impact, I identified a need to validate the dataset's loss-driver classification logic and independently investigate the relationship between basket value, delivery cost, discounts, and profitability.

Add the exported dashboard images to the repository's `screenshots` folder:

- Executive overview
- Profitability by distance and order value
- City and platform comparison
- Pricing scenario comparison

## 10. Repository contents

The repository should contain the analysis notebooks, SQL queries, pricing scenario output and Power BI dashboard files used to reproduce the work.

The exact filenames and execution steps should match the files committed to this repository. The dataset source and any usage restrictions should also be documented before sharing the raw data.

## Conclusion

This project helped me look beyond total revenue and examine what happens at the individual order level.
The main finding is that low-value orders and longer delivery distances deserve closer attention, but the pricing simulation is not enough to prove that introducing a fee will improve real-world profitability.

My next step would be to document the exact pricing rules, test customer-response assumptions and validate the recommendations through an A/B test.

**Built as an end-to-end data analytics portfolio project using Python, SQL and Power BI.**

---
<p align="center"><i>If you found this project useful, please give it a ⭐</i></p>
