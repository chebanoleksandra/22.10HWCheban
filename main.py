import  re, pandas as pd
import numpy as np

df_sales = pd.DataFrame({
    "shop": ["A","A","A","B","B","C","C","C","C"],
    "category": ["food","food","tech","food","tech","food","tech","tech","food"],
    "qty": [3,2,1,5,1,2,4,1,5],
    "price": [10,12,500,9,400,11,300,280,10]
})
df_sales["revenue"] = df_sales["qty"] * df_sales["price"]

# # 1
# grp1 = df_sales.groupby(["shop","category"]).agg(
#     revenue_sum=("revenue","sum"),
#     price_avg=("price","mean")
# ).sort_values("revenue_sum", ascending=False)
#
# print(grp1.head(5))
# print("\nІндекси:", grp1.index.names)
# print("Стовпці:", grp1.columns)

# # 2
# grp2 = df_sales.groupby("shop").agg(
#     checks=("price","count"),
#     qty_sum=("qty","sum"),
#     price_median=("price","median"),
#     price_p90=("price", lambda x: np.percentile(x, 90)),
#     revenue_sum=("revenue","sum")
# )
#
# grp2 = grp2.sort_values("qty_sum", ascending=False)
#
# grp2["avg_check"] = grp2["revenue_sum"] / grp2["checks"]
# grp2["revenue_share"] = grp2["revenue_sum"] / grp2["revenue_sum"].sum()
# pd.set_option("display.max_columns", None)
# pd.set_option("display.width", None)
#
# print(grp2)

# # 3
# pvt = pd.pivot_table(
#     df_sales,
#     index="shop",
#     columns="category",
#     values="revenue",
#     aggfunc="sum",
#     fill_value=0
# )
#
# pvt["Total"] = pvt.sum(axis=1)
# pvt.loc["GrandTotal"] = pvt.sum()
#
# tech_share = (pvt["tech"] / pvt["Total"]).sort_values(ascending=False)
# print("Магазини з найбільшою часткою tech:")
# print(tech_share)

# # 4
# df_days = pd.DataFrame({
#     "weekday": ["Mon","Mon","Tue","Tue","Tue","Wed","Wed","Thu","Thu","Thu","Fri"],
#     "category": ["food","tech","food","food","tech","tech","food","food","food","tech","tech"]
# })
#
# categ = pd.crosstab(df_days["weekday"], df_days["category"], normalize="index")
#
# dom_cat = categ.idxmax(axis=1)
# dom_val = categ.max(axis=1)
#
# dom_table = pd.DataFrame({"dominant": dom_cat, "share": dom_val})
# dom_sorted = dom_table.sort_values("share", ascending=False)
#
# print(dom_sorted)

# # 5
# products = pd.DataFrame({
#     "title": [
#         "  Acme   Cola 330ml ", "acme Cola  500ML", "Orion   Juice 1l",
#         "acme energy 250 ml", "  ORION Water  750Ml", "Nova_Cola Zero 330 ml"
#     ]
# })
#
# products["title_clean"] = products["title"].str.strip().str.lower()
# products["title_clean"] = products["title_clean"].str.replace(r"\s+", " ", regex=True)
#
# products["brand"] = products["title_clean"].str.split(" ").str[0].str.replace("_","")
#
# def extract_ml(s):
#     m = re.search(r"(\d+)\s*ml", s)
#     if m:
#         return int(m.group(1))
#     m = re.search(r"(\d+)\s*l\b", s)
#     if m:
#         return int(m.group(1)) * 1000
#     return np.nan
#
# products["volume_ml"] = products["title_clean"].apply(extract_ml)
#
# print("Частота зустрічання бренду:")
# print(products["brand"].value_counts())
# print("\nСередній об'єм по брендах:")
# print(products.groupby("brand")["volume_ml"].mean())
#
# print("\nРядки без знайденого об’єму:")
# print(products[products["volume_ml"].isna()]["title"])

# # 6
# users = pd.DataFrame({
#     "user_id":[1,2,3,4,5,6],
#     "email":[
#         "anna@corp.com","bob@corp.com","kate@mail.ua",
#         "oleg@gmail.com","ira@mail.ua","dev@corp.com"
#     ]
# })
#
# users["domain"] = users["email"].str.split("@").str[1]
#
# dom_counts = users["domain"].value_counts()
# top_domain = dom_counts.index[0]
# top_share = dom_counts.iloc[0] / len(users)
#
# filtered = users[users["domain"].isin(dom_counts[dom_counts>=2].index)]
#
# print(dom_counts)
# print("Top domain:", top_domain, "Share:", top_share)
# print(filtered)

