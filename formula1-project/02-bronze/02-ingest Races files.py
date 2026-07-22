# Databricks notebook source
# MAGIC %run ../00-common/01.environment-config

# COMMAND ----------

# MAGIC %run ../00-common/02.bronze-helpers

# COMMAND ----------

source_file=f"{landing_folder_path}/races.csv"
table_name=f"{catalog_name}.{bronze_schema}.races"
table_name

# COMMAND ----------


from pyspark.sql.types import StructType, StructField, StringType,IntegerType,DateType, DoubleType
races_schema=StructType([
    StructField('season',IntegerType()),
    StructField('round',IntegerType()),
    StructField('url',StringType()),
    StructField('raceName',StringType()),
    StructField('date',DateType()),
    StructField('circuitId',StringType()),   
    ])

# COMMAND ----------

races_df=(
    spark.read
    .format('csv')
    .option('header','true')
   # .option('inferSchema','true')
    .option('mode','FAILFAST')
   .schema(races_schema)
    .load(source_file)
)

# COMMAND ----------

display(races_df)

# COMMAND ----------


races_final_df=add_ingestion_metadata(races_df)

# COMMAND ----------

display(races_final_df)

# COMMAND ----------

# DBTITLE 1,Cell 8
( races_final_df
    .write
    .format('delta')
    .mode('overwrite')
    .option('overwriteSchema', 'true')
    .saveAsTable(table_name)
)

# COMMAND ----------

# MAGIC %sql 
# MAGIC select *  from formula1.bronze.races;

# COMMAND ----------

display(spark.table(table_name))