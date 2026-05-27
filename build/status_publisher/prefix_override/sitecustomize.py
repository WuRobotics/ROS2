import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/adminubuntu/ROS2_TUTORIAL/chatp3_topic_practice/topic_practice_ws/install/status_publisher'
