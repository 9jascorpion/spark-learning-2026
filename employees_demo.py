from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("EmployeesDemo")
    .master("local[*]")
    .getOrCreate()
)

employees = [
    (1, "Alice", "IT", 50000),
    (2, "Bob", "HR", 45000),
    (3, "Carol", "Finance", 60000),
    (4, "David", "IT", 70000),
]

columns = ["id", "name", "department", "salary"]

df = spark.createDataFrame(employees, columns)

df.show()

spark.stop()

