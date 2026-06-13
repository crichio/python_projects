class family:
    def __init__(self, name, role, age, hobby):
        self.name = name
        self.role = role
        self.age = age
        self.hobby = hobby

    def aboutMe(self):

        print(f"""Hey! It's me, {self.name}, your favorite {self.role}! 
        I am {self.age} years young and I'm feeling good! My favorite thing to do is {self.hobby}!""")


christian = family("Christian", "son & brother", "27", "read")
faith = family("Faith", "daughter & sister", "29", "shop")
dad = family("Chuck", "Dad & husband", "60", "surf")
mom = family("Loretta", "mom & wife", "60", "play tennis")
cameron = family("Cameron", "son & brother", "21", "run")
rex = family("Rex", "dog", "6", "shit")

people = {
    "christian": christian,
    "dad": dad,
    "mom": mom,
    "faith": faith,
    "rex": rex,
    "cameron": cameron,
}

first_time = True

while True:

    if first_time:
        prompt = """Welcome to the Ricciardi family! 
    Who do you want to learn more about? 
    mom, dad, christian, faith, cameron, or rex? """

        first_time = False

    else:
        prompt = f"""{person.name} is a pretty awesome {person.role}! 
    Who do you want to learn about next? mom, dad, christian, faith, cameron, or rex """
    
    answer = input(prompt).strip().lower()

    if answer == "quit":
        break

    person = people.get(answer)
    if person is None:
        print("There not in the Ricciardi family. Try again.")
        continue

    person.aboutMe()









