
from abc import ABC, abstractmethod


class Person(ABC):

    def __init__(self, person_id, name):
        self.__person_id = person_id
        self.__name = name

    def get_person_id(self):
        return self.__person_id

    def get_name(self):
        return self.__name

    @abstractmethod
    def display(self):
        pass


class LibraryMember(Person):

    def display(self):
        print("Member ID:", self.get_person_id())
        print("Member Name:", self.get_name())
