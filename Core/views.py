from django.shortcuts import render
import random
# Create your views here.
def magic_number(request):
    if request.method == 'POST':
        number = request.POST.get("number")
        number = int(number)
        random_number = random.randint(1,2)
        
        if random_number == number:
            result = "Да"
        else:
            result = 'Нет'

        return render(request, 'Core/magic_number.html', {"result":result})
    
    return render(request, 'Core/magic_number.html')