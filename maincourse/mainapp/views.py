from django.shortcuts import render, redirect

DICT_FILE = "dictionary.txt"


def add_to_file(word1: str, word2: str):
    with open(DICT_FILE, "a", encoding="utf-8") as file:
        file.write(word1 + "-" + word2 + "\n")


def read_from_file():
    try:
        file_content = open(DICT_FILE, "r", encoding="utf-8").read().splitlines()
    except FileNotFoundError:
        return [], []

    words1 = []
    words2 = []
    for line in file_content:
        if "-" in line:
            word1, word2 = line.split("-", 1)
            words1.append(word1)
            words2.append(word2)
    return words1, words2

def home(request):
    return render(request, 'home.html')


def words_list(request):
    words1, words2 = read_from_file()
    words = zip(words1, words2)
    return render(request, 'words_list.html', {'words': words})


def add_word(request):
    if request.method == 'POST':
        word1 = request.POST.get('word1', '')
        word2 = request.POST.get('word2', '')
        if word1 and word2:
            add_to_file(word1, word2)
        return redirect('home')
    return render(request, 'add_word.html')