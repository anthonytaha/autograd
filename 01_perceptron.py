input_data = [(0,0),(1,0),(1,1),(0,1)]

w1 = 0
w2 = 0
b = 0
lr = 1

def predict(x1,x2):
    return (w1 * x1 + w2* x2 + b) >= 0 ? 1 : 0 

print(input_data[0], predict(input_data[0][0], input_data[0][1])) # 0 - True
print(input_data[1], predict(input_data[1][0], input_data[1][1])) # 0 - True
print(input_data[2], predict(input_data[2][0], input_data[2][1])) # 0 - True
print(input_data[3], predict(input_data[3][0], input_data[3][1])) # 0 - True
