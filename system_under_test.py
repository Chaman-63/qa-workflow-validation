class RobotSystem:
    def __init__(self):
        self.state = "IDLE"

    def move(self):
        if self.state == "IDLE":
            self.state = "MOVING"
        else:
            raise Exception("Invalid transition to MOVING")

    def load(self):
        if self.state == "MOVING":
            self.state = "LOADING"
        else:
            raise Exception("Invalid transition to LOADING")

    def error(self):
        self.state = "ERROR"
