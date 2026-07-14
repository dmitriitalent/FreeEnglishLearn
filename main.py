import json
import random
from googletrans import Translator
import os

translator = Translator()
translation_cache = {}


def load_words():
    with open("words.json", "r", encoding="utf8") as f:
        return json.load(f)


def translate(word):

    if word in translation_cache:
        return translation_cache[word]

    try:
        result = translator.translate(word, src="en", dest="ru")
        ru = result.text.lower()
    except:
        ru = word

    translation_cache[word] = ru
    return ru


def ask_until_correct(word):

    ru = translate(word)
    emptyAnswersCount = 0
    wrongAnswers = 0

    while True:

        print(f"\n{ru} -> ", end="")
        answer = input().strip().lower()
        if(answer == ""):
            emptyAnswersCount += 1
            print(word[0:emptyAnswersCount])
            continue
        

        # разбиваем по запятой
        answers = [a.strip() for a in answer.split(" ")]

        if word.lower() in answers:
            os.system("cls")
            print(f"✔ {word}")
            return emptyAnswersCount + wrongAnswers
        else:
            wrongAnswers += 1
            print(f"✘ правильно: {word}")


def train(words, level):

    words = words[level][:]

    # перемешиваем весь словарь
    random.shuffle(words)

    index = 0
    wrong_answers = set()
    countOfNewWords = 20
    
    while True:

        new_words = words[index:index + countOfNewWords]
        index += countOfNewWords

        if not new_words:
            print("\nСлова закончились")
            break

        batch = new_words + list(wrong_answers)

        random.shuffle(batch)

        print(f"\n=== Новая итерация ({len(batch)} слов) ===")

        for word in batch:
            if ask_until_correct(word) == 0:
                try:
                    wrong_answers.remove(word)
                except: 
                    pass
            else:
                wrong_answers.add(word)

        keep_count = int(len(batch) * 0.4)


def main():

    words = load_words()

    print("Уровни:")
    for k in words.keys():
        print(k)

    level = input("Выбери уровень: ").upper()

    if level not in words:
        print("Нет такого уровня")
        return

    train(words, level)


if __name__ == "__main__":
    main()