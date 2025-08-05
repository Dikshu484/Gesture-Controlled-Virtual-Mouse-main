import datetime
import math

# Sample fraud reports
fraud_reports = [
    {"title": "New Amazon Phishing Campaign", "votes": 95, "comments": 20, "posted_time": datetime.datetime.now() - datetime.timedelta(hours=2)},
    {"title": "Fake Banking SMS Messages", "votes": 98, "comments": 15, "posted_time": datetime.datetime.now() - datetime.timedelta(hours=5)},
    {"title": "Suspicious PayPal Login Page", "votes": 92, "comments": 12, "posted_time": datetime.datetime.now() - datetime.timedelta(hours=12)},
    {"title": "Instagram Scam Alert", "votes": 90, "comments": 10, "posted_time": datetime.datetime.now() - datetime.timedelta(hours=1)},
]

# Hotness Algorithm to calculate score
def calculate_hotness(report, gravity=1.8):
    C = report["comments"]
    V = report["votes"]
    T = (datetime.datetime.now() - report["posted_time"]).seconds / 3600  # Time in hours
    # Apply hotness formula
    score = (C * V) / (math.pow((T + 2), gravity))
    return score

# Rank fraud reports based on hotness score
trending_fraud_reports = sorted(fraud_reports, key=calculate_hotness, reverse=True)

# Display trending reports
print("🔥 Trending Fraud Alerts:")
for report in trending_fraud_reports[:3]:
    print(f"{report['title']} | Hotness Score: {calculate_hotness(report):.2f}")
