# ============================================================
# IMPROVEMENT 2: Ten-year revenue data from the statistical
#                section (pages 171 and 173)
# ============================================================
# Add these cells after the category column cell.
#
# Two datasets:
#   A) Page 171 — Tax revenues by source (Property, Franchise,
#      Sales, Liquor, Highway, County Road/Bridge) for 2015–2024.
#      These are Governmental Activities (accrual basis), not
#      the General Fund (modified accrual) in the FY2024 analysis.
#
#   B) Page 173 — All governmental fund revenues by high-level
#      category (Taxes, Service charges, Intergovernmental,
#      Investment earnings, Special assessments, Miscellaneous)
#      for 2015–2024. This shows how the overall revenue mix
#      has shifted.
#
# NOTE: Page 173 says "Not Expressed in Thousands" — these are
# full dollar amounts. Page 171 says "Amounts Expressed in
# Thousands" — those need to be multiplied by 1,000.


# --- CELL: Page 171 — Tax Revenue by Source (in thousands) ---

import pandas as pd
import matplotlib.pyplot as plt

years = list(range(2015, 2025))

# Values are in THOUSANDS (page 171 header says so)
tax_detail = pd.DataFrame({
    "fiscal_year": years,
    "property_tax":    [27_478, 27_068, 27_961, 29_686, 30_736,
                        32_198, 30_659, 30_933, 32_320, 32_586],
    "franchise_taxes": [1_045, 1_046, 1_042, 993, 945,
                        939, 963, 1_029, 1_065, 1_089],
    "total_taxes":     [28_523, 28_114, 29_003, 30_649, 31_681,
                        33_137, 31_622, 31_962, 33_385, 33_675],
    "state_sales_tax": [4_234, 4_371, 4_494, 4_722, 4_893,
                        5_030, 4_989, 6_160, 6_136, 6_260],
    "state_liquor_tax":[570, 605, 642, 670, 660,
                        697, 782, 729, 576, 692],
    "state_highway_tax":[1_900, 2_526, 2_538, 2_557, 2_675,
                         2_633, 2_786, 2_674, 2_721, 2_786],
    "county_road_bridge":[600, 1_054, 898, 859, 594,
                          9, 1_606, 769, 690, 693],
    "total_intergovt": [7_304, 8_556, 8_572, 8_808, 8_822,
                        8_369, 10_163, 10_333, 10_123, 10_431],
    "total_tax_revenues":[37_079, 36_686, 37_811, 39_457, 40_503,
                          41_506, 41_785, 42_295, 43_508, 44_106],
})

# Keep the ACFR's reported total_tax_revenues values as published.
# For 2015–2017, the reported total does not equal total_taxes +
# total_intergovt; the difference is surfaced in the source checks
# rather than silently recalculating the report's total.

# Convert to full dollars for consistency with your FY2024 data
for col in tax_detail.columns:
    if col != "fiscal_year":
        tax_detail[col] = tax_detail[col] * 1_000

tax_detail["municipality"] = "Pocatello"
tax_detail["reporting_scope"] = "Governmental Activities"
tax_detail["accounting_basis"] = "Accrual basis"
tax_detail["unit"] = "USD"
tax_detail["source_page"] = 171

tax_detail["tax_subtotal_difference"] = (
    tax_detail["total_taxes"]
    - tax_detail["property_tax"]
    - tax_detail["franchise_taxes"]
)
tax_detail["intergovernmental_subtotal_difference"] = (
    tax_detail["total_intergovt"]
    - tax_detail[
        ["state_sales_tax", "state_liquor_tax",
         "state_highway_tax", "county_road_bridge"]
    ].sum(axis=1)
)
tax_detail["reported_total_difference"] = (
    tax_detail["total_tax_revenues"]
    - tax_detail["total_taxes"]
    - tax_detail["total_intergovt"]
)

source_differences = tax_detail.loc[
    (tax_detail["tax_subtotal_difference"] != 0)
    | (tax_detail["intergovernmental_subtotal_difference"] != 0)
    | (tax_detail["reported_total_difference"] != 0),
    ["fiscal_year", "tax_subtotal_difference",
     "intergovernmental_subtotal_difference", "reported_total_difference"]
]
if not source_differences.empty:
    print("Page 171 source-table differences (USD; source values preserved):")
    display(source_differences)

print("Tax Revenue Detail — 10 years, amounts converted to full dollars")
display(tax_detail[["fiscal_year", "property_tax", "franchise_taxes",
                     "state_sales_tax", "state_liquor_tax",
                     "total_tax_revenues"]])


# --- CELL: Page 173 — Revenue by Category (full dollars) ---

# "Not Expressed in Thousands" — these are already full dollars
category_history = pd.DataFrame({
    "fiscal_year": years,
    "Taxes":               [28_523_161, 28_291_043, 28_830_112, 30_054_243,
                            31_681_134, 32_547_235, 32_338_283, 32_032_241,
                            33_278_412, 33_613_885],
    "Service charges":     [2_749_822,  3_291_085,  3_288_093,  3_027_224,
                            4_102_319,  3_453_021,  4_663_408,  4_604_318,
                            4_643_349,  6_320_775],
    "Intergovernmental":   [11_869_720, 12_068_205, 14_712_417, 12_454_229,
                            13_528_646, 18_740_686, 15_857_985, 16_025_909,
                            17_341_785, 23_487_612],
    "Investment earnings": [199_185,    284_364,    410_290,    706_756,
                            1_237_945,  1_017_425,  300_548,    622_475,
                            3_947_159,  5_533_573],
    "Special assessments": [76_214,     75_890,     73_741,     72_552,
                            84_236,     74_079,     90_424,     52_638,
                            105_885,    60_999],
    "Miscellaneous":       [6_577_699,  7_957_577,  8_844_762,  10_093_597,
                            10_966_839, 10_843_240, 11_147_188, 12_419_133,
                            13_743_759, 12_437_133],
})

