from pyspark.sql import functions as F

users = spark.table("users")
transactions = spark.table("transactions")

result = (
    users
    .join(
        transactions,
        on="user_id",
        how="left",
    )
    .groupBy("account_status")
    .agg(
        F.count("transaction_id").alias("transaction_count"),
        F.countDistinct("user_id").alias("user_count"),
        F.sum("total_amount").alias("total_revenue")
    )
    .filter(F.col("transaction_count") > 50)
    .orderBy(F.col("total_revenue").desc())
)
