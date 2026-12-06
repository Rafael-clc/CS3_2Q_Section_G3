#Lorenzo Karl Manlapaz

class Movie:				
				
    def __init__(self, title, director, genre, year, rating):				
        self.title = title				
        self.director = director				
        self.genre = genre				
        self.year = year				
        self.rating = rating				
				
    def __str__(self):				
        return f"{self.title} - {self.director}"				
