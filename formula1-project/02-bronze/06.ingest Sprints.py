# Databricks notebook source
# MAGIC %run ../00-common/01.environment-config

# COMMAND ----------

# MAGIC %run ../00-common/02.bronze-helpers

# COMMAND ----------

source_file=f"{landing_folder_path}/sprints"
table_name=f"{catalog_name}.{bronze_schema}.sprints"

# COMMAND ----------

from pyspark.sql.types import StructType, StructField,IntegerType, StringType,DateType,FloatType
sprints_schema=StructType([
    StructField("date", StringType()),
    StructField("raceName", StringType()),
    StructField("round", IntegerType()),
    StructField("season", IntegerType()),
    StructField("url", StringType()),
    StructField("constructorId", StringType()),
    StructField("driverId", StringType()),
    StructField("grid", IntegerType()),
    StructField("laps", IntegerType()),
    StructField("number", IntegerType()),
    StructField("points", FloatType()),
    StructField("position", IntegerType()),
    StructField("positionText", StringType()),
    StructField("status", StringType())
])

# COMMAND ----------

sprints_df=(
    spark.read
    .format('json')
    .schema(sprints_schema)
    .option('mode','FAILFAST')
    .option('multiline',True)
    .load(source_file)
)


# COMMAND ----------

sprints_final_df=add_ingestion_metadata(sprints_df)


# COMMAND ----------

# DBTITLE 1,Cell 7
(
    sprints_final_df
    .write
    .format("delta")
    .mode("overwrite")
    .option('overwriteSchema', 'true')
    .saveAsTable(table_name)
)

# COMMAND ----------

display(spark.table(table_name))

# COMMAND ----------

# MAGIC %sql
# MAGIC select season,count(*)
# MAGIC  from formula1.bronze.sprints
# MAGIC  group by season
# MAGIC  order by season ;
# MAGIC