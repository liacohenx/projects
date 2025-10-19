guest_list=[]
while len(guest_list)<12 :
    for x in range(3):
        guest_list.append(input("enter a name"))
    name=input("enter a name")
    if name in guest_list:
        print ("the name is not available")
    else:
        if (len(guest_list))%2==0 :
            guest_list.insert(0,name)
        else :
            guest_list.append(name)
print ("that's  it",guest_list)

