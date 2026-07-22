# Databricks notebook source
# MAGIC %run ../00-common/01.environment-config

# COMMAND ----------

# MAGIC %run ../00-common/02.bronze-helpers

# COMMAND ----------

source_file=f"{landing_folder_path}/results"
table_name=f"{catalog_name}.{bronze_schema}.results"

# COMMAND ----------

from pyspark.sql.types import StructType, StructField,IntegerType, StringType,DateType,FloatType
results_schema=StructType([
    StructField("date", DateType()),
    StructField("raceName", StringType()),
    StructField("round", IntegerType()),
    StructField("season", IntegerType()),
    StructField("url", StringType()),
    StructField("constructorId", StringType()),
    StructField("driverId", StringType()),
    StructField("grid", StringType()),
    StructField("laps", IntegerType()),
    StructField("number", StringType()),
    StructField("points", FloatType()),
    StructField("position", IntegerType()),
    StructField("positionText", StringType()),
    StructField("status", StringType())
])



# COMMAND ----------

results_df=(
    spark.read
    .format("json")
    .schema(results_schema)
    .option("mode", 'FAILFAST')
    .load(source_file)
)

# COMMAND ----------

results_final_df=add_ingestion_metadata(results_df)

# COMMAND ----------

(
    results_final_df
    .write
    .format("delta")
    .mode("overwrite")
    .saveAsTable(table_name)
)

# COMMAND ----------

display(spark.read.table(table_name))

# COMMAND ----------

