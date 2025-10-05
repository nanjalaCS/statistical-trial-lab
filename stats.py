print("This is a statistical trial lab")

a =[100,200,300,500,900]
b =[220,400,600,900,1300]

def mean(xm) : return sum(xm)/ len(xm)
ma = mean(a)
mb = mean (b)
print(ma)
print(mb)
''' covariance = (x-mean(x)) - (y -mean (y)) / n-1'''
n = len(a)
cov_num = sum((a - ma)*(b - mb)  for a,b in zip(a,b))
cov_sample = cov_num / (n - 1)
#print(cov_sample)
''' sum(x-mean(x) **2 )/ n'''
var_A = sum((a - ma) ** 2 for a in a) / (n -1)
var_B = sum((b - mb) ** 2 for b in b) / (n - 1)

import math
sdA = math.sqrt(var_A)
sdB = math.sqrt(var_B)
r = cov_sample / (sdA* sdB)


print("Mean for sample a is :", ma)
print("Mean for sample b is :", mb)
print("covariance for sample  is :", cov_sample)
print("standard dev for sample a is :", sdA)
print("standard dev for sample b is :", sdB)
print("pearson (r)for sample data is :", r)