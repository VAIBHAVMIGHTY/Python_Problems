class student:
    _name=None
    _branch=None
    _roll=0
    def accept(self,name,branch,rollno):
        self._name=name
        self._branch=branch
        self._rollno=rollno

    def display(self):
        print("name \n:",self._name,"\nbranch",self._branch,"\nrollno:",self._rollno)

     s=student()
     s.accept("vaibhav","IT",35)
     s.display()
     print(s._name)
