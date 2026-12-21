from math import sqrt

# sample people rating for movies
people_ratings = {
    "Ramesh": {
        "2001: A Space Odyssey": 4,
        "Sholay": 5,
        "The Dark Knight": 4,
        "Psycho": 3,
        "Satya": 4,
        "Apocalypse Now": 2,
        "Casablanca": 2,
        "The Shawshank Redemption": 1,
        "Forrest Gump": 5,
        "Citizen Kane": 4,
    },
    "Kumar": {
        "Pather Panchali": 3,
        "The Good, the Bad and the Ugly": 2,
        "Apocalypse Now": 4,
        "The Matrix": 4,
        "Sholay": 1,
        "Star Wars: Episode V - The Empire Strikes Back": 5,
        "The Shawshank Redemption": 5,
        "Metropolis": 1
    },
    "Sabina": {
        "The Godfather Part II": 2,
        "2001: A Space Odyssey": 3,
        "The Wizard of Oz": 3,
        "One Flew Over the Cuckoo's Nest": 4,
        "The Lord of the Rings: The Return of the King": 4,
        "The Dark Knight": 4,
    }, 
    "Nisha": {
        "Metropolis": 1,
        "Schindler's List": 2,
        "12 Angry Men": 1,
        "Spirited Away": 4,
        "The Dark Knight": 2,
        "Pather Panchali": 2,
        "The Matrix": 4,
        "Sholay": 3,
        "Lawrence of Arabia": 3,
        "Bicycle Thieves": 2
    }, 
    "Ganesh": {
        "Pulp Fiction": 3,
        "Seven Samurai": 2,
        "Back to the Future": 4,
        "Pather Panchali": 3,
        "The Good, the Bad and the Ugly": 2,
        "Satya": 4
    }, 
    "Kamala": {
        "The Lord of the Rings: The Return of the King": 3,
        "The Godfather": 3,
        "Forrest Gump": 4,
        "Mughal-e-Azam": 2,
        "The Shawshank Redemption": 3,
        "Pather Panchali": 3,
        "Taxi Driver": 1,
        "Back to the Future": 3,
        "Citizen Kane": 4,
        "Satya": 4
    },
    "Rupa": {
        "Lawrence of Arabia": 1
    }
}

# movie list
movie_list = [
    "The Godfather",
    "Citizen Kane",
    "The Shawshank Redemption",
    "Schindler's List",
    "12 Angry Men",
    "Star Wars: Episode V - The Empire Strikes Back",
    "Pulp Fiction",
    "Seven Samurai",
    "Psycho",
    "Mughal-e-Azam",
    "Casablanca",
    "The Godfather Part II",
    "2001: A Space Odyssey",
    "The Lord of the Rings: The Return of the King",
    "The Dark Knight",
    "Satya",
    "Gone with the Wind",
    "Raiders of the Lost Ark",
    "Forrest Gump",
    "Back to the Future",
    "Pather Panchali",
    "The Good, the Bad and the Ugly",
    "Apocalypse Now",
    "Taxi Driver",
    "GoodFellas",
    "Lawrence of Arabia",
    "Spirited Away",
    "Sholay",
    "The Wizard of Oz",
    "One Flew Over the Cuckoo's Nest",
    "Metropolis",
    "The Matrix",
    "Bicycle Thieves"
]

# max and mi rating score
max_rating = 5
min_rating = 1

# function to calculate similarity accross rated movies
def calculateSimilarity(item1, item2, userRating):
    average = {}
    # iterate all and get average
    for (key, ratings) in userRating.items():
        average[key] = (float(sum(ratings.values())) / len(ratings.values()))
    # numerator and denominator for rating score calculation
    num = 0
    dem1 = 0
    dem2 = 0
    # iterate for user who rate both movies
    for (user, ratings) in userRating.items():
        if (item1 in ratings and item2 in ratings):
            # user average 
            # covariance value
            avg = average[user]
            num += (ratings[item1] - avg) * (ratings[item2] - avg)
            # deviation for items 1 and 2
            dem1 += (ratings[item1] - avg) ** 2
            dem2 += (ratings[item2] - avg) ** 2
        # prevent zero division error
        if (dem1 * dem2 == 0):
            return 0
        return num / (sqrt(dem1 * dem2))

# method to build similarity matrix
def similarityMatrix(userRating):
    similarity_matrix = {}
    # iterate over movie list row
    for i in range(0, len(movie_list)):
        band = {}
        # iterate movie list column
        for j in range(0, len(movie_list)):
            if movie_list[i] != movie_list[j]:
                # pass movie rating
                band[movie_list[j]] = calculateSimilarity(movie_list[i], movie_list[j], userRating)
            else:
                band[movie_list[j]] = 1.0
        # save row value
        similarity_matrix[movie_list[i]] = band
    return similarity_matrix

# function to normalize rating scores
def normalize(rating):
    # map to (-1, 1)
    num = 2 * (rating - min_rating) - (max_rating - min_rating)
    den = (max_rating - min_rating)
    return num / den

# function to denormalize rating 
def denormalize(rating):
    # map (-1, 1) to (min, max)
    return (((rating + 1) * (max_rating - min_rating)) / 2) + min_rating

# function to make predictions
def makePrediction(username, movie):
    # normalized ratings
    num = 0
    # absolute similarities
    den = 0
    # iterate over rated movies
    for band, rating in people_ratings[username].items():
        # normalized rating
        num += sim_mtx[band][movie] * normalize(rating)
        # similarity weight
        den += abs(sim_mtx[band][movie])
    # similarity scores are 0
    if (den == 0):
        return 0
    return denormalize(num / den)

# function to make recommendations
def makeRecommendation(username, userRating):
    # movies to recommend to user
    recommend_list = []
    # iterate over all movies
    for movie in movie_list:
        # predict unseen movies
        if (movie not in userRating[username].keys()):
            # recommendation filter
            if (makePrediction(username, movie) >= 3.5):
                # append to recommendation list
                recommend_list.append(movie)
    return recommend_list

# call for similarity matrix
sim_mtx = similarityMatrix(people_ratings)

# recommendation test
print("Movie Recommendation for Rupa: ")
print(makeRecommendation("Rupa", people_ratings))

print("Movie Recommendation for Ganesh: ")
print(makeRecommendation("Ganesh", people_ratings))