# Reported totals from the "Total revenues" row on page 173
reported_totals = [
    49_995_801, 51_968_164, 56_159_415, 56_408_601,
    61_601_119, 66_675_686, 64_397_836, 65_756_714,
    73_060_349, 81_453_977
]

# Validate
categories = ["Taxes", "Service charges", "Intergovernmental",
              "Investment earnings", "Special assessments", "Miscellaneous"]

print("Revenue by Category — Validation:")
all_valid = True
for i, year in enumerate(years):
    calc = sum(category_history[cat].iloc[i] for cat in categories)
    diff = calc - reported_totals[i]
    if diff != 0:
        print(f"  {year}: OFF BY {diff:,}")
        all_valid = False

if all_valid:
    print("  All 10 years match reported totals.")
else:
    raise ValueError("Historical category totals do not match the ACFR.")

# Add total column
category_history["Total"] = sum(
    category_history[cat] for cat in categories
)

category_history["municipality"] = "Pocatello"
category_history["fund"] = "All Governmental Funds"
category_history["reporting_scope"] = "Governmental Funds"
category_history["accounting_basis"] = "Modified accrual basis"
category_history["unit"] = "USD"
category_history["source_page"] = 173

print("\nRevenue by Category (All Governmental Funds):")
display(category_history[["fiscal_year"] + categories + ["Total"]])


# --- CELL: Stacked area chart — revenue mix over time ---

fig, ax = plt.subplots(figsize=(14, 8))

# Stack order: largest on bottom
stack_order = ["Taxes", "Intergovernmental", "Miscellaneous",
               "Service charges", "Investment earnings",
               "Special assessments"]

ax.stackplot(
    category_history["fiscal_year"],
    *[category_history[cat] / 1_000_000 for cat in stack_order],
    labels=stack_order,
    alpha=0.85
)

ax.set_title("City of Pocatello — Governmental Fund Revenue by Category\n"
             "FY2015–FY2024", fontsize=14)
ax.set_xlabel("Fiscal Year")
ax.set_ylabel("Revenue (Millions of Dollars)")
ax.legend(loc="upper left", framealpha=0.9)
ax.set_xlim(2015, 2024)
ax.grid(axis="y", alpha=0.2)

plt.tight_layout()
plt.show()

# Revenue composition as percentages; unlike the chart above, this shows mix.
category_share = (
    category_history[categories]
    .div(category_history[categories].sum(axis=1), axis=0)
    .mul(100)
)

fig, ax = plt.subplots(figsize=(14, 8))
ax.stackplot(
    category_history["fiscal_year"],
    *[category_share[cat] for cat in stack_order],
    labels=stack_order,
    alpha=0.85
)
ax.set_title("City of Pocatello — Governmental Fund Revenue Mix\nFY2015–FY2024")
ax.set_xlabel("Fiscal Year")
ax.set_ylabel("Share of Revenue (%)")
ax.set_ylim(0, 100)
ax.legend(loc="upper left", framealpha=0.9)
ax.set_xlim(2015, 2024)
ax.grid(axis="y", alpha=0.2)
plt.tight_layout()
plt.show()


# --- CELL: Property tax trend from page 171 ---

fig, ax = plt.subplots(figsize=(12, 6))

ax.plot(tax_detail["fiscal_year"],
        tax_detail["property_tax"] / 1_000_000,
        marker="o", linewidth=2, label="Property Tax")

ax.plot(tax_detail["fiscal_year"],
        tax_detail["state_sales_tax"] / 1_000_000,
        marker="s", linewidth=2, label="State Sales Tax")

ax.plot(tax_detail["fiscal_year"],
        tax_detail["state_liquor_tax"] / 1_000_000,
        marker="^", linewidth=2, label="State Liquor Tax")

ax.set_title("City of Pocatello — Key Tax Revenue Sources\n"
             "FY2015–FY2024 (amounts in thousands, converted)",
             fontsize=14)
ax.set_xlabel("Fiscal Year")
ax.set_ylabel("Revenue (Millions of Dollars)")
ax.legend()
ax.grid(alpha=0.2)

plt.tight_layout()
plt.show()


# --- CELL: Export both datasets ---

# Long format for the category history
df_cat_long = category_history.melt(
    id_vars=["fiscal_year", "municipality", "fund", "reporting_scope",
             "accounting_basis", "unit", "source_page"],
    value_vars=categories,
    var_name="category",
    value_name="amount"
)

output_path_cat = processed_data / "pocatello_revenue_by_category_2015_2024.csv"
df_cat_long.to_csv(output_path_cat, index=False)
print(f"Saved: {output_path_cat.name}")

output_path_tax = processed_data / "pocatello_tax_detail_2015_2024.csv"
tax_detail.to_csv(output_path_tax, index=False)
print(f"Saved: {output_path_tax.name}")
