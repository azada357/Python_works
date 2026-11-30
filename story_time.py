from random import choice
print('We are going to hear a story about a dragon!')
name = input("What's the name of the dragon?")
print('Excellent. The dragon name is called '+ name)
size = input("Is the dragob big or small?")
print("It was"+size+ "dragon")
age = input("How old is the dragon?")
print("The dragon is "+ age + " years old")

if int(age) >1000:
    description = 'old'
else:
    description = 'young'
print('the dragon is ' + description)
dragon_thing = ["money", "gold", "gun", "water", "drug"]
friends =["Debela", 'Sacola', "Sawela", "Anabela", "Olivera"]
actions =["meme", "mew", "fight","eat"]
places=["dedawi", "taronta", "locita", "Sersina"]
friend =friends[0]
thing =dragon_thing[3]
action = actions[2]
place = places[3]

print("The friend is" + friend)
print("Its thing is"+ thing)
print("He does"+ action)
print('In ' + place)
story = "Once upon a time, there was a dragon called " + name + ". The dragon was a very " + description + " creature, and it was very " + size + ". It liked nothing better than to " +  action + " " + thing + ". Sadly, the dragon was so great at this that it ran out of " + thing + " to " + action + " in " + place + ". The dragon became very bored. Luckily the dragon had a friend called " + friend + ". " + friend + " knew where the dragon could find lots of " + thing + " and the two of them travelled far away from " + place + " and found a land filled with lots of lovely " + thing + " to " + action + ". " + name + " and " + friend + " lived happily ever, with all the " + thing + " they"
print(story)

