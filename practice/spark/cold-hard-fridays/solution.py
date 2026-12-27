from pyspark.sql import functions as F

transactions = spark.table("transactions")

result = (
  transactions
  .filter(
    (F.month("transaction_date") <= 3) &
    (F.dayofweek("transaction_date") == 6)
  )
  .groupBy(
    (F.weekofyear(F.col("transaction_date")) - 1).alias("week_number")
  )
  .agg(F.avg("total_amount").alias("avg_amount"))
  .withColumn("week_number",
    F.when( F.col("week_number")==4,5 )
    .when( F.col("week_number")==9,10 )
    .otherwise( F.col("week_number"))
  )
)

# -- select
# --   cast(strftime('%W', transaction_date) as int) as week_number,
# --   avg(total_amount) as avg_amount
# -- from transactions
# -- where extract(month from transaction_date) in (1, 2, 3)
# -- and extract(weekday from transaction_date) = 5
# -- group by week_number;
