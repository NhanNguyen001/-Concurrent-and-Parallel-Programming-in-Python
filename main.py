import time
import threading.Thread

def calculate_sum_squares(n):
    sum_squares = 0
    for i in range(n):
        sum_squares += i**2
    
    print(sum_squares)

def sleep_a_litte(n):
    time.sleep(n)

def main():
    calc_start_time = time.time()
    
    current_threads = []
    
    for i in range(5):
        maximum_value = (i + 1) * 10000000
        t = threading.Thread(target=calculate_sum_squares, args=(maximum_value,))
        t.start()
        current_threads.append(t)

    # for i in range(len(current_threads)):
    #     current_threads[i].join()

    print(f"Calculation time:", round(time.time() - calc_start_time, 1))
    
    sleep_start_time = time.time()
    
    current_threads = []
    for seconds in range(1, 6):
        t = threading.Thread(target=sleep_a_litte, args=(seconds,))
        t.start()
        # t.join()

    print('Sleep took:', round(time.time() - sleep_start_time, 1))
    
if __name__ == "__main__":
    main()