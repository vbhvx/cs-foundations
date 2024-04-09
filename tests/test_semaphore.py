from concurrency.semaphore import CountingSemaphore

def test_semaphore():
    sem = CountingSemaphore(2)
    sem.acquire()
    sem.acquire()
    assert sem._value == 0
    sem.release()
    assert sem._value == 1
