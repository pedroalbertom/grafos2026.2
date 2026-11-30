class DirectedEdge:
    def __init__(self, v, w, capacity, flow):
        self.v = v
        self.w = w
        self.capacity = capacity
        self.flow = flow

    def __str__(self):
        return "%d->%s %.5f/%.5f" % (self.v, self.w, self.flow, self.capacity)

    def From(self):
        return self.v

    def To(self):
        return self.w
