def print_kwargs(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_kwargs(superhero="captain america", power="leadership")
print_kwargs(name= "Rocky", aura= '+999999999', age = 21, power= "Lazer")
