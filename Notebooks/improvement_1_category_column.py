# ============================================================
# IMPROVEMENT 1: Add a category column to your FY2024 data
# ============================================================
# Paste this cell right after the cell that builds df_revenue
# (the one with "All rows validated: True") and before the
# export cell.
#
# Categories follow the page 34 ACFR presentation. Rentals and
# leases remain separate because they appear outside the
# Charges for services subtotal.

CATEGORY_MAP = {
    "Property taxes":               "Taxes",
    "Franchise taxes":              "Taxes",
    "Interest on delinquent taxes": "Taxes",
    "Rentals and leases":          "Rentals & Leases",
    "General charges":             "Charges for Services",
    "Grants":                      "Intergovernmental",
    "Sales tax":                   "Intergovernmental",
    "State liquor tax":            "Intergovernmental",
    "Refunds and reimbursements":  "Miscellaneous",
    "Investment income":           "Miscellaneous",
    "Donations":                   "Miscellaneous",
    "Principal payments received": "Miscellaneous",
    "Interest":                    "Miscellaneous",
    "Other miscellaneous":         "Miscellaneous",
}

df_revenue["category"] = df_revenue["revenue_source"].map(CATEGORY_MAP)

# Verify no sources were missed
unmapped = df_revenue[df_revenue["category"].isna()]["revenue_source"].tolist()
if unmapped:
    print("WARNING — unmapped sources:", unmapped)
else:
    print("All 14 sources mapped to categories.")

# Category subtotals
category_totals = (
    df_revenue
    .groupby("category")["actual_revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\nFY2024 Revenue by Category:")
for cat, total in category_totals.items():
    pct = total / df_revenue["actual_revenue"].sum() * 100
    print(f"  {cat:<22} ${total:>12,}  ({pct:.1f}%)")

display(df_revenue[["revenue_source", "category", "actual_revenue"]])
