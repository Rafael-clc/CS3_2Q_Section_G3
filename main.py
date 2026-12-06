#Juan Paulo Andretti H. De Leon

from Manlapaz import Movie
from Rodriguez import Watchlist

watchlist = Watchlist()				
				
while True:				
				
    print("\n===== MOVIE WATCHLIST =====")				
    print("1. Add Movie")				
    print("2. Get Movie")				
    print("3. Get All Movies")				
    print("4. Remove Movie")				
    print("5. Count Movies")				
    print("6. Exit")				
				
    choice = input("Enter choice: ")				
				
    if choice == "1":				
				
        print("\nADD MOVIE")				
				
        title = input("Title: ")				
        director = input("Director: ")				
        genre = input("Genre: ")				
        year = input("Year: ")				
        rating = input("Rating: ")				
				
        movie = Movie(title, director, genre, year, rating)				
				
        watchlist.add(movie)				
				
        print("Movie added successfully!")				
				
    elif choice == "2":				
				
        print("\nGET MOVIE")				
				
        title = input("Enter movie title: ")				
				
        movie = watchlist.getByTitle(title)				
				
        if movie:				
            print("\nMovie Found")				
            print(f"Title    : {movie.title}")				
            print(f"Director : {movie.director}")				
            print(f"Genre    : {movie.genre}")				
            print(f"Year     : {movie.year}")				
            print(f"Rating   : {movie.rating}")				
        else:				
            print("Movie not found.")				
				
    elif choice == "3":				
				
        print("\nALL MOVIES")				
				
        movies = watchlist.getAll()				
				
        if len(movies) == 0:				
            print("No movies in watchlist.")				
        else:				
            for movie in movies:				
                print(movie)				
				
    elif choice == "4":				
				
        print("\nREMOVE MOVIE")				
				
        title = input("Enter title to remove: ")				
				
        if watchlist.removeByTitle(title):				
            print("Movie removed successfully!")				
        else:				
            print("Movie not found.")				
				
    elif choice == "5":				
				
        print(f"\nTotal Movies: {watchlist.count()}")				
				
    elif choice == "6":				
				
        print("Program terminated.")				
        break				
				
    else:				
        print("Invalid choice.")				
