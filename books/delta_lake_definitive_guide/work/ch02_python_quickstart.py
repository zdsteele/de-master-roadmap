# Chapter 2 - "Delta Lake for Python" (the snippet from p.22 of the book, typed as printed)
import pandas as pd
from deltalake.writer import write_deltalake
from deltalake import DeltaTable

df = pd.DataFrame(range(5), columns=["id"])            # Create Pandas DataFrame
write_deltalake("/tmp/deltars_table", df)              # Write Delta Lake table
df = pd.DataFrame(range(6, 11), columns=["id"])        # Generate new data
write_deltalake("/tmp/deltars_table", \
                df, mode="append")                     # Append new data
dt = DeltaTable("/tmp/deltars_table")                  # Read Delta Lake table
print(dt.to_pandas())                                  # Show Delta Lake table (book shows dt.to_pandas() in a shell)
