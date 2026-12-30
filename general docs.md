# program components

- UI: system that draws 2d graphics to the window (rendering the UI), and registers mouse clicks and keypresses to the appropriate action (making the UI interactive). End goal is that the user can customize the layout and available buttons.
- Modeling: system that can create and modify 3d objects, in a format that can be coverted into a mesh to be rendered to the screen
- Scripting: system that allows for custom user scripts to perform certain actions, like modeling actions, and each action can be mapped to a button in the UI. Scripts should be able to be live updated.
- Console: used for controlling the software through text-based commands. Should be able to interact with any part of the software. Also we can totally give this extra QoL features that most application consoles usually don't have.
- Custom UI layout imports and exports. Should use some form of layout file, which describes the user's customized ui and includes any custom scripts that work with it.
- Settings menus: a robust system that allows for stylistic customization, and customization of the behavior of different parts of the program. May also allow for exports and imports of settings files.
- More: dont know, havent gotten there yet

## other

- buttons includes any regular button presses as well as number inputs, sliders, checkboxes, selection menus, other types of mouse inputs, or whatever else is supposed to be interactive.

- do we want to make our own scripting language suited to this, or should we try to integrate some existing scripting language? i think creating our own simple language tailored to what we need would be more efficient than trying to wrangle down a complex, existing language, and i think i could give it a shot.