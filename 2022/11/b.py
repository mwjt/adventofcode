class Monkey:
    test = 1
    operation = '+0'
    ifTrue = 0
    ifFalse = 0
    activity = 0

    def __init__(self):
        self.items = []

monkeys = []
monkey = None

with open("input.txt", 'r') as file:
    for line_number, line in enumerate(file, 1):
        line = line.strip()                
        if line:
            values = line.split(":")
            type = values[0][:4]
            if type == "Monk":
                if monkey is not None:
                    monkeys.append(monkey)
                monkey = Monkey()
            elif type == "Star":
                for item in values[1].split(","):
                    monkey.items.append(int(item))
            elif type == "Oper":
                monkey.operation = values[1].split("=")[1].replace('old','').replace(' ','')
            elif type == "Test":
                monkey.test = int(values[1].replace('divisible by ',''))
            elif type == "If t":
                monkey.ifTrue = int(values[1].replace('throw to monkey ',''))
            elif type == "If f":
                monkey.ifFalse = int(values[1].replace('throw to monkey ',''))
    if monkey is not None:
        monkeys.append(monkey)
        monkey = None 

moddiv = 1
for m in monkeys:
    moddiv *= m.test

for i in range(10000):
    for m in monkeys:
        for item in m.items:
            m.activity += 1
            value = item
            if m.operation == '*':
                value *= item
            else:
                if m.operation[:1] == '*':
                    value *= int(m.operation[1:])
                elif m.operation[:1] == '+':
                    value += int(m.operation[1:])
            if value % m.test:
                monkeys[m.ifFalse].items.append(value % moddiv)
            else:
                monkeys[m.ifTrue].items.append(value % moddiv)
        m.items = []

top1 = 0
top2 = 0
for m in monkeys:
    if m.activity >= top1:
        top2 = top1
        top1 = m.activity
    elif m.activity >= top2:
        top2 = m.activity

print(top1 * top2)