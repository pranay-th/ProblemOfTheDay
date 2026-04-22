reviews = [
  {"movie": "Inception",  "user": "alice", "rating": 9},
  {"movie": "Dune",       "user": "bob",   "rating": 8},
  {"movie": "Inception",  "user": "bob",   "rating": 7},
  {"movie": "Interstellar","user":"alice",  "rating": 10},
  {"movie": "Dune",       "user": "charlie","rating": 9},
  {"movie": "Interstellar","user":"charlie","rating": 8},
]


def group_movie_ratings(reviews):
    grouped={}

    for review in reviews:
        movie=review["movie"]
        rating=review["rating"]

        if movie not in grouped:
            grouped[movie]=[]
        
        grouped[movie].append(rating)

    return grouped
    
def compute_average_rating(grouped):
    avg_ratings = {}

    for movie, ratings in grouped.items():
        avg_ratings[movie] = round(sum(ratings)/len(ratings),1)

    return avg_ratings

def find_top_movie(avg_ratings):
    top_movie=max(avg_ratings,key=avg_ratings.get)
    return top_movie

def get_must_watch(avg_ratings):
    must_watch=[movie for movie,avg in avg_ratings.items() if avg >=8.5]

    return must_watch

def get_best_per_user(reviews):
    best_per_user={}

    for review in reviews:
        user = review["user"]
        movie = review["movie"]
        rating = review["rating"]

        if user not in best_per_user or rating > best_per_user[user]["rating"]:
            best_per_user[user] = {"movie":movie,"rating":rating}

    user_favs={user:data["movie"] for user,data in best_per_user.items()}
    return user_favs
    
if __name__ == "__main__":
    grouped = group_movie_ratings(reviews)
    avg_ratings = compute_average_rating(grouped)
    top_movie = find_top_movie(avg_ratings)
    must_watch = get_must_watch(avg_ratings)
    user_favs = get_best_per_user(reviews)
    print(grouped)
    print(avg_ratings)
    print(top_movie)
    print(must_watch)
    print(user_favs)



