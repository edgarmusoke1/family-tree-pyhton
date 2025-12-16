from logging import setLoggerClass

#Base class is used to define a person that has basic attributes
class PersonBase:
    def __init__(self, name, birth_year=None, death_year=None):
        """Base class for a person with attributes for name, birth year and death year,
        For example, Inspired by the following website: https://realpython.com/python3-object-oriented-programming/ """

        self.name = name
        self.birth_year = birth_year
        self.death_year = death_year

#Inheritance; from PersonBase to include family relationships
class Person(PersonBase):
    def __init__(self, name, birth_year=None, death_year=None):
        """Extends from PersonBase to add family relationship: parents, children, and spouse.
         Inspiration was found from the following site: https://www.w3schools.com/python/python_inheritance.asp"""


        super().__init__(name, birth_year, death_year)
        self.parents = []   #List to store parents
        self.children = []  #List to store children
        self.spouse = None      #Open variable to store person's spouse

    def add_parent(self, parent):
        self.parents.append(parent) #append is there to add a single item to the end of an existing list

    def add_child(self, child):
        self.children.append(child)

    def set_spouse(self, spouse):
        self.spouse = spouse

    def get_children(self):
        return self.children

    def get_parents(self):
        return self.parents

    def __str__(self):
        return f"{self.name} (Born: {self.birth_year})"

#defining the family tree class in order to manage all the relationships
class FamilyTree:
    def __init__(self):
        """
        Family tree class has been implemented in order to manage the relationships between
        the members of the family. All the data has been stored in a dictionary for a quicker lookup.
        https://realpython.com/python-dicts/
        """
        self.members = {}

    def add_person(self, person):
        #Add a person to the family tree.
        """ Add a person to the family tree, in a reference of how to utilise dictionaries I followed the following website:
        https://docs.python.org/3/tutorial/datastructures.html#dictionaries
        """

        self.members[person.name] = {
            'person': person,
            'parents': [],
            'children': [],
            'spouse': None
        }

    def add_relationship(self, parent_name, child_name):
        #Add a parent-child relationship in the family.
        if parent_name in self.members and child_name in self.members:
            parent = self.members[parent_name]
            child = self.members[child_name]
            parent['children'].append(child_name) #Adding a child to your parent's child list
            child['parents'].append(parent_name) #Adding a parent to the child's parent list


    def add_spouse(self, person_name, spouse_name):
        #Set two people as spouses.
        if person_name in self.members and spouse_name in self.members:
            self.members[person_name]['spouse'] = spouse_name
            self.members[spouse_name]['spouse'] = person_name

    def get_children(self, person_name):
        """
        https://realpython.com/courses/python-basics-lists-tuples/
        """
        #Return the children of the person that's chosen.
        if person_name in self.members:
            return self.members[person_name]['children']
        return []


    def get_parents(self, person_name):
        #Return the parents of the given person...
        if person_name in self.members:
            return self.members[person_name]['parents']
        return []

    def get_grandchildren(self, person_name):
        #Return the grandchildren of the given person
        if person_name in self.members:
            grandchildren = []
            for child_name in self.members[person_name]['children']:
                grandchildren.extend(self.members[child_name]['children'])
            return grandchildren
        return []

    def get_spouse(self, person_name):
        #Return the spouse of the given person.
        if person_name in self.members:
            return self.members[person_name]['spouse']
        return None

    def get_siblings(self, person_name):
        #Return the siblings of the given person.
        if person_name in self.members:
            siblings = set()
            for parent_name in self.members[person_name]['parents']:
                siblings.update(self.members[parent_name]['children'])
            siblings.discard(person_name)   #This is to remove the individual from the list of siblings
            return list(siblings)
        return []

    def get_cousins(self, person_name):
        #Return the cousins of the given person.
        if person_name in self.members:
            cousins = set()
            for parent_name in self.members[person_name]['parents']:
                for grandparent_name in self.members[parent_name]['parents']:
                    for aunt_uncle in self.members[grandparent_name]['children']:
                        if aunt_uncle != parent_name:
                            cousins.update(self.members[aunt_uncle]['children'])
            cousins.discard(person_name) #This stops adding the person again
            return list(cousins)
        return []


# Interactive setup in ensure print isn't being used without the print function
def run_interactive():
    cornelias_immediate_family_tree = FamilyTree()
    otto_immediate_family_tree = FamilyTree()
    cornelias_extended_family_tree = FamilyTree()
    otto_extended_family_tree = FamilyTree()

