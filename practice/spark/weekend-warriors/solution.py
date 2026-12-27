from pyspark.sql import functions as F

event_data = spark.table("event_data")
weekend = F.dayofweek("event_timestamp").isin(1, 7)

result = (
    event_data
    .groupBy("event_type")
    .agg(
        F.count(F.when(weekend, 1)).alias("weekend_count"),
        F.count(F.when(~weekend, 1)).alias("weekday_count"),
    )
    .orderBy(F.col("weekend_count").desc())
)
