import salabim as sim

def pr(*stuff):
    print(f"env.now()", *stuff)
    
class Planner(sim.Component):
    def __init__(self):
        super().__init__()
        self.workloads = []

    def remove_job(self, x):    
        pr(f"{self} remove job = {x}")
        try:
            self.workloads.remove(x)
        except:
            print(f"{self} try to remove {x} from {self.workloads}")
            assert False 
        
        self.activate()
        
    def process(self):
        ct = 0
        while True:
            # generate workload 
            self.hold(3)
            ct += 1 
            self.workloads.append(ct)
            # ask to come
            executor.get_job(ct)
    
            self.passivate()
            # when awaken, it must be the load is lifted
            assert self.workloads == [] 

class Executor(sim.Component):
    def __init__(self):
        super().__init__()
        self.worklist = []

    def get_job(self, job_no):
        self.worklist.append(job_no)
        if True:
            self.activate()

    def process(self):
        while True:
            if self.worklist == []:
                self.passivate()
            else:
                toget = self.worklist.pop(0)                
                
                self.hold(4)
                pr(f'{self} moving to planner')
                planner.remove_job(toget)
                toget = None 
                pr(f"{self} is moving to sink")
                self.hold(10)
                pr(f"{self} is ditching waste")
                self.hold(2)

env = sim.Environment()
executor = Executor()
planner =Planner()
env.run(till = 100)

