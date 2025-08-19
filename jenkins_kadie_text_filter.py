banned = ['Turkey', 'Dog', 'Fox', 'Cat', 'Chicken']

def text_filter(message):
    word_list = message.split()

    output = ''
    for word in word_list:
        if word not in banned:
            output += ' '+ word
    return output[1:]

if __name__ == '__main__':
    input =  input('Please input a message: ')
    print('Input Message:', input)
    output = text_filter(input)
    print('Output Message:', output)