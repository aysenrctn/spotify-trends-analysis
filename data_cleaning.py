import pandas as pd

# Read the CSV file
df=pd.read_csv("Spotify most streamed.csv")
print(df.head(10))

#Print number of missing data
print("\nThe number of missing values:")
print(df.isnull().sum())

# Remove commas in 'Daily', convert errors to NaN, fill NaN with 0, and convert to int64
# (int64 is needed: the most streamed songs exceed the 32-bit limit of about 2.1 billion)
df['Daily'] = pd.to_numeric(df['Daily'].str.replace(",", ""), errors='coerce').fillna(0).astype('int64')

# Do the same for 'Streams'
df['Streams'] = pd.to_numeric(df['Streams'].str.replace(",", ""), errors='coerce').fillna(0).astype('int64')

# Split 'Artist and Title' column into artist and title
split_cols = df['Artist and Title'].str.split(" - ", n=1, expand=True)

# If only artist exists, set title as 'Unknown'
df['Artist'] = split_cols[0]
df['Title'] = split_cols[1].fillna("Unknown")

# Drop the original 'Artist and Title' column
df = df.drop(columns=['Artist and Title'])

# Sort songs by total streams descending
sorted_by_streams = df.sort_values('Streams', ascending=False)

# Sort songs by daily streams descending
sorted_by_daily = df.sort_values('Daily', ascending=False)

#Remove unnecessary columns if it exists
if "Unnamed: 0" in df.columns:
    df = df.drop(columns=["Unnamed: 0"])

# Print top 5 songs by total streams
print("\nTop 5 songs by total streams:")
print(sorted_by_streams[['Artist', 'Title', 'Streams']].head(5))

# Print top 5 songs by daily streams
print("\nTop 5 songs by daily streams:")
print(sorted_by_daily[['Artist', 'Title', 'Daily']].head(5))

# Calculate average streaming by artist
print(df.groupby("Artist")[["Streams", "Daily"]].mean())

# Print column names for checking
print(df.columns)
# Result: There is no 'Popularity' column yet

# Normalize the data using MinMaxScaler
from sklearn.preprocessing import MinMaxScaler

scaler = MinMaxScaler()

# Normalize selected columns and store in new columns
df[['Streams_norm', 'Daily_norm']] = scaler.fit_transform(df[['Streams', 'Daily']])

# We are calculating the popularity score.
# We use the total and daily stream counts for this.
# Total streams weigh twice as much as daily streams (2/3 and 1/3).
# This helps us find out which songs are the most popular.
df['Popularity'] = (df['Streams_norm'] * 2 + df['Daily_norm']) / 3 * 100

# Print first 10 artists and their popularity scores
print(df[['Artist', 'Popularity']].head(10))

# Print popularity statistics
print(df['Popularity'].describe())

# Save the enriched data to a new CSV file
df.to_csv("spotify_enriched.csv", index=False)
