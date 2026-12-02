class Flake:
    def __init__(self):
        self.posx = 0
        self.posy = 0
        self.spawned = False
        self.checksurround = False

    def position(self):
        return(self.posx,self.posy)

    def fall(self):
        if self.spawned and not self.checksurround:
            self.posy = self.posy + 1

    def spawn(self,xvalue):
        if not self.spawned:
            self.spawned = True
            self.posx = xvalue
