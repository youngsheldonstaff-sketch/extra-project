
capitals = {
    "France": "Paris",
    "Japan": "Tokyo",
    "Brazil": "Brasilia",
    "Canada": "Ottawa",
    "Egypt": "Cairo"
}


def get_capital(name):
    return capitals[name]


country = input("Enter country: ")
print(get_capital(country))