from machine import Pin, PWM, time_pulse_us
from time import sleep
from time import time

####colorsensor  
start_time = time()

S0 = Pin(2, Pin.OUT)
S1 = Pin(3, Pin.OUT)
S2 = Pin(4, Pin.OUT)
S3 = Pin(5, Pin.OUT)
OUT = Pin(19, Pin.IN)

S0.value(1)
S1.value(0)

S2.value(0)
S3.value(0)

THRESHOLD = 380


def read_IR_pulse():
    
    try:
        pulse = time_pulse_us(OUT, 0, 100000)
        return pulse
    except OSError:
        return None
    
    
#####    
total_count = 0
black_number = 0
white_number = 0

####servo  

CLOSED_1 = 70
OPEN_1 = 180
CLOSED_2 = 180
OPEN_2 = 90
    
first_gate = PWM(Pin(18))
second_gate = PWM(Pin(16))
white_gate = PWM(Pin(10))
black_gate = PWM(Pin(11))

first_gate.freq(50)
second_gate.freq(50)
white_gate.freq(50)
black_gate.freq(50)



def servo_angle(servo, angle):
    min_duty = 1638
    max_duty = 8192
    duty = int(min_duty + (angle / 180)*(max_duty - min_duty))
    servo.duty_u16(duty)

servo_angle(first_gate, CLOSED_1)
servo_angle(second_gate, CLOSED_1)
servo_angle(white_gate, CLOSED_2)
servo_angle(black_gate, CLOSED_1)
  
####ultrasonic  
TRIG = Pin(20, Pin.OUT)
ECHO = Pin(21, Pin.IN)
D_THRESHOLD = 6


####led

led1 = Pin(12, Pin.OUT)
led2 = Pin(7, Pin.OUT)
led3 = Pin(6, Pin.OUT)
led4 = Pin(8, Pin.OUT)

led1.off()
led2.off()
led3.off()
led4.off()
    
####buzzer
    
buzzer = PWM(Pin(9))
buzzer.duty_u16(0)




####maincode  
  
for i in range(10):
    
    
    servo_angle(first_gate, OPEN_1)
    sleep(0.5)
    servo_angle(first_gate, CLOSED_1)
    sleep(0.3)

    servo_angle(second_gate, OPEN_1)
    
    
    
    for j in range(80):
        
        TRIG.value(0)
        sleep(0.001)
    
        TRIG.value(1)
        sleep(0.00001)
        TRIG.value(0)
    
        try:
            duration = time_pulse_us(ECHO, 1, 8000)
            distance = (duration * 0.0343) / 2

            if distance > D_THRESHOLD:
                total_count += 1

                if total_count >= 2:
                    led1.on()
                if total_count >= 4:
                    led2.on()
                if total_count >= 6:
                    led3.on()
                if total_count >= 8:
                    led4.on()

                if total_count == 10:
                    
                    for k in range(5):
                        led1.on()
                        led2.on()
                        led3.on()
                        led4.on()
                        sleep(0.25)

                        led1.off()
                        led2.off()
                        led3.off()
                        led4.off()
                        sleep(0.25)
                break
    
        except OSError:
            print("ultrasonic error")

        sleep(0.01)

    servo_angle(second_gate, CLOSED_1)
    sleep(0.5)
    
    
    
    
    sleep(2.0)
    pulse = read_IR_pulse()
    if pulse is None:
        color = "error"
    elif pulse > THRESHOLD:
        color = "black"
    else:
        color = "white"
        
    #print("pulse:", pulse)
    print("\n"*50)
    print("Color of the Ball:", color)
    sleep(2.0)
    
    if color == "white":
        sleep(1.0)
        buzzer.freq(1200)
        buzzer.duty_u16(30000)
        sleep(1.0)
        buzzer.duty_u16(0)
        servo_angle(white_gate, OPEN_2)
        sleep(0.7)
        servo_angle(white_gate, CLOSED_2)
        sleep(0.3)
        white_number += 1
    elif color == "black":
        sleep(1.0)
        buzzer.freq(800)
        buzzer.duty_u16(30000)
        sleep(1.0)
        buzzer.duty_u16(0)
        servo_angle(black_gate, OPEN_1)
        sleep(0.7)
        servo_angle(black_gate, CLOSED_1)
        sleep(0.3)
        black_number += 1
    else:
        print("error")
    
    elapsed_time = time() - start_time
    total_number = black_number + white_number
    print(f"Total Sorted Balls:{total_number}")
    print(f"Sorted Black Balls:{black_number}")
    print(f"Sorted White Balls:{white_number}")
    print(f"Elapsed Time:{elapsed_time} seconds")
    sleep(1)