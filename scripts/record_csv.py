#!/usr/bin/env python3
import rospy
import csv
import os
from std_msgs.msg import String
from datetime import datetime

def callback(msg):
    # Get the current timestamp
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S.%f')

    # Define the CSV file path
    # !!! 
    # !!! **สำคัญ: เปลี่ยน /home/rosrbe/ เป็น home directory ของคุณ**
    # !!! เช่น /home/YOUR_USERNAME/Documents/record.csv
    # !!!
    file_path = "/home/sitta/Documents/record.csv"

    try:
        # Open the file in append mode and write the data
        with open(file_path, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([timestamp, msg.data])
        rospy.loginfo(f"Recorded: [{timestamp}] {msg.data}")
    except Exception as e:
        rospy.logerr(f"Failed to write to CSV: {e}")

def csv_record_node():
    # Initialize the node
    rospy.init_node('csv_record', anonymous=True)
    # Subscribe to the /word topic
    rospy.Subscriber("/word", String, callback)
    rospy.loginfo("csv_record node started. Listening to /word topic...")
    # Keep the node running
    rospy.spin()

if __name__ == "__main__":
    try:
        csv_record_node()
    except rospy.ROSInterruptException:
        pass
