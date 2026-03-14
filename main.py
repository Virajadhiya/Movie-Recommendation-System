from movies_data import movies

from enum import Enum

class Color(Enum):
    RED = 0
    BLACK = 1

class MovieNode:
    def __init__(self, name, popularity, rating, genre, language):
        self.name = name
        self.popularity = popularity
        self.rating = rating
        self.genre = genre
        self.language = language

        self.color = Color.RED
        self.parent = None
        self.left = None
        self.right = None

class RedBlackTree:
    def __init__(self):
        self.NULL = MovieNode(None, 0, 0, None, None)
        self.NULL.color = Color.BLACK
        self.root = self.NULL

    def left_rotate(self, x):
        y = x.right
        x.right = y.left
        if y.left != self.NULL:
            y.left.parent = x
        y.parent = x.parent
        if x.parent is None:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        y.left = x
        x.parent = y

    def right_rotate(self, x):
        y = x.left
        x.left = y.right
        if y.right != self.NULL:
            y.right.parent = x
        y.parent = x.parent
        if x.parent is None:
            self.root = y
        elif x == x.parent.right:
            x.parent.right = y
        else:
            x.parent.left = y
        y.right = x
        x.parent = y

    def insert(self, name, popularity, rating, genre, language):
        node = MovieNode(name, popularity, rating, genre, language)
        node.left = self.NULL
        node.right = self.NULL

        parent = None
        current = self.root
        while current != self.NULL:
            parent = current
            if (rating, popularity) > (current.rating, current.popularity):
                current = current.left
            else:
                current = current.right
        node.parent = parent
        if parent is None:
            self.root = node
        elif (rating, popularity) > (parent.rating, parent.popularity):
            parent.left = node
        else:
            parent.right = node
        node.color = Color.RED
        self.fix_insert(node)

    def fix_insert(self, k):
        while k.parent and k.parent.color == Color.RED:
            if k.parent == k.parent.parent.left:
                u = k.parent.parent.right
                if u.color == Color.RED:
                    k.parent.color = Color.BLACK
                    u.color = Color.BLACK
                    k.parent.parent.color = Color.RED
                    k = k.parent.parent
                else:
                    if k == k.parent.right:
                        k = k.parent
                        self.left_rotate(k)
                    k.parent.color = Color.BLACK
                    k.parent.parent.color = Color.RED
                    self.right_rotate(k.parent.parent)
            else:
                u = k.parent.parent.left
                if u.color == Color.RED:
                    k.parent.color = Color.BLACK
                    u.color = Color.BLACK
                    k.parent.parent.color = Color.RED
                    k = k.parent.parent
                else:
                    if k == k.parent.left:
                        k = k.parent
                        self.right_rotate(k)
                    k.parent.color = Color.BLACK
                    k.parent.parent.color = Color.RED
                    self.left_rotate(k.parent.parent)
        self.root.color = Color.BLACK

    def inorder(self, node=None, action=lambda m: None):
        if node is None:
            node = self.root
        if node == self.NULL:
            return
        self.inorder(node.left, action)
        action(node)
        self.inorder(node.right, action)

    def search_by_name(self, name):
        result = []

        def check(m):
            if m.name and m.name.lower() == name.lower():
                result.append(m)

        self.inorder(action=check)
        return result[0] if result else None

    def filter_movies(self, genre=None, min_rating=0, min_popularity=0, language=None):
        result = []

        def check(m):
            if ((genre is None or m.genre.lower() == genre.lower()) and
                (language is None or m.language.lower() == language.lower()) and
                m.rating >= min_rating and
                m.popularity >= min_popularity):
                result.append(m)

        self.inorder(action=check)
        return result

    def top_n(self, n=5):
        movies = []
        self.inorder(action=lambda m: movies.append(m))
        return movies[:n]


tree = RedBlackTree()

def add_movie():
    name = input("Name: ")
    genre = input("Genre: ")
    language = input("Language: ")
    rating = float(input("Rating (0-10): "))
    popularity = int(input("Popularity score: "))
    tree.insert(name, popularity, rating, genre, language)
    movies.append((name, popularity, rating, genre, language))
    print("Movie added.\n")

def search_movie():
    name = input("Enter movie name: ")
    m = tree.search_by_name(name)
    if m:
        print(f"Found: {m.name} | Rating: {m.rating} | Popularity: {m.popularity} | Genre: {m.genre} | Lang: {m.language}")
    else:
        print("Movie not found.")

def filter_movies():
    genre = input("Genre (or leave blank): ") or None
    language = input("Language (or leave blank): ") or None
    min_rating = float(input("Minimum rating: ") or 0)
    min_popularity = int(input("Minimum popularity: ") or 0)
    res = tree.filter_movies(genre, min_rating, min_popularity, language)
    print("\nFiltered Movies:")
    for m in res:
        print(f"- {m.name} | Rating:{m.rating} | Pop:{m.popularity} | {m.genre} | {m.language}")

def show_top():
    n = int(input("How many top movies?: "))
    print("\nTop Movies:")
    for m in tree.top_n(n):
        print(f"- {m.name} | Rating:{m.rating} | Pop:{m.popularity} | {m.genre} | {m.language}")


def menu():
    while True:
        print("\n==== Movie System ====")
        print("1. Add Movie")
        print("2. Search Movie by Name")
        print("3. Filter Movies")
        print("4. Show Top N Movies")
        print("5. Exit")
        choice = input("Choose option: ")

        match choice:
            case "1":
                add_movie()
            case "2":
                search_movie()
            case "3":
                filter_movies()
            case "4":
                show_top()
            case "5":
                print("Goodbye!")
                break
            case _:
                print("Invalid choice.")

if __name__ == "__main__":
    
    for name, pop, rating, genre, lang in movies:
        tree.insert(name, pop, rating, genre, lang)
    menu()
