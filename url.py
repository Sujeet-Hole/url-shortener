import random
import string


class url_shorten:
    db = {}
    db2 = {}

    def __init__(self , url):
        self.url = url 
        
    def make_url_short(self) :

        if self.url in self.db2:
            return self.db2[self.url]

        code = ''.join(random.choice(string.ascii_uppercase + string.digits ) for _ in range(6))
            
        if code in self.db :
            return self.make_url_short()

        self.db[code] = self.url
        self.db2[self.url] = code

        return code
    
    def give_og_url(self , code):
        return self.db.get(code)
    

    def get_database(self):
        return {
    "code_to_url": self.db,
    "url_to_code": self.db2
}

s = url_shorten("abc.com")
short = s.make_url_short()
print("Short:", short)

u = url_shorten("abc.com")
print("Same URL short:", u.make_url_short())

print("Original:", s.give_og_url(short))
print( s.get_database())



i