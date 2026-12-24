#!/usr/bin/python3
import os
from time import sleep
# import RPi.GPIO as gpio	# GPIO control module
import pybullet as p
import pybullet_data
from numpy import pi
from serial import Serial

# from support.ax12 import Ax12
# from support.servo import Servo

# ping
# setID
# move
# moveSpeed
# moveRW
# moveSpeedRW
# action
# setLedStatus
# setAngleLimit
# readPosition
# learnServos

RAD_TO_DEG = 180/pi
DISPL = 150 # displacement

if __name__ == '__main__' :

	try:
		physicsClient = p.connect(p.GUI) #or p.DIRECT for non-graphical version (don't render)
		p.setAdditionalSearchPath(pybullet_data.getDataPath())
		p.setGravity(0,0,-10)
		planeId = p.loadURDF("plane.urdf")
		dirname = os.path.dirname(__file__) # directory of the file in use
		filename = os.path.join(dirname, 'support/arm.urdf')

		startPos = [0,0,1]
		startOrientation = p.getQuaternionFromEuler([0,0,0])
		robotId = p.loadURDF(filename, startPos, startOrientation)
		num_joints = p.getNumJoints(robotId)
		print("number of joints = ", num_joints)
		for i in range(num_joints):
			print(p.getJointInfo(robotId, i))

		MaxForceId = p.addUserDebugParameter("MaxForce", 0, 5000, 5000)
		angleServo1TargetId = p.addUserDebugParameter(paramName="angleServo1", rangeMin=-pi, rangeMax=pi, startValue=0)
		angleServo2TargetId = p.addUserDebugParameter(paramName="angleServo2", rangeMin=-pi, rangeMax=pi, startValue=0)
		angleServo3TargetId = p.addUserDebugParameter(paramName="angleServo3", rangeMin=-pi, rangeMax=pi, startValue=0)

		# s = Servo()

		# s.setAngleLim(1, 140, 230)
		# s.setAngleLim(2, 135, 180)
		# s.setAngleLim(3, 130, 180)
		# s.printAngleLim()
		# s.printAngle()
	
		while(True):
			MaxForce = p.readUserDebugParameter(MaxForceId)
			angleServo1Target = p.readUserDebugParameter(angleServo1TargetId)
			angleServo2Target = p.readUserDebugParameter(angleServo2TargetId)
			angleServo3Target = p.readUserDebugParameter(angleServo3TargetId)
			p.setJointMotorControl2(bodyUniqueId=robotId, jointIndex=2, controlMode=p.POSITION_CONTROL, targetPosition=angleServo1Target, force=MaxForce)
			p.setJointMotorControl2(bodyUniqueId=robotId, jointIndex=4, controlMode=p.POSITION_CONTROL, targetPosition=angleServo2Target, force=MaxForce)
			p.setJointMotorControl2(bodyUniqueId=robotId, jointIndex=6, controlMode=p.POSITION_CONTROL, targetPosition=angleServo3Target, force=MaxForce)
			angle1 = int(angleServo1Target*RAD_TO_DEG + DISPL)
			angle2 = int(angleServo2Target*RAD_TO_DEG + DISPL)
			angle3 = int(angleServo3Target*RAD_TO_DEG + DISPL)
			# s.setAngle(1, angle1)
			# s.setAngle(2, angle2)
			# s.setAngle(3, angle3)
			# print("a1 = ", angle1)
			# print("a2 = ", angle2)
			# print("a3 = ", angle3)

			p.stepSimulation()
			sleep(1./240.)

	except KeyboardInterrupt:
		print("Exiting Program")
	
	except Exception as exception_error:
		print("Error occurred. Exiting Program")
		print("Error: " + str(exception_error))

	finally:
		# s.offLED()
		# s.ax.port.close()
		# gpio.cleanup()
		# Pos, Orn = p.getBasePositionAndOrientation(robotId)
		# print(Pos, Orn)
		p.disconnect()
		pass



# def control_joint_pos(body, joint, pos, max_vel=None, max_force=None):
# 	if max_vel is None:
# 		p.setJointMotorControl2(
# 				bodyIndex=body,
# 				jointIndex=joint,
# 				controlMode=p.POSITION_CONTROL,
# 				targetPosition=pos,
# 				force=max_force)
# 	else:
# 		p.setJointMotorControl2(
# 				bodyIndex=body,
# 				jointIndex=joint,
# 				controlMode=p.POSITION_CONTROL,
# 				targetPosition=pos,
# 				targetVelocity=max_vel,
# 				force=max_force)
