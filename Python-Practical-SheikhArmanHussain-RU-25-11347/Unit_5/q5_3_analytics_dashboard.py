import matplotlib.pyplot as plt
import numpy as np
import os

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
revenue = [120, 135, 150, 145, 160, 175, 180, 170, 190, 210, 225, 240]
expenses = [80, 85, 95, 90, 100, 105, 110, 108, 115, 125, 130, 140]
profit = [r - e for r, e in zip(revenue, expenses)]
ad_spend = [15, 18, 22, 20, 25, 28, 30, 26, 32, 35, 38, 42]

categories = ["Electronics", "Clothing", "Home", "Books", "Sports"]
cat_sales = [450, 320, 280, 190, 240]

np.random.seed(42)
order_values = np.random.normal(loc=1500, scale=400, size=200)

fig, axes = plt.subplots(2, 2, figsize=(12, 8))
fig.suptitle("Executive Business Analytics Dashboard (2026)", fontsize=16, fontweight="bold")

axes[0, 0].plot(months, revenue, marker="o", label="Revenue", color="tab:blue")
axes[0, 0].plot(months, expenses, marker="s", label="Expenses", color="tab:red")
axes[0, 0].set_title("Monthly Revenue vs. Expenses")
axes[0, 0].set_ylabel("Amount (in thousands)")
axes[0, 0].legend()
axes[0, 0].grid(True, linestyle="--", alpha=0.5)

axes[0, 1].scatter(ad_spend, profit, color="tab:green", s=60, alpha=0.8, label="Monthly Data")
axes[0, 1].set_title("Ad Spend vs. Profit")
axes[0, 1].set_xlabel("Ad Spend (in thousands)")
axes[0, 1].set_ylabel("Profit (in thousands)")
axes[0, 1].legend()
axes[0, 1].grid(True, linestyle="--", alpha=0.5)

axes[1, 0].bar(categories, cat_sales, color=["#4c72b0", "#55a868", "#c44e52", "#8172b2", "#ccb974"])
axes[1, 0].set_title("Category-Wise Sales")
axes[1, 0].set_ylabel("Sales (in thousands)")
axes[1, 0].grid(axis="y", linestyle="--", alpha=0.5)

axes[1, 1].hist(order_values, bins=15, color="tab:purple", edgecolor="black", alpha=0.75)
axes[1, 1].set_title("Order Value Distribution")
axes[1, 1].set_xlabel("Order Value (Rs.)")
axes[1, 1].set_ylabel("Frequency")
axes[1, 1].grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout(rect=[0, 0, 1, 0.95])
save_path = os.path.join(os.path.dirname(__file__), "dashboard.png")
plt.savefig(save_path, dpi=300)
print(f"Dashboard saved to {save_path}")
