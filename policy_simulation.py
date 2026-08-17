# ============================================================
# Concordia Policy Agent Simulation
# Version 2 - Rule-Based Economic Agents
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt


# ------------------------------------------------------------
# 1. Define our simulated agents
# ------------------------------------------------------------

agents = [
    {
        "name": "Unemployed Person",
        "role": "Unemployed worker",
        "employment_priority": 5,
        "tax_priority": 1,
        "debt_priority": 1,
        "business_priority": 1,
    },
    {
        "name": "Small Business Owner",
        "role": "Small business owner",
        "employment_priority": 2,
        "tax_priority": 5,
        "debt_priority": 3,
        "business_priority": 5,
    },
    {
        "name": "Government Employee",
        "role": "Public sector employee",
        "employment_priority": 5,
        "tax_priority": 2,
        "debt_priority": 2,
        "business_priority": 1,
    },
    {
        "name": "Economist",
        "role": "Economic analyst",
        "employment_priority": 4,
        "tax_priority": 3,
        "debt_priority": 5,
        "business_priority": 3,
    },
    {
        "name": "Taxpayer",
        "role": "Ordinary taxpayer",
        "employment_priority": 2,
        "tax_priority": 5,
        "debt_priority": 5,
        "business_priority": 2,
    },
]


# ------------------------------------------------------------
# 2. Define economic policy scenarios
# ------------------------------------------------------------

policies = [
    {
        "name": "Increase Government Spending",
        "description": "Increase public spending to reduce unemployment.",
        "employment_effect": 5,
        "tax_effect": -2,
        "debt_effect": -4,
        "business_effect": 1,
    },
    {
        "name": "Reduce Government Spending",
        "description": "Reduce public spending to control government debt.",
        "employment_effect": -3,
        "tax_effect": 3,
        "debt_effect": 5,
        "business_effect": 2,
    },
]


# ------------------------------------------------------------
# 3. Calculate each agent's policy preference
# ------------------------------------------------------------

def calculate_score(agent, policy):

    score = (
        agent["employment_priority"] * policy["employment_effect"]
        + agent["tax_priority"] * policy["tax_effect"]
        + agent["debt_priority"] * policy["debt_effect"]
        + agent["business_priority"] * policy["business_effect"]
    )

    return score


# ------------------------------------------------------------
# 4. Run the simulation
# ------------------------------------------------------------

results = []

print("=" * 70)
print("CONCORDIA-INSPIRED ECONOMIC POLICY AGENT SIMULATION")
print("=" * 70)


for policy in policies:

    print("\n")
    print("=" * 70)
    print(f"POLICY: {policy['name']}")
    print("=" * 70)

    print(policy["description"])

    support_count = 0
    oppose_count = 0

    for agent in agents:

        score = calculate_score(agent, policy)

        if score >= 0:
            decision = "SUPPORT"
            support_count += 1
        else:
            decision = "OPPOSE"
            oppose_count += 1

        print("\nAgent:", agent["name"])
        print("Role:", agent["role"])
        print("Policy score:", score)
        print("Decision:", decision)

        results.append(
            {
                "Policy": policy["name"],
                "Agent": agent["name"],
                "Role": agent["role"],
                "Score": score,
                "Decision": decision,
            }
        )

    print("\n--- POLICY RESULT ---")
    print("Support:", support_count)
    print("Oppose:", oppose_count)

    if support_count > oppose_count:
        print("Overall result: POLICY SUPPORTED")
    elif oppose_count > support_count:
        print("Overall result: POLICY REJECTED")
    else:
        print("Overall result: TIE")


# ------------------------------------------------------------
# 5. Save detailed results to CSV
# ------------------------------------------------------------

results_df = pd.DataFrame(results)

results_df.to_csv(
    "policy_results.csv",
    index=False
)

print("\n")
print("=" * 70)
print("RESULTS SAVED")
print("=" * 70)

print("Created file: policy_results.csv")


# ------------------------------------------------------------
# 6. Create summary for the chart
# ------------------------------------------------------------

summary = (
    results_df
    .groupby(["Policy", "Decision"])
    .size()
    .unstack(fill_value=0)
)

print("\nPolicy voting summary:")
print(summary)


# ------------------------------------------------------------
# 7. Create a comparison chart
# ------------------------------------------------------------

summary.plot(
    kind="bar",
    figsize=(9, 6)
)

plt.title("Simulated Agent Preferences for Economic Policies")
plt.xlabel("Policy")
plt.ylabel("Number of Agents")
plt.xticks(rotation=20)
plt.tight_layout()

plt.savefig("policy_comparison.png")

print("\nCreated file: policy_comparison.png")

print("\nSimulation completed successfully!")