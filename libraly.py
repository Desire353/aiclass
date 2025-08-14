class library:
    def __int__(self,books):
        self.books=books
        
    def borrowbook(self,title):
        for i in self.books:
            if title.lower() == i.lower():
                return "Available"

            
books=["Biology","Chichewa","English","Chemistry"] 
documents=library(books)
print(documents.borrowbook("french"))
           
