# -*- coding: utf-8 -*-
"""
Created on Mon Jul  3 14:33:49 2023

@author: Rik
"""

import wis_2_2_utilities as util
import wis_2_2_systems as systems
#import random
#import numpy as np

#set timestep
timestep = 2e-3




class controller():
  def __init__(self, target=0):
    pass
    
  def feedBack(self, observe):
    u=0
    return u
  
  


def main():
  model=systems.stacked_inverted_pendulum(num_pendulum = 2)
  control = controller()
  simulation = util.simulation(model=model,timestep=timestep)
  simulation.setCost()
  #simulation.max_duration = 600 #seconde

  while simulation.vis.Run():
      if simulation.time<simulation.max_duration:
        simulation.step()
        u = control.feedBack(simulation.observe())
        simulation.control(u)
        simulation.log()
      else:
        print('Ending visualisation...')
        simulation.vis.GetDevice().closeDevice()
        
  util.createGIF(simulation.filename+'.gif', simulation.frame_duration)
        
  




if __name__ == "__main__":
  main()