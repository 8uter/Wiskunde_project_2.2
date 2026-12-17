# -*- coding: utf-8 -*-
"""
Created on Mon Jul  3 14:33:49 2023

@author: Rik
"""

import wis_2_2_utilities as util
import wis_2_2_systems as systems
#import wis_2_2_utilities_nochrono as util
#import wis_2_2_systems_nochrono as systems
#import random
import numpy as np
import control as ct

#set timestep
timestep = 2e-3

spring1 = 100
spring2 = 100
damping1 = 0
damping2 = -1
k1=spring1
k2=spring2
rho=700
size1=0.2
size2=0.2
c1=damping1
c2=damping2
m1=rho*size1**3
m2=rho*size2**3

class estimate_controller():
  def __init__(self, target=0):
    list_poles_feedback = [-2,-4,-6,-8]
    list_poles_estimate = [-2,-4,-6,-8]
    
    #initial estimate for the state:
    self.state_estimate = np.asarray([[0.],[0],[0],[0]])
    self.u = np.asarray([[0.]])

    self.matrix_A = np.array([[0,1,0,0],
                         [-(k1+k2)/m1,-(c1+c2)/m1, k2/m1, c2/m1],
                         [0,0,0,1],
                         [k2/m2, c2/m2,-k2/m2, -c2/m2]])
    
    self.matrix_B = np.array([[0],[1/m1],[0],[0]])
    
    #choose what to observe
    self.matrix_C = np.array([[0.,0,0,1]])
    
    #check the system
    con = ct.ctrb(self.matrix_A, self.matrix_B)
    if np.linalg.matrix_rank(con) == self.state_estimate.size:
      print('System is controlable')
    else:
      print('System is not controlable, expect errors')
    
    obs = ct.obsv(self.matrix_A, self.matrix_C)
    if np.linalg.matrix_rank(obs) == self.state_estimate.size:
      print('System is observable')
    else:
      print('System is not observable, expect errors')
    
    #construct gain matrices by pole placement
    self.matrix_gain_feedback=ct.place(self.matrix_A,self.matrix_B,list_poles_feedback)
    
    self.matrix_gain_estimate=ct.place(self.matrix_A.T,self.matrix_C.T,list_poles_estimate).T

  
  def updateEstimate(self, observe):
    y = self.matrix_C @ observe
    y_hat = self.matrix_C @ self.state_estimate
    
    self.state_estimate += timestep*(self.matrix_A @ self.state_estimate\
                                   + self.matrix_B @ self.u\
                                   + self.matrix_gain_estimate @ (y-y_hat))
    
  
  
  def feedBack(self, observe):
    self.updateEstimate(observe)
    
    self.u = -self.matrix_gain_feedback @ self.state_estimate
    return self.u 



def main():
  model=systems.mass_spring(spring_coef1=spring1,
                            damping_coef1=damping1, 
                            second_body=True, 
                            spring_coef2=spring1,
                            damping_coef2=damping1)
  
  control = estimate_controller()
  simulation = util.simulation(model=model,timestep=timestep)
  simulation.setCost()
  #simulation.max_duration = 600 #seconde
  simulation.GIF_toggle = False #set to false to avoid frame and GIF creation

  while simulation.vis.Run():
      if simulation.time<simulation.max_duration:
        simulation.step()
        u = control.feedBack(simulation.observe())
        simulation.control(u)
        simulation.logEstimate(control.state_estimate)
        simulation.log()
        simulation.refreshTime()
      else:
        print('Ending visualisation...')
        simulation.vis.GetDevice().closeDevice()
        
  simulation.writeData()
        
  




if __name__ == "__main__":
  main()