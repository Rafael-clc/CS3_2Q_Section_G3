#Rafael Akiles Rodriguez	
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
