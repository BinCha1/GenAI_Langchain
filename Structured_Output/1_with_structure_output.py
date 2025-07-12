## model invoke grna agi strcture output grna parxa ra data format garna parxa
#2 Types i) using typed dictionary, ii) pydantic , iii) json_schema


## Generating strcture output with help of TypedDictionary

from typing import TypedDict

class Person(TypedDict):
    name:str
    age:int
     

new_person:Person={'name':'binisha','age':'21'}     

print(new_person)