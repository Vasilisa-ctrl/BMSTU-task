'''import time
def download(url):
    time.sleep(1)
    return f"Данные {url}"
start = time.time()
for url in ["site-1", "site-2", "site-3"]:
    print(download(url))
print(f"Ушло {time.time()-start:.1f}c")
'''

# Теория
'''
Параллелизм       🟩️🟩️🟩️🟩️🟩️🟩️
                  🟨️🟨️🟨️🟨️🟨️🟨️
                  
Конкуретность     🟨️🟩️🟨️🟩️🟨️🟩️
                  
Асинхронность     🟩️🟨️🟨️🟩️🟩️🟩️

I/O - bound
CPU - bound
GIL - глобальный замок, чтобы все процессы выполнялись поочереди

Thread - поток

Задача                  |  Инструмент
------------------------|----------------------------
Сетевые запросы,        |  asyncoio
множество соединений    |
------------------------|----------------------------
Операции ввода.вывода   |  threading
в старом коде без       |(1 процесс)=>(N потоков)
async-библиотек         |  Делят память и GIL
------------------------|----------------------------
CPU-bound задачи        |  multiprocessing
                        |(N процессов)=>(N ядер CPU)
                        | Истинно параллельны
-----------------------------------------------------
'''
#--------------------------------------------------------------
'''
import threading
import time

def worker(name, sleep_time):
    print(f"Поток {name}: засыпаю на {sleep_time} cек")
    time.sleep(sleep_time)
    print(f"Поток {name} завершён")
t1 = threading.Thread(target=worker, args=("A", 5))
t2 = threading.Thread(target=worker, args=("B", 3))
t1.start()
t2.start()
t1.join()
t2.join()
print("Все потоки завершены")
'''
#-----------------------------------------------------------------
'''
import threading
import time

counter = 0
lock = threading.Lock()
def increment():
    global counter
    for _ in range(1000000):
        with lock:
            c = counter
            time.sleep(0)
            counter = c+1
threads = [threading.Thread(target=increment) for _ in range(5)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print(counter)

'''
# threading.Event .Semaphore .Condition
#-------------------------------------------------------------
'''
import threading
import queue
import time

q = queue.Queue()  

def producer():
    for i in range(5):
        q.put(f"item-{i}")
        time.sleep(0.1)  
    q.put(None)         

def consumer():
    while True:
        item = q.get()
        if item is None:
            break
        print(f"Получил {item}")
        q.task_done()    

t_prod = threading.Thread(target=producer)
t_cons = threading.Thread(target=consumer)
t_prod.start()
t_cons.start()
t_prod.join()
t_cons.join()
'''
#----------------------------------------------------------------
'''
import multiprocessing
import time

def heavy_calc(n):
    print(f"Процесс считает для n={n}")
    total = sum(i*i for i in range(n))
    return total
    
if __name__=='__main__':
    p1 = multiprocessing.Process(target=heavy_calc, args=(1000000000,))
    p2 = multiprocessing.Process(target=heavy_calc, args=(1000000000,))
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    print(f"Оба процесса завершены")
'''    
# Для чего нужен __name__=="__main__"  ?
'''
print(f"Значение __name__:{__name__}")
if __name__=='__main__':
    print("Этот код выполнится только при прямом вызове")
else:
    print("Этот код выполнится  только при импортировании")
'''
# Дз multiprocessing.Queue .Pipe .Manager
'''
import asyncio

async def fetch_data(id):
    print(f"Начинаю загрузку данных {id}")
    await asyncio.sleep(2)
    print(f"Данные {id} загружены")
    return f"Результат {id}"
async def main():
    task1 = asyncio.create_task(fetch_data(1))
    task2 = asyncio.create_task(fetch_data(2))
    print("Задачи запущены")
    result1 = await task1
    result2 = await task2
    print(f"Получены результаты: {result1}, {result2}")
asyncio.run(main())
'''

# asyncio.Semaphore

import asyncio
import aiohttp
import time
async def fetch(session, url):
    async with session.get(url) as response:
        return await response.text()
async def fetch_all(urls):
    async with aiohttp.ClientSession() as session:
        tasks = [fetch(session, url) for url in urls]
        results = await asyncio.gather(*tasks)
        return results
urls = ['https://python.org','https://yandex.ru','https://lenta.ru']
start = time.time()
results = asyncio.run(fetch_all(urls))
end=time.time()
print(f"Загрузка {len(urls)} заняла {end-start:2f} сек")
    
