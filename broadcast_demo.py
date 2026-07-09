# Create a broadcast variable that contains a mapping of department codes to department names, then use it to enrich an RDD. 

from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("BroadcastVariableDemo")
    .master("local[*]")
    .getOrCreate()
)

sc = spark.sparkContext

# Normal Python dictionary
department_lookup = {
    "IT": "Information Technology",
    "HR": "Human Resources",
    "FIN": "Finance",
    "MKT": "Marketing"
}

# Broadcast the dictionary
broadcast_departments = sc.broadcast(department_lookup)

employees = [
    ("John", "IT"),
    ("Mary", "HR"),
    ("James", "FIN"),
    ("Alice", "IT"),
    ("Peter", "MKT")
]

rdd = sc.parallelize(employees)

def expand_department(record):
    name, dept_code = record
    dept_name = broadcast_departments.value.get(dept_code, "Unknown")
    return (name, dept_code, dept_name)

result = rdd.map(expand_department)

for row in result.collect():
    print(row)

spark.stop()
