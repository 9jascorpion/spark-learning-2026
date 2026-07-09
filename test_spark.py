from pyspark.sql import SparkSession
import time

spark = (
    SparkSession.builder
    .appName("SparkInstallationTest")
    .master("local[*]")
    .getOrCreate()
)

print("Spark Version:")
print(spark.version)

df = spark.range(10)

df.show()

time.sleep(300)

spark.stop()
