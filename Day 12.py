#SETS 
# 
#TO find Difference of a 3 sets

A={1,2,3}

B={3,2,6,7}

C={8,9,2}

print((A-B-C)|(B-A-C)|(C-A-B))  #symmetric difference

#intersection of sets

A={1,2,3}

B={3,2,6,7}

C={8,9,2}

print((A&B)|(B&A)|(C&A)) 


A={1,2,3}

B={3,2,6,7}

C={8,9,2}

print(A&B&C)  #intersection of 3 sets



A={1,2,3}

B={3,2,6,7}

C={8,9,2}

print(A-(B|C))  #union of 3 sets









