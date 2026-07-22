# Databricks notebook source
# MAGIC %run ../00-common/01.environment-config

# COMMAND ----------

# MAGIC %run ../00-common/02.bronze-helpers

# COMMAND ----------

source_file=f"{landing_folder_path}/constructors.json"
table_name=f"{catalog_name}.{bronze_schema}.constructors"

# COMMAND ----------

contructors_schema="""constructorId STRING,
                      name STRING,
                      nationality STRING,
                      url STRING"""

# COMMAND ----------

contructors_df=(
    spark.read
    .format("json")
    .schema(contructors_schema)
    .load(source_file)
)


# COMMAND ----------

display(contructors_df)

# COMMAND ----------

contructors_final_df=add_ingestion_metadata(contructors_df)


# COMMAND ----------

(
    contructors_final_df
    .write
    .format("delta")
    .mode("overwrite")
    .option("overwriteSchema","true")
    .saveAsTable(table_name)
)

# COMMAND ----------

display(spark.read.table(table_name))