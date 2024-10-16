import pandas as pd
from rdflib import *
from rdflib.namespace import *

# Load CSV data
movies_df = pd.read_csv('CSV/oscars_all.csv')

# Initialize RDF graph
g = Graph()

# Define namespaces
EX = Namespace("http://example.org/movie/")
DBO = Namespace("http://dbpedia.org/ontology/")
DBPEDIA = Namespace("http://dbpedia.org/resource/")

g.bind("ex", EX)
g.bind("dbo", DBO)

# Function to process list-like strings
def convert_string_to_list(cell):
    cell = cell.strip("[]")  # Remove the square brackets
    return [item.strip().strip("'") for item in cell.split("/") if item]

# Function to create URIs
def create_uri(base, value):
    return URIRef(DBPEDIA + value.replace(" ", "_"))

# Process each row in the movies DataFrame
for index, row in movies_df.iterrows():
    # Create URIs for movie and director
    movie_uri = create_uri(DBPEDIA, row['Movie_Title'])
    director_uri = create_uri(DBPEDIA, row['Director'])

    # Add movie details
    g.add((movie_uri, RDF.type, DBO.Movie))
    g.add((movie_uri, DBO.title, Literal(row['Movie_Title'])))
    g.add((movie_uri, EX.releaseYear, Literal(row['Year'], datatype=XSD.integer)))
    g.add((movie_uri, EX.oscarsYear, Literal(row['Oscars_Year'])))
    genres = convert_string_to_list(Literal(row['Genre']))
    for genre in genres:
        g.add((movie_uri, DBO.genre, Literal(genre)))
    if pd.notnull(row['Theme']):
           g.add((movie_uri, DBO.type, Literal(row['Theme'])))
    g.add((movie_uri, EX.winner, Literal(row['Winner'])))
    g.add((movie_uri, DBO.director, director_uri))
    g.add((movie_uri, DBO.country, Literal(row['Country'])))
    g.add((movie_uri, DBO.abstract, Literal(row['Summary'])))
    g.add((movie_uri, EX.award, Literal(row['Award'])))
    if pd.notnull(row['EbertRating']):
        g.add((movie_uri, EX.imdbScore, Literal(row['EbertRating'], datatype=XSD.float)))
    if pd.notnull(row['RottenTomatoes']):
        g.add((movie_uri, EX.tmdbScore, Literal(row['RottenTomatoes'], datatype=XSD.float)))

    # Add director details
    g.add((director_uri, RDF.type, DBO.Person))
    g.add((director_uri, DBO.name, Literal(row['Director'])))
    g.add((director_uri, EX.gender, Literal(row['Director_S'])))

# Save RDF to file
g.serialize("oscars.ttl", format="turtle")

print("RDF data saved to 'oscars.ttl'")