# This a representation of Cornelia's family data in terms of her ancestors
    cornelias_person1 = Person("Cornelia Emmersohn", birth_year=1985, death_year=0)
    cornelias_person2 = Person("Emily Johnson", birth_year=1905, death_year=1965)
    cornelias_person3 = Person("Neil Johnson", birth_year=1900, death_year=1970)
    cornelias_person4 = Person("Lara Emmersohn", birth_year=2006, death_year=0)
    cornelias_person5 = Person("Curtis Emmersohn", birth_year=2006, death_year=0)
    cornelias_person6 = Person("David Johnson", birth_year=1990, death_year=0)
    cornelias_person7 = Person("Otto Emmersohn", birth_year=1982, death_year=0)


    # Here, we are adding all the people to the interactive family tree.
    cornelias_immediate_family_tree.add_person(cornelias_person1)
    cornelias_immediate_family_tree.add_person(cornelias_person2)
    cornelias_immediate_family_tree.add_person(cornelias_person3)
    cornelias_immediate_family_tree.add_person(cornelias_person4)
    cornelias_immediate_family_tree.add_person(cornelias_person5)
    cornelias_immediate_family_tree.add_person(cornelias_person6)
    cornelias_immediate_family_tree.add_person(cornelias_person7)


    # Family relationships are being set up here
    cornelias_immediate_family_tree.add_relationship("Neil Johnson", "Cornelia Emmersohn") # Showing that Neil is Cornelia's Father
    cornelias_immediate_family_tree.add_relationship("Emily Johnson", "Cornelia Emmersohn") # Showing that Emily is Cornelia's Mother
    cornelias_immediate_family_tree.add_relationship("Neil Johnson", "David Johnson") #Cornelia's brother is David
    cornelias_immediate_family_tree.add_relationship("Emily Johnson", "David Johnson")
    cornelias_immediate_family_tree.add_relationship("Cornelia Emmersohn", "Curtis Emmersohn") # Showing that Cornelia is Curtis's Mother
    cornelias_immediate_family_tree.add_relationship("Cornelia Emmersohn", "Lara Emmersohn") # Showing that Cornelia is also Lara's Mother
    cornelias_immediate_family_tree.add_relationship("Otto Emmersohn", "Curtis Emmersohn") #Showing that Otto is Curtis's father
    cornelias_immediate_family_tree.add_relationship("Otto Emmersohn", "Lara Emmersohn") #Showing that Otto is Lara's father

    #spouses being defined in cornelias family tree
    cornelias_immediate_family_tree.add_spouse("Neil Johnson", "Emily Johnson")
    cornelias_immediate_family_tree.add_spouse("Cornelia Emmersohn", "Otto Emmersohn")

    otto_person1 = Person("Otto Emmersohn", birth_year=1982)
    otto_person2 = Person("Isla Emmersohn", birth_year=1970)
    otto_person3 = Person("Issac Emmersohn", birth_year=1980)
    otto_person4 = Person("Julian Emmersohn", birth_year=1983)
    otto_person5 = Person("Cornelia Emmersohn", birth_year=1985)
    otto_person6 = Person("Curtis Emmersohn", birth_year=2006)
    otto_person7 = Person("Lara Emmersohn", birth_year=2006)

    #Otto's family members being added to the system
    otto_immediate_family_tree.add_person(otto_person1)
    otto_immediate_family_tree.add_person(otto_person2)
    otto_immediate_family_tree.add_person(otto_person3)
    otto_immediate_family_tree.add_person(otto_person4)
    otto_immediate_family_tree.add_person(otto_person5)
    otto_immediate_family_tree.add_person(otto_person6)
    otto_immediate_family_tree.add_person(otto_person7)

    otto_immediate_family_tree.add_relationship("Isla Emmersohn", "Otto Emmersohn")
    otto_immediate_family_tree.add_relationship("Issac Emmersohn", "Otto Emmersohn")
    otto_immediate_family_tree.add_relationship("Isla Emmersohn", "Julian Emmersohn")
    otto_immediate_family_tree.add_relationship("Issac Emmersohn", "Julian Emmersohn")
    otto_immediate_family_tree.add_relationship("Otto Emmersohn", "Curtis Emmersohn")
    otto_immediate_family_tree.add_relationship("Cornelia Emmersohn", "Curtis Emmersohn")
    otto_immediate_family_tree.add_relationship("Otto Emmersohn", "Lara Emmersohn")
    otto_immediate_family_tree.add_relationship("Cornelia Emmersohn", "Lara Emmersohn")

    otto_immediate_family_tree.add_spouse("Cornelia Emmersohn", "Otto Emmersohn")
    otto_immediate_family_tree.add_spouse("Isla Emmersohn", "Issac Emmersohn")


    cornelia_person1 = Person("Cornelia Emmersohn", birth_year=1985)
    cornelia_person2 = Person("David Johnson", birth_year=1990)
    cornelia_person3 = Person("Stacey Johnson", birth_year=1993)
    cornelia_person4 = Person("Amira Johnson", birth_year=2003)
    cornelia_person5 = Person("Neil Johnson", birth_year=1900)
    cornelia_person6 = Person("Emily Johnson", birth_year=1905)
    cornelia_person7 = Person("Otto Emmersohn", birth_year=1982)
    cornelia_person8 = Person("Lara Emmersohn", birth_year=2006)
    cornelia_person9 = Person("Curtis Emmersohn", birth_year=2006)
    cornelia_person10 = Person("James Emmersohn", birth_year=2000)
    cornelia_person11 = Person("Alex Emmersohn", birth_year=2007)

    cornelias_extended_family_tree.add_person(cornelia_person1)
    cornelias_extended_family_tree.add_person(cornelia_person2)
    cornelias_extended_family_tree.add_person(cornelia_person3)
    cornelias_extended_family_tree.add_person(cornelia_person4)
    cornelias_extended_family_tree.add_person(cornelia_person5)
    cornelias_extended_family_tree.add_person(cornelia_person6)
    cornelias_extended_family_tree.add_person(cornelia_person7)
    cornelias_extended_family_tree.add_person(cornelia_person8)
    cornelias_extended_family_tree.add_person(cornelia_person9)
    cornelias_extended_family_tree.add_person(cornelia_person10)
    cornelias_extended_family_tree.add_person(cornelia_person11)



    cornelias_extended_family_tree.add_relationship("Neil Johnosn", "Cornelia Emmersohn")
    cornelias_extended_family_tree.add_relationship("Emily Johnson", "Cornelia Emmersohn")
    cornelias_extended_family_tree.add_relationship("Neil Johnson", "David Johnson")
    cornelias_extended_family_tree.add_relationship("Emily Johnson", "David Johnson")
    cornelias_extended_family_tree.add_relationship("David Johnson", "Amira Johnson")
    cornelias_extended_family_tree.add_relationship("Stacey Johnson", "Amira Johnson")


    cornelias_extended_family_tree.add_spouse("David Johnson", "Stacey Johnson")
    cornelias_extended_family_tree.add_spouse("Neil Johson", "Emily Johnson")

    ottos_person1 = Person("Isla Emmersohn", birth_year=1970)
    ottos_person2 = Person("Issac Emmersohn", birth_year=1980)
    ottos_person3 = Person("Julian Emmersohn", birth_year=1983)
    ottos_person4 = Person("James Emmersohn", birth_year=2000)
    ottos_person10 = Person("Alex Emmersohn", birth_year=2007)
    ottos_person5 = Person("Curtis Emmersohn", birth_year=2006)
    ottos_person6 = Person("Katie Emmersohn", birth_year=1978)
    ottos_person7 = Person("Lara Emmersohn", birth_year=2006)
    ottos_person8 = Person("Otto Emmersohn", birth_year=1982)
    ottos_person9 = Person("Cornelia Emmersohn", birth_year=1985)
    ottos_person11 = Person("Amira Johnson", birth_year=2003)


    otto_extended_family_tree.add_person(ottos_person1)
    otto_extended_family_tree.add_person(ottos_person2)
    otto_extended_family_tree.add_person(ottos_person3)
    otto_extended_family_tree.add_person(ottos_person4)
    otto_extended_family_tree.add_person(ottos_person5)
    otto_extended_family_tree.add_person(ottos_person6)
    otto_extended_family_tree.add_person(ottos_person7)
    otto_extended_family_tree.add_person(ottos_person8)
    otto_extended_family_tree.add_person(ottos_person9)
    otto_extended_family_tree.add_person(ottos_person10)
    otto_extended_family_tree.add_person(ottos_person11)


    otto_extended_family_tree.add_relationship("Isla Emmersohn", "Otto Emmersohn")
    otto_extended_family_tree.add_relationship("Issac Emmersohn", "Otto Emmersohn")
    otto_extended_family_tree.add_relationship("Isla Emmersohn", "Julian Emmersohn")
    otto_extended_family_tree.add_relationship("Issac Emmersohn", "Julian Emmersohn")
    otto_extended_family_tree.add_relationship("Julian Emmersohn", "James Emmersohn")
    otto_extended_family_tree.add_relationship("Katie Emmersohn", "James Emmersohn")
    otto_extended_family_tree.add_relationship("Julian Emmersohn", "Alex Emmersohn")
    otto_extended_family_tree.add_relationship("Katie Emmersohn", "Alex Emmersohn")
    otto_extended_family_tree.add_relationship("Otto Emmersohn", "Curtis Emmersohn")
    otto_extended_family_tree.add_relationship("Cornelia Emmersohn", "Curtis Emmersohn")
    otto_extended_family_tree.add_relationship("Otto Emmersohn", "Lara Emmersohn")
    otto_extended_family_tree.add_relationship("Cornelia Emmersohn", "Lara Emmersohn")

    otto_extended_family_tree.add_spouse("Isla Emmersohn", "Issac Emmersohn")
    otto_extended_family_tree.add_spouse("Julian Emmersohn", "Katie Emmersohn")

    #Prompt for the user to select a family tree that they'd like to view
    print("Select which family tree you would like to view:")
    print("1. Cornelia Emmersohn's Immediate Family Tree")
    print("2. Otto Emmersohn's Immediate Family Tree")
    print("3. Cornelia Emmersohn's Extended Family Tree")
    print("4. Otto Emmersohn's Extended Family Tree")
    choice = input("Enter your choice (1, 2, 3 or 4): ")

    if choice == '1':
        family_tree = cornelias_immediate_family_tree
    elif choice == '2':         #elif keyword is almost saying that if previous conditions were not true then try and use this condition
        family_tree = otto_immediate_family_tree
    elif choice == '3':
        family_tree = cornelias_extended_family_tree
    elif choice == '4':
        family_tree = otto_extended_family_tree
    else:
        print("Invalid Choice! Please enter a number between 1 and 4.")
        return


    print("Family members in the tree:")
    for member_name in family_tree.members:
        print(f"- {member_name} (Born: {family_tree.members[member_name]['person'].birth_year})")

    # User input; asking the user to input a name first
    selected_person = input("Enter the name of the person to view their parents or grandchildren: ")
    if selected_person in family_tree.members:
        print(f"Parents of {selected_person}: {family_tree.get_parents(selected_person)}")
        print(f"Children of {selected_person}: {family_tree.get_children(selected_person)}")
        print(f"Grandchildren of {selected_person}: {family_tree.get_grandchildren(selected_person)}")
        print(f"Spouse of {selected_person}: {family_tree.get_spouse(selected_person)}")
        print(f"Siblings of {selected_person}: {family_tree.get_siblings(selected_person)}")
        print(f"Cousins of {selected_person}: {family_tree.get_cousins(selected_person)}")
    else:
        print("Person not found in this family tree.")

