import salabim as sim 
from message import Message 



class Agent(sim.Component):
    def pr(self, *stuff):
        print(f"[{self.env.now()}][{self}]", *stuff)
        
    def __init__(self, message_center=None):
        super().__init__()
        self.message_center = message_center
        self.message_queue = []
        self.state = 'init'
        self.expect_message_criterions=[]
        self.expected_message = None 
        
    def send(self, message):
        receiver = message.receiver #expect to be agent
        self.pr(f"sending {message}")
        message.receiver.receive(message)

    def receive(self, message):
        self.message_queue.append(message)
        self.pr(f"receiving {message}")
        self.process_messages()

    def process_messages(self):
        for msg in self.message_queue[::-1]:
            for cri in self.expect_message_criterions:
                if cri(msg):
                    self.expected_message = msg
                    self.expect_message_criterions.remove(cri)
                    self.message_queue.remove(msg)
                    self.activate()
                    
            

    def set_state(self, state_name):
        self.state = state_name 
        self.pr(f"set status = {state_name}")
        
    def unset_state(self):
        state_name = self.state
        self.state = None
        self.pr(f"unset status ({state_name})")
    
    def state_for(self, state_name, duration):
        self.set_state(state_name)
        self.hold(duration)
        self.unset_state()
    
    def expect_message(self, criterion, state_name):
        # expect a message of criterion; activate 
        self.expect_message_criterions.append(criterion)
        self.set_state(state_name)
        
        self.process_messages()
        if criterion in self.expect_message_criterions:
            self.passivate()
        
        self.pr("expected msg arrive:", self.expected_message)
        assert criterion(self.expected_message)

        self.unset_state()


