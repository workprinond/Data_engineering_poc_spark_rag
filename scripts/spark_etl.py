import shutil
import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import sum, avg, count, desc

spark = SparkSession.builder.appName("GDPR_ETL").master("local[*]").getOrCreate()

df = spark.read.csv("data/gdpr_cases.csv", header=True, inferSchema=True)

print("=== Top Countries by Total Fines ===")
country_stats = df.groupBy("country").agg(
    sum("fine_amount").alias("total_fines"),
    avg("fine_amount").alias("avg_fine"),
    count("case_id").alias("case_count")
).orderBy(desc("total_fines"))

country_stats.show(truncate=False)

output_path = "output/country_stats"
if os.path.exists(output_path):
    shutil.rmtree(output_path)


country_stats.write.mode("overwrite").csv("output/country_stats", header=True)
print("✅ Spark ETL completed")
spark.stop()
