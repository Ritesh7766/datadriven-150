from pyspark.sql import functions as F

user_sessions = spark.table("user_sessions")
search_queries = spark.table("search_queries")
user_activity_cumulated = spark.table("user_activity_cumulated")


df1 = (
  user_sessions
  .groupBy("user_id")
  .agg(
    F.count("session_id").alias("total_sessions")
  )
  .withColumn("total_queries", F.lit(0))
  .withColumn("last_active_date", F.lit(None).cast("date"))
  .select(
    "user_id",
    "total_sessions",
    "total_queries",
    "last_active_date"
  )
)


df2 = (
  search_queries
  .groupBy("user_id")
  .agg(
    F.count("query_id").alias("total_queries")
  )
  .withColumn("total_sessions", F.lit(0))
  .withColumn("last_active_date", F.lit(None).cast("date"))
  .select(
    "user_id",
    "total_sessions",
    "total_queries",
    "last_active_date"
  )
)

df3 = (
  user_activity_cumulated
  .groupBy("user_id")
  .agg(
    F.max("last_active_date").alias("last_active_date")
  )
  .withColumn("total_sessions", F.lit(0))
  .withColumn("total_queries", F.lit(0))
  .select(
    "user_id",
    "total_sessions",
    "total_queries",
    "last_active_date"
  )
)

result = (
  df1.unionByName(df2).unionByName(df3)
  .groupBy("user_id")
  .agg(
    F.sum("total_sessions").alias("total_sessions"),
    F.sum("total_queries").alias("total_queries"),
    F.max("last_active_date").alias("last_active_date"),
  )
  .filter(F.col("user_id").isNotNull())
)
