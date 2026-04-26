import random

import salabim as sim
from message import Message
from agent import Agent


def get_token():
    return random.randint(0, 9999999999)


# typical example: generator/worker
class Generator(Agent):
    def __repr__(self):
        return "Gen"
        
    def process(self):
        while True:
            t1 = random.randint(10, 20)
            self.state_for("generating", t1)

            msg = Message(
                sender=self,
                receiver=self.worker,
                title="come_request",
                token=get_token(),
                payload=None,
            )

            self.worker.send(msg)

            self.expect_message(
                lambda repl: repl.token == msg.token and repl.title == "arrival",
                "wait_for_agv_arrival",
            )

            msg = Message(
                sender=self,
                receiver=self.worker,
                title = "pick_up_request",
                token=get_token(),
                payload=None,
            )
            self.worker.send(msg)  # send the msg and start "serving_..."
            self.expect_message(
                lambda repl: repl.token == msg.token and repl.title == "pick_up_finished",
                "serving_picking_up",
            )

            t2 = random.randint(10, 20)
            self.state_for("cleaning_up", t2)


class Worker(Agent):
    def __repr__(self):
        return "Worker"
        
    def process(self):
        while True:
            self.expect_message(
                lambda msg: msg.title == "come_request", 
                "waiting_for_work"
            )

            self.pr(f"starting message: {self.expected_message}")

            # go to the place
            travel_time = random.randint(10, 20)
            self.state_for("travelling", duration = travel_time)

            repl = Message(
                sender=self,
                receiver=self.expected_message.sender,
                title="arrival",
                token=self.expected_message.token,
                payload=None,
            )
            self.send(repl)

            self.expect_message(
                lambda msg: msg.title == "pick_up_request", 
                "waiting_for_pickup_work"
            )

            t = random.randint(20, 30)
            self.state_for("picking_up", t)

            repl = Message(
                sender=self,
                receiver=self.expected_message.sender,
                title = "pick_up_finished",
                token=self.expected_message.token,
                payload=None,
            )
            self.send(repl)


env = sim.Environment()
worker = Worker()
generator = Generator()
generator.worker = worker 
env.run(till=5000)
