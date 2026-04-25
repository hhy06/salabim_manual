import salabim as sim
from dataclasses import dataclass

@dataclass 
class Message:
    sender: sim.Component
    receiver: sim.Component
    type: str
    payload: object

def pr(*sth):
    pass
class Receiver(sim.Component):
    def work(self):
        self.hold(2)
    def process(self):
      


print(Message(object(),None,None,None))
