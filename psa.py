import pandas as pd
import matplotlib.pyplot as plt

# File path
excel_file = r"C:\Users\ARNOLD\secondyr_BSCS\PSA\underemployment_data.xlsx"

try:
    df = pd.read_excel(excel_file)
    print("✅ Excel file loaded successfully.")
except Exception as e:
    print("⚠️ Could not read Excel file. Using placeholder sample data.")
    # Sample fallback data
    df = pd.DataFrame({
        "Category": ["Agriculture", "Industry", "Services"],
        "Underemployed (%)": [30, 25, 45],
        "Unemployed (%)": [15, 20, 65]
    })

# === Setup color palette ===
purple = "#9b59b6"
pink = "#ff69b4"
yellow = "#f1c40f"
colors = [purple, pink, yellow]

# === Create Composite Figure ===
plt.style.use("default")
fig, axs = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Philippine Labor Market Comprehensive Analysis", fontsize=18, color=purple, fontweight='bold')

# === (1) Trend Chart Example (Placeholder) ===
years = [2019, 2020, 2021, 2022, 2023]
unemployment_rate = [5.1, 10.2, 8.9, 5.5, 4.7]
underemployment_rate = [13.0, 16.0, 14.7, 13.9, 11.7]

axs[0, 0].plot(years, unemployment_rate, marker='o', color=pink, linewidth=3, label="Unemployment Rate")
axs[0, 0].plot(years, underemployment_rate, marker='o', color=purple, linewidth=3, label="Underemployment Rate")
axs[0, 0].set_title("Labor Market Trends (2019–2023)", fontsize=13, color=yellow)
axs[0, 0].set_xlabel("Year")
axs[0, 0].set_ylabel("Percentage (%)")
axs[0, 0].grid(True, linestyle="--", alpha=0.5)
axs[0, 0].legend()

# === (2) Demographic Bar Chart Example ===
age_groups = ["15–24", "25–34", "35–44", "45–54", "55+"]
male_unemployed = [22, 30, 25, 15, 8]
female_unemployed = [20, 27, 23, 18, 12]

bar_width = 0.35
x = range(len(age_groups))
axs[0, 1].bar(x, male_unemployed, width=bar_width, color=purple, label="Male")
axs[0, 1].bar([p + bar_width for p in x], female_unemployed, width=bar_width, color=pink, label="Female")
axs[0, 1].set_xticks([p + bar_width / 2 for p in x])
axs[0, 1].set_xticklabels(age_groups)
axs[0, 1].set_title("Unemployment by Age Group and Sex", fontsize=13, color=yellow)
axs[0, 1].legend()

# === (3) Sector Pie Chart ===
sector_labels = ["Agriculture", "Industry", "Services"]
sector_values = [30, 25, 45]
axs[1, 0].pie(sector_values, labels=sector_labels, autopct="%1.1f%%", colors=colors,
              startangle=90, textprops={"color": "black"})
axs[1, 0].set_title("Underemployed by Sector", fontsize=13, color=yellow)

# === (4) Hours Worked Pie Chart ===
hours_labels = ["<20 hrs", "20–39 hrs", "40+ hrs"]
hours_values = [15, 40, 45]
axs[1, 1].pie(hours_values, labels=hours_labels, autopct="%1.1f%%",
              colors=[pink, yellow, purple], startangle=90, textprops={"color": "black"})
axs[1, 1].set_title("Underemployed by Hours Worked", fontsize=13, color=yellow)

# === Final Layout and Save ===
plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.savefig("ph_labor_market_comprehensive_analysis.png", dpi=300)
plt.show()

print("✅ Composite analysis saved as 'ph_labor_market_comprehensive_analysis.png'")
