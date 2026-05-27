from pyspark.sql import SparkSession

FILE_PATH = "data/"



# Create a SparkSession
spark = (SparkSession.builder
         .appName("testing-pySpark")
         .config(
            "spark.jars.packages",
            "org.apache.hadoop:hadoop-aws:3.4.0,"
            "software.amazon.awssdk:bundle:2.29.52,"
            "software.amazon.awssdk:url-connection-client:2.29.52"
        )
         .config("spark.hadoop.fs.s3a.endpoint", "http://localhost:9000")
         .config("spark.hadoop.fs.s3a.access.key", "admin")
         .config("spark.hadoop.fs.s3a.secret.key", "admin123")
         .config("spark.hadoop.fs.s3a.path.style.access", "true")
         .config("spark.hadoop.fs.s3a.connection.ssl.enabled", "false")
         .config("spark.hadoop.fs.s3a.impl", "org.apache.hadoop.fs.s3a.S3AFileSystem")
         .getOrCreate()
         )


def get_data(prefix_name,year, month, FILE_PATH):
    file_name = f"{prefix_name}_{year:04d}-{month:02d}.parquet"
    file_path = FILE_PATH + file_name
    df = spark.read.parquet(file_path)
    return df

def write_minio(df, bucket_name, file_name):
    df.write.format("parquet").save(f"s3a://{bucket_name}/{file_name}")

    # Alternative with partitioning (if needed)
    
    # (df
    #  .write
    #  .mode("overwrite")
    #  .format("parquet")
    #  .partitionBy("year", "month")
    #  .save(f"s3a://{bucket_name}/{file_name}")
    #  )


if __name__ == "__main__":
    prefix_name = "yellow_tripdata"
    year = 2025
    month = 1
    bucket_name = "raw"
    df = get_data(prefix_name, year, month, FILE_PATH)

    write_minio(df, bucket_name, f"{prefix_name}_{year:04d}-{month:02d}.parquet")
    # Adicionei no databricks como teste

