# Terrible awful no good library to get rid of
# import pyvista as pv
import numpy as np

#just activates without press
def on_button_click(pos):
    print('You pressed the button')

# pl = pv.Plotter()
# widget = pv.WidgetComponent(plotter = pl)

# wth why no typey in my keyword argument
# (insert megamind image) no typey???
#https://docs.pyvista.org/api/plotting/_autosummary/pyvista.renderwindowinteractor
#check track click position and potentially make psuedo buttons
#overall FIND A NEW LIBRARY
# interaction_event__: pv.InteractionEventType = 'end'
# widget.add_sphere_widget(
#     on_button_click,
#     center=(0, 0, 0),
#     radius=0.3,
#     theta_resolution=30,
#     phi_resolution=30,
#     color=None,
#     style='surface',
#     selected_color='pink',
#     indices=None,
#     pass_widget = False,
#     test_callback = True,
#     interaction_event = interaction_event__,
# )

# def make_cube():
#     x = np.linspace(-0.5, 0.5, 25)
#     grid = pv.StructuredGrid(*np.meshgrid(x, x, x))
#     surf = grid.extract_surface(algorithm = 'dataset_surface').triangulate().flip_faces()
#     return surf

# #Sphere Data
# r = 0.65
# c = (0, 0, 0)

# # Create example PolyData meshes for boolean operations
# sphere = pv.Sphere(radius = r, center = c)
# cube = make_cube()

# # Perform a boolean difference
# boolean = cube.boolean_difference(sphere)

# pl.add_mesh(boolean, color='darkgrey', smooth_shading=True, split_sharp_edges=True)
# pl.show()
# # boolean.plot(color='darkgrey', smooth_shading=True, split_sharp_edges=True)



# # make a button to setup a circle or cube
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

# Trying to use PysimpleGUI for buttons now???
# library
import PySimpleGUI as sg 
# circle button
circle_button = [sg.Button('Circle')]
#a bit confused on how this library is supposed to work not clear on simple buttons, and it is driving me insane

#testing the image for the circle button
import imageio.v3 as iio 
import matplotlib.pyplot as plt
image = iio.imread(r"E:\VSCodium\saves\PlatoCAD\images\Screenshot 2026-12-30 141740.png")

plt.imshow(image)
plt.axis("off")
plt.show()
#fixed jpg color switching bug by changing to png, just a imageio issue
