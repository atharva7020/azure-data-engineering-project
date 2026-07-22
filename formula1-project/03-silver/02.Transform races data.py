# Databricks notebook source
# MAGIC %run ../00-common/01.environment-config

# COMMAND ----------

# MAGIC %run ../00-common/02.bronze-helpers

# COMMAND ----------

bronze_table=f"{catalog_name}.{bronze_schema}.races"
silver_table=f"{catalog_name}.{silver_schema}.races"


# COMMAND ----------

races_df = spark.read.table(bronze_table)

# COMMAND ----------

display(spark.read.table(bronze_table))

# COMMAND ----------

races=spark.table(bronze_table)


# COMMAND ----------

races_selected_df=races_df.select(
    "season",
    "round",
    "url",
    "raceName",
    "date",
    "circuitId",
    "ingestion_timestamp",
    "source_file"
    )


# COMMAND ----------

from pyspark.sql import functions as F

# COMMAND ----------

races_selected_df=races_df.select(
    F.col("season"),
    F.col("round"),
    F.col("url"),
    F.col("raceName"),
    F.col("date"),
    F.col("circuitId"),
    F.col("ingestion_timestamp"),
)
    

# COMMAND ----------

races_renamed_df = (
    races_selected_df
    .withColumnRenamed("raceName", "race_name")
    .withColumnRenamed("circuitId", "circuit_id")
    .withColumnRenamed("date", "race_date")
)

# COMMAND ----------

races_renamed_df=(
    races_selected_df
        .withColumnsRenamed({
            "raceName":"race_name",
            "circuitId":"circuit_id",
            "date":"race_date"
        })
)
    

# COMMAND ----------

# circuit_valid_df=circuit_renamed_df.filter(
#     "circuit_id is not null"
# )

# COMMAND ----------

# races_valid_df=races_renamed_df.filter(
#     F.col("race_name").isNotNull()
# )

# COMMAND ----------

display(races_valid_df)


# COMMAND ----------

races_distinct_df=races_valid_df.drop("url","source_file")



# COMMAND ----------

races_distinct_df=races_valid_df.dropDuplicates(["season","round"])

# COMMAND ----------

display(races_distinct_df)

# COMMAND ----------

races_final_df=(races_distinct_df
                   .withColumn("race_name",F.initcap(F.col("race_name")))
                   
                  )


# COMMAND ----------

display(races_final_df)

# COMMAND ----------

(
    races_final_df
    .write
    .mode("overwrite")
    .format("delta")
    .option("overwriteSchema","true")
    .saveAsTable(silver_table)
)

# COMMAND ----------

display(races_final_df)

# COMMAND ----------

display(spark.table(silver_table))