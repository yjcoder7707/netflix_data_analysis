import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("netflix_cleaned.csv")

#main dashboard of all charts
fig, axes=plt.subplots(4,2,figsize=(16,20))
fig.patch.set_facecolor("#141414")
for ax in axes.flat:
    ax.set_facecolor("#222222")
    ax.title.set_color("white")
    ax.xaxis.label.set_color("white")
    ax.yaxis.label.set_color("white")
    ax.tick_params(axis="both",colors="white")

for spine in ax.spines.values():
    spine.set_color("#555555")

fig.suptitle("NETFLIX DATA ANALYSIS DASHBOARD",fontsize=15,fontweight="bold")
axes[3,1].axis("off")
plt.subplots_adjust(hspace=0.5,wspace=0.3,top=0.93,bottom=0.07,left=0.08,right=0.95)



#chart1 content type
content_counts=df["type"].value_counts()
axes[0,0].pie(content_counts,labels=content_counts.index,autopct="%1.1f%%",startangle=90)
axes[0,0].set_title("content_type")

#chart2 Top 10 Countries

country_data = df[df["country"] != "Unknown"].copy()
country_data["country"] = country_data["country"].str.split(",")
country_data = country_data.explode("country")
country_data["country"] = country_data["country"].str.strip()
top_countries = country_data["country"].value_counts().head(10)
axes[0, 1].bar(top_countries.index,top_countries.values)
axes[0, 1].set_title("Top 10 Countries")
axes[0, 1].set_xlabel("Countries")
axes[0, 1].set_ylabel("Number of Titles")
axes[0, 1].tick_params(axis="x", rotation=30)

#chart3 top 10 genres

genre_data = df.assign(genre=df["listed_in"].str.split(","))
genre_data = genre_data.explode("genre")
genre_data["genre"] = genre_data["genre"].str.strip()
top_genres = genre_data["genre"].value_counts().head(10)
axes[1, 0].bar(top_genres.index,top_genres.values)
axes[1, 0].set_title("Top 10 Genres on Netflix")
axes[1, 0].set_xlabel("Genres")
axes[1, 0].set_ylabel("Number of Titles")
axes[1, 0].tick_params(axis="x", rotation=30)

#chart4 content by released year

year_data = df["release_year"].value_counts().sort_index()
axes[1, 1].plot(year_data.index,year_data.values,marker="o",markersize=3,linewidth=1)
axes[1, 1].set_title("Netflix Content by Release Year")
axes[1, 1].set_xlabel("Release Year")
axes[1, 1].set_ylabel("Number of Titles")
axes[1, 1].grid(True, alpha=0.3)

#chart5 rating distribution

rating_counts = df["rating"].value_counts()
rating_counts = rating_counts[rating_counts.index != "Unknown"]
axes[2, 0].bar(rating_counts.index,rating_counts.values)
axes[2, 0].set_title("Netflix Content Ratings")
axes[2, 0].set_xlabel("Ratings")
axes[2, 0].set_ylabel("Number of Titles")
axes[2, 0].tick_params(axis="x", rotation=30)

#chart6 movies vs tvshows

year_type = df.groupby(["release_year", "type"]).size().unstack(fill_value=0)
axes[2, 1].plot(year_type.index,year_type["Movie"],label="Movies",linewidth=1.5)
axes[2, 1].plot(year_type.index,year_type["TV Show"],label="TV Shows",linewidth=1.5)
axes[2, 1].set_title("Movies vs TV Shows by Release Year")
axes[2, 1].set_xlabel("Release Year")
axes[2, 1].set_ylabel("Number of Titles")
axes[2, 1].legend()
axes[2, 1].grid(True, alpha=0.3)

#chart7 top 10 directors


director_data = df[df["director"] != "Unknown"].copy()
director_data["director"] = director_data["director"].str.split(",")
director_data = director_data.explode("director")
director_data["director"] = director_data["director"].str.strip()
top_directors = director_data["director"].value_counts().head(10)
axes[3, 0].bar(top_directors.index, top_directors.values)
axes[3, 0].set_title("Top 10 Directors on Netflix")
axes[3, 0].set_xlabel("Directors")
axes[3, 0].set_ylabel("Number of Titles")
axes[3, 0].tick_params(axis="x", rotation=30)
plt.show()