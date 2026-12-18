from pyspark.sql import SparkSession

from utility_functions import enforceschema_df

if __name__ == "__main__":


    spark: SparkSession = SparkSession.builder.master("local[1]").appName("bootcamp.com").getOrCreate()


