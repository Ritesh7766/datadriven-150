from pyspark.sql import functions as F

transactions = spark.table("transactions")
products = spark.table("products")

results = (
  transactions.alias("t")
  .join(
    products.alias("p"),
    on=F.col("t.product_id")==F.col("p.product_id"),
    how="inner",
  )
  .groupBy("p.product_id", "p.product_name")
  .agg(
    (F.sum("t.total_amount") / F.sum("t.quantity")).alias("avg_unit_price")
  )
  .filter(F.col("avg_unit_price") >= 100)
  .select(
    "product_id",
    F.lower("product_name").alias("product_name"),
    "avg_unit_price",
  )
  .orderBy("product_id")
)
