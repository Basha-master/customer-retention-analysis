# Online Retail Customer Retention Analysis

![Dashboard](dashboard.png)

**Question:** Which customers are worth keeping, and who is slipping away?

**Data:** Online Retail II, UCI Machine Learning Repository (CC BY 4.0), Dec 2009 – Dec 2011.

**Tools:** Python (pandas, Matplotlib), Power BI

## Findings
- £19.1M product revenue after cleaning, 85.5% from the UK.
- 30.9% of identified customers (Champions) bring 77% of their revenue.
- About 21% of new customers buy again the next month.
- November is the peak month in both 2010 and 2011.

## Recommendations
- Prioritize service for Champions.
- Test a win-back offer for At Risk customers, with a control group.
- Test a second-purchase offer within 30 days.

## Limitations
No cost data, partial cancellations are not netted off, and rows without a Customer ID are excluded from segmentation. The first cohort includes existing customers.

## Run
Download the dataset, then run step2.py to step5.py in order.
[Download the dataset](https://archive.ics.uci.edu/dataset/502/online+retail+ii)

Install: `pip install pandas openpyxl matplotlib`
