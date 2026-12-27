from pyspark.sql import functions as F

dq_checks = spark.table("dq_checks")
failed = F.col("passed") == False

result = (
    dq_checks
    .groupBy("tbl_name")
    .agg(
        F.count(F.when(failed, 1)).alias("failed_checks"),
        F.countDistinct(
            F.when(
                failed, F.lower(F.trim("rule"))
            )
        ).alias("distinct_rules"),
        F.avg(F.when(failed, F.col("fail_pct"))).alias("avg_fail_pct"),
    )
    .filter(F.col("avg_fail_pct") > 30.0)
    .orderBy(F.col("avg_fail_pct").desc())
)
