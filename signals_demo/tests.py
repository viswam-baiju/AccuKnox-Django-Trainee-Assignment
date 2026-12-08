
import time
import threading

from django.test import TransactionTestCase
from django.db import transaction

from .signals import demo_signal
from .models import SignalLog


class SignalSynchronousExecutionTest(TransactionTestCase):

    # Question 1: Signals execute synchronously
    def test_signal_runs_synchronously(self):

        execution_order = []

        def receiver(sender, **kwargs):
            execution_order.append("Receiver started")

            time.sleep(2)

            execution_order.append("Receiver finished")

        demo_signal.connect(receiver, weak=False)

        try:
            execution_order.append("Before signal")

            demo_signal.send(sender=self.__class__)

            execution_order.append("After signal")

        finally:
            demo_signal.disconnect(receiver)

        self.assertEqual(
            execution_order,
            [
                "Before signal",
                "Receiver started",
                "Receiver finished",
                "After signal"
            ]
        )

    # Question 2: Signals execute in the same thread
    def test_signal_runs_in_same_thread(self):

        caller_thread_id = threading.get_ident()

        receiver_thread_id = None

        def receiver(sender, **kwargs):
            nonlocal receiver_thread_id

            receiver_thread_id = threading.get_ident()

        demo_signal.connect(receiver, weak=False)

        try:
            demo_signal.send(sender=self.__class__)

        finally:
            demo_signal.disconnect(receiver)

        self.assertEqual(
            caller_thread_id,
            receiver_thread_id
        )

    # Question 3: Signal receiver participates in caller's transaction
    def test_signal_runs_in_same_database_transaction(self):

        def receiver(sender, **kwargs):

            SignalLog.objects.create(
                message="Created by signal receiver"
            )

        demo_signal.connect(receiver, weak=False)

        try:
            with self.assertRaises(RuntimeError):

                with transaction.atomic():

                    demo_signal.send(sender=self.__class__)

                    self.assertTrue(
                        SignalLog.objects.filter(
                            message="Created by signal receiver"
                        ).exists()
                    )

                    raise RuntimeError("Force transaction rollback")

        finally:
            demo_signal.disconnect(receiver)

        self.assertFalse(
            SignalLog.objects.filter(
                message="Created by signal receiver"
            ).exists()
        )

