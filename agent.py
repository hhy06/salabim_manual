import salabim as sim 
from message import Message 


class Agent(sim.Component):
    def __init__(self, message_center=None):
        super().__init__()
        self.message_center = message_center
        self.message_queue = []
        self.state = 'init'
        self.expect_message_criterions=[]
        self.expected_message = None 
        
    def send(self, message):
        receiver = message.receiver #expect to be agent
        
        message.receiver.receive(message)

    def receive(self, message):
        self.message_queue.append(message)
        self.process_messages()

    def process_messages(self):
        for msg in self.message_queue[::-1]:
            for cri in self.expect_message_criterions:
                if cri(msg):
                    self.expected_message = msg
                    self.activate()
                    
            
    
    def state_for(self, state_name, duration):
        self.state = state_name 
        self.hold(duration)
        self.state = None
        
    def expect_message(self, criterion, state_name):
        # expect a message of criterion; activate 
        self.expect_message_criterions.append(criterion)
        self.state=state_name 
        self.passivate()
        print("expected msg arrive:", self.expected_message)
        assert criterion(self.expected_message)
        self.state=None



