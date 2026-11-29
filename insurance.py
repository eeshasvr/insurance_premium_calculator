import matplotlib.pyplot as plt

# -------------------------------
# Function to calculate insurance
# -------------------------------
def calculate_premium(age, smoker, pre_existing, high_risk_job, alcohol):
    risk_score = 0

    # Age factor
    if age > 50:
        risk_score += 20
    elif age > 30:
        risk_score += 10

    # Other risk factors
    if smoker:
        risk_score += 20
    if pre_existing:
        risk_score += 25
    if high_risk_job:
        risk_score += 15
    if alcohol:
        risk_score += 10

    # Risk category
    if risk_score > 60:
        risk_category = "High"
    elif risk_score > 30:
        risk_category = "Medium"
    else:
        risk_category = "Low"

    # Premium calculation
    base_premium = 5000
    multiplier = 1 + (risk_score / 100)

    monthly_premium = base_premium * multiplier
    yearly_premium = monthly_premium * 12

    return {
        "risk_score": risk_score,
        "risk_category": risk_category,
        "base_premium": base_premium,
        "monthly_premium": round(monthly_premium, 2),
        "yearly_premium": round(yearly_premium, 2)
    }

# -------------------------------
# Graph function
# -------------------------------
def show_analysis(result, age, smoker, pre_existing, high_risk_job, alcohol):
    factors = ["Age", "Smoker", "Alcohol", "Pre-existing", "High Risk Job"]
    values = [
        20 if age > 50 else 10 if age > 30 else 0,
        20 if smoker else 0,
        10 if alcohol else 0,
        25 if pre_existing else 0,
        15 if high_risk_job else 0
    ]

    fig, axs = plt.subplots(1, 3, figsize=(15, 5))
    fig.suptitle("Insurance Premium - Statistical Analysis", fontsize=14, fontweight='bold')

    # Bar chart
    axs[0].bar(factors, values)
    axs[0].set_title("Risk Factor Contributions")
    axs[0].set_ylabel("Points")

    # Premium comparison
    labels = ["Base Premium", "Monthly Premium", "Yearly Premium"]
    amounts = [
        result["base_premium"],
        result["monthly_premium"],
        result["yearly_premium"]
    ]

    axs[1].bar(labels, amounts)
    axs[1].set_title("Premium Breakdown")

    # Pie chart for risk score
    remaining = 100 - result["risk_score"]
    axs[2].pie(
        [result["risk_score"], remaining],
        labels=["Risk Score", "Remaining"],
        autopct="%1.1f%%"
    )
    axs[2].set_title(f"Risk Score ({result['risk_category']})")

    plt.tight_layout()
    plt.show()

# -------------------------------
# Input helper
# -------------------------------
def get_yes_no(prompt):
    while True:
        choice = input(prompt + " (yes/no): ").strip().lower()
        if choice in ["yes", "y"]:
            return True
        elif choice in ["no", "n"]:
            return False
        else:
            print("Invalid input. Enter yes or no.")

# -------------------------------
# Main program
# -------------------------------
def main():
    print("===== Insurance Premium Calculator =====")

    try:
        age = int(input("Enter your age: "))
    except:
        print("Invalid age input!")
        return

    smoker = get_yes_no("Are you a smoker?")
    alcohol = get_yes_no("Do you consume alcohol?")
    pre_existing = get_yes_no("Do you have any pre-existing medical conditions?")
    high_risk_job = get_yes_no("Do you work in a high-risk job?")

    result = calculate_premium(age, smoker, pre_existing, high_risk_job, alcohol)

    print("\n===== RESULT =====")
    print(f"Risk Score      : {result['risk_score']}/100")
    print(f"Risk Category   : {result['risk_category']}")
    print(f"Base Premium    : ₹{result['base_premium']}")
    print(f"Monthly Premium : ₹{result['monthly_premium']}")
    print(f"Yearly Premium  : ₹{result['yearly_premium']}")

    # Risk message
    if result["risk_category"] == "High":
        print("⚠️ High Risk: Premium is expensive")
    elif result["risk_category"] == "Medium":
        print("⚠️ Medium Risk")
    else:
        print("✅ Low Risk")

    # Show graphs
    show_analysis(result, age, smoker, pre_existing, high_risk_job, alcohol)


# Run program
if __name__ == "__main__":
    main()
