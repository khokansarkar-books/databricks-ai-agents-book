# Building AI Agents on Databricks (January 2027 edition)
# 11.6 Hands-on: one agent, four MCP servers — Step 2 — Replace the example tool
# As printed in the book. See ERRATA.md for corrections.

@mcp.tool()
def shipping_estimate(country: str, weight_kg: float) -> str:
    """Estimate standard shipping time and cost for one Acme parcel.

    Args:
        country: Destination as a two-letter ISO code, for example GB or US.
        weight_kg: Parcel weight in kilograms.
    """
    days = {"GB": 2, "US": 5}.get(country.upper(), 10)
    cost = round(4.0 + 1.5 * weight_kg, 2)
    return f"{days} working days, about {cost} in local currency"
