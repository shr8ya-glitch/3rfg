from abc import ABC,abstractmethod

class AbsClass(ABC):
    def print(self,x):
        print("PAssed value is:",x)

        def task(self):
            print("we are inside abstract class task")

        class test(AbsClass):
            def task(self):
                print("we are inside test class task")

        testob=test()
        testob=task()
        testob.print()
    
  
  