
import pyspark

spark = pyspark.SparkContext(appName="maps_and_lazy_evaluation_example")

log_of_songs = [
        "Despacito",
        "Nice for what",
        "No tears left to cry",
        "Despacito",
        "Havana",
        "In my feelings",
        "Nice for what",
        "despacito",
        "All the stars"
]
ps = spark.parallelize(log_of_songs)
def convert_song_to_lowercase(song):
    return song.lower()

print(convert_song_to_lowercase("Havana"))

ps.map(lambda song: song.lower()).foreach(print)
ps.map(lambda x: x.lower()).foreach(print)