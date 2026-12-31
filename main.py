from math import exp

AND_input_data = [(0, 0, 0), (1, 0, 0), (1, 1, 1), (0, 1, 0)]
OR_input_data = [(0, 0, 0), (1, 0, 1), (1, 1, 1), (0, 1, 1)]
FINAL_input_data = [(0, 0, 0), (0, 1, 1), (1, 1, 0), (0, 1, 1)]


def sigmoid(z):
    return 1.0 / (1.0 + exp(-z))


def predict(x1, x2, w1, w2, b):
    return sigmoid(w1 * x1 + w2 * x2 + b)


def train(data):
    w1 = 0
    w2 = 0
    b = 0
    lr = 1
    epoch = 0
    while epoch < 2000:
        total_loss = 0
        for x1, x2, answer in data:
            pred = predict(x1, x2, w1, w2, b)
            error = answer - pred
            # Adding up loss
            total_loss += error**2

            delta = 2 * (pred - answer) * pred * (1 - pred)
            slope_w1 = delta * x1
            w1 -= lr * slope_w1
            slope_w2 = delta * x2
            w2 -= lr * slope_w2
            slope_b = delta
            b -= lr * slope_b
        epoch += 1
    print(f"w1 {w1} w2 {w2} b {b} - Total loss {total_loss}")
    return w1, w2, b


and_w1, and_w2, and_b = train(AND_input_data)
or_w1, or_w2, or_b = train(OR_input_data)
xor_w1, xor_w2, xor_b = train(FINAL_input_data)

for x1, x2 in [(0, 0), (0, 1), (1, 1), (1, 0)]:
    h1 = predict(x1, x2, and_w1, and_w2, and_b)
    h2 = predict(x1, x2, or_w1, or_w2, or_b)
    output = predict(h1, h2, xor_w1, xor_w2, xor_b)

    print(h1, h2, output)
