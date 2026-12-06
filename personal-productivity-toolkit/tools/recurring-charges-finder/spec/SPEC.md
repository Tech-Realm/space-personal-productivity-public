# Find subscriptions and other recurring charges in a bank CSV, with price changes and yearly cost

## Goal

A list of merchants charged on a regular cadence (monthly/weekly/yearly), their usual amount, yearly cost, and any price increase, so unused subscriptions can be cancelled.

Verified by: Synthetic export: NETFLIX (price rise 15.49 -> 17.99), GYM CLUB and GROCER MART detected as monthly; CITY POWER (only 2 charges) and cafe charges are not.

## Steps

1. Export 3-12 months of transactions.
2. Run `python3 code/recurring.py tx.csv`.
3. Cancel or downgrade what you do not use; note price rises.

## Edge cases

- Merchant names with changing reference numbers are normalised by dropping digits.
- Variable bills (power) show min-max range.

## Don'ts

- Don't share bank exports; this runs locally.
