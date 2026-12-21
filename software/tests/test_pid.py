
import unittest
from software.pid.pid_controller import PIDController


class TestPIDController(unittest.TestCase):

    def test_proportional_control(self):
        pid = PIDController(kp=1.0, ki=0.0, kd=0.0)

        output = pid.compute(100, 80, 0.1)

        self.assertAlmostEqual(output, 20.0)

    def test_integral_control(self):
        pid = PIDController(kp=0.0, ki=1.0, kd=0.0)

        output = pid.compute(100, 80, 0.1)

        self.assertAlmostEqual(output, 2.0)

    def test_derivative_control(self):
        pid = PIDController(kp=0.0, ki=0.0, kd=1.0)

        output = pid.compute(100, 80, 0.1)

        self.assertAlmostEqual(output, 200.0)

    def test_zero_error(self):
        pid = PIDController(kp=1.0, ki=0.0, kd=0.0)

        output = pid.compute(100, 100, 0.1)

        self.assertAlmostEqual(output, 0.0)


if __name__ == "__main__":
    unittest.main()
