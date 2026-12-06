#Juan Paulo Andretti H. De Leon
class Movie:					
					
    def __init__(self, title, director, genre, year, rating):					
        self.title = title					
        self.director = director					
        self.genre = genre					
        self.year = year					
        self.rating = rating					
					
    def __str__(self):					
        return f"{self.title} - {self.director}"					
class Watchlist:				
				
    def __init__(self):				
        self.movies = []				
				
    # Add movie				
    def add(self, movie):				
        self.movies.append(movie)				
				
    # Get movie by title				
    def getByTitle(self, title):				
        for movie in self.movies:				
            if movie.title.lower() == title.lower():				
                return movie				
        return None				
				
    # Return all movies				
    def getAll(self):				
        return self.movies				
				
    # Remove movie by title				
    def removeByTitle(self, title):				
        for movie in self.movies:				
            if movie.title.lower() == title.lower():				
                self.movies.remove(movie)				
                return True				
        return False				
				
    # Count movies				
    def count(self):				
        return len(self.movies)				
				
    # Extra function				
    def displayDetails(self):				
        if len(self.movies) == 0:				
            print("Watchlist is empty.")				
        else:				
            for movie in self.movies:				
                print("--------------------")				
                print(f"Title    : {movie.title}")				
                print(f"Director : {movie.director}")				
                print(f"Genre    : {movie.genre}")				
                print(f"Year     : {movie.year}")				
                print(f"Rating   : {movie.rating}")				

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
