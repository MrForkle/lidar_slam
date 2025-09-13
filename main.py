import serial
import struct



uart = serial.Serial("/dev/ttyUSB0",
baudrate=230400,
bytesize=serial.EIGHTBITS,  # Data bits: 5, 6, 7, or 8
stopbits=serial.STOPBITS_ONE,  # Stop bits: ONE, ONE_POINT_FIVE, or TWO
parity=serial.PARITY_NONE,    # Parity: NONE, EVEN, ODD, MARK, SPACE
timeout=3
)
uart.read_until(b'54')
print(uart.read_until(b'54'))
print(uart.read_until(b'54'))