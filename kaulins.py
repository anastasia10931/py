import random
liet1=0
liet2=0
for i in range(5):
kaulins=random.randint(1, 6)
liet1= liet1+kaulins
print("1 kaulins:", kaulins)
for i in range(5):
kaulins=random.randint(1, 6)
liet2= liet2+kaulins
print("2 kaulins:", kaulins)
print("1 lietotajs:", liet1)
print("2 lietotajs:", liet2)

