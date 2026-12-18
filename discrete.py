#!/usr/bin/python3

########################
# EDIT ONLY THIS SECTION
########################
# Replace these values with the scores you received
#
# Scores on gradescope are just the x in x/total you see on gradescope
#
# Scores on canvas are also just the x in the x/total you see on canvas.

# 8 problem sets
p1 = 47
p2 = 154
p3 = 103
p4 = 77
p5 = 188
p6 = 128
p7 = 48
p8 = 133

# 3 exams
e1 = 87
e2 = 100
e3 = 94

# final
f = 153.45

# Project proposal, report, and presentation (this is on canvas)
prop = 20
rep = 80
pres = 12

# extra credit (update based on canvas if you did it, otherwise leave as is.)
xc = 0
########################
################################################
########################################################################
################################################################################
########################################################################
################################################
########################


########################
# DON'T EDIT BELOW THIS LINE
########################
def verify(varname, x, minx, maxx):
    if x < minx:
        raise ValueError(varname + " cannot be less than: " + str(minx))
    if x > maxx:
        raise ValueError(varname + " cannot be more than: " + str(maxx))
    # return max(min(x, maxx), minx)
    return x


p1max = 50
p2max = 155
p3max = 104
p4max = 82
p5max = 194
p6max = 130
p7max = 50
p8max = 135

e1max = 90
e2max = 110
e3max = 110

fmax = 170

propmax = 20
repmax = 80
presmax = 12

xcmax = 6

print("\t--== GIVEN SCORES ARE: ==--")
print("Problem Set 1: ", verify("p1", p1, 0, p1max))
print("Problem Set 2: ", verify("p2", p2, 0, p2max))
print("Problem Set 3: ", verify("p3", p3, 0, p3max))
print("Problem Set 4: ", verify("p4", p4, 0, p4max))
print("Problem Set 5: ", verify("p5", p5, 0, p5max))
print("Problem Set 6: ", verify("p6", p6, 0, p6max))
print("Problem Set 7: ", verify("p7", p7, 0, p7max))
print("Problem Set 8: ", verify("p8", p8, 0, p8max))
print()
print("Exam 1: ", verify("e1", e1, 0, e1max))
print("Exam 2: ", verify("e2", e2, 0, e2max))
print("Exam 3: ", verify("e3", e3, 0, e3max))
print()
print("Final : ", verify("f", f, 0, fmax))
print()
print("Project :")
print("\t Proposal       : ", verify("prop", prop, 0, propmax))
print("\t Report (+meet) : ", verify("rep", rep, 0, repmax))
print("\t Presentation   : ", verify("pres", pres, 0, presmax))
print()
print("Extra Credit: ", verify("xc", xc, 0, xcmax))
print("\n\n")


p1 = 100 * (verify("p1", p1, 0, p1max) / p1max)
p2 = 100 * (verify("p2", p2, 0, p2max) / p2max)
p3 = 100 * (verify("p3", p3, 0, p3max) / p3max)
p4 = 100 * (verify("p4", p4, 0, p4max) / p4max)
p5 = 100 * (verify("p5", p5, 0, p5max) / p5max)
p6 = 100 * (verify("p6", p6, 0, p6max) / p6max)
p7 = 100 * (verify("p7", p7, 0, p7max) / p7max)
p8 = 100 * (verify("p8", p7, 0, p8max) / p8max)
m = min(p1, p2, p3, p4, p5, p6, p7, p8)

e1 = 100 * (verify("e1", e1, 0, e1max) / e1max)
e2 = 100 * (verify("e2", e2, 0, e2max) / e2max)
e3 = 100 * (verify("e3", e3, 0, e3max) / e3max)

f = 100 * (verify("f", f, 0, fmax) / fmax)

prop = 100 * (verify("prop", prop, 0, propmax) / propmax)
rep = 100 * (verify("rep", rep, 0, repmax) / repmax)
pres = 100 * (verify("pres", pres, 0, presmax) / presmax)

xc = 100 * (verify("xc", xc, 0, xcmax) / xcmax)

course_percentage = (0.04*(p1 + p2 + p3 + p4 + p5 + p6 + p7 + p8 - m)
                     + 0.12 * (e1 + e2 + e3)
                     + 0.17 * f
                     + 0.02 * prop + 0.08 * rep + 0.12 * pres
                     + 0.06 * xc)


def letter_grade(perc):
    ind = 0
    if perc >= 60:
        ind += 1
    if perc >= 70:
        ind += 1
    if perc >= 73:
        ind += 1
    if perc >= 77:
        ind += 1
    if perc >= 80:
        ind += 1
    if perc >= 83:
        ind += 1
    if perc >= 87:
        ind += 1
    if perc >= 90:
        ind += 1
    if perc >= 94:
        ind += 1

    letters = ["F", "D", "C-", "C", "C+", "B-", "B", "B+", "A-", "A"]
    return letters[ind]


print("Course percentage is: ", course_percentage)
print("Letter grade is thus: ", letter_grade(course_percentage))