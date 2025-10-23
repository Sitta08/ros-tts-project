#!/usr/bin/env python3
import rospy
from std_msgs.msg import String
import serial

def main():
    rospy.init_node("arduino_sensor", anonymous=True)
    pub = rospy.Publisher("word", String, queue_size=10)

    try:
        # *** แก้ Port ให้ตรงกับของคุณ ***
        ser = serial.Serial('/dev/ttyUSB0', 9600, timeout=1) 
    except Exception as e:
        rospy.logerr("Failed to connect to Arduino: %s", e)
        return

    rospy.loginfo("Arduino sensor node started... (V3 - Cooldown)")

    # --- ตั้ง Cooldown ให้นานพอ (เช่น 25 วินาที) ---
    cooldown_duration = rospy.Duration(25.0) 
    last_press_time = rospy.Time(0)
    rate = rospy.Rate(10) # 10 Hz

    while not rospy.is_shutdown():
        if ser.in_waiting > 0:
            try:
                line = ser.readline().decode('utf-8').strip()

                if line == '1':
                    now = rospy.Time.now()
                    if (now - last_press_time) > cooldown_duration:

                        # --- พูดคำที่ Hardcode ไว้ ---
                        pub.publish("ปุ่มถูกกดแล้วครับ")
                        rospy.loginfo("Button PRESSED! Publishing... (Cooldown Started)")

                        last_press_time = now 
            except Exception as e:
                rospy.logerr("Error reading serial data: %s", e)
        rate.sleep()

if __name__ == "__main__":
    try:
        main()
    except rospy.ROSInterruptException:
        pass
