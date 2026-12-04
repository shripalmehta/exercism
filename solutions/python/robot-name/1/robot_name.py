import random
import string

class Robot():

    used = set()

    def __init__(self):
        self.reset()
        
    def reset(self):
        self.name = self.gen_name()
        # self.used.add(self.name)

    def gen_name(self):
        while True:
            bot_name = "".join(random.choice(string.ascii_uppercase) for i in range(2)) + "".join(random.choice(string.digits) for i in range(3))
            if (bot_name not in self.used):
                self.used.add(bot_name)
                print ("")
                return bot_name

