# Spotify Music Trend Analysis

This project analyzes Spotify’s most streamed songs to explore **music trends, popularity, and artist insights** using Python and Pandas.  
It provides data cleaning, exploratory data analysis (EDA), and visualizations of the most popular songs.



## Project Overview
- Dataset: Top streamed songs on Spotify (Artist, Title, Total Streams, Daily Streams)
- Tools: Python, Pandas, Matplotlib, Seaborn
- Goals:
  - Identify the most streamed songs and artists
  - Compare total vs. daily streams
  - Visualize popularity trends



## Technologies Used
- **Python 3**
- **Pandas** (data processing)
- **Matplotlib / Seaborn** (visualization)
- **scikit-learn** (normalization)



## How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com/aysenrctn/spotify-trends-analysis.git
   cd spotify-trends-analysis
   ```

2. Install dependencies:
   ```bash
   pip install pandas numpy scikit-learn matplotlib seaborn
   ```

3. Run the analysis and show the charts:
   ```bash
   python visualization.py
   ```


## Popularity Metrics
- **Custom Popularity Score (0-100):** total and daily streams are min-max normalized, then combined with weights of 2/3 and 1/3.
- **Popularity Efficiency:** popularity score divided by total streams. It highlights songs with high daily streams relative to their total.
- **Artist popularity:** the average score of the artist's songs in the dataset, so artists with a single hit can rank high.


## Example Visualization

-**Top 10 Artists by Total Streams**

    ![Total Streams](figures/top10_artists_by_total_streams.png)

-**Popularity Efficiency**

    ![Popularity Efficiency](figures/popularity_efficiency.png)

-**Most Streamed Song**

    ![Most Streamed Song](figures/most_streamed_song.png)

-**Feature Correlation Heatmap**

    ![Feature Correlation Heatmap](figures/feature_correlation_heatmap.png)

-**Custom Popularity Score**

    ![Custom Popularity Score](figures/custom_popularity_score.png)



## Author

**Ayşe Nur Çetin**  
. Computer Engineering Student | Data Science & AI Enthusiast  
. [LinkedIn](https://www.linkedin.com/in/ayşe-nur-çetin-9577782aa)  
. aysenrctnn@gmail.com





