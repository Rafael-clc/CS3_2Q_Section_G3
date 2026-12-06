#Rafael Akiles Rodriguez	
class Watchlist:				
				
    def __init__(self):				
        self.movies = []				
							
    def add(self, movie):				
        self.movies.append(movie)				
								
    def getByTitle(self, title):				
        for movie in self.movies:				
            if movie.title.lower() == title.lower():				
                return movie				
        return None				
						
    def getAll(self):				
        return self.movies				
							
    def removeByTitle(self, title):				
        for movie in self.movies:				
            if movie.title.lower() == title.lower():				
                self.movies.remove(movie)				
                return True				
        return False				
							
    def count(self):				
        return len(self.movies)				
							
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

#Sir, we initially did this on Andretti's device last week, and we did the finalization on our devices this weekend
