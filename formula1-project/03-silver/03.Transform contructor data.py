# Databricks notebook source
# MAGIC %run ../00-common/01.environment-config

# COMMAND ----------

# MAGIC %run ../00-common/02.bronze-helpers

# COMMAND ----------

bronze_table=f"{catalog_name}.{bronze_schema}.constructors"
silver_table=f"{catalog_name}.{silver_schema}.constructors"


# COMMAND ----------

from pyspark.sql import functions as F

# COMMAND ----------

constructors_df = spark.table(bronze_table)

# COMMAND ----------

display(constructors_df)

# COMMAND ----------

constructors_dropped_df=constructors_df.drop("url")

# COMMAND ----------

# constructor_selected_df=constructor_df.select(
#     F.col("season"),
#     F.col("round"),
#     F.col("url"),
#     F.col("raceName"),
#     F.col("date"),
#     F.col("circuitId"),
#     F.col("ingestion_timestamp"),
# )
    

# COMMAND ----------

constructors_renamed_df = (
    constructors_dropped_df
    .withColumnRenamed("constructorId","constructor_id")
    .withColumnRenamed("name","constructor_name")
    
)

# COMMAND ----------

constructors_distinct_df=constructors_renamed_df.dropDuplicates(["constructor_id"])




# COMMAND ----------

display(constructors_distinct_df)

# COMMAND ----------

constructors_final_df=(constructors_distinct_df
                   .withColumn("nationality",F.initcap(F.col("nationality")))
                   
                  )


# COMMAND ----------

display(constructors_final_df)

# COMMAND ----------

(
    constructors_final_df
    .write
    .mode("overwrite")
    .format("delta")
    .option("overwriteSchema","true")
    .saveAsTable(silver_table)
)

# COMMAND ----------

display(constructors_final_df)

# COMMAND ----------

display(spark.table(silver_table))