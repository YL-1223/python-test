
tt = (1,1,2,2,3,3,"元素","hello")
#查找某个数 index()
print(tt.index(1))
print(tt.index(1))#index() 只会从左到右找第一个
diyigeshuju = tt.index(1) #找第二个要先定义第一个数据的下标
diergeshuju = tt.index(1,diyigeshuju + 1) #再在下一个index()中以n+1的形式从第一个数据往后找
print(f"这样就能找第二个数据{diergeshuju}")
print(tt)

#统计一个元素出现在元组中的次数 count()
u = tt.count(3)
print(u)

#统计元组内的元素个数 len()
p = len(tt)
print(p)




