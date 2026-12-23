"""Price and host charts for New York City Airbnb listings (December 2022)."""
import matplotlib.pyplot as plt
import pandas as pd

BLUE, GRAY = "#257de0", "#9a9a9a"

listings = pd.read_csv("Airbnb_listing.csv", encoding="latin1", low_memory=False)
listings["price"] = listings["price"].str.replace(r"[$,]", "", regex=True).astype(float)
listings = listings[listings["price"] > 0]  # 30 listings have a price of 0

# Typical (median) and average price by borough
boroughs = listings.groupby("neighbourhood_group")["price"].agg(["median", "mean"]).sort_values("median", ascending=False)
print(boroughs.round(0))
ax = boroughs.plot.bar(color=[BLUE, GRAY], rot=0, figsize=(8.5, 4.6))
ax.set(title="A few very expensive listings pull the average up", xlabel="", ylabel="Price per night ($)")
ax.legend(["Typical (median)", "Average"], frameon=False)
plt.tight_layout()
plt.savefig("airbnb-price.png")

# Most expensive Manhattan neighborhoods with at least 150 listings
manhattan = listings[listings["neighbourhood_group"] == "Manhattan"]
prices = manhattan.groupby("neighbourhood")["price"].agg(["size", "median"])
top = prices[prices["size"] >= 150]["median"].nlargest(10)
print(top)
plt.figure(figsize=(8.5, 4.6))
plt.barh(top.index[::-1], top.values[::-1], color=BLUE)
plt.title("Most expensive Manhattan neighborhoods")
plt.xlabel("Median price per night ($)")
plt.tight_layout()
plt.savefig("airbnb-neighborhoods.png")

# Year each host joined. host_id is used because many hosts share a first name
joined = pd.to_datetime(listings["host_since"], format="mixed").dt.year
hosts = listings.groupby(joined)["host_id"].nunique()
print(hosts)
plt.figure(figsize=(8.5, 4.2))
plt.bar(hosts.index, hosts.values, color=BLUE)
plt.title("When the hosts listed in December 2022 joined Airbnb")
plt.ylabel("Hosts")
plt.tight_layout()
plt.savefig("airbnb-hosts.png")
