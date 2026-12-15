# Lite 6: write something by hand (manual mode), then the robot repeats it
# Recording and replay are done in joint space, so the pen does exactly the same path
import time
from xarm.wrapper import XArmAPI

IP = '192.168.1.189'            # robot IP
REC_TIME = 20                   # recording time [s]
DT = 0.02                       # sample time [s] (50 Hz)
MAX_STEP = 3                    # safety: biggest joint jump between samples [deg]

arm = XArmAPI(IP, is_radian=False)   # mm and degrees
arm.clean_error()
arm.motion_enable(enable=True)
arm.set_mode(0)
arm.set_state(0)
time.sleep(1)


def countdown(msg, n):
    for k in range(n, 0, -1):
        print(msg, k)
        time.sleep(1)


try:
    # 1) Manual mode: the robot only compensates its own weight
    arm.set_mode(2)
    arm.set_state(0)
    time.sleep(0.5)
    print('Manual mode. Hold the robot with the pen in the air.')
    countdown('Recording starts in', 5)

    # 2) Record the joint angles
    path = []
    t0 = time.time()
    while time.time() - t0 < REC_TIME:
        code, q = arm.get_servo_angle()
        path.append(list(q))
        time.sleep(DT)
    print('Recording finished:', len(path), 'samples. Lift the pen and let go of the robot.')

    # 3) Back to position mode (the robot holds its position)
    countdown('Robot locks in', 3)
    arm.set_mode(0)
    arm.set_state(0)
    time.sleep(0.5)
    countdown('Hands away! Replay in', 5)

    # 4) Lift 30 mm and go slowly to the first recorded pose
    arm.set_position(z=30, relative=True, speed=10, wait=True)
    arm.set_servo_angle(angle=path[0], speed=10, wait=True)

    # 5) Replay at the same rate (servo mode)
    arm.set_mode(1)
    arm.set_state(0)
    time.sleep(0.5)
    for k in range(1, len(path)):
        step = max(abs(a - b) for a, b in zip(path[k], path[k-1]))
        if step > MAX_STEP:
            print('Joint jump too big (%.1f deg), replay stopped' % step)
            break
        code = arm.set_servo_angle_j(angles=path[k])
        if code != 0:
            print('Robot error, code', code)
            break
        time.sleep(DT)
    print('Replay finished')

    # 6) Back to position mode and lift the pen
    arm.set_mode(0)
    arm.set_state(0)
    time.sleep(0.5)
    arm.set_position(z=30, relative=True, speed=10, wait=True)

except KeyboardInterrupt:
    print('Stopped by the user')
    arm.set_state(4)            # stop the motion

finally:
    arm.disconnect()