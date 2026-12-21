
class PIDController:
    def __init__(self, kp, ki, kd, integral_limit=None):
        self.kp = kp
        self.ki = ki
        self.kd = kd

        self.integral = 0.0
        self.previous_error = 0.0
        self.integral_limit = integral_limit

    def compute(self, setpoint, measured_value, dt):
        error = setpoint - measured_value

        self.integral += error * dt

        # Anti-Windup: limit nilai integral
        if self.integral_limit is not None:
            self.integral = max(
                -self.integral_limit,
                min(self.integral, self.integral_limit)
            )

        derivative = 0.0
        if dt > 0:
            derivative = (error - self.previous_error) / dt

        output = (
            self.kp * error
            + self.ki * self.integral
            + self.kd * derivative
        )

        self.previous_error = error

        return output


if __name__ == "__main__":
    pid = PIDController(
        kp=1.0,
        ki=0.1,
        kd=0.05,
        integral_limit=10
    )

    setpoint = 100
    measured_value = 80
    dt = 0.1

    output = pid.compute(setpoint, measured_value, dt)

    print("PID Controller with Anti-Windup")
    print("Setpoint:", setpoint)
    print("Measured Value:", measured_value)
    print("PID Output:", output)
    print("Integral Value:", pid.integral)
