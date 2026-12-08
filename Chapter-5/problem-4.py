'''
Q : . What will be the length of following set s: ?
        s = set()
        s.add(20)
        s.add(20.0)
        s.add('20') # length of s after these operations?

A : rule - (n) || n = 3  => 3 (ans) ?
    Totally Mistake .. Look the value's currectly !!
    20 & 20.0 there is no differnt both number are same 
    on the hand set never take repetitive elements.
    that why ANSWER WILL BE 2
    ALSO ONE MORE THING LENTH DOESN'T COUNT LIKE INDEX !!
'''
s = set() 
s.add(20) 
s.add(20.0) 
s.add('20') 
print(s)
print(len(s))