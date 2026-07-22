-- Databricks notebook source
-- MAGIC %fs ls 'abfss://formula1@databrickscourseextdl702.dfs.core.windows.net/landing'

-- COMMAND ----------

CREATE EXTERNAL LOCATION IF NOT EXISTS databricks_course_ext_dl1_formula1
URL 'abfss://formula1@databrickscourseextdl702.dfs.core.windows.net/'
WITH (STORAGE CREDENTIAL`databricks-course-sc`)
COMMENT'EXTERNAL LOCATION FOR FORMULA1 CONTAINER';

-- COMMAND ----------

show catalogs;

-- COMMAND ----------

CREATE CATALOG IF NOT EXISTS formula1
   MANAGED LOCATION 'abfss://formula1@databrickscourseextdl702.dfs.core.windows.net/'
   COMMENT 'main f1 catalog';

-- COMMAND ----------

CREATE SCHEMA IF NOT EXISTS formula1.landing;
CREATE SCHEMA IF NOT EXISTS formula1.bronze
    MANAGED LOCATION 'abfss://formula1@databrickscourseextdl702.dfs.core.windows.net/bronze';
CREATE SCHEMA IF NOT EXISTS formula1.silver
    MANAGED LOCATION 'abfss://formula1@databrickscourseextdl702.dfs.core.windows.net/silver';
CREATE SCHEMA IF NOT EXISTS formula1.gold
    MANAGED LOCATION 'abfss://formula1@databrickscourseextdl702.dfs.core.windows.net/gold';
    
    

-- COMMAND ----------

use catalog formula1;

-- COMMAND ----------

show schemas;

-- COMMAND ----------

CREATE EXTERNAL VOLUME formula1.landing.files 
LOCATION 'abfss://formula1@databrickscourseextdl702.dfs.core.windows.net/landing';