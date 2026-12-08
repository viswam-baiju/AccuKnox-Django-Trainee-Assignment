
# AccuKnox Django Trainee Assignment

## Technologies Used
- Python 3.14.10
- Django 5.2.20
- SQLite3

## Part 1: Django Signals

### Question 1: Are Django signals synchronous or asynchronous?

Django signals execute synchronously by default when using Signal.send().

The caller waits until the connected receiver finishes execution before continuing to the next statement.

**Proof:** The test uses time.sleep(2) inside the receiver and verifies the execution order.

Test:
python manage.py test signals_demo.tests.SignalSynchronousExecutionTest.test_signal_runs_synchronously

### Question 2: Do Django signals run in the same thread as the caller?

Yes. By default, synchronous signal receivers execute in the same thread as the caller.

**Proof:** The test compares the thread ID of the caller and the signal receiver using threading.get_ident().

Test:
python manage.py test signals_demo.tests.SignalSynchronousExecutionTest.test_signal_runs_in_same_thread

### Question 3: Do Django signals run in the same database transaction as the caller?

A signal does not automatically create a separate database transaction.

When a signal is sent inside transaction.atomic(), database operations performed by its receiver participate in the active transaction on the same database connection.

**Proof:** The receiver creates a database record. The caller then forces a rollback. The test verifies that the receiver's database record is also rolled back.

Test:
python manage.py test signals_demo.tests.SignalSynchronousExecutionTest.test_signal_runs_in_same_database_transaction

## Part 2: Custom Classes in Python

### Rectangle Class

The Rectangle class accepts length and width as integer arguments.

It implements the iterator protocol using __iter__() and yield.

Example:

rectangle = Rectangle(10, 5)

for item in rectangle:
    print(item)

Output:

{'length': 10}
{'width': 5}

## Running the Project

1. Activate the virtual environment.
2. Install dependencies:

   pip install -r requirements.txt

3. Apply migrations:

   python manage.py migrate

4. Run all tests:

   python manage.py test -v 2

## Test Results

All six automated tests passed successfully.

