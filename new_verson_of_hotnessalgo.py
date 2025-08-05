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

# Simulate random user behavior
def simulate_user_activity(report):
    votes_to_add = random.randint(10, 50)
    report["votes_count"] += votes_to_add
    fraud_votes = int(votes_to_add * 0.9)
    report["fraud_votes"] += fraud_votes
    report["comments_count"] += random.randint(5, 20)
    report["poll_responses"] += random.randint(10, 40)

# Manual user interaction
def manual_user_interaction():
    print("\nAvailable Reports:")
    for report in fraud_reports:
        print(f"{report['id']}. {report['title']}")

    try:
        choice = int(input("Select a report by ID to interact with: "))
        report = next((r for r in fraud_reports if r["id"] == choice), None)

        if not report:
            print("❌ Invalid report ID.")
            return

        vote_type = input("Did you vote 'fraud'? (y/n): ").strip().lower()
        report["votes_count"] += 1
        if vote_type == 'y':
            report["fraud_votes"] += 1

        comments = int(input("How many comments do you want to add? "))
        report["comments_count"] += comments

        poll = int(input("How many poll responses to add? "))
        report["poll_responses"] += poll

        print("✅ Interaction recorded.")

    except ValueError:
        print("⚠️ Invalid input. Please use numbers where expected.")

# Add a new fraud report
def add_new_report():
    title = input("Enter the fraud report title: ")
    new_report = {
        "id": len(fraud_reports) + 1,
        "title": title,
        "votes_count": 0,
        "fraud_votes": 0,
        "comments_count": 0,
        "poll_responses": 0,
        "posted_time": time.time(),
    }
    fraud_reports.append(new_report)
    print(f"✅ Report added: {title}")

# Calculate hotness score
def calculate_hotness(report):
    C = report["comments_count"]
    V = (report["fraud_votes"] / report["votes_count"]) * 100 if report["votes_count"] > 0 else 0
    P = report["poll_responses"]
    T = (time.time() - report["posted_time"]) / 3600  # Time in hours
    G = 1.8  # Gravity or decay factor
    score = (C * V * P) / ((T + 2) ** G) if V > 0 else 0
    return score

# Main simulation loop
def run_simulation(iterations=5):
    for i in range(iterations):
        print(f"\n🌀 Iteration {i + 1} Options:")
        print("1. ➕ Add a new report")
        print("2. 🗳️ Manually interact with a report")
        print("3. 🤖 Simulate random activity")

        choice = input("Choose an action (1/2/3): ").strip()

        if choice == "1":
            add_new_report()
        elif choice == "2":
            manual_user_interaction()
        else:
            for report in fraud_reports:
                simulate_user_activity(report)

        # Calculate and sort by hotness
        for report in fraud_reports:
            report["hotness_score"] = calculate_hotness(report)

        sorted_reports = sorted(fraud_reports, key=lambda x: x["hotness_score"], reverse=True)

        # Show top trending reports
        print("\n🔥 Trending Fraud Alerts:")
        for report in sorted_reports[:3]:
            print(f"{report['title']} - Hotness Score: {report['hotness_score']:.2f}")

        time.sleep(2)

# Run the simulation
run_simulation()
