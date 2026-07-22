-- Databricks notebook source
-- MAGIC %fs ls 'abfss://demo@databrickscourseextdl702.dfs.core.windows.net/'

-- COMMAND ----------

CREATE EXTERNAL LOCATION IF NOT EXISTS databricks_course_ext_dl1_demo
URL 'abfss://demo@databrickscourseextdl702.dfs.core.windows.net/'
WITH (STORAGE CREDENTIAL`databricks-course-sc`)
COMMENT'EXTERNAL LOCATION FOR DEMO CONTAINER';
