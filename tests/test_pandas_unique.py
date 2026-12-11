import pandas as pd
from pathlib import Path

FILE_PATH = "/home/mikolaj/REPOSITORIES/introduction-to-programming-course/labs/student/Lab08/data/saf_trace.csv"

trace = pd.read_csv(FILE_PATH)
trace["vertex_index"].unique()

print(trace["segment_id"])