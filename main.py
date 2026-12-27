from llm import extract
from decide import decide

message = input("Customer message: ")
extraction = extract(message)
result = decide(extraction)
print(result)