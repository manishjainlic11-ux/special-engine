class pineapple:

    def __init__(self, x=""):
        self.w = x

    def zebra(self):
        return self.w[::-1]


q = input()
k = pineapple(q)
print(k.zebra())
