class User:
    def __init__(self, user_id, name, email):
        self.id = user_id
        self.name = name
        self.email = email
        self.followers = 0
        self.following = 0
        print("User is being created...")

    def follow(self, user):
        user.followers += 1
        self.following += 1

user_1 = User("01", "Daniel", "grrddn@hotmail.com")
user_2 = User("02" , "John", "johnwicked@wicked.com")

user_1.follow(user_2)
print(user_1.followers)
print(user_1.following)

print(user_2.followers)
print(user_2.following)