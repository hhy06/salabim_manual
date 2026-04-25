import salabim as sim 
import message 


class Agent(sim.Component):
    def __init__(self, message_center=None):
        super().__init__()
        self.message_center = message_center
        self.message_queue = []
        
    def send(self, message):
        receiver = message.receiver #expect to be agent
        
        message.receiver.receive(message)

    def receive(self, message):
        self.message_queue.apend(message)
        
    def expect(self, criterion):
        # expect a message of criterion; activate 
        self.activate_when(





