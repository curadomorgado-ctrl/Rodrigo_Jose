# Lite 6: ellipse in a horizontal plane (z constant) around the current position
import time
import math
from xarm.wrapper import XArmAPI

IP = '192.168.1.189'            # robot IP

# Ellipse
A = 50                          # semi-axis in x [mm]
B = 30                          # semi-axis in y [mm]
V = 30                          # max speed [mm/s]
T = 2*math.pi*max(A, B)/V       # time for one lap [s] (about 31 s)
LAPS = 2

arm = XArmAPI(IP, is_radian=False)   # mm and degrees
arm.clean_error()
arm.motion_enable(enable=True)
arm.set_mode(0)
arm.set_state(0)
time.sleep(1)

# Current position = centre of the ellipse
code, pose = arm.get_position()
X0, Y0, Z0, ROLL, PITCH, YAW = pose
print('Centre:', [round(p, 1) for p in pose])

# Simple safety checks before moving
assert A <= 80 and B <= 80, 'Ellipse too big'
assert Z0 >= 100, 'Too close to the table'

try:
    # 1) Go slowly to the first point of the ellipse (same z)
    arm.set_position(x=X0 + A, y=Y0, z=Z0, roll=ROLL, pitch=PITCH, yaw=YAW, speed=V, wait=True)

    # 2) Ellipse in servo mode, 100 Hz, z and orientation fixed
    arm.set_mode(1)
    arm.set_state(0)
    time.sleep(0.5)
    zmax = 0                    # biggest z error [mm]
    t0 = time.time()
    while time.time() - t0 < LAPS*T:
        t = time.time() - t0
        x = X0 + A*math.cos(2*math.pi*t/T)
        y = Y0 + B*math.sin(2*math.pi*t/T)
        code = arm.set_servo_cartesian([x, y, Z0, ROLL, PITCH, YAW])
        if code != 0:
            print('Robot error, code', code)
            break
        code, now = arm.get_position()
        zmax = max(zmax, abs(now[2] - Z0))
        time.sleep(0.01)
    print('Biggest z error during the ellipse: %.2f mm' % zmax)

    # 3) Back to position mode and to the centre
    arm.set_mode(0)
    arm.set_state(0)
    time.sleep(0.5)
    arm.set_position(x=X0, y=Y0, z=Z0, roll=ROLL, pitch=PITCH, yaw=YAW, speed=V, wait=True)

except KeyboardInterrupt:
    print('Stopped by the user')
    arm.set_state(4)            # stop the motion

finally:
    arm.disconnect()