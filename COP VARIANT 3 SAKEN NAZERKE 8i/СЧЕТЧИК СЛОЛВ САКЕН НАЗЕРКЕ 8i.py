def count_words(sentence):
    count = 1

    for char in sentence:
        if char == ' ':
            count += 1

    return count

sentence = "ПРОГРАММИРОВАНИЕ ОЧЕНЬ ИНТЕРЕСНЫЙ ПРЕДМЕТ"
print("Число слов:", count_words(sentence))