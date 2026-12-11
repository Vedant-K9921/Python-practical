import asyncio
import threading
import time

# ==========================================
# 1. MULTITHREADING BASICS (Thread, start, join, sleep)
# ==========================================
def demo_multithreading_basics():
    print("\n--- 1. Multithreading Basics ---")

    def basic_task():
        print("Thread is running")

    t1 = threading.Thread(target=basic_task)
    t1.start()
    t1.join()
    print("Main Program Ends")

    def countdown_task():
        for i in range(3):
            print("Countdown:", i)
            time.sleep(0.5)

    t2 = threading.Thread(target=countdown_task)
    t2.start()
    t2.join()
    print("Main Thread Ends")


# ==========================================
# 2. MULTIPLE THREADS & ARGUMENTS (args)
# ==========================================
def demo_multiple_threads_and_args():
    print("\n--- 2. Multiple Threads & Arguments ---")

    # 2a. Numbers and alphabets
    def numbers():
        for i in range(1, 6):
            print("Number:", i)
            time.sleep(0.3)

    def alphabets():
        for ch in ["A", "B", "C", "D", "E"]:
            print("Alphabet:", ch)
            time.sleep(0.4)

    t_num = threading.Thread(target=numbers)
    t_alpha = threading.Thread(target=alphabets)
    t_num.start()
    t_alpha.start()
    t_num.join()
    t_alpha.join()
    print("Finished numbers & alphabets")

    # 2b. Even and odd numbers
    def even():
        for i in range(2, 11, 2):
            print("Even:", i)
            time.sleep(0.2)

    def odd():
        for i in range(1, 10, 2):
            print("Odd:", i)
            time.sleep(0.2)

    t_even = threading.Thread(target=even)
    t_odd = threading.Thread(target=odd)
    t_even.start()
    t_odd.start()
    t_even.join()
    t_odd.join()
    print("Number Generation Completed")

    # 2c. Passing arguments via args tuple
    def square(num):
        print(f"Square: {num * num}")
        time.sleep(0.3)

    def cube(num):
        print(f"Cube: {num * num * num}")
        time.sleep(0.4)

    t_sq = threading.Thread(target=square, args=(4,))
    t_cb = threading.Thread(target=cube, args=(4,))
    t_sq.start()
    t_cb.start()
    t_sq.join()
    t_cb.join()
    print("Done!")

    # 2d. Online shopping workflow with three threads
    def product_search():
        print("Searching products...")
        time.sleep(0.4)
        print("Products found successfully.")

    def add_to_cart():
        print("Adding product to cart...")
        time.sleep(0.5)
        print("Product added to cart successfully.")

    def payment_processing():
        print("Processing payment...")
        time.sleep(0.6)
        print("Payment completed successfully.")

    print("Online Shopping Started...")
    t_search = threading.Thread(target=product_search)
    t_cart = threading.Thread(target=add_to_cart)
    t_pay = threading.Thread(target=payment_processing)
    t_search.start()
    t_cart.start()
    t_pay.start()
    t_search.join()
    t_cart.join()
    t_pay.join()
    print("Order placed successfully.\nThank you for shopping!")

    # 2e. Music, download, and chat threads
    def music():
        print("Playing Music")
        time.sleep(0.3)

    def download():
        print("Downloading")
        time.sleep(0.2)

    def chat():
        print("Chatting")
        time.sleep(0.1)

    t_music = threading.Thread(target=music)
    t_down = threading.Thread(target=download)
    t_chat = threading.Thread(target=chat)
    for t in (t_music, t_down, t_chat):
        t.start()
    for t in (t_music, t_down, t_chat):
        t.join()


