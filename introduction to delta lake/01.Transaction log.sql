-- Databricks notebook source

create catalog if not exists demo
managed location 'abfss://demo@databrickscourseextdl702.dfs.core.windows.net/'

-- COMMAND ----------

create schema if not exists demo.delta_lake
managed location 'abfss://demo@databrickscourseextdl702.dfs.core.windows.net/delta_lake'

-- COMMAND ----------

create table if not exists demo.delta_lake.companies
(
    company_name STRING,
    founded_date Date,
    country STRING
)
using delta;


-- COMMAND ----------

desc extended demo.delta_lake.companies;

-- COMMAND ----------

insert into demo.delta_lake.companies values('Apple', '1976-04-01', 'USA')

-- COMMAND ----------

select * from demo.delta_lake.companies

-- COMMAND ----------

insert into demo.delta_lake.companies values('Microsoft', '1975-04-01', 'USA'),('Google', '1998-08-01', 'USA')
,('Amazon', '1994-05-01', 'USA')

-- COMMAND ----------

select * from demo.delta_lake.companies

-- COMMAND ----------

