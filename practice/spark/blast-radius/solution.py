from pyspark.sql import functions as F

deploy_log = spark.table("deploy_logs")

finished = F.lower("status") != "in_progress"
failures = F.lower("status").isin("failed", "rolled_back")

results = (
    deploy_log
    .groupBy("svc_name")
    .agg(
        F.count(
            F.when(finished, 1)
        ).alias("finished"),
        F.count(
            F.when(failures, 1)
        ).alias("failures"),
        F.sum(
            F.when(failures, F.col("dur_secs"))
        ).alias("failure_time"),
        F.sum("dur_secs").alias("total_time")
    )
    .withColumn(
        "failure_pct",
        F.round(
            100.0 * F.col("failures") / F.col("finished"), 2
        )
    )
    .withColumn(
        "failure_time_pct",
        F.coalesce(
            F.round(
                100.0 * F.col("failure_time") / F.col("total_time"), 2
            ), 
            0
        )
    )
    .select(
        "svc_name", "failure_pct", "failure_time_pct"
    )
    .orderBy("svc_name")
)
