import time
import random

# Sample fraud reports
fraud_reports = [
    {
        "id": 1,
        "title": "New Amazon Phishing Campaign",
        "votes_count": 0,
        "fraud_votes": 0,
        "comments_count": 0,
        "poll_responses": 0,
        "posted_time": time.time(),
    },
    {
        "id": 2,
        "title": "Fake Banking SMS Messages",
        "votes_count": 0,
        "fraud_votes": 0,
        "comments_count": 0,
        "poll_responses": 0,
        "posted_time": time.time(),
    },
    {
        "id": 3,
        "title": "Suspicious PayPal Login Page",
        "votes_count": 0,
        "fraud_votes": 0,
        "comments_count": 0,
        "poll_responses": 0,
        "posted_time": time.time(),
    }
]
# Simulate user behavior
def simulate_user_activity(report):
    # Simulate votes (90% fraud votes, 10% not fraud)
    votes_to_add = random.randint(10, 50)
    report["votes_count"] += votes_to_add
    fraud_votes = int(votes_to_add * 0.9)  # 90% fraud
    report["fraud_votes"] += fraud_votes

    # Simulate comments and poll responses
    report["comments_count"] += random.randint(5, 20)
    report["poll_responses"] += random.randint(10, 40)
# Hotness calculation function
def calculate_hotness(report):
    C = report["comments_count"]  # Number of comments
    V = (report["fraud_votes"] / report["votes_count"]) * 100 if report["votes_count"] > 0 else 0
    P = report["poll_responses"]  # Poll responses
    T = (time.time() - report["posted_time"]) / 3600  # Time in hours
    G = 1.8  # Gravity or decay factor

    # Hotness score formula
    score = (C * V * P) / ((T + 2) ** G) if V > 0 else 0
    return score
# Simulate and rank fraud reports
def run_simulation(iterations=10):
    for i in range(iterations):
        print(f"Iteration {i + 1}: Simulating user activity...")
        for report in fraud_reports:
            simulate_user_activity(report)
        
        # Calculate hotness and sort by score
        for report in fraud_reports:
            report["hotness_score"] = calculate_hotness(report)

        # Sort by highest hotness score
        sorted_reports = sorted(fraud_reports, key=lambda x: x["hotness_score"], reverse=True)

        # Display the trending fraud reports
        print("\n🔥 Trending Fraud Alerts:")
        for report in sorted_reports[:3]:
            print(f"{report['title']} - Hotness Score: {report['hotness_score']:.2f}")
        
        time.sleep(2)  # Pause for 2 seconds between iterations

# Run the simulation
run_simulation(5)
