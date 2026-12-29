
from pyspark.sql import SparkSession
import random

spark = SparkSession.builder.appName("SentenceGenerator").getOrCreate()
sc = spark.sparkContext

words = ["apple", "banana", "cherry", "date",
         "elderberry", "fig", "grape", "honeydew"]

num_sentences = 1000

sentences = [
    " ".join(random.sample(words, random.randint(1, 6))) + "."
    for _ in range(num_sentences)
]

sentences_rdd = sc.parallelize(sentences)

transformed = sentences_rdd.map(lambda s: s.upper())

output_path = "hdfs:///tmp/week4_output"

transformed.saveAsTextFile(output_path)

spark.stop()
