class InvalidAgeException(Exception):
    def __str__(self):
        return 'Exception : Your Age is < 18 Except '
    

class InvalidBalException(Exception):
    def __str__(self):
        return 'Exception : Your acc Balance is < 1000'
