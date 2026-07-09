# Count how many records have been processed

from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("AccumulatorDemo")
    .master("local[*]")
    .getOrCreate()
)

sc = spark.sparkContext

counter = sc.accumulator(0)

numbers = sc.parallelize(range(1, 11))

def process_number(x):
    global counter
    counter += 1
    return x * 10

result = numbers.map(process_number)

print(result.collect())

print("Records processed:", counter.value)

spark.stop()
