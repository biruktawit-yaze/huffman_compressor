class Tnode:
    def __init__(self,data,f,left=None,right=None):
        self.data=data
        self.left=left
        self.right=right
        self.f=f
    def __str__(self):
        return f"{self.data}:{self.f}"
    def __repr__(self):
        return self.__str__()

def count_f(data):
    freq={}
    for byte in data:
        if byte in freq:
            freq[byte]+=1
        else:
            freq[byte]=1
    return freq
def create_node(data):
    dic_t=count_f(data)
    p=[]
    for i in dic_t:
        p.append(Tnode(i,dic_t[i]))
    return p

