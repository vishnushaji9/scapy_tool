from scapy.all import IP, ICMP, sr1
import os

# Create an IP packet
i = IP()
i.src = "192.168.25.50"       
i.dst = "192.168.24.84"    

# Create an ICMP packet
ic = ICMP()                    # default is Echo Request

# Send the packet and wait for 1 reply
response = sr1(i/ic, timeout=2)

# Display response
if response:
    response.show()
else:
    print("No response received")