# ==========================================
# 3. THREAD SYNCHRONIZATION WITH LOCK
# ==========================================
def demo_thread_synchronization():
    print("\n--- 3. Thread Synchronization with Lock ---")

    orders_processed = 0
    lock = threading.Lock()

    def verify_order():
        nonlocal orders_processed
        for i in range(3):
            print(f"{threading.current_thread().name}: Verifying Order {i + 1}")
            time.sleep(0.3)
            with lock:
                orders_processed += 1

    def process_payment():
        nonlocal orders_processed
        for i in range(3):
            print(f"{threading.current_thread().name}: Processing Payment {i + 1}")
            time.sleep(0.2)
            with lock:
                orders_processed += 1

    def update_inventory():
        nonlocal orders_processed
        for i in range(3):
            print(f"{threading.current_thread().name}: Updating Stock {i + 1}")
            time.sleep(0.25)
            with lock:
                orders_processed += 1

    t1 = threading.Thread(target=verify_order, name="Verification Thread")
    t2 = threading.Thread(target=process_payment, name="Payment Thread")
    t3 = threading.Thread(target=update_inventory, name="Inventory Thread")

    t1.start()
    t2.start()
    t3.start()

    t1.join()
    t2.join()
    t3.join()

    print("\nAll threads completed.")
    print("Total Operations Processed:", orders_processed)


# ==========================================
# 4. ASYNCIO BASICS (async / await)
# ==========================================
async def demo_asyncio_basics():
    print("\n--- 4. Asyncio Basics ---")

    async def greet():
        print("Hello")
        await asyncio.sleep(0.5)
        print("Welcome to Asyncio")

    async def async_vs_threading():
        print("This is ")
        await asyncio.sleep(0.3)
        print("asynchronous programming")
        await asyncio.sleep(0.4)
        print("and not multi-threading")

    async def simple_example():
        print("Task started")
        await asyncio.sleep(0.4)
        print("Task completed")

    await greet()
    await async_vs_threading()
    await simple_example()


# ==========================================
# 5. SYNC VS ASYNC EXECUTION & ASYNCIO.GATHER()
# ==========================================
async def demo_sync_vs_async_and_gather():
    print("\n--- 5. Synchronous vs Asynchronous & asyncio.gather() ---")

    # Synchronous execution
    def sync_task(name):
        print(f"{name} started (sync)")
        time.sleep(0.3)
        print(f"{name} completed (sync)")

    sync_task("Task1")
    sync_task("Task2")
    sync_task("Task3")

    # Asynchronous execution with gather
    async def async_task(name):
        print(f"{name} started (async)")
        await asyncio.sleep(0.5)
        print(f"{name} completed (async)")

    await asyncio.gather(
        async_task("Task1"),
        async_task("Task2"),
        async_task("Task3"),
    )

    # Gathering results
    async def square(n):
        await asyncio.sleep(0.3)
        return n * n

    results = await asyncio.gather(square(2), square(3), square(4))
    print("Gathered squares:", results)

    # Student attendance system
    async def mark_attendance(student):
        print(f"Marking attendance for {student}")
        await asyncio.sleep(0.4)
        print(f"{student} completed")

    await asyncio.gather(
        mark_attendance("A"),
        mark_attendance("B"),
        mark_attendance("C"),
    )

    # I/O-bound simulated tasks
    async def func1():
        print("Function 1 started..")
        await asyncio.sleep(0.4)
        print("Function 1 Ended")

    async def func2():
        print("Function 2 started..")
        await asyncio.sleep(0.6)
        print("Function 2 Ended")

    async def func3():
        print("Function 3 started..")
        await asyncio.sleep(0.2)
        print("Function 3 Ended")

    await asyncio.gather(func1(), func2(), func3())
    print("Main Ended..")


# ==========================================
# 6. COROUTINES & ASYNCIO.CREATE_TASK()
# ==========================================
async def demo_coroutines_and_create_task():
    print("\n--- 6. Coroutines & asyncio.create_task() ---")

    async def fn2():
        await asyncio.sleep(0.2)
        print("two")
        await asyncio.sleep(0.5)
        print("three")

    # Sequential await
    async def main_sequential():
        print("one")
        await asyncio.sleep(0.2)
        await fn2()
        print("four")
        await asyncio.sleep(0.2)
        print("five")
        await asyncio.sleep(0.2)

    await main_sequential()

    # Scheduled concurrently with create_task
    async def main_create_task():
        task = asyncio.create_task(fn2())
        print("one")
        print("four")
        await asyncio.sleep(0.4)
        print("five")
        await asyncio.sleep(0.4)
        await task

    await main_create_task()


async def run_all_async():
    await demo_asyncio_basics()
    await demo_sync_vs_async_and_gather()
    await demo_coroutines_and_create_task()


if __name__ == "__main__":
    demo_multithreading_basics()
    demo_multiple_threads_and_args()
    demo_thread_synchronization()
    asyncio.run(run_all_async())