ts = pd.DataFrame({
    "date": pd.to_datetime(["2025-01-01","2025-01-03","2025-01-04","2025-01-10","2025-01-18","2025-01-19"]),
    "sales": [10, 5, 6, 9, 3, 7]
})
ts = ts.set_index("date")

t_daily = ts.resample("D").interpolate("linear")
# # 7
# t_weekly = t_daily.resample("W").sum()
# t_weekly_rolling = t_weekly.rolling(3).mean()
#
# print(t_weekly)
# print(t_weekly_rolling)
#
# max_week = t_weekly["sales"].idxmax()
# max_week_value = t_weekly.loc[max_week, "sales"]
# max_week_roll = t_weekly_rolling.loc[max_week, "sales"]
#
# print("Найпродажніший тиждень:", max_week, max_week_value)
# print("Його rolling:", max_week_roll)

# # 8
# t_daily["lag_1"] = t_daily["sales"].shift(1)
# t_daily["diff_1"] = t_daily["sales"].diff(1)
# t_daily["pct"] = t_daily["sales"].pct_change(1) * 100
#
# t_daily = t_daily.replace([np.inf, -np.inf, np.nan], 0)
# print(t_daily)
# print("\nMax diff:", t_daily["diff_1"].idxmax(), t_daily["diff_1"].max())
# print("Min diff:", t_daily["diff_1"].idxmin(), t_daily["diff_1"].min())


sales = pd.DataFrame({
    "sale_id":[1,2,3,4,5],
    "shop_id":[10,10,11,12,99],
    "qty":[2,1,1,5,3],
    "price":[100,200,500,20,15]
})
shops = pd.DataFrame({
    "shop_id":[10,11,12],
    "city":["Kyiv","Lviv","Odesa"]
})
sales["revenue"] = sales["qty"] * sales["price"]

merged = sales.merge(shops, on="shop_id", how="left")
merged["city_missing"] = merged["city"].isna()
merged["city"] = merged["city"].fillna("Unknown")

# # 9
# rev_city = merged.groupby("city")["revenue"].sum().sort_values(ascending=False)
# unknown_share = rev_city["Unknown"] / rev_city.sum()
#
# print(rev_city)
# print("Unknown share:", unknown_share)

# # 10
# merged["vat_rate"] = 0.2
# merged["revenue_net"] = merged["revenue"]
# merged["revenue_brut"] = merged["revenue"] * 1.2
#
# final = merged[["sale_id","shop_id","city","revenue_net","revenue_brut","city_missing"]]
#
# max_city = final.groupby("city")["revenue_brut"].sum().idxmax()
# max_value = final.groupby("city")["revenue_brut"].sum().max()
#
# print("Top city:", max_city, max_value)

# 11
# items = pd.DataFrame({
#     "item":["Car","Doll","Blocks","Drone","Ball","Drone","Car","Blocks","Ball","Car"],
#     "qty":[1,2,1,1,5,1,3,2,1,2],
#     "price":[300,40,20,500,10,500,300,20,10,300]
# })
# items["revenue"] = items["qty"]*items["price"]
#
# abc = items.groupby("item")["revenue"].sum().sort_values(ascending=False).reset_index()
# abc["share"] = abc["revenue"]/abc["revenue"].sum()
# abc["cum"] = abc["share"].cumsum()
#
# abc["class"] = "C"
# abc.loc[abc["cum"]<=0.80, "class"] = "A"
# abc.loc[(abc["cum"]>0.80)&(abc["cum"]<=0.95), "class"] = "B"
#
# print(abc)
# print("\nТовари класу A:")
# print(abc[abc["class"]=="A"]["item"])

# 12
reg = pd.DataFrame({
    "user_id":[1,2,3,4,5,6],
    "registered_at": pd.to_datetime(["2025-01-03","2025-01-20","2025-02-01","2025-02-15","2025-02-20","2025-03-01"])
})
orders = pd.DataFrame({
    "user_id":[1,1,2,3,3,4,6,6],
    "order_at": pd.to_datetime(["2025-01-10","2025-02-02","2025-02-05","2025-02-10","2025-03-01","2025-03-05","2025-03-10","2025-04-01"])
})

reg["cohort"] = reg["registered_at"].dt.to_period("M")
orders["order_month"] = orders["order_at"].dt.to_period("M")

merged_cohort = orders.merge(reg[["user_id","cohort"]], on="user_id", how="left")
merged_unique = merged_cohort.drop_duplicates(["user_id","order_month"])

ct = pd.crosstab(merged_unique["cohort"], merged_unique["order_month"]).astype(int)
ct = ct.fillna(0)

row_sums = ct.sum(axis=1)
shares = ct.div(row_sums, axis=0)

print(ct)
print('\n', shares)