Im.Primo
3D scanning
Swift · Python · Meshmixer
Im.Primo
art/primo.svg
Turn a phone scan into a 3D model you can preview and prepare for printing.

I wanted to take a physical object, scan it with a phone and print a copy. The tricky part sits between the camera and the printer. A scan tells you where individual points are. A printer needs a surface that encloses a volume.

<iframe class="demo" src="https://www.youtube-nocookie.com/embed/HLnXVU77FOM" title="Im.Primo project demo" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

[Watch the Im.Primo demo on YouTube ↗](https://www.youtube.com/watch?v=HLnXVU77FOM)

## From points to a surface

Our Swift app captures a point cloud and lets the user inspect it before sending a PLY file to the Python backend. The backend processes the scan with Meshmixer and exports a triangle mesh in STL format for print preparation.

## Two views of the same object

The project also produces a USDZ model for previewing the result on the phone. That gives the user an opportunity to spot a missing feature before committing time and material to a print.

[Explore the mesh processing code →](https://github.com/TravHaran/Im.Primo/blob/master/PrimoEngine/mesh.py)
