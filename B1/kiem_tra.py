
import subprocess
import sys
import unittest

from tong_dai import (
    LinkedQueue,
    make_queue,
    waiting,
    add_call,
    receive_call,
    next_call,
    valid_phone
)


class TestLinkedQueue(unittest.TestCase):
    def test_queue_operations(self):
        queue = LinkedQueue()

        queue.enqueue("A")
        queue.enqueue("B")

        self.assertEqual(queue.size(), 2)
        self.assertEqual(queue.peek(), "A")
        self.assertEqual(queue.dequeue(), "A")
        self.assertEqual(queue.dequeue(), "B")
        self.assertTrue(queue.is_empty())
        self.assertIsNone(queue.head)
        self.assertIsNone(queue.tail)

        queue.enqueue("C")

        self.assertEqual(queue.peek(), "C")
        self.assertIs(queue.head, queue.tail)

    def test_empty_queue(self):
        queue = LinkedQueue()

        with self.assertRaisesRegex(IndexError, "hàng đợi rỗng"):
            queue.dequeue()

        with self.assertRaisesRegex(IndexError, "hàng đợi rỗng"):
            queue.peek()


class TestCallBusiness(unittest.TestCase):
    def test_sample_queue(self):
        queue = make_queue()

        self.assertEqual(queue.size(), 3)
        self.assertEqual(
            [call["code"] for call in waiting(queue)],
            ["CG001", "CG002", "CG003"]
        )

    def test_add_and_duplicate_phone(self):
        queue = make_queue()

        success, call = add_call(queue, "0977555888")

        self.assertTrue(success)
        self.assertEqual(call["code"], "CG004")
        self.assertEqual(queue.size(), 4)

        success, message = add_call(queue, "0977555888")

        self.assertFalse(success)
        self.assertIn("đang chờ", message)
        self.assertEqual(queue.size(), 4)

    def test_phone_validation(self):
        self.assertTrue(valid_phone("0901234567"))
        self.assertFalse(valid_phone("901234567"))
        self.assertFalse(valid_phone("09012345678"))
        self.assertFalse(valid_phone("09012345ab"))
        self.assertFalse(valid_phone("1901234567"))

    def test_peek_does_not_remove(self):
        queue = make_queue()

        first = next_call(queue)
        second = next_call(queue)

        self.assertEqual(first, second)
        self.assertEqual(queue.size(), 3)

    def test_recall_after_received(self):
        queue = make_queue()

        first = receive_call(queue)

        self.assertEqual(first["code"], "CG001")

        success, call = add_call(queue, "0901234567")

        self.assertTrue(success)
        self.assertEqual(call["code"], "CG004")

    def test_receive_all_then_enqueue(self):
        queue = make_queue()

        queue.dequeue()
        queue.dequeue()
        queue.dequeue()

        self.assertTrue(queue.is_empty())
        self.assertIsNone(queue.head)
        self.assertIsNone(queue.tail)

        success, call = add_call(queue, "0977555888")

        self.assertTrue(success)
        self.assertEqual(call["code"], "CG004")
        self.assertEqual(queue.size(), 1)
        self.assertIs(queue.head, queue.tail)


class TestMainCLI(unittest.TestCase):
    def test_cli_output(self):
        user_input = "\n".join([
            "1",
            "4",
            "4",
            "2",
            "0901234567",
            "2",
            "123",
            "2",
            "0977555888",
            "3",
            "3",
            "3",
            "3",
            "2",
            "0901234567",
            "5"
        ])

        result = subprocess.run(
            [sys.executable, "main.py"],
            input=user_input,
            text=True,
            capture_output=True,
            timeout=10
        )

        output = result.stdout

        self.assertEqual(result.returncode, 0)
        self.assertIn("Đang chờ: 3 cuộc gọi", output)
        self.assertIn(
            "Tiếp theo: CG001 (0901234567)",
            output
        )
        self.assertIn(
            "Số điện thoại đang chờ, không thể xếp thêm.",
            output
        )
        self.assertIn("Số điện thoại không hợp lệ.", output)
        self.assertIn(
            "Đã xếp CG004 (0977555888), vị trí 4.",
            output
        )
        self.assertIn(
            "Đang nghe CG001 (0901234567).",
            output
        )
        self.assertIn("Hàng đợi rỗng.", output)
        self.assertIn("Đã thoát chương trình.", output)

        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)
