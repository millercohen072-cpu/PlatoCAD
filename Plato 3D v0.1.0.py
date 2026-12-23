import pyvista as pv
import numpy as np

def make_cube():
    x = np.linspace(-0.5, 0.5, 25)
    grid = pv.StructuredGrid(*np.meshgrid(x, x, x))
    surf = grid.extract_surface().triangulate().flip_faces()
    return surf

#Sphere Data
radius = 0.65
center = (0, 0, 0)

# Create example PolyData meshes for boolean operations
sphere = pv.Sphere(radius, center)
cube = make_cube()

# Perform a boolean difference
boolean = cube.boolean_difference(sphere)
boolean.plot(color='darkgrey', smooth_shading=True, split_sharp_edges=True)





# #make a button to setup a circle or cube
# # Source - https://stackoverflow.com/q/6920302
# # Posted by Jack, modified by community. See post 'Timeline' for change history
# # Retrieved 2026-12-21, License - CC BY-SA 4.0

# import tkinter as tk

# def on_button_click():
#     print('You pressed the button')

# window = tk.Tk()
# window.geometry('300x300')

# button =tk.Button(window, text="Circle", command=on_button_click)
# button.pack()

# window.mainloop()
# #working example but needs to be integrated into the same window as the 3d model

# #Overall thinking process should be: get circle and square to work-> make circle and square button-> get into the user filling in needed details -> editing name and position of square and circle buttons -> save as stl, etc. ->other basic shapes -> add shape customaization -> add UI customization -> get into other features and QoL stuff
