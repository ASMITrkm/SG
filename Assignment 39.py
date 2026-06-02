class BubbleSort:
    def mySort(self):
        temp = input("Enter a list of numbers (comma separated): ")
        self.l1 = list(map(int, temp.split(",")))  # convert to list of integers
        
        print("Entered List:", self.l1)
        
        for i in range(len(self.l1)):
            swapped = False
            for j in range(len(self.l1) - i - 1):
                if self.l1[j] > self.l1[j + 1]:
                    # swap
                    self.l1[j], self.l1[j + 1] = self.l1[j + 1], self.l1[j]
                    swapped = True
            
            if not swapped:
                break
        
        print("Sorted List:", self.l1)


bs = BubbleSort()
bs.mySort()