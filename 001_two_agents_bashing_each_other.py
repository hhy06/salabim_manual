

import salabim as sim

def pr(*sth):
    print(f"{env.now()}", *sth)
    
class Agent(sim.Component):
    def __init__(self):
        super().__init__()
        self.interval = 1
        self.blood =100
        
    def process(self):
        while True:
            self.hold(self.interval)
            self.bash(self.enemy)

    def bash(self, enemy):
        pr(f"{self} bashing {enemy}")
        pr(f"{enemy} blood= {enemy.blood}")
        self.hold(1)
        enemy.blood -= 10
        pr(f"{enemy} blood-> {enemy.blood}")
        

env = sim.Environment()
a = Agent()
a.interval = 3
b = Agent()
b.interval = 4

a.enemy = b
b.enemy = a
env.run(till = 20)
