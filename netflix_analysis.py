#NETFLIX DATA ANALYSIS PROJECT

import pandas as pd
import matplotlib.pyplot as plt

#1.data reading

df=pd.read_csv("netflix_titles.csv")

#print("first 5 records:")
#print(df.head())

#print("\n dataset shape:")
#print(df.columns)

#print("\nstatistical summary:")
#print(df.describe(include="all"))

#2.data cleaning

#print("\nmissing values:")
#print(df.isnull().sum())

#missing_percent=(df.isnull().sum())/len(df)*100
#print("\nmissing value percent:")
#print(missing_percent.round(2))

#print("duplicated rows:",df.duplicated().sum())
#print("duplicate ids:",df["show_id"].duplicated().sum())
#df=df.drop_duplicates(subset="show_id")
#df["director"]=df["director"].fillna("unknown")
#df["cast"]=df["cast"].fillna("unknown")
#df["country"]=df["country"].fillna("unknown")

#text_columns=df.select_dtypes(include="object").columns
#for col in text_columns:
    #df[col]=df[col].str.strip()

#df["date_added"]=pd.to_datetime(df["date_added"],errors="coerce")
#print(df["date_added"].dtype)

#print("\nmissing values after cleaning:")
#print(df.isnull().sum())

#print("\nduplicates after cleaning:")
#print(df.duplicated().sum())

#print("\ncleaned dataset:")
#print(df.head())

#print("\ndataset info:")
#df.info()

#3 matplotlib visualization
content_counts=df["type"].value_counts()

#pie chart 1
#plt.figure(figsize=(7,7))
#plt.pie(content_counts,labels=content_counts.index,autopct="%1.1f%%",startangle=90)
#plt.title("netflix movies VS tv shows")
#plt.axis("equal")
#plt.savefig("charts1_content_type_pie.png",dpi=300)
#plt.show()

country_data=df[df["country"]!="Unknown"]
country_data=country_data.assign(country=country_data["country"].str.split(","))
country_data=country_data.explode("country")
country_data["country"]=country_data["country"].str.strip()
top_countries=country_data["country"].value_counts().head(10)

#bar chart 2
#plt.figure(figsize=(10,6))
#plt.bar(top_countries.index,top_countries.values)
#plt.title("top 10 countries by netflix content")
#plt.xlabel("countries")
#plt.ylabel("number of titles")
#plt.xticks(rotation=45,ha="right")
#plt.savefig("charts2_top_10_countries.png",dpi=300)
#plt.show()

genre_data=df.assign(genre=df["listed_in"].str.split(","))
genre_data=genre_data.explode("genre")
genre_data["genre"]=genre_data["genre"].str.strip()
top_genres=genre_data["genre"].value_counts().head(10)

#bar chart 3
#plt.figure(figsize=(10,6))
#plt.bar(top_genres.index,top_genres.values)
#plt.title("top 10 genres on netflix")
#plt.xlabel("genres")
#plt.ylabel("number of titles")
#plt.xticks(rotation=45,ha="right")
#plt.tight_layout()
#plt.savefig("charts3_top_10_genres.png",dpi=300)
#plt.show()

year_data=df["release_year"].value_counts().sort_index()

#line graph 4
#plt.figure(figsize=(12,6))
#plt.plot(year_data.index,year_data.values,marker="o",linestyle="-")
#plt.title("netflix content by release year")
#plt.xlabel("release year")
#plt.ylabel("number of titles")
#plt.grid(True)
#plt.tight_layout()
#plt.savefig("charts4_content_by_release_year.png",dpi=300)
#plt.show()

rating_counts=df["rating"].value_counts()
rating_counts=rating_counts[rating_counts.index!="Unknown"]

#bar graph 5
#plt.figure(figsize=(10,6))
#plt.bar(rating_counts.index,rating_counts.values)
#plt.title("distribution of netflix content ratings")
#plt.xlabel("ratings")
#plt.ylabel("number of titles")
#plt.xticks(rotation=45)
#plt.tight_layout()
#plt.savefig("charts5_ratings_distribution.png",dpi=300)
#plt.show()

year_type=df.groupby(["release_year","type"]).size().unstack(fill_value=0)

#line graph 6
#plt.figure(figsize=(12,6))
#plt.plot(year_type.index,year_type["Movie"],label="Movies",marker="o")
#plt.plot(year_type.index,year_type["TV Show"],label="TV Shows",marker="o")
#plt.title("Movies VS TV Shows released over the years")
#plt.xlabel("released year")
#plt.ylabel("number of titles")
#plt.legend()
#plt.grid(True,alpha=0.3)
#plt.tight_layout()
#plt.savefig("charts6_movies_VS_tvshows_yearly.png",dpi=300)
#plt.show()

director_data=df[df["director"]!="Unknown"].copy()
director_data=director_data.assign(director=director_data["director"].str.split(","))
director_data=director_data.explode("director")
director_data["director"]=director_data["director"].str.strip()
top_directors=director_data["director"].value_counts().head(10)

#bar chart 7
plt.figure(figsize=(10,6))
plt.bar(top_directors.index,top_directors.values)
plt.title("Top 10 directors on netflix")
plt.xlabel("directors")
plt.ylabel("number of titles")
plt.xticks(rotation=45,ha="right")
plt.tight_layout()
plt.savefig("charts7_top_10_directors.png",dpi=300)
plt.show()