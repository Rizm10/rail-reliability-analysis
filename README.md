# Rail reliability: recurrence versus severity

Which issues repeatedly appeared on severely disrupted railway days in Great Britain in July–September 2026?

![Infographic showing severe disruption by month and issue mention](rail-reliability.png)

## Results

The Office of Rail and Road (ORR) reported **31 severely disrupted days** (a daily weighted cancellation rate of at least 5%), compared with 15 in the same quarter of 2025. The 31 days comprise 10 in July, 16 in August and 5 in September.

| Selected issue mention | Days |
| --- | ---: |
| Fixed infrastructure | 13 |
| Fire | 8 |
| Derailment | 2 |
| Other listed contributors | 8 |

The two derailment days also had the highest daily weighted cancellation rates in this table: 11.9% and 10.1%. Repeated causes and extreme events pose different questions for an operations team. Both frequency and severity deserve consideration, along with preventability, costs and passenger impacts.

## Data and method

Source: [ORR Passenger rail performance, July to September 2026](https://dataportal.orr.gov.uk/media/ndhfan3e/performance-stats-release-jul-sep-2026-27.pdf), published 10 December 2026, Table 3.1. The CSV is a manually transcribed extract of the dates, daily weighted cancellation percentages and selected textual mentions. The selected categories do not overlap in this quarter's table. “Other” means none of the three selected labels applied; the original source can name multiple contributors per day. The prior-year comparison is a separately published headline total, not a detailed prior-year extract.

## Reproduce

Use Python 3 (standard library only):

    python analyse.py

This validates the extract and reproduces the counts, month totals and highest observed rates. The published infographic was generated from those results.

## Limitations

- This is descriptive analysis of severely disrupted days, not all days or all delay events.
- Counts of mentions are not the proportion of cancellations caused by each issue. A date's cancellation rate is overall, not attributed to one contributor.
- Recommendations about investment would require additional delay-minute, preventability, cost and impact data. No causal or financial return estimate is made.

## Files

- `rail-disrupted-days.csv`: transcribed extract and coding
- `analyse.py`: reproducible summary and checks
- `rail-reliability.png`: public infographic
