The SSC (server side compute) component provides support for batch rendering and server-side rendering.

# Batch rendering

## Scripts
`render.js --id <id>` - Renders an asset using an asset id.

`render-file.js --input <filename>` - Renders an asset from file.

`scn2img.js --limit <n> --cameras <camfile> --id <sceneId>` - Renders a scene using viewpoints specified in a (gaps) camera file.

## Options

### Shared options for all scripts
```
    # Rendering options
    --use_ambient_occlusion [flag]  Use ambient occlusion or not
    --lights [flag]                 Whether to use lights

    # Image options
    --width <width>                 Image width [default: 1000]
    --height <height>               Image height [default: 1000]
    --compress_png                  Compress PNG output using pngquant

    # Coloring and semantic segmentation options 
    --color_by <color_by>           Recoloring scheme 
    --color <color>                 Color when coloring by color
    --encode_index [flag]           Encode color index directly
    --write_index [flag]            Output index to file
    --index <filename>              Input index to use for consistent encoding
    --object_index <filename>       Input index to use for object ids
```

### Shared options for `render.js` and `render-file.js`
```
    --render_all_views              Render all canonical views
    --render_turntable              Render a sequence of turntable images and a video
    --turntable_step <degrees>      Degrees to step for each turntable step
```

### Generating turntable views
Use `--render_turntable` to generate turntable views of the asset.

### Semantic segmentation and coloring

Use `--color_by` to color the model/scene in exciting new ways.  By default, the colors used will be colors selected for human interpretation of the scene.  To generate semantic segmentation images for training, use the `--encode_index` option along with the `--write_index <filename>` to export the mapping from an encoded RGB png to the labels.  Existing mappings can be imported using the `--index` option. 

The index of the object instance is encoded as a integer in the RGB (with R as highest bits and B as the lowest) channels in the image (the image itself is RGBA).   The index starts from 0 (for unknown) and goes up (the R will never be reached).  When encoding object parts, the part index is encoded in the R channel.  
If the pixel is outside of the scene, it has a alpha value of 0, otherwise the alpha is 255.

```
objectId - Color object by unique instance id
objectMaterialId - Color object parts by unique instance id and material 
objectPartId  - Color object parts by unique instance id and part id
objectPartLabel - Color object parts by part label
modelId - Color object by model id
material - Color object by material
category - Color object by material
roomType - Color objects by room type
depth
normal
wireframe
color - Color everything a single color
```

## Examples
```
   # Rendering using the asset id and color by category
   ./render.js --id <id> color_by category

   # Rendering from a file
   ./render.js --input <filename>
```

# Server-side rendering

## Accessing rendering server

The `/ssc/render` endpoint supports the following parameters:
```
  # Scene selection
  fullId
  floor
  room
  showCeiling - set to true/1/yes to enable

  # Viewpoint
  targetIds - Object ids to show as a comma delimited string
  viewIndex
  camera[view] - JSON object specifying the view (in world coordinates)
  camera[gaps] - gaps string with camera (url encoded)

  # Rendering options

  # Coloring options
  colorBy

  # Image options
  width - image width (default 1024)
  height - image height (default 768)
  
```

### Specifying camera view
The camera view can be specified using the `targetIds`, `viewIndex`, or `camera` parameter.

#### targetIds
The targetIds is a comma-delimited string of the list of object ids to focus on (the server will try to find a good view point automatically).

http://localhost:8010/ssc/render?fullId=p5dScene.0a4c950d90288e20d194903f11f38818&targetIds=0_18,0_19&width=160&height=120

#### viewIndex

Predefined views are as follows:

```
left = 1
right = 2
bottom = 3
top = 4
front = 5
back = 6 
```

#### camera

JSON object specifying the camera and view

```
  type - Camera type ('perspective' or 'orthographic')
  fov - Camera field of view in degrees (default is 50)
  near - Camera near in virtual units (centimeters, default is 10)
  far - Camera far in virtual units (centimeters, default is 40000)
  view - JSON object specifying the view
  gaps - GAPS encoded camera string specifying camera position
```

##### camera.view

JSON object specifying the view.  NOTE: the scene-toolkit using a world coordinate frame that maybe different from the asset coordinate frame.  The following are specified in the world coordinate frame.  

```
  target - array specifying target position to look at 
  position - array specifying camera position
  up - array specifying camera up direction
  lookatUp - array specifying up direction used for computing camera matrix (defaults to camera up)
```

TODO: should also support looking at specific bounding box (with specific phi/theta/distance).

## Running the server

To run the rendering server, you will need to build the client STK, start the main STK server, and then start the SSC server.

```
  cd ${STK}
  ./build.sh
  cd ssc
  npm install
  cd ../server
  ./run.sh
  NODE_BASE_URL=http://localhost:8010 ./ssc-server.js
```

See [Troubleshooting](https://github.com/stanford-gfx/scene-toolkit/wiki/Troubleshooting#rendering-using-ssc) for help if the following example links don't work.

Example links:

Looking at a TV (object id 0_19) and TV stand (object id 0_18)
http://localhost:8000/ssc/render?fullId=p5dScene.0a4c950d90288e20d194903f11f38818&targetIds=0_18,0_19&width=160&height=120

Top down view
http://localhost:8000/ssc/render?fullId=p5dScene.b54ca0905dc480239d3dc0de49004c7b&viewIndex=4&height=480&width=640&showCeiling=0

Top down view colored by category
http://localhost:8000/ssc/render?fullId=p5dScene.b54ca0905dc480239d3dc0de49004c7b&viewIndex=4&height=480&width=640&showCeiling=0&colorBy=category

Top down view colored by object id
http://localhost:8000/ssc/render?fullId=p5dScene.b54ca0905dc480239d3dc0de49004c7b&viewIndex=4&height=480&width=640&showCeiling=0&colorBy=objectId

Top down view colored by category of level 0
http://localhost:8000/ssc/render?fullId=p5dScene.20bb3f81a2161f2f3d533afe221767cf&viewIndex=4&height=480&width=640&showCeiling=0&colorBy=category&floor=0

Top down view colored by category of room 0_5 (note the id is split into floor=0 and room=5)
http://localhost:8000/ssc/render?fullId=p5dScene.20bb3f81a2161f2f3d533afe221767cf&viewIndex=4&height=480&width=640&showCeiling=0&colorBy=category&floor=0&room=5

Note also that room view may be missing some doors/windows since currently doors/windows are associated with only one room.  Some large rooms will only be partially occupied because there are some smaller rooms embedded within it.

