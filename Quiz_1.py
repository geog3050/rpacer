#Question 1
mychar = 'z'
mystr = input("enter a word:")

if mychar in mystr: 
    print('yes') 
else: 
    print('no')

#Question 2
mylist = [2, 8, 64, 16, 32, 4]
mylist.sort()

print(mylist[-2]) #Will print second largest value

#Question 3 Boolean
mylist = [2, 8, 64, 16, 32, 4, 16, 8]
duplicate = False

for number in mylist:
    if mylist.count(number) > 1:
        duplicate = True

if duplicate:
    print("The list provided contains duplicate values.")
else:
    print("The list provided does not contain duplicate values.")

#Question 4
depths = {'Creek': 1.2, 'River': 3.5, 'Pond': 0.8, 'Lake': 2.6}

#Ask user to enter a site name. 
site = input("Enter the site name: ")

#If site exists in dictionary, print its depth. Otherwise, indicate that the site was not found.
if site in depths:
    print(f"The depth of {site} is {depths[site]}")
else:
    print("Site not found.")

#Question 5
sites = [['Creek', 1.2], ['River', 3.5], ['Pond', 0.8], ['Lake', 2.6]]

site_found = False

for site in sites:
    if site[1] > 2.0:
        print(site[0])
        site_found = True

if site_found == False:
    print("No sites have water depths greater than 2 meters")