#This allows the program to begin the interactive session
run_interactive()

#Start of F2b/F3ab
from itertools import count


# creating  a parent class where it states the information inside
class Person:
    def __init__(self,name,age,birthday,birth_year,death_year) :
        self.name=name
        self.age=age
        self.birthday=birthday
        self.birth_year=birth_year
        self.death_year=death_year


# main function of how the family tree with work using different methods
class FamilyTree:
    def __init__(self):
        self.members = []

    def add_person(self,person):
        self.members.append(person)

    def get_all_birthdays(self):
        birthdays = {}
        for member in self.members:
            birthdays[member.name] = member.birthday
        return birthdays
# this class is specifically for calculating how many children an individual has.
class People:
    def __init__(self,name,children=None):
        self.name=name
        self.children = children if children is not None else []

    def sum_children(self):
        return len(self.children)



class Child:
        # lists of persons objects
    def __init__(self, members):
        self.members = members

        # summing the number of children each person has
    def get_number_children(self):
        number_children = {}
        for member in self.members:
            number_children[member.name] = member.sum_children()
        return number_children

    # operation to calculating average number of children.
    def average_number_children(self):
        result_children= sum(member.sum_children() for member in self.members)
        total_members=len(self.members)
        if total_members ==0:
                                #     this is to avoid diving an input of 0
            return 0
        return result_children / total_members


