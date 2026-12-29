# Shipment Risk Tracker

A personal project that flags shipments as On Track, At Risk or Late. All data is randomly generated.

## Run it
`python risk_tracker.py` creates `shipment_log.csv`, sorted with the most urgent shipments first.

## Rules (checked in this order)
1. Due time has passed: Late
2. No driver assigned: At Risk
3. Drive time left exceeds time until due: At Risk
4. Less than 2 spare hours: At Risk
5. Otherwise: On Track

## Limitations
Uses a fixed current time and ignores traffic, driver hour limits and appointment windows.
