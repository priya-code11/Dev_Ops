def grades(pr):
  if pr>90:
    return "A"
  elif pr>=80 and pr<=89:
    return "B"
  elif pr>=70 and pr<=79:
    return "C"
  elif pr>=60 and pr<=69:
    return "D"
  else:
    return "F"

#1. Grade calculation using if else
pr=int(input("Enter score:"))
print("Grade:",grades(pr))

#2.Dictionary operations 
students={
  "Rahul":"B",
  "Shimran":"A",
  "Priya":"B",
  "Krushal":"A",
  "Karan":"F"
}

print("Initial Students:\n", students)
students["Raj"]="C"
print("After adding Students:\n", students)
students["Krushal"]="B"
print("Updated Students:\n", students)

#3.file write/create
f=open("students.txt","w")
f.write(str(students))
f.close()

#4.file read
f=open("students.txt","r")
data=f.read()   
print("Data from file:\n",data)
