import library
from library import multiply
import library as lib
import datetime as dt


result=library.add(2,3)
result2=multiply(10,2,3)
new_result=lib.add(56,56)
current_time=dt.datetime.now()


print(new_result)
print(result2)
print(result)
print("Current Time : ",current_time)
print("Current Year : ",current_time.year)
print("Current Month : ",current_time.month)
print("Current Day : ",current_time.day)    
print("Today's Date : ",current_time.date())
print("Current Time : ",current_time.time())