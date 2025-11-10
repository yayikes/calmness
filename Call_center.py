call_queue=[]

def add_call(customer_id, call_time):
  call={"Customer Id":customer_id, "Call Time":call_time}
  call_queue.append(call)
  print(f"Call with Customer id: {call['Customer Id']} and Call time {call['Call Time']} added successfully \n")

def answer_call():
  if call_queue:
    call=call_queue.pop(0)
    print(f"Answered call with Customer id {call['Customer Id']} and Call time {call['Call Time']}  \n")
  else:
    print("No calls to answer.")

def viewQueue():
  if call_queue:
    for i, call in enumerate(call_queue, 1):
      print(f"{i}. Customer Id: {call['Customer Id']} and Call Time: {call['Call Time']} \n")
  else:
    print("Call Queue is empty \n")

def isQueueEmpty():
  if call_queue:
    print("Call Queue is not empty \n")
  else:
    print("Call Queue is empty \n")

def menu():
 while True:
  print("Enter your Choice")
  print("1. Add Call \n2. Answer Call \n3. View Queue \n4. is Queue Empty \n5. Exit ")
  choice=int(input())
  if choice==1:
    customer_id=int(input("Enter Customer Id"))
    call_time=int(input("Enter Call time in minutes"))
    add_call(customer_id, call_time)
  elif choice==2:
    answer_call()
  elif choice==3:
    viewQueue()
  elif choice==4:
    isQueueEmpty()
  elif choice==5:
    print("Exiting the program")
    break
  else:
    print("INVALID CHOICE. PLEASE ENTER 1,2,3,4,5")

menu()
