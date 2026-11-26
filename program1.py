#WITH ARGUMENT WITH RETURN
def convert(s):
  out=''
  for i in s:
    if"a"<=i<="z":
      out+=chr(ord(i)-32)
    else:
      out+=i
  return out
print(convert(input('enter a string:'))) 


def convert(s,out):
  for i in s:
    if"a"<=i<="z":
      out+=chr(ord(i)-32)
    else:
      out+=i
  return out
print(convert(input('enter a string:'),'')) 


#WITH ARGUMENT WITHOUT RETURN
def convert(s,out):
  for i in s:
    if"a"<=i<="z":
      out+=chr(ord(i)-32)
    else:
      out+=i
  print(out)
convert(input('enter a string:'),'')


 
#WITHOUT ARGUMENT WITHOUT RETURN
def convert():
  s=input('enter:')
  out=''
  for i in s:
    if"a"<=i<="z":
      out+=chr(ord(i)-32)
    else:
      out+=i
  print(out)
convert()




#WITHOUT ARGUMENT WITH RETURN
def convert():
  s=input('enter:')
  out=''
  for i in s:
    if"a"<=i<="z":
      out+=chr(ord(i)-32)
    else:
      out+=i
  return out
print(convert())



#CREATING CLASS
class college:
  cname="GPLN"
  cloc='Hoodi'
s1=college()
s1.sname='Harish'
s1.phon=7019004305

s2=college()
s2.sname='Ram'
s2.sphon=9880442309

print(s1.cloc)
s1.cloc='KR Puram'
print('after changing')
print(s1.cloc)

print(s2.cloc)

print(college.cloc)




#CLASS CREATION AND CHANGING VALUES
class college:
  cname="GPLN"
  cloc='Hoodi'
s1=college()
college.cloc='KR Puram'
print(college.cloc)
print(s1.cloc)
print('changing loc wrt obj')
s1.cloc='Hoodi'
print(s1.cloc)
print(college.cloc)



#CLASS CREATION WITH CHANGES RELATING TO OBJECTS
class college:
  cname="GPLN"
  cloc='Hoodi'
s1=college()
s1.sname='Harish'
s1.phon=7019004305

s2=college()
s2.sname='Ram'
s2.sphon=9880442309

print(s1.cloc)
s1.cloc='KR Puram'
print('after changing')
print(s1.cloc)

print(s2.cloc)

print(college.cloc)



#CLASS CREATION WITH 'INIT'
class college:
  def __init__(self,name,phno,usn):
    self.name=name
    self.phno=phno
    self.usn=usn

  def display(self):
    print(self.name,self.phno,self.usn)

s1=college('Harish',875431344,'@ergs34')
s1.display()





#CLASS CREATION WITH CLASS METHOD
class college:
  cname='GPLN'
  cloc='Hoodi'
  
  @classmethod
  def disp(cls):
    print(cls.cname,cls.cloc)
    
  def __init__(self,name,phno,usn):
    self.name=name
    self.phno=phno
    self.usn=usn

  def display(self):
    print(self.name,self.phno,self.usn)
    
  def change_name(self,new):
    self.name=new

s1=college('Harish',875431344,'@ergs34')
s2=college('Seetha','9035192783','@ergs35')
s1.display()
s2.display()

s1.change_name('Ram')
s1.display()

s1.disp()
s2.disp()
college.disp()