family_tree = FamilyTree()


#This is where the information of the family tree is presented

person0 = Person("Otto Emmersohn",42,"02-01-1982",birth_year=1982,death_year=0)
person1 = Person("Cornelia Emmersohn",39,"11-01-1985",birth_year=1985,death_year=0)
person2 = Person("Emily Johnson",60,"28-01-1905",birth_year=1905,death_year=1965)
person3 = Person("Neil Johnson",70,"09-02-1900",birth_year=1900,death_year=1970)
person4 = Person("Isla Emmersohn",54,"25-02-1970",birth_year=1970,death_year=0)
person5 = Person("Issac Emmersohn",44,"04-03-1980",birth_year=1980, death_year=0)
person6 = Person("Julian Emmersohn", 41,"13-05-1983",birth_year=1983, death_year=0)
person7 = Person("David Johnson",34,"18-06-1990",birth_year=1990,death_year=0)
person8 = Person("James Emmersohn",24,"22-07-2000", birth_year=2000, death_year=0)
person9 = Person("Curtis Emmersohn", 22, "11-5-2002", birth_year=2002, death_year=0)
person10 = Person("Lara Emmersohn",18,"24-11-2006", birth_year=2006,death_year=0)
person11 = Person("Amira Johnson",21,"03-12-2003", birth_year=2003, death_year=0)
person12 = Person("Katie Emmersohn", 44,"06-12-1980",birth_year=1980,death_year=0)
person13 = Person("Stacey Johnson",31,"25-12-1993",birth_year=1993,death_year=0)
person14 = Person("alex Emmersohn",17,"30-12-2007",birth_year=2007,death_year=0)




