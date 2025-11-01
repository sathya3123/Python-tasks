def remove(**a):
    d=dict(a)
    if d:
        d.pop(list(d)[-1])
    return d
print(remove(a=10,b=20,c=30))
