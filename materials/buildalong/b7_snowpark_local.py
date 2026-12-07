"""Builder session 7, run locally: a Snowpark Python DataFrame in the local testing framework.
Session.builder.config("local_testing", True) is Snowflake's documented emulator; nothing here touches an
account. The REVIEWS rows are constructed Quillbank Outfitters product reviews."""
import snowflake.snowpark as sp
from snowflake.snowpark import Session
from snowflake.snowpark.functions import col, avg, count

print("snowflake-snowpark-python", sp.__version__)
session = Session.builder.config("local_testing", True).create()
reviews = session.create_dataframe(
    [["TENT-R2", 5, "Pitched in four minutes in the rain."],
     ["TENT-R2", 4, "Roomy, a little heavy."],
     ["BOOT-TL", 2, "Soles wore through by month two."],
     ["BOOT-TL", 3, "Comfortable, runs small."],
     ["STAKE-AL", 5, "Light and they do not bend."]],
    schema=["SKU", "STARS", "BODY"])
# Lazy: nothing runs until an action such as show() or collect().
summary = (reviews.filter(col("STARS") >= 1)
           .group_by("SKU")
           .agg(avg("STARS").alias("AVG_STARS"), count("BODY").alias("N_REVIEWS"))
           .sort(col("AVG_STARS")))
for row in summary.collect():
    print(row["SKU"], round(float(row["AVG_STARS"]), 2), row["N_REVIEWS"])
low = summary.filter(col("AVG_STARS") < 3).select("SKU").collect()
print("needs attention:", [r["SKU"] for r in low])
session.close()
