"""Flags made-up shipments as On Track, At Risk or Late and saves a daily log."""
import csv, random
from datetime import datetime, timedelta

random.seed(7)
NOW = datetime(2026, 1, 5, 12, 0)   # fixed "current time" so results repeat
BUFFER_HOURS = 2                    # less spare time than this = At Risk

def make_shipments(count=200):
    rows = []
    for i in range(1, count + 1):
        due = NOW + timedelta(hours=random.uniform(-3, 24))
        drive = random.uniform(1, 14)
        rows.append({
            "shipment_id": f"SH{i:04d}",
            "market": random.choice(["North", "South", "East", "West"]),
            "due": due,
            "drive_hours_left": round(drive, 1),
            "driver_assigned": random.random() > 0.08,
        })
    return rows

def classify(s):
    spare = (s["due"] - NOW).total_seconds() / 3600 - s["drive_hours_left"]
    if s["due"] < NOW:
        return "Late", "Past due time", spare
    if not s["driver_assigned"]:
        return "At Risk", "No driver assigned", spare
    if spare < 0:
        return "At Risk", "Not enough drive time", spare
    if spare < BUFFER_HOURS:
        return "At Risk", "Tight delivery window", spare
    return "On Track", "", spare

rows = make_shipments()
for s in rows:
    s["status"], s["reason"], spare = classify(s)
    s["spare_hours"] = round(spare, 1)
    s["due"] = s["due"].strftime("%Y-%m-%d %H:%M")

rows.sort(key=lambda s: s["spare_hours"])   # most urgent first
with open("shipment_log.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys())
    w.writeheader()
    w.writerows(rows)

for status in ["Late", "At Risk", "On Track"]:
    print(f"{status}: {sum(s['status'] == status for s in rows)}")
