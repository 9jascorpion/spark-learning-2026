# Counting invalid records

from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("ValidationExample").getOrCreate()

sc = spark.sparkContext

invalid_count = sc.accumulator(0)

employees = [
    ("John", 50000),
    ("Mary", -100),
    ("Peter", 65000),
    ("Alice", -5000)
]

rdd = sc.parallelize(employees)

def validate(record):
    global invalid_count

    name, salary = record

    if salary < 0:
        invalid_count += 1

    return record

rdd.map(validate).collect()

print("Invalid salary records:", invalid_count.value)

spark.stop()
