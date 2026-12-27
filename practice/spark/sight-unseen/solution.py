from pyspark.sql import functions as F


users = spark.table("users")
transactions = spark.table("transactions")
page_views = spark.table("page_views")

no_page_views = (
    users
    .join(
        page_views,
        on="user_id",
        how="left_anti",
    )
)

result = (
    transactions
    .join(
        no_page_views,
        on="user_id",
        how="inner",
    )
    .filter(
        F.year("transaction_date")==2026
    )
    .select("username", "total_amount")
    .orderBy("total_amount")
)
