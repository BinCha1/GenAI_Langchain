## Pydantic is a data validation and data parsing library for python. 
# It ensure that the data you work with is correct, structured and type-safe

## here i will create a dict and store std name and name must be str

## first, pip install pydantic


from pydantic import BaseModel,EmailStr,Field
from typing import Optional


## buildin validate that pydantic provided such as emaitstr


class Student(BaseModel):
    name:str
    age:Optional[int]=None
    ## buildin validate that pydantic provided such as emaitstr
    email:EmailStr
    ## default value, constraint , description ,reg expression done by field function
    cgpa:float=Field(gt=0, lt=10,default=8)






## can also do like default pass
   ## name:str='binisha'
   ##new_student={}


new_student={'name':'binisha','age':21,'email':'abc@gmail.com','cgpa':8}

Student=Student(**new_student)


## student mathiko student class ko object ho
print(type(Student))
print(Student.name)
print(Student)


## object lai python or json ma convert grna sakinxa

## for dictionary
student_dict=dict(Student)
print(student_dict)
print(student_dict['age'])

## for json
student_json=Student.model_dump_json()
print(student_json)






