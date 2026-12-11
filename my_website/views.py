from django.http import HttpResponse
from django.shortcuts import render

def index(request):
  return render(request, 'index.html')


def analyze(request):
  text = request.POST.get('form_text', 'default')

  removepunc = request.POST.get('removepunc', 'off')
  uppercase = request.POST.get('uppercase', 'off')
  newlineremover = request.POST.get('newlineremover', 'off')
  spaceremover = request.POST.get('spaceremover', 'off')
  charactercounter = request.POST.get('charactercounter', 'off')

  if removepunc == 'on':
    analyzed = ""
    punctuations = '''!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~'''

    for char in text:
      if char not in punctuations:
        analyzed = analyzed + char

    param = {'purpose' : 'Punctuations Removed 😃', 'analyzed_text' : analyzed}
    # return render(request, 'analyze.html', param)
    text = analyzed

  if uppercase == "on":
    analyzed = ""

    for char in text:
      analyzed = analyzed + char.upper()

    param = {'purpose' : 'Converted into UPPERCASE 😃', 'analyzed_text' : analyzed}
    # return render(request, 'analyze.html', param)
    text = analyzed

  if newlineremover == "on":
    analyzed = ""

    for char in text:
      if char != "\n" and char != "\r":
        analyzed = analyzed + char

    param = {'purpose' : 'New Line Removed 😃', 'analyzed_text' : analyzed}
    # return render(request, 'analyze.html', param)
    text = analyzed

  if spaceremover == "on":
    analyzed = ""

    for index, char in enumerate(text):
      if not (text[index] == " " and text[index + 1] == " "):
        analyzed = analyzed + char

    param = {'purpose' : 'Extra Space Removed 😃', 'analyzed_text' : analyzed}
    # return render(request, 'analyze.html', param)
    text = analyzed

  if charactercounter == "on":
    analyzed = 0

    for char in text:
      if char == " ":
        pass
      else:
        analyzed += 1

    param = {'purpose' : 'Characters Count 😃', 'analyzed_text' : analyzed}

  if (removepunc != "on" and uppercase != "on" and newlineremover != "on" and spaceremover != "on" and charactercounter != "on"):
    return HttpResponse("Error! 🥺")


  return render(request, 'analyze.html', param)

