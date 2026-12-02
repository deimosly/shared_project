def add(left, right):
    return int(left) + int(right)


def subtract(left, right):
    return left - right


if __name__ == '__main__':
    print('First clone says ready')
    print('3 + 4 = %d' % add(3, 4))
    print('7 - 2 = %d' % subtract(7, 2))
