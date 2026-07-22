# Databricks notebook source
# MAGIC %run ../00-common/01.environment-config

# COMMAND ----------

# MAGIC %run ../00-common/02.bronze-helpers

# COMMAND ----------

bronze_table=f"{catalog_name}.{bronze_schema}.circuits"
silver_table=f"{catalog_name}.{silver_schema}.circuits"


# COMMAND ----------

circuits_df = spark.read.table(bronze_table)

# COMMAND ----------

display(spark.read.table(bronze_table))

# COMMAND ----------

circuits_df=spark.table(bronze_table)


# COMMAND ----------

circuits_selected_df=circuits_df.select(
    "circuitId",
    "circuitName",
    "lat",
    "long",
    "locality",
    "country",
    "ingestion_timestamp",
    "source_file")


# COMMAND ----------

from pyspark.sql import functions as F

# COMMAND ----------

circuits_selected_df=circuits_df.select(
    F.col("circuitId"),
    F.col("circuitName"),
    F.col("lat"),
    F.col("long"),
    F.col("locality"),
    F.col("country"),
    F.col("ingestion_timestamp"),
    F.col("source_file"))

# COMMAND ----------

circuit_renamed_df = (
    circuits_selected_df
    .withColumnRenamed("circuitId", "circuit_id")
    .withColumnRenamed("circuitName", "circuit_name")
    .withColumnRenamed("lat", "latitude") 
    .withColumnRenamed("long", "longitude")
)

# COMMAND ----------

circuit_renamed_df=(
    circuits_selected_df
        .withColumnsRenamed({
            "circuitId": "circuit_id",
            "circuitName": "circuit_name",
            "lat": "latitude",
            "long": "longitude"
        })
)
    

# COMMAND ----------

# circuit_valid_df=circuit_renamed_df.filter(
#     "circuit_id is not null"
# )

# COMMAND ----------

circuit_valid_df=circuit_renamed_df.filter(
    F.col("circuit_id").isNotNull()
)

# COMMAND ----------

display(circuit_valid_df)


# COMMAND ----------

# circuits_distinct_df=circuit_valid_df.distinct()
# display(circuits_distinct_df)


# COMMAND ----------

circuits_distinct_df=circuit_valid_df.dropDuplicates(["circuit_id"])

# COMMAND ----------

display(circuits_distinct_df)

# COMMAND ----------

circuits_final_df=(circuits_distinct_df
                   .withColumn("circuit_name",F.initcap(F.col("circuit_name")))
                   .withColumn("locality",F.initcap(F.col("locality")))
                  )


# COMMAND ----------

display(circuits_final_df)

# COMMAND ----------

(
    circuits_final_df
    .write
    .mode("overwrite")
    .format("delta")
    .saveAsTable(silver_table)
)

# COMMAND ----------

display(spark.table(silver_table))