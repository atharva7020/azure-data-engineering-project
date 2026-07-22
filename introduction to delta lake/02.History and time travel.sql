-- Databricks notebook source
describe history demo.delta_lake.companies;

-- COMMAND ----------

select * from demo.delta_lake.companies version as of 1

-- COMMAND ----------

select * from demo.delta_lake.companies timestamp as of '2026-07-19T17:32:56.000+00:00'

-- COMMAND ----------

restore table demo.delta_lake.companies timestamp as of '2026-07-19T17:32:56.000+00:00'

-- COMMAND ----------

select * from demo.delta_lake.companies;

-- COMMAND ----------

desc history demo.delta_lake.companies;

-- COMMAND ----------

