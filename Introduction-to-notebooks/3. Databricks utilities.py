# Databricks notebook source
# MAGIC %fs ls /

# COMMAND ----------

dbutils.fs.ls('/')

# COMMAND ----------

display(dbutils.fs.ls('/'))

# COMMAND ----------

items=dbutils.fs.ls('databricks-datasets/')

# COMMAND ----------

folder_count=len([item for item in items if item.name.endswith("/")])
file_count=len([item for item in items if not item.name.endswith("/")])
print(f"total folders:{folder_count}")
print(f"total files:{file_count}")

# COMMAND ----------

dbutils.help()

# COMMAND ----------

dbutils.fs.help()

# COMMAND ----------

