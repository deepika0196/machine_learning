# bidder={"Anita":123, "Ramesh":150, "Akash":167}
# lst=[]
# for i in bidder.values():
#     lst.append(i)
# print(lst)
# print(max(lst))
def largest_bid(bid_dict):
    highest_bidder=""
    max_value=0
    for i in bid_dict:
        bid_value=bid_dict[i]
        if max_value<bid_value:
            max_value=bid_value
            highest_bidder=i
    print(f"The higest bidder is,{highest_bidder} and the value {max_value}")

bid_dict={}
is_Continue=True
while is_Continue:
    name=input("Enter you name ")
    bid_value=int(input("Enter the bid amount "))
    bid_dict[name]=bid_value
    action=input("Type 'yes' to Continue 'no' to Stop ")
    if action=='no':
        is_Continue=False
        largest_bid(bid_dict)



    
     