from django.shortcuts import render
from django.http import HttpResponse

def task1(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name', '')
        last_name = request.POST.get('last_name', '')
        greeting = f"Доброго дня, {first_name} {last_name}!"
        return render(request, 'sdffgdsfg/task1_result.html', {'greeting': greeting})
    return render(request, 'sdffgdsfg/task1.html')

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def task2(request):
    if request.method == 'POST':
        try:
            start = int(request.POST.get('start', 0))
            end = int(request.POST.get('end', 0))
            primes = []
            for num in range(start, end + 1):
                if is_prime(num):
                    primes.append(num)
            return render(request, 'sdffgdsfg/task2_result.html', {'primes': primes, 'start': start, 'end': end})
        except ValueError:
            error = "Будь ласка, введіть коректні числа"
            return render(request, 'sdffgdsfg/task2.html', {'error': error})
    return render(request, 'sdffgdsfg/task2.html')

def task3(request):
    if request.method == 'POST':
        user_data = {
            'first_name': request.POST.get('first_name', ''),
            'last_name': request.POST.get('last_name', ''),
            'age': request.POST.get('age', ''),
            'gender': request.POST.get('gender', ''),
            'email': request.POST.get('email', '')
        }
        return render(request, 'sdffgdsfg/task3_result.html', {'user_data': user_data})
    return render(request, 'sdffgdsfg/task3.html')

def task4(request):
    if request.method == 'POST':
        try:
            start = int(request.POST.get('start', 1))
            end = int(request.POST.get('end', 10))
            table = []
            for i in range(start, end + 1):
                row = []
                for j in range(start, end + 1):
                    row.append(i * j)
                table.append(row)
            return render(request, 'sdffgdsfg/task4_result.html', {
                'table': table,
                'start': start,
                'end': end,
                'numbers': list(range(start, end + 1))
            })
        except ValueError:
            error = "Будь ласка, введіть коректні числа"
            return render(request, 'sdffgdsfg/task4.html', {'error': error})
    return render(request, 'sdffgdsfg/task4.html')