# adding each person to the data of family tree.

family_tree.add_person(person0)
family_tree.add_person(person1)
family_tree.add_person(person2)
family_tree.add_person(person3)
family_tree.add_person(person4)
family_tree.add_person(person5)
family_tree.add_person(person6)
family_tree.add_person(person7)
family_tree.add_person(person8)
family_tree.add_person(person9)
family_tree.add_person(person10)
family_tree.add_person(person11)
family_tree.add_person(person12)
family_tree.add_person(person13)
family_tree.add_person(person14)







# this prompts the program to return the family tree in order.
print("This is the birthday calendar of the family tree  : ")
birthdays = family_tree.get_all_birthdays()
for name,birthday in birthdays.items():
    print(f"{name}'s birthday is on {birthday}")

# uses function sum_ages to calculate all the ages in the family tree.
def sum_ages(family_tree):
    average_age= sum(person.age for person in family_tree)
    return average_age
people=[person0,person1,person2,person3,person4,person5,person6,person7,person8,person9,person10,person11,person12,person13,person14]
print("average_age:",sum_ages(people)/15)
# calculates average age in the family tree.



# the code states the name and then how many children they have, [] if they have no childern.


people0 = People("Otto", [People("Curtis"), People("Lara")])
people1 = People("Cornelia", [People("Curtis"), People("Lara")])
people2 = People("Emily", [People("David"), People("Cornelia")])
people3 = People("Neil", [People("Cornelia"), People("David") ])
people4 = People("Isla", [People("Julian"), People("Otto")])
people5 = People("Issac", [People("Otto"), People("Julian")])
people6 = People("Julian", [People("James")])
people7 = People("David", [People("Amira")])
people8 = People("James", [])
people9 = People("Curtis", [])
people10 = People("Lara", [])
people11 = People("Amira", [])
people12 = People("Katie",[People("James")])
people13 = People("Stacey",[People("Amira")])
people14 = People("Alex",[])




#  adding all the individuals to a varible from the child class.
Child=Child([people0,people1,people2,people3,people4,people5,people6,people7,people8,people9,people10,people11,people12,people13,people14])



# counts the number of children a individual has returns an integer.
number_children = Child.get_number_children()
print("number of children for each individual:")
for name, count in number_children.items():
    print(f"{name}: {count}")

# calculates the average number of children in the family tree
average_children = Child.average_number_children()
print(f"average number of children: {average_children:.2f} ")
