# Databricks notebook source
env='dev'

# COMMAND ----------

import os
import platform

def print_env_info():
    print(f"Python Version:{platform.python_version()}")
    runtime_version=os.environ.get("Databricks_runtime_version","unknown")
    print(f"Databricks Runtime Version:{runtime_version}")
