import json

class Game:
    def __init__(self, title, genre, price, sales):
        self.title = title
        self.genre = genre.lower()
        self.price = price
        self.sales = sales

    def to_dict(self):
        return {
            "title": self.title,
            "genre": self.genre,
            "price": self.price,
            "sales": self.sales
        }

class HashTable:
    def __init__(self):
        self.table = {}

    def insert(self, game):
        if game.genre not in self.table:
            self.table[game.genre] = []
        self.table[game.genre].append(game)

    def search(self, genre):
        return self.table.get(genre.lower(), [])

class BSTNode:
    def __init__(self, game):
        self.game = game
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, game):
        if not self.root:
            self.root = BSTNode(game)
        else:
            self._insert_recursive(self.root, game)

    def _insert_recursive(self, node, game):
        if game.price < node.game.price:
            if node.left is None:
                node.left = BSTNode(game)
            else:
                self._insert_recursive(node.left, game)
        else:
            if node.right is None:
                node.right = BSTNode(game)
            else:
                self._insert_recursive(node.right, game)

    def search_by_max_price(self, max_price):
        results = []
        self._search_recursive(self.root, max_price, results)
        return results

    def _search_recursive(self, node, max_price, results):
        if node is None:
            return
        
        # In-order traversal to get sorted results (optional, but nice)
        self._search_recursive(node.left, max_price, results)
        
        if node.game.price <= max_price:
            results.append(node.game)
        
        # If current node price is already greater than max_price, 
        # no need to go right (assuming standard BST logic, though here we want all <= max_price)
        # Actually, if node.price > max_price, left children might still be valid. 
        # Right children will definitely be > max_price.
        if node.game.price <= max_price:
            self._search_recursive(node.right, max_price, results)

# Initialize Data
hash_table = HashTable()
bst = BST()
all_games = []

def load_data():
    games_data = [
        ("Elden Ring", "rpg", 59.99, 20000000),
        ("Hollow Knight", "indie", 14.99, 3000000),
        ("Cyberpunk 2077", "action", 29.99, 18000000),
        ("Stardew Valley", "indie", 14.99, 20000000),
        ("God of War", "action", 49.99, 19000000),
        ("Civilization VI", "strategy", 5.99, 10000000),
        ("The Witcher 3", "rpg", 39.99, 40000000),
        ("Terraria", "indie", 9.99, 35000000)
    ]

    for title, genre, price, sales in games_data:
        game = Game(title, genre, price, sales)
        hash_table.insert(game)
        bst.insert(game)
        all_games.append(game)

load_data()
