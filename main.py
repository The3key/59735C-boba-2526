#region VEXcode Generated Robot Configuration
from vex import *
import urandom
import math

# Brain should be defined by default
brain=Brain()

# Robot configuration code


# wait for rotation sensor to fully initialize
wait(30, MSEC)


# Make random actually random
def initializeRandomSeed():
    wait(100, MSEC)
    random = brain.battery.voltage(MV) + brain.battery.current(CurrentUnits.AMP) * 100 + brain.timer.system_high_res()
    urandom.seed(int(random))
      
# Set random seed 
initializeRandomSeed()


def play_vexcode_sound(sound_name):
    # Helper to make playing sounds from the V5 in VEXcode easier and
    # keeps the code cleaner by making it clear what is happening.
    print("VEXPlaySound:" + sound_name)
    wait(5, MSEC)

# add a small delay to make sure we don't print in the middle of the REPL header
wait(200, MSEC)
# clear the console to make sure we don't have the REPL in the console
print("\033[2J")

#endregion VEXcode Generated Robot Configuration

# ------------------------------------------
# 
# 	Project:      VEXcode Project
#	Author:       VEX
#	Created:
#	Description:  VEXcode V5 Python Project
# 
# ------------------------------------------

# Library imports
from vex import *

# Begin project code
#region VEXcode Generated Robot Configuration
#----------------------------------
# 
# 	Project:      PROTOCOL 3
#	Author:       Zaim Sinclair
#	Created:
#	Description:  State-ready code. 
# 
# ------------------------------------------

# Library imports
from vex import *

# Begin project code
brain.screen.set_font(FontType.MONO12)
def printline(text):
    if "WARNING" in text:
        type = "warn"
    elif "ERROR" in text:
        type = "err"
    else:
        type = "norm"


    if type == "norm":
        brain.screen.set_pen_color(Color.WHITE)
        brain.screen.print(str(text))
        brain.screen.next_row()
    if type == "warn":
        brain.screen.set_pen_color(Color.YELLOW)
        brain.screen.print(str(text))
        brain.screen.next_row()
    if type == "err":
        brain.screen.set_pen_color(Color.RED)
        brain.screen.print(str(text))
        brain.screen.next_row()
        





lm1 = Motor(Ports.PORT15,GearSetting.RATIO_6_1, True)
lm2 = Motor(Ports.PORT16,GearSetting.RATIO_6_1, False)
lm3 = Motor(Ports.PORT17,GearSetting.RATIO_6_1, False)
lmg = MotorGroup(lm1,lm2,lm3)

#Right side of the drive train. defines the motors and makes a motor group
rm1 = Motor(Ports.PORT18,GearSetting.RATIO_6_1, True)
rm2 = Motor(Ports.PORT19,GearSetting.RATIO_6_1, True)
rm3 = Motor(Ports.PORT20,GearSetting.RATIO_6_1, False)
rmg = MotorGroup(rm1,rm2,rm3)

#Intake. Defines the motors that it uses and adds it into a group
lower_intake = Motor(Ports.PORT9,GearSetting.RATIO_6_1, False)
upper_intake = Motor(Ports.PORT10,GearSetting.RATIO_6_1, False)
intakemg = MotorGroup(lower_intake,upper_intake)

motors = [lm1,lm2,lm3,rm1,rm2,rm3,lower_intake,upper_intake]

#Pneumatics.
intakeblock = DigitalOut(brain.three_wire_port.g)
toung = DigitalOut(brain.three_wire_port.a)
wing = DigitalOut(brain.three_wire_port.b)

#defining Inertial and creates the drivetrain with the inertial 
i1 = Inertial(Ports.PORT8)
d = SmartDrive(lmg,rmg,i1)

#defines controller. If we have more than one, add another one and define it as SECONDARY
controller1 = Controller(PRIMARY)


intakeblock.set(True)
blocker_down = True
printline("Starting up")
def check_motor_temp():
    for motor in motors:
            #if motor.efficiency() < 50:
            #    printline("WARNING: " + str(motor) + " efficiency is " + str(motor.efficiency()))
            if motor.temperature() > 45:
                printline("WARNING: " + str(motor) + " temp (C) is " + str(motor.temperature()))
                if motor.temperature() > 54:
                    printline("ERROR: " + str(motor) + " temp (C) is " + str(motor.temperature()))
                    return(printline("ERROR"))
                    brain.program_stop()
        

                


def auton():
    #d.turn_for(LEFT,90,DEGREES)
    pass


def drivecode():
    

    #blocker. Because we cant get the value directly, i have a boolian in place
    if controller1.buttonX.pressing():
        intakeblock.set(True)
        blocker_down = True
    if controller1.buttonB.pressing():
        blocker_down = False
        intakeblock.set(False)


    #toung control
    if controller1.buttonL2.pressing():
        toung.set(True)
    if controller1.buttonL1.pressing():
        toung.set(False)
    
    if controller1.buttonB.pressing():
        wing.set(True)
    elif controller1.buttonA.pressing():
        wing.set(False)

    #speed controls
    if controller1.buttonRight.pressing():
        if speed == 3:
            speed = 2
            controller1.screen.print("Fast")
            
        if speed == 2:
            speed = 3
            controller1.screen.print("Slow")
    


    #Intake, only uses lower motor if the block is down 
    if controller1.buttonR1.pressing():
        if intakeblock.value()==False:
            lower_intake.spin(FORWARD,100,PERCENT)
        else:
            intakemg.spin(FORWARD,100,PERCENT)
    elif controller1.buttonR2.pressing():
        intakemg.spin(REVERSE, 75, PERCENT)
    else:
        intakemg.stop()

    #controls each side diffrently; in this case, it uses both joysticks
    drive_right =  controller1.axis3.position() + controller1.axis1.position()
    drive_left = controller1.axis3.position()  - controller1.axis1.position()

    #changes the robots speed based off of the speed valuable. 
    lmg.spin(REVERSE,-1 * drive_left / speed,PERCENT)
    rmg.spin(REVERSE,-1* drive_right / speed ,PERCENT)






check_motor_temp()
#Calibrate sensor; 
#!!!!!!!!!!!!!!!!!!!WILL HANG UNTIL FINISHED!!!!!!!!!!!!!!!!!!!
i1.calibrate()

printline("CALIBRATING: PLEASE HOLD.")
speed = 2
if i1.is_calibrating():
    wait(0.1,SECONDS)

    printline("CALIBRATION SUCCESSFUL!!!")

intakemg.set_velocity(100,PERCENT)

comp = Competition(drivecode, auton)
