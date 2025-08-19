from pyspark.sql import SparkSession

spark = (SparkSession.builder
         .appName("SanityETL")
         .getOrCreate())

df = spark.range(0, 100000).toDF("n")
out = df.selectExpr("sum(n) as total")
out.show(truncate=False)

spark.stop()
