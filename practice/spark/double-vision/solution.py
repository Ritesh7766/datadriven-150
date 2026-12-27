from pyspark.sql import functions as F

users = spark.table("users")

result = (
    users
    .groupBy("email")
    .agg(
        F.count("*").alias("occurrence_count"),
        F.min("signup_date").alias("earliest_signup"),
        F.max("signup_date").alias("latest_signup"),
    )
    .filter(
        F.col("email").isNotNull() 
        & (F.col("occurrence_count") > 1)
    )
)
