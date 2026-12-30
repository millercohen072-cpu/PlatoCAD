import three
from wgpu.gui.auto import WgpuCanvas, run

canvas = WgpuCanvas(size = (640, 480), title = "cube")

render = three.WgpuRenderer(canvas, parameters = {"antialias": True})
render.init()

camera = three.PerspectiveCamera(70, 640 / 480, 0.01, 100)
camera.position.z = 1

scene = three.Scene()

geometry = three.BoxGeometry(0.2, 0.2, 0.2)
material = three.MeshNormalMaterial()

mesh = three.Mesh(geometry, material)
scene.add(mesh)

def uppity(event):
  mesh.rotation.x += 0.4
  mesh.rotation.y += 0.8
def downity(event):
  global k
  k = 1
  print(1)
canvas.add_event_handler(uppity, "pointer_down")
canvas.add_event_handler(downity, "pointer_up")

def loop():
    
    mesh.rotation.x += 0.01 * k
    mesh.rotation.y += 0.02 * k
    render.render(scene, camera)

render.setAnimationLoop(loop)

run()

#circle button image
import imageio.v3 as iio 
import matplotlib.pyplot as plt
image = iio.imread(r"E:\VSCodium\saves\PlatoCAD\images\Screenshot 2026-12-30 141740.png")

plt.imshow(image)
plt.axis("off")
plt.show()
#fixed jpg color switching bug by changing to png, just a imageio issue