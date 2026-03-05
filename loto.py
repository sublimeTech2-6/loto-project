# my first mini loto project

import random as rand
game=["car","biro","iphone","facecap","nothing"]
bias=[0,9,2,21,10]
game=rand.choices(game,weights=bias,k=1)


print(game)


